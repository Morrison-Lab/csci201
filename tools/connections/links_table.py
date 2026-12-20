"""The table of every topic link: its two topics, its basis and its reason."""

from .config import HEADER
from .expand_links import expand_links
from .topic_url import topic_url


def links_table(d):
    by_course = {c["id"]: c for c in d["courses"]}
    by_topic = {t["id"]: t for t in d["topics"]}

    def cell(tid):
        t = by_topic[tid]
        c = by_course[t["course"]]
        url = topic_url(d, t)
        name = f'{c["code"]}: {t["label"]}'
        return f"[{name}]({url})" if url else name

    rows = [
        f"<!-- {HEADER} -->",
        "",
        "| From | To | Basis | Why |",
        "|:-----|:---|:------|:----|",
    ]
    for link in expand_links(d):
        rows.append(
            f'| {cell(link["from"])} | {cell(link["to"])} | {link["basis"]} | {link.get("why", "")} |'
        )
    return "\n".join(rows) + "\n"
