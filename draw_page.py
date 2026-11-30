#!/usr/bin/env python3
"""Render the news-image-20261129 round-1 entry: a single 1024x1024 PNG
that sums up Sunday 29 November 2026 in 36 stories (3 leads, 12 mediums,
21 ALSO), every one first reported that day.

Page order: navy top strip, date masthead with red subhead, region share
bar, field counts, five-cell stat band, UTC timeline, three lead columns,
two rows of six mediums, a numbered world map next to the ALSO list, a
red DATE CHECK box and a sources footer. Each lead and medium gets its
own hand-drawn scene; no two scenes share a composition.
"""
import json
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- page setup
PAGE_W, PAGE_H = 1024, 1024
EDGE = 22
INNER = PAGE_W - 2 * EDGE          # 980 columns of usable width

INKSET = {
    "paper": (250, 247, 240),
    "ink": (26, 24, 20),
    "soft": (58, 54, 46),
    "faint": (122, 116, 104),
    "rule": (196, 188, 172),
    "navy": (16, 32, 64),
    "red": (178, 34, 34),
    "gold": (255, 214, 64),
    "sea": (176, 208, 224),
    "land": (232, 222, 196),
    "coast": (140, 128, 100),
}

# grade letter -> (letter shown, dot colour)
GRADES = {
    "O": ("O", (22, 110, 58)),     # OFFICIAL: an authority's word
    "R": ("R", (178, 34, 34)),     # REPORTED: press report
    "C": ("C", (176, 112, 8)),     # CLAIM: one side's account
}

# ---------------------------------------------------------------- font loading
def _variable(path, size, weight):
    face = ImageFont.truetype(path, size)
    try:
        face.set_variation_by_axes([weight])
    except Exception:
        pass
    return face


def _plain(name, size):
    return ImageFont.truetype(os.path.join(BASE, "fonts", name), size)


def font_display(size, weight=900):
    return _variable(os.path.join(BASE, "fonts", "PlayfairDisplay.ttf"),
                     size, weight)


def font_display_it(size, weight=600):
    return _variable(
        os.path.join(BASE, "fonts", "PlayfairDisplay-Italic.ttf"),
        size, weight)


def font_serif(size, bold=False, italic=False):
    if bold:
        fname = "PTSerif-Bold.ttf"
    elif italic:
        fname = "PTSerif-Italic.ttf"
    else:
        fname = "PTSerif-Regular.ttf"
    return _plain(fname, size)


def font_caps(size, weight=600):
    return _variable(os.path.join(BASE, "fonts", "Oswald.ttf"), size, weight)


# ---------------------------------------------------------------- text helpers
def flow(d, text, face, width):
    """Greedy word wrap; returns the lines that fit inside `width`."""
    pieces = text.split()
    lines, current = [], ""
    for piece in pieces:
        attempt = (current + " " + piece).strip()
        if d.textlength(attempt, font=face) <= width or current == "":
            current = attempt
        else:
            lines.append(current)
            current = piece
    if current:
        lines.append(current)
    return lines


def trim_lines(d, lines, face, width, limit):
    """Keep at most `limit` lines, ellipsising the last one if trimmed."""
    lines = list(lines)
    if len(lines) <= limit:
        return lines
    out = lines[:limit]
    while out and d.textlength(out[-1] + "…", font=face) > width:
        out[-1] = out[-1][:-1].rstrip(" ,;:")
    if out[-1]:
        out[-1] = out[-1] + "…"
    else:
        out[-1] = "…"
    return out


def rise(face, factor=1.24):
    return math.ceil(face.size * factor)


def clip_text(d, text, face, width):
    if d.textlength(text, font=face) <= width:
        return text
    while text and d.textlength(text + "…", font=face) > width:
        text = text[:-1].rstrip(" ,;:")
    return text + "…"


# ---------------------------------------------------------------- shape helpers
def round_tag(d, x, y, w, h, fill):
    d.rounded_rectangle((x, y, x + w, y + h), radius=h // 2, fill=fill)


def burst(d, cx, cy, outer, inner, colour, points=12):
    pts = []
    for i in range(points * 2):
        r = outer if i % 2 == 0 else inner
        ang = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=colour)


def city(d, x, y, w, h, seed, paint, glass=(255, 214, 64)):
    """Deterministic building silhouettes along the bottom of a box."""
    x, y, w, h = int(x), int(y), int(w), int(h)
    rnd = random.Random(seed)
    bx = x
    while bx < x + w - 8:
        bw = rnd.randint(12, 30)
        bh = rnd.randint(int(h * 0.35), int(h * 0.85))
        d.rectangle((bx, y + h - bh, min(bx + bw, x + w), y + h), fill=paint)
        for wy in range(y + h - bh + 4, y + h - 4, 7):
            for wx in range(bx + 3, min(bx + bw, x + w) - 3, 6):
                if rnd.random() < 0.45:
                    d.rectangle((wx, wy, wx + 2, wy + 3), fill=glass)
        bx += bw + rnd.randint(1, 4)


def sea(d, x, y, w, h, colour, lines=4):
    for i in range(lines):
        yy = y + h * (i + 1) / (lines + 1)
        pts = []
        for px in range(int(x), int(x + w) + 1, 8):
            pts.append((px, yy + 3 * math.sin((px - x) / 14.0 + i)))
        d.line(pts, fill=colour, width=2)


def disc(d, cx, cy, r, colour):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=colour)


def earth(d, x, y, w, h, colour):
    d.rectangle((x, y + h * 0.72, x + w, y + h), fill=colour)

# ---------------------------------------------------------------- scenes
# Every scene paints strictly inside (ox, oy, w, h). Palettes and
# compositions differ per scene so no two stories share a look.

def scene_blast(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(52, 44, 40))
    smoke = (96, 88, 80)
    for fx, fy, r in [(0.3, 0.42, 26), (0.55, 0.30, 32), (0.75, 0.45, 22)]:
        d.ellipse((X(fx) - r, Y(fy) - r, X(fx) + r, Y(fy) + r), fill=smoke)
    burst(d, X(0.55), Y(0.42), 30, 13, (255, 176, 32))
    burst(d, X(0.55), Y(0.42), 16, 7, (255, 236, 160))
    earth(d, ox, oy, w, h, (38, 32, 28))
    for bx, bw, bh in [(0.08, 0.16, 0.16), (0.30, 0.12, 0.10),
                       (0.72, 0.18, 0.13)]:
        d.polygon([(X(bx), oy + h), (X(bx + bw / 2), Y(1 - bh)),
                   (X(bx + bw), oy + h)], fill=(24, 20, 18))
    d.rectangle((X(0.55), Y(0.88), X(0.63), Y(0.96)), fill=(200, 60, 48))
    d.rectangle((X(0.55), Y(0.84), X(0.63), Y(0.88)), fill=(240, 200, 120))


def scene_ballot_atom(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(18, 52, 88))
    ex, ey = X(0.62), Y(0.42)
    for _ in range(3):
        # crossed ellipses read as an atom at this size
        d.ellipse((ex - 34, ey - 13, ex + 34, ey + 13),
                  outline=(255, 214, 64), width=3)
        d.ellipse((ex - 13, ey - 34, ex + 13, ey + 34),
                  outline=(255, 214, 64), width=3)
    disc(d, ex, ey, 7, (255, 214, 64))
    d.rectangle((X(0.10), Y(0.62), X(0.42), Y(0.92)), fill=(240, 238, 230))
    d.rectangle((X(0.10), Y(0.62), X(0.42), Y(0.70)), fill=(178, 34, 34))
    d.rectangle((X(0.22), Y(0.66), X(0.30), Y(0.70)), fill=(16, 32, 64))
    d.polygon([(X(0.24), Y(0.52)), (X(0.30), Y(0.60)),
               (X(0.27), Y(0.60))], fill=(255, 255, 255))
    d.rectangle((X(0.52), Y(0.86), X(0.92), Y(0.92)), fill=(255, 214, 64))


