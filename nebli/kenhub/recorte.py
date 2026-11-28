"""Recorte da margem branca das figuras do Kenhub (rodada 27/11, item 1: “AUMENTAR IMAGEM”).

Davi estuda com zoom de 160% no Anki; as figuras do Kenhub são quadradas (1000×1000 ou 680×680) com muita margem branca, então
a estrutura aparece pequena. O recorte tira a margem branca de cada par frente/verso com a MESMA caixa (união do conteúdo dos
dois, folga de ~3%) e devolve o selo “KEN HUB” + crédito ao canto inferior direito do recorte (a marca nunca é removida).

Conteúdo = pixels que não são branco (canal mínimo < 235). A faixa do selo/crédito não conta como conteúdo: sem isso toda figura
teria conteúdo até a borda de baixo e nunca haveria o que recortar.
"""
from __future__ import annotations

import numpy as np
from PIL import Image, ImageDraw

LIMIAR = 235          # canal mínimo abaixo disso = não branco
FOLGA = 0.03          # folga do recorte, fração do maior lado do conteúdo
MIN_PX_LINHA = 3      # linha/coluna só conta com ≥ 3 pixels de conteúdo (ruído de JPEG não conta)
QUALIDADE = 92


def nao_branco(rgb: np.ndarray) -> np.ndarray:
    return rgb.min(axis=2) < LIMIAR


def marca_bbox(rgb: np.ndarray):
    """(x0, y0, x1, y1) do selo “KEN HUB” + linha de crédito, ou None se não houver selo isolado no canto inferior direito.
    O selo é o quadrado azul saturado; o crédito (“© www.kenhub.com”) fica na linha de baixo, à esquerda dele."""
    h, w = rgb.shape[:2]
    sub = rgb[int(h * 0.80):, int(w * 0.80):].astype(int)
    azul = (sub[..., 2] - sub[..., 0] > 60) & (sub[..., 2] > 150)
    if azul.sum() < 300:
        return None
    ys, xs = np.nonzero(azul)
    bx0, by0 = xs.min() + int(w * 0.80), ys.min() + int(h * 0.80)
    bx1, by1 = xs.max() + int(w * 0.80) + 1, ys.max() + int(h * 0.80) + 1
    if (bx1 - bx0) > 0.16 * w or (by1 - by0) > 0.16 * h:      # azul demais: é anatomia/caixa, não o selo
        return None
    x0 = max(int(w * 0.76), 0)
    y0 = max(by0 - 2, 0)
    # isolamento: acima da faixa do selo, à direita de x0, não pode haver conteúdo encostado (senão a faixa tem anatomia)
    acima = nao_branco(rgb[max(y0 - 30, 0):y0, x0:])
    if acima.sum() > 25:
        return None
    # dentro da faixa só cabem o selo (quadrado azul) e o crédito (texto fino); mais conteúdo que isso = anatomia na faixa
    regiao = nao_branco(rgb[y0:, x0:])
    sobra = int(regiao.sum()) - int(((sub[..., 2] - sub[..., 0] > 40)[max(y0 - int(h * 0.80), 0):, :]).sum())
    if sobra > 2500:
        return None
    return (int(x0), int(y0), int(w), int(h))


def conteudo_bbox(rgb: np.ndarray, marca=None):
    """(x0, y0, x1, y1) (x1,y1 exclusivos) do conteúdo não branco, sem contar a marca. None se a figura estiver vazia."""
    m = nao_branco(rgb)
    if marca is not None:
        m = m.copy()
        m[marca[1]:marca[3], marca[0]:marca[2]] = False
    lin = np.nonzero(m.sum(axis=1) >= MIN_PX_LINHA)[0]
    col = np.nonzero(m.sum(axis=0) >= MIN_PX_LINHA)[0]
    if len(lin) == 0 or len(col) == 0:
        return None
    return int(col[0]), int(lin[0]), int(col[-1]) + 1, int(lin[-1]) + 1


