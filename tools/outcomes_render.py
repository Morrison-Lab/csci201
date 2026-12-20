"""Build the Markdown list of course outcomes that the syllabus includes."""

from outcomes_bullet import bullet
from outcomes_config import HEADER, OUTCOMES_PER_SLIDE


def render(outcomes):
    """Return the Markdown list the syllabus includes."""
    lines = [f"<!-- {HEADER} -->", ""]
    for index, outcome in enumerate(outcomes):
        if index and index % OUTCOMES_PER_SLIDE == 0:
            lines += ["", "{{< slidebreak >}}", ""]
        lines.append(bullet(outcome["text"]))
    return "\n".join(lines) + "\n"
