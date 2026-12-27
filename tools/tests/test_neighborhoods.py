"""Tests for tools/connections/neighborhoods.py: text beside each diagram."""

import json
import sys
import unittest
from pathlib import Path

import yaml

# The tools directory goes last on the path, so its calendar.py script
# does not shadow the standard library's calendar module.
sys.path.append(str(Path(__file__).resolve().parent.parent))

from connections.config import DATA  # noqa: E402
from connections.neighborhoods import neighborhoods  # noqa: E402


class TestNeighborhoods(unittest.TestCase):
    """Every diagram has a key and a text alternative (qwt#259)."""

    @classmethod
    def setUpClass(cls):
        text = Path(DATA).read_text(encoding="utf-8")
        cls.data = json.loads(neighborhoods(yaml.safe_load(text)))

    def test_every_diagram_has_its_texts(self):
        for field in ("key", "alt"):
            for side in ("before", "after"):
                with self.subTest(field=field, side=side):
                    self.assertEqual(self.data[field][side].keys(), self.data[side].keys())

    def test_alt_names_the_side(self):
        words = {"before": "They build on: ", "after": "They are built on by: "}
        for side, phrase in words.items():
            for page, alt in self.data["alt"][side].items():
                with self.subTest(side=side, page=page):
                    self.assertIn(phrase, alt)


if __name__ == "__main__":
    unittest.main()
