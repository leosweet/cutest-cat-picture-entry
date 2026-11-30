#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — program-drawn cat picture.

A ginger kitten wedged into a cardboard box that is far too small for
it, peeking out with huge eyes on a warm sunny morning. Drawn entirely
with Pillow primitives: deterministic, no randomness, no external files.
Writes 1024x1024 PNG to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")

CREAM = (255, 244, 224)
WALL_TOP = (255, 238, 205)
WALL_BOT = (255, 214, 170)
FLOOR = (214, 164, 110)
FLOOR_DARK = (196, 146, 96)
BOX = (196, 138, 84)
BOX_DARK = (170, 114, 64)
BOX_LIGHT = (222, 164, 104)
GINGER = (242, 158, 74)
GINGER_DARK = (214, 122, 44)
GINGER_LIGHT = (255, 196, 120)
CREAM_FUR = (255, 236, 205)
PINK = (244, 150, 158)
PINK_DARK = (224, 110, 120)
EYE = (176, 106, 28)
NOSE = (226, 105, 118)
INK = (84, 54, 32)
YARN = (214, 92, 110)
TEAL = (96, 164, 150)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img, "RGBA")


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(top, bottom, y0, y1):
    for y in range(y0, y1):
        d.line([(0, y), (W, y)], fill=lerp(top, bottom, (y - y0) / max(1, y1 - y0)))


def ellipse(cx, cy, rx, ry, **kw):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], **kw)


def rrect(x0, y0, x1, y1, r, **kw):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, **kw)


# ---- room: warm wall gradient, sunlit window, wooden floor ----
vgrad(WALL_TOP, WALL_BOT, 0, 760)
d.rectangle([0, 760, W, H], fill=FLOOR)
for i in range(6):
    y = 790 + i * 40
    d.line([(0, y), (W, y)], fill=FLOOR_DARK, width=3)
    d.line([(0, y + 22), (W, y + 22)], fill=(206, 156, 102), width=2)

# window, top left, with soft sun
rrect(70, 130, 330, 390, 26, fill=(255, 252, 240), outline=(190, 150, 100), width=10)
d.rectangle([86, 146, 314, 374], fill=(178, 222, 244))
d.ellipse([120, 170, 240, 290], fill=(255, 236, 150))
d.ellipse([130, 180, 230, 280], fill=(255, 246, 190))
d.ellipse([250, 180, 300, 210], fill=(255, 255, 255))
d.ellipse([270, 195, 315, 220], fill=(255, 255, 255))
d.line([(200, 146), (200, 374)], fill=(255, 252, 240), width=14)
d.line([(86, 260), (314, 260)], fill=(255, 252, 240), width=14)
# sunbeams across the wall
for x0, y0, x1, y1 in [(330, 120, 700, 260), (330, 210, 760, 420), (330, 300, 700, 560)]:
    d.polygon([(x0, y0), (x1, y1), (x1 + 60, y1 + 40), (x0 + 30, y0 + 60)],
              fill=(255, 240, 170, 60))

# framed paw-print picture on the wall, top right
rrect(700, 90, 950, 250, 20, fill=(255, 252, 240), outline=(190, 150, 100), width=8)
for cx, cy, s in [(760, 150, 1.0), (830, 130, 0.8), (900, 160, 1.0), (795, 205, 0.9), (870, 210, 0.85)]:
    ellipse(cx, cy, int(16 * s), int(13 * s), fill=PINK_DARK)
    for dx, dy in [(-16, -16), (0, -20), (16, -16)]:
        ellipse(cx + int(dx * s), cy + int(dy * s), int(6 * s), int(8 * s), fill=PINK_DARK)

# soft rug under the box
ellipse(512, 880, 380, 78, fill=(244, 190, 150, 200))
ellipse(512, 880, 320, 58, fill=(250, 214, 178, 200))

# ---- cardboard box (too small for the cat) ----
# box body
d.polygon([(300, 640), (724, 640), (700, 960), (324, 960)], fill=BOX)
d.polygon([(300, 640), (724, 640), (700, 700), (324, 700)], fill=BOX_LIGHT)
d.polygon([(300, 640), (360, 640), (352, 960), (324, 960)], fill=BOX_DARK)
d.polygon([(664, 640), (724, 640), (700, 960), (672, 960)], fill=BOX_DARK)
# tape stripe
d.polygon([(500, 640), (524, 640), (520, 960), (504, 960)], fill=(232, 190, 130))
# flaps, open
d.polygon([(300, 640), (420, 560), (470, 640)], fill=BOX_LIGHT)
d.polygon([(724, 640), (610, 556), (560, 640)], fill=BOX_LIGHT)
d.polygon([(300, 640), (420, 560), (470, 640)], outline=BOX_DARK, width=4)
d.polygon([(724, 640), (610, 556), (560, 640)], outline=BOX_DARK, width=4)
# box label: a tiny heart
for cx, cy in [(620, 800)]:
    ellipse(cx - 16, cy - 8, 13, 12, fill=PINK_DARK)
    ellipse(cx + 16, cy - 8, 13, 12, fill=PINK_DARK)
    d.polygon([(cx - 26, cy - 2), (cx + 26, cy - 2), (cx, cy + 26)], fill=PINK_DARK)

# ---- the cat: big round head, ears, body squished in the box ----
# tail curling out of the box, right side: one smooth ginger curve,
# rounded joints, dark bands, cream tip
tail_pts = [(690, 690), (760, 668), (820, 672), (858, 706), (846, 752), (828, 782)]
d.line(tail_pts, fill=GINGER, width=50)
for cx, cy in tail_pts:
    ellipse(cx, cy, 25, 25, fill=GINGER)
