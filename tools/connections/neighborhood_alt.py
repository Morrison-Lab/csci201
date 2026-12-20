"""Alt text for `mermaid_neighborhood(d, pages, side)`: the topics `what`"""

from .neighborhood import neighborhood


def neighborhood_alt(d, pages, side, what):
    """Alt text for `mermaid_neighborhood(d, pages, side)`: the topics `what`
    names, then their neighbors on `side`, so a screen reader hears the
    diagram's content (WCAG 2.1 SC 1.1.1). None when there is no diagram."""
    found = neighborhood(d, pages, side)
    if found is None:
        return None
    here, _, topics = found
    mine = [t["label"] for t in topics if t["id"] in here]
    others = [t["label"] for t in topics if t["id"] not in here]
    verb = "build on" if side == "before" else "are built on by"
    text = f"A flowchart of {what}: {'; '.join(mine)}."
    if others:
        text += f" They {verb}: {'; '.join(others)}."
    return text
