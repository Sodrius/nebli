"""Aplica o complemento revisado e verifica a coleção via AnkiConnect."""
import argparse
import base64
import sqlite3
from collections import Counter
from pathlib import Path

from preparar import A, EXAM_IMG, GRAPH_IMG, MODEL, P, RUN, TAG, clozes, fields, read, save
from nebli.decks import SYNC_PENDENTE, em_tela, escrita, now
from nebli.rotulos import canonical

DECK = "NEBLI::Primeiro ano::Segundo semestre::UC03::P4::Patologia::75 Biologia e crescimento dos tumores"
SCHEDULING = ("note", "ord", "type", "queue", "due", "factor", "interval", "reps", "lapses", "left", "flags")
COLLECTION = Path.home() / "Library/Application Support/Anki2/User 1/collection.anki2"


def by_note(ids):
    return {n["noteId"]: n for n in A("notesInfo", notes=sorted(set(ids)))}


def by_card(ids):
    return {c["cardId"]: c for c in A("cardsInfo", cards=sorted(set(ids)))}


def multi(actions):
    if not actions:
        return []
    output = A("multi", actions=actions)
    errors = [(action["params"], value["error"]) for action, value in zip(actions, output) if value["error"]]
    if errors:
        raise RuntimeError(errors)
    return [r["result"] for r in output]


def request(action, **params):
    return {"action": action, "version": 6, "params": params}


def stable(op):
    return f'NEBLI::author::pt75-rev-{op["id"]}'


def locate(operations):
    added = by_note(A("findNotes", query=f'tag:{RUN} tag:NEBLI::author::pt75-rev-*'))
    by_tag = {}
    for n in added.values():
        for tag in n["tags"]:
            if tag.startswith("NEBLI::author::pt75-rev-"):
                assert tag not in by_tag, tag
                by_tag[tag] = n["noteId"]
    return {o["id"]: by_tag[stable(o)] for o in operations if o["acao"] == "nova" and stable(o) in by_tag}


def backup():
    path = P / "backup-colecao-antes.anki2"
    if path.is_file():
        return
    temporary = path.with_suffix(".tmp")
    with sqlite3.connect(COLLECTION.as_uri() + "?mode=ro", uri=True) as source:
        with sqlite3.connect(temporary) as target:
            target.create_collation("unicase", lambda a, b: (a.casefold() > b.casefold()) - (a.casefold() < b.casefold()))
            source.backup(target)
            assert target.execute("PRAGMA quick_check").fetchone()[0] == "ok"
    temporary.replace(path)


def existing_nid(op):
    return op["id"] if op["acao"] == "atualiza" else op["nid_fonte"]


def preflight(operations):
    notes = by_note(existing_nid(o) for o in operations if o["acao"] != "nova")
    found = locate(operations)
    for o in operations:
        key, action = o["id"], o["acao"]
        if action == "nova" or action == "associa":
            if action == "nova" and "nid_fonte" in o and key not in found:
                matches = A("findNotes", query=f'tag:NEBLI::source::nid-{o["nid_fonte"]}')
                assert not matches, (key, "cópia preexistente", matches)
            continue
        n = notes[key]
        assert n["modelName"] == MODEL and TAG in n["tags"], key
        assert set(n["cards"]) == set(o["cards"]), key
        for field, expected in o["antes"].items():
            assert fields(n)[field] in (expected, o["campos"][field]), (key, field, "alterado desde o plano")
    assert DECK in {canonical(d) for d in A("deckNames")}, "Deck alvo não encontrado"
    return found


def verify(operations, before_sched):
    found = locate(operations)
    ids = {o["id"]: (found[o["id"]] if o["acao"] == "nova" else existing_nid(o)) for o in operations}
    notes = by_note(ids.values())
    cards = by_card({cid for n in notes.values() for cid in n["cards"]} | set(before_sched))
    for o in operations:
        key, action = o["id"], o["acao"]
        n = notes[ids[key]]
        assert TAG in n["tags"], key
        if action != "atualiza":
            assert set(o["tags"]) <= set(n["tags"]), key
        if action != "associa":
            assert all(fields(n)[k] == v for k, v in o["campos"].items()), key
        if action == "nova":
            assert len(n["cards"]) == len(clozes(o["campos"]["Text"])), key
            assert all(canonical(cards[cid]["deckName"]) == DECK for cid in n["cards"]), key
        else:
            assert set(n["cards"]) == set(o["cards"]), key
    assert set(before_sched) <= set(cards), "Faltam cards anteriores no readback"
    scheduler_diffs = {
        cid: {k: (prev[k], cards[cid][k]) for k in SCHEDULING if prev[k] != cards[cid][k]}
        for cid, prev in before_sched.items() if any(prev[k] != cards[cid][k] for k in SCHEDULING)
    }
    save("recibo.json", {
        "deck": DECK, "verificado_em": now(), "contagens": dict(Counter(o["acao"] for o in operations)),
        "ids": ids, "cards_novos": sum(len(notes[nid]["cards"]) for nid in found.values()),
        "traducoes": sum(o["traducao"] for o in operations),
        "diferencas_agendamento": scheduler_diffs,
        "flags_novas": dict(Counter(cards[c]["flags"] for n in found.values() for c in notes[n]["cards"])),
        "novos_na_fila": sum(cards[c]["queue"] == 0 for n in found.values() for c in notes[n]["cards"]),
    })
    assert not scheduler_diffs, scheduler_diffs
    return read("recibo.json")


