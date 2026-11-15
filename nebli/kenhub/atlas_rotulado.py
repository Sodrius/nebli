"""Deck de referência das figuras de atlas do Kenhub com vários rótulos (F-20261115-CLAUDE-04).

Davi: “cria um deck do kenhub em referência externa com as imagens do kenhub que já tem esse sistema
de várias setas … vai ser útil para de vez em quando entrar no verso de um card”.

As figuras são as `overview` já coletadas por `coleta_texto` (uma ou mais por unidade). Uma nota por
figura, sempre suspensa, em `Referências::Referências Externas::Kenhub::Atlas rotulado::<domínio>::<módulo>`.
Só uso pessoal: a mídia vai para o Anki de Davi, nunca para o git nem para pacote compartilhável.

Uso (python do venv do Kenhub para `indice`, python3 do sistema para `instalar`):
  python -m nebli.kenhub.atlas_rotulado indice      # monta ~/NEBLI-privado/kenhub/atlas-rotulado/indice.json
  python -m nebli.kenhub.atlas_rotulado instalar    # grava as notas que faltam (idempotente)
  python -m nebli.kenhub.atlas_rotulado buscar <termo> [<termo>…]   # acha figura por título ou unidade

Para pôr a figura no verso de um card: `<img src="<midia do índice>">` (a mídia já está no Anki).
"""
from __future__ import annotations

import glob
import json
import os
import sys
import unicodedata

from nebli.kenhub.caminhos import RAIZ

SAIDA = RAIZ / "atlas-rotulado"
INDICE = SAIDA / "indice.json"
RAIZ_DECK = "Referências::Referências Externas::Kenhub::Atlas rotulado"
MODELO = "NEBLI Kenhub Referência v1"
TAG = "NEBLI::referencia-externa::kenhub-atlas"
MODULOS = {  # pasta coletada -> (domínio, módulo), nos nomes da árvore viva do Kenhub de referência
    "anatomia/01-conceitos-basicos": ("Anatomia", "01 Conceitos básicos"),
    "anatomia/02-membro-superior": ("Anatomia", "02 Membro superior"),
    "anatomia/03-membro-inferior": ("Anatomia", "03 Membro inferior"),
    "anatomia/04-coluna-e-dorso": ("Anatomia", "04 Coluna e dorso"),
    "anatomia/05-torax": ("Anatomia", "05 Tórax"),
    "anatomia/06-abdome": ("Anatomia", "06 Abdome"),
    "anatomia/07-pelve-e-perineo": ("Anatomia", "07 Pelve e períneo"),
    "anatomia/07-cabeca-e-pescoco": ("Anatomia", "08 Cabeça e pescoço"),
    "anatomia/08-cabeca-e-pescoco": ("Anatomia", "08 Cabeça e pescoço"),
    "anatomia/09-seccoes-transversais": ("Anatomia", "09 Secções transversais"),
    "anatomia/10-anatomia-radiologica": ("Anatomia", "10 Anatomia radiológica"),
    "fisiologia/01-introducao": ("Fisiologia", "01 Introdução"),
    "fisiologia/02-sistema-muscular": ("Fisiologia", "02 Sistema muscular"),
    "fisiologia/03-sistema-nervoso": ("Fisiologia", "03 Sistema nervoso"),
    "histologia/01-tipos-de-tecidos": ("Histologia", "01 Tipos de tecidos"),
    "histologia/02-sistemas-corporais": ("Histologia", "02 Sistemas corporais"),
}
NEURO = ("Anatomia", "12 Neuroanatomia")


def _fold(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def _modulo(path: str) -> tuple[str, str]:
    partes = path.split("/")
    if partes[0] != "referencia-externa":
        return NEURO
    chave = "/".join(partes[1:3])
    if chave not in MODULOS:
        raise SystemExit(f"módulo sem nome na árvore: {chave}")
    return MODULOS[chave]


def _marca(arquivo: str) -> str:
    """limpa | marca-dagua (texto repetido a 10% sobre fundo claro) | fundo-escuro (não medido)."""
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(arquivo).convert("L")).astype(int)
    claro = int((a >= 225).sum())
    if claro / a.size < 0.3:
        return "fundo-escuro"
    return "marca-dagua" if ((a >= 228) & (a <= 249)).sum() / max(claro, 1) >= 0.045 else "limpa"


