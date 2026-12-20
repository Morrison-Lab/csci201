"""Metadata for chapters/calendar.qmd: each module's number, by id."""

from .config import HEADER


def module_numbers(d):
    """Metadata for chapters/calendar.qmd: each module's number, by id.
    module-tags.lua turns the calendar's `[sets]{.module}` into a link to the
    module diagram labeled with that number, so the calendar takes the numbers
    from the data instead of repeating them.
    (A shortcode such as `var` would not do: Quarto lengthens a line that holds
    one before Pandoc reads it, which breaks the calendar's grid table.)"""
    lines = [f"# {HEADER}", "module-numbers:"]
    for m in sorted(d["modules"], key=lambda m: m["number"]):
        lines.append(f'  {m["id"]}: {m["number"]}')
    return "\n".join(lines) + "\n"
