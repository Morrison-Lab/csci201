"""Fail when a homework is due fewer than four days after the class on its last new topic."""

# repo-only: it reads this course's data/calendar.yml homework entries, which no other site has.

from .last_new_topic import last_new_topic

# Ezra's floor for csci201#335: aim for a week, and never fewer than four days.
MIN_GAP_DAYS = 4


def check_homework_gap(data, dates, taught):
    """Fail when a homework's last new topic is taught fewer than MIN_GAP_DAYS days before it is due.

    Students need time to practice a topic after its class before handing in work on it (csci201#335).
    """
    links = data.get("links") or {}
    for hw in data.get("homework") or []:
        due = dates[hw["due"]]
        last = last_new_topic(hw, links, taught, due)
        if last is None:
            continue
        gap = (due - last).days
        if gap < MIN_GAP_DAYS:
            raise ValueError(
                f"homework: {hw['name']}: its last new topic is taught on {last} and it is due on {due}, "
                f"only {gap} day(s) later; move the topic to a later homework or teach it earlier, "
                f"so that at least {MIN_GAP_DAYS} days separate them")
