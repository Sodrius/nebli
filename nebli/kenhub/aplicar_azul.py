"""Aplicação em massa do visual azul (F-20261126-CLAUDE-01) — etapa 1: CONSTRUIR em rascunho (não toca no Anki).

    python3 -m nebli.kenhub.aplicar_azul construir [--limite N]      # Referência: frente/verso novos em ~/NEBLI-privado/kenhub/azul/
    python3 -m nebli.kenhub.aplicar_azul relatorio

Cada nota vira um registro em azul/registro.json: nid, nome, núcleo/contexto, arquivos novos ou o motivo de ter ficado de fora
(sem marcação verde, sem lugar para a seta, seta que não aponta). Nota de fora mantém o card atual. O disco guarda tudo;
a instalação (backup + nebli.decks.escrita) é etapa à parte e só roda com o OK de Davi.
"""
from __future__ import annotations

import glob
import hashlib
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

from nebli.kenhub import estilo_azul
from nebli.kenhub.caminhos import RAIZ

CATALOGO = os.path.join(os.path.dirname(__file__), "..", "..", "flashcards", "projeto", "KENHUB-CATALOGO.json")
SAIDA = RAIZ / "azul"


def indice_originais():
    idx = {}
    for f in glob.glob(str(RAIZ / "referencia-externa" / "*" / "*" / "*" / "itens.json")):
        d = json.load(open(f))
        for u in (d if isinstance(d, list) else [d]):
            for it in u.get("itens", []):
                if it.get("arquivo"):
                    idx[(u.get("unidade"), it["nome_en"])] = os.path.join(os.path.dirname(f), it["arquivo"])
    return idx


def _um(args):
    nid, nome, orig = args
    reg = {"nid": nid, "nome": nome, "original": orig}
    try:
        nucleo, ctx = estilo_azul.dividir(nome)
        f, v = estilo_azul.render(orig, nome, None)
        h = hashlib.sha1(f"{nid}{nome}".encode()).hexdigest()[:12]
        (SAIDA / "img").mkdir(parents=True, exist_ok=True)
        pf, pv = f"khazul-{h}-front.jpg", f"khazul-{h}-back.jpg"
        f.save(SAIDA / "img" / pf, quality=90)
        v.save(SAIDA / "img" / pv, quality=90)
        reg.update(nucleo=nucleo, contexto=ctx, frente=pf, verso=pv)
    except Exception as e:  # noqa: BLE001 — o motivo vai para o relatório
        reg["fora"] = str(e)[:120]
    return reg


def _sem_seta(args):
    nid, nome, orig = args
    reg = {"nid": nid, "nome": nome, "original": orig, "sem_seta": True}
    try:
        nucleo, ctx = estilo_azul.dividir(nome)
        f, v = estilo_azul.render_sem_seta(orig, nome, None)
        h = hashlib.sha1(f"{nid}{nome}s".encode()).hexdigest()[:12]
        pf, pv = f"khazul-{h}-front.jpg", f"khazul-{h}-back.jpg"
        f.save(SAIDA / "img" / pf, quality=90)
        v.save(SAIDA / "img" / pv, quality=90)
        reg.update(nucleo=nucleo, contexto=ctx, frente=pf, verso=pv)
    except Exception as e:  # noqa: BLE001
        reg["fora"] = str(e)[:120]
    return reg


def completar_sem_seta():
    """Quem ficou de fora com original verde no disco ganha a caixa azul sem seta (o verde do Kenhub basta)."""
    regs = json.load(open(SAIDA / "registro.json"))
    alvos = [(r["nid"], r["nome"], r["original"]) for r in regs if "frente" not in r and r.get("original") and os.path.exists(r["original"])]
    por = {r["nid"]: r for r in regs}
    with ProcessPoolExecutor() as ex:
        for reg in ex.map(_sem_seta, alvos, chunksize=8):
            if "frente" in reg:
                por[reg["nid"]] = reg
            else:
                por[reg["nid"]].update(fora_sem_seta=reg["fora"])
    json.dump(list(por.values()), open(SAIDA / "registro.json", "w"), ensure_ascii=False, indent=1)
    print("com seta:", sum("frente" in r and not r.get("sem_seta") for r in por.values()), "| sem seta:",
          sum(bool(r.get("sem_seta")) for r in por.values()), "| de fora:", sum("frente" not in r for r in por.values()))


