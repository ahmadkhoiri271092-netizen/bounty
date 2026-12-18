#!/usr/bin/env python3
"""Render screenshot summary card with PIL, embed PNG base64 in screenshot.svg (UTF-8-only hosting)."""
import base64, io, os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1200, 900
img = Image.new("RGB", (W, H), (11, 14, 20))
d = ImageDraw.Draw(img)
def font(sz, bold=False):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
d.rectangle([0, 0, W, 10], fill=(244, 201, 93))
d.text((60, 48), "POIDH BOUNTY #1619 · DECEMBER 2026 UPDATE", font=font(26), fill=(177, 140, 255))
d.text((58, 100), "The claim became", font=font(72, True), fill=(232, 236, 246))
d.text((58, 182), "a website.", font=font(72, True), fill=(244, 201, 93))
stats = [
    ("59.8%", "of December claims carry an artifact-or-cadence\nagent fingerprint (498/833)"),
    ("1.1%", "explicitly disclose AI/agent authorship (9/833)\nkeyword share fell Nov 34.3% -> Dec 25.2%"),
    ("61 -> 561", "median description chars, Jan -> Dec (9.2x)\n46.1% of Dec claims link a web app / GitHub"),
    ("46.5/day", "December claim pace — fastest of 2026\n6,806 claims censused across all chains"),
]
y = 300
for big, small in stats:
    d.text((60, y), big, font=font(52, True), fill=(110, 231, 200))
    for i, line in enumerate(small.split("\n")):
        d.text((420, y + 8 + i * 32), line, font=font(26), fill=(205, 214, 236))
    y += 128
d.text((60, H - 62), "Full 2026 census · sensitivity ladder, issuer side, tempo, prize capture · open data + code", font=font(23), fill=(154, 166, 194))
buf = io.BytesIO(); img.save(buf, "PNG", optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode()
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><image width="{W}" height="{H}" href="data:image/png;base64,{b64}"/></svg>'
with open(os.path.join(HERE, "screenshot.svg"), "w") as f: f.write(svg)
with open(os.path.join(HERE, "screenshot.png"), "wb") as f: f.write(buf.getvalue())
print("screenshot.svg", len(svg), "png", len(buf.getvalue()))
