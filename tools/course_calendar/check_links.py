"""Fail on a link name the table uses but does not define, or an exam it never links."""

import re


def check_links(calendar, links, exam_links):
    """Fail on a link name the table uses but does not define, or an exam it never links.

    The final's link is typed in its text rather than added from its key,
    so renaming an exam's id must not silently leave its calendar entry unlinked.
    """
    used = set(re.findall(r"\]\[([^\]]+)\]", calendar))
    undefined = sorted(used - set(links))
    if undefined:
        raise ValueError(f"the calendar links names no link defines: {undefined}")
    unlinked = sorted(set(exam_links) - used)
    if unlinked:
        raise ValueError(f"no calendar entry links exam {unlinked}")
