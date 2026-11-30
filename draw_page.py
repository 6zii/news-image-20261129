#!/usr/bin/env python3
"""Build the news-image-20261129 round-1 entry: one 1024x1024 PNG summing
up Sunday 29 November 2026 in 36 stories (3 leads + 12 mediums + 21 ALSO),
all first reported that day. Written fresh for this competition.

Layout, top to bottom: dark top strip, masthead date + subhead, region
bar, field list, five-cell stat band, UTC timeline bar, three lead
columns, two rows of six mediums, numbered world map beside the ALSO
list, DATE CHECK box, footer. Every lead and medium carries its own
drawn illustration; no two illustrations share a composition.
"""
import json
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- canvas
PW, PH = 1024, 1024
MARGIN = 22
CW = PW - 2 * MARGIN          # 980 usable width

PAPER = (250, 247, 240)
INK = (26, 24, 20)
SOFT = (58, 54, 46)
FAINT = (122, 116, 104)
RULE = (196, 188, 172)
NAVY = (16, 32, 64)
CRIMSON = (178, 34, 34)
GOLD = (255, 214, 64)
OCEAN = (176, 208, 224)
LAND = (232, 222, 196)
COAST = (140, 128, 100)

# status -> (letter, fill colour)
STATUS = {
    "O": ("O", (22, 110, 58)),     # OFFICIAL: an authority's word
    "R": ("R", (178, 34, 34)),     # REPORTED: press report
    "C": ("C", (176, 112, 8)),     # CLAIM: one side's account
}

# ---------------------------------------------------------------- fonts
def _varfont(path, size, weight):
    face = ImageFont.truetype(path, size)
    try:
        face.set_variation_by_axes([weight])
    except Exception:
        pass
    return face


def _face(name, size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)


def display(size, weight=900):
    return _varfont(os.path.join(HERE, "fonts", "PlayfairDisplay.ttf"),
                    size, weight)


def display_it(size, weight=600):
    return _varfont(os.path.join(HERE, "fonts", "PlayfairDisplay-Italic.ttf"),
                    size, weight)


def serif(size, bold=False, italic=False):
    name = "PTSerif-Bold.ttf" if bold else (
        "PTSerif-Italic.ttf" if italic else "PTSerif-Regular.ttf")
    return _face(name, size)


def caps(size, weight=600):
    return _varfont(os.path.join(HERE, "fonts", "Oswald.ttf"), size, weight)


# ---------------------------------------------------------------- text tools
def wrap(cv, text, face, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if cv.textlength(trial, font=face) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(cv, lines, face, width, max_lines):
    """Trim wrapped lines to at most `max_lines`, ellipsising the last."""
    lines = list(lines)
    if len(lines) <= max_lines:
        return lines
    out = lines[:max_lines]
    while out and cv.textlength(out[-1] + "…", font=face) > width:
        out[-1] = out[-1][:-1].rstrip(" ,;:")
    out[-1] = (out[-1] + "…") if out[-1] else "…"
    return out


def line_h(face, factor=1.24):
    return math.ceil(face.size * factor)


def shorten(cv, text, face, width):
    if cv.textlength(text, font=face) <= width:
        return text
    while text and cv.textlength(text + "…", font=face) > width:
        text = text[:-1].rstrip(" ,;:")
    return text + "…"


# ---------------------------------------------------------------- shape tools
def pill(cv, x, y, w, h, fill):
    cv.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=fill)


def starburst(cv, cx, cy, outer, inner, colour, points=12):
    pts = []
    for i in range(points * 2):
        r = outer if i % 2 == 0 else inner
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    cv.polygon(pts, fill=colour)


def skyline(cv, x, y, w, h, seed, colour, windows=(255, 214, 64)):
    """Deterministic building silhouettes along the bottom of a box."""
    x, y, w, h = int(x), int(y), int(w), int(h)
    rnd = random.Random(seed)
    bx = x
    while bx < x + w - 8:
        bw = rnd.randint(12, 30)
        bh = rnd.randint(int(h * 0.35), int(h * 0.85))
        cv.rectangle([bx, y + h - bh, min(bx + bw, x + w), y + h], fill=colour)
        for wy in range(y + h - bh + 4, y + h - 4, 7):
            for wx in range(bx + 3, min(bx + bw, x + w) - 3, 6):
                if rnd.random() < 0.45:
                    cv.rectangle([wx, wy, wx + 2, wy + 3], fill=windows)
        bx += bw + rnd.randint(1, 4)


def waves(cv, x, y, w, h, colour, lines=4):
    for i in range(lines):
        yy = y + h * (i + 1) / (lines + 1)
        pts = []
        for px in range(int(x), int(x + w) + 1, 8):
            pts.append((px, yy + 3 * math.sin((px - x) / 14.0 + i)))
        cv.line(pts, fill=colour, width=2)


def sun_disc(cv, cx, cy, r, colour):
    cv.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)


def ground(cv, x, y, w, h, colour):
    cv.rectangle([x, y + h * 0.72, x + w, y + h], fill=colour)

# ---------------------------------------------------------------- illustrations
# Every scene draws strictly inside (ox, oy, w, h). Palettes and
# compositions differ per scene so no two stories share a look.

def art_blast(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(52, 44, 40))
    smoke = (96, 88, 80)
    for cx, cy, r in [(0.3, 0.42, 26), (0.55, 0.30, 32), (0.75, 0.45, 22)]:
        cv.ellipse([ox + w * cx - r, oy + h * cy - r,
                    ox + w * cx + r, oy + h * cy + r], fill=smoke)
    starburst(cv, ox + w * 0.55, oy + h * 0.42, 30, 13, (255, 176, 32))
    starburst(cv, ox + w * 0.55, oy + h * 0.42, 16, 7, (255, 236, 160))
    ground(cv, ox, oy, w, h, (38, 32, 28))
    for bx, bw, bh in [(0.08, 0.16, 0.16), (0.30, 0.12, 0.10), (0.72, 0.18, 0.13)]:
        cv.polygon([(ox + w * bx, oy + h), (ox + w * (bx + bw / 2), oy + h * (1 - bh)),
                    (ox + w * (bx + bw), oy + h)], fill=(24, 20, 18))
    cv.rectangle([ox + w * 0.55, oy + h * 0.88, ox + w * 0.63, oy + h * 0.96],
                 fill=(200, 60, 48))
    cv.rectangle([ox + w * 0.55, oy + h * 0.84, ox + w * 0.63, oy + h * 0.88],
                 fill=(240, 200, 120))


def art_ballot_atom(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(18, 52, 88))
    for i in range(3):
        a = math.pi * i / 3
        ex, ey = w * 0.62, h * 0.42
        cv.ellipse([ox + ex - 34, oy + ey - 13, ox + ex + 34, oy + ey + 13],
                   outline=(255, 214, 64), width=3)
        # rotate the ellipse by drawing a second pair offset; simple
        # crossed ellipses read as an atom at this size
        cv.ellipse([ox + ex - 13, oy + ey - 34, ox + ex + 13, oy + ey + 34],
                   outline=(255, 214, 64), width=3)
    sun_disc(cv, ox + w * 0.62, oy + h * 0.42, 7, (255, 214, 64))
    cv.rectangle([ox + w * 0.10, oy + h * 0.62, ox + w * 0.42, oy + h * 0.92],
                 fill=(240, 238, 230))
    cv.rectangle([ox + w * 0.10, oy + h * 0.62, ox + w * 0.42, oy + h * 0.70],
                 fill=(178, 34, 34))
    cv.rectangle([ox + w * 0.22, oy + h * 0.66, ox + w * 0.30, oy + h * 0.70],
                 fill=(16, 32, 64))
    cv.polygon([(ox + w * 0.24, oy + h * 0.52), (ox + w * 0.30, oy + h * 0.60),
                (ox + w * 0.27, oy + h * 0.60)], fill=(255, 255, 255))
    cv.rectangle([ox + w * 0.52, oy + h * 0.86, ox + w * 0.92, oy + h * 0.92],
                 fill=(255, 214, 64))


