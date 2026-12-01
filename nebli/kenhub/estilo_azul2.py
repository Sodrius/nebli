"""Caixa azul que NUNCA cobre a anatomia + seta fina que para na borda da estrutura (rodada 27/11, item 2).

Davi (27/11): “ficou em cima da imagem o balão azul”; “seta e caixa na frente”; “TIRA SETA”.
O visual é o mesmo de `estilo_azul` (caixa #62B5F4, texto preto, cloze parcial, mesma caixa na frente e no verso); muda a
colocação: a caixa vai numa área em branco da figura (nenhum pixel não branco por baixo, tolerância de 0,2%); se não houver
área em branco do tamanho dela, a figura ganha uma faixa branca (em cima ou embaixo, a mais próxima da estrutura) e a caixa fica
na faixa. A seta é fina, sai da borda da caixa e termina a ~5 px da borda da estrutura (a ponta não cobre o verde do Kenhub).
Modo "sem-seta": só o verde do Kenhub e a caixa num lugar livre.

O resultado já sai recortado (item 1): `recorte.planejar` com a mesma caixa para frente e verso.

    from nebli.kenhub import estilo_azul2
    frente, verso, meta = estilo_azul2.render(original, "Nervo vago esquerdo", contexto=None, modo="seta")
"""
from __future__ import annotations

import numpy as np
from PIL import Image, ImageDraw

from nebli.kenhub import estilo_azul, mascara, recorte

S = estilo_azul.S
SETA_AMARELA = estilo_azul.SETAS["amarela"]
TOL_COBERTURA = 0.002        # fração da caixa que pode cair sobre não branco (marca d'água clara)
LIMIAR_ANATOMIA = 220        # mais escuro que isso é anatomia; a marca d'água do Kenhub (cinza claro) não conta


def regiao_estrita(imagem, margem=3):
    """Máscara do verde de marcação do Kenhub (#3BB45A e tons sombreados), mais estrita que `mascara.regiao`: o critério antigo
    (g−r > 22, g−b > 8) pega também o azul-esverdeado do ventrículo e do líquor, e a seta ia para lá (forame interventricular:
    a seta ‘errada’ três vezes). Sem verde estrito suficiente, recusa a figura: o fallback antigo apontava para a fossa anterior
    num card do forame magno e para o cabeçalho num card das estrias medulares (rodada 01/12)."""
    a = np.asarray(Image.open(imagem).convert("RGB")).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (g > 80) & (g - r > 55) & (g - b > 35)
    if m.sum() < mascara.AREA_MINIMA * 2:
        raise ValueError("sem alvo verde estrito do Kenhub; exige figura marcada ou alvo manual conferido")
    return mascara.dilatar(m, margem)


def _anatomia(base: Image.Image) -> np.ndarray:
    a = np.asarray(base.convert("RGB")).astype(int)
    colorido = (a.max(axis=2) - a.min(axis=2)) > 20          # tecido claro (histologia, rosa-pálido) também é anatomia
    return mascara.dilatar((a.min(axis=2) < LIMIAR_ANATOMIA) | colorido, 4)


def _integral(m: np.ndarray) -> np.ndarray:
    ii = np.zeros((m.shape[0] + 1, m.shape[1] + 1), np.int64)
    ii[1:, 1:] = m.astype(np.int64).cumsum(0).cumsum(1)
    return ii


def _pontos_alvo(regiao: np.ndarray, maximo=900):
    """Pontos de borda das partes principais da estrutura (≥ 25% da maior); é para onde a seta pode ir."""
    comps = mascara._componentes(regiao)
    maior = len(comps[0][0])
    pts = []
    for ys, xs in comps:
        if len(ys) >= 0.25 * maior:
            pts.append(np.stack([xs, ys], 1))
    p = np.concatenate(pts)
    if len(p) > maximo:
        p = p[np.linspace(0, len(p) - 1, maximo).astype(int)]
    return p


