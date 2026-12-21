"""Return the Calendar page's week-by-week diagrams (csci201#129)."""

import yaml

from connections.mermaid_neighborhood import mermaid_neighborhood
from connections.neighborhood_alt import neighborhood_alt
from connections.neighborhood_key import neighborhood_key
from .config import CONNECTIONS, HEADER
from .page import page
from .yaml_str import yaml_str


def week_topics(data, weekly):
    """Return the Calendar page's week-by-week diagrams (csci201#129).

    A week's topics are the CSCI 201 topics of data/course-connections.yml
    whose notes page a class that week links;
    the diagram draws them bold, with the topics they build on,
    which the course may teach in a later week (recursion before functional programming).
    """
    connections = yaml.safe_load(CONNECTIONS.read_text(encoding="utf-8"))
    links = data.get("links") or {}
    out = [f"<!-- {HEADER} -->"]
    weeks = list(weekly.items())
    # Group the weeks into halves of the term, so no heading level holds
    # more than seven siblings (gha's check-heading-siblings).
    half = -(-len(weeks) // 2)
    for i, (week, names) in enumerate(weeks):
        n = week[1:]
        if i % half == 0:
            last = weeks[min(i + half, len(weeks)) - 1][0][1:]
            out += ["", f"### Weeks {n} to {last} {{#weeks-{n}-{last}}}"]
        pages = {page(links[name]) for name in names if name in links}
        diagram = mermaid_neighborhood(
            connections, pages, "before", link_bold=True)
        out += ["", f"#### Week {n} {{#week-{n}}}", ""]
        if diagram is None:
            out.append(f"The classes of week {n} link no page with a CSCI 201 topic "
                       "that builds on another.")
            continue
        # The caption already says the week's topics are bold, so the key
        # adds only the arrows and colors.
        key = neighborhood_key(connections, pages, "before", None)
        cap = (f"The topics of week {n}, in bold, and the topics they build on. "
               f"{key} Click a topic to open its notes.")
        out += [
            "```{mermaid}",
            f"%%| label: fig-week-{n}",
            "%%| fig-cap: " + yaml_str(" ".join(cap.split())),
            "%%| fig-alt: " + yaml_str(neighborhood_alt(
                connections, pages, "before", f"the topics of week {n}")),
            diagram.rstrip("\n"),
            "```",
        ]
    return "\n".join(out) + "\n"