def construir(limite=None):
    cat = json.load(open(CATALOGO))
    idx = indice_originais()
    tarefas, regs = [], []
    for r in cat:
        if r["modelo"] != "Referência":
            continue
        orig = idx.get((r["unidade"], r["nome_en"]))
        if not orig or not os.path.exists(orig):
            regs.append({"nid": r["nid"], "nome": r["nome_pt"], "fora": "sem original no disco (atlas ou imagem não coletada)"})
        else:
            tarefas.append((r["nid"], r["nome_pt"], orig))
    if limite:
        tarefas = tarefas[:limite]
    with ProcessPoolExecutor() as ex:
        for i, reg in enumerate(ex.map(_um, tarefas, chunksize=8)):
            regs.append(reg)
            if i % 250 == 0:
                print(i, "/", len(tarefas), flush=True)
    SAIDA.mkdir(parents=True, exist_ok=True)
    json.dump(regs, open(SAIDA / "registro.json", "w"), ensure_ascii=False, indent=1)
    relatorio()


def relatorio():
    regs = json.load(open(SAIDA / "registro.json"))
    ok = [r for r in regs if "frente" in r]
    fora = {}
    for r in regs:
        if "fora" in r:
            k = r["fora"].split(" em /")[0]
            fora[k] = fora.get(k, 0) + 1
    print(f"construídas {len(ok)} de {len(regs)}; parciais (com contexto): {sum(1 for r in ok if r['contexto'])}")
    for k, n in sorted(fora.items(), key=lambda x: -x[1]):
        print(f"  fora {n:5d}  {k}")


# ───────────────────────── etapa 2: INSTALAR (escreve no Anki; só com OK de Davi) ─────────────────────────
import base64
import io
import re
import urllib.request
from datetime import datetime

TAG = "NEBLI::kenhub::visual-azul-2026-11-26"
IMG = re.compile(r'<img src="([^"]+)">')


def _ac(action, **params):
    body = json.dumps({"action": action, "version": 6, "params": params}).encode()
    with urllib.request.urlopen(urllib.request.Request("http://localhost:8765", body, {"Content-Type": "application/json"}), timeout=120) as r:
        d = json.load(r)
    if d.get("error"):
        raise RuntimeError(f"{action}: {d['error']}")
    return d["result"]


def planejar():
    """Lê os campos atuais (só leitura), confere o formato e prepara o que será trocado. Grava o rollback com os valores antigos."""
    regs = [r for r in json.load(open(SAIDA / "registro.json")) if "frente" in r]
    plano, estranhas = [], []
    for i in range(0, len(regs), 200):
        lote = regs[i:i + 200]
        infos = _ac("notesInfo", notes=[r["nid"] for r in lote])
        for r, n in zip(lote, infos):
            fr, ve = n["fields"]["Imagem Frente"]["value"], n["fields"]["Imagem Verso"]["value"]
            if n["modelName"] != "NEBLI Kenhub Referência v1" or len(IMG.findall(fr)) != 1 or len(IMG.findall(ve)) != 1 or not ve.startswith("<img"):
                estranhas.append(r["nid"])
                continue
            plano.append({"nid": r["nid"], "frente": r["frente"], "verso": r["verso"], "antes": {"Imagem Frente": fr, "Imagem Verso": ve},
                          "depois": {"Imagem Frente": IMG.sub(f'<img src="{r["frente"]}">', fr),
                                     "Imagem Verso": IMG.sub(f'<img src="{r["verso"]}">', ve, count=1)}})
    json.dump(plano, open(SAIDA / "rollback-antes.json", "w"), ensure_ascii=False)
    print(f"planejadas {len(plano)}; formato estranho (ficam como estão): {len(estranhas)}")
    return plano


def _midia(nome):
    from PIL import Image
    im = Image.open(SAIDA / "img" / nome).convert("RGB")
    im.thumbnail((1100, 1100))
    b = io.BytesIO()
    im.save(b, "JPEG", quality=85)
    return base64.b64encode(b.getvalue()).decode()


