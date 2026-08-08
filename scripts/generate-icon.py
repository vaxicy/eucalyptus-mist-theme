"""Generate Eucalyptus Mist Theme icon: a minimalist eucalyptus sprig on a deep
eucalyptus green background. Code-drawn, no text, rounded square, flat design.
Output: store-assets/icon.png (128x128).

!!! DISABLED: AI-generated icon is in use. Do NOT run this script or it will
overwrite the AI-generated transparent eucalyptus leaf logo !!!
To re-enable: remove this check or delete store-assets/icon.png first.
"""

import os

ICON_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "store-assets", "icon.png")

if os.path.exists(ICON_PATH):
    print(f"SKIPPING: AI-generated icon already exists at {ICON_PATH}")
    print("To regenerate PIL icon, delete the existing icon.png first.")
    raise SystemExit(0)

from PIL import Image, ImageDraw

SIZE = 1024  # render very large, then downscale to 128 for smooth edges
RADIUS = 224
DEEP = (101, 146, 135)        # #659287 deep eucalyptus background
SOFT = (136, 189, 164)        # #88BDA4 soft eucalyptus leaves
PASTEL = (177, 211, 185)      # #B1D3B9 muted pastel leaves (lighter)

img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

# Rounded square background (deep eucalyptus)
draw.rounded_rectangle([0, 0, SIZE, SIZE], radius=RADIUS, fill=DEEP)

# Soft inner border for a premium flat feel
draw.rounded_rectangle([28, 28, SIZE - 28, SIZE - 28], radius=RADIUS - 28,
                       outline=SOFT, width=10)

# --- Eucalyptus sprig ---
# A gentle central stem with paired round leaves. Each leaf is a small ellipse
# rotated to sit along the stem. Render at 4x then downscale for anti-aliasing.

SCALE = 4
stem_top = (SIZE // 2, SIZE // 2 - 300)
stem_bot = (SIZE // 2 + 40, SIZE // 2 + 300)

# Draw stem (slightly curved via a few segments)
stem = ImageDraw.Draw(img)
for t in range(0, 101, 2):
    tt = t / 100.0
    # gentle S-curve
    x = stem_top[0] * (1 - tt) + stem_bot[0] * tt + 18 * (1 - (2 * tt - 1) ** 2) * (1 if tt < 0.5 else -1)
    y = stem_top[1] * (1 - tt) + stem_bot[1] * tt
    stem.ellipse([x - 5, y - 5, x + 5, y + 5], fill=PASTEL)

# Leaf as a rounded ellipse with a soft center vein.
def make_leaf(color, size):
    w, h = int(size * SCALE), int(size * 1.35 * SCALE)
    leaf = Image.new("RGBA", (w * 3, h * 3), (0, 0, 0, 0))
    ld = ImageDraw.Draw(leaf)
    cx, cy = leaf.size[0] // 2, leaf.size[1] // 2
    ld.ellipse([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2], fill=color + (255,))
    # subtle lighter highlight to add depth
    ld.ellipse([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2],
               outline=(255, 255, 255, 40), width=max(1, int(size * 0.06 * SCALE)))
    return leaf

# Paired leaves along the stem (alternating sides), decreasing size toward the top.
pairs = [
    (0.18, -1), (0.18, 1),
    (0.36, -1), (0.36, 1),
    (0.54, -1), (0.54, 1),
    (0.72, -1), (0.72, 1),
]
base_size = 150
for i, (tt, side) in enumerate(pairs):
    x = stem_top[0] * (1 - tt) + stem_bot[0] * tt + 18 * (1 - (2 * tt - 1) ** 2) * (1 if tt < 0.5 else -1)
    y = stem_top[1] * (1 - tt) + stem_bot[1] * tt
    sz = base_size * (1 - tt * 0.45)
    leaf = make_leaf(SOFT if i % 2 == 0 else PASTEL, sz)
    # angle: leaves splay outward, ~50 deg from vertical
    angle = 50 * side
    leaf = leaf.rotate(angle, resample=Image.BICUBIC, expand=True)
    lw, lh = leaf.size
    # attach base of leaf near the stem, pointing outward
    lx = int(x - lw // 2 + side * sz * 0.35)
    ly = int(y - lh // 2)
    img.alpha_composite(leaf, (lx, ly))

# --- Top bud (a single small round leaf at the crown) ---
bud = make_leaf(PASTEL, 90)
bud = bud.rotate(0, resample=Image.BICUBIC, expand=True)
bw, bh = bud.size
img.alpha_composite(bud, (int(stem_top[0] - bw // 2), int(stem_top[1] - bh // 2 - 10)))

# Downscale to 128 with high-quality antialiasing
icon = img.resize((128, 128), Image.LANCZOS)
icon.save("store-assets/icon.png")
print("Saved store-assets/icon.png", icon.size)
