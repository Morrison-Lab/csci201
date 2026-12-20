"""Tests for tools/outcomes.py: validating outcomes and writing the list."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import outcomes  # noqa: E402

MODULES = {"sets", "growth"}


def outcome(key, text="A basic understanding of sets.", modules=("sets",)):
    return {"key": key, "text": text, "modules": list(modules)}


class TestValidate(unittest.TestCase):
    """Malformed outcomes are refused, not written."""

    def test_valid(self):
        items = [outcome("sets"), outcome("growth", modules=["growth"])]
        self.assertEqual(outcomes.validate(items, MODULES), items)

    def test_no_outcomes(self):
        with self.assertRaisesRegex(ValueError, "no outcomes"):
            outcomes.validate([], MODULES)

    def test_repeated_key(self):
        with self.assertRaisesRegex(ValueError, "twice"):
            outcomes.validate([outcome("sets"), outcome("sets")], MODULES)

    def test_bad_key(self):
        with self.assertRaisesRegex(ValueError, "lower-case"):
            outcomes.validate([outcome("Sets Outcome")], MODULES)

    def test_empty_text(self):
        with self.assertRaisesRegex(ValueError, "no text"):
            outcomes.validate([outcome("sets", text="  ")], MODULES)

    def test_no_module(self):
        with self.assertRaisesRegex(ValueError, "no module"):
            outcomes.validate([outcome("sets", modules=[])], MODULES)

    def test_unknown_module(self):
        with self.assertRaisesRegex(ValueError, "counting"):
            outcomes.validate([outcome("sets", modules=["counting"])], MODULES)


class TestRender(unittest.TestCase):
    """The list keeps each outcome's line breaks and breaks slides by three."""

    def test_continuation_lines_are_indented(self):
        text = outcomes.render([outcome("sets", text="First line,\nsecond line.")])
        self.assertIn("- First line,\n  second line.\n", text)

    def test_slide_break_after_every_three(self):
        items = [outcome(f"o{index}") for index in range(7)]
        text = outcomes.render(items)
        self.assertEqual(text.count("{{< slidebreak >}}"), 2)
        self.assertEqual(text.count("\n- "), 7)

    def test_no_trailing_slide_break(self):
        text = outcomes.render([outcome(f"o{index}") for index in range(3)])
        self.assertNotIn("slidebreak", text)

    def test_header_comment(self):
        self.assertTrue(outcomes.render([outcome("sets")]).startswith(f"<!-- {outcomes.HEADER} -->"))


class TestRepositoryData(unittest.TestCase):
    """The committed data file is valid."""

    def test_committed_outcomes_validate(self):
        import yaml

        data = yaml.safe_load(outcomes.DATA.read_text(encoding="utf-8"))["outcomes"]
        connections = yaml.safe_load(outcomes.CONNECTIONS.read_text(encoding="utf-8"))
        module_ids = {module["id"] for module in connections["modules"]}
        outcomes.validate(data, module_ids)


if __name__ == "__main__":
    unittest.main()