def scene_ballot_sash(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(12, 64, 48))
    burst(d, X(0.86), Y(0.20), 14, 6, (255, 214, 64))
    # ballot box, left: white box, red lid, paper slip sticking out
    d.rectangle((X(0.06), Y(0.50), X(0.40), Y(0.92)), fill=(245, 242, 234))
    d.rectangle((X(0.06), Y(0.50), X(0.40), Y(0.60)), fill=(178, 34, 34))
    d.rectangle((X(0.20), Y(0.54), X(0.26), Y(0.60)), fill=(12, 64, 48))
    d.polygon([(X(0.20), Y(0.34)), (X(0.30), Y(0.40)),
               (X(0.27), Y(0.54)), (X(0.17), Y(0.48))], fill=(255, 255, 255))
    # parliament, right: cream hall, gold dome, pediment, columns
    d.rectangle((X(0.52), Y(0.56), X(0.94), Y(0.92)), fill=(240, 238, 230))
    d.polygon([(X(0.50), Y(0.56)), (X(0.73), Y(0.40)),
               (X(0.96), Y(0.56))], fill=(178, 34, 34))
    d.ellipse((X(0.66), Y(0.26), X(0.80), Y(0.42)), fill=(255, 214, 64))
    for cx in [0.56, 0.66, 0.76, 0.86]:
        d.rectangle((X(cx), Y(0.62), X(cx + 0.04), Y(0.92)),
                    fill=(150, 138, 112))


def scene_drones_night(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(10, 16, 40))
    rnd = random.Random(7)
    for _ in range(40):
        sx = ox + 3 + rnd.random() * (w - 6)
        sy = oy + 3 + rnd.random() * (h * 0.6 - 6)
        d.ellipse((sx - 1, sy - 1, sx + 1, sy + 1), fill=(255, 255, 255))
    city(d, ox, oy + h * 0.45, w, h * 0.55, 11, (74, 88, 134))
    disc(d, X(0.86), Y(0.28), 7, (240, 230, 200))
    for i in range(6):
        sx, sy = X(0.08 + 0.14 * i), Y(0.32 + 0.05 * (i % 3))
        d.line((sx, sy, sx + w * 0.15, sy - h * 0.17),
               fill=(255, 140, 100), width=3)
        d.ellipse((sx + w * 0.13, sy - h * 0.22, sx + w * 0.17, sy - h * 0.09),
                  fill=(255, 214, 64))


def scene_missile(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(24, 38, 66))
    d.polygon([(ox, oy + h), (X(0.5), Y(0.55)), (ox + w, oy + h)],
              fill=(52, 60, 84))
    d.line((X(0.15), Y(0.85), X(0.55), Y(0.25)), fill=(255, 214, 64), width=3)
    d.line((X(0.85), Y(0.85), X(0.60), Y(0.30)), fill=(255, 120, 90), width=3)
    burst(d, X(0.58), Y(0.28), 16, 7, (255, 236, 160))
    d.polygon([(X(0.52), Y(0.24)), (X(0.56), Y(0.14)),
               (X(0.60), Y(0.24))], fill=(240, 238, 230))


def scene_rally(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(88, 20, 28))
    d.rectangle((ox, Y(0.62), ox + w, oy + h), fill=(40, 12, 16))
    for i, fx in enumerate([0.12, 0.32, 0.52, 0.72, 0.90]):
        col = (255, 214, 64) if i % 2 else (245, 242, 234)
        d.line((X(fx), Y(0.62), X(fx), Y(0.18)), fill=col, width=2)
        d.polygon([(X(fx), Y(0.18)), (X(fx + 0.10), Y(0.26)),
                   (X(fx), Y(0.34))], fill=col)
    rnd = random.Random(21)
    for _ in range(26):
        cx = ox + rnd.random() * w
        cy = oy + h * (0.68 + rnd.random() * 0.28)
        d.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=(245, 242, 234))
    d.rectangle((X(0.38), Y(0.50), X(0.62), Y(0.64)), fill=(255, 214, 64))


def scene_markets(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(232, 240, 232))
    bars = [0.25, 0.35, 0.30, 0.55, 0.48, 0.72, 0.66, 0.90]
    bw = w / len(bars)
    for i, v in enumerate(bars):
        bx = ox + i * bw + 2
        d.rectangle((bx, Y(1 - v), bx + bw - 4, Y(0.92)),
                    fill=(22, 110, 58) if i % 2 == 0 else (16, 90, 130))
    d.line([(X(0.0) + 4, Y(0.78)), (X(0.45), Y(0.45)),
            (X(0.75), Y(0.52)), (ox + w - 4, Y(0.18))],
           fill=(178, 34, 34), width=3)
    d.polygon([(X(1.0) - 14, Y(0.18)), (ox + w - 4, Y(0.18)),
               (ox + w - 4, Y(0.18) + 10)], fill=(178, 34, 34))


def scene_flood(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(58, 96, 120))
    for bx, bw, bh in [(0.05, 0.24, 0.30), (0.36, 0.26, 0.38),
                       (0.70, 0.22, 0.26)]:
        d.rectangle((X(bx), Y(0.42) - h * bh, X(bx + bw), Y(0.42)),
                    fill=(240, 238, 230))
        d.polygon([(X(bx) - 4, Y(0.42) - h * bh),
                   (X(bx + bw / 2), Y(0.42) - h * bh - 12),
                   (X(bx + bw) + 4, Y(0.42) - h * bh)], fill=(178, 34, 34))
    sea(d, ox, Y(0.42), w, h * 0.58, (210, 228, 238), lines=5)
    d.ellipse((X(0.62), Y(0.66), X(0.80), Y(0.78)),
              outline=(255, 214, 64), width=3)


def scene_memorial(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(30, 28, 52))
    for cx in [0.2, 0.38, 0.55, 0.72, 0.88]:
        d.rectangle((X(cx) - 3, Y(0.55), X(cx) + 3, Y(0.88)),
                    fill=(240, 238, 230))
        d.ellipse((X(cx) - 4, Y(0.46), X(cx) + 4, Y(0.55)), fill=(255, 214, 64))
    earth(d, ox, oy, w, h, (18, 16, 32))
    d.polygon([(X(0.08), oy + h), (X(0.5), Y(0.30)), (X(0.92), oy + h)],
              fill=(48, 44, 76))


def scene_homecoming(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(250, 226, 178))
    disc(d, X(0.82), Y(0.20), 14, (255, 176, 32))
    d.rectangle((X(0.14), Y(0.45), X(0.50), Y(0.88)), fill=(178, 90, 34))
    d.polygon([(X(0.10), Y(0.48)), (X(0.32), Y(0.26)),
               (X(0.54), Y(0.48))], fill=(120, 40, 30))
    d.rectangle((X(0.28), Y(0.66), X(0.36), Y(0.88)), fill=(60, 36, 20))
    earth(d, ox, oy, w, h, (110, 160, 90))
    for cx in [0.62, 0.74, 0.86]:
        d.ellipse((X(cx) - 4, Y(0.72), X(cx) + 4, Y(0.80)), fill=(40, 40, 40))
        d.rectangle((X(cx) - 2, Y(0.80), X(cx) + 2, Y(0.94)),
                    fill=(40, 40, 40))


