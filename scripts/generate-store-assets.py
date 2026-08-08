#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate Chrome Web Store assets for "Eucalyptus Mist Theme".
- Screenshots (English only): store-assets/screenshots/en/
- Promo tiles (English only): store-assets/promo/ 440x280 + 1400x560

Both screenshots are generated with a headless browser (Playwright) for realism.
Promo tiles are code-drawn with PIL (flat color, no decorative sprig).

COLORS ARE READ FROM manifest.json — do NOT hardcode palette values!
"""

import json
import os
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# ---------- Read colors from manifest.json ----------
ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "manifest.json"

def load_manifest_colors():
    """Read theme colors from manifest.json and return a dict of (R,G,B) tuples."""
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    c = data["theme"]["colors"]
    def rgb(key):
        return tuple(c[key])
    return {
        "frame": rgb("frame"),
        "toolbar": rgb("toolbar"),
        "ntp_background": rgb("ntp_background"),
        "ntp_text": rgb("ntp_text"),
        "ntp_link": rgb("ntp_link"),
        "ntp_header": rgb("ntp_header"),
        "tab_text": rgb("tab_text"),
        "omnibox_background": rgb("omnibox_background"),
        "button_background": rgb("button_background"),
    }

MC = load_manifest_colors()

# ---------- Derived palette (from manifest) ----------
DEEP      = MC["frame"]            # toolbar / frame color (e.g. [213,225,219] -> #D5E1DB)
SOFT      = MC["ntp_link"]         # link/accent green
PASTEL    = MC["ntp_background"]    # light background tinted
MIST      = MC["omnibox_background"] # very light mist
TEXT      = MC["ntp_text"]         # readable text
WHITE     = (255, 255, 255)
MIST_LT   = MC["ntp_background"]    # card bg / light text on dark
LINE      = tuple(min(255, v + 18) for v in MC["frame"]) # subtle border lighter than frame

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "store-assets")
ICON_PATH = os.path.join(OUT, "icon.png")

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
    # Logo top-right
    if os.path.exists(ICON_PATH):
        logo = Image.open(ICON_PATH).convert("RGBA")
        logo = logo.resize((56, 56), Image.LANCZOS)
        img.paste(logo, (W - 56 - 24, 24), logo)
    tf = font(34, bold=True)
    draw_left(d, 32, 96, "Eucalyptus", tf, WHITE)
    draw_left(d, 32, 132, "Mist", tf, WHITE)
    sf = font(17)
    draw_left(d, 32, 176, "A calm, natural Chrome theme", sf, TEXT)
    cw = 150
    ch = 40
    cx, cy = 32, H - 70
    d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=20, fill=WHITE)
    cf = font(16, bold=True)
    draw_center(d, cx + cw / 2, cy + ch / 2, "Add to Chrome", cf, TEXT)
    return img


def make_promo_big():
    W, H = 1400, 560
    img = Image.new("RGBA", (W, H), DEEP)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, W, int(10)], fill=DEEP)
    # Logo top-right
    if os.path.exists(ICON_PATH):
        logo = Image.open(ICON_PATH).convert("RGBA")
        logo = logo.resize((100, 100), Image.LANCZOS)
        img.paste(logo, (W - 100 - 60, 50), logo)
    tf = font(66, bold=True)
    draw_left(d, 70, 200, "Eucalyptus Mist Theme", tf, WHITE)
    sf = font(30)
    sub_y = 280
    draw_left(d, 70, sub_y, "A peaceful, distraction-free workspace inside your browser.", sf, TEXT)
    cw = 260
    ch = 64
    cx, cy = 70, H - 130
    d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=32, fill=WHITE)
    cf = font(26, bold=True)
    draw_center(d, cx + cw / 2, cy + ch / 2, "Add to Chrome", cf, TEXT)
    return img


def run_headless_screenshot():
    script = os.path.join(os.path.dirname(__file__), "generate-screenshot-headless.py")
    print("running headless screenshot script:", script)
    subprocess.check_call([sys.executable, script])


def main():
    os.makedirs(os.path.join(OUT, "screenshots", "en"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "promo"), exist_ok=True)
    run_headless_screenshot()
    imgs = {
        os.path.join(OUT, "promo", "440x280.png"): make_promo_small(),
        os.path.join(OUT, "promo", "1400x560.png"): make_promo_big(),
    }
    for path, im in imgs.items():
        im.convert("RGB").save(path)
        print("saved:", path, im.size)


if __name__ == "__main__":
    main()
