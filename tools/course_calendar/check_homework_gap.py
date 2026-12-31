"""Fail when a homework is due too soon after the class on one of its topics."""

# repo-only: it reads this course's data/calendar.yml, which no other site has.

from .config import MIN_HOMEWORK_GAP
from .last_new_topic import last_new_topic


def check_homework_gap(data, dates, taught):
    """Fail when a homework is due too few days after its last new topic.

    MIN_HOMEWORK_GAP is the fewest days allowed.
    A homework's `short-gap` in the YAML gives the reason for a shorter gap,
    and allows it.
    A `short-gap` on a homework whose gap is long enough fails too,
    so no reason outlives its cause.
    """
    links = data.get("links") or {}
    for hw in data.get("homework") or []:
        due = dates[hw["due"]]
        last = last_new_topic(hw, links, taught, due)
        if last is None:
            continue
        gap = (due - last).days
        short = gap < MIN_HOMEWORK_GAP
        reason = hw.get("short-gap")
        if short and not reason:
            raise ValueError(
                f"homework: {hw['name']}: its last new topic is taught "
                f"on {last} and it is due on {due}, {gap} days later; "
                f"allow at least {MIN_HOMEWORK_GAP} days, "
                "or give the reason in `short-gap`")
        if reason and not short:
            raise ValueError(
                f"homework: {hw['name']}: it is due {gap} days "
                "after its last new topic, so remove its `short-gap`")