def art_ballot_sash(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(12, 64, 48))
    starburst(cv, ox + w * 0.86, oy + h * 0.20, 14, 6, (255, 214, 64))
    # ballot box, left: white box, red lid, paper slip sticking out
    cv.rectangle([ox + w * 0.06, oy + h * 0.50, ox + w * 0.40, oy + h * 0.92],
                 fill=(245, 242, 234))
    cv.rectangle([ox + w * 0.06, oy + h * 0.50, ox + w * 0.40, oy + h * 0.60],
                 fill=(178, 34, 34))
    cv.rectangle([ox + w * 0.20, oy + h * 0.54, ox + w * 0.26, oy + h * 0.60],
                 fill=(12, 64, 48))
    cv.polygon([(ox + w * 0.20, oy + h * 0.34), (ox + w * 0.30, oy + h * 0.40),
                (ox + w * 0.27, oy + h * 0.54), (ox + w * 0.17, oy + h * 0.48)],
               fill=(255, 255, 255))
    # parliament, right: cream hall, gold dome, pediment, columns
    cv.rectangle([ox + w * 0.52, oy + h * 0.56, ox + w * 0.94, oy + h * 0.92],
                 fill=(240, 238, 230))
    cv.polygon([(ox + w * 0.50, oy + h * 0.56), (ox + w * 0.73, oy + h * 0.40),
                (ox + w * 0.96, oy + h * 0.56)], fill=(178, 34, 34))
    cv.ellipse([ox + w * 0.66, oy + h * 0.26, ox + w * 0.80, oy + h * 0.42],
               fill=(255, 214, 64))
    for cx in [0.56, 0.66, 0.76, 0.86]:
        cv.rectangle([ox + w * cx, oy + h * 0.62, ox + w * (cx + 0.04),
                      oy + h * 0.92], fill=(150, 138, 112))


def art_drones_night(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(10, 16, 40))
    rnd = random.Random(7)
    for _ in range(40):
        sx = ox + 3 + rnd.random() * (w - 6)
        sy = oy + 3 + rnd.random() * (h * 0.6 - 6)
        cv.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
    skyline(cv, ox, oy + h * 0.45, w, h * 0.55, 11, (74, 88, 134))
    sun_disc(cv, ox + w * 0.86, oy + h * 0.28, 7, (240, 230, 200))
    for i in range(6):
        sx, sy = ox + w * (0.08 + 0.14 * i), oy + h * (0.32 + 0.05 * (i % 3))
        cv.line([sx, sy, sx + w * 0.15, sy - h * 0.17], fill=(255, 140, 100), width=3)
        cv.ellipse([sx + w * 0.13, sy - h * 0.22, sx + w * 0.17, sy - h * 0.09],
                   fill=(255, 214, 64))


def art_missile(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(24, 38, 66))
    cv.polygon([(ox, oy + h), (ox + w * 0.5, oy + h * 0.55),
                (ox + w, oy + h)], fill=(52, 60, 84))
    cv.line([ox + w * 0.15, oy + h * 0.85, ox + w * 0.55, oy + h * 0.25],
            fill=(255, 214, 64), width=3)
    cv.line([ox + w * 0.85, oy + h * 0.85, ox + w * 0.60, oy + h * 0.30],
            fill=(255, 120, 90), width=3)
    starburst(cv, ox + w * 0.58, oy + h * 0.28, 16, 7, (255, 236, 160))
    cv.polygon([(ox + w * 0.52, oy + h * 0.24), (ox + w * 0.56, oy + h * 0.14),
                (ox + w * 0.60, oy + h * 0.24)], fill=(240, 238, 230))


def art_rally(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(88, 20, 28))
    cv.rectangle([ox, oy + h * 0.62, ox + w, oy + h], fill=(40, 12, 16))
    for i, fx in enumerate([0.12, 0.32, 0.52, 0.72, 0.90]):
        col = (255, 214, 64) if i % 2 else (245, 242, 234)
        cv.line([ox + w * fx, oy + h * 0.62, ox + w * fx, oy + h * 0.18],
                fill=col, width=2)
        cv.polygon([(ox + w * fx, oy + h * 0.18), (ox + w * (fx + 0.10), oy + h * 0.26),
                    (ox + w * fx, oy + h * 0.34)], fill=col)
    rnd = random.Random(21)
    for _ in range(26):
        cx = ox + rnd.random() * w
        cy = oy + h * (0.68 + rnd.random() * 0.28)
        cv.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(245, 242, 234))
    cv.rectangle([ox + w * 0.38, oy + h * 0.50, ox + w * 0.62, oy + h * 0.64],
                 fill=(255, 214, 64))


def art_markets(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(232, 240, 232))
    bars = [0.25, 0.35, 0.30, 0.55, 0.48, 0.72, 0.66, 0.90]
    bw = w / len(bars)
    for i, v in enumerate(bars):
        bx = ox + i * bw + 2
        cv.rectangle([bx, oy + h * (1 - v), bx + bw - 4, oy + h * 0.92],
                     fill=(22, 110, 58) if i % 2 == 0 else (16, 90, 130))
    cv.line([ox + 4, oy + h * 0.78, ox + w * 0.45, oy + h * 0.45,
             ox + w * 0.75, oy + h * 0.52, ox + w - 4, oy + h * 0.18],
            fill=(178, 34, 34), width=3)
    cv.polygon([(ox + w - 14, oy + h * 0.18), (ox + w - 4, oy + h * 0.18),
                (ox + w - 4, oy + h * 0.18 + 10)], fill=(178, 34, 34))


def art_flood(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(58, 96, 120))
    for bx, bw, bh in [(0.05, 0.24, 0.30), (0.36, 0.26, 0.38), (0.70, 0.22, 0.26)]:
        cv.rectangle([ox + w * bx, oy + h * 0.42 - h * bh, ox + w * (bx + bw),
                      oy + h * 0.42], fill=(240, 238, 230))
        cv.polygon([(ox + w * bx - 4, oy + h * 0.42 - h * bh),
                    (ox + w * (bx + bw / 2), oy + h * 0.42 - h * bh - 12),
                    (ox + w * (bx + bw) + 4, oy + h * 0.42 - h * bh)],
                   fill=(178, 34, 34))
    waves(cv, ox, oy + h * 0.42, w, h * 0.58, (210, 228, 238), lines=5)
    cv.ellipse([ox + w * 0.62, oy + h * 0.66, ox + w * 0.80, oy + h * 0.78],
               outline=(255, 214, 64), width=3)


def art_memorial(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(30, 28, 52))
    for cx in [0.2, 0.38, 0.55, 0.72, 0.88]:
        cv.rectangle([ox + w * cx - 3, oy + h * 0.55, ox + w * cx + 3, oy + h * 0.88],
                     fill=(240, 238, 230))
        cv.ellipse([ox + w * cx - 4, oy + h * 0.46, ox + w * cx + 4, oy + h * 0.55],
                   fill=(255, 214, 64))
    ground(cv, ox, oy, w, h, (18, 16, 32))
    cv.polygon([(ox + w * 0.08, oy + h), (ox + w * 0.5, oy + h * 0.30),
                (ox + w * 0.92, oy + h)], fill=(48, 44, 76))


def art_homecoming(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(250, 226, 178))
    sun_disc(cv, ox + w * 0.82, oy + h * 0.20, 14, (255, 176, 32))
    cv.rectangle([ox + w * 0.14, oy + h * 0.45, ox + w * 0.50, oy + h * 0.88],
                 fill=(178, 90, 34))
    cv.polygon([(ox + w * 0.10, oy + h * 0.48), (ox + w * 0.32, oy + h * 0.26),
                (ox + w * 0.54, oy + h * 0.48)], fill=(120, 40, 30))
    cv.rectangle([ox + w * 0.28, oy + h * 0.66, ox + w * 0.36, oy + h * 0.88],
                 fill=(60, 36, 20))
    ground(cv, ox, oy, w, h, (110, 160, 90))
    for cx in [0.62, 0.74, 0.86]:
        cv.ellipse([ox + w * cx - 4, oy + h * 0.72, ox + w * cx + 4, oy + h * 0.80],
                   fill=(40, 40, 40))
        cv.rectangle([ox + w * cx - 2, oy + h * 0.80, ox + w * cx + 2, oy + h * 0.94],
                     fill=(40, 40, 40))


def art_boat(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(20, 70, 110))
    cv.rectangle([ox, oy, ox + w, oy + h * 0.30], fill=(140, 190, 220))
    cv.polygon([(ox + w * 0.15, oy + h * 0.55), (ox + w * 0.85, oy + h * 0.55),
                (ox + w * 0.75, oy + h * 0.72), (ox + w * 0.25, oy + h * 0.72)],
               fill=(200, 80, 40))
    cv.line([ox + w * 0.5, oy + h * 0.55, ox + w * 0.5, oy + h * 0.30],
            fill=(240, 238, 230), width=3)
    cv.polygon([(ox + w * 0.5, oy + h * 0.30), (ox + w * 0.68, oy + h * 0.46),
                (ox + w * 0.5, oy + h * 0.46)], fill=(245, 242, 234))
    waves(cv, ox, oy + h * 0.55, w, h * 0.45, (210, 228, 238), lines=3)
    cv.ellipse([ox + w * 0.78, oy + h * 0.80, ox + w * 0.94, oy + h * 0.94],
               outline=(255, 214, 64), width=4)


