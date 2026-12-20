"""The notes-site key of a lab notes URL (`mcs` for .../mcs/...), or None."""

from .config import NOTES_HOST


def notes_site(url):
    """The notes-site key of a lab notes URL (`mcs` for .../mcs/...), or None."""
    if not url or not url.startswith(NOTES_HOST):
        return None
    return url[len(NOTES_HOST):].split("/", 1)[0]
