"""Mede em quantos cards do acervo a caixa azul atual cobre anatomia (rodada 27/11, item 2) e re-renderiza esses com `estilo_azul2`.

Cobertura = fração dos pixels da caixa que, na figura ORIGINAL do Kenhub, não são brancos (anatomia, marca de água escura, texto).
Caixa acima de 10% de cobertura entra em caixa-sobre-anatomia.json. Só leitura do Anki e da mídia; arquivos novos em azul-2711/img.

    /usr/bin/python3 -m nebli.kenhub.caixa_sobre_anatomia medir
    /usr/bin/python3 -m nebli.kenhub.caixa_sobre_anatomia rerender
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image

from nebli.kenhub import aplicar_azul, estilo_azul, recorte
from nebli.kenhub.caminhos import RAIZ
from nebli.kenhub.recorte_massa import IMG, MIDIA, OUT, coletar

LIMITE = 0.10


def caixa_atual(rgb: np.ndarray):
    a = rgb.astype(int)
    m = (abs(a[..., 0] - 98) < 8) & (abs(a[..., 1] - 181) < 8) & (abs(a[..., 2] - 244) < 8)
    lin = np.nonzero(m.sum(axis=1) >= 40)[0]
    col = np.nonzero(m.sum(axis=0) >= 12)[0]
    if len(lin) == 0 or len(col) == 0:
        return None
    return int(col[0]), int(lin[0]), int(col[-1]) + 1, int(lin[-1]) + 1


def _medir(t):
    nid, frente, original = t
    try:
        f = np.asarray(Image.open(os.path.join(MIDIA, frente)).convert("RGB"))
        o = np.asarray(Image.open(original).convert("RGB"))
        if f.shape != o.shape:
            return nid, None, "tamanhos diferentes"
        b = caixa_atual(f)
        if b is None:
            return nid, None, "sem caixa azul detectada"
        sub = o[b[1]:b[3], b[0]:b[2]].astype(int)
        anat = (sub.min(axis=2) < 220) | ((sub.max(axis=2) - sub.min(axis=2)) > 20)
        return nid, round(float(anat.mean()), 4), None
    except Exception as e:  # noqa: BLE001
        return nid, None, f"erro: {str(e)[:80]}"


def _alvos():
    cat = {r["nid"]: r for r in json.load(open(aplicar_azul.CATALOGO))}
    idx = aplicar_azul.indice_originais()
    tarefas, orig = coletar()
    out = []
    for nid, arqs in tarefas:
        frente = arqs.get("Imagem Frente") or arqs.get("MascaraP")
        if "Imagem" in arqs:
            original = os.path.join(MIDIA, arqs["Imagem"])
        else:
            r = cat.get(nid)
            original = idx.get((r["unidade"], r["nome_en"])) if r else None
        if original and os.path.exists(original):
            out.append((nid, frente, original))
    return out, orig, cat


def medir():
    alvos, _, _ = _alvos()
    res = {}
    with ProcessPoolExecutor() as ex:
        for nid, cob, erro in ex.map(_medir, alvos, chunksize=8):
            res[nid] = {"cobertura": cob, "erro": erro}
    sobre = [{"nid": n, "cobertura": v["cobertura"]} for n, v in res.items() if v["cobertura"] is not None and v["cobertura"] > LIMITE]
    json.dump({"limite": LIMITE, "medidas": len(res), "sem_medida": sum(v["cobertura"] is None for v in res.values()), "caixa_sobre_anatomia": sobre},
              open(OUT / "caixa-sobre-anatomia.json", "w"), ensure_ascii=False, indent=1)
    print(f"medidos {len(res)}; sem medida {sum(v['cobertura'] is None for v in res.values())}; caixa cobre > {LIMITE:.0%}: {len(sobre)}")


def _rerender(t):
    nid, nome, ctx, original, tipo, campos_ve = t
    from nebli.kenhub import estilo_azul2
    try:
        f, v, meta = estilo_azul2.render(original, nome, ctx, "seta")
    except ValueError:
        try:
            f, v, meta = estilo_azul2.render(original, nome, ctx, "sem-seta")
        except Exception as e:  # noqa: BLE001
            return nid, {"fora": f"render: {str(e)[:80]}"}
    except Exception as e:  # noqa: BLE001
        return nid, {"fora": f"render: {str(e)[:80]}"}
    base = meta.pop("base_img")
    h = hashlib.sha1(f"{nid}{nome}x2711".encode()).hexdigest()[:12]
    pf, pv = f"khazul-{h}-front-r.jpg", f"khazul-{h}-back-r.jpg"
    recorte.salvar(f, IMG / pf)
    recorte.salvar(v, IMG / pv)
    res = {"frente": pf, "verso": pv, "faixa": meta["faixa"], "cobertura_nova": meta["cobertura_anatomia"], "modo": meta["modo"]}
    if tipo == "io":
        pb = f"kh-{h}-r.jpg"
        recorte.salvar(base, IMG / pb)
        res["base"] = pb
    return nid, res


def rerender():
    from nebli.kenhub import io_contexto
    sobre = json.load(open(OUT / "caixa-sobre-anatomia.json"))["caixa_sobre_anatomia"]
    nids = {s["nid"] for s in sobre}
    plano_itens = {int(k) for k in json.load(open(OUT / "plano-itens.json"))}
    alvos, orig, cat = _alvos()
    ctx_io = io_contexto.carregar()
    tarefas = []
    for nid, frente, original in alvos:
        if nid not in nids or nid in plano_itens:
            continue
        modelo, f = orig[nid]
        if modelo.endswith("IO v1"):
            c = ctx_io.get(str(nid))
            import re
            nome = c["nome_completo"] if c else re.sub(r"<[^>]+>", "", f["Nome PT"])
            tarefas.append((nid, " ".join(nome.split()), c["contexto"] if c else None, original, "io", None))
        else:
            tarefas.append((nid, cat[nid]["nome_pt"], None, original, "ref", None))
    print("re-renderizar:", len(tarefas), flush=True)
    resultados = {}
    with ProcessPoolExecutor() as ex:
        for k, (nid, r) in enumerate(ex.map(_rerender, tarefas, chunksize=4)):
            resultados[nid] = r
            if k % 200 == 0:
                print(k, flush=True)
    json.dump(resultados, open(OUT / "registro-rerender.json", "w"), ensure_ascii=False)
    # mescla no plano-recorte (o re-render substitui o recorte simples da mesma nota)
    plano = json.load(open(OUT / "plano-recorte.json"))
    n_ok = 0
    for nid, r in resultados.items():
        if "fora" in r:
            continue
        modelo, f = orig[nid]
        midia = {r["frente"]: str(IMG / r["frente"]), r["verso"]: str(IMG / r["verso"])}
        if modelo.endswith("Referência v1"):
            ve = f["Imagem Verso"]
            campos = {"Imagem Frente": f'<img src="{r["frente"]}">', "Imagem Verso": f'<img src="{r["verso"]}">' + ve[ve.index(">") + 1:]}
        else:
            midia[r["base"]] = str(IMG / r["base"])
            campos = {"Imagem": f'<img src="{r["base"]}">', "MascaraP": f'<img src="{r["frente"]}">', "MascaraR": f'<img src="{r["verso"]}">'}
        plano[str(nid)] = {"campos": campos, "midia": midia, "item": "2+1",
                           "motivo": f"Caixa azul cobria anatomia (> {LIMITE:.0%}); re-renderizada fora da anatomia, seta fina, recortada ({r['faixa'] or 'área livre'})"}
        n_ok += 1
    json.dump(plano, open(OUT / "plano-recorte.json", "w"), ensure_ascii=False)
    print(f"re-renderizadas {n_ok}; fora {sum('fora' in r for r in resultados.values())}")


if __name__ == "__main__":
    {"medir": medir, "rerender": rerender}[sys.argv[1]]()
