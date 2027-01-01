"""Read the calendar data into its dates, rows, week spans, taught pages and link names."""

import datetime as dt

from .as_date import as_date
from .class_days import class_days
from .column_of import column_of
from .config import COLUMNS, LINK_REF
from .day_label import day_label
from .fill import fill
from .items_of import items_of
from .link_exam import link_exam
from .title_item import title_item
from .week_range import week_range


def collect(data):
    """Return (keyed dates in order, table rows, week spans, taught pages by day,
    link names by week, lab link names by day)."""
    dates = {}
    taught = []  # (day, link name) for every link in a dated, shown cell item
    labs = []  # the same for lab cells, dated Friday, when the later section's lab meets
    # A one-day exam's cell links to what it covers; an exam held on a different day
    # per section (the final) links from its own heading text instead.
    exam_of = {exam["keys"][0]: exam["id"] for exam in data.get("exams") or []
               if len(exam["keys"]) == 1}

    def add(key, day, where):
        if key in dates:
            raise ValueError(f"{where}: key {key!r} is used twice")
        dates[key] = day

    for key, day in (data.get("dates") or {}).items():
        add(key, as_date(day, f"dates.{key}"), f"dates.{key}")

    rows = []
    spans = {}
    weekly = {}  # week key -> link names in its dated, shown cells, in order
    for n, week in enumerate(data["weeks"], start=1):
        start = as_date(week["start"], f"week {n}")
        if start.weekday() != 6:
            raise ValueError(f"week {n}: start {start} is not a Sunday")
        unknown = set(week) - {"start"} - {c[0] for c in COLUMNS}
        if unknown:
            raise ValueError(f"week {n}: unknown fields {sorted(unknown)}")
        days = []
        for field, _, offset in COLUMNS:
            where = f"week {n} {field}"
            items = items_of(week.get(field), where)
            day = None if offset is None else start + dt.timedelta(days=offset)
            items = [title_item(i, day) if "title" in i else i
                     for i in items]
            for item in items:
                if "date" in item:
                    raise ValueError(f"{where}: a day column's items take its date")
                if item.get("key"):
                    if day is None:
                        raise ValueError(f"{where}: lab items have no single date, so no key")
                    add(item["key"], day, where)
            shown = [i for i in items if i.get("show", True)]
            names = [name for i in shown if "title" not in i
                     for name in LINK_REF.findall(i["text"])]
            if day is None:
                labs += [(start + dt.timedelta(days=5), name) for name in names]
            else:
                taught += [(day, name) for name in names]
                weekly.setdefault(f"w{n}", []).extend(names)
            if shown:
                parts = [[(link_exam(i, exam_of), day) for i in shown
                          if column_of(i) == column]
                         for column in ("class", "due", "out")]
                days.append((day_label(start, offset), parts))
        # The label links to the week's diagram below the table (week_topics).
        rows.append((f"[**Week {n}**](#week-{n})", week_range(start), days))
        spans[f"w{n}"] = class_days(start, data)

    finals = data.get("finals")
    if finals:
        start = as_date(finals["start"], "finals")
        texts = []
        for item in items_of(finals["items"], "finals"):
            if item.get("key"):
                if "date" not in item:
                    raise ValueError("finals: a keyed item needs a date")
                add(item["key"], item["date"], "finals")
            if item.get("show", True):
                texts.append((link_exam(item, exam_of), item.get("date")))
        rows.append(("**Finals week**", week_range(start), texts))
        spans["finals"] = class_days(start, data)

    # Fill the text only now, so {day:KEY} can name a date set anywhere in the file.
    for n, (label, span, cells) in enumerate(rows):
        if label == "**Finals week**":
            rows[n] = (label, span, [fill(t, d, dates) for t, d in cells])
        else:
            rows[n] = (label, span, [
                (day, [[fill(t, d, dates) for t, d in part]
                       for part in parts])
                for day, parts in cells])
    ordered = dict(sorted(dates.items(), key=lambda kv: (kv[1], kv[0])))
    return ordered, rows, spans, taught, weekly, labs