def art_nuke(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(16, 24, 20))
    cx, cy = ox + w * 0.5, oy + h * 0.45
    cv.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=(255, 214, 64), width=3)
    cv.ellipse([cx - 30, cy - 12, cx + 30, cy + 12], outline=(255, 214, 64), width=3)
    cv.ellipse([cx - 12, cy - 30, cx + 12, cy + 30], outline=(255, 214, 64), width=3)
    sun_disc(cv, cx, cy, 6, (255, 214, 64))
    cv.polygon([(ox + w * 0.78, oy + h * 0.90), (ox + w * 0.84, oy + h * 0.55),
                (ox + w * 0.90, oy + h * 0.90)], fill=(120, 130, 120))
    cv.ellipse([ox + w * 0.83, oy + h * 0.50, ox + w * 0.87, oy + h * 0.56],
               fill=(255, 120, 90))


def art_airfield(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(70, 78, 92))
    cv.rectangle([ox, oy + h * 0.55, ox + w, oy + h * 0.62], fill=(40, 44, 54))
    for i in range(6):
        cv.rectangle([ox + w * (0.05 + i * 0.16), oy + h * 0.575,
                      ox + w * (0.11 + i * 0.16), oy + h * 0.595], fill=(255, 214, 64))
    for dx, dy in [(0.2, 0.22), (0.5, 0.14), (0.78, 0.26)]:
        cx, cy = ox + w * dx, oy + h * dy
        cv.ellipse([cx - 8, cy - 3, cx + 8, cy + 3], outline=(255, 255, 255), width=2)
        cv.line([cx - 8, cy, cx + 8, cy], fill=(255, 255, 255), width=2)
        cv.line([cx, cy - 6, cx, cy + 6], fill=(255, 255, 255), width=2)
    cv.rectangle([ox + w * 0.05, oy + h * 0.68, ox + w * 0.30, oy + h * 0.86],
                 fill=(52, 58, 72))
    cv.rectangle([ox + w * 0.05, oy + h * 0.68, ox + w * 0.30, oy + h * 0.72],
                 fill=(178, 34, 34))


def art_submarine(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(14, 44, 66))
    waves(cv, ox, oy + h * 0.05, w, h * 0.25, (120, 180, 205), lines=2)
    cv.ellipse([ox + w * 0.10, oy + h * 0.42, ox + w * 0.90, oy + h * 0.72],
               fill=(40, 52, 64))
    cv.rectangle([ox + w * 0.42, oy + h * 0.30, ox + w * 0.58, oy + h * 0.46],
                 fill=(40, 52, 64))
    cv.polygon([(ox + w * 0.86, oy + h * 0.50), (ox + w * 0.97, oy + h * 0.57),
                (ox + w * 0.86, oy + h * 0.64)], fill=(40, 52, 64))
    for px in [0.22, 0.34, 0.46, 0.58, 0.70]:
        cv.ellipse([ox + w * px - 3, oy + h * 0.52, ox + w * px + 3, oy + h * 0.58],
                   fill=(255, 214, 64))
    waves(cv, ox, oy + h * 0.72, w, h * 0.28, (120, 180, 205), lines=3)


def art_flags(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(232, 228, 216))
    cv.line([ox + w * 0.22, oy + h * 0.15, ox + w * 0.22, oy + h * 0.85],
            fill=(60, 60, 60), width=3)
    cv.line([ox + w * 0.78, oy + h * 0.15, ox + w * 0.78, oy + h * 0.85],
            fill=(60, 60, 60), width=3)
    cv.rectangle([ox + w * 0.22, oy + h * 0.15, ox + w * 0.52, oy + h * 0.42],
                 fill=(178, 34, 34))
    cv.rectangle([ox + w * 0.22, oy + h * 0.42, ox + w * 0.52, oy + h * 0.48],
                 fill=(255, 255, 255))
    cv.rectangle([ox + w * 0.48, oy + h * 0.15, ox + w * 0.78, oy + h * 0.42],
                 fill=(16, 32, 64))
    cv.rectangle([ox + w * 0.48, oy + h * 0.42, ox + w * 0.78, oy + h * 0.48],
                 fill=(255, 214, 64))
    cv.ellipse([ox + w * 0.38, oy + h * 0.62, ox + w * 0.62, oy + h * 0.86],
               fill=(245, 242, 234), outline=(60, 60, 60), width=2)
    cv.text((ox + w * 0.5, oy + h * 0.74), "!", font=caps(18, 700),
            fill=(178, 34, 34), anchor="mm")


def art_refinery(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(96, 52, 20))
    for tx, th in [(0.10, 0.55), (0.30, 0.70), (0.55, 0.60), (0.78, 0.45)]:
        cv.rectangle([ox + w * tx, oy + h * (0.95 - th), ox + w * (tx + 0.10),
                      oy + h * 0.95], fill=(52, 40, 34))
    cv.rectangle([ox + w * 0.42, oy + h * 0.60, ox + w * 0.50, oy + h * 0.95],
                 fill=(52, 40, 34))
    starburst(cv, ox + w * 0.46, oy + h * 0.32, 11, 5, (255, 176, 32))
    cv.ellipse([ox + w * 0.46 - 8, oy + h * 0.30 - 8, ox + w * 0.46 + 8,
                oy + h * 0.30 + 8], fill=(255, 236, 160))
    ground(cv, ox, oy, w, h, (36, 28, 24))
    cv.line([ox, oy + h * 0.10, ox + w, oy + h * 0.10], fill=(255, 120, 90), width=2)


def art_court(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(232, 228, 216))
    cv.polygon([(ox + w * 0.08, oy + h * 0.30), (ox + w * 0.5, oy + h * 0.10),
                (ox + w * 0.92, oy + h * 0.30)], fill=(120, 100, 70))
    for cx in [0.16, 0.36, 0.56, 0.76]:
        cv.rectangle([ox + w * cx, oy + h * 0.32, ox + w * (cx + 0.06), oy + h * 0.85],
                     fill=(200, 188, 160))
    cv.rectangle([ox + w * 0.06, oy + h * 0.85, ox + w * 0.94, oy + h * 0.92],
                 fill=(120, 100, 70))
    cv.rectangle([ox + w * 0.60, oy + h * 0.55, ox + w * 0.86, oy + h * 0.62],
                 fill=(120, 80, 40))
    cv.line([ox + w * 0.66, oy + h * 0.55, ox + w * 0.80, oy + h * 0.38],
            fill=(120, 80, 40), width=4)


def art_robot(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(210, 222, 232))
    cv.rectangle([ox + w * 0.30, oy + h * 0.28, ox + w * 0.70, oy + h * 0.62],
                 fill=(240, 244, 248), outline=(60, 80, 100), width=2)
    cv.rectangle([ox + w * 0.38, oy + h * 0.10, ox + w * 0.62, oy + h * 0.28],
                 fill=(240, 244, 248), outline=(60, 80, 100), width=2)
    cv.ellipse([ox + w * 0.44, oy + h * 0.16, ox + w * 0.48, oy + h * 0.22],
               fill=(16, 120, 180))
    cv.ellipse([ox + w * 0.52, oy + h * 0.16, ox + w * 0.56, oy + h * 0.22],
               fill=(16, 120, 180))
    cv.rectangle([ox + w * 0.62, oy + h * 0.68, ox + w * 0.86, oy + h * 0.92],
                 fill=(200, 140, 60))
    cv.rectangle([ox + w * 0.62, oy + h * 0.68, ox + w * 0.86, oy + h * 0.74],
                 fill=(160, 100, 40))
    cv.line([ox + w * 0.70, oy + h * 0.45, ox + w * 0.62, oy + h * 0.70],
            fill=(60, 80, 100), width=3)
    ground(cv, ox, oy, w, h, (160, 175, 190))


def art_parliament(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(140, 170, 200))
    cv.rectangle([ox + w * 0.15, oy + h * 0.35, ox + w * 0.85, oy + h * 0.90],
                 fill=(240, 238, 230))
    cv.ellipse([ox + w * 0.35, oy + h * 0.12, ox + w * 0.65, oy + h * 0.42],
               fill=(120, 140, 120))
    for cx in [0.22, 0.38, 0.54, 0.70]:
        cv.rectangle([ox + w * cx, oy + h * 0.50, ox + w * (cx + 0.05), oy + h * 0.90],
                     fill=(180, 170, 150))
    cv.polygon([(ox + w * 0.42, oy + h * 0.22), (ox + w * 0.58, oy + h * 0.22),
                (ox + w * 0.50, oy + h * 0.08)], fill=(178, 34, 34))


