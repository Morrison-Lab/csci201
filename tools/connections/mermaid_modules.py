"""The module diagram: one box per CSCI 201 module, with arrows between linked modules."""

from .config import HEADER
from .click import click
from .label import label
from .module_name import module_name
from .module_site import module_site
from .module_url import module_url
from .nid import nid
from .site_style import site_style
from .within_links import within_links
from .within_topics import within_topics


def mermaid_modules(d):
    """One box per module of CSCI 201, colored by notes site, with an arrow
    wherever a topic of one module links to a topic of another."""
    module_of = {t["id"]: t["module"] for t in within_topics(d)}
    pairs = {(module_of[l["from"]], module_of[l["to"]]) for l in within_links(d)}
    # Straight edges: the default basis curve bends every arrow (2026-12-15).
    lines = [f"%% {HEADER}", '%%{init: {"flowchart": {"curve": "linear"}}}%%',
             "flowchart TB"]
    by_number = sorted(d["modules"], key=lambda m: m["number"])
    for m in by_number:
        lines.append(f'  {nid("m", m["id"])}{label(module_name(m))}')
    # In module order, so the drawing does not change with the order of the links.
    order = [m["id"] for m in by_number]
    for a in order:
        for b in order:
            if a != b and (a, b) in pairs:
                lines.append(f'  {nid("m", a)} --> {nid("m", b)}')
    # Mermaid's layout pulls a module that nothing points to down next to the
    # modules it feeds, which drew Module 1 below Module 2 (2026-12-15).
    # An invisible link from each such module to the children of the module
    # with the longest chain below it keeps every starting module in the top row.
    sources = [a for a in order if not any(b != a and (b, a) in pairs for b in order)]

    def depth(a):
        return 1 + max((depth(b) for b in order if b != a and (a, b) in pairs), default=0)

    root = max(sources, key=depth)
    root_children = [b for b in order if b != root and (root, b) in pairs]
    for a in sources:
        if a == root:
            continue
        for b in root_children:
            if (a, b) not in pairs:
                lines.append(f'  {nid("m", a)} ~~~ {nid("m", b)}')
    for m in d["modules"]:
        lines.append(f'  style {nid("m", m["id"])} {site_style(d, module_site(d, m))}')
    for m in d["modules"]:
        lines.append(click(nid("m", m["id"]), module_url(d, m), "Open the notes"))
    return "\n".join(lines) + "\n"
