"""Animated name banner for the profile README.

Static layer (drawn once): blurred charcoal/moss haze, film grain, vignette,
the name in Space Grotesk and small IBM Plex Mono captions.
Animated layer: a focus word under the name that types out, holds with a\nblinking cursor and backspaces, and a
slow signal trace across the bottom band. Only those two regions change
between frames, which keeps the GIF small and the name perfectly still.

Fonts (SIL Open Font License, from github.com/google/fonts):
    ofl/spacegrotesk/SpaceGrotesk[wght].ttf (saved as SpaceGrotesk-VF.ttf)
    ofl/ibmplexmono/IBMPlexMono-Regular.ttf
    ofl/ibmplexmono/IBMPlexMono-Medium.ttf

usage:
    python assets/src/banner_gif.py FONT_DIR assets/banner/banner.gif
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT_DIR, OUT = sys.argv[1], sys.argv[2]
W, H = 1200, 300
rng = np.random.default_rng(11)

SERIF = ImageFont.truetype(os.path.join(FONT_DIR, "SpaceGrotesk-VF.ttf"), 96)
SERIF.set_variation_by_axes([400])
MONO = ImageFont.truetype(os.path.join(FONT_DIR, "IBMPlexMono-Regular.ttf"), 15)
MONO_MED = ImageFont.truetype(os.path.join(FONT_DIR, "IBMPlexMono-Medium.ttf"), 20)

PEAT = (11, 14, 21)            # bluish black
OFF_WHITE = (231, 236, 244)
MUTED = (134, 148, 170)
MOSS_LIGHT = (156, 186, 226)   # word accent, pale blue

WORDS = ["machine learning", "deep learning", "generative ai", "agentic systems", "intelligent systems"]
FRAME_MS = 70
TYPE, HOLD, ERASE, GAP = 1, 26, 2, 4  # chars typed per frame, hold frames, chars erased per frame, empty frames
BLINK = 7                             # cursor on/off period while idle, in frames


def word_script(word):
    """(visible text, cursor on) for each frame of one word's type-hold-erase cycle."""
    out = [(word[:n], True) for n in range(1, len(word) + 1, TYPE)]
    out += [(word, (j // BLINK) % 2 == 0) for j in range(HOLD)]
    out += [(word[:n], True) for n in range(len(word) - ERASE, 0, -ERASE)]
    out += [("", (j // BLINK) % 2 == 0) for j in range(GAP)]
    return out


SCRIPT = [step for w in WORDS for step in word_script(w)]
N = len(SCRIPT)
TRACE_CYCLES = max(1, round(N * FRAME_MS / 8800))  # keep the trace at its original ~8.8 s period


# ---------------------------------------------------------------- static layer
def haze():
    s = 4
    w, h = W // s, H // s
    im = Image.new("RGB", (w, h), PEAT)
    d = ImageDraw.Draw(im, "RGBA")
    for col, cx, cy, rx, ry, a in [
        ((44, 66, 104), 0.80, 0.30, 0.38, 0.70, 180),    # slate blue, right
        ((78, 110, 156), 0.95, 0.05, 0.22, 0.40, 120),   # steel highlight
        ((30, 42, 66), 0.20, 0.90, 0.45, 0.45, 160),     # deep navy, low left
        ((70, 96, 120), 0.62, 0.95, 0.16, 0.25, 70),     # faint teal-grey
    ]:
        d.ellipse([(cx - rx) * w, (cy - ry) * h, (cx + rx) * w, (cy + ry) * h], fill=col + (a,))
    im = im.filter(ImageFilter.GaussianBlur(w * 0.09)).resize((W, H), Image.BICUBIC)
    arr = np.asarray(im).astype(np.float32)
    arr += rng.normal(0, 1, (H, W))[..., None] * 7          # film grain
    yy, xx = np.mgrid[0:H, 0:W]
    v = 1 - 0.35 * (((xx - W * 0.55) / W) ** 2 * 2 + ((yy - H / 2) / H) ** 2 * 2)
    arr *= np.clip(v, 0.55, 1)[..., None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


base = haze()
d = ImageDraw.Draw(base)
X0 = 64
d.text((X0, 34), "QUANTUMCLUSE", font=MONO, fill=MUTED)
right = "BS ARTIFICIAL INTELLIGENCE  ·  AIR UNIVERSITY  ·  ISLAMABAD"
d.text((W - 64 - d.textlength(right, font=MONO), 34), right, font=MONO, fill=MUTED)
d.line([(X0, 62), (W - 64, 62)], fill=(52, 64, 86), width=1)
d.text((X0 - 4, 78), "Syed Hadi Hassan", font=SERIF, fill=OFF_WHITE)
LABEL = "AI ENGINEER  /  "
d.text((X0, 202), LABEL, font=MONO_MED, fill=MUTED)
WORD_X = X0 + d.textlength(LABEL, font=MONO_MED)
d.text((W - 64 - d.textlength("SIG 01", font=MONO), 262), "SIG 01", font=MONO, fill=(96, 110, 134))
base_arr = np.asarray(base).astype(np.float32)

# --------------------------------------------------------------- animated layer
WORD_BOX = (int(WORD_X), 198, int(WORD_X) + 330, 230)
BAND_Y0, BAND_Y1 = 244, 290
BAND_X0, BAND_X1 = X0, W - 160


def word_layer(text, cursor):
    layer = Image.new("L", (W, H), 0)
    dl = ImageDraw.Draw(layer)
    dl.text((WORD_X, 202), text, font=MONO_MED, fill=255)
    if cursor:  # block cursor just after the last character
        cx = WORD_X + dl.textlength(text, font=MONO_MED) + 3
        dl.rectangle([cx, 204, cx + 10, 226], fill=255)
    return np.asarray(layer).astype(np.float32) / 255


def trace_layer(t):
    layer = Image.new("L", (W, H), 0)
    dl = ImageDraw.Draw(layer)
    pts = []
    mid = (BAND_Y0 + BAND_Y1) / 2
    for x in range(BAND_X0, BAND_X1, 2):
        u = (x - BAND_X0) / (BAND_X1 - BAND_X0)
        env = math.sin(math.pi * u) ** 1.5                  # fade in and out at the edges
        burst = 0.55 + 0.45 * math.sin(2 * math.pi * (u * 1.5 - t))
        y = mid + env * 13 * burst * (
            0.7 * math.sin(x * 0.085 - 2 * math.pi * t * 3) + 0.3 * math.sin(x * 0.031 + 2 * math.pi * t))
        pts.append((x, y))
    dl.line(pts, fill=255, width=1)
    return np.asarray(layer.filter(ImageFilter.GaussianBlur(0.5))).astype(np.float32) / 255


frames = []
for f in range(N):
    t = f / N                                                 # 0..1, seamless
    arr = base_arr.copy()
    m = word_layer(*SCRIPT[f])[..., None]
    arr = arr * (1 - m) + np.array(MOSS_LIGHT) * m
    m = (trace_layer((t * TRACE_CYCLES) % 1) * 0.75)[..., None]
    arr = arr * (1 - m) + np.array(OFF_WHITE) * m
    frames.append(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)))

# shared palette from a composite of frames, so every word and the trace have colours
probe = Image.fromarray(np.concatenate([np.asarray(frames[j]) for j in (0, N // 3, 2 * N // 3)], axis=0))
pal = probe.quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
q = [fr.quantize(palette=pal, dither=Image.Dither.NONE) for fr in frames]
os.makedirs(os.path.dirname(OUT), exist_ok=True)
q[0].save(OUT, save_all=True, append_images=q[1:], duration=FRAME_MS, loop=0, optimize=True, disposal=1)
print(OUT, f"{W}x{H}", N, "frames", f"{N * FRAME_MS / 1000:.1f}s loop", f"{os.path.getsize(OUT)} bytes")