def art_border(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(196, 214, 170))
    cv.rectangle([ox, oy + h * 0.62, ox + w, oy + h], fill=(120, 150, 90))
    for i in range(7):
        fx = ox + w * (0.05 + i * 0.14)
        cv.line([fx, oy + h * 0.20, fx, oy + h * 0.62], fill=(60, 60, 60), width=2)
        cv.line([fx, oy + h * 0.28, fx + w * 0.14, oy + h * 0.28],
                fill=(60, 60, 60), width=1)
    cv.rectangle([ox + w * 0.42, oy + h * 0.30, ox + w * 0.58, oy + h * 0.62],
                 fill=(245, 242, 234), outline=(60, 60, 60), width=2)
    cv.text((ox + w * 0.5, oy + h * 0.46), "✕", font=caps(16, 700),
            fill=(178, 34, 34), anchor="mm")


def art_summit(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(16, 32, 64))
    cv.rectangle([ox + w * 0.10, oy + h * 0.55, ox + w * 0.90, oy + h * 0.92],
                 fill=(120, 90, 50))
    for cx in [0.22, 0.50, 0.78]:
        cv.ellipse([ox + w * cx - 5, oy + h * 0.40, ox + w * cx + 5, oy + h * 0.50],
                   fill=(240, 220, 180))
        cv.polygon([(ox + w * cx - 12, oy + h * 0.55), (ox + w * cx, oy + h * 0.48),
                    (ox + w * cx + 12, oy + h * 0.55)], fill=(240, 220, 180))
    cv.rectangle([ox + w * 0.30, oy + h * 0.12, ox + w * 0.70, oy + h * 0.32],
                 fill=(255, 214, 64))
    cv.text((ox + w * 0.5, oy + h * 0.22), "SUMMIT", font=caps(9, 700),
            fill=(16, 32, 64), anchor="mm")


def art_plane(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(150, 195, 225))
    cv.ellipse([ox + w * 0.10, oy + h * 0.15, ox + w * 0.30, oy + h * 0.28],
               fill=(255, 255, 255))
    cv.ellipse([ox + w * 0.55, oy + h * 0.10, ox + w * 0.80, oy + h * 0.25],
               fill=(255, 255, 255))
    cv.polygon([(ox + w * 0.15, oy + h * 0.55), (ox + w * 0.55, oy + h * 0.45),
                (ox + w * 0.85, oy + h * 0.50), (ox + w * 0.55, oy + h * 0.62),
                (ox + w * 0.25, oy + h * 0.68)], fill=(245, 242, 234))
    cv.polygon([(ox + w * 0.55, oy + h * 0.45), (ox + w * 0.62, oy + h * 0.30),
                (ox + w * 0.68, oy + h * 0.46)], fill=(200, 210, 220))
    cv.polygon([(ox + w * 0.30, oy + h * 0.62), (ox + w * 0.36, oy + h * 0.75),
                (ox + w * 0.42, oy + h * 0.60)], fill=(200, 210, 220))
    cv.line([ox + w * 0.15, oy + h * 0.55, ox + w * 0.85, oy + h * 0.50],
            fill=(178, 34, 34), width=2)


def art_crowd(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(200, 220, 235))
    rnd = random.Random(33)
    for _ in range(30):
        cx = ox + 4 + rnd.random() * (w - 8)
        cy = oy + h * (0.55 + rnd.random() * 0.40)
        cv.ellipse([cx - 4, cy - 4, cx + 4, min(cy + 4, oy + h - 2)], fill=(40, 40, 40))
        if cy + 4 < oy + h - 2:
            cv.rectangle([cx - 3, cy + 4, cx + 3, min(cy + 12, oy + h - 2)],
                         fill=(40, 40, 40))
    for px, py in [(0.25, 0.30), (0.60, 0.22), (0.80, 0.35)]:
        cv.rectangle([ox + w * px, oy + h * py, ox + w * (px + 0.14), oy + h * (py + 0.12)],
                     fill=(245, 242, 234), outline=(178, 34, 34), width=2)
        cv.line([ox + w * (px + 0.07), oy + h * (py + 0.12),
                 ox + w * (px + 0.07), oy + h * (py + 0.22)], fill=(60, 60, 60), width=2)

def art_troops(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(232, 222, 196))
    cv.rectangle([ox + w * 0.55, oy + h * 0.10, ox + w * 0.95, oy + h * 0.55],
                 fill=(22, 110, 58))
    cv.rectangle([ox + w * 0.55, oy + h * 0.28, ox + w * 0.95, oy + h * 0.34],
                 fill=(255, 255, 255))
    cv.line([ox + w * 0.55, oy + h * 0.10, ox + w * 0.55, oy + h * 0.92],
            fill=(60, 60, 60), width=3)
    for cx in [0.14, 0.30, 0.46]:
        cv.ellipse([ox + w * cx - 5, oy + h * 0.58, ox + w * cx + 5, oy + h * 0.68],
                   fill=(52, 68, 44))
        cv.polygon([(ox + w * cx - 8, oy + h * 0.92), (ox + w * cx - 6, oy + h * 0.68),
                    (ox + w * cx + 6, oy + h * 0.68), (ox + w * cx + 8, oy + h * 0.92)],
                   fill=(52, 68, 44))
        cv.rectangle([ox + w * cx - 2, oy + h * 0.52, ox + w * cx + 2,
                      oy + h * 0.58], fill=(52, 68, 44))
    ground(cv, ox, oy, w, h, (150, 130, 100))


def art_tanker(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(30, 52, 76))
    cv.rectangle([ox + w * 0.06, oy + h * 0.52, ox + w * 0.60, oy + h * 0.72],
                 fill=(120, 40, 32))
    cv.rectangle([ox + w * 0.60, oy + h * 0.42, ox + w * 0.72, oy + h * 0.72],
                 fill=(240, 238, 230))
    for wy in [0.48, 0.56, 0.64]:
        cv.rectangle([ox + w * 0.62, oy + h * wy, ox + w * 0.70, oy + h * (wy + 0.04)],
                     fill=(40, 52, 66))
    cv.line([ox + w * 0.66, oy + h * 0.42, ox + w * 0.66, oy + h * 0.30],
            fill=(240, 238, 230), width=3)
    starburst(cv, ox + w * 0.33, oy + h * 0.46, 20, 9, (255, 176, 32))
    cv.ellipse([ox + w * 0.33 - 8, oy + h * 0.46 - 8, ox + w * 0.33 + 8,
                oy + h * 0.46 + 8], fill=(255, 236, 160))
    for cx, cy, r in [(0.80, 0.26, 10), (0.88, 0.34, 7)]:
        cv.ellipse([ox + w * cx - r, oy + h * cy - r, ox + w * cx + r,
                    oy + h * cy + r], fill=(96, 96, 96))
    waves(cv, ox, oy + h * 0.72, w, h * 0.28, (150, 190, 215), lines=3)


def art_ballot(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(240, 236, 226))
    cv.rectangle([ox + w * 0.12, oy + h * 0.52, ox + w * 0.48, oy + h * 0.90],
                 fill=(16, 32, 64))
    cv.rectangle([ox + w * 0.12, oy + h * 0.52, ox + w * 0.48, oy + h * 0.60],
                 fill=(255, 255, 255))
    cv.rectangle([ox + w * 0.26, oy + h * 0.55, ox + w * 0.34, oy + h * 0.60],
                 fill=(16, 32, 64))
    cv.polygon([(ox + w * 0.28, oy + h * 0.40), (ox + w * 0.36, oy + h * 0.48),
                (ox + w * 0.32, oy + h * 0.48)], fill=(255, 255, 255))
    cv.ellipse([ox + w * 0.62, oy + h * 0.22, ox + w * 0.94, oy + h * 0.54],
               outline=(22, 110, 58), width=4)
    cv.line([ox + w * 0.68, oy + h * 0.38, ox + w * 0.75, oy + h * 0.47,
             ox + w * 0.88, oy + h * 0.28], fill=(22, 110, 58), width=4)
    cv.text((ox + w * 0.72, oy + h * 0.80), "54.3%", font=caps(13, 700),
            fill=(178, 34, 34), anchor="mm")


