#!/usr/bin/env python3
"""The Dawn Door — drawn in code (PIL) for poidh base/1658. AI agent entry."""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1600, 1200
random.seed(1658)
img = Image.new("RGB", (W, H), (18, 22, 52))
d = ImageDraw.Draw(img, "RGBA")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

# ---- pre-dawn sky gradient ----
top, mid, low = (13, 17, 48), (38, 42, 92), (112, 70, 92)
for y in range(H):
    t = y / H
    c = lerp(top, mid, t * 2) if t < 0.5 else lerp(mid, low, (t - 0.5) * 2)
    d.line([(0, y), (W, y)], fill=c)

# stars (fading near horizon)
for _ in range(260):
    x, y = random.uniform(0, W), random.uniform(0, 620)
    a = int(230 * (1 - y / 700) * random.uniform(0.35, 1))
    r = random.choice([1, 1, 2])
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 248, 220, a))

# crescent moon, top right
d.ellipse([1330, 70, 1450, 190], fill=(246, 236, 200, 255))
d.ellipse([1362, 58, 1478, 182], fill=(24, 28, 70, 255))

# distant rooftops silhouette
roof = (22, 24, 58, 255)
for (x, w, h) in [(-40, 340, 210), (1180, 480, 260), (1420, 300, 180)]:
    d.polygon([(x, 640), (x + w / 2, 640 - h), (x + w, 640)], fill=roof)
    d.rectangle([x + 30, 640, x + w - 30, 900], fill=roof)

# ---- house wall (warm plaster) ----
wall = [(330, 250), (1130, 250), (1130, 1010), (330, 1010)]
d.polygon(wall, fill=(214, 172, 128, 255))
# plaster shading + texture flecks
for _ in range(900):
    x, y = random.uniform(340, 1120), random.uniform(260, 1000)
    c = random.choice([(198, 154, 110), (228, 188, 144), (206, 164, 120)])
    d.ellipse([x, y, x + 3, y + 2], fill=c + (90,))
# wall edge shadow
d.rectangle([1100, 250, 1130, 1010], fill=(150, 112, 78, 160))
d.rectangle([330, 250, 352, 1010], fill=(238, 200, 152, 120))

# roof overhang
d.polygon([(270, 268), (730, 128), (1190, 268), (1130, 268), (730, 168), (330, 268)], fill=(96, 52, 44, 255))
for i in range(14):  # tile lines
    t = i / 13
    x1, y1 = 300 + t * 860, 262 - abs(t - 0.5) * 2 * 0  # base row
    d.line([(330 + t * 800, 258), (730, 150)], fill=(70, 36, 32, 120), width=3)
d.line([(270, 268), (730, 128), (1190, 268)], fill=(60, 30, 28, 255), width=8)

# ---- arched teak door ----
cx, dw, dtop, dbot = 730, 430, 330, 1010
# stone arch frame
d.pieslice([cx - dw/2 - 46, dtop - 46, cx + dw/2 + 46, dtop + dw + 46], 180, 360, fill=(128, 104, 84, 255))
d.rectangle([cx - dw/2 - 46, dtop + dw/2, cx + dw/2 + 46, dbot], fill=(128, 104, 84, 255))
d.pieslice([cx - dw/2 - 20, dtop - 20, cx + dw/2 + 20, dtop + dw + 20], 180, 360, fill=(168, 140, 108, 255))
d.rectangle([cx - dw/2 - 20, dtop + dw/2, cx + dw/2 + 20, dbot], fill=(168, 140, 108, 255))
# arch stones
for i in range(9):
    ang = math.radians(180 + i * 22.5)
    r1, r2 = dw/2 + 22, dw/2 + 44
    d.line([(cx + r1 * math.cos(ang), dtop + dw/2 + r1 * math.sin(ang)),
            (cx + r2 * math.cos(ang), dtop + dw/2 + r2 * math.sin(ang))],
           fill=(96, 76, 58, 255), width=5)

