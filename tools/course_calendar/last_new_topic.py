"""Return the day a homework's last new topic is first taught."""

# repo-only: it reads this course's data/calendar.yml, which no other site has.


def last_new_topic(hw, links, taught, due):
    """Return the latest day on which a class first links one of the homework's pages.

    `taught` holds (day, link name) pairs, and a link to a section counts for its page.
    A class after `due` does not count.
    Return None when only labs teach the homework's topics.
    """
    pages = {links[name].split("#")[0] for name in hw["covers"]}
    first = {}
    for day, name in sorted(taught):
        page = links[name].split("#")[0]
        if page in pages and day <= due:
            first.setdefault(page, day)
    return max(first.values(), default=None)