def scene_boat(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(20, 70, 110))
    d.rectangle((ox, oy, ox + w, Y(0.30)), fill=(140, 190, 220))
    d.polygon([(X(0.15), Y(0.55)), (X(0.85), Y(0.55)),
               (X(0.75), Y(0.72)), (X(0.25), Y(0.72))], fill=(200, 80, 40))
    d.line((X(0.5), Y(0.55), X(0.5), Y(0.30)), fill=(240, 238, 230), width=3)
    d.polygon([(X(0.5), Y(0.30)), (X(0.68), Y(0.46)),
               (X(0.5), Y(0.46))], fill=(245, 242, 234))
    sea(d, ox, Y(0.55), w, h * 0.45, (210, 228, 238), lines=3)
    d.ellipse((X(0.78), Y(0.80), X(0.94), Y(0.94)),
              outline=(255, 214, 64), width=4)


def scene_nuke(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(16, 24, 20))
    cx, cy = X(0.5), Y(0.45)
    d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30),
              outline=(255, 214, 64), width=3)
    d.ellipse((cx - 30, cy - 12, cx + 30, cy + 12),
              outline=(255, 214, 64), width=3)
    d.ellipse((cx - 12, cy - 30, cx + 12, cy + 30),
              outline=(255, 214, 64), width=3)
    disc(d, cx, cy, 6, (255, 214, 64))
    d.polygon([(X(0.78), Y(0.90)), (X(0.84), Y(0.55)),
               (X(0.90), Y(0.90))], fill=(120, 130, 120))
    d.ellipse((X(0.83), Y(0.50), X(0.87), Y(0.56)), fill=(255, 120, 90))


def scene_airfield(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(70, 78, 92))
    d.rectangle((ox, Y(0.55), ox + w, Y(0.62)), fill=(40, 44, 54))
    for i in range(6):
        d.rectangle((X(0.05 + i * 0.16), Y(0.575),
                     X(0.11 + i * 0.16), Y(0.595)), fill=(255, 214, 64))
    for dx, dy in [(0.2, 0.22), (0.5, 0.14), (0.78, 0.26)]:
        cx, cy = X(dx), Y(dy)
        d.ellipse((cx - 8, cy - 3, cx + 8, cy + 3),
                  outline=(255, 255, 255), width=2)
        d.line((cx - 8, cy, cx + 8, cy), fill=(255, 255, 255), width=2)
        d.line((cx, cy - 6, cx, cy + 6), fill=(255, 255, 255), width=2)
    d.rectangle((X(0.05), Y(0.68), X(0.30), Y(0.86)), fill=(52, 58, 72))
    d.rectangle((X(0.05), Y(0.68), X(0.30), Y(0.72)), fill=(178, 34, 34))


def scene_submarine(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(14, 44, 66))
    sea(d, ox, Y(0.05), w, h * 0.25, (120, 180, 205), lines=2)
    d.ellipse((X(0.10), Y(0.42), X(0.90), Y(0.72)), fill=(40, 52, 64))
    d.rectangle((X(0.42), Y(0.30), X(0.58), Y(0.46)), fill=(40, 52, 64))
    d.polygon([(X(0.86), Y(0.50)), (X(0.97), Y(0.57)),
               (X(0.86), Y(0.64))], fill=(40, 52, 64))
    for px in [0.22, 0.34, 0.46, 0.58, 0.70]:
        d.ellipse((X(px) - 3, Y(0.52), X(px) + 3, Y(0.58)), fill=(255, 214, 64))
    sea(d, ox, Y(0.72), w, h * 0.28, (120, 180, 205), lines=3)


def scene_flags(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(232, 228, 216))
    d.line((X(0.22), Y(0.15), X(0.22), Y(0.85)), fill=(60, 60, 60), width=3)
    d.line((X(0.78), Y(0.15), X(0.78), Y(0.85)), fill=(60, 60, 60), width=3)
    d.rectangle((X(0.22), Y(0.15), X(0.52), Y(0.42)), fill=(178, 34, 34))
    d.rectangle((X(0.22), Y(0.42), X(0.52), Y(0.48)), fill=(255, 255, 255))
    d.rectangle((X(0.48), Y(0.15), X(0.78), Y(0.42)), fill=(16, 32, 64))
    d.rectangle((X(0.48), Y(0.42), X(0.78), Y(0.48)), fill=(255, 214, 64))
    d.ellipse((X(0.38), Y(0.62), X(0.62), Y(0.86)),
              fill=(245, 242, 234), outline=(60, 60, 60), width=2)
    d.text((X(0.5), Y(0.74)), "!", font=font_caps(18, 700),
           fill=(178, 34, 34), anchor="mm")


def scene_refinery(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(96, 52, 20))
    for tx, th in [(0.10, 0.55), (0.30, 0.70), (0.55, 0.60), (0.78, 0.45)]:
        d.rectangle((X(tx), Y(0.95 - th), X(tx + 0.10), Y(0.95)),
                    fill=(52, 40, 34))
    d.rectangle((X(0.42), Y(0.60), X(0.50), Y(0.95)), fill=(52, 40, 34))
    burst(d, X(0.46), Y(0.32), 11, 5, (255, 176, 32))
    d.ellipse((X(0.46) - 8, Y(0.30) - 8, X(0.46) + 8, Y(0.30) + 8),
              fill=(255, 236, 160))
    earth(d, ox, oy, w, h, (36, 28, 24))
    d.line((ox, Y(0.10), ox + w, Y(0.10)), fill=(255, 120, 90), width=2)


def scene_court(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(232, 228, 216))
    d.polygon([(X(0.08), Y(0.30)), (X(0.5), Y(0.10)),
               (X(0.92), Y(0.30))], fill=(120, 100, 70))
    for cx in [0.16, 0.36, 0.56, 0.76]:
        d.rectangle((X(cx), Y(0.32), X(cx + 0.06), Y(0.85)),
                    fill=(200, 188, 160))
    d.rectangle((X(0.06), Y(0.85), X(0.94), Y(0.92)), fill=(120, 100, 70))
    d.rectangle((X(0.60), Y(0.55), X(0.86), Y(0.62)), fill=(120, 80, 40))
    d.line((X(0.66), Y(0.55), X(0.80), Y(0.38)), fill=(120, 80, 40), width=4)


def scene_robot(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(210, 222, 232))
    d.rectangle((X(0.30), Y(0.28), X(0.70), Y(0.62)),
                fill=(240, 244, 248), outline=(60, 80, 100), width=2)
    d.rectangle((X(0.38), Y(0.10), X(0.62), Y(0.28)),
                fill=(240, 244, 248), outline=(60, 80, 100), width=2)
    d.ellipse((X(0.44), Y(0.16), X(0.48), Y(0.22)), fill=(16, 120, 180))
    d.ellipse((X(0.52), Y(0.16), X(0.56), Y(0.22)), fill=(16, 120, 180))
    d.rectangle((X(0.62), Y(0.68), X(0.86), Y(0.92)), fill=(200, 140, 60))
    d.rectangle((X(0.62), Y(0.68), X(0.86), Y(0.74)), fill=(160, 100, 40))
    d.line((X(0.70), Y(0.45), X(0.62), Y(0.70)), fill=(60, 80, 100), width=3)
    earth(d, ox, oy, w, h, (160, 175, 190))


def scene_parliament(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(140, 170, 200))
    d.rectangle((X(0.15), Y(0.35), X(0.85), Y(0.90)), fill=(240, 238, 230))
    d.ellipse((X(0.35), Y(0.12), X(0.65), Y(0.42)), fill=(120, 140, 120))
    for cx in [0.22, 0.38, 0.54, 0.70]:
        d.rectangle((X(cx), Y(0.50), X(cx + 0.05), Y(0.90)),
                    fill=(180, 170, 150))
    d.polygon([(X(0.42), Y(0.22)), (X(0.58), Y(0.22)),
               (X(0.50), Y(0.08))], fill=(178, 34, 34))


