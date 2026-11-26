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


def _caixa(d, centro_caixa, partes, tam, largura_caixa=None):
    """partes: [(texto, negrito)]; caixa azul limpa, texto preto centralizado; mesma largura na frente e no verso."""
    f, fb = _fonte(tam), _fonte(tam, True)
    larguras = [d.textlength(t, font=fb if b else f) for t, b in partes]
    w = max(largura_caixa or 0, sum(larguras) + 2 * 22 * S)
    h = int(tam * 1.25) + 2 * 14 * S
    x0, y0 = centro_caixa[0] - w / 2, centro_caixa[1] - h / 2
    d.rounded_rectangle((x0 + 3 * S, y0 + 4 * S, x0 + w + 3 * S, y0 + h + 4 * S), radius=6 * S, fill=(0, 0, 0, 70))  # sombra leve
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=6 * S, fill=(*AZUL, 255), outline=(40, 110, 170, 255), width=2 * S)
    x = x0 + (w - sum(larguras)) / 2
    for (t, b), lw in zip(partes, larguras):
        d.text((x, y0 + 14 * S), t, font=fb if b else f, fill=TEXTO)
        x += lw
    return w, h


def render(original, nome_completo, contexto, seta="amarela", ponta=None):
    base = Image.open(original).convert("RGB")
    w, h = base.size
    regiao = mascara.regiao(str(original))
    nucleo = mascara.nucleo_de(nome_completo, contexto) if contexto else nome_completo
    ctx = (" " + " ".join(contexto.split())) if contexto else ""
    tam = max(24, int(w / 26)) * S
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    bw = max(d0.textlength(LACUNA + ctx, font=_fonte(tam)), d0.textlength(nucleo, font=_fonte(tam, True)) + d0.textlength(ctx, font=_fonte(tam))) / S + 44
    bh = tam / S * 1.25 + 28
    if ponta is None:
        ponta, cauda, _ = mascara.planejar_seta(regiao, (int(bw), int(bh)), comprimento=(200, 260, 160, 320))
    caixa = mascara._caixa_na_cauda(ponta, cauda, int(bw), int(bh))
    centro = ((caixa[0] + caixa[2]) / 2 * S, (caixa[1] + caixa[3]) / 2 * S)
    out = []
    for lado in ("frente", "verso"):
        im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        _seta_canva(d, (ponta[0] * S, ponta[1] * S), (cauda[0] * S, cauda[1] * S), SETAS[seta], larg=14 * S, cabeca=46 * S)
        partes = [(LACUNA, False), (ctx, False)] if lado == "frente" else [(nucleo, True), (ctx, False)]
        _caixa(d, centro, partes, tam, largura_caixa=(bw - 6) * S)
        im = im.resize((w, h), Image.LANCZOS)
        comp = base.convert("RGBA")
        comp.alpha_composite(im)
        out.append(comp.convert("RGB"))
    return out


def main(argv):
    seta = argv[argv.index("--seta") + 1] if "--seta" in argv else "amarela"
    original, nome, ctx, saida = argv[:4]
    f, v = render(original, nome, ctx, seta)
    Path(saida).mkdir(parents=True, exist_ok=True)
    f.save(Path(saida) / f"frente-{seta}.jpg", quality=90)
    v.save(Path(saida) / f"verso-{seta}.jpg", quality=90)
    print(Path(saida) / f"frente-{seta}.jpg")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
