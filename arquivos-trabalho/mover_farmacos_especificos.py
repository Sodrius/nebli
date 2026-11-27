"""F-20261031-CLAUDE-01: move os cards de fármaco específico de cada lote do deck-prova UC19 para <deck>::Fármacos específicos.
Lê reorganizacao-deck-prova-uc19.json e o plan.json de cada corrida; muda o deck só com o nome canônico, dentro de nebli.decks.escrita.
    /usr/bin/python3 mover_farmacos_especificos.py
"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from nebli.decks import Anki, escrita, em_tela  # noqa: E402

R = json.loads((HERE / "reorganizacao-deck-prova-uc19.json").read_text(encoding="utf-8"))
A = Anki()
pulados = []
with escrita(A, "deck-prova UC19: fármacos específicos em subdeck (F-20261031-CLAUDE-01)", sync=False):
    for run, keys in R["lotes"].items():
        plan = json.loads((HERE / run / "plan.json").read_text(encoding="utf-8"))
        receipt = json.loads((HERE / run / "receipt.json").read_text(encoding="utf-8"))
        nid = {n["key"]: n["nid"] for n in receipt["notes"] if n.get("key")}
        alvo = plan["deck"] + "::Fármacos específicos"
        tela = em_tela(A)  # nota que Davi tem na tela agora: não tocar; fica para a próxima rodada
        nids = [nid[k] for k in keys if k in nid and nid[k] not in tela]
        pulados += [nid[k] for k in keys if k in nid and nid[k] in tela]
        ja = {n["noteId"] for n in A("notesInfo", notes=nids) if "NEBLI::deck-prova::farmaco-especifico" in n["tags"]}
        nids = [n for n in nids if n not in ja]
        if not nids:
            continue
        cards = [c for n in A("notesInfo", notes=nids) for c in n["cards"]]
        A("changeDeck", cards=cards, deck=alvo)
        A("addTags", notes=nids, tags="NEBLI::deck-prova::farmaco-especifico")
        print(f"{run[:32]}: {len(nids)}/{len(keys)} notas, {len(cards)} cartas → {alvo}")
print("pulados (na tela):", pulados)
