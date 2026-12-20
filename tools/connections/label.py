"""Quote a Mermaid node label."""

def label(text):
    """Quote a Mermaid node label."""
    return '["' + text.replace('"', "#quot;") + '"]'
