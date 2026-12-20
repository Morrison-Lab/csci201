"""The notes sites CSCI 201's topics link to, in the order the topics first name them."""

from .notes_site import notes_site


def notes_sites(d):
    """The notes sites CSCI 201's topics link to, in the order the topics first name them."""
    this = next(c["id"] for c in d["courses"] if c["role"] == "this")
    keys = [notes_site(t.get("url")) for t in d["topics"] if t["course"] == this]
    return list(dict.fromkeys(k for k in keys if k))
