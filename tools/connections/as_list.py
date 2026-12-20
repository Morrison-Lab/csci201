"""Wrap a single value in a list, and return a list unchanged."""

def as_list(x):
    return x if isinstance(x, list) else [x]
