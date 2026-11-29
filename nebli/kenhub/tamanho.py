"""Gate de tamanho das figuras do Kenhub (rodada 27/11, item 1 — Davi: “AUMENTAR IMAGEM […] USO AUMENTO EM 60% NO ANKI […] COLOCA GATE”).

Dois testes, um sobre a figura e outro sobre o CSS do modelo:

1. FIGURA: o conteúdo (pixels não brancos, sem contar o selo “KEN HUB” e o crédito) ocupa ≥ 85% da altura E da largura do arquivo.
   Figura quadrada de 1000×1000 com a estrutura em 45% da altura reprova; a recortada (`recorte.py`) aprova.
2. CSS: simula o cartão com zoom de 160% (notebook 1440×900 → janela de 900×562,5 px CSS) e no celular 390×844 (zoom 100%):
   a) o teto de altura da figura (`max-height`, resolvido com `calc`/`min`/`vh`/`px`/`em` e com a cascata, `!important` e @media) deve
      ser ≥ 65% da altura da janela;
   b) a reserva vertical (janela − teto) deve caber o comentário (2 linhas no notebook, 4 no celular, com padding e margens), senão a
      página rola ao virar o card.
   O erro do CSS antigo: reservava px fixos (200–215) que, com zoom de 160%, valem 1,6× mais da janela (teto de 61–64%).

    from nebli.kenhub import tamanho
    problemas = tamanho.verificar(imagens=[...], css=..., modelo="referencia")   # lista vazia = aprovado
    /usr/bin/python3 -m nebli.kenhub.tamanho css-proposto.css referencia [figura.jpg ...]
"""
from __future__ import annotations

import re
import sys

import numpy as np
from PIL import Image

from nebli.kenhub import recorte

OCUPACAO_MIN = 0.85
ALTURA_MIN = 0.65
EM_PX = 20.0                                  # fonte-base do cartão do Anki
JANELAS = {"notebook-60": (1440 / 0.6, 900 / 0.6, 0.6), "celular": (390.0, 844.0, 1.0)}   # 28/11: Davi usa zoom de 60%, não 160%

# Por modelo: caminho do elemento da figura em cada estado (do mais externo ao img), e do comentário.
MODELOS = {
    "referencia": {
        "figura": {"sem-comentario": [("div", "", {"ref-wrap"}), ("img", "", set())],
                   "com-comentario": [("div", "", {"ref-wrap"}), ("img", "", set())]},
        "comentario": [("div", "", {"ref-wrap"}), ("div", "", {"kh-com"})],
        "extra_px": 0,
    },
    "io": {
        "figura": {"com-comentario": [("div", "kh-card", {"com"}), ("div", "kh-wrap", set()), ("div", "kh-img", set()), ("img", "", set())],
                   "com-comentario-e-topo": [("div", "kh-card", {"com"}), ("div", "kh-topo", set()), ("div", "kh-wrap", set()), ("div", "kh-img", set()), ("img", "", set())],
                   "sem-comentario": [("div", "kh-card", set()), ("div", "kh-wrap", set()), ("div", "kh-img", set()), ("img", "", set())]},
        "comentario": [("div", "kh-card", {"com"}), ("div", "kh-extra", set())],
        "extra_px": 0,
        "topo_px": {"com-comentario-e-topo": 64},
    },
    "ioe": {
        "figura": {"com-comentario": [("div", "io-wrapper", set()), ("div", "io-original", set()), ("img", "", set())]},
        "comentario": [("div", "io-extra-wrapper", set()), ("div", "io-extra", set()), ("div", "", {"io-extra-entry"})],
        "extra_px": 40,                       # botão “Toggle Masks” + margens do bloco de extras
    },
}