def scene_border(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(196, 214, 170))
    d.rectangle((ox, Y(0.62), ox + w, oy + h), fill=(120, 150, 90))
    for i in range(7):
        fx = X(0.05 + i * 0.14)
        d.line((fx, Y(0.20), fx, Y(0.62)), fill=(60, 60, 60), width=2)
        d.line((fx, Y(0.28), fx + w * 0.14, Y(0.28)),
               fill=(60, 60, 60), width=1)
    d.rectangle((X(0.42), Y(0.30), X(0.58), Y(0.62)),
                fill=(245, 242, 234), outline=(60, 60, 60), width=2)
    d.text((X(0.5), Y(0.46)), "✕", font=font_caps(16, 700),
           fill=(178, 34, 34), anchor="mm")


def scene_summit(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(16, 32, 64))
    d.rectangle((X(0.10), Y(0.55), X(0.90), Y(0.92)), fill=(120, 90, 50))
    for cx in [0.22, 0.50, 0.78]:
        d.ellipse((X(cx) - 5, Y(0.40), X(cx) + 5, Y(0.50)),
                  fill=(240, 220, 180))
        d.polygon([(X(cx) - 12, Y(0.55)), (X(cx), Y(0.48)),
                   (X(cx) + 12, Y(0.55))], fill=(240, 220, 180))
    d.rectangle((X(0.30), Y(0.12), X(0.70), Y(0.32)), fill=(255, 214, 64))
    d.text((X(0.5), Y(0.22)), "SUMMIT", font=font_caps(9, 700),
           fill=(16, 32, 64), anchor="mm")


def scene_plane(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(150, 195, 225))
    d.ellipse((X(0.10), Y(0.15), X(0.30), Y(0.28)), fill=(255, 255, 255))
    d.ellipse((X(0.55), Y(0.10), X(0.80), Y(0.25)), fill=(255, 255, 255))
    d.polygon([(X(0.15), Y(0.55)), (X(0.55), Y(0.45)),
               (X(0.85), Y(0.50)), (X(0.55), Y(0.62)),
               (X(0.25), Y(0.68))], fill=(245, 242, 234))
    d.polygon([(X(0.55), Y(0.45)), (X(0.62), Y(0.30)),
               (X(0.68), Y(0.46))], fill=(200, 210, 220))
    d.polygon([(X(0.30), Y(0.62)), (X(0.36), Y(0.75)),
               (X(0.42), Y(0.60))], fill=(200, 210, 220))
    d.line((X(0.15), Y(0.55), X(0.85), Y(0.50)), fill=(178, 34, 34), width=2)


def scene_crowd(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(200, 220, 235))
    rnd = random.Random(33)
    for _ in range(30):
        cx = ox + 4 + rnd.random() * (w - 8)
        cy = oy + h * (0.55 + rnd.random() * 0.40)
        d.ellipse((cx - 4, cy - 4, cx + 4, min(cy + 4, oy + h - 2)),
                  fill=(40, 40, 40))
        if cy + 4 < oy + h - 2:
            d.rectangle((cx - 3, cy + 4, cx + 3, min(cy + 12, oy + h - 2)),
                        fill=(40, 40, 40))
    for px, py in [(0.25, 0.30), (0.60, 0.22), (0.80, 0.35)]:
        d.rectangle((X(px), Y(py), X(px + 0.14), Y(py + 0.12)),
                    fill=(245, 242, 234), outline=(178, 34, 34), width=2)
        d.line((X(px + 0.07), Y(py + 0.12), X(px + 0.07), Y(py + 0.22)),
               fill=(60, 60, 60), width=2)


def scene_troops(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(232, 222, 196))
    d.rectangle((X(0.55), Y(0.10), X(0.95), Y(0.55)), fill=(22, 110, 58))
    d.rectangle((X(0.55), Y(0.28), X(0.95), Y(0.34)), fill=(255, 255, 255))
    d.line((X(0.55), Y(0.10), X(0.55), Y(0.92)), fill=(60, 60, 60), width=3)
    for cx in [0.14, 0.30, 0.46]:
        d.ellipse((X(cx) - 5, Y(0.58), X(cx) + 5, Y(0.68)), fill=(52, 68, 44))
        d.polygon([(X(cx) - 8, Y(0.92)), (X(cx) - 6, Y(0.68)),
                   (X(cx) + 6, Y(0.68)), (X(cx) + 8, Y(0.92))],
                  fill=(52, 68, 44))
        d.rectangle((X(cx) - 2, Y(0.52), X(cx) + 2, Y(0.58)),
                    fill=(52, 68, 44))
    earth(d, ox, oy, w, h, (150, 130, 100))


def scene_tanker(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(30, 52, 76))
    d.rectangle((X(0.06), Y(0.52), X(0.60), Y(0.72)), fill=(120, 40, 32))
    d.rectangle((X(0.60), Y(0.42), X(0.72), Y(0.72)), fill=(240, 238, 230))
    for wy in [0.48, 0.56, 0.64]:
        d.rectangle((X(0.62), Y(wy), X(0.70), Y(wy + 0.04)), fill=(40, 52, 66))
    d.line((X(0.66), Y(0.42), X(0.66), Y(0.30)), fill=(240, 238, 230), width=3)
    burst(d, X(0.33), Y(0.46), 20, 9, (255, 176, 32))
    d.ellipse((X(0.33) - 8, Y(0.46) - 8, X(0.33) + 8, Y(0.46) + 8),
              fill=(255, 236, 160))
    for cx, cy, r in [(0.80, 0.26, 10), (0.88, 0.34, 7)]:
        d.ellipse((X(cx) - r, Y(cy) - r, X(cx) + r, Y(cy) + r),
                  fill=(96, 96, 96))
    sea(d, ox, Y(0.72), w, h * 0.28, (150, 190, 215), lines=3)


def scene_ballot(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(240, 236, 226))
    d.rectangle((X(0.12), Y(0.52), X(0.48), Y(0.90)), fill=(16, 32, 64))
    d.rectangle((X(0.12), Y(0.52), X(0.48), Y(0.60)), fill=(255, 255, 255))
    d.rectangle((X(0.26), Y(0.55), X(0.34), Y(0.60)), fill=(16, 32, 64))
    d.polygon([(X(0.28), Y(0.40)), (X(0.36), Y(0.48)),
               (X(0.32), Y(0.48))], fill=(255, 255, 255))
    d.ellipse((X(0.62), Y(0.22), X(0.94), Y(0.54)),
              outline=(22, 110, 58), width=4)
    d.line((X(0.68), Y(0.38), X(0.75), Y(0.47), X(0.88), Y(0.28)),
           fill=(22, 110, 58), width=4)
    d.text((X(0.72), Y(0.80)), "54.3%", font=font_caps(13, 700),
           fill=(178, 34, 34), anchor="mm")


def scene_village(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(214, 178, 130))
    for hx, hw in [(0.08, 0.22), (0.36, 0.26), (0.68, 0.20)]:
        d.rectangle((X(hx), Y(0.55), X(hx + hw), Y(0.82)),
                    fill=(160, 110, 70))
        d.polygon([(X(hx - 0.02), Y(0.55)), (X(hx + hw / 2), Y(0.38)),
                   (X(hx + hw + 0.02), Y(0.55))], fill=(120, 70, 40))
    cx, cy = X(0.78), Y(0.22)
    d.ellipse((cx - 9, cy - 3, cx + 9, cy + 3), outline=(40, 40, 40), width=2)
    d.line((cx - 9, cy, cx + 9, cy), fill=(40, 40, 40), width=2)
    d.line((cx, cy - 7, cx, cy + 7), fill=(40, 40, 40), width=2)
    d.line((cx - 6, cy + 8, cx + 6, cy + 18), fill=(120, 120, 120), width=2)
    earth(d, ox, oy, w, h, (140, 110, 70))


