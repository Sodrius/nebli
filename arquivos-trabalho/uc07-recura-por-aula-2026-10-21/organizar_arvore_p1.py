"""Organiza a UC07 no padrão curso -> prova -> componente -> aula."""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from nebli.decks import Anki, escrita, em_tela
from nebli.preflight import chunks
from nebli.rotulos import canonical

ROOT = Path(__file__).resolve().parents[2]
RUN = Path(__file__).resolve().parent
BACKUP = RUN / "backup-antes-organizar-arvore-p1.json"
RECEIPT = RUN / "organizacao-arvore-p1.json"

LESSONS = [
    ("13-10 Construção morfofuncional do sistema nervoso", "01 Construção morfofuncional do sistema nervoso"),
    ("14-10 Medula espinal, plexos e nervos", "02 Medula espinal, plexos e nervos"),
    ("14-10 Tronco encefálico", "03 Tronco encefálico"),
    ("14-10 Nervos cranianos", "04 Nervos cranianos"),
    ("14-10 Cerebelo", "05 Cerebelo"),
    ("27-10 Diencéfalo", "06 Diencéfalo"),
    ("27-10 Núcleos da base e telencéfalo", "07 Núcleos da base e telencéfalo"),
    ("27-10 Irrigação do SNC", "08 Irrigação do SNC"),
    ("03-11 Sistemas neurovegetativos", "09 Sistemas neurovegetativos"),
    ("04-11 Meninges e líquor", "10 Meninges e líquor"),
    ("04-11 Cortes seriados do SNC", "11 Cortes seriados do SNC"),
    ("18-11 Sistema límbico", "12 Sistema límbico"),
    ("18-11 Organização do córtex cerebral", "13 Organização do córtex cerebral"),
]


def many(A, action, ids, key):
    out = []
    for batch in chunks(ids, 500):
        value = A(action, **{key: batch})
        if isinstance(value, list): out.extend(value)
    return out


def main():
    A = Anki()
    old_to_new = {
        f"NEBLI::UC07::{old}": f"NEBLI::UC07::P1::Neuroanatomia::{new}"
        for old, new in LESSONS
    }
    destinations = list(old_to_new.values())

    # Fora da janela de escrita, o add-on exibe totais nos nomes dos decks.
    root_live = next((d for d in A("deckNames") if canonical(d) == "NEBLI::UC07"), None)
    if not root_live: raise SystemExit("GATE: raiz viva NEBLI::UC07 não encontrada")
    card_ids = A("findCards", query=f'deck:"{root_live}"')
    cards = many(A, "cardsInfo", card_ids, "cards")
    notes_ids = sorted({int(c["note"]) for c in cards})
    notes = many(A, "notesInfo", notes_ids, "notes")
    current = Counter(canonical(c["deckName"]) for c in cards)

    # Idempotência: não repete escrita se a árvore final já estiver exata.
    if len(cards) == 394 and len(notes_ids) == 366 and set(current) == set(destinations):
        # Retomada após mudança concluída e recusa da API ao apagar decks vazios
        # com cardsToo=False. Só usa cardsToo=True depois de provar zero cards.
        existing = {canonical(d) for d in A("deckNames")}
        stale = [d for d in old_to_new if d in existing]
        nonempty = {d: A("findCards", query=f'deck:"{d}"') for d in stale}
        nonempty = {d: ids for d, ids in nonempty.items() if ids}
        if nonempty: raise SystemExit(f"GATE: deck antigo ainda contém cards: {nonempty}")
        if stale:
            if em_tela(A).intersection(notes_ids):
                raise SystemExit("ADIADO SEM ESCRITA: nota da UC07 está na tela")
            with escrita(A, "remover contêineres vazios antigos da UC07", sync=False):
                A("deleteDecks", decks=stale, cardsToo=True)
        result = {"status": "conferido", "notes": 366, "cards": 394,
                  "lessons": dict(sorted(current.items())), "sync": False,
                  "retomada_limpeza": bool(stale)}
        RECEIPT.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n")
        print(json.dumps(result, ensure_ascii=False)); return

    unexpected = sorted(set(current) - set(old_to_new))
    if unexpected:
        raise SystemExit(f"GATE: decks inesperados na UC07: {unexpected}")
    if len(cards) != 394 or len(notes_ids) != 366 or len(current) != 13:
        raise SystemExit(f"GATE: UC07 divergente: {len(notes_ids)} notas, {len(cards)} cards, {len(current)} aulas")
    on_screen = em_tela(A).intersection(notes_ids)
    if on_screen:
        raise SystemExit(f"ADIADO SEM ESCRITA: nota da UC07 está na tela: {sorted(on_screen)}")

    BACKUP.write_text(json.dumps({
        "at": datetime.now(timezone.utc).isoformat(), "notes": notes,
        "cards": [{k: c.get(k) for k in ("cardId", "note", "deckName", "queue", "flags", "due", "reps", "lapses", "interval")} for c in cards],
    }, ensure_ascii=False, indent=1) + "\n")

    grouped = defaultdict(list)
    for c in cards:
        grouped[old_to_new[canonical(c["deckName"])]].append(int(c["cardId"]))

    with escrita(A, "organizar UC07 em P1, Neuroanatomia e aulas numeradas", sync=False):
        actions = [{"action": "createDeck", "version": 6, "params": {"deck": d}} for d in destinations]
        made = A("multi", actions=actions)
        if any(x.get("error") for x in made): raise RuntimeError(made)
        for deck, ids in grouped.items():
            A("changeDeck", cards=ids, deck=deck)

        # Remove somente os 13 contêineres antigos, já vazios; nunca remove cards.
        still_old = {d: A("findCards", query=f'deck:"{d}"') for d in old_to_new}
        nonempty = {d: ids for d, ids in still_old.items() if ids}
        if nonempty: raise RuntimeError(f"decks antigos não esvaziaram: {nonempty}")
        A("deleteDecks", decks=list(old_to_new), cardsToo=True)

        live_ids = A("findCards", query='deck:"NEBLI::UC07"')
        live = many(A, "cardsInfo", live_ids, "cards")
        live_notes = {int(c["note"]) for c in live}
        live_counts = Counter(canonical(c["deckName"]) for c in live)
        if len(live) != 394 or live_notes != set(notes_ids) or set(live_counts) != set(destinations):
            raise RuntimeError({"cards": len(live), "notes": len(live_notes), "decks": dict(live_counts)})

    result = {"status": "conferido", "at": datetime.now(timezone.utc).isoformat(),
              "notes": len(notes_ids), "cards": len(cards),
              "lessons": dict(sorted(live_counts.items())), "flags": dict(Counter(int(c["flags"]) for c in live)),
              "old_decks_removed": len(old_to_new), "sync": False}
    RECEIPT.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
