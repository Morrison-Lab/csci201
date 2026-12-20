#!/usr/bin/env python3
"""Write the syllabus's list of course outcomes from data/outcomes.yml.

data/outcomes.yml is the one place the course outcomes are written,
each with a key that other repositories use and the modules that teach it.
This script writes chapters/_subfiles/syllabus/_outcomes.qmd,
the bulleted list the syllabus includes,
with a slide break after every OUTCOMES_PER_SLIDE outcomes.
It fails on a repeated key, an empty text, or a module id
that data/course-connections.yml does not define.
Its helpers live one function per file beside it
(outcomes_validate.py, outcomes_render.py, outcomes_bullet.py),
with the shared paths in outcomes_config.py.

Run from the repository root:

    python3 tools/outcomes.py
"""

import sys

import yaml

from outcomes_config import CONNECTIONS, DATA, HEADER, LIST  # noqa: F401
from outcomes_render import render
from outcomes_validate import validate


def main():
    """Validate data/outcomes.yml and write the list."""
    outcomes = yaml.safe_load(DATA.read_text(encoding="utf-8"))["outcomes"]
    connections = yaml.safe_load(CONNECTIONS.read_text(encoding="utf-8"))
    module_ids = {module["id"] for module in connections["modules"]}
    try:
        validate(outcomes, module_ids)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    LIST.write_text(render(outcomes), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
