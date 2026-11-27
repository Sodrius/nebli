"""Figura do organizador de meninges: inset real do Kenhub (atlas 2938) com rótulos PT nos pontos das setas do próprio Kenhub."""
from PIL import Image, ImageDraw, ImageFont
import sys
base = Image.open(sys.argv[1]).convert('RGB')
inset = base.crop((370, 540, 1040, 1200))
S = 720 / inset.width
inset = inset.resize((720, round(inset.height * S)), Image.LANCZOS)
TOP, BOT = 150, 215
W, H = 720, TOP + inset.height + BOT
cv = Image.new('RGB', (W, H), 'white'); cv.paste(inset, (0, TOP))
d = ImageDraw.Draw(cv)
F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 27)
def P(x, y):  # ponto do recorte -> canvas
    return (round(x * S), round(y * S) + TOP)
labels = [
    ('Espaço extradural (virtual)', (8, 8), (110, 199)),
    ('Espaço subdural', (480, 8), (476, 291)),
    ('Dura: lâmina periosteal', (175, 74), (447, 103)),
    ('Dura: lâmina meníngea', (8, TOP + inset.height + 14), (200, 354)),
    ('Pia-máter', (420, TOP + inset.height + 14), (442, 383)),
    ('Aracnoide', (215, TOP + inset.height + 78), (300, 353)),
    ('Espaço subpial', (385, TOP + inset.height + 78), (378, 425)),
    ('Espaço subaracnóideo', (425, TOP + inset.height + 142), (640, 365)),
]
for txt, (lx, ly), tgt in labels:
    tx, ty = P(*tgt)
    b = d.textbbox((lx, ly), txt, font=F)
    ax = min(max(tx, b[0] + 10), b[2] - 10)
    ay = b[3] + 4 if ty > b[3] else b[1] - 4
    d.line([(ax, ay), (tx, ty)], fill='black', width=3)
    d.ellipse([tx - 6, ty - 6, tx + 6, ty + 6], fill='black')
for txt, (lx, ly), tgt in labels:
    b = d.textbbox((lx, ly), txt, font=F)
    d.rectangle([b[0] - 4, b[1] - 4, b[2] + 4, b[3] + 4], fill='white')
    d.text((lx, ly), txt, font=F, fill='black')
cv.save(sys.argv[2]); print(cv.size)
