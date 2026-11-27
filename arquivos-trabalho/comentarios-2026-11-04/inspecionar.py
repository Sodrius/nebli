"""Fotografia de leitura da rodada, sem alterar a coleção."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki, em_tela

HERE = Path(__file__).resolve().parent
A = Anki()
round_ = json.loads((HERE / "RODADA.json").read_text(encoding="utf-8"))
nids = [int(item["nid"]) for item in round_["itens"]]
notes = A("notesInfo", notes=nids)
cards = A("findCards", query="nid:" + ",".join(map(str, nids)))
infos = A("cardsInfo", cards=cards) if cards else []
by_note = {}
for card in infos:
    by_note.setdefault(card["note"], []).append({
        "cardId": card["cardId"], "ord": card["ord"], "deckName": card["deckName"],
        "queue": card.get("queue"), "suspended": card.get("queue") == -1,
        "flag": card.get("flags"), "modelName": card.get("modelName"),
    })
snapshot = {
    "em_tela": sorted(em_tela(A)),
    "items": [{
        "nid": note["noteId"], "tags": note["tags"],
        "fields": {name: value["value"] for name, value in note["fields"].items()},
        "cards": by_note.get(note["noteId"], []),
    } for note in notes],
}
(HERE / "retrato-vivo.json").write_text(json.dumps(snapshot, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(notes), "notas,", len(cards), "cards; em tela", snapshot["em_tela"])
