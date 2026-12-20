"""Monday to Friday of the week from Sunday `start`, within the term, as "Jan 5--8"."""

import datetime as dt


def class_days(start, data):
    """Monday to Friday of the week from Sunday `start`, within the term, as "Jan 5--8"."""
    first = max(start + dt.timedelta(days=1), data["term"]["first-day"])
    last = min(start + dt.timedelta(days=5), data["term"]["last-day"])
    end = f"{last.day}" if last.month == first.month else f"{last:%b} {last.day}"
    return f"{first:%b} {first.day}--{end}"
