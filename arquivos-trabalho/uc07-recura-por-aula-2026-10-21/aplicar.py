"""Migra originais Kenhub da UC07 e cria somente as cópias selecionadas por aula."""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

from nebli.decks import Anki, escrita, em_tela
from nebli.preflight import chunks
from nebli.rotulos import canonical

ROOT = Path(__file__).resolve().parents[2]
RUN = Path(__file__).resolve().parent
MANIFEST = RUN / "manifesto.json"
BACKUP = RUN / "backup-antes.json"
RECEIPT = RUN / "aplicacao.json"
REF = "Referências::Referências Externas::Kenhub::Anatomia::12 Neuroanatomia"


def slug(text: str) -> str:
    import unicodedata
    text = "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c)).casefold()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def reference_deck(old_deck: str) -> str:
    parts = canonical(old_deck).split("::")
    tail = parts[2:] if len(parts) > 2 and parts[1] == "UC07" else parts[-2:]
    return REF + "::" + "::".join(tail)


def values(note: dict) -> dict[str, str]:
    return {name: data["value"] for name, data in note["fields"].items()}


def main() -> None:
    if RECEIPT.exists():
        old = json.loads(RECEIPT.read_text(encoding="utf-8"))
        if old.get("status") == "conferido":
            print(json.dumps({"status": "já aplicado", **old["totais"]}, ensure_ascii=False))
            return
    plan = json.loads(MANIFEST.read_text(encoding="utf-8"))
    rows = plan["notes"]
    source_ids = [int(row["source_nid"]) for row in rows]
    selected = [row for row in rows if row["duplicate_to_course"]]
    A = Anki()
    live_notes = []
    for batch in chunks(source_ids, 500):
        live_notes.extend(A("notesInfo", notes=batch))
    by_nid = {int(note["noteId"]): note for note in live_notes}
    if set(by_nid) != set(source_ids):
        missing = sorted(set(source_ids) - set(by_nid))
        raise SystemExit(f"GATE UC07-RECURA: fontes ausentes: {missing[:20]}")
    all_cards = [cid for note in live_notes for cid in note["cards"]]
    card_info = []
    for batch in chunks(all_cards, 500):
        card_info.extend(A("cardsInfo", cards=batch))
    card_by_id = {int(card["cardId"]): card for card in card_info}
    current = em_tela(A)
    if current.intersection(source_ids):
        raise SystemExit("ADIADO SEM ESCRITA: uma nota Kenhub da UC07 está na tela")

    # Idempotência antes do lock: nenhuma cópia parcial preexistente é aceita.
    existing = {}
    for row in selected:
        found = A("findNotes", query=f'"tag:NEBLI::source::nid-{row["source_nid"]}" "tag:NEBLI::uc07-recura-2026-10-21"')
        if found:
            existing[row["source_nid"]] = found
    if existing:
        raise SystemExit(f"GATE UC07-RECURA: cópias parciais preexistentes: {len(existing)}")

    backup = {
        "at": datetime.now(timezone.utc).isoformat(),
        "notes": live_notes,
        "cards": [{k: card.get(k) for k in ("cardId", "note", "deckName", "queue", "type", "flags", "due", "reps", "lapses", "interval", "factor")} for card in card_info],
    }
    BACKUP.write_text(json.dumps(backup, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    create_decks = {reference_deck(card_by_id[row["source_cards"][0]]["deckName"]) for row in rows}
    create_decks.update("NEBLI::UC07::" + row["lessons"][0] for row in selected)
    new_specs = []
    source_was_active = {}
    for row in selected:
        note = by_nid[row["source_nid"]]
        fields = values(note)
        hidden = "ID (hidden)" if "ID (hidden)" in fields else "ankihub_id" if "ankihub_id" in fields else None
        if hidden:
            fields[hidden] = fields[hidden] + f"-uc07-aula-{slug(row['lessons'][0])}"
        tags = [tag for tag in note["tags"] if not tag.startswith("NEBLI::referencia-externa")]
        tags += ["NEBLI::uc07-recura-2026-10-21", f"NEBLI::source::nid-{row['source_nid']}", f"NEBLI::2026-uc07::{slug(row['lessons'][0])}"]
        new_specs.append({
            "deckName": "NEBLI::UC07::" + row["lessons"][0],
            "modelName": note["modelName"], "fields": fields,
            "tags": list(dict.fromkeys(tags)), "options": {"allowDuplicate": True},
        })
        source_was_active[row["source_nid"]] = any(card_by_id[cid]["queue"] != -1 for cid in note["cards"])

    # Toda mutação ocorre dentro deste único lock, sem sync.
    with escrita(A, "UC07 por aula e neuro Kenhub em Referências Externas", sync=False):
        deck_actions = [{"action": "createDeck", "version": 6, "params": {"deck": deck}} for deck in sorted(create_decks)]
        result = A("multi", actions=deck_actions)
        if any(item.get("error") for item in result):
            raise RuntimeError(result)
        new_nids = A("addNotes", notes=new_specs)
        if len(new_nids) != len(new_specs) or any(nid is None for nid in new_nids):
            raise RuntimeError("addNotes incompleto; conferir backup e readback")
        new_info = A("notesInfo", notes=new_nids)
        new_cards = [cid for note in new_info for cid in note["cards"]]
        to_suspend = []
        for row, nid in zip(selected, new_nids):
            if not source_was_active[row["source_nid"]]:
                note = next(note for note in new_info if note["noteId"] == nid)
                to_suspend.extend(note["cards"])
        if to_suspend:
            A("suspend", cards=to_suspend)

        # Move originais mantendo a granularidade oficial já existente.
        grouped = {}
        for row in rows:
            old = card_by_id[row["source_cards"][0]]["deckName"]
            grouped.setdefault(reference_deck(old), []).extend(row["source_cards"])
        for deck, cards in grouped.items():
            A("changeDeck", cards=cards, deck=deck)
        A("suspend", cards=all_cards)
        A("addTags", notes=source_ids, tags="NEBLI::referencia-externa::kenhub NEBLI::referencia-externa::neuroanatomia")
        removable = sorted({tag for note in live_notes for tag in note["tags"] if tag == "NEBLI::uc07" or tag.startswith("NEBLI::2026-uc07") or tag.startswith("NEBLI::cor::2026-uc07") or tag.startswith("NEBLI::ordem::uc07")})
        if removable:
            A("removeTags", notes=source_ids, tags=" ".join(removable))

        # Um único readback final.
        ref_cards = A("findCards", query=f'"deck:{REF}::*" tag:NEBLI::fonte::kenhub')
        course_originals = A("findNotes", query='"deck:NEBLI::UC07::*" tag:NEBLI::fonte::kenhub -tag:NEBLI::uc07-recura-2026-10-21')
        copies = A("findNotes", query='tag:NEBLI::uc07-recura-2026-10-21')
        ref_suspended = A("areSuspended", cards=all_cards)
        if len(copies) != len(selected) or course_originals or not all(ref_suspended):
            raise RuntimeError({"copies": len(copies), "expected": len(selected), "course_originals": course_originals[:20], "reference_not_suspended": sum(not x for x in ref_suspended)})

    totals = {"originais_movidos": len(rows), "copias_por_aula": len(selected), "cards_originais": len(all_cards), "cards_copias": len(new_cards), "ref_cards_encontrados": len(ref_cards), "sync": False}
    RECEIPT.write_text(json.dumps({"status": "conferido", "at": datetime.now(timezone.utc).isoformat(), "totais": totals, "novas_notas": new_nids}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(totals, ensure_ascii=False))


if __name__ == "__main__":
    main()
