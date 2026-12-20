"""CSCI 201's topics, in the data's order."""

from .this_course import this_course


def within_topics(d):
    """CSCI 201's topics, in the data's order."""
    return [t for t in d["topics"] if t["course"] == this_course(d)]
