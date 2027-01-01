"""Take the module tags out of a week's cells."""

import re

MODULE_TAG = re.compile(r"\s*(\[[a-z-]+\]\{\.module\})")


def pull_modules(cells):
    """Return (the cells without their module tags, the week's tags in order).

    The week's first column shows each tag once,
    so the day cells stay short (csci201#369).
    """
    found = [tag for items in cells for text in items
             for tag in MODULE_TAG.findall(text)]
    bare = [[MODULE_TAG.sub("", text) for text in items] for items in cells]
    return bare, list(dict.fromkeys(found))