def instalar():
    from nebli import decks
    plano = planejar()
    total = 0
    with decks.escrita(_ac, "kenhub-visual-azul-2026-11-26", sync=False):
        for i in range(0, len(plano), 100):
            tela = decks.em_tela(_ac)               # recalculado a cada lote: nunca toca a nota que Davi está vendo
            lote = [p for p in plano[i:i + 100] if p["nid"] not in tela]
            for p in lote:
                for nome in (p["frente"], p["verso"]):
                    _ac("storeMediaFile", filename=nome, data=_midia(nome))
            for p in lote:
                _ac("updateNoteFields", note={"id": p["nid"], "fields": p["depois"]})
            _ac("addTags", notes=[p["nid"] for p in lote], tags=TAG)
            total += len(lote)
            print(f"{total}/{len(plano)}", flush=True)
    decks.SYNC_PENDENTE.write_text(datetime.now().isoformat(), encoding="utf-8")
    pend = [p["nid"] for p in plano if not _ac("findNotes", query=f"nid:{p['nid']} tag:{TAG}")]
    print(f"instaladas {total}; pendentes (estavam em tela): {len(pend)}")
    json.dump(pend, open(SAIDA / "pendentes.json", "w"))


def desfazer():
    """Volta os campos às imagens antigas (as novas ficam na mídia, sem uso)."""
    for p in json.load(open(SAIDA / "rollback-antes.json")):
        _ac("updateNoteFields", note={"id": p["nid"], "fields": p["antes"]})
    print("campos restaurados")


# ───────────────────────── IO da UC07 (Kenhub IO v1): máscara por cima da imagem ─────────────────────────
MIDIA = os.path.expanduser("~/Library/Application Support/Anki2/User 1/collection.media")


def _img_de(valor):
    m = re.search(r'src="([^"]+)"', valor or "")
    return m.group(1) if m else None


def _io_um(args):
    import numpy as np
    from nebli.kenhub import io_contexto, mascara
    nid, nome, ctx, orig, mascP = args
    reg = {"nid": nid, "nome": nome, "original": orig, "io": True}
    try:
        h = hashlib.sha1(f"{nid}{nome}io".encode()).hexdigest()[:12]
        (SAIDA / "img").mkdir(parents=True, exist_ok=True)
        m = mascara.regiao(orig, margem=0)
        fina = m.sum() >= 30 and mascara._erodir(m, 3).sum() / max(int(m.sum()), 1) < 0.10
        par = None
        if not fina:
            ponta_velha = None
            try:
                ponta_velha = io_contexto.seta_da_mascara(open(mascP, "rb").read())[0]
            except Exception:  # noqa: BLE001
                pass
            for ponta in ([ponta_velha] if ponta_velha else []) + [None]:
                try:
                    par = estilo_azul.render(orig, nome, ctx, "amarela", ponta=ponta)
                    break
                except ValueError:
                    par = None
        if par is None:
            par = estilo_azul.render_sem_seta(orig, nome, ctx)
            reg["sem_seta"] = True
        f, v = par
        pf, pv = f"khazul-{h}-front.jpg", f"khazul-{h}-back.jpg"
        f.save(SAIDA / "img" / pf, quality=90)
        v.save(SAIDA / "img" / pv, quality=90)
        nucleo, c2 = (estilo_azul.dividir(nome) if ctx is None else (mascara.nucleo_de(nome, ctx) if ctx else nome, ctx))
        reg.update(nucleo=nucleo, contexto=c2, frente=pf, verso=pv)
    except Exception as e:  # noqa: BLE001
        reg["fora"] = str(e)[:120]
    return reg


