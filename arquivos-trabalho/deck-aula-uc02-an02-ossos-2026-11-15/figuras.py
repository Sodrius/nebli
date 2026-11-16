"""Recortes das figuras das lâminas da aula 02 (só a figura, sem barra de título, estrela de animação nem crédito), conferidos um a um."""
import pathlib, fitz
H = pathlib.Path(__file__).parent
CLIPS = {  # nome: (página, x0, y0, x1, y1) em pontos da lâmina 720 × 540, medidos pela posição da imagem no PDF
 "ossif-intramembranosa": (12, 8, 90, 712, 497), "ossif-endocondral": (13, 5, 70, 720, 540), "craniofacial": (14, 380, 95, 705, 405),
 "feto": (15, 72, 0, 648, 452), "osteon": (20, 5, 5, 715, 535), "superficies": (22, 0, 120, 720, 470), "aposicional": (25, 10, 80, 712, 338),
 "idade-ossea": (29, 20, 75, 715, 540), "diploe": (32, 0, 84, 720, 540), "sesamoides": (36, 30, 78, 720, 525), "seios": (38, 65, 93, 689, 388),
 "acessorios": (41, 7, 147, 400, 513), "sutural": (42, 165, 165, 575, 480), "nutricio": (44, 236, 118, 548, 506), "vascularizacao": (47, 25, 75, 705, 528),
 "tendao-ligamento": (49, 30, 244, 340, 512), "cingulos": (55, 15, 93, 668, 490),
}
TAPAR = {"ossif-intramembranosa": [(655, 470, 705, 515)], "ossif-endocondral": [(10, 485, 60, 530)], "diploe": [(36, 482, 82, 525)],
         "superficies": [(655, 74, 700, 119), (475, 378, 720, 530), (606, 302, 664, 386)], "acessorios": [(290, 483, 430, 512)], "vascularizacao": [(485, 130, 720, 170)],
         "tendao-ligamento": [(7, 485, 52, 528)], "nutricio": [(513, 290, 720, 540)]}
if __name__ == "__main__":
    doc = fitz.open(H / "fontes/slides.pdf"); (H / "img").mkdir(exist_ok=True)
    for nome, (p, *r) in CLIPS.items():
        for t in TAPAR.get(nome, []):
            doc[p - 1].draw_rect(fitz.Rect(*t), color=(1, 1, 1), fill=(1, 1, 1))
        pix = doc[p - 1].get_pixmap(matrix=fitz.Matrix(2.2, 2.2), clip=fitz.Rect(*r))
        pix.save(H / "img" / f"nebli-uc02-an02-{nome}.png")