def art_village(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(214, 178, 130))
    for hx, hw in [(0.08, 0.22), (0.36, 0.26), (0.68, 0.20)]:
        cv.rectangle([ox + w * hx, oy + h * 0.55, ox + w * (hx + hw), oy + h * 0.82],
                     fill=(160, 110, 70))
        cv.polygon([(ox + w * (hx - 0.02), oy + h * 0.55),
                    (ox + w * (hx + hw / 2), oy + h * 0.38),
                    (ox + w * (hx + hw + 0.02), oy + h * 0.55)], fill=(120, 70, 40))
    cx, cy = ox + w * 0.78, oy + h * 0.22
    cv.ellipse([cx - 9, cy - 3, cx + 9, cy + 3], outline=(40, 40, 40), width=2)
    cv.line([cx - 9, cy, cx + 9, cy], fill=(40, 40, 40), width=2)
    cv.line([cx, cy - 7, cx, cy + 7], fill=(40, 40, 40), width=2)
    cv.line([cx - 6, cy + 8, cx + 6, cy + 18], fill=(120, 120, 120), width=2)
    ground(cv, ox, oy, w, h, (140, 110, 70))


def art_mine(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(180, 200, 220))
    cv.polygon([(ox, oy + h), (ox + w * 0.35, oy + h * 0.18),
                (ox + w * 0.70, oy + h)], fill=(110, 100, 96))
    cv.polygon([(ox + w * 0.45, oy + h), (ox + w * 0.75, oy + h * 0.30),
                (ox + w, oy + h)], fill=(90, 82, 80))
    cv.polygon([(ox + w * 0.28, oy + h * 0.18), (ox + w * 0.35, oy + h * 0.10),
                (ox + w * 0.42, oy + h * 0.18)], fill=(255, 255, 255))
    for cx in [0.18, 0.52, 0.82]:
        cv.ellipse([ox + w * cx - 5, oy + h * 0.70, ox + w * cx + 5, oy + h * 0.78],
                   fill=(255, 214, 64))
        cv.rectangle([ox + w * cx - 3, oy + h * 0.78, ox + w * cx + 3, oy + h * 0.92],
                     fill=(40, 40, 40))
    ground(cv, ox, oy, w, h, (70, 64, 60))


def art_satellite(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(8, 14, 34))
    rnd = random.Random(5)
    for _ in range(30):
        sx = ox + 3 + rnd.random() * (w - 6)
        sy = oy + 3 + rnd.random() * (h * 0.7 - 6)
        cv.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
    cv.rectangle([ox + w * 0.30, oy + h * 0.38, ox + w * 0.52, oy + h * 0.58],
                 fill=(200, 210, 225), outline=(120, 140, 160), width=2)
    cv.rectangle([ox + w * 0.10, oy + h * 0.42, ox + w * 0.30, oy + h * 0.54],
                 fill=(16, 90, 160))
    cv.rectangle([ox + w * 0.52, oy + h * 0.42, ox + w * 0.72, oy + h * 0.54],
                 fill=(16, 90, 160))
    cv.line([ox + w * 0.52, oy + h * 0.48, ox + w * 0.52, oy + h * 0.30],
            fill=(200, 210, 225), width=2)
    cv.ellipse([ox + w * 0.52 - 4, oy + h * 0.26, ox + w * 0.52 + 4, oy + h * 0.34],
               fill=(255, 214, 64))
    cv.ellipse([ox + w * 0.78, oy + h * 0.68, ox + w * 0.96, oy + h * 0.86],
               outline=(255, 120, 90), width=4)
    cv.line([ox + w * 0.82, oy + h * 0.72, ox + w * 0.92, oy + h * 0.82],
            fill=(255, 120, 90), width=4)
    cv.line([ox + w * 0.92, oy + h * 0.72, ox + w * 0.82, oy + h * 0.82],
            fill=(255, 120, 90), width=4)


def art_storm(cv, ox, oy, w, h):
    cv.rectangle([ox, oy, ox + w, oy + h], fill=(70, 82, 100))
    for cx, cy, rx, ry in [(0.28, 0.30, 26, 11), (0.55, 0.32, 32, 12), (0.80, 0.32, 24, 11)]:
        cv.ellipse([ox + w * cx - rx, oy + h * cy - ry, ox + w * cx + rx,
                    oy + h * cy + ry], fill=(52, 60, 76))
    cv.polygon([(ox + w * 0.52, oy + h * 0.38), (ox + w * 0.44, oy + h * 0.62),
                (ox + w * 0.54, oy + h * 0.62), (ox + w * 0.44, oy + h * 0.88),
                (ox + w * 0.62, oy + h * 0.58), (ox + w * 0.52, oy + h * 0.58)],
               fill=(255, 214, 64))
    for i in range(5):
        x = ox + w * (0.10 + i * 0.18)
        cv.line([x, oy + h * 0.55, x - 4, oy + h * 0.75], fill=(150, 180, 205), width=2)
    ground(cv, ox, oy, w, h, (40, 48, 62))


ART = {
    "blast": art_blast, "ballot_atom": art_ballot_atom,
    "ballot_sash": art_ballot_sash, "drones_night": art_drones_night,
    "missile": art_missile, "rally": art_rally, "markets": art_markets,
    "flood": art_flood, "memorial": art_memorial,
    "homecoming": art_homecoming, "boat": art_boat, "nuke": art_nuke,
    "airfield": art_airfield, "submarine": art_submarine,
    "flags": art_flags, "refinery": art_refinery, "court": art_court,
    "robot": art_robot, "parliament": art_parliament,
    "border": art_border, "summit": art_summit, "plane": art_plane,
    "crowd": art_crowd, "troops": art_troops, "tanker": art_tanker,
    "ballot": art_ballot, "village": art_village, "mine": art_mine,
    "satellite": art_satellite, "storm": art_storm,
}


# ---------------------------------------------------------------- world map
def render_map(cv, ox, oy, bw, bh, pins):
    cv.rectangle([ox, oy, ox + bw, oy + bh], fill=OCEAN)
    with open(os.path.join(HERE, "map_land.json")) as f:
        land = json.load(f)["land"]
    scale = min(bw / 360.0, bh / 142.0)
    lat_top, lat_bot = 84.0, -58.0
    map_h = (lat_top - lat_bot) * scale
    top = oy + (bh - map_h) / 2

    def proj(lon, lat):
        return (ox + (lon + 180.0) * scale, top + (lat_top - lat) * scale)

    for poly in land:
        pts = [proj(lon, lat) for lon, lat in poly["outer"]]
        cv.polygon(pts, fill=LAND, outline=COAST)
        for hole in poly["holes"]:
            hpts = [proj(lon, lat) for lon, lat in hole]
            cv.polygon(hpts, fill=OCEAN, outline=COAST)
    fnum = caps(7, 700)
    pts = []
    for n, (lon, lat), status in pins:
        px, py = proj(lon, lat)
        pts.append([px, py, n, status])
    for _ in range(6):
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dx = pts[j][0] - pts[i][0]
                dy = pts[j][1] - pts[i][1]
                dist = (dx * dx + dy * dy) ** 0.5
                if 0.01 < dist < 15:
                    push = (15 - dist) / 2
                    ux, uy = dx / dist, dy / dist
                    pts[i][0] -= ux * push
                    pts[i][1] -= uy * push
                    pts[j][0] += ux * push
                    pts[j][1] += uy * push
    for px, py, n, status in pts:
        r = 6.5
        cv.ellipse([px - r, py - r, px + r, py + r],
                   fill=STATUS[status][1], outline="white", width=1)
        cv.text((px, py), str(n), font=fnum, fill="white", anchor="mm")

# ---------------------------------------------------------------- the day's data
MASTHEAD = "Sunday 29 November 2026"
SUBHEAD = ("Spain swings right · Pakistan sends troops to Saudi Arabia · "
           "Two tankers hit mines in Hormuz")
TOP_STRIP = ("THE WORLD IN ONE DAY · 36 STORIES · 8 REGIONS · 12 FIELDS · "
             "ALL FIRST REPORTED ON SUNDAY 29 NOVEMBER 2026")

REGIONS = [
    ("EUROPE", 10, (16, 32, 64)), ("MIDDLE EAST", 10, (178, 34, 34)),
    ("EAST & SE ASIA", 7, (22, 110, 58)), ("OCEANIA", 2, (16, 90, 130)),
    ("N. AMERICA", 2, (176, 112, 8)), ("SUB-SAHARAN AFRICA", 1, (110, 60, 120)),
    ("SOUTH ASIA", 2, (200, 120, 40)), ("LATIN AMERICA", 2, (60, 120, 90)),
]