def _dist_ret(px, py, x0, y0, x1, y1):
    dx = np.maximum(np.maximum(x0 - px, px - x1), 0)
    dy = np.maximum(np.maximum(y0 - py, py - y1), 0)
    return np.hypot(dx, dy)


def _seta_fina(d, ponta, cauda, k):
    """Seta fina: haste de 6k px, cabeça de 22k px, contorno escuro de 1,5k e halo branco de 2k (em coordenadas já ×S)."""
    px, py = ponta
    qx, qy = cauda
    ang = np.arctan2(py - qy, px - qx)
    cab = 22 * k * S
    larg = int(6 * k * S)
    base = (px - cab * np.cos(ang), py - cab * np.sin(ang))
    meia = cab * 0.5
    esq = (base[0] + meia * np.sin(ang), base[1] - meia * np.cos(ang))
    dir_ = (base[0] - meia * np.sin(ang), base[1] + meia * np.cos(ang))
    for cor, extra in (((255, 255, 255), 5 * k * S), ((25, 25, 25), 2.5 * k * S), (SETA_AMARELA, 0)):
        d.line([cauda, base], fill=cor, width=int(larg + extra))
        r = (larg + extra) / 2
        d.ellipse((qx - r, qy - r, qx + r, qy + r), fill=cor)
        e = extra * 0.9
        d.polygon([(px + e * np.cos(ang), py + e * np.sin(ang)),
                   (esq[0] + e * np.sin(ang) - 0.4 * e * np.cos(ang), esq[1] - e * np.cos(ang) - 0.4 * e * np.sin(ang)),
                   (dir_[0] - e * np.sin(ang) - 0.4 * e * np.cos(ang), dir_[1] + e * np.cos(ang) - 0.4 * e * np.sin(ang))], fill=cor)


def _borda_caixa(centro, bw, bh, alvo):
    """Ponto da borda da caixa por onde sai a seta (sobre a reta centro→alvo)."""
    dx, dy = alvo[0] - centro[0], alvo[1] - centro[1]
    n = max(np.hypot(dx, dy), 1e-6)
    ux, uy = dx / n, dy / n
    t = min((bw / 2) / abs(ux) if abs(ux) > 1e-6 else 1e9, (bh / 2) / abs(uy) if abs(uy) > 1e-6 else 1e9)
    return (centro[0] + ux * t, centro[1] + uy * t)


def _caixa_dims(w, nucleo, ctx, frac=0.60):
    tam = max(22, int(w / 30)) * S
    largura_max = int(w * frac) * S
    bw, bh = estilo_azul._medir(nucleo, ctx, tam, largura_max)
    return tam, largura_max, int(bw), int(bh)


def _atravessa(regiao, a, b, ignorar=10):
    """A haste a→b passa por dentro da estrutura (exceto nos últimos `ignorar` px)?"""
    h, w = regiao.shape
    n = int(np.hypot(b[0] - a[0], b[1] - a[1]))
    for i in range(0, max(n - ignorar, 0), 2):
        t = i / max(n, 1)
        x, y = int(a[0] + (b[0] - a[0]) * t), int(a[1] + (b[1] - a[1]) * t)
        if 0 <= x < w and 0 <= y < h and regiao[y, x]:
            return True
    return False


