"""The schedule column that a cell item goes in."""

DUE_ENDS = ("-due", "-close")
OUT_ENDS = ("-release", "-open")


def column_of(item):
    """Return "due", "out", or "class", read from the item's key."""
    key = item.get("key") or ""
    if key.endswith(DUE_ENDS) or key == "syllabus-quiz":
        return "due"
    if key.endswith(OUT_ENDS) or key.startswith("worksheet-"):
        return "out"
    return "class"
