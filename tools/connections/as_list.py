"""The as_list() step of tools/course_connections.py."""

def as_list(x):
    return x if isinstance(x, list) else [x]
