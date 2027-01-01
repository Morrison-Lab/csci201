"""List each class day's title and agenda, in order."""

import datetime as dt

from .as_date import as_date
from .config import COLUMNS


def class_titles(data):
    """Return (day, title, agenda) for every titled day of data/calendar.yml.

    The agenda is a list of Markdown items, empty for a day with none.
    """
    out = []
    for n, week in enumerate(data["weeks"], start=1):
        start = as_date(week["start"], f"week {n}")
        for field, _, offset in COLUMNS:
            for item in week.get(field) or []:
                if not isinstance(item, dict) or "title" not in item:
                    continue
                if offset is None:
                    raise ValueError(f"week {n} {field}: a title needs a day")
                day = start + dt.timedelta(days=offset)
                out.append((day, item["title"], item.get("agenda") or []))
    return out
