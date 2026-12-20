"""The text of _variables.yml: each date long and short, each week's days and readings."""

from .config import HEADER
from .long_day import long_day
from .short_day import short_day
from .yaml_str import yaml_str


def variables_yaml(dates, spans, week_reading):
    lines = [f"# {HEADER}", "dates:"]
    for key, day in dates.items():
        lines += [f"  {key}:", f'    long: "{long_day(day)}"', f'    short: "{short_day(day)}"']
    lines.append("weeks:  # each week's class days, as {{< var weeks.w4.days >}}")
    for key, span in spans.items():
        lines += [f'  {key}:', f'    days: "{span}"']
    lines.append("readings:  # each week's optional book sections, as {{< var readings.w4 >}}")
    lines += [f"  {key}: {yaml_str(text)}" for key, text in week_reading.items()]
    return "\n".join(lines) + "\n"
