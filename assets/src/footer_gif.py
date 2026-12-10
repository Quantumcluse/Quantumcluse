"""Footer strip for the profile README: two demo effects taking turns.

0-9 s    the PSX Doom fire burns: each cell takes the heat of a cell below
         it, nudged sideways at random, and cools a little on the way up
9-10 s   the fire source is switched off and the flames die out
10-19 s  a demoscene starfield: stars rush out from the centre as streaks
19-20 s  the stars fade and the fire relights, back to the first frame

Both effects are drawn on the same coarse grid (2x2 pixels a cell) with one
37-step blue palette, so the GIF needs no colour quantization.

usage:
    python assets/src/footer_gif.py assets/ui/footer.gif
"""
import math
import os
import random
import sys

from PIL import Image

OUT = sys.argv[1]
GW, GH, SCALE = 400, 64, 2            # grid cells; shown at 800 x 128
FRAME_MS = 90
LOOP_S = 20.0
N = round(LOOP_S * 1000 / FRAME_MS)
MAXH = 36
rng = random.Random(7)


def ramp(stops, n):
    out = []
    for i in range(n):
        t = i / (n - 1) * (len(stops) - 1)
        k = min(int(t), len(stops) - 2)
        f = t - k
        out.append(tuple(round(a + (b - a) * f) for a, b in zip(stops[k], stops[k + 1])))
    return out


PAL = ramp([(11, 14, 21), (15, 29, 58), (27, 63, 140), (58, 123, 224), (156, 186, 226), (231, 236, 244)], MAXH + 1)

# ------------------------------------------------------------------- fire
fire = [0] * (GW * GH)


def set_source(level):
    for x in range(GW):
        fire[(GH - 1) * GW + x] = level


def fire_step():
    for x in range(GW):
        for y in range(1, GH):
            src = y * GW + x
            p = fire[src]
            if p == 0:
                fire[src - GW] = 0
                continue
            r = rng.randrange(4)
            dst = min(max(src - r + 1, GW), GW * GH - 1)
            fire[dst - GW] = max(0, p - (r & 1) - (rng.random() < .25))  # a bit faster than Doom's, to fit the strip


set_source(MAXH)
for _ in range(200):                    # start already burning
    fire_step()

# --------------------------------------------------------------- starfield
STARS = [[rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(.05, 1)] for _ in range(260)]
FOCAL = GW * 0.22
SPEED = 0.7                            # z units per second


def stars_layer(dt, bright):
    grid = [0] * (GW * GH)
    if bright <= 0:
        return grid
    cx, cy = GW / 2, GH / 2
    for s in STARS:
        x, y, z0 = s
        z1 = z0 - SPEED * dt
        if z1 <= .03:
            s[0], s[1], s[2] = rng.uniform(-1, 1), rng.uniform(-1, 1), 1.0
            continue
        s[2] = z1
        x0, y0 = cx + x / z0 * FOCAL, cy + y / z0 * FOCAL * .9
        x1, y1 = cx + x / z1 * FOCAL, cy + y / z1 * FOCAL * .9
        level = int((.4 + .6 * (1 - z1)) * MAXH * bright)
        steps = max(1, int(max(abs(x1 - x0), abs(y1 - y0))))
        for k in range(steps + 1):        # streak from last position to this one, brightest at the head
            t = k / steps
            gx, gy = int(x0 + (x1 - x0) * t), int(y0 + (y1 - y0) * t)
            if 0 <= gx < GW and 0 <= gy < GH:
                v = int(level * (.35 + .65 * t))
                i = gy * GW + gx
                grid[i] = max(grid[i], v)
    return grid


def clamp01(v):
    return max(0.0, min(1.0, v))


frames = []
lit = True
for f in range(N):
    t = f * FRAME_MS / 1000
    if lit and 9.0 <= t < 18.8:
        set_source(0)
        lit = False
    if not lit and t >= 18.8:
        set_source(MAXH)
        lit = True
    for _ in range(2):
        fire_step()
    bright = clamp01((t - 10.0) / 0.7) * clamp01((19.8 - t) / 0.6)
    st = stars_layer(FRAME_MS / 1000, bright) if 9.9 <= t < 19.8 else [0] * (GW * GH)
    im = Image.new("P", (GW, GH))
    im.putpalette([c for col in PAL for c in col])
    im.putdata([max(a, b) for a, b in zip(fire, st)])
    frames.append(im.resize((GW * SCALE, GH * SCALE), Image.NEAREST))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
frames[0].save(OUT, save_all=True, append_images=frames[1:], duration=FRAME_MS, loop=0, optimize=True)
print(OUT, f"{GW * SCALE}x{GH * SCALE}", N, "frames", f"{N * FRAME_MS / 1000:.1f}s loop",
      os.path.getsize(OUT), "bytes")
