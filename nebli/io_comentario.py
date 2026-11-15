"""Comentário curto, padrão AnKing, embaixo de todo IO (Davi, 15/11, F-20261116-CLAUDE-01).

Davi: “esse tipo de card pode ter um comentário sobre a funcionalidade daquela estrutura, umas 5 palavras
embaixo, coisa pouca, agregaria; coloca para todos os do kenhub com IO, na formatação anking”;
“TODOS OS IO TEM QUE TER COMENTÁRIO EMBAIXO, FAZER PARA OS QUE JÁ ESTÃO NO NEBLI E PARA OS QUE SÃO KENHUB AINDA”;
“OS COMENTÁRIOS DOS IOS TEM QUE SER PADRÃO ANKING, EM FORMATAÇÃO E CONTEÚDO”.

    python3 -m nebli.io_comentario gerar <saida.json> --escopo nebli|kenhub|referencia [--lote 40] [--workers 3]
    python3 -m nebli.io_comentario aplicar <saida.json> [--simular]
    python3 -m nebli.io_comentario verificar --escopo nebli      # gate: todo IO com comentário no padrão

Onde vai o comentário: `Extra` (NEBLI Kenhub IO v1), `Remarks` abaixo do nome (IO Enhanced+), e um
`<div class="kh-com">` depois da figura em `Imagem Verso` (Kenhub Referência v1, que não tem campo de
comentário; criar campo forçaria sync completo). Figura e texto já existentes no Extra são preservados:
o texto antigo sai só quando é o verbose que Davi reprovou; a figura fica embaixo.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

MARCA = "kh-com"
PROMPT = """You write the one-line comment shown under an anatomy image-occlusion card (Davi's NEBLI Anki deck).
The card shows a structure; the back already shows its Portuguese name. Your line adds what the structure DOES or its
single most important relation, AnKing style.

Rules (hard):
- English, 4 to 12 words, one line, no final period.
- Exactly one <b>…</b> on the key word(s) that carry the function or relation (1–3 words). Nothing else formatted.
- Do NOT repeat the structure's own name or restate where it is drawn; never start with "The X is".
- No hyphen at start, no semicolon, no "not", no hedging ("generally", "usually"), no parentheses unless an essential abbreviation.
- Must be correct for standard anatomy (Moore, Gray, Machado). If the structure is a mere landmark, give its key relation
  (what passes through it, what it separates, what it drains/supplies, what lesion of it causes).
- Different structures need different lines; do not reuse a template.

Good (Davi-approved style):
corpus callosum -> Largest <b>commissure</b>: links the two cerebral hemispheres
inferior cerebellar peduncle -> Brings <b>spinal proprioception</b> into the ipsilateral cerebellum
confluence of sinuses -> Joins superior sagittal and straight sinuses, drains to <b>transverse sinuses</b>
internal capsule -> Carries <b>corticospinal</b> fibers between thalamus and lentiform nucleus
foramen magnum -> Passes the <b>medulla</b> and vertebral arteries
Bad: "The corpus callosum is a major commissural white-matter bundle joining the cerebral hemispheres. Its arch is a key landmark in midsagittal views." (long, repeats name, filler)

Input: JSON list of {"id", "pt", "en", "latim", "contexto"}. Output ONLY a JSON object {"<id>": "<line>", ...} covering every id."""


def limpo(s):
    return html.unescape(re.sub(r"<[^>]+>", " ", s or "")).strip()


def problemas(linha, nomes=()):
    """Gate de forma do comentário de IO; devolve a lista de defeitos (vazia = passa)."""
    p = []
    txt = limpo(linha)
    n = len(txt.split())
    if not 3 <= n <= 15: p.append(f"{n} palavras")
    if len(re.findall(r"<b>", linha)) != 1: p.append("negrito ≠ 1")
    if re.match(r"\s*[-–—•]", txt): p.append("hífen no início")
    if ";" in txt: p.append("ponto e vírgula")
    if re.search(r"\bnot\b", txt, re.I): p.append("negação")
    if txt.endswith("."): p.append("ponto final")
    for nome in nomes:
        nome = (nome or "").strip().lower()
        if len(nome) > 5 and nome in txt.lower(): p.append("repete o nome"); break
    return p


def _call():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from nebli.decks import Anki
    return Anki()


def coletar(A, escopo):
    q = {"nebli": '"note:NEBLI Kenhub IO v1" deck:NEBLI*',
         "kenhub": '"note:NEBLI Kenhub IO v1" -deck:NEBLI*',
         "enhanced": 'deck:NEBLI* "note:NEBLI Image Occlusion Enhanced+ independente - v2"',
         "referencia": '"note:NEBLI Kenhub Referência v1"'}[escopo]
    ns = A("findNotes", query=q)
    cards = A("findCards", query=q)
    dk = {}
    for i in range(0, len(cards), 2000):
        for c in A("cardsInfo", cards=cards[i:i + 2000]):
            dk.setdefault(c["note"], c["deckName"])
    out = []
    for i in range(0, len(ns), 500):
        for n in A("notesInfo", notes=ns[i:i + 500]):
            f = {k: v["value"] for k, v in n["fields"].items()}
            if escopo == "enhanced":
                rem = limpo(f.get("Remarks", "")); pt = rem.split("  ")[0][:80]
                out.append({"id": n["noteId"], "pt": pt, "en": pt, "latim": "", "contexto": limpo(f.get("Header", ""))[:60] + " | " + re.sub(r" \(\d+\|\d+\|\d+\)", "", dk.get(n["noteId"], ""))[-70:]})
            else:
                out.append({"id": n["noteId"], "pt": f.get("Nome PT", ""), "en": f.get("Nome EN", ""), "latim": f.get("Latim", ""),
                            "contexto": re.sub(r" \(\d+\|\d+\|\d+\)", "", dk.get(n["noteId"], ""))[-70:]})
    return out


def gerar(saida, escopo, lote, workers, modelo):
    from nebli import explicacoes
    explicacoes.MODEL = modelo
    A = _call()
    itens = coletar(A, escopo)
    path = Path(saida)
    feito = json.loads(path.read_text()) if path.exists() else {}
    # mesmo nome → mesma linha (Kenhub repete a estrutura em vistas diferentes)
    chave = lambda it: (it["en"] or it["pt"]).strip().lower()
    unicos = {}
    for it in itens:
        unicos.setdefault(chave(it), it)
    falta = [it for k, it in unicos.items() if k not in feito]
    print(f"{escopo}: {len(itens)} notas, {len(unicos)} estruturas, {len(falta)} a gerar", flush=True)
    lotes = [falta[i:i + lote] for i in range(0, len(falta), lote)]

    def um(b):
        payload = [{"id": str(i), "pt": it["pt"], "en": it["en"], "latim": it["latim"], "contexto": it["contexto"]} for i, it in enumerate(b)]
        for tentativa in range(2):
            try:
                res, _ = explicacoes.claude(PROMPT, payload)
                return {chave(it): res.get(str(i), "") for i, it in enumerate(b)}
            except Exception as e:  # noqa: BLE001
                err = e
        print("lote falhou:", str(err)[:200], flush=True)
        return {}

    with ThreadPoolExecutor(workers) as ex:
        for k, r in enumerate(ex.map(um, lotes), 1):
            feito.update({a: b for a, b in r.items() if b})
            path.write_text(json.dumps(feito, ensure_ascii=False, indent=1))
            print(f"  lote {k}/{len(lotes)}", flush=True)
    ruins = {k: problemas(v) for k, v in feito.items() if problemas(v)}
    print(len(feito), "linhas;", len(ruins), "com defeito de forma")


def compor(modelo, f, linha):
    """Campo novo com o comentário; figuras antigas preservadas embaixo."""
    if modelo == "NEBLI Kenhub IO v1":
        imgs = "".join(re.findall(r"<img[^>]*>", f.get("Extra", "")))
        return {"Extra": linha + ("<br><br>" + imgs if imgs else "")}
    if modelo == "NEBLI Image Occlusion Enhanced+ independente - v2":
        rem = re.sub(r'<div class="%s">.*?</div>' % MARCA, "", f.get("Remarks", ""), flags=re.S)
        return {"Remarks": rem + f'<div class="{MARCA}">{linha}</div>'}
    verso = re.sub(r'<div class="%s">.*?</div>' % MARCA, "", f.get("Imagem Verso", ""), flags=re.S)
    return {"Imagem Verso": verso + f'<div class="{MARCA}" style="margin-top:10px">{linha}</div>'}


def aplicar(saida, escopo, simular):
    from nebli.decks import escrita, em_tela
    A = _call()
    linhas = json.loads(Path(saida).read_text())
    itens = {it["id"]: it for it in coletar(A, escopo)}
    tela = em_tela(A)
    mud = []
    for i in range(0, len(itens), 500):
        for n in A("notesInfo", notes=list(itens)[i:i + 500]):
            it = itens[n["noteId"]]
            linha = linhas.get((it["en"] or it["pt"]).strip().lower())
            if not linha or problemas(linha, (it["pt"], it["en"])) or n["noteId"] in tela:
                continue
            f = {k: v["value"] for k, v in n["fields"].items()}
            atual = re.split(r"<br>|<img", f.get("Extra", "") if n["modelName"] == "NEBLI Kenhub IO v1" else "")[0]
            if limpo(atual) and not problemas(atual, (it["pt"], it["en"])):
                continue  # já no padrão (ex.: escrito à mão nesta rodada)
            novo = {k: v for k, v in compor(n["modelName"], f, linha).items() if v != f.get(k)}
            if novo: mud.append((n["noteId"], novo, {k: f.get(k, "") for k in novo}))
    bk = Path(saida).with_suffix(f".antes-{escopo}.json")
    bk.write_text(json.dumps([{"nid": a, "antes": c} for a, _, c in mud], ensure_ascii=False))
    print(f"{len(mud)} notas a atualizar (backup {bk})")
    if simular:
        for a, b, _ in mud[:8]: print(a, b)
        return
    with escrita(A, f"io-comentario-{escopo}", sync=False):
        for a, b, _ in mud:
            A("updateNoteFields", note={"id": a, "fields": b})
        A("addTags", notes=[a for a, _, _ in mud], tags="NEBLI::io-comentario-2026-11-16")


def verificar(escopo):
    A = _call()
    ruins = []
    for it in coletar(A, escopo):
        n = A("notesInfo", notes=[it["id"]])[0]
        f = {k: v["value"] for k, v in n["fields"].items()}
        alvo = f.get("Extra") if "Extra" in f and n["modelName"] == "NEBLI Kenhub IO v1" else (
            (re.findall(r'<div class="%s"[^>]*>(.*?)</div>' % MARCA, f.get("Remarks", "") + f.get("Imagem Verso", ""), re.S) or [""])[0])
        linha = re.split(r"<br>|<img", alvo or "")[0]
        p = problemas(linha, (it["pt"], it["en"])) if limpo(linha) else ["sem comentário"]
        if p: ruins.append((it["id"], it["pt"], p))
    print(f"{escopo}: {len(ruins)} IO sem comentário no padrão")
    for r in ruins[:20]: print(" ", r)
    return 1 if ruins else 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gerar"); g.add_argument("saida"); g.add_argument("--escopo", required=True)
    g.add_argument("--lote", type=int, default=40); g.add_argument("--workers", type=int, default=3); g.add_argument("--modelo", default="opus")
    a = sub.add_parser("aplicar"); a.add_argument("saida"); a.add_argument("--escopo", required=True); a.add_argument("--simular", action="store_true")
    v = sub.add_parser("verificar"); v.add_argument("--escopo", required=True)
    ar = ap.parse_args(argv)
    if ar.cmd == "gerar": gerar(ar.saida, ar.escopo, ar.lote, ar.workers, ar.modelo)
    elif ar.cmd == "aplicar": aplicar(ar.saida, ar.escopo, ar.simular)
    else: sys.exit(verificar(ar.escopo))


if __name__ == "__main__":
    main()
