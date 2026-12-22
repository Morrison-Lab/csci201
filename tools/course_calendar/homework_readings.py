"""Return data/readings.json: each homework's chapters and optional book sections."""

import json

from .config import HEADER
from .merged_sections import merged_sections


def homework_readings(data, dates, taught, labs):
    """Return data/readings.json: each homework's chapters and optional book sections.

    JSON, so the homework in mcsg reads it with Python's standard library alone.
    Each chapter a homework covers must be linked by a class on or before its due date,
    or by name in a lab: a lab's link to one section does not stand for its whole page.
    """
    links = data.get("links") or {}
    readings = data.get("readings") or {}
    sources = data.get("reading-sources") or {}
    out = {"generated": HEADER, "homework": {}}
    for hw in data.get("homework") or []:
        where = f"homework: {hw['name']}"
        if hw["due"] not in dates:
            raise ValueError(f"{where}: no dated item has key {hw['due']!r}")
        due = dates[hw["due"]]
        # A page counts as taught once a class links it or any section of it.
        before = {links[n].split("#")[0] for day, n in taught if day <= due}
        in_labs = {n for day, n in labs if day <= due}
        notes = []
        for name in hw["covers"]:
            if name not in readings:
                raise ValueError(f"{where}: no reading for {name!r}")
            if links[name].split("#")[0] not in before and name not in in_labs:
                raise ValueError(f"{where}: covers {name!r}, which no class or lab before {due} links")
            notes.append({"title": readings[name]["title"], "url": links[name]})
        books = {s: f"{sources[s]['name']}, {sources[s]['book']}: {parts}"
                 for s, parts in merged_sections(hw["covers"], data)}
        out["homework"][hw["id"]] = {"name": hw["name"], "notes": notes, "books": books}
    return json.dumps(out, indent=2, ensure_ascii=False) + "\n"
