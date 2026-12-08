"""Static fallback for the contribution snake.

Reads the public contribution calendar from github.com and writes two still
SVG grids (dark and light) in the same green palettes and dot geometry the
snake workflow uses. Standard library only. Real data only: nothing is
invented or adjusted.

usage:
    python assets/src/contrib_fallback.py Quantumcluse assets
"""
import re
import sys
import urllib.request
from datetime import date

USER, OUT = sys.argv[1], sys.argv[2]

# Keep in sync with .github/workflows/snake.yml
PALETTES = {
    "dark": ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"],
    "light": ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"],
}
CELL, DOT, RADIUS = 16, 12, 2  # snk's default geometry

req = urllib.request.Request(
    f"https://github.com/users/{USER}/contributions",
    headers={"User-Agent": "contrib-fallback-script"},
)
html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
cells = sorted(
    (m.group(1), int(m.group(2)))
    for m in re.finditer(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*?data-level="(\d)"', html)
)
if not cells:
    sys.exit("no calendar cells found; page layout may have changed")

first = date.fromisoformat(cells[0][0])
offset = (first.weekday() + 1) % 7  # rows run Sunday..Saturday
cols = (offset + len(cells) + 6) // 7
width, height = cols * CELL, 7 * CELL
pad = (CELL - DOT) / 2

for theme, colors in PALETTES.items():
    rects = []
    for i, (_, level) in enumerate(cells):
        k = i + offset
        x, y = (k // 7) * CELL + pad, (k % 7) * CELL + pad
        rects.append(
            f'<rect x="{x:g}" y="{y:g}" width="{DOT}" height="{DOT}" rx="{RADIUS}" fill="{colors[level]}"/>'
        )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" '
        f'aria-label="Contribution calendar from {cells[0][0]} to {cells[-1][0]}">'
        + "".join(rects)
        + "</svg>\n"
    )
    path = f"{OUT}/snake-fallback-{theme}.svg"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(svg)
    print(path, f"{len(svg.encode())} bytes", f"{len(cells)} days", f"{cols}x7")
