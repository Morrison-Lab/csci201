"""Fail when a homework's dates give only one lab section a lab on its topics."""

# repo-only: it reads this course's data/calendar.yml and its two lab days, which no other site has.

import datetime as dt

from .as_date import as_date

# Days after the week's Sunday on which each section's lab meets.
LAB_DAYS = {"Thursday": 4, "Friday": 5}


def check_lab_sections(data, dates, taught):
    """Fail when only one lab section meets between a homework's last new topic and its due date.

    Lab time is help from a teaching assistant, so a homework whose topics end
    on a Friday and that is due before the next Thursday helps only the Friday section.
    The Friday lab meets after that day's classes, so it counts on the day a topic is taught.
    A topic that only a lab teaches is skipped, because each section learns it in its own lab.
    """
    links = data.get("links") or {}
    weeks = [as_date(w["start"], "weeks") for w in data["weeks"] if w.get("lab")]
    for hw in data.get("homework") or []:
        due = dates[hw["due"]]
        pages = {links[name].split("#")[0] for name in hw["covers"]}
        first = {}
        for day, name in sorted(taught):
            page = links[name].split("#")[0]
            if page in pages and day <= due:
                first.setdefault(page, day)
        if not first:
            continue
        last = max(first.values())
        helped = [section for section, offset in LAB_DAYS.items()
                  if any(last <= week + dt.timedelta(days=offset) <= due for week in weeks)]
        if len(helped) == 1:
            raise ValueError(
                f"homework: {hw['name']}: its last new topic is taught on {last} and it is due on {due}, "
                f"so only the {helped[0]} lab section meets in between; move the due date")
