"""Figura das três meninges: vista superior real do Kenhub (atlas 648), rótulos PT nos pontos das setas do próprio Kenhub."""
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
_d = ImageDraw.Draw(base)
for box in [(845,118,1400,168),(905,225,1400,302),(950,362,1400,408),(980,482,1400,528),(990,588,1400,668),(995,728,1400,772),(995,848,1400,897),(995,968,1400,1012),(975,1092,1400,1138),(930,1212,1400,1258)]:
    _d.rectangle(box, fill='white')
# apaga as linhas de chamada inglesas que ficaram sobre o fundo branco (fora do encéfalo)
px = base.load(); W0, H0 = base.size
def bg(x, y): r, g, b = px[x, y]; return r > 232 and g > 232 and b > 232
for x in range(560, W0):
    for y in range(4, H0 - 4):
        r, g, b = px[x, y]
        if max(r, g, b) < 200 and bg(x, y - 4) and bg(x, y + 4):
            for k in range(-2, 3): px[x, y + k] = (255, 255, 255)
X0, Y0, X1, Y1 = 30, 90, 990, 1330
c = base.crop((X0, Y0, X1, Y1)); S = 720 / c.width
c = c.resize((720, round(c.height * S)), Image.LANCZOS)
d = ImageDraw.Draw(c)
F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 32)
def P(x, y): return (round((x - X0) * S), round((y - Y0) * S))
for txt, tgt, (lx, ly) in [('Dura-máter', (370, 210), (300, 20)),
                           ('Aracnoide', (213, 739), (40, 420)),
                           ('Pia-máter', (697, 1163), (430, 700))]:
    tx, ty = P(*tgt)
    b = d.textbbox((lx, ly), txt, font=F)
    ax = min(max(tx, b[0] + 10), b[2] - 10); ay = b[3] + 4 if ty > b[3] else b[1] - 4
    d.line([(ax, ay), (tx, ty)], fill='black', width=4)
    d.ellipse([tx - 7, ty - 7, tx + 7, ty + 7], fill='black')
    d.rectangle([b[0] - 6, b[1] - 6, b[2] + 6, b[3] + 6], fill='white', outline='black', width=2)
    d.text((lx, ly), txt, font=F, fill='black')
c.save(sys.argv[2]); print(c.size)
