"""Fossa romboide: recorte focal do atlas real do Kenhub (3187, vista posterior do tronco), sem as linhas inglesas, rótulos PT nos pontos do Kenhub."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
base = Image.open(sys.argv[1]).convert('RGB')
X0, Y0, X1, Y1 = 640, 560, 1340, 1100
base = base.crop((X0, Y0, X1, Y1))
for _ in range(2):
    med = base.filter(ImageFilter.MedianFilter(9)); pb = base.load(); pm = med.load()
    for x in range(base.width):
        for y in range(base.height):
            r, g, b = pb[x, y]
            if max(r, g, b) < 150 and max(r, g, b) - min(r, g, b) < 30:
                pb[x, y] = pm[x, y]
S = 720 / base.width
c = base.resize((720, round(base.height * S)), Image.LANCZOS)
TOP, BOT = 80, 80
cv = Image.new('RGB', (720, TOP + c.height + BOT), 'white'); cv.paste(c, (0, TOP))
d = ImageDraw.Draw(cv)
F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 30)
def P(x, y): return (round((x - X0) * S), round((y - Y0) * S) + TOP)
for txt, tgt, (lx, ly) in [('Fossa romboide', (985, 820), (250, 18)),
                           ('Pedúnculo cerebelar médio', (792, 668), (10, TOP + c.height + 22)) if False else ('Bulbo, parte superior', (908, 978), (10, TOP + c.height + 22))]:
    tx, ty = P(*tgt)
    b = d.textbbox((lx, ly), txt, font=F)
    ax = min(max(tx, b[0] + 10), b[2] - 10); ay = b[3] + 4 if ty > b[3] else b[1] - 4
    d.line([(ax, ay), (tx, ty)], fill='black', width=4)
    d.ellipse([tx - 7, ty - 7, tx + 7, ty + 7], fill='black')
    d.rectangle([b[0] - 6, b[1] - 6, b[2] + 6, b[3] + 6], fill='white')
    d.text((lx, ly), txt, font=F, fill='black')
cv.save(sys.argv[2]); print(cv.size)
