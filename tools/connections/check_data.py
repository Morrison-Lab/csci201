"""Fail on a link or topic that names an id the data does not define."""

from .config import ARROW, ROLES
from .as_list import as_list
from .expand_links import expand_links
from .notes_site import notes_site
from .notes_sites import notes_sites
from .this_course import this_course


def check_data(d):
    """Fail on a link or topic that names an id the data does not define."""
    # An unquoted comma in a flow mapping ({from: a, why: x, y}) silently
    # ends the value and adds a stray key, so check every item's keys.
    schema = {
        "courses": ({"id", "code", "title", "role", "requires"}, set()),
        "threads": ({"id", "label"}, set()),
        "modules": ({"id", "number", "label", "thread"}, set()),
        "topics": ({"id", "course", "label"}, {"url", "module"}),
        "links": ({"from", "to", "basis"}, {"why"}),
    }
    errors = []
    for part, (required, optional) in schema.items():
        for item in d[part]:
            keys = set(item)
            if required - keys or keys - required - optional:
                errors.append(f"{part} entry {item}: needs keys {sorted(required)}, "
                              f"may have {sorted(optional)}; quote any value with a comma")
    if errors:
        return errors
    courses = {c["id"] for c in d["courses"]}
    topics = {t["id"] for t in d["topics"]}
    for kind, items in (("course", d["courses"]), ("topic", d["topics"])):
        ids = [x["id"] for x in items]
        errors += [f"duplicate {kind} id {i}" for i in sorted(set(ids)) if ids.count(i) > 1]
    for c in d["courses"]:
        if c["role"] not in ROLES:
            errors.append(f'course {c["id"]}: role must be one of {sorted(ROLES)}')
        errors += [f'course {c["id"]}: requires unknown course {r}'
                   for r in c["requires"] if r not in courses]
    if [c["role"] for c in d["courses"]].count("this") != 1:
        errors.append("exactly one course must have role `this`")
    errors += [f'topic {t["id"]}: unknown course {t["course"]}'
               for t in d["topics"] if t["course"] not in courses]
    threads = {th["id"] for th in d["threads"]}
    errors += [f'module {m["id"]}: unknown thread {m["thread"]}'
               for m in d["modules"] if m["thread"] not in threads]
    errors += [f"thread {th}: no module names it; remove it"
               for th in sorted(threads - {m["thread"] for m in d["modules"]})]
    modules = {m["id"] for m in d["modules"]}
    numbers = sorted(m["number"] for m in d["modules"])
    if numbers != list(range(1, len(numbers) + 1)):
        errors.append(f"modules: the numbers {numbers} must run from 1 to "
                      f"{len(numbers)}, each once")
    this = this_course(d)
    for t in d["topics"]:
        if t["course"] == this and t.get("module") not in modules:
            errors.append(f'topic {t["id"]}: a CSCI 201 topic needs a module from `modules`')
        if t["course"] != this and "module" in t:
            errors.append(f'topic {t["id"]}: only CSCI 201 topics have a module')
    used = {t.get("module") for t in d["topics"]}
    errors += [f"module {m}: no topic names it; remove it" for m in sorted(modules - used)]
    for link in d["links"]:
        for end in ("from", "to"):
            errors += [f"link {link}: unknown topic {t}"
                       for t in as_list(link[end]) if t not in topics]
        if link["basis"] not in ARROW:
            errors.append(f"link {link}: basis must be one of {sorted(ARROW)}")
        if link["basis"] == "inferred" and not link.get("why"):
            errors.append(f"link {link}: an inferred link needs a `why`")
    if errors:
        return errors
    # An arrow means "needs", and a module's number is when the course first
    # teaches it, so an arrow into an earlier module means either the arrow is
    # wrong or the course teaches a topic before what it needs.
    module_of = {t["id"]: t.get("module") for t in d["topics"]}
    number = {m["id"]: m["number"] for m in d["modules"]}
    for link in expand_links(d):
        a, b = link["from"], link["to"]
        ma, mb = module_of[a], module_of[b]
        if ma and mb and ma != mb and number[ma] > number[mb]:
            errors.append(f"link {a} -> {b}: runs from module {number[ma]} ({ma}) back to "
                          f"module {number[mb]} ({mb}); fix the link or the teaching order")
    named = notes_sites(d)
    titled = d.get("notes_sites") or {}
    errors += [f"a CSCI 201 topic links notes site {k}, which notes_sites does not title"
               for k in named if k not in titled]
    errors += [f"notes_sites: no CSCI 201 topic links {k}; remove it"
               for k in titled if k not in named]
    colors = d.get("site_colors") or {}
    errors += [f"site_colors: no color for notes site {k}" for k in named if k not in colors]
    errors += [f"site_colors: {k} is not a notes site; remove it" for k in colors if k not in named]
    for m in d["modules"]:
        sites = {notes_site(t.get("url")) for t in d["topics"] if t.get("module") == m["id"]}
        if len(sites) > 1:
            errors.append(f'module {m["id"]}: its topics link {sorted(map(str, sites))}; '
                          "a module's topics must all be on one notes site")
    return errors
