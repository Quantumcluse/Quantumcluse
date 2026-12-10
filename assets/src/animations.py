"""Animated SVGs for the profile README: a section divider with a travelling
light pulse, a terminal that types out runs of two projects, and a Game of
Life strip on a CRT-style dot grid for the footer.

Everything is CSS keyframes inside the SVG (GitHub renders SVGs as images,
so no scripts), with a prefers-reduced-motion fallback that shows the final
frame. Terminal figures come from the project READMEs.

usage:
    python assets/src/animations.py assets
"""
import math
import os
import random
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


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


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

# --------------------------------------------------------------- terminal
# (kind, text): "cmd" lines are typed, "out" lines appear at once.
SESSION = [
    ("cmd", "mirage demo"),
    ("out", "  decoys up: ssh ftp telnet http on 127.0.0.1 (dry-run)"),
    ("out", "  12 password guesses -> BRUTE_FORCE -> ips_skip (loopback)"),
    ("ok", "  verify --strict: OK  20 records, 4 signed checkpoints"),
    ("ok", "  no plaintext password in the evidence log"),
    ("cmd", "python benchmark.py   # EpiGrid, 2000x2000 grid, 6 cores"),
    ("out", "  engine            p   ms/day   speedup"),
    ("out", "  sequential        1    87.35     1.00x"),
    ("hi", "  numba             4     7.26    12.04x"),
    ("out", "  message_passing   6    28.22     3.10x"),
    ("ok", "  checksums match the sequential grid"),
]
W, LH, TOP, LEFT, CW = 860, 24, 66, 28, 8.4
H = TOP + LH * (len(SESSION) + 1) + 22
CYCLE = 22.0
t, times = 0.8, []
for kind, text in SESSION:
    if kind == "cmd":
        t += 0.6
        dur = 0.055 * len(text)
        times.append((t, dur))
        t += dur + 0.35
    else:
        times.append((t, 0))
        t += 0.28
end_t = t + 0.2
fade0, fade1 = (CYCLE - 1.6) / CYCLE * 100, (CYCLE - 0.6) / CYCLE * 100

css, body = [], []
for i, ((kind, text), (start, dur)) in enumerate(zip(SESSION, times)):
    y = TOP + LH * i
    a, b = start / CYCLE * 100, (start + max(dur, 0.01)) / CYCLE * 100
    prompt = kind == "cmd"
    x0 = LEFT + (len("~ $ ") * CW if prompt else 0)
    width = math.ceil(len(text) * CW) + 4
    steps = max(len(text), 1) if prompt else 1
    css.append(
        f"@keyframes c{i}{{0%,{a:.2f}%{{transform:translateX(0)}}"
        f"{a:.2f}%{{animation-timing-function:steps({steps},end)}}"
        f"{b:.2f}%,100%{{transform:translateX({width}px)}}}}"
        f".c{i}{{animation:c{i} {CYCLE}s linear infinite}}"
        f"@keyframes s{i}{{0%,{a:.2f}%{{opacity:0}}{a + 0.01:.2f}%,100%{{opacity:1}}}}"
        f".s{i}{{animation:s{i} {CYCLE}s linear infinite}}"
    )
    color = {"cmd": OFF, "out": MUTED, "ok": PALE, "hi": "#A9CBFF"}[kind]
    if prompt:
        body.append(f'<text class="show s{i}" x="{LEFT}" y="{y}" fill="{ACCENT}">~ $</text>')
    mark = ""
    if kind == "ok":
        mark = f'<tspan fill="{ACCENT}">✓</tspan>'
        text = text[2:]
        body.append(f'<text x="{x0}" y="{y}" fill="{color}">  {mark} {esc(text.strip())}</text>')
    else:
        body.append(f'<text x="{x0}" y="{y}" fill="{color}" xml:space="preserve">{esc(text)}</text>')
    body.append(f'<rect class="cover c{i}" x="{x0 - 1}" y="{y - 17}" width="{width + 2}" height="{LH}" fill="{BG}"/>')