def ocupacao(rgb: np.ndarray):
    """(fração da largura, fração da altura) ocupada pelo conteúdo (sem a marca)."""
    h, w = rgb.shape[:2]
    b = conteudo_bbox(rgb, marca_bbox(rgb))
    if b is None:
        return 0.0, 0.0
    return (b[2] - b[0]) / w, (b[3] - b[1]) / h


def planejar(imagens, folga: float = FOLGA):
    """Caixa de recorte única para um conjunto de imagens do mesmo tamanho (frente, verso, original do IO).
    Devolve dict com a caixa, a marca e se o selo precisa de faixa própria; None se não houver o que recortar."""
    arrs = [np.asarray(im.convert("RGB")) for im in imagens]
    h, w = arrs[0].shape[:2]
    if any(a.shape[:2] != (h, w) for a in arrs):
        raise ValueError("imagens de tamanhos diferentes")
    marca = marca_bbox(arrs[0])
    if marca is not None and any(marca_bbox(a) != marca for a in arrs[1:]):
        marca = None
    if marca is not None:                       # o selo antigo sai; o recorte põe um novo no canto
        arrs = [a.copy() for a in arrs]
        for a in arrs:
            a[marca[1]:marca[3], marca[0]:marca[2]] = 255
    caixas = [conteudo_bbox(a, marca) for a in arrs]
    if any(c is None for c in caixas):
        return None
    x0, y0 = min(c[0] for c in caixas), min(c[1] for c in caixas)
    x1, y1 = max(c[2] for c in caixas), max(c[3] for c in caixas)
    pad = int(round(folga * max(x1 - x0, y1 - y0)))
    x0, y0, x1, y1 = max(x0 - pad, 0), max(y0 - pad, 0), min(x1 + pad, w), min(y1 + pad, h)
    extender = False
    if marca is not None:
        mw, mh = marca[2] - marca[0], marca[3] - marca[1]
        cw, ch = x1 - x0, y1 - y0
        # o selo vai ao canto inferior direito do recorte; se ali houver conteúdo, ganha uma faixa branca embaixo
        reg_x0, reg_y0 = max(x1 - mw, x0), max(y1 - mh, y0)
        for a in arrs:
            sub = nao_branco(a[reg_y0:y1, reg_x0:x1])
            if sub.size and sub.sum() > 0:
                extender = True
    return {"caixa": [int(x0), int(y0), int(x1), int(y1)], "marca": list(marca) if marca else None, "extender": extender,
            "tamanho_antes": [w, h]}


def aplicar(imagem: Image.Image, plano) -> Image.Image:
    """Aplica o plano de `planejar` a uma imagem (a mesma caixa para frente, verso e original)."""
    im = imagem.convert("RGB")
    x0, y0, x1, y1 = plano["caixa"]
    marca = plano.get("marca")
    if marca is None:
        return im.crop((x0, y0, x1, y1))
    selo = im.crop(tuple(marca))
    im = im.copy()
    ImageDraw.Draw(im).rectangle((marca[0], marca[1], marca[2] - 1, marca[3] - 1), fill=(255, 255, 255))
    rec = im.crop((x0, y0, x1, y1))
    sw, sh = selo.size
    cw, ch = rec.size
    if plano["extender"]:
        novo = Image.new("RGB", (max(cw, sw), ch + sh), (255, 255, 255))
        novo.paste(rec, (0, 0))
        novo.paste(selo, (novo.width - sw, ch))
        return novo
    if sw > cw or sh > ch:                       # recorte menor que o selo: faixa própria
        novo = Image.new("RGB", (max(cw, sw), ch + sh), (255, 255, 255))
        novo.paste(rec, (0, 0))
        novo.paste(selo, (novo.width - sw, ch))
        return novo
    rec.paste(selo, (cw - sw, ch - sh))
    return rec


def salvar(im: Image.Image, caminho):
    im.save(caminho, quality=QUALIDADE, subsampling=0)


def ganho_area(plano) -> float:
    """Razão área recortada / área original (< 1 = a figura ocupa mais espaço)."""
    w, h = plano["tamanho_antes"]
    x0, y0, x1, y1 = plano["caixa"]
    return round((x1 - x0) * (y1 - y0) / (w * h), 3)
