"""A cell's items as the lines of one paragraph."""

from .cell_lines import cell_lines


def joined_lines(items, width):
    """Wrap a cell's items, with a line break and no blank line between them."""
    lines = []
    for text in items:
        if lines:
            lines[-1] += "\\"
        lines += cell_lines([text], width - 1)
    return lines
