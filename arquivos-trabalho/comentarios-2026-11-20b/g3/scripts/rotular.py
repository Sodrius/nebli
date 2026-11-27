"""Recorte de figura real do Kenhub, apaga as linhas de chamada inglesas (mediana) e põe rótulos PT nos pontos das setas do Kenhub.
uso: rotular.py base saida X0 Y0 X1 Y1 LARG TOP BOT 'texto|tx|ty|lx|ly' ..."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
a = sys.argv
base = Image.open(a[1]).convert('RGB'); X0, Y0, X1, Y1, W, TOP, BOT = map(int, a[3:10])
base = base.crop((X0, Y0, X1, Y1))
for _ in range(2):
    med = base.filter(ImageFilter.MedianFilter(9)); pb = base.load(); pm = med.load()
    for x in range(base.width):
        for y in range(base.height):
            r, g, b = pb[x, y]
            if max(r, g, b) < 150 and max(r, g, b) - min(r, g, b) < 30:
                pb[x, y] = pm[x, y]
S = W / base.width
c = base.resize((W, round(base.height * S)), Image.LANCZOS)
cv = Image.new('RGB', (W, TOP + c.height + BOT), 'white'); cv.paste(c, (0, TOP))
d = ImageDraw.Draw(cv); F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 30)
H = c.height
items = []
for spec in a[10:]:
    t, tx, ty, lx, ly = spec.split('|')
    tx, ty = round((int(tx) - X0) * S), round((int(ty) - Y0) * S) + TOP
    ly = eval(ly, {'TOP': TOP, 'H': H})
    items.append((t, tx, ty, int(lx), ly))
for t, tx, ty, lx, ly in items:
    b = d.textbbox((lx, ly), t, font=F)
    ax = min(max(tx, b[0] + 10), b[2] - 10); ay = b[3] + 4 if ty > b[3] else b[1] - 4
    d.line([(ax, ay), (tx, ty)], fill='black', width=4); d.ellipse([tx - 7, ty - 7, tx + 7, ty + 7], fill='black')
for t, tx, ty, lx, ly in items:
    b = d.textbbox((lx, ly), t, font=F)
    d.rectangle([b[0] - 6, b[1] - 6, b[2] + 6, b[3] + 6], fill='white', outline='black', width=2); d.text((lx, ly), t, font=F, fill='black')
cv.save(a[2]); print(cv.size)
