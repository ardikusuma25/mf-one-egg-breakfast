# One Egg, One Legendary Breakfast (make.fun) - drawn plate.
# Criteria: (1) one egg, plated, finished legendary breakfast;
# (2) appetite: gloss, colour, steam, perfect yolk; (3) one egg
# stretched resourcefully by plain kitchen ingredients; (4) a
# distinct idea; (5) photographic craft.
# The plate: ONE fried egg with a glossy runny yolk enthroned on a
# golden grated-potato hash, with buttered toast soldiers, blistered
# tomato halves, chilli oil and herbs - one egg feeding a feast.
from PIL import Image, ImageDraw, ImageFilter
import math, random

S = 1024
rng = random.Random(20261206)
img = Image.new('RGB', (S, S), (58, 44, 36))
d = ImageDraw.Draw(img, 'RGBA')

# wooden table: soft plank shading + vignette
for i in range(0, S, 128):
    d.line([(i, 0), (i, S)], fill=(46, 34, 26, 255), width=3)
for _ in range(2600):
    x, y = rng.randrange(S), rng.randrange(S)
    d.point((x, y), fill=(rng.choice([(70, 54, 40), (48, 36, 27)])))
img = img.filter(ImageFilter.GaussianBlur(0.6))
d = ImageDraw.Draw(img, 'RGBA')

CX, CY = 512, 500
# plate shadow + plate
d.ellipse([CX-402, CY-382, CX+402, CY+418], fill=(0, 0, 0, 90))
d.ellipse([CX-390, CY-390, CX+390, CY+390], fill=(238, 232, 220))
d.ellipse([CX-390, CY-390, CX+390, CY+390], outline=(196, 186, 168), width=4)
d.ellipse([CX-318, CY-318, CX+318, CY+318], outline=(214, 204, 186), width=3)
d.ellipse([CX-318, CY-318, CX+318, CY+318], fill=(243, 238, 228))

def blob(cx, cy, r, color, wobble=0.16, n=42):
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (1 + wobble * math.sin(a * 3 + cx) * 0.5 + rng.uniform(-0.05, 0.05))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.94))
    d.polygon(pts, fill=color)

# golden potato hash bed (crisp shreds)
blob(CX, CY + 26, 252, (198, 138, 62))
for _ in range(900):
    a = rng.uniform(0, 2 * math.pi); rr = 238 * math.sqrt(rng.random())
    x, y = CX + rr * math.cos(a), CY + 26 + rr * math.sin(a) * 0.94
    ln = rng.uniform(8, 26); an = rng.uniform(0, math.pi)
    col = rng.choice([(226, 170, 84), (214, 148, 66), (240, 192, 106), (176, 116, 48)])
    d.line([(x, y), (x + ln * math.cos(an), y + ln * math.sin(an))], fill=col, width=3)

# blistered tomato halves (top-left and right)
for (tx, ty) in [(CX - 218, CY - 148), (CX + 232, CY - 96)]:
    d.ellipse([tx - 62, ty - 50, tx + 62, ty + 50], fill=(178, 52, 34))
    d.ellipse([tx - 50, ty - 40, tx + 50, ty + 40], fill=(206, 74, 46))
    d.ellipse([tx - 34, ty - 26, tx + 30, ty + 24], fill=(224, 104, 66))
    for k in range(6):
        a = k * math.pi / 3
        d.ellipse([tx + 22 * math.cos(a) - 5, ty + 16 * math.sin(a) - 4, tx + 22 * math.cos(a) + 5, ty + 16 * math.sin(a) + 4], fill=(240, 176, 120))
    d.ellipse([tx - 40, ty - 34, tx - 6, ty - 14], fill=(255, 190, 150, 120))

