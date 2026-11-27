"""Fecha a UC07 em aulas do cronograma, incluindo acervos e bandeiras."""
from __future__ import annotations

import json
import re
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from nebli.decks import Anki, escrita, em_tela
from nebli.preflight import chunks
from nebli.rotulos import canonical

ROOT = Path(__file__).resolve().parents[2]
RUN = Path(__file__).resolve().parent
OLD = ROOT / "arquivos-trabalho/uc07-selecao-longo-prazo-2026-10-20/selecao.json"
NEW = RUN / "manifesto.json"
APPLIED = RUN / "aplicacao.json"
BACKUP = RUN / "backup-antes-completar.json"
RECEIPT = RUN / "completude.json"
RESERVE = "Referências::Referências Externas::Reserva histórica UC07"
FLAG = {"verde": 3, "azul": 4, "rosa": 5}
PERSONAL = {1, 2}


def slug(text: str) -> str:
    text = "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c)).casefold()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def routed_lesson(old_decks: list[str]) -> str:
    deck = " ".join(old_decks)
    if "Cerebelo" in deck: return "14-10 Cerebelo"
    if "Nervos cranianos" in deck or "Via da gustação" in deck: return "14-10 Nervos cranianos"
    if "Tronco encefálico" in deck: return "14-10 Tronco encefálico"
    if any(x in deck for x in ("Medula espinal", "Tratos piramidais", "Via coluna posterior", "Dermátomos e miótomos")):
        return "14-10 Medula espinal, plexos e nervos"
    if "Sistema nervoso autônomo" in deck: return "03-11 Sistemas neurovegetativos"
    if "Meninges, ventrículos e líquor" in deck: return "04-11 Meninges e líquor"
    if "Vascularização do encéfalo" in deck: return "27-10 Irrigação do SNC"
    if "Corte horizontal" in deck or "Corte coronal" in deck: return "04-11 Cortes seriados do SNC"
    if "Hipocampo, fórnice" in deck: return "18-11 Sistema límbico"
    if "Áreas de Brodmann" in deck or "Homúnculo" in deck: return "18-11 Organização do córtex cerebral"
    if "Telencéfalo e córtex cerebral" in deck or "Núcleos da base" in deck: return "27-10 Núcleos da base e telencéfalo"
    if any(x in deck for x in ("diencéfalo", "Tálamo", "Hipotálamo", "Hipófise")): return "27-10 Diencéfalo"
    return "13-10 Construção morfofuncional do sistema nervoso"


def batched(A, action: str, ids: list[int], key: str) -> None:
    for batch in chunks(ids, 500):
        A(action, **{key: batch})


