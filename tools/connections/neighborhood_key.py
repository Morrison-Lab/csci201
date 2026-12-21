"""The key to the diagram that mermaid_neighborhood draws."""

from .diagram_key import diagram_key
from .module_site import module_site
from .neighborhood import neighborhood


def neighborhood_key(d, pages, side, bold):
    """The key to mermaid_neighborhood's diagram of the same arguments,
    naming only the arrows, colors and bold boxes that diagram draws;
    `bold` says what the bold topics are. Returns None when that side has no link.
    """
    found = neighborhood(d, pages, side)
    if found is None:
        return None
    here, links, topics = found
    site_of = {m["id"]: module_site(d, m) for m in d["modules"]}
    sites = [site_of[t["module"]] for t in topics]
    some_plain = any(t["id"] not in here for t in topics)
    return diagram_key(d, links, sites, bold if some_plain else None)
