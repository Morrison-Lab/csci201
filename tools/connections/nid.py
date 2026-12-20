"""A Mermaid node id; the prefix keeps an id such as graph-search from"""

import re


def nid(prefix, ident):
    """A Mermaid node id; the prefix keeps an id such as graph-search from
    starting with a Mermaid keyword (graph, end, subgraph, ...)."""
    return prefix + "_" + re.sub(r"\W", "_", ident)