def construir_io():
    from nebli.kenhub import io_contexto
    cat = json.load(open(CATALOGO))
    nids = [r["nid"] for r in cat if r["modelo"] == "IO"]
    reg_ctx = io_contexto.carregar()
    tarefas = []
    for i in range(0, len(nids), 200):
        for n in _ac("notesInfo", notes=nids[i:i + 200]):
            f = {k: v["value"] for k, v in n["fields"].items()}
            if f["Pergunta"].strip():
                continue
            nid = n["noteId"]
            c = reg_ctx.get(str(nid))
            nome = c["nome_completo"] if c else f["Nome PT"]
            ctx = c["contexto"] if c else None
            tarefas.append((nid, " ".join(re.sub(r"<[^>]+>", "", nome).split()), ctx,
                            os.path.join(MIDIA, _img_de(f["Imagem"])), os.path.join(MIDIA, _img_de(f["MascaraP"]) or "x")))
    regs = []
    with ProcessPoolExecutor() as ex:
        for k, r in enumerate(ex.map(_io_um, tarefas, chunksize=4)):
            regs.append(r)
            if k % 200 == 0:
                print(k, "/", len(tarefas), flush=True)
    json.dump(regs, open(SAIDA / "registro-io.json", "w"), ensure_ascii=False, indent=1)
    print(f"IO: {len(regs)} | com seta {sum('frente' in r and not r.get('sem_seta') for r in regs)} | sem seta "
          f"{sum(bool(r.get('sem_seta')) for r in regs)} | de fora {sum('frente' not in r for r in regs)}")
    for r in regs:
        if "fora" in r:
            print("  fora:", r["nome"], "-", r["fora"])


def _planejar_io():
    regs = {r["nid"]: r for r in json.load(open(SAIDA / "registro-io.json"))}
    com = json.load(open(SAIDA / "comentarios-io-final.json"))
    red = set(json.load(open(SAIDA / "redundantes.json")))
    plano, pulados = [], []
    nids = [r["nid"] for r in json.load(open(CATALOGO)) if r["modelo"] == "IO"]
    for i in range(0, len(nids), 200):
        for n in _ac("notesInfo", notes=nids[i:i + 200]):
            nid = n["noteId"]
            f = {k: v["value"] for k, v in n["fields"].items()}
            antes, depois = {}, {}
            r = regs.get(nid)
            if r and "frente" in r and f["MascaraP"].count("<img") == 1 and f["MascaraR"].count("<img") == 1:
                antes.update({"MascaraP": f["MascaraP"], "MascaraR": f["MascaraR"]})
                depois.update({"MascaraP": f'<img src="{r["frente"]}">', "MascaraR": f'<img src="{r["verso"]}">'})
            c = com.get(str(nid))
            if c and str(nid) not in red:
                if f["Extra"].strip() != c["antes"].strip():
                    pulados.append((nid, "comentário mudou desde a leitura"))
                else:
                    antes["Extra"], depois["Extra"] = f["Extra"], c["depois"]
            if depois:
                plano.append({"nid": nid, "antes": antes, "depois": depois, "midia": [r["frente"], r["verso"]] if "MascaraP" in depois else []})
    json.dump(plano, open(SAIDA / "rollback-io.json", "w"), ensure_ascii=False)
    print(f"IO planejadas {len(plano)} (imagens {sum(bool(p['midia']) for p in plano)}, comentários {sum('Extra' in p['depois'] for p in plano)}); puladas {len(pulados)}")
    return plano


def instalar_io():
    from nebli import decks
    plano = _planejar_io()
    total = 0
    with decks.escrita(_ac, "kenhub-visual-azul-io-2026-11-26", sync=False):
        for i in range(0, len(plano), 100):
            tela = decks.em_tela(_ac)
            lote = [p for p in plano[i:i + 100] if p["nid"] not in tela]
            for p in lote:
                for nome in p["midia"]:
                    _ac("storeMediaFile", filename=nome, data=_midia(nome))
            for p in lote:
                _ac("updateNoteFields", note={"id": p["nid"], "fields": p["depois"]})
            _ac("addTags", notes=[p["nid"] for p in lote], tags=TAG)
            total += len(lote)
            print(f"{total}/{len(plano)}", flush=True)
    print(f"IO instaladas {total}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["construir"]:
        construir(int(a[a.index("--limite") + 1]) if "--limite" in a else None)
    elif a[:1] == ["sem-seta"]:
        completar_sem_seta()
    elif a[:1] == ["planejar"]:
        planejar()
    elif a[:1] == ["instalar"]:
        instalar()
    elif a[:1] == ["desfazer"]:
        desfazer()
    elif a[:1] == ["io"]:
        construir_io()
    elif a[:1] == ["planejar-io"]:
        _planejar_io()
    elif a[:1] == ["instalar-io"]:
        instalar_io()
    elif a[:1] == ["relatorio"]:
        relatorio()
    else:
        print(__doc__)
