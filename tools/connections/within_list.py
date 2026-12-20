"""The reasons for the links inside CSCI 201, one bullet per link entry, grouped by module."""

from .config import HEADER
from .as_list import as_list
from .this_course import this_course
from .topic_url import topic_url


def within_list(d):
    """One bullet per link entry inside CSCI 201 that has a `why`, grouped by
    the module of its earlier topic; an entry that names several topics at
    one end stays one bullet, so its reason is stated once."""
    by_topic = {t["id"]: t for t in d["topics"]}
    this = this_course(d)

    def names(ends):
        linked = [f'[{by_topic[t]["label"]}]({topic_url(d, by_topic[t])})' for t in as_list(ends)]
        return linked[0] if len(linked) == 1 else ", ".join(linked[:-1]) + " and " + linked[-1]

    entries = [l for l in d["links"] if l.get("why")
               and all(by_topic[t]["course"] == this
                       for t in as_list(l["from"]) + as_list(l["to"]))]
    lines = [f"<!-- {HEADER} -->"]
    # Grouped by thread, then module, so no heading has too many siblings.
    for th in d["threads"]:
        lines += ["", f'### {th["label"]}']
        for m in d["modules"]:
            if m["thread"] != th["id"]:
                continue
            mine = [l for l in entries if by_topic[as_list(l["from"])[0]]["module"] == m["id"]]
            if not mine:
                continue
            lines += ["", f'#### From {m["label"]}', ""]
            for l in mine:
                why = l["why"][0].upper() + l["why"][1:]
                lines.append(f'- {names(l["from"])} to {names(l["to"])}: {why}.')
    return "\n".join(lines) + "\n"
