"""The notes site that teaches a module: the site its topics link to."""

from .module_url import module_url
from .notes_site import notes_site


def module_site(d, module):
    """The notes site that teaches a module: the site its topics link to."""
    return notes_site(module_url(d, module))
