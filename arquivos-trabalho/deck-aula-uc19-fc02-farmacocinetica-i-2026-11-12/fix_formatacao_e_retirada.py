"""UC19 02: grava as 3 correções da formatação final e retira (suspende com tag) ak-pgp-atp,
cujo conteúdo além do efluxo (resistência tumoral) a aula não deu (Davi, 12/11). Nada é apagado."""
import json,sys
sys.path.insert(0,"/Users/davisousa/NEBLI")
from pathlib import Path
from nebli.decks import escrita, em_tela
from nebli.anki_apply import call
R=Path(__file__).resolve().parent
plan=json.load(open(R/"plan.json")); rec=json.load(open(R/"receipt.json"))
nid={x["key"]:x["nid"] for x in rec["notes"]}; E={e["key"]:e for e in plan["entries"]}
keys=["c-fu","c-cyp2c19","c-idade"]; ret="ak-pgp-atp"; TAG="NEBLI::retirado::fora-da-aula-uc19-02"
live={n["noteId"]:n for n in call("notesInfo",notes=[nid[k] for k in keys])}
upd={k:{kk:E[k]["fields"][kk] for kk in ("Text","Extra") if kk in E[k]["fields"] and E[k]["fields"][kk]!=live[nid[k]]["fields"][kk]["value"]} for k in keys}
alvo={nid[k] for k in keys}|{nid[ret]}
tela=em_tela(call)
if tela and set(map(int,tela)) & alvo: sys.exit("nota em tela: não escrevo")
cards=call("findCards",query="nid:%d"%nid[ret])
with escrita(call,"UC19 02 formatação final + retirada"):
    for k,ch in upd.items():
        if ch: call("updateNoteFields",note={"id":nid[k],"fields":ch})
    call("addTags",notes=[nid[ret]],tags=TAG)
    call("suspend",cards=cards)
    with open(R/"journal.jsonl","a") as j:
        j.write(json.dumps({"op":"update-campos","motivo":"formatação final (revisor independente)","notas":{k:[nid[k],list(c)] for k,c in upd.items()}},ensure_ascii=False)+"\n")
        j.write(json.dumps({"op":"retirar","motivo":"Davi 12/11: não pode estar o que a aula não deu; efluxo da P-gp já em ak-pgp-local, resistência tumoral não foi dada","nota":nid[ret],"cards":cards,"tag":TAG},ensure_ascii=False)+"\n")
live={n["noteId"]:n for n in call("notesInfo",notes=[nid[k] for k in keys])}
print("campos ok", all(live[nid[k]]["fields"][kk]["value"]==E[k]["fields"][kk] for k in keys for kk in upd[k]), {k:list(v) for k,v in upd.items()})
print("suspenso", call("areSuspended",cards=cards))
