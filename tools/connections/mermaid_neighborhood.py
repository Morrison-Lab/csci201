"""The diagram of the topics on one side of a notes page's own topics."""

from .config import ARROW, HEADER
from .click_lines import click_lines
from .label import label
from .module_site import module_site
from .neighborhood import neighborhood
from .nid import nid
from .site_style import site_style


def mermaid_neighborhood(d, pages, side, link_bold=False):
    """The topics that the notes pages in `pages` teach, drawn bold,
    with CSCI 201 topics next to them, each colored by its notes site.

    `side` picks the neighbors: "before" draws the topics the pages build on
    (and the links among the pages' own topics), "after" the topics that
    build on them. Returns None when that side has no link.
    A notes page shows "before" under its title and "after" at its end
    (see `neighborhoods`); the Calendar page shows each week's "before"
    (tools/course_calendar/week_topics.py).
    The bold topics link to their notes only with `link_bold`,
    since on a notes page they are the page itself.
    """
    found = neighborhood(d, pages, side)
    if found is None:
        return None
    here, links, topics = found
    module_site_of = {m["id"]: module_site(d, m) for m in d["modules"]}
    lines = [f"%% {HEADER}", "flowchart TB"]
    for t in topics:
        lines.append(f'  {nid("t", t["id"])}{label(t["label"])}')
    for l in links:
        lines.append(f'  {nid("t", l["from"])} {ARROW[l["basis"]]} {nid("t", l["to"])}')
    for t in topics:
        style = site_style(d, module_site_of[t["module"]])
        if t["id"] in here:
            style = style.replace("stroke-width:2px", "stroke-width:4px") + ",font-weight:bold"
        lines.append(f'  style {nid("t", t["id"])} {style}')
    lines += click_lines(d, [t for t in topics if link_bold or t["id"] not in here])
    return "\n".join(lines) + "\n"
