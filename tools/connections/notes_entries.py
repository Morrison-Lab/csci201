"""One YAML link entry per notes site, as two lines each."""

from .config import NOTES_HOST
from .notes_sites import notes_sites


def notes_entries(d):
    """One YAML link entry per notes site, as two lines each."""
    lines = []
    for key in notes_sites(d):
        lines.append(f'- text: "{d["notes_sites"][key]}"')
        lines.append(f"  href: {NOTES_HOST}{key}/")
    return lines
