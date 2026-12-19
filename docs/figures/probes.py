"""Emit the probe trace in the README as a standalone SVG on stdout."""

from itertools import chain


def trace(n, offset):
    """Start at home zero, with slot three free and every other slot occupied."""
    sequence = chain((offset(i) % n for i in range(n)), range(n))
    seen = set()
    for i, slot in enumerate(sequence):
        if slot == 3:
            yield slot, "hit"
            return
        if i >= n:
            kind = "scan"
        else:
            kind = "repeat" if slot in seen else "first"
        yield slot, kind
        seen.add(slot)


def label(x, y, body, size=17, color="#23344a", anchor="start", weight=500):
    print(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
          f'font-weight="{weight}" text-anchor="{anchor}">{body}</text>')


def box(x, y, width, height, fill):
    print(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="6" fill="{fill}"/>')


colors = {"first": "#29476a", "repeat": "#dde6f2", "scan": "#f8d596", "hit": "#007969"}
print("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 954 261" role="img"
  aria-labelledby="title desc" font-family="DejaVu Sans, sans-serif">
<title id="title">Probes from home zero to the only free slot, three</title>
<desc id="desc">Squares modulo seven need the scan and reach slot three on probe eleven.
Triangular offsets modulo eight reach it on probe three.</desc>
<rect width="954" height="261" rx="14" fill="#f8fafc"/>""")
label(28, 39, "Probe number", 16, "#50647b")
for i in range(11):
    label(229 + 66 * i, 39, i + 1, 16, "#50647b", "middle")
for y, title, n, offset in ((58, "Squares", 7, lambda i: i * i),
                            (132, "Triangles", 8, lambda i: i * (i + 1) // 2)):
    label(28, y + 20, title, 20, weight=700)
    label(28, y + 44, f"modulo {n}", 16, "#50647b")
    for i, (slot, kind) in enumerate(trace(n, offset)):
        x = 229 + i * 66
        box(x - 28, y, 56, 51, colors[kind])
        ink = "white" if kind in ("first", "hit") else "#23344a"
        label(x, y + 34, slot, 23, ink, "middle", 700)
print('<path d="M28 205H926" stroke="#d5dfe9"/>')
for x, kind, title in ((29, "first", "First visit"), (236, "repeat", "Repeated offset"),
                       (490, "scan", "Linear scan"), (728, "hit", "Free slot")):
    box(x, 224, 18, 18, colors[kind])
    label(x + 29, 239, title, 16)
print("</svg>")
