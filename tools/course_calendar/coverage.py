"""Return the syllabus's list of what each exam covers, checking it against the calendar."""

from .config import COVERS_ALLOW, HEADER, LINK_REF
from .join_and import join_and
from .page import page


def coverage(data, dates, taught):
    """Return the syllabus's list of what each exam covers, checking it against the calendar.

    Each page an exam covers must be linked by a class on or before the exam's first date,
    so moving an exam or a topic cannot leave an exam covering what has not been taught.
    """
    links = data.get("links") or {}
    lines = [f"<!-- {HEADER} -->"]
    ids = set()
    for exam in data.get("exams") or []:
        where = f"exams: {exam['name']}"
        if exam["id"] in ids or exam["id"] in links:
            raise ValueError(f"{where}: id {exam['id']!r} is used twice")
        ids.add(exam["id"])
        missing = [k for k in exam["keys"] if k not in dates]
        if missing:
            raise ValueError(f"{where}: no dated item has key {missing}")
        first = min(dates[k] for k in exam["keys"])
        before = {page(links[n]) for day, n in taught if day <= first and n in links}
        parts = []
        for text in exam["covers"]:
            for name in LINK_REF.findall(text):
                if name not in links:
                    raise ValueError(f"{where}: no link named {name!r}")
                if page(links[name]) not in before:
                    raise ValueError(f"{where}: covers {links[name]}, "
                                     f"which no class before {first} links")
            parts.append(LINK_REF.sub(lambda m: f"]({links[m.group(1)]})", text))
        listed = join_and(parts)
        lines.append(f"- []{{#{exam['id']}}}{exam['name']} covers {listed}.{COVERS_ALLOW}")
    return "\n".join(lines) + "\n"
