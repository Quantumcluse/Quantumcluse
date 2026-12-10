"""The spinning ASCII donut for the profile README footer.

The torus is lit and projected the way donut.c does it (after Andy Sloane's
2006 original): sample points on a torus, rotate them about two axes,
project with a z-buffer, and pick a character from ".,-~:;=!*#$@" by surface
brightness. The rotation steps are chosen so the loop closes exactly.

usage:
    python assets/src/donut_gif.py FONT_DIR assets/ui/donut.gif
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

FONT_DIR, OUT = sys.argv[1], sys.argv[2]
COLS, ROWS = 72, 36
FONT = ImageFont.truetype(os.path.join(FONT_DIR, "IBMPlexMono-Medium.ttf"), 17)
CW, CH = 10.2, 17                       # character cell at 2x; shown at half size
PAD = 24
W, H = int(COLS * CW + 2 * PAD), int(ROWS * CH + 2 * PAD)
BG = (11, 14, 21)
CHARS = ".,-~:;=!*#$@"
# dim slate to bright pale blue, one colour per brightness level
LO, HI = (52, 70, 102), (196, 220, 252)
SHADES = [tuple(round(LO[c] + (HI[c] - LO[c]) * (i / (len(CHARS) - 1)) ** 0.8) for c in range(3))
          for i in range(len(CHARS))]

R1, R2, K2 = 1.0, 2.0, 5.0
K1 = ROWS * CH / CW * 0.63           # sized so the nearest rim stays inside the grid
N = 120                                   # frames in the loop
DA, DB = 2 * math.pi * 2 / N, 2 * math.pi / N   # A turns twice, B once: seamless
FRAME_MS = 50


def frame(A, B):
    out = [[None] * COLS for _ in range(ROWS)]
    zbuf = [[0.0] * COLS for _ in range(ROWS)]
    cA, sA, cB, sB = math.cos(A), math.sin(A), math.cos(B), math.sin(B)
    theta = 0.0
    while theta < 2 * math.pi:
        ct, st = math.cos(theta), math.sin(theta)
        phi = 0.0
        while phi < 2 * math.pi:
            cp, sp = math.cos(phi), math.sin(phi)
            cx, cy = R2 + R1 * ct, R1 * st
            x = cx * (cB * cp + sA * sB * sp) - cy * cA * sB
            y = cx * (sB * cp - sA * cB * sp) + cy * cA * cB
            z = K2 + cA * cx * sp + cy * sA
            ooz = 1 / z
            xp = int(COLS / 2 + K1 * ooz * x)
            yp = int(ROWS / 2 - K1 * ooz * y * CW / CH)  # correct for tall character cells
            L = cp * ct * sB - cA * ct * sp - sA * st + cB * (cA * st - ct * sA * sp)
            if L > 0 and 0 <= xp < COLS and 0 <= yp < ROWS and ooz > zbuf[yp][xp]:
                zbuf[yp][xp] = ooz
                out[yp][xp] = min(int(L * 8), len(CHARS) - 1)
            phi += 0.012
        theta += 0.035
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    for r in range(ROWS):
        for c in range(COLS):
            i = out[r][c]
            if i is not None:
                d.text((PAD + c * CW, PAD + r * CH), CHARS[i], font=FONT, fill=SHADES[i])
    return im


frames = [frame(k * DA, k * DB) for k in range(N)]
# characters are antialiased, so quantize against a palette built from a few frames
probe = Image.new("RGB", (W, H * 3))
for j, f in enumerate((0, N // 3, 2 * N // 3)):
    probe.paste(frames[f], (0, H * j))
pal = probe.quantize(colors=16, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
os.makedirs(os.path.dirname(OUT), exist_ok=True)
q[0].save(OUT, save_all=True, append_images=q[1:], duration=FRAME_MS, loop=0, optimize=True)
print(OUT, f"{W}x{H} (shown at {W // 2}px)", N, "frames", f"{N * FRAME_MS / 1000:.1f}s loop",
      os.path.getsize(OUT), "bytes")
