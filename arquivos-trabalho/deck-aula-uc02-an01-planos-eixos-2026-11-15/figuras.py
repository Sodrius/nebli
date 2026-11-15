"""Recortes das figuras das lâminas (só a figura, sem a barra de título), conferidos um a um antes de entrar no spec."""
import pathlib, fitz
H = pathlib.Path(__file__).parent
CLIPS = {  # nome: (página, x0, y0, x1, y1) em pontos da lâmina 720 × 540
 "biotipo-altura": (25, 108, 66, 632, 436), "biotipo-composicao": (26, 65, 138, 685, 408), "principios": (27, 20, 82, 712, 365),
 "estratimeria": (28, 110, 170, 680, 440), "delimitacao": (29, 40, 150, 700, 475), "planos-seccao": (31, 40, 134, 715, 538),
 "cortes": (34, 20, 114, 300, 530), "eixos": (37, 5, 90, 715, 510),
 "camadas-perna": (39, 0, 80, 416, 540), "medio": (42, 0, 74, 720, 540), "lateralidade": (44, 3, 130, 718, 538),
 "partes-corpo": (47, 10, 68, 425, 525), "cavidades": (48, 25, 72, 400, 516), "intermediarias": (30, 188, 116, 514, 414),
 "serie-lateral-medial": (40, 0, 84, 720, 540), "encefalo": (46, 5, 5, 715, 535),
 "pelve-sexo": (22, 96, 226, 661, 452), "diafragma": (58, 30, 80, 715, 535),
}
TAPAR = {"partes-corpo": [(402, 60, 720, 398)], "biotipo-altura": [(38, 74, 276, 98), (0, 428, 720, 540)]}  # lista de regiões ao lado da figura: sai, para não entrar cortada
if __name__ == "__main__":
    doc = fitz.open(H / "fontes/slides.pdf"); (H / "img").mkdir(exist_ok=True)
    for nome, (p, *r) in CLIPS.items():
        for t in TAPAR.get(nome, []):
            doc[p - 1].draw_rect(fitz.Rect(*t), color=(1, 1, 1), fill=(1, 1, 1))
        pix = doc[p - 1].get_pixmap(matrix=fitz.Matrix(2.2, 2.2), clip=fitz.Rect(*r))
        pix.save(H / "img" / f"nebli-uc02-an01-{nome}.png"); print(nome, pix.width, pix.height)
