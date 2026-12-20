"""Fail on a reading for a link no one defines, or a source no one names."""

import re


def check_readings(data):
    """Fail on a reading for a link no one defines, or a source no one names."""
    links = data.get("links") or {}
    for source, book in (data.get("reading-sources") or {}).items():
        missing = {"name", "book", "unit"} - set(book)
        if missing:
            raise ValueError(f"reading-sources.{source}: needs {sorted(missing)}")
    sources = set(data.get("reading-sources") or {})
    for name, entry in (data.get("readings") or {}).items():
        if name not in links:
            raise ValueError(f"readings: no link named {name!r}")
        unknown = set(entry) - sources - {"title"}
        if unknown:
            raise ValueError(f"readings.{name}: unknown sources {sorted(unknown)}")
        if not entry.get("title"):
            raise ValueError(f"readings.{name}: needs the chapter's title")
        for source in set(entry) & sources:
            for s in entry[source]:
                # An unquoted 2.10 would load as the float 2.1.
                if not (isinstance(s, int) or (isinstance(s, str) and re.fullmatch(r"\d+(\.\d+)*", s))):
                    raise ValueError(f"readings.{name}.{source}: write {s!r} as a quoted "
                                     "section such as \"2.1\" or a chapter number")
