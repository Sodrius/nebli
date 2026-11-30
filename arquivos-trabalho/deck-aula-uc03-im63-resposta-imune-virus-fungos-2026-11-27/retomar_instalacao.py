"""Fecha a instalação que foi interrompida: faz só a conferência de leitura (readback), o receipt e as cores.
Não cria nota nenhuma — as 104 notas e as 96 associadas já entraram (journal.jsonl). Uso: retomar_instalacao.py"""
import json, sys
from datetime import datetime, timezone
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1]))
from nebli.decks import Anki, escrita
from nebli.rotulos import arvore, canonical

A = Anki(); plan = json.loads((HERE / "plan.json").read_text())
DECK, LESSON = arvore(plan["deck"]), plan["lesson_id"]
journal = [json.loads(l) for l in (HERE / "journal.jsonl").open()]
nids = {o["key"]: o["nid"] for o in journal if o["op"] == "addNote"}
faltam = [e["key"] for e in plan["entries"] if e["key"] not in nids]
if faltam:
    raise SystemExit(f"{len(faltam)} nota(s) do plano sem addNote no diário: rodar apply.py depois de reconciliar — {faltam[:3]}")

problems, results = [], []
for e in plan["entries"]:
    n = A("notesInfo", notes=[nids[e["key"]]])[0]
    if any(n["fields"][k]["value"] != v for k, v in e["fields"].items()): problems.append(f"campos {e['key']}")
    if n["fields"]["NEBLI_Comentario"]["value"]: problems.append(f"comentario {e['key']}")
    if set(n["tags"]) != set(e["tags"]): problems.append(f"tags {e['key']}")
    ci = A("cardsInfo", cards=n["cards"])
    for c in ci:
        exp = next(x["flag"] for x in e["cards"] if x["ord"] == c["ord"])
        if c["flags"] != exp: problems.append(f"flag {e['key']}")
        if canonical(c["deckName"]) != DECK: problems.append(f"deck {e['key']}")
        if c["queue"] == -1: problems.append(f"suspenso {e['key']}")
    results.append({"key": e["key"], "nid": nids[e["key"]], "cards": {str(c["cardId"]): {"ord": c["ord"], "flag": c["flags"]} for c in ci}})
from nebli.puxar_suspensos import fora_do_deck
fora, susp = fora_do_deck(A, plan)
problems += [f"associada fora do deck {n}" for n in fora] + [f"associada suspensa {n}" for n in susp]
flags = [c["flag"] for r in results for c in r["cards"].values()]
rec = {"run_id": plan["run_id"], "selection_hash": plan["selection_hash"], "deck": DECK, "notes": results,
       "retomada": "instalacao interrompida em 29/11 (Davi estava no Anki); as escritas ja tinham terminado, isto so confere",
       "cards_tag_aula": len(A("findCards", query=f'"tag:NEBLI::{LESSON}"')),
       "cards_new_lesson": len(flags), "expected": plan["totais"]["cards"],
       "green": flags.count(3), "blue": flags.count(4), "pink": flags.count(5),
       "compartilhados_tag": [int(k) for k in plan["compartilhados"]], "problems": problems,
       "at": datetime.now(timezone.utc).isoformat()}
(HERE / "receipt.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2))
print(json.dumps({k: rec[k] for k in ("cards_new_lesson", "expected", "green", "blue", "pink", "cards_tag_aula")}, ensure_ascii=False))
print("problemas:", problems[:6] or "nenhum")
if problems or rec["cards_new_lesson"] != plan["totais"]["cards"]:
    raise SystemExit("Readback divergente — ver receipt.json")
(HERE / "plan-aplicado.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1))
from nebli.cores_drive import depois_de_instalar
depois_de_instalar(A, HERE)
print("cores do Drive conferidas")
