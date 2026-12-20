"""A Mermaid click directive that opens `url` in a new tab, or None."""

def click(node, url, what):
    """A Mermaid click directive that opens `url` in a new tab, or None."""
    return f'  click {node} "{url}" "{what}" _blank' if url else None