def scene_mine(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(180, 200, 220))
    d.polygon([(ox, oy + h), (X(0.35), Y(0.18)), (X(0.70), oy + h)],
              fill=(110, 100, 96))
    d.polygon([(X(0.45), oy + h), (X(0.75), Y(0.30)), (ox + w, oy + h)],
              fill=(90, 82, 80))
    d.polygon([(X(0.28), Y(0.18)), (X(0.35), Y(0.10)),
               (X(0.42), Y(0.18))], fill=(255, 255, 255))
    for cx in [0.18, 0.52, 0.82]:
        d.ellipse((X(cx) - 5, Y(0.70), X(cx) + 5, Y(0.78)), fill=(255, 214, 64))
        d.rectangle((X(cx) - 3, Y(0.78), X(cx) + 3, Y(0.92)),
                    fill=(40, 40, 40))
    earth(d, ox, oy, w, h, (70, 64, 60))


def scene_satellite(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(8, 14, 34))
    rnd = random.Random(5)
    for _ in range(30):
        sx = ox + 3 + rnd.random() * (w - 6)
        sy = oy + 3 + rnd.random() * (h * 0.7 - 6)
        d.ellipse((sx - 1, sy - 1, sx + 1, sy + 1), fill=(255, 255, 255))
    d.rectangle((X(0.30), Y(0.38), X(0.52), Y(0.58)),
                fill=(200, 210, 225), outline=(120, 140, 160), width=2)
    d.rectangle((X(0.10), Y(0.42), X(0.30), Y(0.54)), fill=(16, 90, 160))
    d.rectangle((X(0.52), Y(0.42), X(0.72), Y(0.54)), fill=(16, 90, 160))
    d.line((X(0.52), Y(0.48), X(0.52), Y(0.30)), fill=(200, 210, 225), width=2)
    d.ellipse((X(0.52) - 4, Y(0.26), X(0.52) + 4, Y(0.34)), fill=(255, 214, 64))
    d.ellipse((X(0.78), Y(0.68), X(0.96), Y(0.86)),
              outline=(255, 120, 90), width=4)
    d.line((X(0.82), Y(0.72), X(0.92), Y(0.82)), fill=(255, 120, 90), width=4)
    d.line((X(0.92), Y(0.72), X(0.82), Y(0.82)), fill=(255, 120, 90), width=4)


def scene_storm(d, ox, oy, w, h):
    X = lambda f: ox + w * f
    Y = lambda f: oy + h * f
    d.rectangle((ox, oy, ox + w, oy + h), fill=(70, 82, 100))
    for cx, cy, rx, ry in [(0.28, 0.30, 26, 11), (0.55, 0.32, 32, 12),
                           (0.80, 0.32, 24, 11)]:
        d.ellipse((X(cx) - rx, Y(cy) - ry, X(cx) + rx, Y(cy) + ry),
                  fill=(52, 60, 76))
    d.polygon([(X(0.52), Y(0.38)), (X(0.44), Y(0.62)),
               (X(0.54), Y(0.62)), (X(0.44), Y(0.88)),
               (X(0.62), Y(0.58)), (X(0.52), Y(0.58))], fill=(255, 214, 64))
    for i in range(5):
        x = X(0.10 + i * 0.18)
        d.line((x, Y(0.55), x - 4, Y(0.75)), fill=(150, 180, 205), width=2)
    earth(d, ox, oy, w, h, (40, 48, 62))


SCENES = {
    "blast": scene_blast, "ballot_atom": scene_ballot_atom,
    "ballot_sash": scene_ballot_sash, "drones_night": scene_drones_night,
    "missile": scene_missile, "rally": scene_rally,
    "markets": scene_markets, "flood": scene_flood,
    "memorial": scene_memorial, "homecoming": scene_homecoming,
    "boat": scene_boat, "nuke": scene_nuke, "airfield": scene_airfield,
    "submarine": scene_submarine, "flags": scene_flags,
    "refinery": scene_refinery, "court": scene_court, "robot": scene_robot,
    "parliament": scene_parliament, "border": scene_border,
    "summit": scene_summit, "plane": scene_plane, "crowd": scene_crowd,
    "troops": scene_troops, "tanker": scene_tanker, "ballot": scene_ballot,
    "village": scene_village, "mine": scene_mine,
    "satellite": scene_satellite, "storm": scene_storm,
}


# ---------------------------------------------------------------- world map
def draw_world(d, ox, oy, bw, bh, pins):
    d.rectangle((ox, oy, ox + bw, oy + bh), fill=INKSET["sea"])
    with open(os.path.join(BASE, "map_land.json")) as f:
        land = json.load(f)["land"]
    k = min(bw / 360.0, bh / 142.0)
    top_lat, bot_lat = 84.0, -58.0
    mh = (top_lat - bot_lat) * k
    y0 = oy + (bh - mh) / 2

    def to_xy(lon, lat):
        return (ox + (lon + 180.0) * k, y0 + (top_lat - lat) * k)

    for poly in land:
        pts = [to_xy(lon, lat) for lon, lat in poly["outer"]]
        d.polygon(pts, fill=INKSET["land"], outline=INKSET["coast"])
        for hole in poly["holes"]:
            hpts = [to_xy(lon, lat) for lon, lat in hole]
            d.polygon(hpts, fill=INKSET["sea"], outline=INKSET["coast"])
    num_face = font_caps(7, 700)
    marks = []
    for n, (lon, lat), grade in pins:
        px, py = to_xy(lon, lat)
        marks.append([px, py, n, grade])
    for _ in range(6):
        for i in range(len(marks)):
            for j in range(i + 1, len(marks)):
                dx = marks[j][0] - marks[i][0]
                dy = marks[j][1] - marks[i][1]
                gap = (dx * dx + dy * dy) ** 0.5
                if 0.01 < gap < 15:
                    shove = (15 - gap) / 2
                    ux, uy = dx / gap, dy / gap
                    marks[i][0] -= ux * shove
                    marks[i][1] -= uy * shove
                    marks[j][0] += ux * shove
                    marks[j][1] += uy * shove
    for px, py, n, grade in marks:
        rad = 6.5
        d.ellipse((px - rad, py - rad, px + rad, py + rad),
                  fill=GRADES[grade][1], outline="white", width=1)
        d.text((px, py), str(n), font=num_face, fill="white", anchor="mm")


# ---------------------------------------------------------------- the day's data
TITLE_LINE = "Sunday 29 November 2026"
SUB_LINE = ("Spain swings right · Pakistan sends troops to Saudi Arabia · "
            "Two tankers hit mines in Hormuz")
TOP_LINE = ("THE WORLD IN ONE DAY · 36 STORIES · 8 REGIONS · 12 FIELDS · "
            "ALL FIRST REPORTED ON SUNDAY 29 NOVEMBER 2026")

REGION_SHARES = [
    ("EUROPE", 10, (16, 32, 64)), ("MIDDLE EAST", 10, (178, 34, 34)),
    ("EAST & SE ASIA", 7, (22, 110, 58)), ("OCEANIA", 2, (16, 90, 130)),
    ("N. AMERICA", 2, (176, 112, 8)), ("SUB-SAHARAN AFRICA", 1, (110, 60, 120)),
    ("SOUTH ASIA", 2, (200, 120, 40)), ("LATIN AMERICA", 2, (60, 120, 90)),
]

