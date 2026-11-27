"""IO do Kenhub no estilo pedido por Davi em 26/11 (F-20261126-CLAUDE-01) — PRÉVIA, ainda não aplicado em massa.

Davi: “as caixas que ficam o cloze poderiam ser mais clean, só um paralelepípedo azul com a escrita em preto dentro, centralizada,
como faz o anking”; “setas prontas, tipo as que tem no canvas […] mas ALTAMENTE vísivel”; “tem que mostrar caixa com o cloze
parcial. ele não deve vir como título. tem que vir já dentro da caixa, tipo “{{c1::recesso subfrênico}} da bolsa omental”, “da bolsa
omental” tem que já aparecer dentro da caixa azul e com espaço para o cloze antes, para eu já bater o olho e responder”.

Frente: caixa azul (#62B5F4, a cor da imagem que Davi mandou) com “______ da bolsa omental” em preto, centralizado; seta grossa
de ponta larga, com contorno escuro, da caixa até a estrutura. Verso: a mesma caixa com o nome completo (o núcleo em negrito).

    /usr/bin/python3 -m nebli.kenhub.estilo_azul <imagem original> "<nome completo>" "<contexto>" <saída> [--seta amarela|vermelha|azul]
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from nebli.kenhub import mascara

AZUL = (98, 181, 244)          # amostra da imagem de Davi (96,180,242)–(102,187,247)
TEXTO = (17, 17, 17)
SETAS = {"amarela": (255, 214, 0), "vermelha": (230, 35, 35), "azul": (30, 110, 230)}
LACUNA = "______"
S = 2  # supersampling


def _fonte(tam, negrito=False):
    for nome in (("/System/Library/Fonts/Supplemental/Arial Bold.ttf" if negrito else "/System/Library/Fonts/Supplemental/Arial.ttf"),
                 "/System/Library/Fonts/Helvetica.ttc"):
        try:
            return ImageFont.truetype(nome, tam)
        except OSError:
            continue
    return ImageFont.load_default()


def _seta_canva(d, ponta, cauda, cor, larg, cabeca):
    """Seta “pronta”: haste grossa de pontas arredondadas, cabeça triangular larga, contorno escuro e halo branco por fora."""
    px, py = ponta
    qx, qy = cauda
    ang = np.arctan2(py - qy, px - qx)
    base = (px - cabeca * np.cos(ang), py - cabeca * np.sin(ang))
    meia = cabeca * 0.62
    esq = (base[0] + meia * np.sin(ang), base[1] - meia * np.cos(ang))
    dir_ = (base[0] - meia * np.sin(ang), base[1] + meia * np.cos(ang))
    for c, extra in (((255, 255, 255), 10 * S), ((25, 25, 25), 5 * S), (cor, 0)):
        d.line([cauda, base], fill=c, width=larg + extra)
        r = (larg + extra) / 2
        d.ellipse((qx - r, qy - r, qx + r, qy + r), fill=c)
        k = extra * 0.9
        d.polygon([(px + k * np.cos(ang), py + k * np.sin(ang)),
                   (esq[0] + k * np.sin(ang) - k * 0.5 * np.cos(ang), esq[1] - k * np.cos(ang) - k * 0.5 * np.sin(ang)),
                   (dir_[0] - k * np.sin(ang) - k * 0.5 * np.cos(ang), dir_[1] + k * np.cos(ang) - k * 0.5 * np.sin(ang))], fill=c)


PREP = ("do", "da", "dos", "das", "de", "no", "na", "nos", "nas", "em", "para", "com", "sobre", "entre")


def dividir(nome):
    """Cloze parcial por padrão (Davi, 26/11): “Recesso superior da bolsa omental” → (“Recesso superior”, “da bolsa omental”).
    Divide na primeira preposição quando sobram ≥2 palavras antes e ≥2 depois; senão o nome inteiro é o cloze."""
    pal = " ".join(nome.split()).split(" ")
    for i, p in enumerate(pal):
        if i >= 2 and p.lower() in PREP and len(pal) - i >= 3:
            return " ".join(pal[:i]), " ".join(pal[i:])
    return " ".join(pal), ""


def _layout(d, nucleo, ctx, tam, largura_max):
    """Mesma disposição na frente e no verso: o espaço do cloze tem a largura do nome inteiro, então a caixa nunca muda de tamanho.
    Devolve (linhas, w, h); cada linha é [(texto, tipo)] com tipo ∈ {"c" cloze, "x" contexto}."""
    f, fb = _fonte(tam), _fonte(tam, True)
    esp = d.textlength(" ", font=f)
    toks = [(p, "c") for p in nucleo.split()] + [(p, "x") for p in ctx.split()]
    larg = lambda t, k: d.textlength(t, font=fb if k == "c" else f)
    linhas, atual, w_atual = [], [], 0
    for t, k in toks:
        w = larg(t, k)
        if atual and w_atual + esp + w > largura_max:
            linhas.append(atual)
            atual, w_atual = [], 0
        w_atual += (esp if atual else 0) + w
        atual.append((t, k))
    linhas.append(atual)
    wl = [sum(larg(t, k) for t, k in l) + esp * (len(l) - 1) for l in linhas]
    return linhas, max(wl), wl, esp, larg


def _caixa_v2(d, centro, nucleo, ctx, tam, lado, largura_max):
    linhas, wmax, wl, esp, larg = _layout(d, nucleo, ctx, tam, largura_max)
    f, fb = _fonte(tam), _fonte(tam, True)
    pad_x, pad_y, entre = 22 * S, 14 * S, int(tam * 0.18)
    alt_l = int(tam * 1.25)
    w = wmax + 2 * pad_x
    h = len(linhas) * alt_l + (len(linhas) - 1) * entre + 2 * pad_y
    x0, y0 = centro[0] - w / 2, centro[1] - h / 2
    d.rounded_rectangle((x0 + 3 * S, y0 + 4 * S, x0 + w + 3 * S, y0 + h + 4 * S), radius=6 * S, fill=(0, 0, 0, 70))
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=6 * S, fill=(*AZUL, 255), outline=(40, 110, 170, 255), width=2 * S)
    y = y0 + pad_y
    for l, wlin in zip(linhas, wl):
        x = x0 + (w - wlin) / 2
        for t, k in l:
            tw = larg(t, k)
            if k == "c" and lado == "frente":   # a lacuna: um traço do tamanho exato da palavra
                ybase = y + alt_l * 0.82
                d.line((x, ybase, x + tw, ybase), fill=TEXTO, width=max(2, int(tam * 0.07)))
            else:
                d.text((x, y), t, font=fb if k == "c" else f, fill=TEXTO)
            x += tw + esp
        y += alt_l + entre
    return w, h


def _medir(nucleo, ctx, tam, largura_max):
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    linhas, wmax, *_ = _layout(d0, nucleo, ctx, tam, largura_max)
    return (wmax + 44 * S) / S, (len(linhas) * int(tam * 1.25) + (len(linhas) - 1) * int(tam * 0.18) + 28 * S) / S


def ponta_aponta(m, ponta, cauda, raio=16, minimo=40):
    """A seta aponta de fato para a estrutura: a ponta fica a ≤ 8 px da máscara no sentido da seta e há massa de máscara
    (≥ `minimo` px) num raio de `raio` px da ponta, não só um ponto solto (estruturas finas que a seta erra ficam de fora)."""
    h, w = m.shape
    dx, dy = ponta[0] - cauda[0], ponta[1] - cauda[1]
    n = max(1e-6, (dx * dx + dy * dy) ** 0.5)
    dx, dy = dx / n, dy / n
    entra = False
    for t in range(0, 9):
        x, y = int(ponta[0] + dx * t), int(ponta[1] + dy * t)
        if 0 <= x < w and 0 <= y < h and m[y, x]:
            entra = True
            break
    if not entra:
        return False
    cx, cy = int(ponta[0] + dx * 8), int(ponta[1] + dy * 8)
    recorte = m[max(cy - raio, 0):cy + raio, max(cx - raio, 0):cx + raio]
    return int(recorte.sum()) >= minimo


def render(original, nome_completo, contexto=None, seta="amarela", ponta=None):
    """contexto None → divide sozinho (cloze parcial); "" → cloze no nome inteiro."""
    base = Image.open(original).convert("RGB")
    w, h = base.size
    regiao = mascara.regiao(str(original))
    if contexto is None:
        nucleo, contexto = dividir(nome_completo)
    elif contexto:
        nucleo = mascara.nucleo_de(nome_completo, contexto)
    else:
        nucleo = " ".join(nome_completo.split())
    ctx = " ".join(contexto.split())
    tam = max(24, int(w / 26)) * S
    largura_max = int(w * 0.62) * S
    bw, bh = _medir(nucleo, ctx, tam, largura_max)
    if ponta is None:
        ponta, cauda, _ = mascara.planejar_seta(regiao, (int(bw), int(bh)), comprimento=(200, 260, 160, 320))
    else:
        cauda = mascara.replanejar_mantendo_ponta(regiao, ponta, [(int(bw), int(bh))])
    if not ponta_aponta(regiao, ponta, cauda):
        raise ValueError("a seta não aponta para a estrutura")
    caixa = mascara._caixa_na_cauda(ponta, cauda, int(bw), int(bh))
    centro = ((caixa[0] + caixa[2]) / 2 * S, (caixa[1] + caixa[3]) / 2 * S)
    out = []
    for lado in ("frente", "verso"):
        im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        _seta_canva(d, (ponta[0] * S, ponta[1] * S), (cauda[0] * S, cauda[1] * S), SETAS[seta], larg=14 * S, cabeca=46 * S)
        _caixa_v2(d, centro, nucleo, ctx, tam, lado, largura_max)
        im = im.resize((w, h), Image.LANCZOS)
        comp = base.convert("RGBA")
        comp.alpha_composite(im)
        out.append(comp.convert("RGB"))
    return out


def render_sem_seta(original, nome_completo, contexto=None):
    """Para estruturas finas ou sem lugar para a seta (Davi, 26/11: “o verde do Kenhub é suficiente”): a mesma caixa azul, sem seta,
    num canto livre, longe do verde e da marca do Kenhub. Levanta ValueError se não houver lugar."""
    base = Image.open(original).convert("RGB")
    w, h = base.size
    regiao = mascara.regiao(str(original), margem=0)
    if regiao.sum() < 30:
        raise ValueError("sem marcação verde")
    if contexto is None:
        nucleo, contexto = dividir(nome_completo)
    elif contexto:
        nucleo = mascara.nucleo_de(nome_completo, contexto)
    else:
        nucleo = " ".join(nome_completo.split())
    ctx = " ".join(contexto.split())
    tam = max(24, int(w / 26)) * S
    bw, bh = _medir(nucleo, ctx, tam, int(w * 0.62) * S)
    liv = ~mascara.dilatar(regiao, 14)
    mx0, my0 = int(mascara.MARCA_KENHUB[0] * w), int(mascara.MARCA_KENHUB[1] * h)
    achou = None
    for fy in (0.02, 0.08, 0.5, 0.9):                       # topo primeiro, depois meio e base
        for fx in (0.5, 0.02, 0.98, 0.25, 0.75):
            x0 = int(min(max(fx * w - bw * fx, 8), w - bw - 8))
            y0 = int(min(max(fy * h - bh * fy, 8), h - bh - 8))
            x1, y1 = int(x0 + bw), int(y0 + bh)
            if x1 > mx0 and y1 > my0:
                continue
            if liv[y0:y1, x0:x1].all():
                achou = (x0, y0, x1, y1)
                break
        if achou:
            break
    if not achou:
        raise ValueError("sem canto livre para a caixa")
    centro = ((achou[0] + achou[2]) / 2 * S, (achou[1] + achou[3]) / 2 * S)
    out = []
    for lado in ("frente", "verso"):
        im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
        _caixa_v2(ImageDraw.Draw(im), centro, nucleo, ctx, tam, lado, int(w * 0.62) * S)
        comp = base.convert("RGBA")
        comp.alpha_composite(im.resize((w, h), Image.LANCZOS))
        out.append(comp.convert("RGB"))
    return out


def main(argv):
    seta = argv[argv.index("--seta") + 1] if "--seta" in argv else "amarela"
    original, nome, ctx, saida = argv[:4]
    f, v = render(original, nome, None if ctx == "auto" else ctx, seta)
    Path(saida).mkdir(parents=True, exist_ok=True)
    f.save(Path(saida) / f"frente-{seta}.jpg", quality=90)
    v.save(Path(saida) / f"verso-{seta}.jpg", quality=90)
    print(Path(saida) / f"frente-{seta}.jpg")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
