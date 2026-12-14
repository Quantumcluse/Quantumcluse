"""Animated SVG for the profile README: a section divider with a travelling
light pulse.

Everything is CSS keyframes inside the SVG (GitHub renders SVGs as images,
so no scripts), with a prefers-reduced-motion fallback that shows the final
frame.

usage:
    python assets/src/animations.py assets
"""
import os
import sys

OUT = sys.argv[1]
BG = "#0B0E15"
CARD = "#111620"
LINE = "#425C84"
OFF = "#E7ECF4"
PALE = "#9CBAE2"
MUTED = "#8694AA"
ACCENT = "#6EA0E6"
MONO = "ui-monospace, 'IBM Plex Mono', SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


def write(path, svg):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(svg)
    print(path, len(svg.encode()), "bytes")


# ---------------------------------------------------------------- divider
divider = f"""<svg xmlns="http://www.w3.org/2000/svg" width="800" height="14" viewBox="0 0 800 14" role="img" aria-label="section divider">
<style>
.p{{animation:run 7s linear infinite}}
.d{{transform-origin:398px 7px;animation:beat 7s ease-in-out infinite}}
@keyframes run{{0%{{transform:translateX(-120px)}}100%{{transform:translateX(400px)}}}}
@keyframes beat{{0%,64%,84%,100%{{opacity:.8;transform:rotate(45deg) scale(1)}}73%{{opacity:1;transform:rotate(45deg) scale(1.4)}}}}
@media (prefers-reduced-motion:reduce){{.p{{display:none}}.d{{animation:none}}}}
</style>
<defs>
<linearGradient id="g"><stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/><stop offset=".8" stop-color="#A9CBFF"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></linearGradient>
<linearGradient id="h" x1="1" x2="0"><stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/><stop offset=".8" stop-color="#A9CBFF"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></linearGradient>
<clipPath id="l"><rect x="0" y="5" width="380" height="4"/></clipPath>
<clipPath id="r"><rect x="416" y="5" width="384" height="4"/></clipPath>
</defs>
<line x1="0" y1="7" x2="380" y2="7" stroke="#7F8FA8" stroke-opacity="0.45" stroke-width="1"/>
<line x1="416" y1="7" x2="800" y2="7" stroke="#7F8FA8" stroke-opacity="0.45" stroke-width="1"/>
<g clip-path="url(#l)"><rect class="p" x="0" y="6" width="120" height="2" fill="url(#g)"/></g>
<g clip-path="url(#r)"><g transform="translate(796 0) scale(-1 1)"><rect class="p" x="0" y="6" width="120" height="2" fill="url(#g)"/></g></g>
<rect class="d" x="394" y="3" width="8" height="8" style="transform:rotate(45deg)" fill="none" stroke="{ACCENT}" stroke-opacity="0.9" stroke-width="1.2"/>
</svg>
"""
write(f"{OUT}/ui/divider.svg", divider)
