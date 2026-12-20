"""Replace the generated lecture-notes blocks after their BEGIN marker comments."""

import re
import sys

from .config import SITE_CONFIG


def replace_blocks(text, blocks):
    """Replace the lines after each `# BEGIN lecture-notes-<name>` marker comment
    with that block, indented as the marker is.

    The old block ends at the first blank line or line indented less than the
    marker, so the block must be the last item of its list. An END comment
    would sit between two indentation levels, which yamllint's
    comments-indentation rule flags."""
    for name, block in blocks.items():
        pattern = re.compile(
            rf"^( *)# BEGIN lecture-notes-{name}\b[^\n]*\n((?:\1[^\n]*\n)*?)(?=\n|(?!\1)| *\Z)",
            re.M,
        )
        m = pattern.search(text)
        if not m:
            sys.exit(f"{SITE_CONFIG.name}: no `# BEGIN lecture-notes-{name}` marker")
        indent = m[1]
        body = "".join(indent + line + "\n" for line in block)
        text = text[:m.start(2)] + body + text[m.end(2):]
    return text
