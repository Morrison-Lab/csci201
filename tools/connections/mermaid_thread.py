"""The topics of one thread's modules, grouped by module and colored by"""

from .config import ARROW, HEADER
from .click_lines import click_lines
from .label import label
from .module_site import module_site
from .nid import nid
from .site_style import site_style
from .within_links import within_links
from .within_topics import within_topics


def mermaid_thread(d, thread):
    """The topics of one thread's modules, grouped by module and colored by
    notes site, with the links among them.
    One diagram per thread, without the other threads' topics, keeps each
    narrow enough for the page; the module diagram and the list of reasons
    show the links between threads."""
    module_of = {t["id"]: t["module"] for t in within_topics(d)}
    mine = {m["id"] for m in d["modules"] if m["thread"] == thread["id"]}
    links = [l for l in within_links(d)
             if module_of[l["from"]] in mine and module_of[l["to"]] in mine]
    shown = {t["id"] for t in within_topics(d) if t["module"] in mine}
    # No module boxes: Mermaid widens a box to reach every edge that leaves
    # it, which made these diagrams wider than the page (2026-12-10).
    # Each topic is colored by its module's notes site instead.
    lines = [f"%% {HEADER}", "flowchart TB"]
    by_module = {m["id"]: m for m in d["modules"]}
    for t in within_topics(d):
        if t["id"] in shown:
            lines.append(f'  {nid("t", t["id"])}{label(t["label"])}')
    for link in links:
        lines.append(f'  {nid("t", link["from"])} {ARROW[link["basis"]]} {nid("t", link["to"])}')
    for t in within_topics(d):
        if t["id"] in shown:
            site = module_site(d, by_module[t["module"]])
            lines.append(f'  style {nid("t", t["id"])} {site_style(d, site)}')
    lines += click_lines(d, [t for t in within_topics(d) if t["id"] in shown])
    return "\n".join(lines) + "\n"
