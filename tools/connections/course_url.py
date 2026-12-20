"""Banner catalog entry of a single course code, or None."""

import re

from .config import BANNER


def course_url(course, term):
    """Banner catalog entry of a single course code, or None."""
    m = re.fullmatch(r"([A-Z]+) (\d{3})", course["code"])
    if not m:
        return None
    return BANNER.format(term=term, subj=m[1], num=m[2])
