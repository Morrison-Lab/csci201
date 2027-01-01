"""The Calendar page's schedule table, with the link definitions it uses."""

import re

from .cell_lines import cell_lines
from .config import HEADER, SCHEDULE_COLUMNS
from .joined_lines import joined_lines
from .pull_modules import pull_modules
from .row_text import row_text


def table(rows, links):
    """Return the table: a line per week, then a row per class day or lab."""
    widths = [w for _, w in SCHEDULE_COLUMNS]
    rule = "+" + "+".join("-" * w for w in widths) + "+"
    head_rule = "+" + "+".join(":" + "=" * (w - 1) for w in widths) + "+"
    full = sum(widths) + len(widths) - 1
    out = [f"<!-- {HEADER} -->", "", rule]
    out += row_text([[head] for head, _ in SCHEDULE_COLUMNS], widths)
    out.append(head_rule)
    for label, dates, days in rows:
        head = f"{label}, {dates}"
        if not isinstance(days[0], tuple):  # finals week: one cell of text
            out += row_text([cell_lines([head, *days], full)], [full])
            out.append("+" + "-" * full + "+")
            continue
        bare, modules = pull_modules([parts[0] for _, parts in days])
        out += row_text([cell_lines([" ".join([head, *modules])], full)],
                        [full])
        out.append(rule)
        for (day, (_, *rest)), topics in zip(days, bare, strict=True):
            cells = [joined_lines(items, width)
                     for items, width in zip([topics, *rest], widths[1:],
                                             strict=True)]
            out += row_text([[day.replace(" ", "\\ ")], *cells], widths)
            out.append(rule)
    out.append("")
    # Define only the names the cells use;
    # data/calendar.yml's links also serve the exams' covers.
    used = set(re.findall(r"\]\[([^\]]+)\]", "\n".join(out)))
    out += [f"[{name}]: {url}" for name, url in links.items() if name in used]
    return "\n".join(out) + "\n"
