"""The heading id of a day on the Agendas page, such as january-6."""


def agenda_id(day):
    """Return the heading id of `day` on the Agendas page, such as january-6."""
    return f"{day:%B}-{day.day}".lower()
