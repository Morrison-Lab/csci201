"""Write sections such as {"2.1", "2.2", "2.3", "3.1", "4.2"} as "2.1--2.3, 3.1, and 4.2"."""

from .join_and import join_and


def compress(sections):
    """Write sections such as {"2.1", "2.2", "2.3", "3.1", "4.2"} as "2.1--2.3, 3.1, and 4.2".

    A run of consecutive sections of one chapter, or of consecutive chapters, becomes a range.
    """
    numbers = sorted(tuple(int(p) for p in s.split(".")) for s in sections)
    runs = []
    for n in numbers:
        last = runs[-1][-1] if runs else None
        if last and last[:-1] == n[:-1] and last[-1] + 1 == n[-1]:
            runs[-1].append(n)
        else:
            runs.append([n])
    text = [".".join(map(str, r[0])) if len(r) == 1
            else ".".join(map(str, r[0])) + "--" + ".".join(map(str, r[-1])) for r in runs]
    return join_and(text)
