"""Grava as bandeiras que o apply deixou pendentes (editor do Anki aberto). Idempotente; rodar com o editor fechado."""
import json, sys
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki, escrita
J = Path(__file__).parent / 'journal.jsonl'
pend = {}
for l in J.read_text().splitlines():
    d = json.loads(l)
    if d.get('op') == 'bandeira-pendente': pend[d['card']] = d['flag']
    if d.get('op') == 'bandeira-gravada': pend.pop(d['card'], None)
A = Anki(); ok = falha = 0
with escrita(A, 'bc03-bandeiras', sync=False):
    for card, flag in pend.items():
        try:
            A("setSpecificValueOfCard", card=card, keys=["flags"], newValues=[flag], warning_check=True)
            ok += 1
            with J.open('a') as f: f.write(json.dumps({"op": "bandeira-gravada", "card": card, "flag": flag, "at": datetime.now(timezone.utc).isoformat()}) + "\n")
        except RuntimeError as e:
            if "Close the affected editor" not in str(e): raise
            falha += 1
print(f"gravadas {ok}; ainda pendentes {falha}")
