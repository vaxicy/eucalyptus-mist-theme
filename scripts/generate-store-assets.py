#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate Chrome Web Store assets for "Eucalyptus Mist Theme".
- Screenshots (English only): store-assets/screenshots/en/
- Promo tiles (English only): store-assets/promo/ 440x280 + 1400x560

Both screenshots are generated with a headless browser (Playwright) for realism.
Promo tiles are code-drawn with PIL (flat color, no decorative sprig).
"""

from PIL import Image, ImageDraw, ImageFont
import os
import subprocess
import sys

# ---------- Palette (from design brief) ----------
DEEP      = (101, 146, 135)   # #659287 deep eucalyptus (toolbar / frame)
SOFT      = (136, 189, 164)   # #88BDA4 soft eucalyptus (active tab)
PASTEL    = (177, 211, 185)   # #B1D3B9 muted pastel green (accent)
MIST      = (230, 242, 221)   # #E6F2DD light mist background
TEXT      = (63, 82, 73)      # #3F5249 dark muted green-gray (readable text)
TEXT_SOFT = (170, 196, 181)   # lighter eucalyptus text (on dark toolbar)
WHITE     = (255, 255, 255)
MIST_LT   = (240, 248, 234)   # #F0F8EA omnibox bg / card bg
LINE      = (201, 224, 210)   # #C9E0D2 subtle border

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "store-assets")

# ---------- Fonts ----------
def font(size, bold=False):
    candidates = [
        "C:/Windows/Fonts/SegoeUI.ttf",
        "C:/Windows/Fonts/Segoe UI/SegoeUI.ttf",
    ]
    if bold:
        candidates = ["C:/Windows/Fonts/SegoeUIBold.ttf"] + candidates
    for c in candidates:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except Exception:
                pass
    return ImageFont.load_default()

def text_w(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0]

def text_h(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[3] - b[1]

def draw_center(d, cx, cy, s, f, fill):
    b = d.textbbox((0, 0), s, font=f)
    w = b[2] - b[0]
    h = b[3] - b[1]
    d.text((cx - w / 2 - b[0], cy - h / 2 - b[1]), s, font=f, fill=fill)

def draw_left(d, x, cy, s, f, fill):
    h = text_h(d, s, f)
    d.text((x, cy - h / 2), s, font=f, fill=fill)

def make_promo_small():
    W, H = 440, 280
    img = Image.new("RGBA", (W, H), DEEP)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, W, int(8)], fill=DEEP)
    tf = font(34, bold=True)
    draw_left(d, 32, 96, "Eucalyptus", tf, MIST_LT)
    draw_left(d, 32, 132, "Mist", tf, MIST_LT)
    sf = font(17)
    draw_left(d, 32, 176, "A calm, natural Chrome theme", sf, MIST)
    cw = 150
    ch = 40
    cx, cy = 32, H - 70
    d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=20, fill=PASTEL)
    cf = font(16, bold=True)
    draw_center(d, cx + cw / 2, cy + ch / 2, "Add to Chrome", cf, DEEP)
    return img


def make_promo_big():
    W, H = 1400, 560
    img = Image.new("RGBA", (W, H), DEEP)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, W, int(10)], fill=DEEP)
    tf = font(66, bold=True)
    draw_left(d, 70, 200, "Eucalyptus Mist Theme", tf, MIST_LT)
    sf = font(30)
    sub_y = 280
    draw_left(d, 70, sub_y, "A peaceful, distraction-free workspace inside your browser.", sf, MIST)
    cw = 260
    ch = 64
    cx, cy = 70, H - 130
    d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=32, fill=PASTEL)
    cf = font(26, bold=True)
    draw_center(d, cx + cw / 2, cy + ch / 2, "Add to Chrome", cf, DEEP)
    return img


def run_headless_screenshot():
    script = os.path.join(os.path.dirname(__file__), "generate-screenshot-headless.py")
    print("running headless screenshot script:", script)
    subprocess.check_call([sys.executable, script])


def run_headless_screenshot_2():
    script = os.path.join(os.path.dirname(__file__), "generate-screenshot-2-headless.py")
    print("running headless screenshot #2 script:", script)
    subprocess.check_call([sys.executable, script])


def main():
    os.makedirs(os.path.join(OUT, "screenshots", "en"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "promo"), exist_ok=True)
    run_headless_screenshot()
    run_headless_screenshot_2()
    imgs = {
        os.path.join(OUT, "promo", "440x280.png"): make_promo_small(),
        os.path.join(OUT, "promo", "1400x560.png"): make_promo_big(),
    }
    for path, im in imgs.items():
        im.convert("RGB").save(path)
        print("saved:", path, im.size)


if __name__ == "__main__":
    main()
