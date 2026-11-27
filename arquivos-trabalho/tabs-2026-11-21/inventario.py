"""Congela o recorte da rodada e guarda o estado inicial dos Tabs."""
from collections import Counter
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3

from nebli import explicacoes as exp
from nebli.decks import Anki
from nebli.rotulos import canonical

folder = Path(__file__).resolve().parent
anki = Anki()
if not (folder / "backup-antes.sqlite").exists():
    with closing(sqlite3.connect(exp.store_path().as_uri() + "?mode=ro", uri=True)) as source:
        with closing(sqlite3.connect(folder / "backup-antes.sqlite")) as backup:
            source.backup(backup)

backup_path = folder / "backup-antes.sqlite"
inventory = exp.listar_faltantes(anki, path=backup_path)
decks = {canonical(name) for name in anki("deckNames")}
p4 = sorted(name for name in decks if re.search(r"::UC03::P4::[^:]+::[^:]+$", name))
scope = sorted(set(anki("findCards", query=exp.BUSCA_NEBLI)))
with closing(sqlite3.connect(backup_path)) as backup:
    version = exp.style_version(exp.STYLE.read_text())
    old = {cid for cid, in backup.execute(
        "select card_id from explicacoes where status='ok' and trim(texto) != '' and estilo != ?",
        (version,))}

groups = {}
details = {}
def read(ids):
    for start in range(0, len(ids), 150):
        for card in anki("cardsInfo", cards=ids[start:start+150]):
            if card:
                yield card

def register(card):
    cid = card["cardId"]
    details[cid] = {"deck": canonical(card["deckName"]), "note": card["note"],
                    "alvo": exp.item(None, card)[0]["alvo_oculto"]}

for card in read(inventory["faltantes"]):
    register(card)
    groups.setdefault(details[card["cardId"]]["deck"], []).append(card["cardId"])
inventory["faltantes_por_deck"] = groups
(folder / "faltantes.json").write_text(json.dumps(groups, ensure_ascii=False, indent=1))
print(json.dumps({k:len(v) for k,v in groups.items()}, ensure_ascii=False, indent=1), flush=True)

# Continuação pela UC03, prova mais recente primeiro e aulas em ordem numérica.
def priority(deck):
    match = re.search(r"::UC(\d+)::(?:P(\d+)::)?", deck)
    uc, prova = (int(match[1]), int(match[2] or 0)) if match else (999, 0)
    number = re.match(r"\d+", deck.rsplit("::", 1)[-1])
    return (uc != 3, uc, -prova, int(number[0]) if number else 999, deck)

uc3 = set(anki("findCards", query='deck:"*::UC03*::*"'))
old_ids = sorted(old.intersection(scope, uc3))
print(f"{len(old_ids)} Tabs antigos na UC03", flush=True)
candidates = []
for card in read(old_ids):
    deck = canonical(card["deckName"])
    if re.search(exp.CLOZE, card["fields"].get("Text", {}).get("value", ""), re.S):
        if not exp.hidden_target(card["fields"], card["ord"]):
            continue
    if "no cloze found" in exp.plain(card.get("question", "")).lower():
        continue
    candidates.append((priority(deck), card["cardId"]))
    if "::UC03::" in deck:
        register(card)
candidates.sort()
inventory["antigos"] = [cid for _, cid in candidates[:1150]]
inventory["p4_decks"] = p4
inventory["cards"] = {str(cid): details[cid] for cid in inventory["faltantes"] + inventory["antigos"] if cid in details}
inventory["antigos_por_deck"] = dict(Counter(key[-1] for key, _ in candidates[:1150]))
(folder / "inventario.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=1))
print({key: len(inventory[key]) for key in ("faltantes", "irmaos_sem_cloze", "indisponiveis", "antigos")})
print(json.dumps(groups.keys() and {k:len(v) for k,v in groups.items()}, ensure_ascii=False, indent=1))
print(json.dumps(inventory["antigos_por_deck"], ensure_ascii=False, indent=1))
