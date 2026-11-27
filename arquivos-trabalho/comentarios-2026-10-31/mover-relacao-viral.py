"""Move apenas a revisão envelope × saída para a sequência da aula 57."""
import json
from datetime import datetime, timezone
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita
from nebli.rotulos import canonical

ROOT = Path(__file__).resolve().parent
SOURCE_NID = 1792695055212
TARGET_NID = 1792677739602
CARD_ID = 1792695055212
RECEIPT = ROOT / "receipt-movimento-saida-viral-20261101.json"


def main():
    a = Anki()
    source = a("notesInfo", notes=[SOURCE_NID])[0]
    target = a("notesInfo", notes=[TARGET_NID])[0]
    cards = {c["cardId"]: c for c in a("cardsInfo", cards=source["cards"])}
    target_card = a("cardsInfo", cards=target["cards"])[0]
    assert set(cards) == {CARD_ID, CARD_ID + 1}
    assert cards[CARD_ID]["ord"] == 0 and cards[CARD_ID + 1]["ord"] == 1
    old_deck = cards[CARD_ID]["deckName"]
    new_deck = target_card["deckName"]
    assert "Princípios gerais dos vírus" in new_deck
    assert "Multiplicação viral e antivirais" in old_deck
    assert SOURCE_NID not in em_tela(a) and TARGET_NID not in em_tela(a)
    before = {cid: {k: c[k] for k in ("cardId", "ord", "deckName", "queue", "reps", "flags", "due", "interval")} for cid, c in cards.items()}
    receipt = {"status": "preparado", "at": datetime.now(timezone.utc).isoformat(),
               "source_nid": SOURCE_NID, "target_nid": TARGET_NID,
               "card_id": CARD_ID, "from": old_deck, "to": new_deck,
               "before": before}
    RECEIPT.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    with escrita(a, "Mover relação envelope × saída para aula 57", sync=False):
        if SOURCE_NID in em_tela(a) or TARGET_NID in em_tela(a):
            raise SystemExit("Nota entrou em tela; nada foi movido.")
        live = {c["cardId"]: c for c in a("cardsInfo", cards=[CARD_ID, CARD_ID + 1])}
        if any(canonical(live[cid]["deckName"]) != canonical(before[cid]["deckName"]) or
               any(live[cid][k] != before[cid][k] for k in ("queue", "reps", "flags", "due", "interval"))
               for cid in live):
            raise SystemExit("Estado mudou; nada foi movido.")
        a("changeDeck", cards=[CARD_ID], deck=canonical(new_deck))
    after = {c["cardId"]: c for c in a("cardsInfo", cards=[CARD_ID, CARD_ID + 1])}
    assert canonical(after[CARD_ID]["deckName"]) == canonical(new_deck)
    assert canonical(after[CARD_ID + 1]["deckName"]) == canonical(old_deck)
    for cid in after:
        for key in ("queue", "reps", "flags", "due", "interval"):
            assert after[cid][key] == before[cid][key], (cid, key)
    receipt.update(status="aplicado_verificado", after={cid: {k: after[cid][k] for k in before[cid]} for cid in after})
    RECEIPT.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": receipt["status"], "card_id": CARD_ID, "sibling_in_58": CARD_ID + 1}))


if __name__ == "__main__":
    main()
