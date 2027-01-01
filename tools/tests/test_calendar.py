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



class TestTitles(unittest.TestCase):
    """A day's title heads its cell, and links to its agenda when it has one."""

    def data(self, **fields):
        return {
            "term": {"first-day": dt.date(2027, 1, 5),
                     "last-day": dt.date(2027, 3, 19)},
            "links": {"sets": "https://example.org/sets.html"},
            "weeks": [{"start": dt.date(2027, 1, 3),
                       "wed": [{"title": "Why sets?", **fields},
                               "[Sets][sets]"]}],
        }

    def first_item(self, data):
        _, rows, _, taught, _, _ = course_calendar.collect(data)
        self.assertEqual([name for _, name in taught], ["sets"])
        day, (topics, due, out) = rows[0][2][0]
        self.assertEqual((day, due, out), ("Wed, Jan 6", [], []))
        return topics[0]

    def test_title_alone_is_not_a_link(self):
        self.assertEqual(self.first_item(self.data()), "***Why sets?***")

    def test_title_with_agenda_links_to_it(self):
        self.assertEqual(self.first_item(self.data(agenda=["Vote"])),
                         "***[Why sets?][january-6]***")

    def test_agenda_page(self):
        data = self.data(agenda=["Vote", "[Sets][sets]"])
        got = course_calendar.agendas(
            course_calendar.class_titles(data), data["links"])
        self.assertIn("# Wednesday, January 6 {#january-6}", got)
        self.assertIn("**Why sets?**", got)
        self.assertIn("2. [Sets](https://example.org/sets.html)", got)

    def test_day_without_agenda_is_left_out(self):
        titles = course_calendar.class_titles(self.data())
        self.assertNotIn("Why sets?", course_calendar.agendas(titles, {}))

    def test_unknown_link_is_an_error(self):
        titles = course_calendar.class_titles(self.data(agenda=["[X][x]"]))
        with self.assertRaisesRegex(ValueError, "no link named"):
            course_calendar.agendas(titles, {})

    def test_misspelled_agenda_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "unknown title fields"):
            course_calendar.collect(self.data(agena=["Vote"]))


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
    """Homework comes at least 4 days after its last topic, or says why not."""

    LINKS = {"first": "https://example.org/first.html",
             "last": "https://example.org/last.html",
             "last-section": "https://example.org/last.html#sec-part"}
    DUE = dt.date(2027, 2, 12)

    def check(self, gap, covers=("first", "last"), **fields):
        """Teach the last topic `gap` days before the homework is due."""
        last = self.DUE - dt.timedelta(days=gap)
        taught = [(dt.date(2027, 1, 6), "first"), (last, "last")]
        homework = {"name": "Homework 4", "due": "due",
                    "covers": list(covers), **fields}
        course_calendar.check_homework_gap(
            {"links": self.LINKS, "homework": [homework]},
            {"due": self.DUE}, taught)

    def test_three_days_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "Homework 4.*3 days later"):
            self.check(3)

    def test_four_days_pass(self):
        self.check(4)

    def test_a_reason_allows_a_short_gap(self):
        self.check(0, **{"short-gap": "the midterm comes next"})

    def test_a_reason_with_a_long_gap_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "remove its `short-gap`"):
            self.check(4, **{"short-gap": "the midterm comes next"})

    def test_a_section_link_counts_for_its_page(self):
        with self.assertRaisesRegex(ValueError, "0 days later"):
            self.check(0, covers=["last-section"])

    def test_a_topic_the_homework_does_not_cover_is_ignored(self):
        self.check(0, covers=["first"])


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


class TestScheduleRows(unittest.TestCase):
    """Each class day is a row, and an item's key picks its column."""

    def test_key_picks_the_column(self):
        columns = {"lab-1-due": "due", "syllabus-quiz": "due",
                   "mid-quarter-survey-close": "due",
                   "homework-1-release": "out", "worksheet-25": "out",
                   "mid-quarter-survey-open": "out",
                   "midterm-1": "class", None: "class"}
        for key, column in columns.items():
            with self.subTest(key=key):
                self.assertEqual(
                    course_calendar.column_of({"key": key}), column)

    def test_lab_label_names_both_days(self):
        label = course_calendar.day_label
        self.assertEqual(label(dt.date(2027, 1, 3), None), "Jan 7 or 8")
        self.assertEqual(
            label(dt.date(2027, 4, 25), None), "Apr 29 or 30")
        self.assertEqual(
            label(dt.date(2027, 3, 28), None), "Apr 1 or 2")
        self.assertEqual(
            label(dt.date(2027, 9, 26), None), "Sep 30 or Oct 1")

    def test_items_share_one_paragraph(self):
        self.assertEqual(
            course_calendar.joined_lines(["one", "two"], 20),
            ["one\\", "two"])


class TestPullModules(unittest.TestCase):
    """A week's module tags leave its cells, and each is listed once."""

    def test_tags_are_pulled_once_in_order(self):
        cells = [["[Sets][sets] [sets]{.module}", "**Lab 1 due**"],
                 [],
                 ["[Logic][prop] [logic]{.module}",
                  "[Subsets][subs] [sets]{.module}"]]
        bare, modules = course_calendar.pull_modules(cells)
        self.assertEqual(
            bare, [["[Sets][sets]", "**Lab 1 due**"], [],
                   ["[Logic][prop]", "[Subsets][subs]"]])
        self.assertEqual(modules, ["[sets]{.module}", "[logic]{.module}"])

    def test_no_tags_leaves_cells_alone(self):
        cells = [["**Midterm 1**"]]
        self.assertEqual(course_calendar.pull_modules(cells), (cells, []))


if __name__ == "__main__":
    unittest.main()