# buttered toast soldiers (bottom arc)
for i, ang in enumerate([-38, -14, 12, 38]):
    a = math.radians(ang)
    tx, ty = CX + 250 * math.sin(a), CY + 268 * math.cos(a) - 20
    w, h = 44, 118
    pts = [(tx - w/2, ty - h/2), (tx + w/2, ty - h/2), (tx + w/2, ty + h/2), (tx - w/2, ty + h/2)]
    rot = []
    for (x, y) in pts:
        rx = tx + (x - tx) * math.cos(a) - (y - ty) * math.sin(a)
        ry = ty + (x - tx) * math.sin(a) + (y - ty) * math.cos(a)
        rot.append((rx, ry))
    d.polygon(rot, fill=(214, 156, 84))
    inner = [(tx + (x - tx) * 0.72, ty + (y - ty) * 0.82) for (x, y) in rot]
    d.polygon(inner, fill=(240, 200, 128))
    d.ellipse([tx - 12, ty - 30, tx + 14, ty - 6], fill=(250, 226, 140, 200))

# THE one egg: white with crisp lacy edge, glossy runny yolk
blob(CX, CY - 6, 168, (250, 246, 238))
blob(CX, CY - 6, 160, (253, 250, 243))
for _ in range(46):  # lacy crisp edge flecks
    a = rng.uniform(0, 2 * math.pi)
    x, y = CX + 158 * math.cos(a), CY - 6 + 150 * math.sin(a)
    d.ellipse([x - 5, y - 4, x + 5, y + 4], fill=(226, 178, 104))
Y = (CX + 8, CY - 22)
d.ellipse([Y[0] - 62, Y[1] - 54, Y[0] + 62, Y[1] + 54], fill=(240, 148, 22))
d.ellipse([Y[0] - 54, Y[1] - 47, Y[0] + 54, Y[1] + 47], fill=(248, 166, 30))
d.ellipse([Y[0] - 30, Y[1] - 30, Y[0] + 18, Y[1] + 8], fill=(255, 190, 60))
d.ellipse([Y[0] - 20, Y[1] - 26, Y[0] + 2, Y[1] - 8], fill=(255, 226, 150, 235))
d.ellipse([Y[0] + 12, Y[1] + 14, Y[0] + 30, Y[1] + 30], fill=(238, 128, 18, 130))

# chilli oil droplets + herbs + flaky salt over the plate
for _ in range(60):
    a = rng.uniform(0, 2 * math.pi); rr = rng.uniform(60, 280)
    x, y = CX + rr * math.cos(a), CY + rr * math.sin(a) * 0.94
    d.ellipse([x - 3, y - 2, x + 3, y + 2], fill=(196, 62, 26, 190))
for _ in range(90):
    a = rng.uniform(0, 2 * math.pi); rr = rng.uniform(30, 290)
    x, y = CX + rr * math.cos(a), CY + rr * math.sin(a) * 0.94
    d.line([(x, y), (x + rng.uniform(-7, 7), y + rng.uniform(-3, 3))], fill=(52, 110, 44), width=2)
for _ in range(40):
    a = rng.uniform(0, 2 * math.pi); rr = rng.uniform(20, 240)
    x, y = CX + rr * math.cos(a), CY + rr * math.sin(a) * 0.94
    d.point((x, y), fill=(255, 255, 250))

# steam wisps
ov = Image.new('RGBA', (S, S), (0, 0, 0, 0))
od = ImageDraw.Draw(ov)
for sx in [CX - 150, CX + 30, CX + 170]:
    pts = []
    for t in range(60):
        pts.append((sx + 26 * math.sin(t / 9.0), 330 - t * 3.4))
    od.line(pts, fill=(255, 255, 255, 66), width=13)
ov = ov.filter(ImageFilter.GaussianBlur(9))
img = Image.alpha_composite(img.convert('RGBA'), ov).convert('RGB')

# gentle warm light from top-left
light = Image.new('L', (S, S), 0)
ld = ImageDraw.Draw(light)
ld.ellipse([-420, -460, 620, 560], fill=70)
light = light.filter(ImageFilter.GaussianBlur(220))
img = Image.composite(Image.new('RGB', (S, S), (255, 244, 214)), img, light.point(lambda v: v // 3))

img.save('/home/hatch/workspace/makefun/entries/oneegg-20261206/entry.png')
print('saved', img.size)
