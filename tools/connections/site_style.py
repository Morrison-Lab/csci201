"""Mermaid style values that color a module by its notes site."""

def site_style(d, site):
    """Mermaid style values that color a module by its notes site."""
    c = d["site_colors"][site]
    return f'fill:{c["fill"]},stroke:{c["stroke"]},stroke-width:2px'
