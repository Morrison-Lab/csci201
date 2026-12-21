"""The key to a topic diagram's arrows, colors and bold boxes, as sentences."""

from .config import ARROW_MEANING


def diagram_key(d, links, sites=(), bold=None):
    """The key to a topic diagram, one sentence per encoding it uses (csci201#252).

    `links` are the diagram's links; each `basis` among them gets its sentence
    from ARROW_MEANING, in that dict's order.
    `sites` are the notes sites whose colors the diagram's boxes use;
    the color key appears only when the boxes use two or more.
    `bold`, when given, is what the bold boxes are.
    """
    bases = {l["basis"] for l in links}
    sentences = [text for basis, text in ARROW_MEANING.items() if basis in bases]
    sites = list(dict.fromkeys(s for s in sites if s))
    if len(sites) > 1:
        colors = [f'{d["site_colors"][s]["name"].lower()} for {d["notes_sites"][s]}' for s in sites]
        listed = (" and ".join(colors) if len(colors) == 2
                  else ", ".join(colors[:-1]) + f", and {colors[-1]}")
        sentences.append(f"Each box's color names the notes site that teaches it: {listed}.")
    if bold:
        sentences.append(f"Bold boxes are {bold}.")
    return " ".join(sentences)
