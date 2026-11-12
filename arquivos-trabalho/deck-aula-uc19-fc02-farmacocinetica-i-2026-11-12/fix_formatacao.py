import json,sys,time
sys.path.insert(0,"/Users/davisousa/NEBLI")
from pathlib import Path
from nebli.decks import escrita, em_tela
from nebli.anki_apply import call
R=Path("/Users/davisousa/NEBLI/arquivos-trabalho/deck-aula-uc19-fc02-farmacocinetica-i-2026-11-12")
plan=json.load(open(R/"plan.json")); rec=json.load(open(R/"receipt.json"))
nid={x["key"]:x["nid"] for x in rec["notes"]}; E={e["key"]:e for e in plan["entries"]}
keys=["c-fu","c-cyp2c19","c-idade"]
for t in range(60):
    try:
        tela=em_tela(call); break
    except RuntimeError as e:
        if "collection operation" not in str(e): raise
        time.sleep(30)
else: sys.exit("Anki ocupado por 30 min")
live={n["noteId"]:n for n in call("notesInfo",notes=[nid[k] for k in keys])}
upd={k:{kk:E[k]["fields"][kk] for kk in ("Text","Extra") if kk in E[k]["fields"] and E[k]["fields"][kk]!=live[nid[k]]["fields"][kk]["value"]} for k in keys}
alvo={nid[k] for k in keys}
if tela and set(map(int,tela)) & alvo: sys.exit("nota em tela: não escrevo")
with escrita(call,"UC19 02 formatação final"):
    for k,ch in upd.items():
        if ch: call("updateNoteFields",note={"id":nid[k],"fields":ch})
    with open(R/"journal.jsonl","a") as j:
        j.write(json.dumps({"op":"update-campos","motivo":"formatação final: formatação final (revisor independente)","notas":{k:[nid[k],list(c)] for k,c in upd.items()}},ensure_ascii=False)+"\n")
live={n["noteId"]:n for n in call("notesInfo",notes=[nid[k] for k in keys])}
print("ok", all(live[nid[k]]["fields"][kk]["value"]==E[k]["fields"][kk] for k in keys for kk in upd[k]), upd.keys())
