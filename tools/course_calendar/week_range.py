"""A week's date range, such as Jan 4 -- Jan 10."""

import datetime as dt


def week_range(start):
    end = start + dt.timedelta(days=6)
    return f"{start:%b} {start.day} -- {end:%b} {end.day}"