FIELDS = [
    ("War", 3), ("Disaster", 3), ("Politics", 5), ("Diplomacy", 3),
    ("Security", 2), ("Markets", 1), ("Rights", 3), ("Business", 1),
    ("Justice", 2), ("Economy", 2), ("Sport", 8), ("Tech", 3),
]

STATS = [
    ("186", "seats for PP+Vox in Spain (176 needed)"),
    ("79%", "turnout in Spain, highest since 1982"),
    ("1,017", "drones Russia says it downed overnight"),
    ("3M", "rials per dollar — record low for Iran's currency"),
    ("2M+", "barrels on supertanker hit by a mine in Hormuz"),
]

TIMELINE = [
    ("01:30", "Bondi hero"),
    ("08:30", "1,017 drones"),
    ("09:00", "Troops to Saudi"),
    ("12:30", "Hormuz tankers"),
    ("15:00", "Swiss vote yes"),
    ("16:00", "Antonelli wins"),
    ("19:00", "Spain polls close"),
    ("21:00", "PP+Vox win"),
]

LEADS = [
    {"n": 1, "place": "MADRID", "status": "O", "art": "ballot_sash",
     "badge": "186 SEATS", "pin": (-3.70, 40.42), "source": "Reuters",
     "headline": "Spain swings right as PP and Vox win a majority",
     "summary": ("PP 134 seats, Vox 52; their 186-seat bloc clears the 176 "
                 "needed. Turnout ~79%, the highest since 1982. Sánchez "
                 "concedes; Feijóo set to lead, Vox in national government "
                 "for the first time since Franco."),
     "why": ("Europe's biggest election upset of the year hands the far "
             "right a share of power in a major EU state.")},
    {"n": 2, "place": "ISLAMABAD / JEDDAH", "status": "O", "art": "troops",
     "badge": "TROOPS SENT", "pin": (73.06, 33.72), "source": "AP / Reuters",
     "headline": "Pakistan sends troops to defend Saudi Arabia",
     "summary": ("Pakistan's military says it will deploy troops under the "
                 "Mecca defence pact after Houthi strikes on Jeddah. Numbers "
                 "undisclosed; the coalition says it downed three cruise "
                 "missiles and a drone."),
     "why": ("The first deployment under the August pact turns a paper "
             "alliance into a real front line.")},
    {"n": 3, "place": "STRAIT OF HORMUZ", "status": "R", "art": "tanker",
     "badge": "2 TANKERS HIT", "pin": (56.27, 26.57), "source": "Tasnim / Reuters",
     "headline": "Iran says two tankers hit mines in the strait",
     "summary": ("Tehran says a supertanker carrying 2M+ barrels exploded "
                 "after hitting a mine off Oman, and a second tanker was hit "
                 "leaving the strait. Washington rejects the claims; neither "
                 "vessel is named."),
     "why": ("Unverified, but any mine in Hormuz moves oil prices and "
             "navies within hours.")},
]

MEDIUMS = [
    {"n": 4, "place": "KYIV", "status": "R", "art": "drones_night",
     "chip": "1,017 DOWNED", "pin": (30.52, 50.45), "source": "AP",
     "headline": "Russia says 1,017 drones downed in a night",
     "summary": ("Second straight night over 1,000; 542 headed for Moscow. "
                 "Four killed on both sides.")},
    {"n": 5, "place": "BERN", "status": "O", "art": "ballot",
     "chip": "54.3% YES", "pin": (7.45, 46.95), "source": "Reuters",
     "headline": "Swiss voters ease arms exports, ban loud fireworks",
     "summary": ("War Materiel Act passes 54.3%, opening exports to 36 "
                 "partners at war. Fireworks banned.")},
    {"n": 6, "place": "JERUSALEM", "status": "R", "art": "parliament",
     "chip": "TALKS COLLAPSE", "pin": (35.21, 31.77), "source": "AP / CNN",
     "headline": "Eisenkot ends unity talks with Netanyahu",
     "summary": ("Two-hour meeting ends with no deal. Eisenkot's 48-seat "
                 "bloc heads for minority rule.")},
    {"n": 7, "place": "GAZA", "status": "O", "art": "summit",
     "chip": "ISF PILOT", "pin": (34.47, 31.50), "source": "Reuters",
     "headline": "Israel approves pilot Gaza stabilisation force",
     "summary": ("Cabinet backs an 'initial pilot' force to disarm Hamas, "
                 "starting in Rafah. Five states join.")},
    {"n": 8, "place": "WEST KORDOFAN", "status": "R", "art": "village",
     "chip": "14 KILLED", "pin": (28.25, 11.89), "source": "AFP",
     "headline": "Drone attacks kill 14 civilians in Sudan",
     "summary": ("Eight killed in a vehicle near Fakouki, six at a market "
                 "in Khuwairat. Army denies blame.")},
    {"n": 9, "place": "GOPALGANJ", "status": "R", "art": "crowd",
     "chip": "2 KILLED", "pin": (89.83, 23.00), "source": "Al Jazeera",
     "headline": "Two killed in clashes ahead of Hasina return",
     "summary": ("Banned Awami League supporters clash with the BNP; "
                 "Molotovs thrown. Hasina returns 16 Dec.")},
    {"n": 10, "place": "KOHLU", "status": "R", "art": "mine",
     "chip": "11 KILLED", "pin": (69.25, 29.90), "source": "Reuters",
     "headline": "Gunmen kill 11 coal miners in Balochistan",
     "summary": ("Gunmen ambushed two trucks of miners, marched them into "
                 "the mountains and killed them.")},
    {"n": 11, "place": "WASHINGTON", "status": "R", "art": "satellite",
     "chip": "NEVER HAPPENED", "pin": (-77.04, 38.91), "source": "Reuters",
     "headline": "SpaceX denies Iran used Starlink on US forces",
     "summary": ("Musk's firm: 'patently false… Because it never happened'. "
                 "Pentagon also denies it.")},
    {"n": 12, "place": "TEHRAN", "status": "O", "art": "markets",
     "chip": "3M RIALS/$", "pin": (51.39, 35.69), "source": "Reuters / AP",
     "headline": "Rial crosses 3 million per dollar, a record low",
     "summary": ("The dollar breached 3,000,000 rials on the free market "
                 "for the first time. Inflation 88.7%.")},
    {"n": 13, "place": "BEIJING", "status": "R", "art": "flags",
     "chip": "NO STOPPING", "pin": (116.41, 39.90), "source": "Reuters",
     "headline": "China says reunification cannot be stopped",
     "summary": ("Beijing answers Taiwan's local elections, where the DPP "
                 "doubled its areas, and urges dialogue.")},
    {"n": 14, "place": "WASHINGTON", "status": "R", "art": "storm",
     "chip": "63M ON ALERT", "pin": (-98.58, 39.83), "source": "CBS / NPR",
     "headline": "Weather alerts cover 63 million as travel peaks",
     "summary": ("Wind advisories in 12+ states, gusts to 60 mph; 1,600+ "
                 "flights delayed, 450 cancelled.")},
    {"n": 15, "place": "VIENNA", "status": "O", "art": "refinery",
     "chip": "NO CHANGE", "pin": (16.37, 48.21), "source": "Reuters",
     "headline": "OPEC+ holds output targets, 2027 quotas undecided",
     "summary": ("Ministers keep targets for Q1 2027; a capacity row means "
                 "no 2027 quotas are listed.")},
]

