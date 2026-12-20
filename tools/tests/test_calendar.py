"""Tests for tools/calendar.py: joining lists with the serial comma (csci201#215)."""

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


if __name__ == "__main__":
    unittest.main()
