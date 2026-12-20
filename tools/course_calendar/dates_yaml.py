"""The text of data/dates.yml: every keyed date in ISO form."""

from .config import HEADER


def dates_yaml(dates):
    lines = [f"# {HEADER}", "dates:"]
    lines += [f"  {key}: {day.isoformat()}" for key, day in dates.items()]
    return "\n".join(lines) + "\n"
