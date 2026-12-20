"""The other_courses() step of tools/course_connections.py."""

from .config import BANNER, HEADER


def other_courses(d):
    lines = [f"<!-- {HEADER} -->", ""]
    for name in d["other_requires_305"]:
        subj, num = name.split()[:2]
        url = BANNER.format(term=d["banner_term"], subj=subj, num=num)
        lines.append(f"- [{name}]({url})")
    return "\n".join(lines) + "\n"
