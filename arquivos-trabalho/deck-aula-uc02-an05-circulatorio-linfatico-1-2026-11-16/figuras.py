"""Recortes das figuras das lâminas da aula 05 (só a figura, sem barra de título nem crédito), conferidos um a um."""
import pathlib, fitz
H = pathlib.Path(__file__).parent
CLIPS = {  # nome: (página, x0, y0, x1, y1) em pontos da lâmina 720 × 540
 "tunicas": (8, 20, 0, 715, 530), "microcirculacao": (14, 0, 95, 705, 292), "bomba-muscular": (17, 85, 196, 720, 470), "perfurantes": (18, 448, 150, 690, 445),
 "mediastino": (23, 0, 95, 720, 515), "faces": (25, 0, 125, 705, 520), "faces-pulmonares": (25, 268, 125, 705, 520), "pericardio-seroso": (30, 380, 112, 720, 345), "camadas": (32, 60, 110, 700, 450),
 "externa": (33, 0, 70, 720, 505), "ventriculo": (36, 15, 125, 345, 460), "valva-mecanismo": (38, 78, 75, 720, 352), "valvas-superior": (42, 0, 20, 720, 535),
 "esqueleto": (44, 30, 85, 368, 430), "circulacao-linfatica": (48, 0, 60, 720, 540), "troncos": (56, 245, 95, 720, 540),
 "capilares": (11, 0, 250, 720, 535), "pectineos": (35, 20, 142, 330, 378),
}
TAPAR = {"faces-pulmonares": [(268, 246, 331, 318), (268, 340, 313, 374), (268, 222, 286, 246), (268, 318, 284, 340)], "circulacao-linfatica": [(188, 480, 233, 492)], "esqueleto": [(30, 85, 122, 215)]}
if __name__ == "__main__":
    doc = fitz.open(H / "fontes/slides.pdf"); (H / "img").mkdir(exist_ok=True)
    for nome, (p, *r) in CLIPS.items():
        for t in TAPAR.get(nome, []):
            doc[p - 1].draw_rect(fitz.Rect(*t), color=(1, 1, 1), fill=(1, 1, 1))
        pix = doc[p - 1].get_pixmap(matrix=fitz.Matrix(2.2, 2.2), clip=fitz.Rect(*r))
        pix.save(H / "img" / f"nebli-uc02-an05-{nome}.png")
