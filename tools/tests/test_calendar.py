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


class TestCollect(unittest.TestCase):
    """Links in the calendar's cells."""

    def test_lab_link_is_taught_on_friday_but_not_in_the_schedule(self):
        data = {"term": {"first-day": dt.date(2027, 1, 5), "last-day": dt.date(2027, 3, 19)},
                "weeks": [{"start": dt.date(2027, 1, 10), "mon": ["[Sets][sets]"], "lab": ["[Recursion][rec]"]}]}
        _, _, _, taught, weekly = course_calendar.collect(data)
        self.assertIn(("2027-01-15", "rec"), [(str(day), name) for day, name in taught])
        self.assertEqual(weekly, {"w1": ["sets"]})


if __name__ == "__main__":
    unittest.main()
