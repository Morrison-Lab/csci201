"""JSON for the notes sites' topic-neighborhood filter, which the site publishes."""

import json

from .config import HEADER
from .mermaid_neighborhood import mermaid_neighborhood
from .neighborhood_alt import neighborhood_alt
from .neighborhood_key import neighborhood_key
from .page_of import page_of
from .topic_url import topic_url
from .within_topics import within_topics


def neighborhoods(d):
    """JSON for the notes sites' topic-neighborhood filter, which the site publishes.

    For each notes page that teaches a CSCI 201 topic, `before` holds the diagram
    of the topics it builds on and `after` the diagram of the topics that build on it;
    a page with no link on a side has no entry there.
    `key` holds, for each side and page, the sentences that say what the
    diagram's arrows and colors mean.
    The filter's own sentence beside each diagram already says the page's
    topics are in bold, so the key leaves bold out.
    `alt` holds, for each side and page, the diagram's text alternative.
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
    # The key to each diagram's arrows and colors, for the filter to print
    # beside it (csci201#252); a filter that predates the key ignores it.
    data["key"] = {
        side: {p: neighborhood_key(d, {p}, side, None) for p in data[side]}
        for side in ("before", "after")
    }
    # What a screen reader says for each diagram (qwt#259); a filter that
    # predates it ignores it.
    data["alt"] = {
        side: {p: neighborhood_alt(d, {p}, side, "this page's topics") for p in data[side]}
        for side in ("before", "after")
    }
    return json.dumps(data, indent=1, ensure_ascii=False) + "\n"
