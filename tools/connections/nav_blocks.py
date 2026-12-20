"""The generated navbar menu and sidebar section, by marker name."""

from .notes_entries import notes_entries


def nav_blocks(d):
    """The generated navbar menu and sidebar section, by marker name."""
    entries = notes_entries(d)
    return {
        "navbar": ['- text: "Lecture Notes"', "  menu:"] + ["    " + x for x in entries],
        "sidebar": ['- section: "Lecture Notes"', "  contents:"] + ["    " + x for x in entries],
    }
