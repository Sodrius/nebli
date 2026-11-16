"""Recortes das figuras das lâminas da aula 03 (só a figura, sem barra de título nem crédito), conferidos um a um."""
import pathlib, fitz
H = pathlib.Path(__file__).parent
CLIPS = {  # nome: (página, x0, y0, x1, y1) em pontos da lâmina 720 × 540
 "fibrosas": (9, 335, 100, 720, 535), "escamosa": (12, 410, 150, 715, 535), "esquindilese": (14, 455, 70, 640, 310), "fontanelas": (15, 15, 140, 415, 535),
 "sindesmose": (18, 213, 170, 512, 520), "gonfose": (19, 62, 90, 298, 525), "sincondrose": (21, 0, 165, 720, 505), "sinfise": (23, 20, 195, 700, 540),
 "vertebra": (25, 15, 85, 455, 470), "avascular": (26, 360, 128, 695, 495), "tipos-icones": (30, 0, 345, 720, 540), "sinovial-partes": (31, 0, 150, 720, 500),
 "cart-avascular": (35, 20, 123, 402, 486), "ligamentos": (37, 5, 254, 460, 498), "discos": (38, 0, 128, 720, 540), "meniscos": (39, 5, 140, 715, 535),
 "labio": (40, 0, 143, 720, 540), "bolsas": (41, 85, 205, 500, 500), "trocoidea": (44, 5, 285, 380, 520), "radioulnar": (45, 405, 165, 720, 540),
 "polegar": (49, 60, 70, 590, 520), "esferoidea": (50, 30, 235, 665, 525),
}
TAPAR = {"radioulnar": [(405, 165, 442, 240)], "sincondrose": [(480, 468, 720, 540)], "sindesmose": [(452, 296, 512, 450)], "fibrosas": [(660, 238, 720, 252)], "labio": [(0, 143, 375, 160), (622, 307, 662, 320), (200, 319, 229, 331)], "gonfose": [(62, 220, 92, 242)], "sinfise": [(20, 195, 400, 214)], "vertebra": [(400, 178, 455, 202)], "trocoidea": [(215, 316, 384, 328)]}
if __name__ == "__main__":
    doc = fitz.open(H / "fontes/slides.pdf"); (H / "img").mkdir(exist_ok=True)
    for nome, (p, *r) in CLIPS.items():
        for t in TAPAR.get(nome, []):
            doc[p - 1].draw_rect(fitz.Rect(*t), color=(1, 1, 1), fill=(1, 1, 1))
        pix = doc[p - 1].get_pixmap(matrix=fitz.Matrix(2.2, 2.2), clip=fitz.Rect(*r))
        pix.save(H / "img" / f"nebli-uc02-an03-{nome}.png")