FIELD_COUNTS = [
    ("War", 3), ("Disaster", 3), ("Politics", 5), ("Diplomacy", 3),
    ("Security", 2), ("Markets", 1), ("Rights", 3), ("Business", 1),
    ("Justice", 2), ("Economy", 2), ("Sport", 8), ("Tech", 3),
]

BIG_NUMBERS = [
    ("186", "seats for PP+Vox in Spain (176 needed)"),
    ("79%", "turnout in Spain, highest since 1982"),
    ("1,017", "drones Russia says it downed overnight"),
    ("3M", "rials per dollar — record low for Iran's currency"),
    ("2M+", "barrels on supertanker hit by a mine in Hormuz"),
]

DAY_EVENTS = [
    ("01:30", "Bondi hero"),
    ("08:30", "1,017 drones"),
    ("09:00", "Troops to Saudi"),
    ("12:30", "Hormuz tankers"),
    ("15:00", "Swiss vote yes"),
    ("16:00", "Antonelli wins"),
    ("19:00", "Spain polls close"),
    ("21:00", "PP+Vox win"),
]

TOP_STORIES = [
    {"no": 1, "where": "MADRID", "grade": "O", "scene": "ballot_sash",
     "stamp": "186 SEATS", "geo": (-3.70, 40.42), "credit": "Reuters",
     "head": "Spain swings right as PP and Vox win a majority",
     "body": ("PP 134 seats, Vox 52; their 186-seat bloc clears the 176 "
              "needed. Turnout ~79%, the highest since 1982. Sánchez "
              "concedes; Feijóo set to lead, Vox in national government "
              "for the first time since Franco."),
     "stakes": ("Europe's biggest election upset of the year hands the far "
                "right a share of power in a major EU state.")},
    {"no": 2, "where": "ISLAMABAD / JEDDAH", "grade": "O", "scene": "troops",
     "stamp": "TROOPS SENT", "geo": (73.06, 33.72), "credit": "AP / Reuters",
     "head": "Pakistan sends troops to defend Saudi Arabia",
     "body": ("Pakistan's military says it will deploy troops under the "
              "Mecca defence pact after Houthi strikes on Jeddah. Numbers "
              "undisclosed; the coalition says it downed three cruise "
              "missiles and a drone."),
     "stakes": ("The first deployment under the August pact turns a paper "
                "alliance into a real front line.")},
    {"no": 3, "where": "STRAIT OF HORMUZ", "grade": "R", "scene": "tanker",
     "stamp": "2 TANKERS HIT", "geo": (56.27, 26.57), "credit": "Tasnim / Reuters",
     "head": "Iran says two tankers hit mines in the strait",
     "body": ("Tehran says a supertanker carrying 2M+ barrels exploded "
              "after hitting a mine off Oman, and a second tanker was hit "
              "leaving the strait. Washington rejects the claims; neither "
              "vessel is named."),
     "stakes": ("Unverified, but any mine in Hormuz moves oil prices and "
                "navies within hours.")},
]

MID_STORIES = [
    {"no": 4, "where": "KYIV", "grade": "R", "scene": "drones_night",
     "tag": "1,017 DOWNED", "geo": (30.52, 50.45), "credit": "AP",
     "head": "Russia says 1,017 drones downed in a night",
     "body": ("Second straight night over 1,000; 542 headed for Moscow. "
              "Four killed on both sides.")},
    {"no": 5, "where": "BERN", "grade": "O", "scene": "ballot",
     "tag": "54.3% YES", "geo": (7.45, 46.95), "credit": "Reuters",
     "head": "Swiss voters ease arms exports, ban loud fireworks",
     "body": ("War Materiel Act passes 54.3%, opening exports to 36 "
              "partners at war. Fireworks banned.")},
    {"no": 6, "where": "JERUSALEM", "grade": "R", "scene": "parliament",
     "tag": "TALKS COLLAPSE", "geo": (35.21, 31.77), "credit": "AP / CNN",
     "head": "Eisenkot ends unity talks with Netanyahu",
     "body": ("Two-hour meeting ends with no deal. Eisenkot's 48-seat "
              "bloc heads for minority rule.")},
    {"no": 7, "where": "GAZA", "grade": "O", "scene": "summit",
     "tag": "ISF PILOT", "geo": (34.47, 31.50), "credit": "Reuters",
     "head": "Israel approves pilot Gaza stabilisation force",
     "body": ("Cabinet backs an 'initial pilot' force to disarm Hamas, "
              "starting in Rafah. Five states join.")},
    {"no": 8, "where": "WEST KORDOFAN", "grade": "R", "scene": "village",
     "tag": "14 KILLED", "geo": (28.25, 11.89), "credit": "AFP",
     "head": "Drone attacks kill 14 civilians in Sudan",
     "body": ("Eight killed in a vehicle near Fakouki, six at a market "
              "in Khuwairat. Army denies blame.")},
    {"no": 9, "where": "GOPALGANJ", "grade": "R", "scene": "crowd",
     "tag": "2 KILLED", "geo": (89.83, 23.00), "credit": "Al Jazeera",
     "head": "Two killed in clashes ahead of Hasina return",
     "body": ("Banned Awami League supporters clash with the BNP; "
              "Molotovs thrown. Hasina returns 16 Dec.")},
    {"no": 10, "where": "KOHLU", "grade": "R", "scene": "mine",
     "tag": "11 KILLED", "geo": (69.25, 29.90), "credit": "Reuters",
     "head": "Gunmen kill 11 coal miners in Balochistan",
     "body": ("Gunmen ambushed two trucks of miners, marched them into "
              "the mountains and killed them.")},
    {"no": 11, "where": "WASHINGTON", "grade": "R", "scene": "satellite",
     "tag": "NEVER HAPPENED", "geo": (-77.04, 38.91), "credit": "Reuters",
     "head": "SpaceX denies Iran used Starlink on US forces",
     "body": ("Musk's firm: 'patently false… Because it never happened'. "
              "Pentagon also denies it.")},
    {"no": 12, "where": "TEHRAN", "grade": "O", "scene": "markets",
     "tag": "3M RIALS/$", "geo": (51.39, 35.69), "credit": "Reuters / AP",
     "head": "Rial crosses 3 million per dollar, a record low",
     "body": ("The dollar breached 3,000,000 rials on the free market "
              "for the first time. Inflation 88.7%.")},
    {"no": 13, "where": "BEIJING", "grade": "R", "scene": "flags",
     "tag": "NO STOPPING", "geo": (116.41, 39.90), "credit": "Reuters",
     "head": "China says reunification cannot be stopped",
     "body": ("Beijing answers Taiwan's local elections, where the DPP "
              "doubled its areas, and urges dialogue.")},
    {"no": 14, "where": "WASHINGTON", "grade": "R", "scene": "storm",
     "tag": "63M ON ALERT", "geo": (-98.58, 39.83), "credit": "CBS / NPR",
     "head": "Weather alerts cover 63 million as travel peaks",
     "body": ("Wind advisories in 12+ states, gusts to 60 mph; 1,600+ "
              "flights delayed, 450 cancelled.")},
    {"no": 15, "where": "VIENNA", "grade": "O", "scene": "refinery",
     "tag": "NO CHANGE", "geo": (16.37, 48.21), "credit": "Reuters",
     "head": "OPEC+ holds output targets, 2027 quotas undecided",
     "body": ("Ministers keep targets for Q1 2027; a capacity row means "
              "no 2027 quotas are listed.")},
]

