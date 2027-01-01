"""The Calendar page's grid table, with the link definitions its cells use."""

import re

from .cell_lines import cell_lines
from .config import COLUMNS, DAY_WIDTH, FIRST_WIDTH, HEADER
from .pull_modules import pull_modules
from .row_text import row_text


def table(rows, links):
    widths = [FIRST_WIDTH] + [DAY_WIDTH] * len(COLUMNS)
    rule = "+" + "+".join("-" * w for w in widths) + "+"
    head_rule = "+" + "+".join(":" + "=" * (w - 1) for w in widths) + "+"
    span = sum(widths[1:]) + len(widths) - 2
    out = [f"<!-- {HEADER} -->", "", rule]
    out += row_text([[""]] + [[h] for _, h, _ in COLUMNS], widths)
    out.append(head_rule)
    for label, dates, cells in rows:
        first = [label, "", dates]
        if cells and isinstance(cells[0], list):
            cells, modules = pull_modules(cells)
            if modules:
                first += ["", *cell_lines([" ".join(modules)], FIRST_WIDTH)]
            out += row_text([first] + [cell_lines(c, w) for c, w in zip(cells, widths[1:])], widths)
            out.append(rule)
        else:
            out += row_text([first, cell_lines(cells, span)], [FIRST_WIDTH, span])
            out.append("+" + "-" * FIRST_WIDTH + "+" + "-" * span + "+")
    out.append("")
    # Define only the names the cells use; data/calendar.yml's links also serve the exams' covers.
    used = set(re.findall(r"\]\[([^\]]+)\]", "\n".join(out)))
    out += [f"[{name}]: {url}" for name, url in links.items() if name in used]
    return "\n".join(out) + "\n"