for cx, cy, ang in [(790, 670, 70), (838, 690, 40)]:
    d.line([(cx - 14, cy - 22), (cx - 14, cy + 22)], fill=GINGER_DARK, width=7)
ellipse(828, 782, 25, 25, fill=CREAM_FUR)

# body: a fluffy mound spilling over the box rim
ellipse(512, 640, 210, 130, fill=GINGER)
ellipse(512, 700, 150, 90, fill=CREAM_FUR)

# ears
d.polygon([(380, 420), (330, 250), (480, 330)], fill=GINGER)
d.polygon([(644, 420), (694, 250), (544, 330)], fill=GINGER)
d.polygon([(392, 400), (356, 286), (458, 338)], fill=PINK)
d.polygon([(632, 400), (668, 286), (566, 338)], fill=PINK)
d.polygon([(380, 420), (330, 250), (480, 330)], outline=GINGER_DARK, width=6)
d.polygon([(644, 420), (694, 250), (544, 330)], outline=GINGER_DARK, width=6)
# ear tufts
d.line([(352, 268), (340, 232)], fill=GINGER_DARK, width=5)
d.line([(672, 268), (684, 232)], fill=GINGER_DARK, width=5)

# head: big and round
ellipse(512, 430, 185, 165, fill=GINGER)
# forehead stripes: short, soft, curved like a little tabby "M"
for x0, x1 in [(458, 472), (504, 520), (552, 566)]:
    d.line([(x0, 300), (x1, 326)], fill=GINGER_DARK, width=6)
# cheek fluff
ellipse(360, 500, 52, 42, fill=GINGER_LIGHT)
ellipse(664, 500, 52, 42, fill=GINGER_LIGHT)
# white muzzle patch
ellipse(512, 520, 92, 62, fill=CREAM_FUR)

# eyes: huge, amber, looking up at the viewer
for cx in (432, 592):
    ellipse(cx, 430, 52, 58, fill=(255, 255, 255))
    ellipse(cx, 432, 38, 44, fill=EYE)
    ellipse(cx, 434, 20, 26, fill=(60, 32, 8))
    ellipse(cx - 12, 414, 12, 12, fill=(255, 255, 255))
    ellipse(cx + 10, 448, 6, 6, fill=(255, 255, 255))
# soft happy brows, high and curved
d.arc([402, 352, 468, 396], 200, 340, fill=GINGER_DARK, width=6)
d.arc([556, 352, 622, 396], 200, 340, fill=GINGER_DARK, width=6)

# nose and mouth: tiny pink triangle nose, little "w" mouth
d.polygon([(512, 492), (488, 512), (536, 512)], fill=NOSE)
d.arc([470, 512, 512, 552], 20, 160, fill=INK, width=5)
d.arc([512, 512, 554, 552], 20, 160, fill=INK, width=5)
# blush
ellipse(392, 508, 26, 15, fill=(244, 150, 158, 170))
ellipse(632, 508, 26, 15, fill=(244, 150, 158, 170))
# whiskers
for (x0, y0, x1, y1) in [(420, 500, 300, 470), (420, 520, 306, 520), (420, 540, 312, 572),
                         (604, 500, 724, 470), (604, 520, 718, 520), (604, 540, 712, 572)]:
    d.line([(x0, y0), (x1, y1)], fill=(255, 255, 255, 220), width=4)

# front paws draped over the box rim
for cx in (400, 624):
    ellipse(cx, 668, 62, 42, fill=GINGER)
    ellipse(cx, 676, 46, 30, fill=CREAM_FUR)
    for dx in (-18, 0, 18):
        d.line([(cx + dx, 656), (cx + dx, 690)], fill=GINGER_DARK, width=4)

# ---- ball of yarn, bottom left, with a loose thread to the box ----
ellipse(180, 880, 62, 62, fill=YARN)
d.arc([140, 840, 220, 920], 180, 300, fill=(255, 180, 190), width=8)
for ang in range(0, 360, 30):
    import math
    a = math.radians(ang)
    d.arc([128, 828, 232, 932], ang, ang + 60, fill=(180, 60, 80), width=5)
d.line([(232, 900), (330, 860), (380, 800)], fill=YARN, width=5)
d.line([(232, 900), (330, 860), (380, 800)], fill=(255, 255, 255, 120), width=2)

# tiny butterfly above the cat, top right of head
for (sx, sy) in [(1, 1)]:
    bx, by = 700, 330
    ellipse(bx - 22, by - 6, 18, 12, fill=TEAL)
    ellipse(bx + 22, by - 6, 18, 12, fill=TEAL)
    ellipse(bx - 18, by + 12, 14, 10, fill=(120, 190, 175))
    ellipse(bx + 18, by + 12, 14, 10, fill=(120, 190, 175))
    d.line([(bx, by - 14), (bx, by + 16)], fill=INK, width=4)

# ---- caption: the little story, in the judge's language ----
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 26)
except OSError:
    font = ImageFont.load_default()
    small = font
d.text((512, 60), "The box was too small.", font=font, fill=INK, anchor="mm")
d.text((512, 100), "The cat did not care.", font=small, fill=(140, 100, 60), anchor="mm")

# very soft vignette
vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
vd.ellipse([-260, -260, W + 260, H + 260], outline=(120, 70, 30, 22), width=60)
img = Image.alpha_composite(img.convert("RGBA"), vig).convert("RGB")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, format="PNG", optimize=True)
print("wrote", OUT, img.size)
