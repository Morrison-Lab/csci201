"""The topics that the notes pages in `pages` teach (`here`), the links"""

from .page_of import page_of
from .topic_url import topic_url
from .within_links import within_links
from .within_topics import within_topics


def neighborhood(d, pages, side):
    """The topics that the notes pages in `pages` teach (`here`), the links
    on `side` of them, and every topic those links touch, in the data's order.
    Returns None when that side has no link."""
    pages = set(pages)
    here = {t["id"] for t in within_topics(d) if page_of(topic_url(d, t)) in pages}
    if side not in ("before", "after"):
        raise ValueError(f"side must be 'before' or 'after', not {side!r}")
    into = side == "before"
    out_of = side == "after"
    links = [l for l in within_links(d)
             if (into and l["to"] in here) or (out_of and l["from"] in here and l["to"] not in here)]
    if not links:
        return None
    shown = here | {l["from"] for l in links} | {l["to"] for l in links}
    topics = [t for t in within_topics(d) if t["id"] in shown]
    return here, links, topics