def main() -> None:
    if RECEIPT.exists():
        result = json.loads(RECEIPT.read_text(encoding="utf-8"))
        if result.get("status") == "conferido":
            print(json.dumps({"status": "já concluído", **result["totais"]}, ensure_ascii=False)); return
    old = json.loads(OLD.read_text(encoding="utf-8"))["notas"]
    new = json.loads(NEW.read_text(encoding="utf-8"))["notes"]
    applied = json.loads(APPLIED.read_text(encoding="utf-8"))
    copy_nids = applied["novas_notas"]
    selected_kh = [row for row in new if row["duplicate_to_course"]]
    if len(copy_nids) != len(selected_kh): raise SystemExit("GATE: cópias Kenhub e manifesto divergem")
    old_by_nid = {int(row["nid"]): row for row in old}

    kh_plan = []
    for source, copy_nid in zip(selected_kh, copy_nids):
        old_row = old_by_nid[source["source_nid"]]
        kh_plan.append({"nid": copy_nid, "lesson": source["lessons"][0], "color": old_row.get("cor") or "azul", "kind": "kenhub"})
    selected_other = [row for row in old if row["tipo"] != "kenhub" and row["selecionado"]]
    reserve_other = [row for row in old if row["tipo"] != "kenhub" and not row["selecionado"]]
    other_plan = [{"nid": int(row["nid"]), "lesson": routed_lesson(row["decks"]), "color": row.get("cor") or "azul", "kind": row["tipo"]} for row in selected_other]
    course_plan = kh_plan + other_plan
    course_ids = [row["nid"] for row in course_plan]
    reserve_ids = [int(row["nid"]) for row in reserve_other]
    all_ids = course_ids + reserve_ids

    A = Anki()
    infos = []
    for batch in chunks(all_ids, 500): infos.extend(A("notesInfo", notes=batch))
    by_nid = {int(note["noteId"]): note for note in infos}
    missing = sorted(set(all_ids) - set(by_nid))
    if missing: raise SystemExit(f"GATE: notas ausentes: {missing[:20]}")
    if em_tela(A).intersection(all_ids): raise SystemExit("ADIADO SEM ESCRITA: uma nota da UC07 está na tela")
    card_ids = [cid for note in infos for cid in note["cards"]]
    cards = []
    for batch in chunks(card_ids, 500): cards.extend(A("cardsInfo", cards=batch))
    card_by_nid = defaultdict(list)
    for card in cards: card_by_nid[int(card["note"])].append(card)
    BACKUP.write_text(json.dumps({"at": datetime.now(timezone.utc).isoformat(), "notes": infos,
        "cards": [{k: card.get(k) for k in ("cardId", "note", "deckName", "queue", "flags", "due", "reps", "lapses", "interval")} for card in cards]}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    by_deck = defaultdict(list); by_color = defaultdict(list); by_lesson_notes = defaultdict(list)
    for row in course_plan:
        deck = "NEBLI::UC07::" + row["lesson"]
        by_deck[deck].extend(card["cardId"] for card in card_by_nid[row["nid"]])
        by_lesson_notes[(row["lesson"], row["color"])].append(row["nid"])
        for card in card_by_nid[row["nid"]]:
            if int(card["flags"]) not in PERSONAL: by_color[row["color"]].append(int(card["cardId"]))
    reserve_cards = [card["cardId"] for nid in reserve_ids for card in card_by_nid[nid]]

    # Retomada após escrita concluída com falha apenas no query do readback:
    # reconhece o estado inteiro e finaliza sem repetir nenhuma mutação.
    target_by_nid = {row["nid"]: "NEBLI::UC07::" + row["lesson"] for row in course_plan}
    color_by_nid = {row["nid"]: row["color"] for row in course_plan}
    course_ok = all(
        canonical(card["deckName"]) == target_by_nid[int(card["note"])]
        and (int(card["flags"]) in PERSONAL or int(card["flags"]) == FLAG[color_by_nid[int(card["note"])]])
        for nid in course_ids for card in card_by_nid[nid]
    )
    reserve_ok = all(canonical(card["deckName"]) == RESERVE and int(card["queue"]) == -1
                     for nid in reserve_ids for card in card_by_nid[nid])
    if course_ok and reserve_ok:
        counts = Counter(row["color"] for row in course_plan for _ in card_by_nid[row["nid"]])
        by_lesson = Counter(row["lesson"] for row in course_plan for _ in card_by_nid[row["nid"]])
        course_card_count = sum(len(card_by_nid[nid]) for nid in course_ids)
        totals = {"notas_curso": len(course_ids), "cards_curso": course_card_count, "kenhub": len(kh_plan), "anking_acervos_texto": len(other_plan),
                  "verde": counts["verde"], "azul": counts["azul"], "rosa": counts["rosa"], "reserva_movida": len(reserve_ids), "cards_reserva": len(reserve_cards), "aulas": len(by_lesson), "sync": False, "retomada_sem_nova_escrita": True}
        RECEIPT.write_text(json.dumps({"status": "conferido", "at": datetime.now(timezone.utc).isoformat(), "totais": totals, "por_aula": dict(sorted(by_lesson.items()))}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(json.dumps({"totais": totals, "por_aula": dict(sorted(by_lesson.items()))}, ensure_ascii=False))
        return

    with escrita(A, "completar UC07 por aulas, acervos e bandeiras", sync=False):
        creates = [{"action": "createDeck", "version": 6, "params": {"deck": deck}} for deck in sorted(set(by_deck) | {RESERVE})]
        out = A("multi", actions=creates)
        if any(item.get("error") for item in out): raise RuntimeError(out)
        for deck, ids in sorted(by_deck.items()): A("changeDeck", cards=ids, deck=deck)
        if reserve_cards:
            A("changeDeck", cards=reserve_cards, deck=RESERVE)
            batched(A, "suspend", reserve_cards, "cards")
            batched(A, "addTags", reserve_ids, "notes") if False else None
            for batch in chunks(reserve_ids, 500): A("addTags", notes=batch, tags="NEBLI::reserva-historica::uc07")
        for color, ids in by_color.items():
            for cid in ids: A("setSpecificValueOfCard", card=cid, keys=["flags"], newValues=[FLAG[color]], warning_check=True)
        for (lesson, color), nids in by_lesson_notes.items():
            lesson_id = slug(lesson)
            for batch in chunks(nids, 500):
                A("addTags", notes=batch, tags=f"NEBLI::2026-uc07::{lesson_id} NEBLI::cor::{lesson_id}::{color}")

        # Readback final único.
        live_cards = A("findCards", query='"deck:NEBLI::UC07::*"')
        live = A("cardsInfo", cards=live_cards)
        live_nids = {int(card["note"]) for card in live}
        expected = set(course_ids)
        reserve_live = A("findCards", query=f'deck:"{RESERVE}"')
        errors = []
        if live_nids != expected: errors.append({"course_missing": sorted(expected-live_nids)[:10], "course_extra": sorted(live_nids-expected)[:10]})
        if len(reserve_live) != len(reserve_cards): errors.append({"reserve": len(reserve_live), "expected": len(reserve_cards)})
        for card in live:
            plan_row = next(row for row in course_plan if row["nid"] == int(card["note"]))
            if int(card["flags"]) not in PERSONAL and int(card["flags"]) != FLAG[plan_row["color"]]:
                errors.append({"flag": card["cardId"], "got": card["flags"], "want": FLAG[plan_row["color"]]})
        if errors: raise RuntimeError(errors[:20])

    counts = Counter(row["color"] for row in course_plan for _ in card_by_nid[row["nid"]])
    by_lesson = Counter(row["lesson"] for row in course_plan for _ in card_by_nid[row["nid"]])
    totals = {"notas_curso": len(course_ids), "cards_curso": len(live_cards), "kenhub": len(kh_plan), "anking_acervos_texto": len(other_plan),
              "verde": counts["verde"], "azul": counts["azul"], "rosa": counts["rosa"], "reserva_movida": len(reserve_ids), "cards_reserva": len(reserve_cards), "aulas": len(by_lesson), "sync": False}
    RECEIPT.write_text(json.dumps({"status": "conferido", "at": datetime.now(timezone.utc).isoformat(), "totais": totals, "por_aula": dict(sorted(by_lesson.items()))}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"totais": totals, "por_aula": dict(sorted(by_lesson.items()))}, ensure_ascii=False))


if __name__ == "__main__": main()
