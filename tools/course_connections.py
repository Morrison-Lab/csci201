#!/usr/bin/env python3
"""Write the course-connections diagrams and tables from their YAML data.

Reads data/course-connections.yml and writes, under
chapters/_subfiles/course-connections/:

- _course-chain.mmd: the prerequisite chain, course by course
- _topics-before.mmd: the prerequisites' topics and the CSCI 201 topics they feed
- _topics-into-201-successors.mmd: topics feeding CSCI 305, 401 and 510
- _topics-into-405.mmd: topics feeding CSCI 405
- _topics-into-others.mmd: topics feeding the other courses drawn
- _links-table.qmd: every topic link, with its basis
- _other-courses.qmd: courses that need CSCI 305 but name no 201 topic
- _modules.mmd: CSCI 201's modules and how they build on each other
- _topics-<thread>.mmd: one per thread, its topics by module, and the links into them
- _topics-within.qmd: the reason for each link inside CSCI 201
- _site-legend.qmd: the colors of the notes sites
- _arrow-key.qmd: what each kind of arrow means
- _arrow-key-within.qmd: the same, for the arrows between two CSCI 201 topics

and topic-neighborhoods.json at the repository root, which the site
publishes: for each notes page that teaches a CSCI 201 topic, a Mermaid
diagram of its topics and the topics just before and after them, which the
notes sites' topic-neighborhood filter puts under the page's title,
and chapters/_module-numbers.yml, the module numbers that chapters/calendar.qmd
tags its topics with.

It also rewrites the "Lecture Notes" navbar menu and sidebar section in
_quarto-website.yml, after their `# BEGIN lecture-notes-*` marker comments
(each block runs to the end of its list),
so they link every notes site that CSCI 201's topics link to.

Run from the repository root:

    python3 tools/course_connections.py          # write the files
    python3 tools/course_connections.py --check  # fail if any is stale
"""

import argparse
import sys

import yaml

from connections.arrow_key import arrow_key
from connections.config import ARROW_MEANING, DATA, MODULE_NUMBERS, NEIGHBORHOODS, OUT, ROOT, SITE_CONFIG
from connections.check_data import check_data
from connections.links_table import links_table
from connections.mermaid_course_chain import mermaid_course_chain
from connections.mermaid_into import mermaid_into
from connections.mermaid_modules import mermaid_modules
from connections.mermaid_thread import mermaid_thread
from connections.module_numbers import module_numbers
from connections.nav_blocks import nav_blocks
from connections.neighborhoods import neighborhoods
from connections.other_courses import other_courses
from connections.replace_blocks import replace_blocks
from connections.site_legend import site_legend
from connections.this_course import this_course
from connections.thread_figures import thread_figures
from connections.within_links import within_links
from connections.within_list import within_list


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true",
                        help="report stale files instead of writing them")
    args = parser.parse_args()
    d = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    errors = check_data(d)
    if errors:
        sys.exit("\n".join(errors))
    prerequisites = {c["id"] for c in d["courses"] if c["role"] == "prerequisite"}
    require_201 = {c["id"] for c in d["courses"] if c["role"] == "requires-201"}
    others = {c["id"] for c in d["courses"]
              if c["role"] == "requires-305" and c["id"] != "csci405"}
    files = {
        "_course-chain.mmd": mermaid_course_chain(d),
        "_topics-before.mmd": mermaid_into(d, {this_course(d)}, prerequisites),
        "_topics-into-201-successors.mmd": mermaid_into(d, require_201),
        "_topics-into-405.mmd": mermaid_into(d, {"csci405"}),
        "_topics-into-others.mmd": mermaid_into(d, others),
        "_links-table.qmd": links_table(d),
        "_other-courses.qmd": other_courses(d),
        "_modules.mmd": mermaid_modules(d),
        "_topics-within.qmd": within_list(d),
        "_site-legend.qmd": site_legend(d),
        "_arrow-key.qmd": arrow_key(ARROW_MEANING),
        "_arrow-key-within.qmd": arrow_key({l["basis"] for l in within_links(d)}),
        "_topics-by-thread.qmd": thread_figures(d),
    }
    for th in d["threads"]:
        files[f'_topics-{th["id"]}.mmd'] = mermaid_thread(d, th)
    paths = {OUT / name: text for name, text in files.items()}
    # Served at the site's root (a `resources` entry in _quarto-website.yml),
    # where the notes sites' topic-neighborhood filter fetches it.
    paths[NEIGHBORHOODS] = neighborhoods(d)
    paths[MODULE_NUMBERS] = module_numbers(d)
    stale = []
    if not args.check:
        OUT.mkdir(parents=True, exist_ok=True)
    for path, text in paths.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.write_text(text, encoding="utf-8")
    config = SITE_CONFIG.read_text(encoding="utf-8")
    updated = replace_blocks(config, nav_blocks(d))
    if args.check:
        if updated != config:
            stale.append(SITE_CONFIG.name)
    else:
        SITE_CONFIG.write_text(updated, encoding="utf-8")
    if stale:
        sys.exit("Stale; run python3 tools/course_connections.py:\n  " + "\n  ".join(stale))


if __name__ == "__main__":
    main()
