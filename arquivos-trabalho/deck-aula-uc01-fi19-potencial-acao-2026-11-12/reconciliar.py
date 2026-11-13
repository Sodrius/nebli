"""Reconcilia a aula 19 já instalada com o plano final (revisor + formatação): atualiza campos e bandeiras das notas
existentes sem recriá-las, cria as notas novas e retira (suspende com tag, sem apagar) a que saiu do plano."""
import base64, json, sys
from datetime import datetime, timezone
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1]))
import apply as AP  # constantes e set_due do apply desta corrida (não executa main)
from nebli.decks import Anki, escrita, em_tela
A = Anki(); plan = AP.plan
rec = json.loads((HERE / "receipt.json").read_text()); nid = {x["key"]: x["nid"] for x in rec["notes"]}
ent = {e["key"]: e for e in plan["entries"]}
jr = (HERE / "journal.jsonl").open("a")
log = lambda **k: jr.write(json.dumps({**k, "at": datetime.now(timezone.utc).isoformat()}, ensure_ascii=False) + "\n")
import time
for _i in range(60):
    try:
        tela = set(em_tela(A) or []); break
    except RuntimeError:
        time.sleep(15)
else:
    raise SystemExit("Anki ocupado por 15 min; nada escrito")
with escrita(A, "uc01-fi19 reconciliar"):
    for name, rel in plan["media"].items():
        if not A("retrieveMediaFile", filename=name):
            A("storeMediaFile", filename=name, data=base64.b64encode((HERE / rel).read_bytes()).decode())
    for k, e in ent.items():
        if k in nid:
            n = nid[k]
            if n in tela: print("adiado (em tela)", k); continue
            live = A("notesInfo", notes=[n])[0]["fields"]
            novos = {f: v for f, v in e["fields"].items() if f in live and live[f]["value"] != v}
            if novos:
                A("updateNoteFields", note={"id": n, "fields": novos}); log(op="reconciliar-campos", key=k, nid=n, campos=sorted(novos))
            cards = A("cardsInfo", cards=A("findCards", query=f"nid:{n}"))
            for c in cards:
                flag = next((x["flag"] for x in e["cards"] if x["ord"] == c["ord"]), None)
                if flag and c["flags"] in (0, 3, 4, 5) and c["flags"] != flag:
                    A("setSpecificValueOfCard", card=c["cardId"], keys=["flags"], newValues=[flag], warning_check=True)
        else:
            n = A("addNote", note={"deckName": AP.DECK, "modelName": e["model"], "fields": e["fields"], "tags": e["tags"], "options": {"allowDuplicate": True}})
            log(op="addNote", key=k, nid=n); rec["notes"].append({"key": k, "nid": n}); print("criada", k, n)
            for c in A("cardsInfo", cards=A("findCards", query=f"nid:{n}")):
                flag = next(x["flag"] for x in e["cards"] if x["ord"] == c["ord"])
                A("setSpecificValueOfCard", card=c["cardId"], keys=["flags"], newValues=[flag], warning_check=True)
                AP.set_due(A, c["cardId"], AP.BASE + e["order"] * 10 + c["ord"])
    for k in [k for k in nid if k not in ent]:
        n = nid[k]; cards = A("findCards", query=f"nid:{n}")
        A("suspend", cards=cards); A("addTags", notes=[n], tags="NEBLI::retirado::substituido-no-plano-fi19")
        log(op="retirar", key=k, nid=n, motivo="substituído pelo organizador bloqueadores (revisor)"); print("retirada", k, n)
        rec.setdefault("retirados", []).append({"key": k, "nid": n})
    rec["notes"] = [x for x in rec["notes"] if x["key"] in ent]
    rec["selection_hash"] = plan["selection_hash"]
(HERE / "receipt.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1))
print("ok")
