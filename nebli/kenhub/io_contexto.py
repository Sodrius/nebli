"""IO do Kenhub com nome completo e contexto visível (F-20261125-CLAUDE-G12).

Davi, 25/11: “vamos mudar a arquitetura de elaboração dos IOs” (plexo corioide DO QUARTO ventrículo) e “tem que voltar para todos os
clozes do kenhub a ter … funículo anterior da medula espinal ao invés de só funículo anterior”. Revoga o “nome mínimo” de 09/11
(F-20261109-CODEX-01) para os nomes cujo qualificador desambigua.

Como funciona, sem mudar o esquema do modelo `NEBLI Kenhub IO v1` (campo novo = sync completo, proibido):
- `Nome PT` passa a ser o nome COMPLETO (“Funículo anterior da medula espinal”); o nome antigo vai para Sinonimos.
- O par núcleo/contexto fica em `io_contexto.json` (nid → {nucleo, contexto, nome_completo, seta}); versionado.
- MascaraP (frente) mostra, na caixa da seta, “_____ da medula espinal”; MascaraR (verso) mostra o nome completo.
- A ponta da seta é a da máscara anterior (a estrutura não muda); fica gravada em `seta` para não depender do PNG antigo.
"""
from __future__ import annotations

import hashlib
import io
import json
import re
from pathlib import Path

import numpy as np
from PIL import Image

from nebli.kenhub import mascara

REGISTRO = Path(__file__).with_name("io_contexto.json")
_RED = np.array((229, 38, 30))


def carregar(caminho: Path = REGISTRO) -> dict:
    return json.loads(Path(caminho).read_text()) if Path(caminho).exists() else {}


def nomes_completos(caminho: Path = REGISTRO) -> set[str]:
    return {" ".join(v["nome_completo"].split()).casefold() for v in carregar(caminho).values()}


def seta_da_mascara(png: bytes, escala: int = mascara.ESCALA):
    """Ponta e cauda (em pixels da figura) lidas do PNG de uma máscara anterior (a seta vermelha com halo). A ponta é o vértice do
    triângulo (a extremidade mais larga); a cauda, a outra. Serve para manter a seta quando só o texto da caixa muda."""
    a = np.asarray(Image.open(io.BytesIO(png)).convert("RGBA")).astype(int)
    m = (np.abs(a[..., :3] - _RED).sum(-1) <= 6) & (a[..., 3] == 255)
    ys, xs = np.nonzero(m)
    if len(xs) < 50:
        raise ValueError("sem seta vermelha na máscara")
    pts = np.stack([xs, ys], 1).astype(float)
    c = pts.mean(0)
    u, s, vt = np.linalg.svd(pts - c, full_matrices=False)
    eixo = vt[0]
    t = (pts - c) @ eixo
    n = (pts - c) @ vt[1]
    lo, hi = t.min(), t.max()
    faixa = 0.12 * (hi - lo)
    larg_lo = np.ptp(n[t <= lo + faixa]) if (t <= lo + faixa).any() else 0
    larg_hi = np.ptp(n[t >= hi - faixa]) if (t >= hi - faixa).any() else 0
    ponta_t, cauda_t = (hi, lo) if larg_hi >= larg_lo else (lo, hi)
    ponta_pt = c + eixo * ponta_t + vt[1] * float(np.median(n[np.abs(t - ponta_t) < 2]))
    cauda_pt = c + eixo * cauda_t + vt[1] * float(np.median(n[np.abs(t - cauda_t) < 2]))
    return (tuple(float(v) / escala for v in ponta_pt), tuple(float(v) / escala for v in cauda_pt))


def _img(valor: str) -> str | None:
    m = re.search(r'src="([^"]+)"', valor or "")
    return m.group(1) if m else None


def gerar(campos: dict, midia_dir: Path, nome_completo: str, contexto: str, seta: dict | None = None, destino: Path | None = None,
          prefixo: str = "coment2511-io"):
    """campos: campos atuais da nota (HTML). Devolve (novos campos, {arquivo: bytes}, meta). Não escreve no Anki.
    `seta` {ponta, cauda} reaproveita a seta; sem ela, lê-se da MascaraP atual (ou, na falta, da MascaraR)."""
    midia_dir = Path(midia_dir)
    base = midia_dir / _img(campos["Imagem"])
    tam = Image.open(base).size
    ponta = cauda = None
    if seta:
        ponta, cauda = tuple(seta["ponta"]), tuple(seta["cauda"])
    else:
        for campo in ("MascaraP", "MascaraR"):
            arq = _img(campos.get(campo, ""))
            if arq and (midia_dir / arq).exists():
                try:
                    ponta, cauda = seta_da_mascara((midia_dir / arq).read_bytes())
                    break
                except Exception:   # máscara que não é PNG de seta (SVG, outro formato): tenta o outro lado
                    continue
    try:
        regiao = mascara.regiao(str(base))
    except ValueError:   # figura sem verde do Kenhub (peça da aula/Machado): só a ponta conhecida vale
        if ponta is None:
            raise
        regiao = np.zeros(tam[::-1], bool)
        yy, xx = np.ogrid[:tam[1], :tam[0]]
        regiao[(xx - ponta[0]) ** 2 + (yy - ponta[1]) ** 2 <= 10 ** 2] = True
    q, r, meta = mascara.overlays(tam, regiao, nome_completo, ponta=ponta, cauda=cauda, cobrir=False, contexto=contexto)
    slug = re.sub(r"[^a-z0-9]+", "-", Path(base).stem.lower()).strip("-")
    h = hashlib.sha1(nome_completo.encode()).hexdigest()[:6]
    arqs = {f"{prefixo}-{slug}-{h}-q.png": q, f"{prefixo}-{slug}-{h}-r.png": r}
    antigo = re.sub(r"<[^>]+>", "", campos.get("Nome PT", "")).strip()
    sin = [s.strip() for s in re.sub("&nbsp;", " ", campos.get("Sinonimos", "")).split(";") if s.strip()]
    novos = {"Nome PT": nome_completo,
             "MascaraP": f'<img src="{prefixo}-{slug}-{h}-q.png">', "MascaraR": f'<img src="{prefixo}-{slug}-{h}-r.png">'}
    if antigo and antigo.casefold() != nome_completo.casefold() and antigo not in sin and "Sinonimos" in campos:
        novos["Sinonimos"] = "; ".join([antigo] + sin)
    if destino:
        Path(destino).mkdir(parents=True, exist_ok=True)
        for nome, dado in arqs.items():
            (Path(destino) / nome).write_bytes(dado)
    return novos, arqs, meta
