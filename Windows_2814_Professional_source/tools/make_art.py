#!/usr/bin/env python3
"""Draws all original artwork. Usage: make_art.py <includes.chroot>"""
import math, sys
from PIL import Image, ImageDraw, ImageFont

R = sys.argv[1] + "/usr/share/"
BG = R + "backgrounds/w2814/"; PL = R + "plymouth/themes/w2814/"
WM = R + "themes/Windows2814/xfwm4/"
FACE, HI, SH = "#d8c8e4", "#ffffff", "#6b4a86"

def font(size, bold=False):
    n = "Bold" if bold else "Regular"
    return ImageFont.truetype(f"/usr/share/fonts/opentype/noto/NotoSansCJK-{n}.ttc", size)

def gradient(w, h, a, b):
    g = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(h - 1, 1)
        g.putpixel((0, y), tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3)))
    return g.resize((w, h)).convert("RGBA")

def flower(d, x, y, r, color):
    """Original five-petal blossom emblem."""
    for k in range(5):
        a = math.radians(72 * k - 90)
        cx, cy = x + math.cos(a) * r * .55, y + math.sin(a) * r * .55
        d.ellipse([cx - r*.42, cy - r*.42, cx + r*.42, cy + r*.42], fill=color)
    d.ellipse([x - r*.2, y - r*.2, x + r*.2, y + r*.2], fill="#fff0fa")

def brand(d, cx, top, s):
    for text, size, bold, color, dy in [
        ("Microsoft", 26, False, "#ffffff", 0),
        ("Windows 2814", 60, True, "#ff8fd0", 30),
        ("Professional", 30, False, "#ffffff", 108),
        ("Built on NT Technology", 18, False, "#d9b3ff", 154)]:
        d.text((cx, top + dy*s), text, font=font(round(size*s), bold), fill=color, anchor="ma")

# Wallpaper
im = gradient(1920, 1080, (45, 10, 80), (230, 90, 170)); d = ImageDraw.Draw(im)
for i, (x, y, r) in enumerate([(230,200,90),(1650,260,150),(1500,830,70),(380,880,120),(1780,620,45)]):
    flower(d, x, y, r, "#f27cc4" if i % 2 else "#b96ae0")
flower(d, 960, 300, 110, "#ff8fd0")
brand(d, 960, 450, 1.5)
d.text((960, 740), "ピンク", font=font(44), fill="#ffd6ee", anchor="ma")
im.convert("RGB").save(BG + "wallpaper.png")

# GRUB background (menu sits in the lower part)
im = gradient(800, 600, (26, 5, 46), (80, 12, 90))
brand(ImageDraw.Draw(im), 400, 60, 1.1)
im.convert("RGB").save(BG + "grub.png")

# Boot splash parts
im = Image.new("RGBA", (520, 300)); d = ImageDraw.Draw(im)
flower(d, 260, 40, 40, "#ff8fd0"); brand(d, 260, 90, 1)
im.save(PL + "logo.png")
im = Image.new("RGBA", (320, 22), "#1a052e")
ImageDraw.Draw(im).rectangle([0, 0, 319, 21], outline="#d9b3ff", width=2); im.save(PL + "track.png")
gradient(18, 16, (200, 120, 255), (110, 30, 180)).save(PL + "block.png")
im = Image.new("RGBA", (40, 40)); flower(ImageDraw.Draw(im), 20, 20, 19, "#ff8fd0"); im.save(PL + "petal.png")
im = Image.new("RGBA", (24, 24)); flower(ImageDraw.Draw(im), 12, 12, 12, "#c02c9c"); im.save(BG + "start.png")

# Window borders
def bevel(w, h, sunk=False):
    im = Image.new("RGBA", (w, h), FACE); d = ImageDraw.Draw(im)
    a, b = (SH, HI) if sunk else (HI, SH)
    d.line([(0, h-1), (0, 0), (w-1, 0)], fill=a)
    d.line([(0, h-1), (w-1, h-1), (w-1, 0)], fill=b)
    return im

for state, c in [("active", ((110, 30, 150), (240, 90, 180))), ("inactive", ((125, 105, 140), (185, 160, 195)))]:
    title = gradient(8, 22, c[0], c[1])
    for i in range(1, 6):
        title.save(f"{WM}title-{i}-{state}.png")
    for n in ("top-left", "top-right"):
        title.crop((0, 0, 4, 22)).save(f"{WM}{n}-{state}.png")
    for n, size in [("left", (4, 8)), ("right", (4, 8)), ("bottom", (8, 4)),
                    ("bottom-left", (4, 4)), ("bottom-right", (4, 4))]:
        Image.new("RGBA", size, FACE).save(f"{WM}{n}-{state}.png")

for state in ("active", "inactive", "pressed"):
    for name in ("menu", "hide", "maximize", "close"):
        im = bevel(18, 16, state == "pressed"); d = ImageDraw.Draw(im)
        if name == "hide": d.rectangle([4, 11, 11, 12], fill="black")
        elif name == "maximize":
            d.rectangle([4, 3, 13, 12], outline="black"); d.line([4, 4, 13, 4], fill="black")
        elif name == "close":
            d.line([5, 4, 12, 11], fill="black", width=2); d.line([12, 4, 5, 11], fill="black", width=2)
        else: flower(d, 9, 8, 7, "#c02c9c")
        im.save(f"{WM}{name}-{state}.png")
