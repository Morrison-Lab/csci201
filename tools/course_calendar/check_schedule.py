"""Fail when a week of the syllabus's schedule links a notes page the calendar's week does not."""

import re

from .page import page

WEEK_ROW = re.compile(r"^\| \[(\d+)\]\(calendar\.qmd#week-\d+\) \|.*$", re.MULTILINE)
NOTES_URL = re.compile(r"\((https://morrison-lab\.github\.io/(?:mcs|ifp|dsc)/[^)]+)\)")


def check_schedule(schedule, links, weekly):
    """Fail when a week of the syllabus's schedule links a notes page the calendar's week does not.

    The schedule's topics are written by hand, so a topic that moves to another week
    in data/calendar.yml would otherwise stay in its old week in the syllabus.
    Every week of the calendar needs a row, so a reworded table cannot pass unread.
    """
    rows = {f"w{m[1]}": m[0] for m in WEEK_ROW.finditer(schedule)}
    missing = sorted(set(weekly) - set(rows))
    if missing:
        raise ValueError(f"the syllabus schedule has no row for {missing}")
    for week, row in rows.items():
        taught = {page(links[name]) for name in weekly.get(week, []) if name in links}
        extra = sorted({page(url) for url in NOTES_URL.findall(row)} - taught)
        if extra:
            raise ValueError(f"the syllabus schedule's {week} links {extra}, "
                             "which no class that week links in data/calendar.yml")
