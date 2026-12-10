#!/usr/bin/env python3
"""Draw the BULL RUSH OG image (1200x630) with PIL. No external assets."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)

# sky gradient
for y in range(H):
    t = y / H
    r = int(79 + (207 - 79) * t)
    g = int(179 + (238 - 179) * t)
    b = int(242 + (255 - 242) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

# sun
d.ellipse([1010, 40, 1130, 160], fill=(255, 210, 63))
d.ellipse([1030, 60, 1110, 140], fill=(255, 223, 107))

# candlestick skyline, faint
import random
random.seed(7)
for i in range(16):
    x = 20 + i * 74
    up = random.random() > 0.45
    col = (30, 158, 74) if up else (210, 60, 60)
    top = 90 + random.randint(0, 110)
    body = 30 + random.randint(0, 50)
    d.line([(x + 10, top - 12), (x + 10, top + body + 12)], fill=col, width=4)
    d.rectangle([x, top, x + 20, top + body], fill=col)

# hills
d.ellipse([-200, 380, 700, 700], fill=(126, 200, 80))
d.ellipse([500, 420, 1400, 760], fill=(92, 184, 63))
# ground
d.rectangle([0, 520, W, H], fill=(138, 90, 43))
d.rectangle([0, 520, W, 540], fill=(63, 158, 77))
d.line([(0, 516), (W, 516)], fill=(255, 210, 63), width=4)

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()

# bull, left side standing on the ground
bx, by = 90, 400
d.rounded_rectangle([bx, by + 40, bx + 210, by + 130], radius=30, fill=(34, 163, 85))
d.rounded_rectangle([bx + 20, by + 110, bx + 190, by + 130], radius=8, fill=(126, 226, 160))
d.ellipse([bx + 170, by + 10, bx + 240, by + 80], fill=(34, 163, 85))
d.ellipse([bx + 215, by + 40, bx + 250, by + 70], fill=(181, 240, 200))
d.polygon([(bx + 180, by + 18), (bx + 165, by - 18), (bx + 195, by + 4)], fill=(255, 255, 255))
d.polygon([(bx + 210, by + 12), (bx + 215, by - 22), (bx + 235, by + 2)], fill=(255, 255, 255))
d.ellipse([bx + 212, by + 32, bx + 222, by + 42], fill=(16, 40, 26))
for lx in (bx + 30, bx + 75, bx + 120, bx + 165):
    d.rectangle([lx, by + 128, lx + 26, by + 158], fill=(20, 83, 45))
d.line([(bx + 4, by + 60), (bx - 28, by + 55)], fill=(34, 163, 85), width=8)
d.ellipse([bx - 36, by + 48, bx - 20, by + 64], fill=(20, 83, 45))

# Kenny rider, little ape with purple crown and shades, on the bull's back
rx2, ry2 = 150, 440
# jersey body, white with red trim
d.rounded_rectangle([rx2, ry2 - 38, rx2 + 44, ry2], radius=10, fill=(255, 255, 255))
d.rectangle([rx2, ry2 - 12, rx2 + 44, ry2 - 4], fill=(210, 60, 60))
# arm reaching forward to hold on
d.line([(rx2 + 38, ry2 - 28), (rx2 + 62, ry2 - 38)], fill=(138, 90, 43), width=8)
# head, brown fur
d.ellipse([rx2 + 2, ry2 - 78, rx2 + 42, ry2 - 38], fill=(138, 90, 43))
# ears
d.ellipse([rx2 - 4, ry2 - 66, rx2 + 10, ry2 - 52], fill=(138, 90, 43))
d.ellipse([rx2 + 34, ry2 - 66, rx2 + 48, ry2 - 52], fill=(138, 90, 43))
# face, lighter tan
d.ellipse([rx2 + 10, ry2 - 66, rx2 + 36, ry2 - 46], fill=(232, 195, 154))
# sunglasses, black with teal stripes
d.rounded_rectangle([rx2 + 4, ry2 - 72, rx2 + 40, ry2 - 58], radius=4, fill=(17, 17, 17))
d.rectangle([rx2 + 14, ry2 - 72, rx2 + 18, ry2 - 58], fill=(45, 212, 191))
d.rectangle([rx2 + 26, ry2 - 72, rx2 + 30, ry2 - 58], fill=(45, 212, 191))
# purple crown with gold trim
d.polygon([(rx2 + 4, ry2 - 78), (rx2 + 4, ry2 - 96), (rx2 + 13, ry2 - 86), (rx2 + 22, ry2 - 98), (rx2 + 31, ry2 - 86), (rx2 + 40, ry2 - 96), (rx2 + 40, ry2 - 78)], fill=(123, 47, 190))
d.rectangle([rx2 + 4, ry2 - 80, rx2 + 40, ry2 - 76], fill=(255, 210, 63))

# bear, right side
rx, ry = 950, 430
d.rounded_rectangle([rx, ry + 20, rx + 150, ry + 130], radius=28, fill=(210, 60, 60))
d.ellipse([rx + 8, ry, rx + 42, ry + 34], fill=(210, 60, 60))
d.ellipse([rx + 108, ry, rx + 142, ry + 34], fill=(210, 60, 60))
d.ellipse([rx + 18, ry + 10, rx + 32, ry + 24], fill=(242, 160, 160))
d.ellipse([rx + 118, ry + 10, rx + 132, ry + 24], fill=(242, 160, 160))
d.ellipse([rx + 45, ry + 85, rx + 105, ry + 115], fill=(246, 201, 201))
d.ellipse([rx + 62, ry + 30, rx + 72, ry + 40], fill=(16, 40, 26))
d.ellipse([rx + 88, ry + 30, rx + 98, ry + 40], fill=(16, 40, 26))
d.ellipse([rx + 68, ry + 88, rx + 82, ry + 102], fill=(91, 16, 16))

# gold coins
for cx, cy in ((430, 300), (700, 230), (820, 320)):
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(245, 179, 1))
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], outline=(199, 141, 0), width=3)
    d.text((cx, cy), "P", font=font(30), fill=(122, 82, 0), anchor="mm")

# title
def outline_text(xy, text, f, fill, stroke, sw=6):
    d.text(xy, text, font=f, fill=fill, anchor="mm",
           stroke_width=sw, stroke_fill=stroke)

outline_text((600, 130), "BULL RUSH", font(120), (61, 220, 116), (20, 90, 45), 8)
d.text((600, 215), "Ride the bull. Dodge the bears.", font=font(34), fill=(255, 255, 255),
       anchor="mm", stroke_width=2, stroke_fill=(10, 60, 110))
d.text((600, 585), "Built for poidh bounty #1584", font=font(30), fill=(255, 210, 63),
       anchor="mm", stroke_width=2, stroke_fill=(90, 60, 0))

img.save("og-image.png")
print("saved og-image.png", img.size)