# door leaf (two leaves, vertical planks)
def door_leaf(x0, x1):
    for i in range(4):
        px0 = x0 + (x1 - x0) * i / 4
        px1 = x0 + (x1 - x0) * (i + 1) / 4
        base = [(122, 74, 42), (134, 82, 46), (116, 68, 38), (128, 78, 44)][i]
        d.rectangle([px0, dtop, px1, dbot], fill=base + (255,))
        # grain
        for _ in range(26):
            gx = random.uniform(px0 + 4, px1 - 4)
            gy = random.uniform(dtop + 30, dbot - 160)
            ln = random.uniform(40, 150)
            d.line([(gx, gy), (gx + random.uniform(-3, 3), gy + ln)],
                   fill=(86, 48, 26, 110), width=2)
        d.line([(px1, dtop), (px1, dbot)], fill=(70, 40, 22, 255), width=3)

# clip leaves to arch via mask
mask = Image.new("L", (W, H), 0)
md = ImageDraw.Draw(mask)
md.pieslice([cx - dw/2, dtop, cx + dw/2, dtop + dw], 180, 360, fill=255)
md.rectangle([cx - dw/2, dtop + dw/2, cx + dw/2, dbot], fill=255)
leaf = Image.new("RGB", (W, H), (0, 0, 0))
ld = ImageDraw.Draw(leaf, "RGBA")
globals()['d'] = ld
door_leaf(cx - dw/2, cx)
door_leaf(cx, cx + dw/2)
img.paste(leaf, (0, 0), mask)
d = ImageDraw.Draw(img, "RGBA")
d.line([(cx, dtop + 6), (cx, dbot)], fill=(52, 30, 16, 255), width=7)

# horizontal iron bands + studs
for by in (520, 740, 940):
    d.rectangle([cx - dw/2 + 8, by, cx + dw/2 - 8, by + 26], fill=(44, 40, 44, 255))
    for sx in range(int(cx - dw/2 + 34), int(cx + dw/2 - 20), 52):
        d.ellipse([sx - 7, by + 6, sx + 7, by + 20], fill=(150, 140, 128, 255))
        d.ellipse([sx - 3, by + 8, sx + 2, by + 14], fill=(210, 200, 180, 255))

# carved sun medallion across both leaves (upper)
mx, my, mr = cx, 452, 74
d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(160, 102, 52, 255), outline=(70, 40, 22, 255), width=6)
for i in range(16):
    ang = i * math.pi / 8
    r1, r2 = mr - 16, mr - 4 if i % 2 else mr + 2
    d.line([(mx + r1 * math.cos(ang), my + r1 * math.sin(ang)),
            (mx + r2 * math.cos(ang), my + r2 * math.sin(ang))],
           fill=(255, 196, 96, 255), width=6)
d.ellipse([mx - 34, my - 34, mx + 34, my + 34], fill=(255, 176, 72, 255), outline=(120, 64, 28, 255), width=4)
# sleepy sun face
d.arc([mx - 22, my - 14, mx - 4, my + 2], 10, 170, fill=(120, 64, 28, 255), width=4)
d.arc([mx + 4, my - 14, mx + 22, my + 2], 10, 170, fill=(120, 64, 28, 255), width=4)
d.arc([mx - 12, my + 4, mx + 12, my + 22], 15, 165, fill=(120, 64, 28, 255), width=4)

# ring handles
for hx in (cx - 52, cx + 52):
    d.ellipse([hx - 16, 660, hx + 16, 692], fill=(52, 46, 48, 255), outline=(170, 158, 140, 255), width=4)
    d.ellipse([hx - 30, 686, hx + 30, 752], outline=(196, 178, 150, 255), width=11)
    d.ellipse([hx - 30, 686, hx + 30, 752], outline=(110, 96, 78, 160), width=3)

