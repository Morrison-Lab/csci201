"""Fail when a lab's two due dates give the sections different amounts of time.

`lab-N-due` is the Thursday section's date,
and `lab-N-due-13746` is the Friday section's.
"""

# repo-only: it reads this course's two lab sections' keys.

import re

from .check_lab_sections import LAB_DAYS

LAB_DUE = re.compile(r"lab-(\d+)-due")


def check_lab_due(dates):
    """Fail unless the due dates are as far apart as the two lab meetings."""
    later = LAB_DAYS["Friday"] - LAB_DAYS["Thursday"]
    for key, thursday in dates.items():
        if not LAB_DUE.fullmatch(key):
            continue
        friday = dates.get(f"{key}-13746")
        if friday is None:
            raise ValueError(
                f"{key}: no {key}-13746, the Friday lab section's due date")
        gap = (friday - thursday).days
        if gap != later:
            raise ValueError(
                f"{key}: the Friday lab section's date is {gap} days after "
                f"the Thursday section's, but its lab meets {later} day "
                "later; give both sections the same time")
