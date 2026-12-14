"""Static graphics for the profile README: highlight tiles, project
architecture plates and a LinkedIn mark for badges. The animated section
divider is drawn by animations.py.

PNGs are drawn at 2x and displayed at half width, so text stays sharp on
high-density screens. All figures come from the project repositories.

Fonts (SIL Open Font License, from github.com/google/fonts):
    InstrumentSerif-Regular.ttf, IBMPlexMono-Regular.ttf,
    IBMPlexMono-Medium.ttf, IBMPlexSans[wdth,wght].ttf (saved as IBMPlexSans-VF.ttf)

usage:
    python assets/src/cards.py FONT_DIR assets
"""
import base64
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT_DIR, OUT = sys.argv[1], sys.argv[2]
f = lambda name, size: ImageFont.truetype(os.path.join(FONT_DIR, name), size)
SERIF = lambda s: f("InstrumentSerif-Regular.ttf", s)
MONO = lambda s: f("IBMPlexMono-Regular.ttf", s)
MONO_M = lambda s: f("IBMPlexMono-Medium.ttf", s)


def SANS(size):
    font = f("IBMPlexSans-VF.ttf", size)
    font.set_variation_by_name("Regular")
    return font


BG = (11, 14, 21, 255)        # bluish black, matches the banner
CARD = (17, 22, 32, 255)
LINE = (66, 92, 132, 255)     # blue-grey border
OFF = (231, 236, 244, 255)
MOSS = (156, 186, 226, 255)   # pale blue labels
MUTED = (134, 148, 170, 255)
ACCENT = (110, 160, 230, 255)  # brighter blue for the result column
HAZE = (84, 140, 235)
M = 40                         # transparent margin that holds the outer haze


def hazy_box(im, box, radius, fill, outline, spread=12, strength=150, width=2):
    """Rounded box whose border carries a soft blue haze, inside and out."""
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, radius, fill=fill)
    halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(halo).rounded_rectangle(box, radius, outline=HAZE + (strength,), width=spread)
    im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(spread)))
    ImageDraw.Draw(im).rounded_rectangle(box, radius, outline=outline, width=width)


def save(im, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, optimize=True)
    print(path, f"{im.size[0]}x{im.size[1]} (shown at {im.size[0] // 2}px)", os.path.getsize(path), "bytes")


