"""A module links to the page of its first topic."""

from .topic_url import topic_url
from .within_topics import within_topics


def module_url(d, module):
    """A module links to the page of its first topic."""
    first = next(t for t in within_topics(d) if t["module"] == module["id"])
    return topic_url(d, first)
