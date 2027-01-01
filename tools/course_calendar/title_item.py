"""The calendar cell's text for a day's title."""

from .agenda_id import agenda_id


def title_item(item, day):
    """Return the cell item for a title, linked to the day's agenda if any.

    It keeps its `title` field, so no one reads its link as a topic taught.
    """
    title = item["title"]
    if item.get("agenda"):
        title = f"[{title}][{agenda_id(day)}]"
    return {"title": item["title"], "text": f"***{title}***"}
