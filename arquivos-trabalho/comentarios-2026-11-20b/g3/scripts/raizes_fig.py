"""Raízes do nervo espinal: recorte focal do corte transversal real do Kenhub (cap-441), rótulos PT nos pontos das setas do Kenhub."""
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
from PIL import ImageFilter
# apaga as linhas de chamada e pontos pretos do Kenhub (cinza-escuro sem saturação), preenchendo com a mediana da vizinhança
med = base.filter(ImageFilter.MedianFilter(9)); pb = base.load(); pm = med.load()
for _ in range(2):
    for x in range(base.width):
        for y in range(base.height):
            r, g, b = pb[x, y]
            if max(r, g, b) < 150 and max(r, g, b) - min(r, g, b) < 22:
                pb[x, y] = pm[x, y]
    med = base.filter(ImageFilter.MedianFilter(9)); pm = med.load()
X0, Y0, X1, Y1 = 230, 440, 770, 760
c = base.crop((X0, Y0, X1, Y1)); S = 760 / c.width
c = c.resize((760, round(c.height * S)), Image.LANCZOS)
TOP, BOT = 90, 90
cv = Image.new('RGB', (760, TOP + c.height + BOT), 'white'); cv.paste(c, (0, TOP))
d = ImageDraw.Draw(cv)
F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 30)
def P(x, y): return (round((x - X0) * S), round((y - Y0) * S) + TOP)
for txt, tgt, (lx, ly) in [('Raiz anterior (motora)', (322, 625), (10, 20)),
                           ('Raiz posterior (sensitiva)', (350, 649), (10, TOP + c.height + 30)),
                           ('Gânglio sensitivo', (622, 654), (470, TOP + c.height + 30))]:
    tx, ty = P(*tgt)
    b = d.textbbox((lx, ly), txt, font=F)
    ax = min(max(tx, b[0] + 10), b[2] - 10); ay = b[3] + 4 if ty > b[3] else b[1] - 4
    d.line([(ax, ay), (tx, ty)], fill='black', width=4)
    d.ellipse([tx - 7, ty - 7, tx + 7, ty + 7], fill='black')
    d.rectangle([b[0] - 6, b[1] - 6, b[2] + 6, b[3] + 6], fill='white')
    d.text((lx, ly), txt, font=F, fill='black')
cv.save(sys.argv[2]); print(cv.size)
