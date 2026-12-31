"""The day a homework's last new topic is first taught."""

# repo-only: it reads this course's data/calendar.yml homework entries,
# which no other site has.


def last_new_topic(hw, links, taught, due):
    """Return the latest first-taught day of the pages `hw` covers, or None.

    Each page counts on the first day a class or lab teaches it,
    and only if that day is on or before `due`.
    """
    pages = {links[name].split("#")[0] for name in hw["covers"]}
    first = {}
    for day, name in sorted(taught):
        page = links[name].split("#")[0]
        if page in pages and day <= due:
            first.setdefault(page, day)
    return max(first.values()) if first else None