def _escolher(base, regiao, anat, bw, bh, com_seta, marca, direcao=None, ponto=None):
    """Procura a caixa numa área em branco. Devolve (x0, y0, ponta, cauda) ou None."""
    h, w = anat.shape
    k = w / 1000
    ii = _integral(anat)
    xs = np.arange(6, max(w - bw - 6, 7), 6)
    ys = np.arange(6, max(h - bh - 6, 7), 6)
    if len(xs) == 0 or len(ys) == 0 or bw > w - 12 or bh > h - 12:
        return None
    X, Y = np.meshgrid(xs, ys)
    X, Y = X.ravel(), Y.ravel()
    cob = ii[Y + bh, X + bw] - ii[Y, X + bw] - ii[Y + bh, X] + ii[Y, X]
    ok = cob <= TOL_COBERTURA * bw * bh
    if marca is not None:
        ok &= ~((X + bw > marca[0]) & (Y + bh > marca[1]))
    X, Y = X[ok], Y[ok]
    if len(X) == 0:
        return None
    alvos = _pontos_alvo(regiao) if ponto is None else np.array([ponto])
    cx, cy = X + bw / 2, Y + bh / 2
    dr = np.full(len(X), 1e9)
    for i0 in range(0, len(alvos), 150):
        blk = alvos[i0:i0 + 150]
        dr = np.minimum(dr, _dist_ret(blk[:, 0][None, :], blk[:, 1][None, :], X[:, None], Y[:, None], (X + bw)[:, None], (Y + bh)[:, None]).min(axis=1))
    if com_seta:
        bom = dr >= 40 * k
        if not bom.any():
            return None
        X, Y, cx, cy, dr = X[bom], Y[bom], cx[bom], cy[bom], dr[bom]
    pen = np.zeros(len(X))
    if direcao is not None:         # direção preferida da seta (da caixa para a estrutura): penaliza o desvio
        a0 = alvos.mean(axis=0)
        vx, vy = a0[0] - cx, a0[1] - cy
        cosang = (vx * direcao[0] + vy * direcao[1]) / (np.hypot(vx, vy) * np.hypot(*direcao) + 1e-9)
        pen = 400 * (1 - cosang)
    ordem = np.argsort(dr + pen)[:80]
    melhor = None
    for i in ordem:
        x0, y0 = int(X[i]), int(Y[i])
        c = (cx[i], cy[i])
        if not com_seta:
            return x0, y0, None, None
        d2 = ((alvos[:, 0] - c[0]) ** 2 + (alvos[:, 1] - c[1]) ** 2)
        p = alvos[int(d2.argmin())].astype(float)
        u = np.array(c) - p
        u /= max(np.hypot(*u), 1e-6)
        ponta = (p[0] + u[0] * 5 * k, p[1] + u[1] * 5 * k)
        cauda = _borda_caixa(c, bw, bh, ponta)
        if _atravessa(regiao, cauda, ponta):
            continue
        # custo: comprimento + pixels de anatomia que a haste atravessa (a seta curta e por área livre vence)
        n = int(np.hypot(ponta[0] - cauda[0], ponta[1] - cauda[1]))
        ts = np.linspace(0, 1, max(n // 3, 2))
        sob = sum(bool(anat[min(max(int(cauda[1] + (ponta[1] - cauda[1]) * t), 0), h - 1), min(max(int(cauda[0] + (ponta[0] - cauda[0]) * t), 0), w - 1)]) for t in ts) * 3
        custo = n + 0.8 * sob + float(pen[i])
        if melhor is None or custo < melhor[0]:
            melhor = (custo, x0, y0, ponta, cauda)
    if melhor is None:
        return None
    return melhor[1], melhor[2], melhor[3], melhor[4]


def render(original, nome_completo, contexto=None, modo="seta", recortar=True, direcao=None, ponto=None):
    """Devolve (frente, verso, meta). modo: "seta" | "sem-seta". contexto None → divide sozinho; "" → nome inteiro no cloze.
    meta: caixa, ponta, faixa ('' | 'topo' | 'base'), plano de recorte, cobertura (fração de anatomia sob a caixa)."""
    base = Image.open(original).convert("RGB")
    w, h = base.size
    k = w / 1000
    regiao = regiao_estrita(original)
    if contexto is None:
        nucleo, contexto = estilo_azul.dividir(nome_completo)
    elif contexto:
        nucleo = mascara.nucleo_de(nome_completo, contexto)
    else:
        nucleo = " ".join(nome_completo.split())
    ctx = " ".join(contexto.split())
    arr = np.asarray(base)
    marca = recorte.marca_bbox(arr)
    anat = _anatomia(base)
    com_seta = modo == "seta"
    pos = None
    for frac in (0.60, 0.45, 0.34):         # caixa mais estreita (mais linhas) se a larga não couber numa área em branco
        tam, largura_max, bw_s, bh_s = _caixa_dims(w, nucleo, ctx, frac)
        bw, bh = int(bw_s) + 1, int(bh_s) + 1
        pos = _escolher(base, regiao, anat, bw, bh, com_seta, marca, direcao, ponto)
        if pos is not None:
            break
    if pos is None:
        tam, largura_max, bw_s, bh_s = _caixa_dims(w, nucleo, ctx, 0.60)
        bw, bh = int(bw_s) + 1, int(bh_s) + 1
    faixa = ""
    off_y = 0
    if pos is None:
        # sem lugar em branco: faixa nova em cima ou embaixo, a mais próxima da estrutura
        alvos = _pontos_alvo(regiao) if ponto is None else np.array([ponto])
        topo = alvos[:, 1].min()
        base_d = h - alvos[:, 1].max()
        pad = int(14 * k)
        folga_seta = int(48 * k) if com_seta else 0     # a seta precisa de comprimento para ser vista
        extra = bh + 2 * pad + folga_seta
        faixa = "topo" if topo <= base_d else "base"
        canvas = Image.new("RGB", (w, h + extra), (255, 255, 255))
        if faixa == "topo":
            canvas.paste(base, (0, extra))
            off_y = extra
            regiao = np.pad(regiao, ((extra, 0), (0, 0)))
            ycx = pad
        else:
            canvas.paste(base, (0, 0))
            regiao = np.pad(regiao, ((0, extra), (0, 0)))
            ycx = h + pad + folga_seta
        base = canvas
        w, h = base.size
        # caixa centrada (horizontalmente) acima/abaixo da estrutura
        alv = alvos + np.array([0, off_y])
        xc = float(np.clip(np.median(alv[:, 0]), bw / 2 + 6, w - bw / 2 - 6))
        x0, y0 = int(xc - bw / 2), int(ycx)
        if com_seta:
            c = (x0 + bw / 2, y0 + bh / 2)
            d2 = ((alv[:, 0] - c[0]) ** 2 + (alv[:, 1] - c[1]) ** 2)
            p = alv[int(d2.argmin())].astype(float)
            u = np.array(c) - p
            u /= max(np.hypot(*u), 1e-6)
            ponta = (p[0] + u[0] * 5 * k, p[1] + u[1] * 5 * k)
            cauda = _borda_caixa(c, bw, bh, ponta)
        else:
            ponta = cauda = None
        if marca is not None and faixa == "topo":
            marca = (marca[0], marca[1] + off_y, marca[2], marca[3] + off_y)
    else:
        x0, y0, ponta, cauda = pos
    cobertura = 0.0
    if faixa == "":
        cobertura = float(anat[y0:y0 + bh, x0:x0 + bw].mean())
    centro = ((x0 + bw / 2) * S, (y0 + bh / 2) * S)
    out = []
    for lado in ("frente", "verso"):
        im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        if com_seta and ponta is not None:
            _seta_fina(d, (ponta[0] * S, ponta[1] * S), (cauda[0] * S, cauda[1] * S), k)
        estilo_azul._caixa_v2(d, centro, nucleo, ctx, tam, lado, largura_max)
        comp = base.convert("RGBA")
        comp.alpha_composite(im.resize((w, h), Image.LANCZOS))
        out.append(comp.convert("RGB"))
    plano = None
    base_final = base
    if recortar:
        plano = recorte.planejar(out)
        if plano:
            out = [recorte.aplicar(im, plano) for im in out]
            base_final = recorte.aplicar(base, plano)
    meta = {"caixa": [int(x0), int(y0), int(x0 + bw), int(y0 + bh)], "faixa": faixa, "cobertura_anatomia": round(cobertura, 4),
            "ponta": [round(float(ponta[0]), 1), round(float(ponta[1]), 1)] if ponta is not None else None,
            "nucleo": nucleo, "contexto": contexto, "plano_recorte": plano, "modo": modo, "base_img": base_final}
    return out[0], out[1], meta
