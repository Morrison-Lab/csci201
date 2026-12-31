"""Tests for tools/calendar.py: joining lists with the serial comma (csci201#215)."""

import datetime as dt
import sys
import unittest
from pathlib import Path

# The functions live in the tools/course_calendar package (csci201#208).
# The tools directory goes last on the path, so its calendar.py script
# does not shadow the standard library's calendar module.
sys.path.append(str(Path(__file__).resolve().parent.parent))

import course_calendar  # noqa: E402


class TestJoinAnd(unittest.TestCase):
    """Lists of one, two, and three or more items."""

    def test_one(self):
        self.assertEqual(course_calendar.join_and(["4.2"]), "4.2")

    def test_two(self):
        self.assertEqual(course_calendar.join_and(["3", "18"]), "3 and 18")

    def test_three_has_serial_comma(self):
        self.assertEqual(course_calendar.join_and(["a", "b", "c"]), "a, b, and c")


class TestCompress(unittest.TestCase):
    """Section lists, with runs written as ranges."""

    def test_docstring_example(self):
        got = course_calendar.compress({"2.1", "2.2", "2.3", "3.1", "4.2"})
        self.assertEqual(got, "2.1--2.3, 3.1, and 4.2")

    def test_two_runs_have_no_comma(self):
        self.assertEqual(course_calendar.compress({"5.6", "5.7", "11.1"}), "5.6--5.7 and 11.1")



class TestCheckSchedule(unittest.TestCase):
    """The syllabus's hand-written schedule against the calendar's weeks."""

    MCS = "https://morrison-lab.github.io/mcs/chapters/"
    LINKS = {"sets": MCS + "sets.html#sec-sets", "ind": MCS + "induction.html", "syl": "syllabus.qmd"}

    def row(self, week, name):
        return f"| [{week}](calendar.qmd#week-{week}) | Jan 5 | [x]({self.MCS}{name}.html#sec-x) | Lab | Epp |\n"

    def test_matching_weeks_pass(self):
        schedule = self.row(1, "sets") + self.row(2, "induction")
        course_calendar.check_schedule(schedule, self.LINKS, {"w1": ["syl", "sets"], "w2": ["ind"]})

    def test_topic_in_the_wrong_week_is_an_error(self):
        schedule = self.row(1, "induction") + self.row(2, "induction")
        with self.assertRaisesRegex(ValueError, "w1 differs.*only the schedule links .*induction"):
            course_calendar.check_schedule(schedule, self.LINKS, {"w1": ["sets"], "w2": ["ind"]})

    def test_page_left_out_of_the_schedule_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "only the calendar links .*induction"):
            course_calendar.check_schedule(self.row(1, "sets"), self.LINKS, {"w1": ["sets", "ind"]})

    def test_missing_row_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "no row for .*w2"):
            course_calendar.check_schedule(self.row(1, "sets"), self.LINKS, {"w1": ["sets"], "w2": ["ind"]})


class TestLabReadings(unittest.TestCase):
    """A homework may list the one section a lab links, but not its whole page."""

    PAGE = "https://morrison-lab.github.io/mcs/chapters/recursion.html"
    DATA = {
        "term": {"first-day": dt.date(2027, 1, 5), "last-day": dt.date(2027, 3, 19)},
        "links": {"rec": PAGE, "recrkt": PAGE + "#sec-racket-recursion"},
        "readings": {"rec": {"title": "Recursion"}, "recrkt": {"title": "Recursion in Racket"}},
        "weeks": [{"start": dt.date(2027, 1, 10), "lab": ["Lab 2: [recursion][recrkt]"],
                   "fri": [{"text": "Homework due", "key": "due"}]}],
    }

    def readings(self, name):
        data = {**self.DATA, "homework": [{"name": "Homework 2", "id": "hw", "due": "due", "covers": [name]}]}
        dates, _, _, taught, weekly, labs = course_calendar.collect(data)
        self.assertEqual(weekly, {"w1": []})
        return course_calendar.homework_readings(data, dates, taught, labs)

    def test_section_a_lab_links_is_allowed(self):
        self.assertIn("Recursion in Racket", self.readings("recrkt"))

    def test_whole_page_needs_a_class(self):
        with self.assertRaisesRegex(ValueError, "covers 'rec', which no class or lab"):
            self.readings("rec")



