#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate Chrome Web Store assets for "Eucalyptus Mist Theme".
- Screenshots (English only): store-assets/screenshots/en/
- Promo tiles (English only): store-assets/promo/ 440x280 + 1400x560

Screenshot #1 is generated with a headless browser (Playwright) for realism.
Screenshot #2 and promo tiles are code-drawn with PIL.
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

# ---------- Small eucalyptus leaf ----------
def make_leaf(color, size):
    SCALE = 4
    w, h = int(size * SCALE), int(size * 1.35 * SCALE)
    leaf = Image.new("RGBA", (w * 3, h * 3), (0, 0, 0, 0))
    ld = ImageDraw.Draw(leaf)
    cx, cy = leaf.size[0] // 2, leaf.size[1] // 2
    ld.ellipse([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2], fill=color + (255,))
    ld.ellipse([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2],
               outline=(255, 255, 255, 35), width=max(1, int(size * 0.06 * SCALE)))
    return leaf

def draw_sprig(d, cx, cy, size, color1=SOFT, color2=PASTEL):
    """Draw a small eucalyptus sprig (central stem + paired round leaves)."""
    SCALE = 4
    # stem
    length = size * 2.2
    stem = ImageDraw.Draw(d._image)
    for t in range(0, 101, 3):
        tt = t / 100.0
        x = cx + 10 * (1 - (2 * tt - 1) ** 2)
        y = cy - length / 2 + length * tt
        stem.ellipse([x - 3, y - 3, x + 3, y + 3], fill=PASTEL)
    pairs = [(0.22, -1), (0.22, 1), (0.42, -1), (0.42, 1), (0.62, -1), (0.62, 1), (0.82, -1), (0.82, 1)]
    for i, (tt, side) in enumerate(pairs):
        x = cx + 10 * (1 - (2 * tt - 1) ** 2)
        y = cy - length / 2 + length * tt
        sz = size * (1 - tt * 0.4)
        leaf = make_leaf(SOFT if i % 2 == 0 else PASTEL, sz)
        angle = 52 * side
        leaf = leaf.rotate(angle, resample=Image.BICUBIC, expand=True)
        lw, lh = leaf.size
        lx = int(x - lw // 2 + side * sz * 0.3)
        ly = int(y - lh // 2)
        d._image.alpha_composite(leaf, (lx, ly))
    # top bud
    bud = make_leaf(PASTEL, size * 0.6)
    bw, bh = bud.size
    d._image.alpha_composite(bud, (int(cx - bw // 2), int(cy - length / 2 - bh // 2)))


# ============================================================
#  Chrome New Tab Page mockup (used by screenshot 1)
# ============================================================
def ntp_mockup(W, H):
    img = Image.new("RGB", (W, H), MIST)
    d = ImageDraw.Draw(img, "RGBA")
    s = W / 1280.0

    d.rectangle([0, 0, W, int(4 * s)], fill=DEEP)

    # tab bar (deep eucalyptus)
    tab_h = int(40 * s)
    tab_y = int(8 * s)
    in_x = int(14 * s)
    in_w = int(180 * s)
    d.rounded_rectangle([in_x, tab_y, in_x + in_w, tab_y + tab_h], radius=int(10 * s), fill=DEEP)
    ac_x = in_x + in_w + int(6 * s)
    ac_w = int(200 * s)
    d.rounded_rectangle([ac_x, tab_y, ac_x + ac_w, tab_y + tab_h], radius=int(10 * s), fill=MIST)
    tf = font(int(14 * s))
    draw_left(d, in_x + int(34 * s), tab_y + tab_h / 2, "Extensions", tf, TEXT_SOFT)
    draw_left(d, ac_x + int(34 * s), tab_y + tab_h / 2, "New Tab", tf, TEXT)
    cx = ac_x + ac_w - int(22 * s)
    cy = tab_y + tab_h / 2
    d.line([(cx - 4, cy - 4), (cx + 4, cy + 4)], fill=TEXT_SOFT, width=1)
    d.line([(cx - 4, cy + 4), (cx + 4, cy - 4)], fill=TEXT_SOFT, width=1)
    plus_x = ac_x + ac_w + int(14 * s)
    d.line([(plus_x - 4, tab_y + tab_h / 2), (plus_x + 4, tab_y + tab_h / 2)], fill=TEXT_SOFT, width=1)
    d.line([(plus_x, tab_y + tab_h / 2 - 4), (plus_x, tab_y + tab_h / 2 + 4)], fill=TEXT_SOFT, width=1)

    # toolbar (deep eucalyptus)
    bar_y = tab_y + tab_h + int(6 * s)
    bar_h = int(44 * s)
    d.rectangle([0, bar_y, W, bar_y + bar_h], fill=DEEP)
    nx = int(18 * s)
    ny = bar_y + bar_h / 2
    d.polygon([(nx, ny - 5), (nx - 5, ny), (nx, ny + 5)], fill=TEXT_SOFT)
    d.line([(nx - 5, ny), (nx + 5, ny)], fill=TEXT_SOFT, width=1)
    nx += int(32 * s)
    d.polygon([(nx, ny - 5), (nx + 5, ny), (nx, ny + 5)], fill=TEXT_SOFT)
    d.line([(nx - 5, ny), (nx + 5, ny)], fill=TEXT_SOFT, width=1)
    nx += int(32 * s)
    d.arc([nx - 6, ny - 6, nx + 6, ny + 6], start=30, end=330, fill=TEXT_SOFT, width=2)
    d.polygon([(nx + 5, ny - 3), (nx + 8, ny - 8), (nx + 2, ny - 7)], fill=TEXT_SOFT)
    nx += int(32 * s)
    d.polygon([(nx, ny - 6), (nx - 7, ny + 1), (nx - 4, ny + 1), (nx - 4, ny + 6),
               (nx + 4, ny + 6), (nx + 4, ny + 1), (nx + 7, ny + 1)], fill=TEXT_SOFT)

    ox = int(130 * s)
    oy = bar_y + int(6 * s)
    ow = W - ox - int(220 * s)
    oh = int(32 * s)
    d.rounded_rectangle([ox, oy, ox + ow, oy + oh], radius=int(16 * s),
                        fill=MIST_LT, outline=LINE, width=max(1, int(s)))
    d.ellipse([ox + int(10 * s), oy + oh / 2 - int(7 * s),
               ox + int(24 * s), oy + oh / 2 + int(7 * s)], fill=MIST)
    of = font(int(14 * s))
    draw_left(d, ox + int(34 * s), oy + oh / 2, "Search Google or type a URL", of, TEXT)
    ai_w = int(70 * s)
    ai_x = ox + ow - ai_w - int(10 * s)
    d.rounded_rectangle([ai_x, oy + int(5 * s), ai_x + ai_w, oy + oh - int(5 * s)],
                        radius=int(10 * s), fill=(230, 242, 221, 180))
    draw_center(d, ai_x + ai_w / 2, oy + oh / 2, "AI Mode", font(int(11 * s)), SOFT)

    ex_x = W - int(18 * s)
    for _ in range(3):
        d.ellipse([ex_x - int(7 * s), ny - int(7 * s), ex_x + int(7 * s), ny + int(7 * s)], fill=MIST)
        ex_x -= int(26 * s)

    bm_y = bar_y + bar_h + int(2 * s)
    bm_h = int(32 * s)
    d.rectangle([0, bm_y, W, bm_y + bm_h], fill=DEEP)
    bmf = font(int(12 * s))
    bmx = int(14 * s)
    for name in ["Apps", "AI", "UI", "Tools", "Models", "Nav", "G", "Dev", "Temp", "API"]:
        draw_left(d, bmx, bm_y + bm_h / 2, name, bmf, TEXT_SOFT)
        bmx += text_w(d, name, bmf) + int(28 * s)

    logo_y = bm_y + bm_h + int(120 * s)
    logo_f = font(int(92 * s), bold=True)
    letters = ["G", "o", "o", "g", "l", "e"]
    tracking = 0.78
    total = sum(text_w(d, ch, logo_f) * tracking for ch in letters)
    lx = (W - total) / 2
    for ch in letters:
        w = text_w(d, ch, logo_f)
        draw_center(d, lx + w / 2, logo_y, ch, logo_f, SOFT)
        lx += w * tracking

    sb_y = logo_y + int(70 * s)
    sb_h = int(52 * s)
    sb_x = int(W / 2 - 300 * s)
    sb_w = int(600 * s)
    d.rounded_rectangle([sb_x, sb_y, sb_x + sb_w, sb_y + sb_h], radius=int(26 * s),
                        fill=WHITE, outline=LINE, width=1)
    si_x = sb_x + int(20 * s)
    si_y = sb_y + sb_h / 2
    d.ellipse([si_x - 6, si_y - 6, si_x + 2, si_y + 2], outline=SOFT, width=2)
    d.line([(si_x + 2, si_y + 2), (si_x + 7, si_y + 7)], fill=SOFT, width=2)
    sf2 = font(int(16 * s))
    draw_left(d, sb_x + int(44 * s), sb_y + sb_h / 2, "Search Google or type a URL", sf2, TEXT)
    mic_x = sb_x + sb_w - int(54 * s)
    d.ellipse([mic_x - 5, si_y - 6, mic_x + 5, si_y + 2], outline=SOFT, width=2)
    d.line([(mic_x, si_y + 2), (mic_x, si_y + 7)], fill=SOFT, width=2)
    d.arc([mic_x - 7, si_y - 4, mic_x + 7, si_y + 8], start=0, end=180, fill=SOFT, width=2)
    cam_x = sb_x + sb_w - int(24 * s)
    d.ellipse([cam_x - 7, si_y - 7, cam_x + 7, si_y + 7], outline=SOFT, width=2)
    d.ellipse([cam_x - 2, si_y - 2, cam_x + 2, si_y + 2], outline=SOFT, width=1)

    sc_y = sb_y + sb_h + int(50 * s)
    sc_size = int(64 * s)
    gap = int(48 * s)
    total_w = 2 * sc_size + 1 * gap
    sx = (W - total_w) / 2
    d.rounded_rectangle([sx, sc_y, sx + sc_size, sc_y + sc_size],
                        radius=int(16 * s), fill=MIST, outline=SOFT, width=1)
    yt_cx = sx + sc_size / 2
    yt_cy = sc_y + sc_size / 2
    d.rounded_rectangle([yt_cx - 14, yt_cy - 10, yt_cx + 14, yt_cy + 10],
                        radius=int(6 * s), fill=(255, 0, 0))
    d.polygon([(yt_cx - 4, yt_cy - 5), (yt_cx + 6, yt_cy), (yt_cx - 4, yt_cy + 5)], fill=WHITE)
    nf = font(int(13 * s))
    draw_center(d, sx + sc_size / 2, sc_y + sc_size + int(18 * s), "YouTube", nf, TEXT)
    sx += sc_size + gap
    d.rounded_rectangle([sx, sc_y, sx + sc_size, sc_y + sc_size],
                        radius=int(16 * s), fill=MIST, outline=SOFT, width=1)
    plus_cx = sx + sc_size / 2
    plus_cy = sc_y + sc_size / 2
    d.line([(plus_cx - 8, plus_cy), (plus_cx + 8, plus_cy)], fill=SOFT, width=2)
    d.line([(plus_cx, plus_cy - 8), (plus_cx, plus_cy + 8)], fill=SOFT, width=2)
    draw_center(d, sx + sc_size / 2, sc_y + sc_size + int(18 * s), "Add shortcut", nf, TEXT)

    rf = font(int(13 * s))
    rx = W - int(120 * s)
    draw_left(d, rx, int(112 * s), "Gmail", rf, TEXT)
    rx += text_w(d, "Gmail", rf) + int(24 * s)
    draw_left(d, rx, int(112 * s), "Images", rf, TEXT)
    mx = rx + text_w(d, "Images", rf) + int(24 * s)
    my = int(112 * s)
    for row in range(3):
        for col in range(3):
            d.rectangle([mx + col * 5, my - 6 + row * 5, mx + 3 + col * 5, my - 3 + row * 5], fill=TEXT)
    ax = mx + int(28 * s)
    d.ellipse([ax - 10, my - 10, ax + 10, my + 10], fill=SOFT)

    cb_w = int(150 * s)
    cb_h = int(36 * s)
    cb_x = W - cb_w - int(24 * s)
    cb_y = H - cb_h - int(24 * s)
    d.rounded_rectangle([cb_x, cb_y, cb_x + cb_w, cb_y + cb_h], radius=int(18 * s),
                        fill=(255, 255, 255, 230), outline=LINE, width=1)
    px = cb_x + int(16 * s)
    py = cb_y + cb_h / 2
    d.polygon([(px - 4, py + 4), (px, py - 4), (px + 4, py + 4)], fill=SOFT)
    cf = font(int(13 * s))
    draw_left(d, px + int(12 * s), py, "Customize Chrome", cf, TEXT)

    return img


def make_screenshot_browser():
    return ntp_mockup(1280, 800)


def make_screenshot_palette():
    W, H = 1280, 800
    img = Image.new("RGBA", (W, H), MIST_LT)
    d = ImageDraw.Draw(img, "RGBA")

    hf = font(40, bold=True)
    draw_left(d, 60, 70, "Eucalyptus Mist Theme", hf, TEXT)
    sf = font(20)
    draw_left(d, 60, 120, "A peaceful, distraction-free workspace inside your browser.", sf, TEXT)

    sw = [("Toolbar", DEEP, MIST_LT), ("Active Tab", SOFT, TEXT),
          ("Accent", PASTEL, TEXT), ("Background", MIST, TEXT), ("Text", TEXT, MIST_LT)]
    sw_s = 200
    gap = 30
    x0 = 60
    y0 = 200
    lab = font(18, bold=True)
    val = font(15)
    for name, col, tcol in sw:
        d.rounded_rectangle([x0, y0, x0 + sw_s, y0 + sw_s], radius=14, fill=col, outline=LINE, width=2)
        draw_left(d, x0 + 16, y0 + sw_s + 18, name, lab, TEXT)
        hexv = "#%02X%02X%02X" % col
        draw_left(d, x0 + 16, y0 + sw_s + 44, hexv, val, TEXT)
        x0 += sw_s + gap

    bx = 60
    by = 530
    bf = font(26, bold=True)
    itf = font(19)
    d.text((bx, by), "Why you'll love it", font=bf, fill=TEXT)
    benefits = [
        "Calm sage greens for a quiet, focused workspace.",
        "Clean, premium flat design with balanced contrast.",
        "Pure color - no wallpaper, no gradients, no noise.",
        "Comfortable for long browsing sessions and deep work.",
    ]
    yy = by + 50
    for b in benefits:
        d.ellipse([bx, yy + 6, bx + 12, yy + 18], fill=SOFT)
        d.text((bx + 28, yy), b, font=itf, fill=TEXT)
        yy += 46

    draw_sprig(d, W - 150, 120, 70)
    return img


def make_promo_small():
    W, H = 440, 280
    img = Image.new("RGBA", (W, H), DEEP)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, W, int(8)], fill=DEEP)
    draw_sprig(d, W - 70, H / 2 - 10, 60)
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
    draw_sprig(d, W - 210, H / 2 - 30, 130)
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


def main():
    os.makedirs(os.path.join(OUT, "screenshots", "en"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "promo"), exist_ok=True)
    run_headless_screenshot()
    imgs = {
        os.path.join(OUT, "screenshots", "en", "screenshot-2-palette.png"): make_screenshot_palette(),
        os.path.join(OUT, "promo", "440x280.png"): make_promo_small(),
        os.path.join(OUT, "promo", "1400x560.png"): make_promo_big(),
    }
    for path, im in imgs.items():
        im.convert("RGB").save(path)
        print("saved:", path, im.size)


if __name__ == "__main__":
    main()
