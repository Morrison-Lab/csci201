"""Normalize a cell's items: text, key, show and date, or a title."""

from .as_date import as_date


def items_of(raw, where):
    """Normalize a cell's items to dicts with text, key, show and date."""
    out = []
    for item in raw or []:
        if isinstance(item, str):
            item = {"text": item}
        if "title" in item:
            unknown = set(item) - {"title", "agenda"}
            if unknown:
                raise ValueError(
                    f"{where}: unknown title fields {sorted(unknown)}")
            out.append(item)
            continue
        unknown = set(item) - {"text", "key", "show", "date"}
        if unknown:
            raise ValueError(f"{where}: unknown item fields {sorted(unknown)}")
        if item.get("show", True) and not item.get("text"):
            raise ValueError(f"{where}: an item shown in the table needs text")
        if "date" in item:
            item["date"] = as_date(item["date"], where)
        out.append(item)
    return out
