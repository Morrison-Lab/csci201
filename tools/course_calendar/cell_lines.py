"""Wrap a cell's items into lines, with a blank line between items."""

import textwrap


def cell_lines(items, width):
    """Wrap a cell's items into lines, with a blank line between items."""
    lines = []
    for i, text in enumerate(items):
        if i:
            lines.append("")
        lines.extend(textwrap.wrap(text, width - 2, break_long_words=False,
                                   break_on_hyphens=False) or [""])
    for line in lines:
        if len(line) > width - 2:
            raise ValueError(f"{line!r} does not fit a {width - 2}-character cell")
    return lines
