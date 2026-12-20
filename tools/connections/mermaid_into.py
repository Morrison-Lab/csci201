"""The topics of the courses in `targets`, and the topics that link into them."""

from .config import ARROW, COMPACT, HEADER
from .click_lines import click_lines
from .expand_links import expand_links
from .label import label
from .nid import nid


def mermaid_into(d, targets, sources=None):
    """The topics of the courses in `targets`, and the topics that link into them.

    With `sources`, only links from those courses' topics are drawn,
    and only the target topics they reach.
    """
    by_topic = {t["id"]: t for t in d["topics"]}
    links = [l for l in expand_links(d) if by_topic[l["to"]]["course"] in targets
             and (sources is None or by_topic[l["from"]]["course"] in sources)]
    shown = {l["from"] for l in links} | {l["to"] for l in links}
    if sources is None:
        # Every topic of a target course is drawn, linked or not.
        shown |= {t["id"] for t in d["topics"] if t["course"] in targets}
    lines = [f"%% {HEADER}", COMPACT, "flowchart LR"]
    for c in d["courses"]:
        topics = [t for t in d["topics"] if t["course"] == c["id"] and t["id"] in shown]
        if not topics:
            continue
        lines.append(f'  subgraph {nid("c", c["id"])}{label(c["code"])}')
        lines.append("    direction TB")
        for t in topics:
            lines.append(f'    {nid("t", t["id"])}{label(t["label"])}')
        lines.append("  end")
    for link in links:
        lines.append(f'  {nid("t", link["from"])} {ARROW[link["basis"]]} {nid("t", link["to"])}')
    lines += click_lines(d, [t for t in d["topics"] if t["id"] in shown])
    return "\n".join(lines) + "\n"
