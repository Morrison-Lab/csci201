"""The arrow key of a page of topic diagrams: one bullet per kind of arrow."""

from .config import ARROW_MEANING, HEADER


def arrow_key(bases):
    """The arrow key of a page of topic diagrams: one bullet per basis in
    `bases`, from ARROW_MEANING, so the pages and the drawings cannot drift
    (csci201#252)."""
    lines = [f"<!-- {HEADER} -->", ""]
    lines += [f"- {text}" for basis, text in ARROW_MEANING.items() if basis in bases]
    return "\n".join(lines) + "\n"
