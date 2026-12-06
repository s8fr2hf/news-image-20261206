#!/usr/bin/env python3
"""Render the 6 December 2026 world-news poster to entry.png (1024x1024)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

NAVY = (13, 30, 54)
NAVY2 = (18, 42, 70)
CREAM = (247, 243, 233)
PAPER = (252, 250, 244)
INK = (22, 28, 38)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
TEAL = (15, 118, 110)
BLUE = (30, 90, 168)
GREY = (90, 98, 110)
LIGHTGREY = (225, 228, 232)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, cx, y, text, fnt, fill):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)

# subtle vertical banding on the navy background
for x in range(0, W, 64):
    d.rectangle([x, 0, x + 1, H], fill=(16, 36, 62))

# ---------- masthead ----------
d.rectangle([0, 0, W, 140], fill=NAVY2)
d.rectangle([0, 138, W, 142], fill=GOLD)
draw_center(d, W // 2, 14, "T H E   W O R L D   I N   O N E   I M A G E", font(SANS_B, 24), GOLD)
draw_center(d, W // 2, 48, "Sunday 6 December 2026", font(SERIF_B, 48), CREAM)
draw_center(d, W // 2, 106, "Six stories from around the world", font(SANS, 19), (176, 190, 205))

# ---------- headline panel ----------
d.rounded_rectangle([28, 158, 996, 462], radius=18, fill=PAPER)
d.rounded_rectangle([28, 158, 996, 462], radius=18, outline=GOLD, width=3)
# red kicker bar
d.rounded_rectangle([52, 178, 262, 210], radius=6, fill=RED)
draw_center(d, 157, 184, "TOP STORY", font(SANS_B, 20), (255, 255, 255))
d.text((52, 222), "UNITED STATES", font=font(SANS_B, 20), fill=RED)

hl = "Fort Hood gunman executed\nby firing squad"
y = 252
for line in hl.split("\n"):
    d.text((52, y), line, font=font(SERIF_B, 42), fill=INK)
    y += 52
body = ("Former Army Major Nidal Hasan was put to death at the Texas base "
        "where he killed 13 people in 2009 \u2014 the first U.S. military "
        "execution since 1961.")
y += 8
for line in wrap(d, body, font(SANS, 21), 600):
    d.text((52, y), line, font=font(SANS, 21), fill=(52, 60, 72))
    y += 29

# small drawn emblem: scales of justice in a gold ring, right of headline
cx, cy, r = 852, 310, 78
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=5)
d.ellipse([cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10], outline=(232, 214, 150), width=2)
s = r / 92.0
def X(v):
    return cx + v * s
def Y(v):
    return cy + v * s
d.line([cx, Y(-52), cx, Y(52)], fill=INK, width=5)          # pillar
d.line([X(-56), Y(-34), X(56), Y(-34)], fill=INK, width=5)  # beam
d.line([X(-56), Y(-34), X(-76), Y(8)], fill=INK, width=3)
d.line([X(-56), Y(-34), X(-36), Y(8)], fill=INK, width=3)
d.arc([X(-78), Y(-6), X(-34), Y(30)], 0, 180, fill=INK, width=3)
d.line([X(56), Y(-34), X(76), Y(8)], fill=INK, width=3)
d.line([X(56), Y(-34), X(36), Y(8)], fill=INK, width=3)
d.arc([X(34), Y(-6), X(78), Y(30)], 0, 180, fill=INK, width=3)
d.rectangle([X(-34), Y(52), X(34), Y(60)], fill=INK)      # base

# ---------- five story cards ----------
stories = [
    ("PAKISTAN", RED, "Eight killed in attack on gold mine",
     "Militants stormed Barrick's Reko Diq camp in Balochistan; an Australian "
     "and two South Africans were among the dead."),
    ("CHINA", (176, 92, 0), "Tunnel blaze kills 26",
     "A truck caught fire in the Jikeng tunnel on the Shenyang\u2013Haikou "
     "expressway in Fujian, trapping drivers inside the tunnel."),
    ("MIDDLE EAST", TEAL, "Coalition hits back as Houthis threaten Riyadh",
     "The Saudi-led coalition said it launched a \u201cdecisive military "
     "response\u201d after Houthi threats against the Saudi capital."),
    ("UKRAINE", BLUE, "600,000 Russian troops killed, says UK spy chief",
     "Britain's foreign intelligence head put the Russian death toll above "
     "600,000 since the full-scale invasion began."),
    ("THAILAND", (122, 74, 160), "Grand Palace shut for royal rehearsal",
     "Bangkok's Grand Palace closed today to rehearse the cremation "
     "procession for Queen Sirikit."),
]

# grid: 2 cols x 2 rows, then one wide card, then a sources footer
positions = [
    (28, 478, 484, 196),
    (512, 478, 484, 196),
    (28, 690, 484, 196),
    (512, 690, 484, 196),
]
wide = (28, 902, 968, 82)

for (x, y, w, h), (tag, color, title, text) in zip(positions, stories[:4]):
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=PAPER)
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, outline=LIGHTGREY, width=2)
    d.rectangle([x + 16, y + 16, x + 22, y + h - 16], fill=color)
    d.text((x + 38, y + 14), tag, font=font(SANS_B, 18), fill=color)
    ty = y + 42
    for line in wrap(d, title, font(SERIF_B, 25), w - 56):
        d.text((x + 38, ty), line, font=font(SERIF_B, 25), fill=INK)
        ty += 32
    ty += 4
    for line in wrap(d, text, font(SANS, 18), w - 56):
        d.text((x + 38, ty), line, font=font(SANS, 18), fill=(52, 60, 72))
        ty += 24

x, y, w, h = wide
tag, color, title, text = stories[4]
d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=PAPER)
d.rounded_rectangle([x, y, x + w, y + h], radius=14, outline=LIGHTGREY, width=2)
d.rectangle([x + 16, y + 14, x + 22, y + h - 14], fill=color)
d.text((x + 38, y + 12), tag + "  —  " + title, font=font(SERIF_B, 24), fill=INK)
for i, line in enumerate(wrap(d, text, font(SANS, 18), w - 56)):
    d.text((x + 38, y + 48 + i * 24), line, font=font(SANS, 18), fill=(52, 60, 72))

# footer: sources
draw_center(d, W // 2, 996, "Sources: AP  •  BBC  •  Reuters  •  SCMP  •  The Nation",
            font(SANS, 15), (150, 165, 185))

img.save(OUT, "PNG", optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes", img.size)
