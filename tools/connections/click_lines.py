"""Click directives for the topics that have a page to link to."""

from .click import click
from .nid import nid
from .topic_url import topic_url


def click_lines(d, topics):
    """Click directives for the topics that have a page to link to."""
    lines = []
    for t in topics:
        what = "Open the notes" if t.get("url") else "Open the catalog entry"
        line = click(nid("t", t["id"]), topic_url(d, t), what)
        if line:
            lines.append(line)
    return lines
