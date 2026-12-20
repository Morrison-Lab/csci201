"""The course diagram: CSCI 201's prerequisites and later courses, grouped by role."""

from .config import COMPACT, HEADER, ROLES
from .click import click
from .course_url import course_url
from .label import label
from .nid import nid


def mermaid_course_chain(d):
    def c(ident):
        return nid("c", ident)

    lines = [f"%% {HEADER}", COMPACT, "flowchart LR"]
    for role, title in ROLES.items():
        lines.append(f"  subgraph {nid('r', role)}{label(title)}")
        lines.append("    direction TB")
        for course in d["courses"]:
            if course["role"] == role:
                lines.append(f'    {c(course["id"])}{label(course["code"] + ": " + course["title"])}')
        lines.append("  end")
    for course in d["courses"]:
        for earlier in course["requires"]:
            lines.append(f"  {c(earlier)} --> {c(course['id'])}")
    # The courses listed under other_requires_305 all name CSCI 305.
    n_other = len(d["other_requires_305"])
    lines.append(f"  {c('others')}{label(f'{n_other} more courses that require CSCI 305')}")
    lines.append(f"  {c('csci305')} --> {c('others')}")
    this = next(course["id"] for course in d["courses"] if course["role"] == "this")
    lines.append(f"  style {c(this)} stroke-width:3px")
    for course in d["courses"]:
        line = click(c(course["id"]), course_url(course, d["banner_term"]), "Open the catalog entry")
        if line:
            lines.append(line)
    return "\n".join(lines) + "\n"
