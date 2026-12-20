"""A topic's page: its URL without the #fragment."""

def page_of(url):
    """A topic's page: its URL without the #fragment."""
    return url.split("#", 1)[0]
