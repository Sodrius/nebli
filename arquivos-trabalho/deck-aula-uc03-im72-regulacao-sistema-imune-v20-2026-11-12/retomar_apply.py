"""Retoma o apply interrompido em em_tela ("collection operation is active"): notas e tags já criadas (journal.jsonl);
faz puxar_suspensos, readback e receipt exatamente como o apply.py."""
import json, time, sys
from datetime import datetime, timezone
from pathlib import Path
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE.parents[1]))
import apply as AP
from nebli.decks import escrita, em_tela
from nebli.puxar_suspensos import puxar
A, plan, DECK, LESSON, LESSON_TAG, canon = AP.A, AP.plan, AP.DECK, AP.LESSON, AP.LESSON_TAG, AP.canonical
added = [json.loads(l) for l in (HERE / "journal.jsonl").read_text().splitlines() if '"addNote"' in l]
results = [{"key": x["key"], "nid": x["nid"]} for x in added][-len(plan["entries"]):]
assert [r["key"] for r in results] == [e["key"] for e in plan["entries"]]
before = json.loads((HERE / "before.json").read_text())
shared_ids = [int(k) for k in plan["compartilhados"]]
with escrita(A, f"{plan['short'].upper()} retomada", sync=False):
    for _ in range(60):
        try: tela = set(em_tela(A)); break
        except RuntimeError as e:
            if "collection operation" not in str(e): raise
            time.sleep(1)
    shared = A("notesInfo", notes=shared_ids)
    puxados = [n["noteId"] for n in shared if n["noteId"] not in tela and puxar(A, n, A("cardsInfo", cards=n["cards"]), DECK, LESSON, AP.log)]
    problems = []
    for r, e in zip(results, plan["entries"]):
        n = A("notesInfo", notes=[r["nid"]])[0]
        if any(n["fields"][k]["value"] != v for k, v in e["fields"].items()): problems.append(f"campos {e['key']}")
        if set(n["tags"]) != set(e["tags"]): problems.append(f"tags {e['key']}")
        ci = A("cardsInfo", cards=n["cards"])
        for c in ci:
            exp = next(x["flag"] for x in e["cards"] if x["ord"] == c["ord"])
            if c["flags"] != exp: problems.append(f"flag {e['key']}")
            if canon(c["deckName"]) != DECK: problems.append(f"deck {e['key']}")
            if c["queue"] == -1: problems.append(f"suspenso {e['key']}")
        r["cards"] = {str(c["cardId"]): {"ord": c["ord"], "flag": c["flags"]} for c in ci}
    flags = [c["flag"] for r in results for c in r["cards"].values()]
    rec = {"run_id": plan["run_id"], "selection_hash": plan["selection_hash"], "deck": DECK, "notes": results, "puxados_para_reavaliar": puxados,
           "cards_tag_aula": len(A("findCards", query=f'"tag:{LESSON_TAG}"')), "cards_new_lesson": len(flags), "expected": plan["totais"]["cards"],
           "green": flags.count(3), "blue": flags.count(4), "pink": flags.count(5), "compartilhados_tag": shared_ids, "problems": problems,
           "at": datetime.now(timezone.utc).isoformat(), "retomada": "apply interrompido em em_tela; notas do journal"}
    rec["reposicao_pedida"] = AP.pedir_reposicao(DECK)
    (HERE / "receipt.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1))
    (HERE / "plan-aplicado.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1))
print({k: rec[k] for k in ("cards_new_lesson", "expected", "green", "blue", "pink", "cards_tag_aula", "problems", "puxados_para_reavaliar")})