# ------------------------------------------------------------ highlight tiles
TILES = [
    ("86.2%", "XGBOOST ACCURACY", "EEG drowsiness, stratified 20%\nhold-out (405 samples)"),
    ("270", "ENGINEERED FEATURES", "time-domain statistics + Welch\nband power over 30 EEG channels"),
    ("9 mo", "C++ CAD DEVELOPMENT", "piping module and automatic pipe\nrouting in ZCAD, Zixel Shanghai"),
    ("4", "COOPERATING AGENTS", "coordinator routing research,\nanalysis and memory agents"),
    ("6,436", "VERSE RECORDS INDEXED", "MiniLM sentence embeddings\nsearched with FAISS"),
    ("12.0×", "NUMBA SPEEDUP", "EpiGrid SEIRD on a 2000² grid,\nvs NumPy baseline (87 → 7.3 ms/day)"),
    ("6", "PARALLEL ENGINES", "sequential, threads, Numba, processes,\nmessage passing, GPU: bit-identical"),
    ("185", "TESTS PASSING", "Mirage deception honeypot,\nCI on Linux (Python 3.10 & 3.12)"),
    ("6", "MODELS EVALUATED", "RF, XGBoost, SVM, LR,\n1D CNN, CNN+LSTM"),
    ("3 mo", "AGENTIC AI FOR SECURITY", "LangChain agents and n8n workflows,\nSiber Koza International"),
    ("4", "DECOY SERVICES", "SSH, FTP, Telnet and HTTP decoys\nfeeding Mirage's threat score"),
    ("170 ms", "YOLOV8N PER IMAGE", "vs 727 ms for YOLOv8m,\nmeasured in a lab benchmark"),
]
TW, TH, GAP, COLS = 516, 236, 26, 3
rows = (len(TILES) + COLS - 1) // COLS
im = Image.new("RGBA", (COLS * TW + (COLS - 1) * GAP + 2 * M, rows * TH + (rows - 1) * GAP + 2 * M), (0, 0, 0, 0))
for n, (big, label, ctx) in enumerate(TILES):
    x, y = M + (n % COLS) * (TW + GAP), M + (n // COLS) * (TH + GAP)
    hazy_box(im, [x, y, x + TW - 1, y + TH - 1], 18, CARD, LINE, spread=16, strength=235)
    d = ImageDraw.Draw(im)
    d.text((x + 34, y + 22), big, font=SERIF(92), fill=OFF)
    d.text((x + 36, y + 128), label, font=MONO_M(19), fill=MOSS)
    d.multiline_text((x + 36, y + 160), ctx, font=SANS(21), fill=MUTED, spacing=6)
save(im, f"{OUT}/ui/highlights.png")

# ------------------------------------------------------- about tiles
# Same card as the highlight tiles; the value is a phrase, so it is set smaller.
ABOUT = [
    ("BS Artificial Intelligence", "STUDYING", "Air University · 2023 – 2027"),
    ("LLM apps · agentic AI", "FOCUS", "RAG · deep learning · computer vision"),
    ("Islamabad, Pakistan", "BASED IN", "UTC+5"),
]
AH = 190
im = Image.new("RGBA", (COLS * TW + (COLS - 1) * GAP + 2 * M, AH + 2 * M), (0, 0, 0, 0))
for n, (value, label, ctx) in enumerate(ABOUT):
    x, y = M + n * (TW + GAP), M
    hazy_box(im, [x, y, x + TW - 1, y + AH - 1], 18, CARD, LINE, spread=16, strength=235)
    d = ImageDraw.Draw(im)
    size = 50
    while d.textlength(value, font=SERIF(size)) > TW - 72 and size > 30:
        size -= 1  # long phrases shrink until they fit the card
    d.text((x + 34, y + 26), value, font=SERIF(size), fill=OFF)
    d.text((x + 36, y + 96), label, font=MONO_M(19), fill=MOSS)
    d.text((x + 36, y + 128), ctx, font=SANS(21), fill=MUTED)
save(im, f"{OUT}/ui/about.png")

# ------------------------------------------------------------ project plates
PLATES = {
    "drowsiness": ("01 — EEG CLASSIFICATION", [
        ("input", ["EEG", "30 channels"]),
        ("features", ["time-domain", "band power", "270 features"]),
        ("models", ["RF · XGBoost", "SVM · LR", "CNN · CNN+LSTM"]),
        ("result", ["XGBoost", "86.2% held-out"]),
    ]),
    "multi-agent": ("02 — MULTI-AGENT ORCHESTRATION", [
        ("query", ["user question"]),
        ("coordinator", ["classify", "plan steps"]),
        ("agents", ["research", "analysis", "memory"]),
        ("output", ["synthesis", "decision log"]),
    ]),
    "tadabbur": ("03 — SEMANTIC RETRIEVAL", [
        ("prompt", ["free-text", "feeling"]),
        ("embed", ["MiniLM", "GloVe (alt.)"]),
        ("search", ["FAISS top-k", "VADER filter"]),
        ("answer", ["verse + ref.", "Gemini reflection"]),
    ]),
    "mirage": ("04 — ADAPTIVE DECEPTION", [
        ("traffic", ["decoy sessions", "SYN probes"]),
        ("profile", ["6 features", "logistic score"]),
        ("respond", ["tarpit delay", "timed DROP"]),
        ("evidence", ["hash chain", "ECDSA-signed"]),
    ]),
    "epigrid": ("05 — PARALLEL SIMULATION", [
        ("model", ["SEIRD grid", "2000 × 2000"]),
        ("decompose", ["row strips", "halo exchange"]),
        ("engines", ["threads · Numba", "processes · MPI", "GPU (CuPy)"]),
        ("result", ["Numba 12.0×", "bit-identical"]),
    ]),
    "dost": ("06 — VOICE DESK COMPANION  ·  IN PROGRESS", [
        ("listen", ["ESP32 mic", "Whisper STT"]),
        ("understand", ["MiniLM intents", "confidence gate"]),
        ("fuse", ["intent + sensors", "DHT22 · LDR"]),
        ("react", ["OLED face", "servo · LED"]),
    ]),
    "whistleblower": ("07 — SPEECH TRANSCRIPTION  ·  IN PROGRESS", [
        ("audio", ["meetings", "lectures", "interviews"]),
        ("model", ["Whisper"]),
        ("output", ["text transcript"]),
    ]),
    "rarity-labs": ("08 — OFFLINE CONTENT PIPELINE", [
        ("sources", ["Wiki pageviews", "curated facts"]),
        ("build", ["Python pipeline", "validation"]),
        ("content", ["4 answer pools", "JSON packs"]),
        ("play", ["React + TS", "golden tests"]),
    ]),
}
PW, PH = 1000, 350
for key, (title, stages) in PLATES.items():
    im = Image.new("RGBA", (PW + 2 * M, PH + 2 * M), (0, 0, 0, 0))
    hazy_box(im, [M, M, M + PW - 1, M + PH - 1], 22, BG, LINE, spread=18, strength=245)
    d = ImageDraw.Draw(im)
    d.text((M + 40, M + 30), title, font=MONO_M(22), fill=MOSS)
    d.line([(M + 40, M + 70), (M + PW - 40, M + 70)], fill=(40, 54, 78, 255), width=2)
    n = len(stages)
    colw, x0, top = 196, M + 40, M + 104
    gapx = 46 if n == 4 else (PW - 80 - n * colw) / (n - 1)  # spread fewer columns across the plate
    box_h, box_gap = 52, 12
    for i, (head, items) in enumerate(stages):
        cx = x0 + i * (colw + gapx)
        d.text((cx, top), head.upper(), font=MONO(17), fill=MUTED)
        y = top + 34
        last = i == n - 1
        for item in items:
            hazy_box(im, [cx, y, cx + colw, y + box_h], 10, CARD, ACCENT if last else LINE,
                     spread=8, strength=230 if last else 150)
            d = ImageDraw.Draw(im)
            size = 20
            while d.textlength(item, font=MONO(size)) > colw - 28 and size > 13:
                size -= 1  # shrink long labels until they sit inside the box
            font = MONO(size)
            tw = d.textlength(item, font=font)
            d.text((cx + (colw - tw) / 2, y + box_h / 2), item, font=font, fill=OFF, anchor="lm")
            y += box_h + box_gap
        if not last:  # arrow to the next column, at the first box's centre
            ay = top + 34 + box_h / 2
            ax0, ax1 = cx + colw + 8, cx + colw + gapx - 8
            d.line([(ax0, ay), (ax1, ay)], fill=MUTED, width=2)
            d.polygon([(ax1, ay), (ax1 - 9, ay - 6), (ax1 - 9, ay + 6)], fill=MUTED)
    save(im, f"{OUT}/projects/{key}.png")

os.makedirs(f"{OUT}/ui", exist_ok=True)

# ------------------------------------------- LinkedIn mark for a Shields badge
# Simple Icons no longer ships the LinkedIn logo, so the badge carries its own
# plain "in" mark, used only to link to the owner's LinkedIn profile.
mark = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
    '<path fill="#E9ECE3" d="M3.2 8.8h3.6V21H3.2zM5 3a2.1 2.1 0 1 1 0 4.2A2.1 2.1 0 0 1 5 3z'
    'M9.4 8.8h3.4v1.7c.6-1.1 2-2 3.9-2 3.4 0 4.7 2.1 4.7 5.7V21h-3.6v-6.1c0-1.9-.5-3.1-2.2-3.1'
    '-1.8 0-2.6 1.3-2.6 3.1V21H9.4z"/></svg>'
)
with open(f"{OUT}/ui/linkedin-mark.svg", "w", encoding="utf-8", newline="\n") as fh:
    fh.write(mark + "\n")
print(f"{OUT}/ui/linkedin-mark.svg  base64 for shields logo=:")
print("data:image/svg+xml;base64," + base64.b64encode(mark.encode()).decode())