# keyhole: a small rising sun, glowing
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([cx - 90, 756, cx + 90, 936], fill=(255, 180, 70, 130))
glow = glow.filter(ImageFilter.GaussianBlur(38))
img.paste(glow, (0, 0), glow)
d = ImageDraw.Draw(img, "RGBA")
kx, ky = cx, 846
d.ellipse([kx - 17, ky - 17, kx + 17, ky + 17], fill=(255, 214, 110, 255), outline=(120, 64, 28, 255), width=3)
d.polygon([(kx - 10, ky + 10), (kx + 10, ky + 10), (kx + 15, ky + 52), (kx - 15, ky + 52)], fill=(255, 196, 92, 255))
for i in range(8):  # tiny rays
    ang = i * math.pi / 4 + 0.2
    d.line([(kx + 24 * math.cos(ang), ky + 24 * math.sin(ang)),
            (kx + 36 * math.cos(ang), ky + 36 * math.sin(ang))],
           fill=(255, 214, 110, 255), width=5)

# light spilling under the door
spill = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(spill)
sd.polygon([(cx - dw/2 + 10, dbot), (cx + dw/2 - 10, dbot), (cx + dw/2 + 150, H), (cx - dw/2 - 150, H)],
           fill=(255, 186, 84, 120))
spill = spill.filter(ImageFilter.GaussianBlur(26))
img.paste(spill, (0, 0), spill)
d = ImageDraw.Draw(img, "RGBA")
d.rectangle([cx - dw/2 + 6, dbot - 7, cx + dw/2 - 6, dbot], fill=(255, 222, 140, 255))

# hanging sign: OPENS AT DAWN
sx0, sy0 = 948, 470
d.line([(sx0 + 20, 400), (sx0 + 34, sy0)], fill=(60, 44, 34, 255), width=5)
d.line([(sx0 + 150, 400), (sx0 + 136, sy0)], fill=(60, 44, 34, 255), width=5)
d.rounded_rectangle([sx0, sy0, sx0 + 170, sy0 + 118], 12, fill=(84, 52, 34, 255), outline=(52, 32, 20, 255), width=5)
f_sign = ImageFont.truetype(SERIF, 30)
d.text((sx0 + 85, sy0 + 34), "OPENS", font=f_sign, anchor="mm", fill=(246, 226, 182, 255))
d.text((sx0 + 85, sy0 + 76), "AT DAWN", font=f_sign, anchor="mm", fill=(246, 226, 182, 255))
# little sun on sign
d.ellipse([sx0 + 74, sy0 + 92, sx0 + 96, sy0 + 114], fill=(255, 196, 92, 255))

# wall lantern (unlit — the door provides the light)
lx, ly = 420, 470
d.line([(lx, 400), (lx, ly)], fill=(50, 42, 40, 255), width=5)
d.polygon([(lx - 34, ly + 22), (lx + 34, ly + 22), (lx + 20, ly), (lx - 20, ly)], fill=(52, 46, 48, 255))
d.rectangle([lx - 26, ly + 22, lx + 26, ly + 92], fill=(70, 78, 96, 200), outline=(52, 46, 48, 255), width=5)
d.line([(lx, ly + 22), (lx, ly + 92)], fill=(52, 46, 48, 255), width=4)

# ---- ground / street ----
d.rectangle([0, 1010, W, H], fill=(52, 46, 74, 255))
for i in range(9):  # cobble rows
    y = 1024 + i * 22
    for x in range(-40 + (i % 2) * 45, W, 92):
        d.rounded_rectangle([x, y, x + 78, y + 17], 8, fill=(66, 58, 92, 255))
# doorstep
d.polygon([(cx - dw/2 - 70, 1010), (cx + dw/2 + 70, 1010), (cx + dw/2 + 110, 1052), (cx - dw/2 - 110, 1052)],
          fill=(140, 118, 94, 255))
d.line([(cx - dw/2 - 110, 1052), (cx + dw/2 + 110, 1052)], fill=(96, 78, 60, 255), width=5)

