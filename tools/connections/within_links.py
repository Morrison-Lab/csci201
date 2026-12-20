"""The links that join two topics of CSCI 201."""

from .expand_links import expand_links
from .within_topics import within_topics


def within_links(d):
    """The links that join two topics of CSCI 201."""
    within = {t["id"] for t in within_topics(d)}
    return [l for l in expand_links(d) if l["from"] in within and l["to"] in within]