# final prompt with a blinking block cursor
yl = TOP + LH * len(SESSION)
ea = end_t / CYCLE * 100
css.append(
    f"@keyframes s_end{{0%,{ea:.2f}%{{opacity:0}}{ea + 0.01:.2f}%,100%{{opacity:1}}}}"
    f".s_end{{animation:s_end {CYCLE}s linear infinite}}"
    "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}"
    ".cur{animation:blink 1.1s steps(1) infinite}"
    f"@keyframes reset{{0%,{fade0:.2f}%{{opacity:1}}{fade1:.2f}%,100%{{opacity:0}}}}"
    f".all{{animation:reset {CYCLE}s ease-in infinite}}"
    "@media (prefers-reduced-motion:reduce){.all,.cur,.show,.s_end{animation:none!important}"
    ".cover{display:none}}"
)
body.append(
    f'<g class="s_end"><text x="{LEFT}" y="{yl}" fill="{ACCENT}">~ $</text>'
    f'<rect class="cur" x="{LEFT + 4 * CW}" y="{yl - 14}" width="9" height="17" fill="{PALE}"/></g>'
)
terminal = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Terminal replay: mirage demo passes strict evidence verification; EpiGrid benchmark shows Numba at 12.04x over the sequential baseline with matching checksums">
<style>
text{{font-family:{MONO};font-size:14px;white-space:pre}}
{''.join(css)}
</style>
<defs><clipPath id="win"><rect x="1" y="37" width="{W - 2}" height="{H - 38}" rx="11"/></clipPath><linearGradient id="bar" x2="0" y2="1"><stop offset="0" stop-color="#161D2B"/><stop offset="1" stop-color="{CARD}"/></linearGradient></defs>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{BG}" stroke="{LINE}"/>
<path d="M0.5 36V12.5a12 12 0 0 1 12-12h{W - 25}a12 12 0 0 1 12 12V36z" fill="url(#bar)"/>
<line x1="1" y1="36" x2="{W - 1}" y2="36" stroke="{LINE}" stroke-opacity=".6"/>
<circle cx="22" cy="18" r="5" fill="none" stroke="{MUTED}"/><circle cx="40" cy="18" r="5" fill="none" stroke="{MUTED}"/><circle cx="58" cy="18" r="5" fill="{ACCENT}" fill-opacity=".85"/>
<text x="{W / 2}" y="23" fill="{MUTED}" text-anchor="middle" style="font-size:12px">quantumcluse — replay of recorded runs</text>
<g class="all" clip-path="url(#win)">
{chr(10).join(body)}
</g>
</svg>
"""
write(f"{OUT}/ui/terminal.svg", terminal)

# ------------------------------------------------------- game of life strip
# Conway's Game of Life on a small toroidal strip, drawn like a blue-phosphor
# CRT: spaceships cruise the two lanes, wrapping around. A c/2 spaceship
# repeats its shape every 4 generations, two cells further on, so each ship is
# stored as its 4 phases and moved with a stepped CSS translate.
def life_step(cells):
    from collections import Counter
    n = Counter((x + dx, y + dy) for x, y in cells for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy)
    return {c for c, k in n.items() if k == 3 or (k == 2 and c in cells)}


LWSS = {(1, 0), (4, 0), (0, 1), (0, 2), (4, 2), (0, 3), (1, 3), (2, 3), (3, 3)}
MWSS = {(3, 0), (1, 1), (5, 1), (0, 2), (0, 3), (5, 3), (0, 4), (1, 4), (2, 4), (3, 4), (4, 4)}


def phases(ship, rightward):
    """The ship's cells in each of its 4 phases, relative to generation 0."""
    if rightward:
        ship = {(-x, y) for x, y in ship}
    out, c = [], ship
    for _ in range(4):
        out.append(c)
        c = life_step(c)
    assert {(x + (-2 if rightward else 2), y) for x, y in c} == ship  # period 4, 2 cells
    return out


COLS, ROWS, CELL = 228, 16, 3.5          # 798 x 56 px
GEN = 0.085                               # seconds per generation
LAP = 2 * COLS * GEN                      # c/2: a full lap takes 2 * COLS generations
LW, LH = COLS * CELL, ROWS * CELL
SHIPS = [  # (pattern, rightward, start column, top row)
    (LWSS, True, 30, 2), (MWSS, True, 140, 1),
    (MWSS, False, 80, 9), (LWSS, False, 190, 10),
]
css = [
    f"@keyframes ph{{0%{{opacity:1}}25%,100%{{opacity:0}}}}"
    f".ph{{opacity:0;animation:ph {4 * GEN:.3f}s steps(1,end) infinite}}"
    f"@keyframes r{{from{{transform:translateX(0)}}to{{transform:translateX({LW}px)}}}}"
    f"@keyframes l{{from{{transform:translateX(0)}}to{{transform:translateX(-{LW}px)}}}}"
    f".r{{animation:r {LAP:.2f}s steps({COLS // 2},end) infinite}}"
    f".l{{animation:l {LAP:.2f}s steps({COLS // 2},end) infinite}}"
    "@media (prefers-reduced-motion:reduce){.r,.l{animation:none}.ph{animation:none}.p0{opacity:1}}"
]
for k in range(4):  # phase k shows during generation k of every 4
    css.append(f".p{k}{{animation-delay:-{((4 - k) % 4) * GEN:.3f}s}}")
ships = []
for pattern, right, col, row in SHIPS:
    groups = []
    for k, cells in enumerate(phases(pattern, right)):
        rects = "".join(f'<rect x="{(x + col) * CELL:.1f}" y="{(y + row) * CELL:.1f}" width="{CELL - .6:.1f}" height="{CELL - .6:.1f}"/>'
                        for x, y in sorted(cells))
        groups.append(f'<g class="ph p{k}">{rects}</g>')
    body_ = "".join(groups)
    # a second copy one lap behind makes the wrap-around seamless
    shift = -LW if right else LW
    ships.append(f'<g class="{"r" if right else "l"}">{body_}<g transform="translate({shift} 0)">{body_}</g></g>')
life = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{LW:.0f}" height="{LH:.0f}" viewBox="0 0 {LW:.0f} {LH:.0f}" role="img" aria-label="Conway's Game of Life on a small CRT-style strip: spaceships cruise across two lanes and wrap around">
<style>{''.join(css)}</style>
<defs>
<pattern id="dots" width="{CELL}" height="{CELL}" patternUnits="userSpaceOnUse"><rect x="{CELL / 2 - .5}" y="{CELL / 2 - .5}" width="1" height="1" fill="#7F8FA8" fill-opacity=".28"/></pattern>
<pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" fill-opacity=".35"/></pattern>
<linearGradient id="fade"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".1" stop-color="#fff"/><stop offset=".9" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect width="{LW}" height="{LH}" fill="url(#fade)"/></mask>
<filter id="glow" x="-10%" y="-40%" width="120%" height="180%"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<clipPath id="c"><rect width="{LW}" height="{LH}"/></clipPath>
</defs>
<g mask="url(#m)" clip-path="url(#c)">
<rect width="{LW}" height="{LH}" fill="url(#dots)"/>
<g fill="{ACCENT}" filter="url(#glow)">{''.join(ships)}</g>
<rect width="{LW}" height="{LH}" fill="url(#scan)"/>
</g>
</svg>
"""
write(f"{OUT}/ui/life.svg", life)