# (number, place, clause, source, status letter)
ALSO_LIST = [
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

ALSO_GEO = {
    16: (35.20, 31.90), 17: (139.69, 35.68), 18: (126.71, 37.46),
    19: (114.17, 22.32), 20: (-0.13, 51.51), 21: (11.34, 44.49),
    22: (51.53, 25.48), 23: (-46.63, -23.55), 24: (-0.38, 39.47),
    25: (151.21, -33.86), 26: (126.98, 37.57), 27: (44.36, 33.31),
    28: (151.21, -33.86), 29: (44.21, 15.35), 30: (-44.41, -2.38),
    31: (-0.27, 51.18), 32: (121.56, 29.87), 33: (126.98, 37.57),
    34: (55.27, 25.20), 35: (-0.13, 51.51), 36: (-8.40, 43.36),
}

LEFT_OUT = [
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
NOT_YET = [
    "Eisenkot minority government deadline (6 Dec)",
    "Hasina returns to Bangladesh (16 Dec)",
    "Gaza ISF pilot timetable/size (unspecified)",
    "OPEC+ next meeting (June 2027)",
    "Samsung humanoid unveiling (CES, Jan 2027)",
]

SOURCE_LINE = ("Reuters, AP, AFP, BBC, Al Jazeera, The Guardian, "
               "Korea JoongAng Daily, SVNS")


# ---------------------------------------------------------------- page chrome
def place_strip(d, x, y, w, h, where, grade):
    """Dark band under an illustration: place left, status letter right."""
    d.rectangle((x, y, x + w, y + h), fill=INKSET["navy"])
    f = font_caps(9 if w > 200 else 8, 700)
    d.text((x + 5, y + h / 2), where, font=f, fill="white", anchor="lm")
    letter, colour = GRADES[grade]
    r = h / 2 - 2
    cx = x + w - r - 4
    d.ellipse((cx - r, y + 2, cx + r, y + h - 2), fill=colour,
              outline="white", width=1)
    d.text((cx, y + h / 2), letter, font=font_caps(8, 700), fill="white",
           anchor="mm")


def gold_chip(d, x, y, w, text):
    """Small gold chip pinned to the top-left of a medium illustration."""
    f = font_caps(8, 700)
    tw = d.textlength(text, font=f) + 10
    tw = min(tw, w)
    d.rectangle((x, y, x + tw, y + 13), fill=INKSET["gold"])
    d.text((x + tw / 2, y + 6.5), clip_text(d, text, f, tw - 4), font=f,
           fill=INKSET["navy"], anchor="mm")


def red_stamp(d, x, y, w, text):
    """Red badge across the top of a lead illustration."""
    f = font_caps(10, 700)
    tw = d.textlength(text, font=f) + 14
    d.rectangle((x, y, x + tw, y + 17), fill=INKSET["red"])
    d.text((x + tw / 2, y + 8.5), text, font=f, fill="white", anchor="mm")


def num_disc(d, x, y, n, size=11):
    f = font_caps(size, 700)
    round_tag(d, x, y, 20, 16, INKSET["navy"])
    d.text((x + 10, y + 8), str(n), font=f, fill="white", anchor="mm")


# ---------------------------------------------------------------- build
def compose():
    img = Image.new("RGB", (PAGE_W, PAGE_H), INKSET["paper"])
    d = ImageDraw.Draw(img)

    # --- top strip
    d.rectangle((0, 0, PAGE_W, 18), fill=INKSET["navy"])
    d.text((PAGE_W // 2, 9), TOP_LINE, font=font_caps(10, 600),
           fill="white", anchor="mm")

    # --- masthead
    d.text((PAGE_W // 2, 36), TITLE_LINE, font=font_display(40, 900),
           fill=INKSET["ink"], anchor="mm")
    d.text((PAGE_W // 2, 70), SUB_LINE, font=font_display_it(14, 600),
           fill=INKSET["red"], anchor="mm")

    # --- region bar + names
    seg_x = EDGE
    for name, total, col in REGION_SHARES:
        seg = INNER * total / 36.0
        d.rectangle((seg_x, 84, seg_x + seg, 97), fill=col)
        if seg >= 16:
            d.text((seg_x + seg / 2, 90.5), str(total),
                   font=font_caps(9, 700), fill="white", anchor="mm")
        seg_x += seg
    names = " · ".join(f"{n} {t}" for n, t, _ in REGION_SHARES)
    d.text((PAGE_W // 2, 101), names, font=font_caps(9, 600),
           fill=INKSET["soft"], anchor="ma")

    # --- fields, two lines
    fa = "12 FIELDS — " + " · ".join(f"{n} {t}" for n, t in FIELD_COUNTS[:9])
    fb = " · ".join(f"{n} {t}" for n, t in FIELD_COUNTS[9:])
    d.text((PAGE_W // 2, 115), fa, font=font_serif(10), fill=INKSET["ink"],
           anchor="ma")
    d.text((PAGE_W // 2, 129), fb, font=font_serif(10), fill=INKSET["ink"],
           anchor="ma")

    # --- stat band
    y = 142
    d.line((EDGE, y, EDGE + INNER, y), fill=INKSET["rule"], width=1)
    cell = INNER / 5.0
    for i, (num, lab) in enumerate(BIG_NUMBERS):
        cx = EDGE + cell * (i + 0.5)
        d.text((cx, y + 13), num, font=font_display(24, 900),
               fill=INKSET["navy"], anchor="mm")
        ll = flow(d, lab, font_caps(9, 600), cell - 14)
        ly = y + 26
        for line in ll[:2]:
            d.text((cx, ly), line, font=font_caps(9, 600),
                   fill=INKSET["soft"], anchor="ma")
            ly += 11
        if i < 4:
            sx = EDGE + cell * (i + 1)
            d.line((sx, y + 4, sx, y + 40), fill=INKSET["rule"], width=1)
    y += 44
    d.line((EDGE, y, EDGE + INNER, y), fill=INKSET["rule"], width=1)

    # --- UTC timeline
    d.rectangle((0, y, PAGE_W, y + 20), fill=INKSET["navy"])
    ft = font_caps(10, 700)
    d.text((EDGE + 2, y + 10), "THE DAY IN UTC", font=ft,
           fill=INKSET["gold"], anchor="lm")
    label_w = d.textlength("THE DAY IN UTC", font=ft) + 16
    avail = INNER - label_w
    slot = avail / len(DAY_EVENTS)
    ftime, fev = font_caps(9.5, 700), font_caps(8.5, 600)
    for i, (t, ev) in enumerate(DAY_EVENTS):
        pair = (d.textlength(t, font=ftime) + 4
                + d.textlength(ev, font=fev))
        px = EDGE + label_w + slot * i + (slot - pair) / 2
        d.text((px, y + 10), t, font=ftime, fill=INKSET["gold"], anchor="lm")
        d.text((px + d.textlength(t, font=ftime) + 4, y + 10), ev,
               font=fev, fill="white", anchor="lm")
    y += 20

    # --- leads: three equal columns, art on top
    y += 4
    gap = 10
    col_w = (INNER - 2 * gap) // 3
    xs = [EDGE + i * (col_w + gap) for i in range(3)]
    art_h = 94
    head_font = font_display(15.5, 700)
    sum_font = font_serif(11)
    why_font = font_serif(10.5, italic=True)
    why_cap = font_caps(9, 700)
    blocks = []
    for story in TOP_STORIES:
        head_lines = trim_lines(
            d, flow(d, story["head"], head_font, col_w),
            head_font, col_w, 3)
        sum_lines = trim_lines(
            d, flow(d, story["body"], sum_font, col_w),
            sum_font, col_w, 3)
        pw = d.textlength("WHY IT MATTERS ", font=why_cap)
        # first why-line shares room with the label; the rest go full width
        first = flow(d, story["stakes"], why_font, col_w - pw)
        why_lines = []
        if first:
            used = first[0]
            remainder = story["stakes"][len(used):].strip()
            rest = flow(d, remainder, why_font, col_w)
            why_lines = [used] + rest
        why_lines = trim_lines(d, why_lines, why_font, col_w, 2)
        ch = (art_h + 4 + 17 + 4 + len(head_lines) * rise(head_font)
              + 3 + len(sum_lines) * rise(sum_font) + 4
              + len(why_lines) * rise(why_font))
        blocks.append((head_lines, sum_lines, why_lines, ch))
    row_h = max(b[3] for b in blocks) + 14
    for story, (head_lines, sum_lines, why_lines, _ch), x0 in zip(
            TOP_STORIES, blocks, xs):
        yy = y
        SCENES[story["scene"]](d, x0, yy, col_w, art_h)
        red_stamp(d, x0, yy, col_w, story["stamp"])
        num_disc(d, x0 + 4, yy + art_h - 20, story["no"])
        yy += art_h + 4
        place_strip(d, x0, yy, col_w, 17, story["where"], story["grade"])
        yy += 17 + 4
        for line in head_lines:
            d.text((x0, yy), line, font=head_font, fill=INKSET["ink"],
                   anchor="la")
            yy += rise(head_font)
        yy += 3
        for line in sum_lines:
            d.text((x0, yy), line, font=sum_font, fill=(40, 40, 40),
                   anchor="la")
            yy += rise(sum_font)
        yy += 4
        d.text((x0, yy), "WHY IT MATTERS ", font=why_cap,
               fill=INKSET["red"], anchor="la")
        pw = d.textlength("WHY IT MATTERS ", font=why_cap)
        for i, line in enumerate(why_lines):
            lx = x0 + (pw if i == 0 else 0)
            d.text((lx, yy), line, font=why_font, fill=(40, 40, 40),
                   anchor="la")
            yy += rise(why_font)
        d.text((x0 + col_w, y + row_h - 11), story["credit"],
               font=font_caps(8.5, 600), fill=INKSET["faint"], anchor="ra")
    y += row_h

    # --- mediums: two rows of six
    y += 4
    mgap = 8
    mcol = (INNER - 5 * mgap) // 6
    mxs = [EDGE + i * (mcol + mgap) for i in range(6)]
    mart_h = 46
    mid_head = font_display(11.5, 700)
    mid_sum = font_serif(9.5)
    for row in range(2):
        stories = MID_STORIES[row * 6:(row + 1) * 6]
        mblocks = []
        for story in stories:
            head_lines = trim_lines(
                d, flow(d, story["head"], mid_head, mcol),
                mid_head, mcol, 2)
            sum_lines = trim_lines(
                d, flow(d, story["body"], mid_sum, mcol),
                mid_sum, mcol, 3)
            ch = (mart_h + 3 + 14 + 3 + len(head_lines) * rise(mid_head)
                  + 2 + len(sum_lines) * rise(mid_sum))
            mblocks.append((head_lines, sum_lines, ch))
        mrow_h = max(b[2] for b in mblocks) + 10
        for story, (head_lines, sum_lines, _ch), x0 in zip(
                stories, mblocks, mxs):
            yy = y
            SCENES[story["scene"]](d, x0, yy, mcol, mart_h)
            gold_chip(d, x0, yy, mcol, story["tag"])
            num_disc(d, x0 + 3, yy + mart_h - 17, story["no"], size=10)
            yy += mart_h + 3
            place_strip(d, x0, yy, mcol, 14, story["where"], story["grade"])
            yy += 14 + 3
            for line in head_lines:
                d.text((x0, yy), line, font=mid_head, fill=INKSET["ink"],
                       anchor="la")
                yy += rise(mid_head)
            yy += 2
            for line in sum_lines:
                d.text((x0, yy), line, font=mid_sum, fill=(40, 40, 40),
                       anchor="la")
                yy += rise(mid_sum)
            d.text((x0 + mcol, y + mrow_h - 9), story["credit"],
                   font=font_caps(7.5, 600), fill=INKSET["faint"], anchor="ra")
        y += mrow_h
        if row == 0:
            y += 4

    # --- map + ALSO
    y += 4
    row_top = y
    map_w, also_gap = 384, 12
    also_x = EDGE + map_w + also_gap
    also_w = PAGE_W - EDGE - also_x
    d.text((EDGE, y + 7), "WHERE IT HAPPENED", font=font_caps(11, 700),
           fill=INKSET["ink"], anchor="la")
    d.text((also_x, y + 7), "ALSO ON SUNDAY 29 NOVEMBER",
           font=font_caps(11, 700), fill=INKSET["ink"], anchor="la")
    y += 16
    map_h = 138
    pins = [(s["no"], s["geo"], s["grade"])
            for s in TOP_STORIES + MID_STORIES]
    draw_world(d, EDGE, y, map_w, map_h, pins)
    leg = ("HOW SURE — O OFFICIAL: authority's word · R REPORTED: press "
           "report · C CLAIM: one side's account")
    leg_lines = flow(d, leg, font_serif(8), map_w)
    ly = y + map_h + 4
    for line in leg_lines:
        d.text((EDGE, ly), line, font=font_serif(8), fill=INKSET["faint"],
               anchor="la")
        ly += 10
    acol = (also_w - 10) // 2
    af, anf = font_serif(8.5), font_caps(8.5, 700)
    num_slot = max(d.textlength(str(n), font=anf) for n in range(16, 37))
    text_off = num_slot + 2
    for ci, chunk in enumerate((ALSO_LIST[:11], ALSO_LIST[11:])):
        ax = also_x + ci * (acol + 10)
        ay = y + 5
        for n, place, clause, src, letter in chunk:
            rest = clip_text(d, f"{place} — {clause} ({src}) {letter}", af,
                             acol - text_off)
            base = ay + af.getmetrics()[0]
            d.text((ax + num_slot, base), str(n), font=anf,
                   fill=INKSET["navy"], anchor="rs")
            d.text((ax + text_off, base), rest, font=af,
                   fill=INKSET["ink"], anchor="ls")
            ay += 9
    y = row_top + 184

    # --- DATE CHECK
    d.rectangle((EDGE, y, EDGE + INNER, y + 56), outline=INKSET["red"],
                width=2)
    tf = font_caps(10, 700)
    tw = d.textlength("DATE CHECK ", font=tf)
    left_txt = ("Every story above was first reported on Sunday 29 "
                "November 2026. Left out as earlier news: "
                + " · ".join(f"{t} ({dd})" for t, dd in LEFT_OUT)
                + ". NOT YET: " + " · ".join(NOT_YET) + ".")
    dc_lines = flow(d, left_txt, font_serif(9), INNER - 12 - tw)
    dc_lines = trim_lines(d, dc_lines, font_serif(9), INNER - 12, 4)
    dyy = y + 6
    d.text((EDGE + 6, dyy), "DATE CHECK ", font=tf, fill=INKSET["red"],
           anchor="la")
    for i, line in enumerate(dc_lines):
        lx = EDGE + 6 + (tw if i == 0 else 0)
        d.text((lx, dyy), line, font=font_serif(9), fill=INKSET["ink"],
               anchor="la")
        dyy += 12
    y += 56

    # --- footer
    y += 2
    d.text((PAGE_W // 2, y + 6),
           f"Sources: {SOURCE_LINE}. Every drawing original.",
           font=font_serif(8.5), fill=INKSET["faint"], anchor="ma")
    y += 12
    print("final y:", y, "of", PAGE_H)
    return img


if __name__ == "__main__":
    out = os.path.join(BASE, "entry.png")
    compose().save(out)
    print("saved", out)
