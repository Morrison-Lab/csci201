"""Fill the {day} and {day:<key>} placeholders in a calendar cell with dates."""

import re

from .short_day import short_day


def fill(text, day, dates):
    def other(match):
        if match.group(1) not in dates:
            raise ValueError(f"{text!r} names unknown key {match.group(1)!r}")
        return short_day(dates[match.group(1)])
    text = re.sub(r"\{day:([A-Za-z0-9_-]+)\}", other, text)
    if "{day}" in text:
        if day is None:
            raise ValueError(f"{text!r} uses {{day}} but has no date")
        text = text.replace("{day}", short_day(day))
    return text
