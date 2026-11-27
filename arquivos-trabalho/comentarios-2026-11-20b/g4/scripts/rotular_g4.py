"""G4 (20/11b): recorte de figura real do Kenhub, apaga as linhas de chamada e os pontos ingleses
por máscara (pixel mais escuro ou mais cinza que a mediana local) + preenchimento por difusão, e põe
rótulos PT nos pontos das setas do Kenhub.
uso: rotular_g4.py base saida X0 Y0 X1 Y1 LARG TOP BOT 'texto|tx|ty|lx|ly' ..."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, sys
a = sys.argv
base = Image.open(a[1]).convert('RGB'); X0, Y0, X1, Y1, W, TOP, BOT = map(int, a[3:10])
base = base.crop((X0, Y0, X1, Y1))
arr = np.asarray(base).astype(float)
med = np.asarray(base.filter(ImageFilter.MedianFilter(11))).astype(float)
lum = arr.mean(2); mlum = med.mean(2)
sat = arr.max(2) - arr.min(2); msat = med.max(2) - med.min(2)
import os
mask = (lum < 120) & (sat < 45)
if os.environ.get('SEM_MASCARA'):
    mask[:] = False
# dilatar 2 px
m = Image.fromarray((mask * 255).astype('uint8')).filter(ImageFilter.MaxFilter(7))
mask = np.asarray(m) > 0
out = arr.copy(); known = ~mask
out[mask] = 0
for _ in range(400):
    if known.all():
        break
    s = np.zeros_like(out); n = np.zeros(mask.shape)
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx == dy == 0:
                continue
            ks = np.roll(np.roll(known, dx, 0), dy, 1)
            vs = np.roll(np.roll(out, dx, 0), dy, 1)
            s += vs * ks[..., None]; n += ks
    fill = (~known) & (n >= 3)
    out[fill] = s[fill] / n[fill][:, None]
    known = known | fill
base = Image.fromarray(out.clip(0, 255).astype('uint8'))
bl = np.asarray(base.filter(ImageFilter.GaussianBlur(3))).astype(float)
mk = np.asarray(Image.fromarray((mask * 255).astype('uint8')).filter(ImageFilter.MaxFilter(3))) > 0
o2 = np.asarray(base).astype(float); o2[mk] = bl[mk]
base = Image.fromarray(o2.clip(0, 255).astype('uint8'))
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
cv.save(a[2]); print(cv.size, int(mask.sum()))
