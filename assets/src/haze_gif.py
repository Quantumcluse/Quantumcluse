"""Generate the profile's header loop: drifting blurred colour fields,
static film grain, a vignette and a faint waveform that fades to the right.

Original artwork, produced entirely by this script.
Requires Pillow and NumPy.

usage:
    python assets/src/haze_gif.py assets/header-haze.gif 400 80 24 trace

The header is rendered at 400x80 and displayed at full README width;
the blur makes the upscale invisible and keeps the file small.
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

out, W, H, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
TRACE = len(sys.argv) > 5 and sys.argv[5] == "trace"
rng = np.random.default_rng(7)  # fixed seed: output is reproducible

PEAT = (42, 46, 40)
BLOBS = [  # colour, x, y, radius x, radius y, drift x, drift y, phase
    ((126, 138, 116), 0.28, 0.40, 0.42, 0.55, 0.06, 0.05, 0.0),  # lichen
    ((93, 106, 86), 0.72, 0.70, 0.40, 0.50, 0.05, 0.06, 1.7),    # moss
    ((156, 127, 130), 0.84, 0.25, 0.22, 0.30, 0.04, 0.04, 3.1),  # faded rose
    ((214, 219, 206), 0.45, 0.10, 0.30, 0.22, 0.05, 0.03, 4.4),  # haze
]
S = 4  # blobs are drawn at 1/S scale, blurred, then upscaled
w, h = W // S, H // S

grain = rng.normal(0, 1, (H, W))  # one static grain plate keeps the GIF compressible

frames = []
for f in range(N):
    t = 2 * math.pi * f / N  # one full cycle per loop: seamless
    im = Image.new("RGB", (w, h), PEAT)
    d = ImageDraw.Draw(im, "RGBA")
    for col, bx, by, rx, ry, ax, ay, ph in BLOBS:
        cx = (bx + ax * math.sin(t + ph)) * w
        cy = (by + ay * math.cos(t + ph * 0.7)) * h
        a = int(150 + 40 * math.sin(t + ph))
        d.ellipse([cx - rx * w, cy - ry * h, cx + rx * w, cy + ry * h], fill=col + (a,))
    im = im.filter(ImageFilter.GaussianBlur(radius=w * 0.16)).resize((W, H), Image.BICUBIC)
    arr = np.asarray(im).astype(np.float32)

    if TRACE:  # faint alpha-band-like trace, fading out to the right
        tr = Image.new("L", (W, H), 0)
        td = ImageDraw.Draw(tr)
        pts = []
        for x in range(0, W, 2):
            u = x / W
            env = max(0.0, 1 - u / 0.62)
            y = H * 0.58 + env * H * 0.10 * (
                math.sin(x * 0.11 + t * 2) * 0.7 + math.sin(x * 0.047 - t) * 0.3)
            pts.append((x, y))
        td.line(pts, fill=255, width=1)
        mask = np.asarray(tr.filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) / 255
        fade = np.clip(1 - np.linspace(0, 1, W) / 0.75, 0, 1)[None, :]
        arr += (mask * fade * 0.55)[..., None] * (np.array([230, 233, 225]) - arr)

    arr += grain[..., None] * 5
    yy, xx = np.mgrid[0:H, 0:W]
    v = 1 - 0.28 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 2
    arr *= v[..., None]
    frames.append(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)))

# one shared palette for all frames: smaller file, no colour flicker
pal = frames[0].quantize(colors=40, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
q = [fr.quantize(palette=pal, dither=Image.Dither.NONE) for fr in frames]
q[0].save(out, save_all=True, append_images=q[1:], duration=140, loop=0, optimize=True, disposal=1)
print(out, f"{W}x{H}", N, "frames", f"{os.path.getsize(out)} bytes")
