"""Recortes das figuras das lâminas da aula 04 (só a figura, sem barra de título nem crédito), conferidos um a um."""
import pathlib, fitz
H = pathlib.Path(__file__).parent
CLIPS = {  # nome: (página, x0, y0, x1, y1) em pontos da lâmina 720 × 540
 "peristalse": (7, 200, 205, 680, 515), "composicao": (11, 0, 188, 330, 436), "origem": (11, 332, 180, 720, 420), "fascia-camadas": (12, 300, 108, 712, 402), "fascia-funcoes": (14, 420, 115, 665, 430),
 "envoltorios": (16, 0, 84, 720, 470), "compartimentos": (18, 40, 25, 720, 475), "retinaculos": (19, 402, 195, 715, 540), "tendao": (21, 470, 80, 712, 320),
 "bainhas": (22, 385, 182, 716, 476), "aponeuroses": (23, 30, 150, 705, 511), "padroes": (26, 310, 110, 640, 515), "peniforme": (27, 445, 160, 705, 320),
 "ventres": (29, 0, 200, 715, 540), "insercoes": (31, 40, 190, 655, 540), "intrinseca": (36, 100, 80, 720, 540), "biarticular": (39, 55, 188, 690, 540),
 "alavanca-classes": (44, 20, 215, 680, 495), "alavanca-1": (45, 30, 125, 690, 445), "alavanca-2": (46, 70, 115, 655, 535), "alavanca-3": (47, 15, 115, 640, 540),
 "unidade-motora": (48, 10, 168, 372, 500), "contracoes": (52, 15, 145, 240, 510), "hipertrofia": (54, 45, 123, 380, 365), "funcional": (56, 360, 150, 708, 395),
 "pares": (57, 45, 40, 665, 500),
}
TAPAR = {"origem": [(255, 372, 505, 420)], "composicao": [(275, 385, 330, 425)], "aponeuroses": [(30, 150, 190, 285)]}
if __name__ == "__main__":
    doc = fitz.open(H / "fontes/slides.pdf"); (H / "img").mkdir(exist_ok=True)
    for nome, (p, *r) in CLIPS.items():
        for t in TAPAR.get(nome, []):
            doc[p - 1].draw_rect(fitz.Rect(*t), color=(1, 1, 1), fill=(1, 1, 1))
        if nome == "origem":  # o rótulo da inserção distal vem cortado na própria lâmina (coberto por outra figura): reescrito inteiro
            doc[p - 1].insert_text((350, 392), "Inserção distal", fontsize=13); doc[p - 1].insert_text((350, 408), "(ponto móvel)", fontsize=13)
        pix = doc[p - 1].get_pixmap(matrix=fitz.Matrix(2.2, 2.2), clip=fitz.Rect(*r))
        pix.save(H / "img" / f"nebli-uc02-an04-{nome}.png")
    # painel das três classes: os esquemas força (F), carga (C) e eixo (E) das lâminas 45, 46 e 47, lado a lado
    from PIL import Image
    import io
    doc = fitz.open(H / "fontes/slides.pdf"); partes = []
    for p, r in ((45, (476, 206, 607, 300)), (46, (466, 178, 628, 256)), (47, (470, 178, 620, 262))):
        partes.append(Image.open(io.BytesIO(doc[p - 1].get_pixmap(matrix=fitz.Matrix(3, 3), clip=fitz.Rect(*r)).tobytes("png"))).convert("RGB"))
    h = max(i.height for i in partes); w = sum(i.width for i in partes) + 80
    painel = Image.new("RGB", (w, h + 40), "white"); xx = 20
    for i in partes:
        painel.paste(i, (xx, 20 + (h - i.height) // 2)); xx += i.width + 20
    painel.save(H / "img" / "nebli-uc02-an04-classes.png")
