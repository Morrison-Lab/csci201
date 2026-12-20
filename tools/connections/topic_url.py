"""The page a topic links to: its own `url`, else its course's catalog entry."""

from .course_url import course_url


def topic_url(d, topic):
    """The page a topic links to: its own `url`, else its course's catalog entry."""
    course = next(c for c in d["courses"] if c["id"] == topic["course"])
    return topic.get("url") or course_url(course, d["banner_term"])
