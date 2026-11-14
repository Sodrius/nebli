"""Aplica bandeiras e posição na fila que o apply deixou pendentes porque havia um editor aberto no Anki de Davi."""
import json, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1])); sys.path.insert(0, str(HERE))
import apply as AP
from nebli.decks import Anki, escrita
A = Anki(); plan = AP.plan
order = {e["key"]: e for e in plan["entries"]}
pend = [json.loads(l) for l in (HERE / "journal.jsonl").read_text().splitlines() if '"pendente-editor"' in l]
feitos = {json.loads(l)["card"] for l in (HERE / "journal.jsonl").read_text().splitlines() if '"pendente-feito"' in l}
falta = [p for p in pend if p["card"] not in feitos and p["key"] in order]
ok = erro = 0
with escrita(A, f"{plan['short'].upper()} pendentes"):
    for p in falta:
        e = order[p["key"]]; ordc = A("cardsInfo", cards=[p["card"]])[0]["ord"]
        try:
            A("setSpecificValueOfCard", card=p["card"], keys=["flags"], newValues=[p["flag"]], warning_check=True)
            AP.set_due(A, p["card"], AP.BASE + e["order"] * 10 + ordc)
            AP.log(op="pendente-feito", key=p["key"], card=p["card"]); ok += 1
        except RuntimeError as err:
            if "Close the affected editor" not in str(err): raise
            erro += 1
print(f"feitos {ok}; ainda bloqueados pelo editor {erro}")
