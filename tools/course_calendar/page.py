"""The page part of a URL, without its #fragment."""

def page(url):
    return url.split("#")[0]