def indice(titulos_pt: dict | None = None) -> dict:
    arqs = (sorted(glob.glob(str(RAIZ / "referencia-externa/*/*/*/itens.json")))
            + sorted(glob.glob(str(RAIZ / "referencia-externa/anatomia/*/itens.json")))
            + sorted(f for f in glob.glob(str(RAIZ / "*/*/itens.json")) if "referencia-externa" not in f))
    antigo = json.loads(INDICE.read_text()) if INDICE.exists() else {}
    figs = {}
    for f in arqs:
        d = json.loads(open(f).read())
        base = os.path.dirname(f)
        for o in d.get("overview") or []:
            k = str(o["id"])
            e = figs.setdefault(k, {"id": o["id"], "titulo_en": o["title"], "arquivo": os.path.join(base, o["arquivo"]),
                                    "unidades": [], "midia": f"khatlas-{o['id']}-en.jpg"})
            e["unidades"].append({"pasta": os.path.relpath(base, RAIZ), "slug": d["unidade"]})
    for k, e in figs.items():
        if not os.path.exists(e["arquivo"]) or os.path.getsize(e["arquivo"]) < 30000:
            raise SystemExit(f"figura ausente ou vazia: {e['arquivo']}")
        e["dominio"], e["modulo"] = _modulo(e["unidades"][0]["pasta"])
        e["titulo_pt"] = (titulos_pt or {}).get(k) or antigo.get(k, {}).get("titulo_pt") or e["titulo_en"]
        e["estado"] = antigo.get(k, {}).get("estado") or _marca(e["arquivo"])
    if not figs:
        raise SystemExit("nenhuma figura de atlas coletada")
    SAIDA.mkdir(exist_ok=True)
    INDICE.write_text(json.dumps(figs, ensure_ascii=False, indent=1))
    return figs


def instalar() -> dict:
    from nebli.decks import Anki, escrita
    figs = json.loads(INDICE.read_text())
    A = Anki()
    if MODELO not in A("modelNames"):
        raise SystemExit(f"tipo de nota ausente: {MODELO}")
    vivos = {n["fields"]["ID (hidden)"]["value"] for n in A("notesInfo", notes=A("findNotes", query=f"tag:{TAG}"))}
    notas, midias = [], []
    for k, e in figs.items():
        stable = f"khatlas:{k}"
        if stable in vivos:
            continue
        img = f'<img src="{e["midia"]}">'
        midias.append({"action": "storeMediaFile", "version": 6, "params": {"filename": e["midia"], "path": e["arquivo"]}})
        notas.append({"deckName": f"{RAIZ_DECK}::{e['dominio']}::{e['modulo']}", "modelName": MODELO,
                      "options": {"allowDuplicate": True},
                      "fields": {"Nome PT": e["titulo_pt"], "Nome EN": e["titulo_en"], "Imagem Frente": img, "Imagem Verso": img,
                                 "Fonte": "Kenhub, figura de atlas · " + ", ".join(sorted({u["slug"] for u in e["unidades"]})),
                                 "ID (hidden)": stable, "NEBLI_Comentario": "", "NEBLI_Resposta": ""},
                      "tags": ["NEBLI::fonte::kenhub", TAG, f"{TAG}::estado::{e['estado']}",
                               *sorted({f"{TAG}::unidade::{u['slug']}" for u in e["unidades"]})]})
    if not notas:
        print("nada a instalar: todas as figuras já estão no Anki")
        return {"novas": 0, "total": len(vivos)}
    decks = sorted({n["deckName"] for n in notas})
    with escrita(A, f"Kenhub atlas rotulado ({len(notas)} figuras)", sync=False):
        for nome in decks:
            A("createDeck", deck=nome)
        for i in range(0, len(midias), 25):
            r = A("multi", actions=midias[i:i + 25])
            if any(isinstance(x, dict) and x.get("error") for x in r):
                raise RuntimeError(r)
        nids = A("addNotes", notes=notas)
        if len(nids) != len(notas) or any(n is None for n in nids):
            raise RuntimeError("addNotes incompleto")
        cards = [c for n in A("notesInfo", notes=nids) for c in n["cards"]]
        A("suspend", cards=cards)
        total = A("findNotes", query=f"tag:{TAG}")
        susp = A("areSuspended", cards=cards)
    if len(total) != len(vivos) + len(notas) or not all(susp):
        raise RuntimeError({"notas": len(total), "esperado": len(vivos) + len(notas), "suspensos": sum(susp)})
    rec = {"novas": len(notas), "total": len(total), "suspensos": sum(susp), "decks": decks, "sync": False}
    (SAIDA / "recibo.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in rec.items() if k != "decks"}, ensure_ascii=False), "| decks:", len(decks))
    return rec


def buscar(termos: list[str]) -> None:
    figs = json.loads(INDICE.read_text())
    alvo = [_fold(t) for t in termos]
    for e in figs.values():
        texto = _fold(" ".join([e["titulo_pt"], e["titulo_en"], e["modulo"]] + [u["slug"] + " " + u["pasta"] for u in e["unidades"]]))
        if all(t in texto for t in alvo):
            print(f'{e["midia"]} | {e["estado"]} | {e["titulo_pt"]} | {e["modulo"]} | {e["unidades"][0]["slug"]}')


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "indice":
        tit = json.loads(open(sys.argv[2]).read()) if len(sys.argv) > 2 else None
        f = indice(tit)
        from collections import Counter
        print(len(f), "figuras |", dict(Counter(e["estado"] for e in f.values())), "|", dict(Counter(e["dominio"] for e in f.values())))
    elif cmd == "instalar":
        instalar()
    elif cmd == "buscar":
        buscar(sys.argv[2:])
    else:
        raise SystemExit(__doc__)
