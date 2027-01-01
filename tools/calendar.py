#!/usr/bin/env python3
"""Write the calendar table, the keyed dates and the date variables from data/calendar.yml.

data/calendar.yml is the one place the course's dates are written.
This script writes:

- chapters/_subfiles/calendar/_table.qmd: the table on the Calendar page
- chapters/_subfiles/calendar/_agendas.qmd: each class's agenda,
  on the Agendas page; a day's title in the table links to its agenda
- data/dates.yml: every keyed date, which the Canvas setup reads
- chapters/_subfiles/syllabus/_exam-coverage.qmd: what each exam covers,
  in the syllabus's Exams section; each exam's calendar cell links to its line
- data/readings.json: each homework's reading, which the homework in mcsg reads:
  the notes chapters it covers and the matching sections of the optional books
- chapters/_subfiles/calendar/_week-topics.qmd: one diagram per week,
  of the CSCI 201 topics its classes link and the earlier topics they build on,
  drawn by tools/course_connections.py from data/course-connections.yml
- _variables.yml: the same dates as text for prose,
  used as {{< var dates.<key>.long >}} ("Friday, January 29")
  or {{< var dates.<key>.short >}} ("Friday, Jan 29"),
  each week's class days as {{< var weeks.w4.days >}} ("Jan 25--29"),
  and each week's optional book sections as {{< var readings.w4 >}}

It also fails when a week of the syllabus's schedule, which is written by hand,
and the same week here link different notes pages,
and when only one of the two lab sections meets between a homework's
last new topic and its due date,
and when a homework is due fewer than MIN_HOMEWORK_GAP days
after its last new topic and gives no `short-gap` reason,
and when a lab's two due dates give the sections different amounts of time.

Run from the repository root:

    python3 tools/calendar.py          # write the files
    python3 tools/calendar.py --check  # fail if any is stale
"""

import argparse
import sys

import yaml
from course_calendar.agenda_id import agenda_id
from course_calendar.agendas import agendas
from course_calendar.check_homework_gap import check_homework_gap
from course_calendar.check_lab_due import check_lab_due
from course_calendar.check_lab_sections import check_lab_sections
from course_calendar.check_links import check_links
from course_calendar.check_readings import check_readings
from course_calendar.check_schedule import check_schedule
from course_calendar.class_titles import class_titles
from course_calendar.collect import collect
from course_calendar.config import (
    AGENDAS,
    COVERAGE,
    DATA,
    DATES,
    READINGS,
    ROOT,
    SCHEDULE,
    TABLE,
    VARIABLES,
    WEEK_TOPICS,
)
from course_calendar.coverage import coverage
from course_calendar.dates_yaml import dates_yaml
from course_calendar.homework_readings import homework_readings
from course_calendar.table import table
from course_calendar.variables_yaml import variables_yaml
from course_calendar.week_readings import week_readings
from course_calendar.week_topics import week_topics


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="fail if a generated file is stale")
    args = parser.parse_args(argv)

    data = yaml.safe_load(DATA.read_text())
    dates, rows, spans, taught, weekly, labs = collect(data)
    check_readings(data)
    check_lab_sections(data, dates, taught)
    check_homework_gap(data, dates, taught)
    exam_links = {e["id"]: f"syllabus.qmd#{e['id']}" for e in data.get("exams") or []}
    titles = class_titles(data)
    agenda_links = {agenda_id(day): f"agendas.qmd#{agenda_id(day)}"
                    for day, _, agenda in titles if agenda}
    links = {**(data.get("links") or {}), **exam_links, **agenda_links}
    calendar = table(rows, links)
    check_links(calendar, links, exam_links)
    check_lab_due(dates)
    check_schedule(SCHEDULE.read_text(), links, weekly)
    outputs = {
        TABLE: calendar,
        AGENDAS: agendas(titles, links),
        COVERAGE: coverage(data, dates, taught),
        DATES: dates_yaml(dates),
        READINGS: homework_readings(data, dates, taught, labs),
        VARIABLES: variables_yaml(dates, spans, week_readings(data, weekly)),
        WEEK_TOPICS: week_topics(data, weekly),
    }
    stale = []
    for path, text in outputs.items():
        if path.exists() and path.read_text() == text:
            continue
        if args.check:
            stale.append(path.relative_to(ROOT))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
            print(f"wrote {path.relative_to(ROOT)}")
    if stale:
        sys.exit("Stale, run `python3 tools/calendar.py`: " + ", ".join(map(str, stale)))


if __name__ == "__main__":
    main()