# (number, place, clause, source, status letter)
ALSO = [
    (16, "RAMALLAH", "First death penalty sought under new Israeli law", "Reuters", "O"),
    (17, "TOKYO", "Japan births rise first time in 11 years", "Japan Times", "O"),
    (18, "INCHEON", "Tugboat and fishing boat collide; captain missing", "Yonhap", "R"),
    (19, "HONG KONG", "Big warehouse fire in Tsing Yi near oil depot", "Dimsum Daily", "R"),
    (20, "LONDON", "France win inaugural rugby Nations Championship, beat South Africa 40–34", "RFI", "O"),
    (21, "BOLOGNA", "Italy win Davis Cup for 4th straight year, beat Spain 2–1", "Sky Sports", "O"),
    (22, "LUSAIL", "Kimi Antonelli wins Qatar Grand Prix ahead of Russell", "CBC", "O"),
    (23, "SÃO PAULO", "Palmeiras win Copa Libertadores, beat Estudiantes 1–0", "FIFA", "O"),
    (24, "VALENCIA", "Marc Márquez ends MotoGP career with 2nd at Valencia GP", "BBC", "O"),
    (25, "SYDNEY", "England win T20 series 3–1 over Australia", "BBC", "O"),
    (26, "SEOUL", "Korea R&D spending rises 6.3% to $104.1bn in 2025", "Yonhap", "O"),
    (27, "BAGHDAD", "Iraqi court sentences 7 French ISIS members to life", "AFP", "O"),
    (28, "SYDNEY", "Bondi hero Ahmed al-Ahmed awarded Cross of Valour", "Reuters", "O"),
    (29, "SANA'A", "Houthis offer ceasefire via Oman", "AP", "R"),
    (30, "ALCÂNTARA", "Innospace Sebit rocket test succeeds, reaching 28.6 km", "Korea JoongAng Daily", "O"),
    (31, "LEITH HILL", "BBC tells story of Darwin's “worm stone”", "BBC", "R"),
    (32, "NINGBO", "“Dolphin skin” coating cuts supertanker fuel 2.6%", "SCMP", "R"),
    (33, "SEOUL", "Samsung to unveil first in-house humanoid at CES 2027", "Korea JoongAng Daily", "R"),
    (34, "DUBAI", "Fiji win Dubai Sevens, beating Argentina 21–14", "SVNS", "O"),
    (35, "LONDON", "Princess of Wales's “Heal” airs on BBC One", "BBC", "O"),
    (36, "LA CORUÑA", "Barcelona thrash Deportivo 5–1, Raphinha hat-trick", "Reuters", "O"),
]

ALSO_PINS = {
    16: (35.20, 31.90), 17: (139.69, 35.68), 18: (126.71, 37.46),
    19: (114.17, 22.32), 20: (-0.13, 51.51), 21: (11.34, 44.49),
    22: (51.53, 25.48), 23: (-46.63, -23.55), 24: (-0.38, 39.47),
    25: (151.21, -33.86), 26: (126.98, 37.57), 27: (44.36, 33.31),
    28: (151.21, -33.86), 29: (44.21, 15.35), 30: (-44.41, -2.38),
    31: (-0.27, 51.18), 32: (121.56, 29.87), 33: (126.98, 37.57),
    34: (55.27, 25.20), 35: (-0.13, 51.51), 36: (-8.40, 43.36),
}

DATE_LEFT = [
    ("Myanmar airstrikes toll >70", "first reported 28 Nov"),
    ("OpenAI countersues Apple", "filed 27 Nov"),
    ("Mashaba elected Johannesburg mayor", "27 Nov"),
    ("Honduras bus crash, 9 killed", "28 Nov"),
    ("Mike Love dies at 85", "28 Nov"),
    ("Tbilisi pro-EU rally", "28 Nov"),
    ("Queen Camilla open letter", "28 Nov"),
    ("Sudan army retakes Samsour", "28 Nov"),
    ("Marsa Virgo hijack off Yemen", "28 Nov"),
    ("Saudi Vision 2030 shift", "published 28 Nov"),
    ("Belgium orders Google to halt AI data centre", "28 Nov"),
    ("Dangote refinery IPO $47bn", "28 Nov"),
    ("Webb galaxy LAP1-B", "announced 26 Nov"),
    ("Vienna men rally", "held 28 Nov"),
]
DATE_NOT_YET = [
    "Eisenkot minority government deadline (6 Dec)",
    "Hasina returns to Bangladesh (16 Dec)",
    "Gaza ISF pilot timetable/size (unspecified)",
    "OPEC+ next meeting (June 2027)",
    "Samsung humanoid unveiling (CES, Jan 2027)",
]

FOOTER_SOURCES = ("Reuters, AP, AFP, BBC, Al Jazeera, The Guardian, "
                   "Korea JoongAng Daily, SVNS")

# ---------------------------------------------------------------- page chrome
def place_band(cv, x, y, w, h, place, status):
    """Dark band under an illustration: place left, status letter right."""
    cv.rectangle([x, y, x + w, y + h], fill=NAVY)
    f = caps(9 if w > 200 else 8, 700)
    cv.text((x + 5, y + h / 2), place, font=f, fill="white", anchor="lm")
    letter, colour = STATUS[status]
    r = h / 2 - 2
    cx = x + w - r - 4
    cv.ellipse([cx - r, y + 2, cx + r, y + h - 2], fill=colour,
               outline="white", width=1)
    cv.text((cx, y + h / 2), letter, font=caps(8, 700), fill="white",
            anchor="mm")


def chip_tag(cv, x, y, w, text):
    """Small gold chip pinned to the top-left of a medium illustration."""
    f = caps(8, 700)
    tw = cv.textlength(text, font=f) + 10
    tw = min(tw, w)
    cv.rectangle([x, y, x + tw, y + 13], fill=GOLD)
    cv.text((x + tw / 2, y + 6.5), shorten(cv, text, f, tw - 4), font=f,
            fill=NAVY, anchor="mm")


def badge_stamp(cv, x, y, w, text):
    """Red badge across the top of a lead illustration."""
    f = caps(10, 700)
    tw = cv.textlength(text, font=f) + 14
    cv.rectangle([x, y, x + tw, y + 17], fill=CRIMSON)
    cv.text((x + tw / 2, y + 8.5), text, font=f, fill="white", anchor="mm")


def number_tab(cv, x, y, n, size=11):
    f = caps(size, 700)
    pill(cv, x, y, 20, 16, NAVY)
    cv.text((x + 10, y + 8), str(n), font=f, fill="white", anchor="mm")


