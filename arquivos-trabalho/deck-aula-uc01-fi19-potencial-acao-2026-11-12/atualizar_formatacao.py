"""Grava no Anki vivo as correções do conferente de formatação final (8 autorais) sem recriar notas (IDs e histórico preservados)."""
import base64, json, sys
from datetime import datetime, timezone
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1]))
from nebli.decks import Anki, escrita, em_tela
KEYS = json.loads((HERE / "chaves-formatacao.json").read_text())
plan = json.loads((HERE / "plan.json").read_text()); rec = json.loads((HERE / "receipt.json").read_text())
nid = {x["key"]: x["nid"] for x in rec["notes"]}
ent = {e["key"]: e for e in plan["entries"]}
call = Anki()
tela = set(em_tela(call) or [])
jr = (HERE / "journal.jsonl").open("a")
with escrita(call, "uc01-fi19 formatação final"):
    for k in KEYS:
        n = nid[k]
        if n in tela:
            print("adiado (em tela):", k); continue
        f = ent[k]["fields"]
        call("updateNoteFields", note={"id": n, "fields": {"Text": f["Text"], "Extra": f["Extra"]}})
        jr.write(json.dumps({"acao": "formatacao-final", "key": k, "nid": n, "at": datetime.now(timezone.utc).isoformat()}, ensure_ascii=False) + "\n")
        print("ok", k)
live = {x["noteId"]: x for x in call("notesInfo", notes=[nid[k] for k in KEYS])}
print("readback:", sum(live[nid[k]]["fields"]["Text"]["value"] == ent[k]["fields"]["Text"] for k in KEYS), "/", len(KEYS))
