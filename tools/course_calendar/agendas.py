"""The Agendas page's days: each one's title, date, and numbered agenda."""

from .agenda_id import agenda_id
from .config import HEADER, LINK_REF
from .long_day import long_day


def agendas(titles, links):
    """Return the Agendas page's days, from the output of class_titles.

    A day with a title and no agenda is left out.
    """
    out = [f"<!-- {HEADER} -->"]
    for day, title, agenda in titles:
        if not agenda:
            continue
        names = {name for text in agenda for name in LINK_REF.findall(text)}
        unknown = sorted(names - set(links))
        if unknown:
            raise ValueError(f"agenda of {day}: no link named {unknown}")
        out += ["", f"# {long_day(day)} {{#{agenda_id(day)}}}", "",
                f"**{title}**", ""]
        for n, item in enumerate(agenda, start=1):
            text = LINK_REF.sub(lambda m: f"]({links[m.group(1)]})", item)
            out.append(f"{n}. {text}")
    return "\n".join(out) + "\n"
