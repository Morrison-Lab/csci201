"""Check that a calendar value is a date, not a datetime, and return it."""

import datetime as dt


def as_date(value, where):
    if isinstance(value, dt.datetime) or not isinstance(value, dt.date):
        raise ValueError(f"{where}: expected a date like 2027-01-05, got {value!r}")
    return value
