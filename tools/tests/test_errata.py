"""Tests for tools/errata.py: parsing errata lines and writing the table."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import errata  # noqa: E402

PR = "https://github.com/Morrison-Lab/mcs/pull/12"
PAGE = "https://morrison-lab.github.io/mcs/chapters/sets.html#def-subset"


class TestParseBody(unittest.TestCase):
    """Errata lines in a pull request's description."""

    def test_one_line(self):
        body = f"Fixes the subset definition.\n\nErrata: [Sets]({PAGE}): the definition said proper subset.\n"
        rows = errata.Errata.parse_body(body, PR)
        self.assertEqual(
            rows,
            [
                {
                    "page_title": "Sets",
                    "page_url": PAGE,
                    "change": "the definition said proper subset.",
                    "pr_url": PR,
                }
            ],
        )

    def test_two_lines(self):
        body = f"Errata: [Sets]({PAGE}): one.\nErrata: [Sets]({PAGE}): two.\n"
        self.assertEqual(len(errata.Errata.parse_body(body, PR)), 2)

    def test_no_line_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "no 'Errata"):
            errata.Errata.parse_body("A fix with no errata line.", PR)

    def test_malformed_line_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "malformed"):
            errata.Errata.parse_body("Errata: the subset page was wrong.", PR)

    def test_page_off_the_course_sites_is_an_error(self):
        body = "Errata: [Sets](https://example.com/sets.html): one.\n"
        with self.assertRaisesRegex(ValueError, "malformed"):
            errata.Errata.parse_body(body, PR)


class TestRowsAndTable(unittest.TestCase):
    """Rows from searched pull requests, and the Markdown table."""

    @staticmethod
    def item(number, merged, change):
        return {
            "html_url": f"https://github.com/Morrison-Lab/mcs/pull/{number}",
            "body": f"Errata: [Sets]({PAGE}): {change}",
            "pull_request": {"merged_at": merged},
        }

    def test_newest_first_and_unmerged_skipped(self):
        items = [
            self.item(1, "2027-01-10T00:00:00Z", "older."),
            self.item(2, "2027-02-01T00:00:00Z", "newer."),
            self.item(3, None, "never merged."),
        ]
        rows = errata.Errata.rows_from_items(items)
        self.assertEqual([row["change"] for row in rows], ["newer.", "older."])
        self.assertEqual(rows[0]["date"], "2027-02-01")

    def test_empty_table(self):
        self.assertIn("No page has been corrected yet.", errata.Errata.table([]))

    def test_table_row_escapes_pipes(self):
        rows = errata.Errata.rows_from_items(
            [self.item(7, "2027-01-10T00:00:00Z", "$|x|$ was $x$.")]
        )
        table = errata.Errata.table(rows)
        self.assertIn("$\\|x\\|$ was $x$.", table)
        self.assertIn("[mcs#7](https://github.com/Morrison-Lab/mcs/pull/7)", table)

    def test_table_has_a_numbered_caption(self):
        rows = [
            {
                "date": "2026-12-20",
                "page_title": "Sets",
                "page_url": "https://morrison-lab.github.io/mcs/chapters/sets.html",
                "change": "fixed a typo.",
                "pr_url": "https://github.com/Morrison-Lab/mcs/pull/7",
            }
        ]
        lines = errata.Errata.table(rows).splitlines()
        self.assertEqual(lines[2], "::: {#tbl-errata}")
        self.assertEqual(lines[-3], errata.CAPTION)
        self.assertEqual(lines[-1], ":::")


if __name__ == "__main__":
    unittest.main()