# ───────────── mini avaliador de CSS (o suficiente para estes modelos) ─────────────
def _sem_comentarios(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def _blocos(css, vw, mobile):
    """[(seletor, {prop: (valor, importante)}, ordem)] já filtrado por @media."""
    css = _sem_comentarios(css)
    out, i, ordem = [], 0, 0

    def ler(texto):
        nonlocal ordem
        j = 0
        while True:
            a = texto.find("{", j)
            if a < 0:
                return
            sel = texto[j:a].strip()
            if sel.startswith("@media"):
                prof, b = 1, a + 1
                while prof and b < len(texto):
                    prof += (texto[b] == "{") - (texto[b] == "}")
                    b += 1
                if _media_ok(sel, vw):
                    ler(texto[a + 1:b - 1])
                j = b
                continue
            b = texto.find("}", a)
            decl = {}
            for d in texto[a + 1:b].split(";"):
                if ":" in d:
                    k, v = d.split(":", 1)
                    v = v.strip()
                    imp = bool(re.search(r"!\s*important", v))
                    decl[k.strip().lower()] = (re.sub(r"\s*!\s*important", "", v).strip(), imp)
            for s in sel.split(","):
                out.append((" ".join(s.split()), decl, ordem))
                ordem += 1
            j = b + 1

    ler(css)
    return out


def _media_ok(sel, vw):
    ok = True
    for tipo, n in re.findall(r"\((max|min)-width:\s*([\d.]+)px\)", sel):
        ok &= (vw <= float(n)) if tipo == "max" else (vw >= float(n))
    return ok


def _compostos(sel):
    partes = [p for p in re.split(r"\s*[+>~]\s*|\s+", sel.strip()) if p]
    res = []
    for p in partes:
        tag = re.match(r"^[a-zA-Z][\w-]*", p)
        res.append((tag.group(0) if tag else "", re.findall(r"#([\w-]+)", p)[0] if "#" in p else "", set(re.findall(r"\.([\w-]+)", p))))
    return res


def _casa(sel, caminho, extras_classes):
    """O seletor casa com o último elemento do caminho (ancestrais em subsequência; '+' tratado como descendente)."""
    comp = _compostos(sel)
    if not comp:
        return None
    raiz = {"card", "mobile", "nightMode", "night_mode"}

    def ok(c, el):
        tag, idd, cls = c
        return (not tag or tag == el[0]) and (not idd or idd == el[1]) and cls <= (el[2] | extras_classes)
    if not ok(comp[-1], caminho[-1]):
        return None
    k = len(comp) - 2
    for el in reversed(caminho[:-1]):
        if k < 0:
            break
        if ok(comp[k], el):
            k -= 1
    # seletores de raiz (.card, .mobile) sempre casam; o resto precisa ter sido consumido
    while k >= 0 and (comp[k][2] & raiz) and not comp[k][1] and not comp[k][0]:
        k -= 1
    if k >= 0:
        return None
    return (sum(1 for c in comp if c[1]), sum(len(c[2]) for c in comp), sum(1 for c in comp if c[0]))


def _propriedade(blocos, caminho, prop, mobile=False):
    melhor = None
    extras = {"mobile"} if mobile else set()
    for sel, decl, ordem in blocos:
        if prop not in decl:
            continue
        esp = _casa(sel, caminho, extras)
        if esp is None:
            continue
        val, imp = decl[prop]
        chave = (imp, esp, ordem)
        if melhor is None or chave > melhor[0]:
            melhor = (chave, val)
    return melhor[1] if melhor else None


def _calc(expr, vh, vw, em=EM_PX):
    """Resolve calc()/min()/max()/vh/vw/px/em/rem/% em px CSS. % de altura = vh (aproximação para max-height)."""
    e = expr.strip()
    e = re.sub(r"(\d*\.?\d+)vh", lambda m: str(float(m.group(1)) * vh / 100), e)
    e = re.sub(r"(\d*\.?\d+)vw", lambda m: str(float(m.group(1)) * vw / 100), e)
    e = re.sub(r"(\d*\.?\d+)rem", lambda m: str(float(m.group(1)) * 16), e)
    e = re.sub(r"(\d*\.?\d+)em", lambda m: str(float(m.group(1)) * em), e)
    e = re.sub(r"(\d*\.?\d+)px", lambda m: m.group(1), e)
    e = re.sub(r"(\d*\.?\d+)%", lambda m: str(float(m.group(1)) * vh / 100), e)
    e = e.replace("calc(", "(")
    e = re.sub(r"\bmin\(", "_min(", e)
    e = re.sub(r"\bmax\(", "_max(", e)
    if not re.fullmatch(r"[\d\s.+\-*/(),_minax]*", e):
        raise ValueError(f"expressão não suportada: {expr}")
    return float(eval(e, {"__builtins__": {}}, {"_min": min, "_max": max}))  # noqa: S307 — só números e min/max


def teto_altura(css, modelo, estado, janela):
    """(teto de altura da figura em px CSS ou None, altura da janela em px CSS)."""
    vw, vh, _ = JANELAS[janela]
    mobile = janela == "celular"
    blocos = _blocos(css, vw, mobile)
    caminho = MODELOS[modelo]["figura"][estado]
    v = altura_explicita(css, modelo, estado, janela) or _propriedade(blocos, caminho, "max-height", mobile)
    if v is None or v.strip() in ("none", "100%"):
        return None, vh
    return _calc(v, vh, vw), vh


def altura_explicita(css, modelo, estado, janela):
    """`height` da figura em vh/calc (não auto). Sem ela a figura aparece no tamanho do arquivo × zoom: com zoom de 60% uma figura
    recortada (menos pixels) aparece menor que as outras — Davi, 28/11 (1794688530885): “imagens várias ficaram com tamanho em desacordo /
    lembra que uso 60% de aumento”."""
    vw, vh, _ = JANELAS[janela]
    mobile = janela == "celular"
    h = _propriedade(_blocos(css, vw, mobile), MODELOS[modelo]["figura"][estado], "height", mobile)
    return h if h and "vh" in h else None


def _px(v, vh, vw, em):
    return 0.0 if v is None else _calc(v.split()[0], vh, vw, em)


def altura_comentario(css, modelo, janela):
    """Altura que o comentário ocupa (2 linhas no notebook, 4 no celular) com padding e margens, em px CSS."""
    vw, vh, _ = JANELAS[janela]
    mobile = janela == "celular"
    blocos = _blocos(css, vw, mobile)
    caminho = MODELOS[modelo]["comentario"]
    fs = _propriedade(blocos, caminho, "font-size", mobile)
    fonte = _calc(fs, vh, vw, EM_PX) if fs else EM_PX * (0.9 if modelo == "ioe" else 1)
    lh = _propriedade(blocos, caminho, "line-height", mobile)
    lh = float(lh) if lh and re.fullmatch(r"[\d.]+", lh.strip()) else 1.3
    pad = _propriedade(blocos, caminho, "padding", mobile)
    padv = 0.0
    if pad:
        n = [_px(x, vh, vw, fonte) for x in pad.split()]
        padv = (n[0] + (n[2] if len(n) > 2 else n[0])) if n else 0.0
    mar = _propriedade(blocos, caminho, "margin", mobile)
    marv = 0.0
    if mar:
        n = [_px(x, vh, vw, fonte) if x not in ("auto",) else 0.0 for x in mar.split()]
        marv = n[0] if n else 0.0
    linhas = 2 if janela == "notebook-60" else 4
    return linhas * fonte * lh + padv + marv + 8 + MODELOS[modelo]["extra_px"]   # 8 = padding do cartão


# ───────────── verificação ─────────────
def verificar_imagem(imagem) -> list[str]:
    im = imagem if isinstance(imagem, Image.Image) else Image.open(imagem)
    rgb = np.asarray(im.convert("RGB"))
    larg, alt = recorte.ocupacao(rgb)
    prob = []
    if alt < OCUPACAO_MIN:
        prob.append(f"conteúdo ocupa só {alt:.0%} da altura da figura (mínimo {OCUPACAO_MIN:.0%}): recortar a margem branca")
    if larg < OCUPACAO_MIN:
        prob.append(f"conteúdo ocupa só {larg:.0%} da largura da figura (mínimo {OCUPACAO_MIN:.0%}): recortar a margem branca")
    return prob


def verificar_css(css: str, modelo: str) -> list[str]:
    prob = []
    for janela in JANELAS:
        com_com = altura_comentario(css, modelo, janela)
        for estado in MODELOS[modelo]["figura"]:
            teto, vh = teto_altura(css, modelo, estado, janela)
            if teto is None:
                prob.append(f"{janela}/{estado}: figura sem teto de altura (max-height): uma figura alta passa da janela e a página rola")
                continue
            if janela != "celular" and not altura_explicita(css, modelo, estado, janela):
                prob.append(f"{janela}/{estado}: figura sem altura explícita (height em vh): com zoom de 60% ela aparece no tamanho do "
                            "arquivo × 0,6 e as recortadas ficam menores que as outras")
            frac = teto / vh
            topo = MODELOS[modelo].get("topo_px", {}).get(estado, 0)
            if frac < ALTURA_MIN:
                prob.append(f"{janela}/{estado}: teto da figura {teto:.0f}px de {vh:.0f}px de janela = {frac:.0%} (mínimo {ALTURA_MIN:.0%}); "
                            f"a reserva de {vh - teto:.0f}px não sobra para a figura")
            if teto + com_com + topo > vh + 1 and estado != "sem-comentario":
                prob.append(f"{janela}/{estado}: figura {teto:.0f}px + comentário {com_com:.0f}px + topo {topo}px passam da janela de {vh:.0f}px: a página rola")
    return prob


def verificar(imagens=(), css: str | None = None, modelo: str | None = None) -> list[str]:
    prob = []
    for i, im in enumerate(imagens):
        for p in verificar_imagem(im):
            prob.append(f"imagem {getattr(im, 'filename', None) or i}: {p}")
    if css is not None:
        prob += verificar_css(css, modelo)
    return prob


MODELOS_VIVOS = {"NEBLI Kenhub Referência v1": "referencia", "NEBLI Kenhub IO v1": "io",
                 "NEBLI Image Occlusion Enhanced+ independente - v2": "ioe"}


def verificar_vivo(call) -> list[str]:
    """Os três modelos no Anki de Davi (qualquer ferramenta que reescreva o CSS é pega aqui)."""
    nomes = set(call("modelNames"))
    return [f"{m}: {p}" for m, g in MODELOS_VIVOS.items() if m in nomes for p in verificar_css(call("modelStyling", modelName=m)["css"], g)]


def main(argv):
    css, modelo, *figs = argv
    prob = verificar(figs, open(css).read(), modelo)
    print("\n".join(prob) or "aprovado")
    return 1 if prob else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
