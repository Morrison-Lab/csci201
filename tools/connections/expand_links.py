"""One link per (from, to) pair; a link may name several of each."""

from .as_list import as_list


def expand_links(d):
    """One link per (from, to) pair; a link may name several of each."""
    return [{**link, "from": a, "to": b}
            for link in d["links"]
            for a in as_list(link["from"])
            for b in as_list(link["to"])]
