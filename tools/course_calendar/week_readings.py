"""Return each week's optional book sections, for the syllabus's schedule."""

from .merged_sections import merged_sections


def week_readings(data, weekly):
    """Return each week's optional book sections, for the syllabus's schedule.

    A chapter's sections are listed in the first week whose classes link it,
    and a section two chapters share only in the first of those weeks.
    """
    readings = data.get("readings") or {}
    sources = data.get("reading-sources") or {}
    seen = set()
    shown = {}  # book -> sections an earlier week already lists
    out = {}
    for week, names in weekly.items():
        new = [n for n in dict.fromkeys(names) if n in readings and n not in seen]
        seen.update(new)
        out[week] = "; ".join(f"{sources[s]['name']} {parts}"
                              for s, parts in merged_sections(new, data, shown))
    return out
