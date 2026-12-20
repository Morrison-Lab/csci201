"""Format one course outcome as a Markdown bullet."""


def bullet(text):
    """Return one outcome as a Markdown bullet, continuation lines indented."""
    first, *rest = text.strip().splitlines()
    return "\n".join([f"- {first}", *(f"  {line}" for line in rest)])
