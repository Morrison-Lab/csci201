"""The Day column's text for a class day or a week's lab."""

import datetime as dt


def day_label(start, offset):
    """Return "Wed, Jan 6", or "Jan 7 or 8" for a lab, whose offset is None.

    `start` is the week's Sunday.
    """
    if offset is not None:
        day = start + dt.timedelta(days=offset)
        return f"{day:%a}, {day:%b} {day.day}"
    first, last = (start + dt.timedelta(days=n) for n in (4, 5))
    end = str(last.day)
    if last.month != first.month:
        end = f"{last:%b} {last.day}"
    return f"{first:%b} {first.day} or {end}"
