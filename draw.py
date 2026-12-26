"""Draw BORROWED WEATHER, shop 251: an umbrella-lending shopfront."""

import math
import random

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

img = Image.new("RGB", (W, H), (38, 54, 92))
d = ImageDraw.Draw(img, "RGBA")
random.seed(251)

# sky gradient
for y in range(760):
    t = y / 760
    d.line([(0, y), (W, y)], fill=(int(38 + 60 * t), int(54 + 70 * t), int(92 + 70 * t)))

# rain
for _ in range(260):
    x, y = random.randint(-40, W), random.randint(0, 760)
    d.line([(x, y), (x - 9, y + 30)], fill=(180, 210, 240, 120), width=3)

# pavement
d.rectangle([0, 760, W, H], fill=(52, 58, 74))
for x in range(0, W, 128):
    d.line([(x, 760), (x - 40, H)], fill=(70, 78, 98), width=4)
d.line([(0, 760), (W, 760)], fill=(90, 100, 124), width=6)
# puddles
for cx, cy, rx in [(180, 930, 130), (820, 960, 150), (520, 880, 90)]:
    d.ellipse([cx - rx, cy - 22, cx + rx, cy + 22], fill=(110, 160, 210, 170))
    d.ellipse([cx - rx // 2, cy - 10, cx + rx // 2, cy + 10], fill=(170, 210, 245, 160))

# building body
d.rounded_rectangle([232, 330, 792, 770], 18, fill=(16, 122, 134), outline=(10, 70, 82), width=8)
# brick hints
for y in range(380, 760, 46):
    d.line([(240, y), (784, y)], fill=(14, 104, 116), width=3)

# giant umbrella roof: coloured wedges
cx, cy, r = 512, 392, 348
cols = [(232, 76, 60), (246, 176, 65), (250, 222, 89), (46, 204, 150), (52, 152, 219), (155, 89, 182)]
for i in range(12):
    a0 = 180 + i * 15
    d.pieslice([cx - r, cy - r, cx + r, cy + r], a0, a0 + 15, fill=cols[i % 6], outline=(30, 30, 50), width=4)
# scalloped edge
for i in range(12):
    a = math.radians(180 + i * 15 + 7.5)
    ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
    d.ellipse([ex - 34, ey - 20, ex + 34, ey + 20], fill=cols[i % 6], outline=(30, 30, 50), width=3)
# finial ball sitting on the canopy
d.ellipse([cx - 15, cy - r - 24, cx + 15, cy - r + 6], fill=(250, 222, 89), outline=(30, 30, 50), width=4)

# sign board
d.rounded_rectangle([262, 392, 762, 492], 16, fill=(24, 28, 48), outline=(250, 222, 89), width=6)
f_sign = ImageFont.truetype(BOLD, 58)
d.text((512, 442), "BORROWED", font=f_sign, fill=(255, 244, 200), anchor="mm")
# second line smaller inside? widen: draw WEATHER below sign on banner
d.rounded_rectangle([332, 492, 692, 552], 12, fill=(232, 76, 60), outline=(30, 30, 50), width=4)
d.text((512, 522), "WEATHER", font=ImageFont.truetype(BOLD, 44), fill=(255, 255, 255), anchor="mm")

# windows with umbrellas
def umbrella(x, y, s, col):
    d.pieslice([x - s, y - s, x + s, y + s], 180, 360, fill=col, outline=(30, 30, 50), width=3)
    d.line([(x, y), (x, y + s + 26)], fill=(240, 240, 240), width=5)
    d.arc([x - 14, y + s + 8, x + 14, y + s + 40], 0, 180, fill=(240, 240, 240), width=5)


for wx in (300, 612):
    d.rounded_rectangle([wx, 580, wx + 150, 730], 10, fill=(190, 225, 245), outline=(10, 70, 82), width=6)
    umbrella(wx + 42, 640, 34, (232, 76, 60))
    umbrella(wx + 104, 640, 34, (246, 176, 65))
    d.line([(wx + 75, 580), (wx + 75, 730)], fill=(10, 70, 82), width=5)

# door with number
d.rounded_rectangle([462, 580, 562, 770], 12, fill=(120, 62, 40), outline=(60, 30, 18), width=6)
d.ellipse([482, 600, 542, 660], fill=(250, 222, 89), outline=(60, 30, 18), width=4)
d.text((512, 631), "251", font=ImageFont.truetype(BOLD, 28), fill=(40, 26, 10), anchor="mm")
d.ellipse([538, 688, 554, 704], fill=(250, 222, 89))

# tagline on pavement board
d.rounded_rectangle([202, 786, 822, 846], 12, fill=(255, 244, 200), outline=(30, 30, 50), width=4)
d.text((512, 816), "UMBRELLAS BY THE HOUR", font=ImageFont.truetype(BOLD, 38), fill=(24, 28, 48), anchor="mm")

img.save("/home/hatch/workspace/makefun-clean/r2/shopfront/entry.png")
print("saved")
