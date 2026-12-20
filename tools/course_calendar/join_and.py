"""Join items as "a", "a and b", or "a, b, and c", with psw's serial comma (csci201#215)."""

def join_and(items):
    """Join items as "a", "a and b", or "a, b, and c", with psw's serial comma (csci201#215)."""
    if len(items) <= 2:
        return " and ".join(items)
    return ", ".join(items[:-1]) + ", and " + items[-1]
