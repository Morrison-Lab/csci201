"""The color key: one bullet per notes site, linked."""

from .config import HEADER, NOTES_HOST
from .notes_sites import notes_sites


def site_legend(d):
    """The color key: one bullet per notes site, linked."""
    lines = [f"<!-- {HEADER} -->", ""]
    for key in notes_sites(d):
        c = d["site_colors"][key]
        lines.append(f'- {c["name"]}: [{d["notes_sites"][key]}]({NOTES_HOST}{key}/)')
    return "\n".join(lines) + "\n"
