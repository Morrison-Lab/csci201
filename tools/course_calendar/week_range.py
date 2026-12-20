"""The week_range() step of tools/calendar.py."""

import datetime as dt


def week_range(start):
    end = start + dt.timedelta(days=6)
    return f"{start:%b} {start.day} -- {end:%b} {end.day}"
