"""Confere a cobertura no Anki e localiza Tabs de cards com campos modificados."""
from collections import Counter
from contextlib import closing
import json
from pathlib import Path
import sqlite3

from nebli import explicacoes as exp
from nebli.decks import Anki
from nebli.rotulos import canonical

folder = Path(__file__).resolve().parent
ank = Anki()
ids = set(ank("findCards", query=exp.BUSCA_NEBLI))
with closing(sqlite3.connect(exp.store_path().as_uri() + "?mode=ro", uri=True)) as db:
    saved = {cid: (digest, status, style, text) for cid, digest, status, style, text in db.execute(
        "select card_id,hash,status,estilo,texto from explicacoes")}

collection = exp.anki_base() / "User 1" / "collection.anki2"
version = exp.style_version(exp.STYLE.read_text())
suspects = []
with closing(sqlite3.connect(collection.as_uri() + "?mode=ro", uri=True)) as db:
    for cid, ordinal, fields in db.execute("select c.id,c.ord,n.flds from cards c join notes n on n.id=c.nid"):
        if cid not in ids:
            continue
        found = saved.get(cid)
        if (not found or found[1] != "ok" or not (found[3] or "").strip()
                or found[0] != exp.card_hash(fields.split("\x1f"), ordinal)
                or found[2] == version and exp.problema_estilo(found[3])):
            suspects.append(cid)

faltantes = []
vazios = []
decks = {}
counts = Counter()
cards = {}
for i in range(0, len(suspects), 150):
    for card in ank("cardsInfo", cards=suspects[i:i + 150]):
        if not card:
            continue
        cid = card["cardId"]
        fields = card["fields"]
        has_cloze = exp.CLOZE.search(fields.get("Text", {}).get("value", "")) if hasattr(exp.CLOZE, "search") else __import__("re").search(exp.CLOZE, fields.get("Text", {}).get("value", ""))
        if ("no cloze found" in exp.plain(card["question"]).lower()
                or has_cloze and not exp.hidden_target(fields, card["ord"])):
            vazios.append(cid)
            continue
        row = saved.get(cid)
        reason = exp.pendencia(card, (row[0], row[1], row[3]) if row else None,
                              preservar_formato_antigo=bool(row and row[2] != version))
        if reason:
            counts[reason] += 1
            deck = canonical(card["deckName"])
            decks.setdefault(deck, []).append(cid)
            faltantes.append(cid)
            cards[str(cid)] = {"deck": deck, "alvo": exp.item(None, card)[0]["alvo_oculto"]}
result = {"total": len(ids), "faltantes": faltantes, "motivos": counts,
          "irmaos_sem_cloze": vazios, "faltantes_por_deck": decks, "cards": cards}
(folder / "cobertura.json").write_text(json.dumps(result, ensure_ascii=False, indent=1))
print(len(ids), counts, "irmãos sem cloze:", len(vazios))
print({key.split("::")[-1]: len(value) for key, value in decks.items()})
