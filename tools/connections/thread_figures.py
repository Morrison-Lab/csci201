"""The heading and figure for each thread that chapters/topic-map.qmd includes."""

import json

from .config import HEADER
from .within_topics import within_topics


def thread_figures(d):
    """A heading and a Mermaid figure per thread, for chapters/topic-map.qmd
    to include; the `file:` paths are relative to that page."""
    lines = [f"<!-- {HEADER} -->"]
    for th in d["threads"]:
        mine = {m["id"] for m in d["modules"] if m["thread"] == th["id"]}
        names = "; ".join(t["label"] for t in within_topics(d) if t["module"] in mine)
        alt = (f'A flowchart of the topics of the {th["label"].lower()} thread: {names}. '
               "The section Justifying Each Link lists each link in words.")
        lines += [
            "",
            f'### {th["label"]}',
            "",
            "```{mermaid}",
            f'%%| label: fig-topics-{th["id"]}',
            f'%%| fig-cap: "The topics of the {th["label"].lower()} thread, '
            'with an arrow from each topic to the topics that build on it."',
            f'%%| fig-alt: {json.dumps(alt, ensure_ascii=False)}',
            f'%%| file: _subfiles/course-connections/_topics-{th["id"]}.mmd',
            "```",
        ]
    return "\n".join(lines) + "\n"
