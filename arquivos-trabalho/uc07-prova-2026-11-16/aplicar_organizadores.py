import json,sys,re,time
from pathlib import Path
R=Path(__file__).resolve().parent; sys.path.insert(0,str(R.parents[1])); sys.path.insert(0,str(R))
from nebli.decks import Anki,escrita,em_tela
from nebli import rotulos
from organizadores_divisao import DIV
SIM="--simular" in sys.argv; A=Anki()
def livre():
    for _ in range(60):
        try: return em_tela(A)
        except RuntimeError as e:
            if "collection operation" not in str(e): raise
            time.sleep(20)
    raise SystemExit("Anki ocupado")
tela=livre()
info={n["noteId"]:n for n in A("notesInfo",notes=list(DIV))}
plano=[]
for nid,pecas in DIV.items():
    if nid in tela: print("adiado (tela)",nid); continue
    n=info[nid]; cs=A("cardsInfo",cards=A("findCards",query=f"nid:{nid}"))
    deck=rotulos.canonical(cs[0]["deckName"]); ativo=any(c["queue"]!=-1 for c in cs)
    flag=next((c["flags"] for c in cs if c["flags"] in (3,4,5)),5)
    tags=[t for t in n["tags"] if not t.startswith("NEBLI::retirado")]+["NEBLI::uc07::organizador-dividido-2026-11-16",f"NEBLI::uc07::dividido-de::{nid}"]
    plano.append({"nid":nid,"modelo":n["modelName"],"deck":deck,"ativo":ativo,"flag":flag,"tags":tags,
                  "extra":n["fields"]["Extra"]["value"],"pecas":pecas,"cards_antigos":[c["cardId"] for c in cs]})
(R/"organizadores-plano.json").write_text(json.dumps({"plano":plano,"antes":[info[p["nid"]] for p in plano]},ensure_ascii=False,indent=1))
print(len(plano),"organizadores;",sum(len(p["pecas"]) for p in plano),"notas novas;",sum(p["ativo"] for p in plano),"ativos")
if SIM: sys.exit()
novos={}
with escrita(A,"uc07-organizadores-3-lacunas",sync=False):
    for p in plano:
        ids=[]
        for t in p["pecas"]:
            nid=A("addNote",note={"deckName":p["deck"],"modelName":p["modelo"],"fields":{"Text":t,"Extra":p["extra"]},
                                  "tags":p["tags"],"options":{"allowDuplicate":True}})
            ids.append(nid)
        novos[p["nid"]]=ids
        cs=A("findCards",query="nid:"+",".join(map(str,ids)))
        A("multi",actions=[{"action":"setSpecificValueOfCard","params":{"card":c,"keys":["flags"],"newValues":[p["flag"]],"warning_check":True}} for c in cs])
        if not p["ativo"]: A("suspend",cards=cs)
        A("suspend",cards=p["cards_antigos"]); A("addTags",notes=[p["nid"]],tags="NEBLI::retirado::organizador-3-lacunas-2026-11-16")
(R/"organizadores-aplicacao.json").write_text(json.dumps(novos))
# conferência
falhas=[]
for p in plano:
    for nid,t in zip(novos[p["nid"]],p["pecas"]):
        n=A("notesInfo",notes=[nid])[0]
        if n["fields"]["Text"]["value"]!=t: falhas.append((nid,"texto"))
    if any(c["queue"]!=-1 for c in A("cardsInfo",cards=p["cards_antigos"])): falhas.append((p["nid"],"antigo ativo"))
print("novas notas",sum(len(v) for v in novos.values()),"falhas",falhas)
