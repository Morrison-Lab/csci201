"""The lines of one grid-table row, with each column padded to its width."""

def row_text(columns, widths):
    height = max(len(c) for c in columns)
    out = []
    for r in range(height):
        parts = [" " + (c[r] if r < len(c) else "").ljust(w - 1) for c, w in zip(columns, widths)]
        out.append("|" + "|".join(parts) + "|")
    return out