class TestCheckLabSections(unittest.TestCase):
    """A homework's dates give both lab sections a lab on its topics, or neither."""

    TOPIC = "https://morrison-lab.github.io/dsc/chapters/graph-search.html"

    def check(self, topic_day, due_day):
        """Teach one topic in week 1 on `topic_day`, and set the homework due in week 2 on `due_day`."""
        weeks = [{"start": dt.date(2027, 2, 21), "lab": ["Lab 8"], topic_day: ["[Search][gsearch]"]},
                 {"start": dt.date(2027, 2, 28), "lab": ["Lab 9"], due_day: [{"text": "Due", "key": "due"}]}]
        data = {"term": {"first-day": dt.date(2027, 1, 5), "last-day": dt.date(2027, 3, 19)},
                "links": {"gsearch": self.TOPIC}, "weeks": weeks,
                "homework": [{"name": "Homework 5", "id": "hw", "due": "due", "covers": ["gsearch"]}]}
        dates, _, _, taught, _, _ = course_calendar.collect(data)
        course_calendar.check_lab_sections(data, dates, taught)

    def test_friday_topic_due_wednesday_helps_one_section(self):
        with self.assertRaisesRegex(ValueError, "Homework 5.*only the Friday lab section"):
            self.check("fri", "wed")

    def test_friday_topic_due_friday_helps_both(self):
        self.check("fri", "fri")

    def test_wednesday_topic_due_wednesday_helps_both(self):
        self.check("wed", "wed")


class TestCheckHomeworkGap(unittest.TestCase):
    """A homework is due at least four days after its last new topic."""

    TOPIC = "https://morrison-lab.github.io/dsc/chapters/graph-search.html"

    def check(self, topic_day, due_day, due_week=2):
        """Teach one topic in week 1 on `topic_day`.

        Set the homework due in week `due_week` on `due_day`.
        """
        weeks = [
            {"start": dt.date(2027, 2, 21), topic_day: ["[Search][gsearch]"]},
            {"start": dt.date(2027, 2, 28)},
        ]
        due = {"text": "Due", "key": "due"}
        weeks[due_week - 1].setdefault(due_day, []).append(due)
        homework = {
            "name": "Homework 5",
            "id": "hw",
            "due": "due",
            "covers": ["gsearch"],
        }
        data = {
            "term": {
                "first-day": dt.date(2027, 1, 5),
                "last-day": dt.date(2027, 3, 19),
            },
            "links": {"gsearch": self.TOPIC},
            "weeks": weeks,
            "homework": [homework],
        }
        dates, _, _, taught, _, _ = course_calendar.collect(data)
        course_calendar.check_homework_gap(data, dates, taught)

    def test_friday_topic_due_monday_fails(self):
        with self.assertRaisesRegex(ValueError, "Homework 5.*only 3 day"):
            self.check("fri", "mon")

    def test_monday_topic_due_friday_passes(self):
        self.check("mon", "fri", due_week=1)

    def test_monday_topic_due_wednesday_same_week_fails(self):
        with self.assertRaisesRegex(ValueError, "only 2 day"):
            self.check("mon", "wed", due_week=1)

    def test_friday_topic_due_next_friday_passes(self):
        self.check("fri", "fri")


class TestCheckLabDue(unittest.TestCase):
    """Each lab's due dates give both sections the same time."""

    def check(self, **friday):
        """Check Lab 1, due Monday, with the Friday section's date if given."""
        dates = {"lab-1-due": dt.date(2027, 1, 11),
                 "homework-1-due": dt.date(2027, 1, 20)}
        if "day" in friday:
            dates["lab-1-due-13746"] = dt.date(2027, 1, friday["day"])
        course_calendar.check_lab_due(dates)

    def test_one_day_later_passes(self):
        self.check(day=12)

    def test_same_day_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "lab-1-due.*0 days after"):
            self.check(day=11)

    def test_missing_friday_date_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "no lab-1-due-13746"):
            self.check()


if __name__ == "__main__":
    unittest.main()
