"""Recortes das figuras das lâminas da aula 06 (só a figura, sem barra de título nem crédito), conferidos um a um."""
import pathlib, fitz
H = pathlib.Path(__file__).parent
CLIPS = {  # nome: (página, x0, y0, x1, y1) em pontos da lâmina 720 × 540
 "trajeto": (3, 0, 60, 720, 540), "arco": (8, 50, 80, 705, 530), "toracicos": (14, 355, 88, 705, 520), "trigono": (20, 15, 207, 720, 540),
 "veias-mi": (22, 50, 80, 650, 498), "safenas": (24, 400, 70, 712, 540), "porta": (30, 395, 112, 720, 535), "azigo": (36, 322, 72, 715, 532),
 "superficial-tronco": (37, 440, 75, 690, 530), "aorta-abdominal": (17, 322, 105, 720, 540), "veias-abdominais": (28, 48, 75, 668, 530), "veias-ms": (42, 12, 86, 720, 540),
}
TAPAR = {"trajeto": [(0, 60, 70, 92), (380, 60, 720, 68)], "safenas": [(400, 316, 502, 343), (400, 110, 418, 130)]}
if __name__ == "__main__":
    doc = fitz.open(H / "fontes/slides.pdf"); (H / "img").mkdir(exist_ok=True)
    for nome, (p, *r) in CLIPS.items():
        for t in TAPAR.get(nome, []):
            doc[p - 1].draw_rect(fitz.Rect(*t), color=(1, 1, 1), fill=(1, 1, 1))
        pix = doc[p - 1].get_pixmap(matrix=fitz.Matrix(2.2, 2.2), clip=fitz.Rect(*r))
        pix.save(H / "img" / f"nebli-uc02-an06-{nome}.png")

# recorte da figura da aula 05 (lâmina 18) sem o rótulo clínico, para o card dos três sistemas de veias
from PIL import Image as _I
from pathlib import Path as _P
_im = _I.open(_P(__file__).resolve().parent.parent / "deck-aula-uc02-an05-circulatorio-linfatico-1-2026-11-16" / "img" / "nebli-uc02-an05-perfurantes.png").crop((0, 0, 533, 312))
from PIL import ImageDraw as _D, ImageFont as _F
_c = _I.new('RGB', (398, 342), 'white'); _c.paste(_im.crop((0, 0, 398, 312)), (0, 0)); _im = _c
_d = _D.Draw(_im); _f = _F.truetype("/System/Library/Fonts/Helvetica.ttc", 14)
_d.line([(16, 300), (16, 320)], fill=(40, 40, 40), width=1); _d.text((6, 322), "Deep vein", fill=(70, 70, 70), font=_f)
_im.save(_P(__file__).resolve().parent / "img" / "nebli-uc02-an06-sistemas-veias.png")
