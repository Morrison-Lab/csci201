"""Join each optional book's sections for the chapters `names`, in order, without repeats."""

from .compress import compress


def merged_sections(names, data, skip=None):
    """Join each optional book's sections for the chapters `names`, in order, without repeats.

    `skip` maps a book to sections already listed, which are left out and then added to it.
    """
    readings = data.get("readings") or {}
    parts = []
    for source, book in (data.get("reading-sources") or {}).items():
        sections = set()
        for name in names:
            sections.update(str(s) for s in readings[name].get(source) or [])
        if skip is not None:
            sections -= skip.setdefault(source, set())
            skip[source] |= sections
        if sections:
            unit = book["unit"] + ("s" if len(sections) > 1 else "")
            parts.append((source, f"{unit} {compress(sections)}"))
    return parts
