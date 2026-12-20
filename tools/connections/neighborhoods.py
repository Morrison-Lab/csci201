"""JSON for the notes sites' topic-neighborhood filter, which the site publishes."""

import json

from .config import HEADER
from .mermaid_neighborhood import mermaid_neighborhood
from .page_of import page_of
from .topic_url import topic_url
from .within_topics import within_topics


def neighborhoods(d):
    """JSON for the notes sites' topic-neighborhood filter, which the site publishes.

    For each notes page that teaches a CSCI 201 topic, `before` holds the diagram
    of the topics it builds on and `after` the diagram of the topics that build on it;
    a page with no link on a side has no entry there.
    """
    pages = list(dict.fromkeys(page_of(topic_url(d, t)) for t in within_topics(d)))
    data = {
        "generated_by": HEADER,
        "title": "CSCI 201",
        "map": "https://morrison-lab.github.io/csci201/chapters/topic-map.html",
    }
    for side in ("before", "after"):
        diagrams = {p: mermaid_neighborhood(d, {p}, side) for p in pages}
        data[side] = {p: m for p, m in diagrams.items() if m}
    return json.dumps(data, indent=1, ensure_ascii=False) + "\n"