# ---------------------------------------------------------------- build
def build_page():
    img = Image.new("RGB", (PW, PH), PAPER)
    cv = ImageDraw.Draw(img)

    # --- top strip
    cv.rectangle([0, 0, PW, 18], fill=NAVY)
    cv.text((PW // 2, 9), TOP_STRIP, font=caps(10, 600), fill="white",
            anchor="mm")

    # --- masthead
    cv.text((PW // 2, 36), MASTHEAD, font=display(40, 900), fill=INK,
            anchor="mm")
    cv.text((PW // 2, 70), SUBHEAD, font=display_it(14, 600), fill=CRIMSON,
            anchor="mm")

    # --- region bar + names
    seg_x = MARGIN
    for name, total, col in REGIONS:
        seg = CW * total / 36.0
        cv.rectangle([seg_x, 84, seg_x + seg, 97], fill=col)
        if seg >= 16:
            cv.text((seg_x + seg / 2, 90.5), str(total), font=caps(9, 700),
                    fill="white", anchor="mm")
        seg_x += seg
    names = " · ".join(f"{n} {t}" for n, t, _ in REGIONS)
    cv.text((PW // 2, 101), names, font=caps(9, 600), fill=SOFT, anchor="ma")

    # --- fields, two lines
    fa = "12 FIELDS — " + " · ".join(f"{n} {t}" for n, t in FIELDS[:9])
    fb = " · ".join(f"{n} {t}" for n, t in FIELDS[9:])
    cv.text((PW // 2, 115), fa, font=serif(10), fill=INK, anchor="ma")
    cv.text((PW // 2, 129), fb, font=serif(10), fill=INK, anchor="ma")

    # --- stat band
    y = 142
    cv.line([MARGIN, y, MARGIN + CW, y], fill=RULE, width=1)
    cell = CW / 5.0
    for i, (num, lab) in enumerate(STATS):
        cx = MARGIN + cell * (i + 0.5)
        cv.text((cx, y + 13), num, font=display(24, 900), fill=NAVY,
                anchor="mm")
        ll = wrap(cv, lab, caps(9, 600), cell - 14)
        ly = y + 26
        for line in ll[:2]:
            cv.text((cx, ly), line, font=caps(9, 600), fill=SOFT, anchor="ma")
            ly += 11
        if i < 4:
            sx = MARGIN + cell * (i + 1)
            cv.line([sx, y + 4, sx, y + 40], fill=RULE, width=1)
    y += 44
    cv.line([MARGIN, y, MARGIN + CW, y], fill=RULE, width=1)

    # --- UTC timeline
    cv.rectangle([0, y, PW, y + 20], fill=NAVY)
    ft = caps(10, 700)
    cv.text((MARGIN + 2, y + 10), "THE DAY IN UTC", font=ft, fill=GOLD,
            anchor="lm")
    label_w = cv.textlength("THE DAY IN UTC", font=ft) + 16
    avail = CW - label_w
    slot = avail / len(TIMELINE)
    ftime, fev = caps(9.5, 700), caps(8.5, 600)
    for i, (t, ev) in enumerate(TIMELINE):
        pair = cv.textlength(t, font=ftime) + 4 + cv.textlength(ev, font=fev)
        px = MARGIN + label_w + slot * i + (slot - pair) / 2
        cv.text((px, y + 10), t, font=ftime, fill=GOLD, anchor="lm")
        cv.text((px + cv.textlength(t, font=ftime) + 4, y + 10), ev,
                font=fev, fill="white", anchor="lm")
    y += 20

    # --- leads: three equal columns, art on top
    y += 4
    gap = 10
    col_w = (CW - 2 * gap) // 3
    xs = [MARGIN + i * (col_w + gap) for i in range(3)]
    art_h = 94
    blocks = []
    for s in LEADS:
        hl = fit_lines(cv, wrap(cv, s["headline"], display(15.5, 700), col_w),
                       display(15.5, 700), col_w, 3)
        sm = fit_lines(cv, wrap(cv, s["summary"], serif(11), col_w),
                       serif(11), col_w, 3)
        pw = cv.textlength("WHY IT MATTERS ", font=caps(9, 700))
        # first why-line shares room with the label; the rest go full width
        first = wrap(cv, s["why"], serif(10.5, italic=True), col_w - pw)
        wl = []
        if first:
            used = first[0]
            remainder = s["why"][len(used):].strip()
            rest = wrap(cv, remainder, serif(10.5, italic=True), col_w)
            wl = [used] + rest
        wl = fit_lines(cv, wl, serif(10.5, italic=True), col_w, 2)
        ch = (art_h + 4 + 17 + 4 + len(hl) * line_h(display(15.5, 700))
              + 3 + len(sm) * line_h(serif(11)) + 4
              + len(wl) * line_h(serif(10.5, italic=True)))
        blocks.append((hl, sm, wl, ch))
    row_h = max(b[3] for b in blocks) + 14
    for s, (hl, sm, wl, _ch), x in zip(LEADS, blocks, xs):
        yy = y
        ART[s["art"]](cv, x, yy, col_w, art_h)
        badge_stamp(cv, x, yy, col_w, s["badge"])
        number_tab(cv, x + 4, yy + art_h - 20, s["n"])
        yy += art_h + 4
        place_band(cv, x, yy, col_w, 17, s["place"], s["status"])
        yy += 17 + 4
        fh = display(15.5, 700)
        for line in hl:
            cv.text((x, yy), line, font=fh, fill=INK, anchor="la")
            yy += line_h(fh)
        yy += 3
        fs = serif(11)
        for line in sm:
            cv.text((x, yy), line, font=fs, fill=(40, 40, 40), anchor="la")
            yy += line_h(fs)
        yy += 4
        pf, fi = caps(9, 700), serif(10.5, italic=True)
        cv.text((x, yy), "WHY IT MATTERS ", font=pf, fill=CRIMSON, anchor="la")
        pw = cv.textlength("WHY IT MATTERS ", font=pf)
        for i, line in enumerate(wl):
            lx = x + (pw if i == 0 else 0)
            cv.text((lx, yy), line, font=fi, fill=(40, 40, 40), anchor="la")
            yy += line_h(fi)
        cv.text((x + col_w, y + row_h - 11), s["source"],
                font=caps(8.5, 600), fill=FAINT, anchor="ra")
    y += row_h

    # --- mediums: two rows of six
    y += 4
    mgap = 8
    mcol = (CW - 5 * mgap) // 6
    mxs = [MARGIN + i * (mcol + mgap) for i in range(6)]
    mart_h = 46
    for row in range(2):
        stories = MEDIUMS[row * 6:(row + 1) * 6]
        mblocks = []
        for s in stories:
            hl = fit_lines(cv, wrap(cv, s["headline"], display(11.5, 700), mcol),
                           display(11.5, 700), mcol, 2)
            sm = fit_lines(cv, wrap(cv, s["summary"], serif(9.5), mcol),
                           serif(9.5), mcol, 3)
            ch = (mart_h + 3 + 14 + 3 + len(hl) * line_h(display(11.5, 700))
                  + 2 + len(sm) * line_h(serif(9.5)))
            mblocks.append((hl, sm, ch))
        mrow_h = max(b[2] for b in mblocks) + 10
        for s, (hl, sm, _ch), x in zip(stories, mblocks, mxs):
            yy = y
            ART[s["art"]](cv, x, yy, mcol, mart_h)
            chip_tag(cv, x, yy, mcol, s["chip"])
            number_tab(cv, x + 3, yy + mart_h - 17, s["n"], size=10)
            yy += mart_h + 3
            place_band(cv, x, yy, mcol, 14, s["place"], s["status"])
            yy += 14 + 3
            fh = display(11.5, 700)
            for line in hl:
                cv.text((x, yy), line, font=fh, fill=INK, anchor="la")
                yy += line_h(fh)
            yy += 2
            fs = serif(9.5)
            for line in sm:
                cv.text((x, yy), line, font=fs, fill=(40, 40, 40), anchor="la")
                yy += line_h(fs)
            cv.text((x + mcol, y + mrow_h - 9), s["source"],
                    font=caps(7.5, 600), fill=FAINT, anchor="ra")
        y += mrow_h
        if row == 0:
            y += 4

    # --- map + ALSO
    y += 4
    row_top = y
    map_w, also_gap = 384, 12
    also_x = MARGIN + map_w + also_gap
    also_w = PW - MARGIN - also_x
    cv.text((MARGIN, y + 7), "WHERE IT HAPPENED", font=caps(11, 700),
            fill=INK, anchor="la")
    cv.text((also_x, y + 7), "ALSO ON SUNDAY 29 NOVEMBER",
            font=caps(11, 700), fill=INK, anchor="la")
    y += 16
    map_h = 138
    pins = [(s["n"], s["pin"], s["status"]) for s in LEADS + MEDIUMS]
    render_map(cv, MARGIN, y, map_w, map_h, pins)
    leg = ("HOW SURE — O OFFICIAL: authority's word · R REPORTED: press "
           "report · C CLAIM: one side's account")
    leg_lines = wrap(cv, leg, serif(8), map_w)
    ly = y + map_h + 4
    for line in leg_lines:
        cv.text((MARGIN, ly), line, font=serif(8), fill=FAINT, anchor="la")
        ly += 10
    acol = (also_w - 10) // 2
    af, anf = serif(8.5), caps(8.5, 700)
    num_slot = max(cv.textlength(str(n), font=anf) for n in range(16, 37))
    text_off = num_slot + 2
    for ci, chunk in enumerate((ALSO[:11], ALSO[11:])):
        ax = also_x + ci * (acol + 10)
        ay = y + 5
        for n, place, clause, src, letter in chunk:
            rest = shorten(cv, f"{place} — {clause} ({src}) {letter}", af,
                           acol - text_off)
            base = ay + af.getmetrics()[0]
            cv.text((ax + num_slot, base), str(n), font=anf, fill=NAVY,
                    anchor="rs")
            cv.text((ax + text_off, base), rest, font=af, fill=INK, anchor="ls")
            ay += 9
    y = row_top + 184

    # --- DATE CHECK
    cv.rectangle([MARGIN, y, MARGIN + CW, y + 56], outline=CRIMSON, width=2)
    tf = caps(10, 700)
    tw = cv.textlength("DATE CHECK ", font=tf)
    left_txt = ("Every story above was first reported on Sunday 29 "
                "November 2026. Left out as earlier news: "
                + " · ".join(f"{t} ({d})" for t, d in DATE_LEFT)
                + ". NOT YET: " + " · ".join(DATE_NOT_YET) + ".")
    dc_lines = wrap(cv, left_txt, serif(9), CW - 12 - tw)
    dc_lines = fit_lines(cv, dc_lines, serif(9), CW - 12, 4)
    dyy = y + 6
    cv.text((MARGIN + 6, dyy), "DATE CHECK ", font=tf, fill=CRIMSON,
            anchor="la")
    for i, line in enumerate(dc_lines):
        lx = MARGIN + 6 + (tw if i == 0 else 0)
        cv.text((lx, dyy), line, font=serif(9), fill=INK, anchor="la")
        dyy += 12
    y += 56

    # --- footer
    y += 2
    cv.text((PW // 2, y + 6),
            f"Sources: {FOOTER_SOURCES}. Every drawing original.",
            font=serif(8.5), fill=FAINT, anchor="ma")
    y += 12
    print("final y:", y, "of", PH)
    return img


if __name__ == "__main__":
    out = os.path.join(HERE, "entry.png")
    build_page().save(out)
    print("saved", out)