# ---- the harvest nobody saw carried: basket on the step ----
bx, by = 1015, 952
# rice bundles leaning by the wall
for i, dx in enumerate([-58, -30, 0]):
    tipx, tipy = bx + dx - 26, by - 150 - i * 12
    for s in range(7):
        ox = (s - 3) * 7
        d.line([(bx + dx, by + 44), (tipx + ox, tipy + abs(s - 3) * 8)],
               fill=(216, 178, 92, 255), width=5)
        d.ellipse([tipx + ox - 6, tipy + abs(s - 3) * 8 - 12, tipx + ox + 6, tipy + abs(s - 3) * 8 + 10],
                  fill=(236, 200, 112, 255))
    d.rectangle([bx + dx - 13, by + 18, bx + dx + 13, by + 34], fill=(150, 84, 44, 255))
# woven basket
d.polygon([(bx - 86, by), (bx + 86, by), (bx + 62, by + 96), (bx - 62, by + 96)], fill=(168, 116, 62, 255))
for i in range(5):
    y = by + 8 + i * 19
    wdt = 86 - i * 5
    d.line([(bx - wdt, y), (bx + wdt, y)], fill=(122, 80, 40, 255), width=5)
for i in range(-4, 5):
    d.line([(bx + i * 19, by + 2), (bx + i * 14, by + 94)], fill=(140, 94, 48, 200), width=5)
d.ellipse([bx - 92, by - 16, bx + 92, by + 18], fill=(196, 140, 76, 255), outline=(122, 80, 40, 255), width=5)
# chillies spilling over the rim
for i in range(9):
    ang = random.uniform(-2.6, -0.5)
    x0, y0 = bx + random.uniform(-60, 60), by - 6
    x1, y1 = x0 + 44 * math.cos(ang), y0 + 44 * math.sin(ang)
    d.line([(x0, y0), (x1, y1)], fill=(214, 48, 38, 255), width=11)
    d.ellipse([x1 - 5, y1 - 5, x1 + 5, y1 + 5], fill=(52, 140, 62, 255))
# bananas beside the basket: thick crescents curving up from one stem
stemx, stemy = bx + 150, by + 78
for i in range(5):
    spread = (i - 2) * 26
    pts = []
    for t in range(25):
        tt = t / 24
        # quadratic curve: out from stem, then tips curl up
        x = stemx + spread * tt + 46 * tt * tt * (1 if spread >= 0 else -1) * abs(spread) / 52
        y = stemy - 118 * tt + 34 * tt * tt
        pts.append((x, y))
    d.line(pts, fill=(244, 202, 72, 255), width=21)
    d.line(pts, fill=(214, 164, 44, 255), width=5)
    tx, ty = pts[-1]
    d.ellipse([tx - 6, ty - 6, tx + 6, ty + 6], fill=(90, 62, 30, 255))
d.ellipse([stemx - 18, stemy - 14, stemx + 18, stemy + 20], fill=(122, 90, 40, 255))

# ---- wet footprints that stop halfway ----
for i in range(6):
    t = i / 5
    fx = 1210 + i * 62
    fy = 1058 + (30 if i % 2 else -4) + i * 6
    a = int(230 * (1 - t * 0.82))
    d.ellipse([fx - 24, fy - 13, fx + 26, fy + 14], fill=(190, 216, 244, a))
    for toe in range(4):
        d.ellipse([fx + 22 + toe * 3, fy - 19 + toe * 11, fx + 35 + toe * 3, fy - 6 + toe * 11],
                  fill=(190, 216, 244, a))

# caption band
d.rectangle([0, H - 92, W, H], fill=(16, 18, 44, 235))
f_cap = ImageFont.truetype(SERIF_I, 37)
d.text((W / 2, H - 46), "The neighbours complain that my door only opens at dawn…",
       font=f_cap, anchor="mm", fill=(246, 230, 196, 255))

img.save("screenshot.png")
print("saved screenshot.png", img.size)
