"""Fail when a week of the syllabus's schedule and of the calendar link different notes pages."""

import re

from .page import page

WEEK_ROW = re.compile(r"^\| \[(\d+)\]\(calendar\.qmd#week-\d+\) \|.*$", re.MULTILINE)
NOTES_URL = re.compile(r"https://morrison-lab\.github\.io/(?:mcs|ifp|dsc)/[^)\s]+")


def check_schedule(schedule, links, weekly):
    """Fail when a week of the syllabus's schedule and of the calendar link different notes pages.

    The schedule's topics are written by hand, so a topic that moves to another week
    in data/calendar.yml would otherwise stay in its old week in the syllabus,
    and the schedule says its links are the required reading, so it needs every page.
    Every week of the calendar needs a row, so a reworded table cannot pass unread.
    """
    rows = {f"w{m[1]}": m[0] for m in WEEK_ROW.finditer(schedule)}
    missing = sorted(set(weekly) - set(rows))
    if missing:
        raise ValueError(f"the syllabus schedule has no row for {missing}")
    for week, row in rows.items():
        taught = " ".join(links[name] for name in weekly.get(week, []) if name in links)
        in_calendar, in_schedule = ({page(url) for url in NOTES_URL.findall(text)}
                                    for text in (taught, row))
        if in_calendar != in_schedule:
            raise ValueError(
                f"{week} differs between data/calendar.yml and the syllabus schedule: "
                f"only the calendar links {sorted(in_calendar - in_schedule)}, "
                f"only the schedule links {sorted(in_schedule - in_calendar)}")