def sync():
    if em_tela(A):
        SYNC_PENDENTE.write_text(now())
        return "pendente porque há card em tela"
    if SYNC_PENDENTE.exists():
        multi([request("sync")])
        SYNC_PENDENTE.unlink(missing_ok=True)
    return "concluída"


def apply(operations):
    previous = preflight(operations)
    backup()
    old_ids = {c["cardId"] for c in read("antes.json")["cards"]}
    old_ids.update(cid for o in operations if o["acao"] == "associa" for cid in o["cards"])
    before_sched = by_card(old_ids)
    save("agendamento-antes.json", before_sched)
    fields_allowed = set(A("modelFieldNames", modelName=MODEL))
    planned = []
    for o in operations:
        if o["acao"] == "nova" and o["id"] not in previous:
            assert set(o["campos"]) <= fields_allowed, o["id"]
            planned.append((o["id"], {"deckName": DECK, "modelName": MODEL, "fields": o["campos"],
                                    "tags": o["tags"], "options": {"allowDuplicate": True}}))
    with escrita(A, "Complemento UC03 Patologia 75 + 74", sync=False):
        protected = em_tela(A)
        targets = [o for o in operations if o["acao"] != "nova"]
        if any(existing_nid(o) in protected for o in targets):
            raise RuntimeError(f"uma das notas em tela é alvo desta revisão: {protected}")
        live = by_note(existing_nid(o) for o in targets)
        field_actions, association_actions = [], []
        for o in targets:
            nid = existing_nid(o)
            current = fields(live[nid])
            if o["acao"] == "associa":
                missing = sorted(set(o["tags"]) - set(live[nid]["tags"]))
                if missing:
                    association_actions.append(request("addTags", notes=[nid], tags=" ".join(missing)))
                continue
            changed = {k: v for k, v in o["campos"].items() if current[k] != v}
            assert all(current[k] == o["antes"][k] for k in changed), (nid, "campo mudou durante a preparação")
            if changed:
                field_actions.append(request("updateNoteFields", note={"id": nid, "fields": changed}))
        for name in (EXAM_IMG, GRAPH_IMG):
            expected = (P / name).read_bytes()
            stored = A("retrieveMediaFile", filename=name)
            if stored:
                assert base64.b64decode(stored) == expected, name
            else:
                assert A("storeMediaFile", filename=name, data=base64.b64encode(expected).decode()) == name
        if planned:
            valid = A("canAddNotes", notes=[payload for _, payload in planned])
            assert all(valid), [(k, v) for (k, _), v in zip(planned, valid) if not v]
        if set(live) & em_tela(A):
            raise RuntimeError("Davi abriu uma nota afetada durante a preparação")
        multi(field_actions + association_actions)
        returned = A("addNotes", notes=[payload for _, payload in planned]) if planned else []
        save("gravacao.json", {"campos": len(field_actions), "associacoes": len(association_actions),
                              "novas": dict(zip((key for key, _ in planned), returned))})
        assert len(returned) == len(planned) and all(returned), "Criação incompleta; releia o Anki antes de retomar"
        new_notes = by_note(returned)
        protected = em_tela(A)
        flag_by_key = {o["id"]: o["flag"] for o in operations if o["acao"] == "nova"}
        flag_actions = [
            request("setSpecificValueOfCard", card=cid, keys=["flags"], newValues=[flag_by_key[key]], warning_check=True)
            for (key, _), nid in zip(planned, returned) if nid not in protected for cid in new_notes[nid]["cards"]
        ]
        multi(flag_actions)
    receipt = verify(operations, before_sched)
    SYNC_PENDENTE.write_text(now())
    receipt["sync"] = sync()
    save("recibo.json", receipt)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--aplicar", action="store_true")
    args = parser.parse_args()
    ops = read("mutacoes.json")
    if args.aplicar:
        output = apply(ops)
        print({k: v for k, v in output.items() if k != "ids"})
    else:
        print("Preflight:", dict(Counter(o["acao"] for o in ops)), "já instaladas", preflight(ops))
