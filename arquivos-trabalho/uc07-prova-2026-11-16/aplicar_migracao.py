"""Aplica plano-migracao.json numa janela curta de escrita.  python3 aplicar_migracao.py [--simular]"""
import json,sys,collections,time
from pathlib import Path
R=Path(__file__).resolve().parent; sys.path.insert(0,str(R.parents[1]))
from nebli.decks import Anki,escrita,em_tela
from nebli import rotulos
SIM="--simular" in sys.argv
A=Anki()
plano=json.load(open(R/"plano-migracao.json"))
TAG="NEBLI::uc07::prova-2026-11-16"; TAGM="NEBLI::uc07::kenhub-migrado-2026-11-16"
def multi(acts):
    for i in range(0,len(acts),250): A("multi",actions=acts[i:i+250])
def tela_livre(n=60):
    for _ in range(n):
        try: return em_tela(A)
        except RuntimeError as e:
            if "collection operation is active" not in str(e): raise
            time.sleep(20)
    raise SystemExit("Anki ocupado por 20 min; nada escrito")
def main():
    tela=tela_livre()
    P=[p for p in plano if p["nid"] not in tela]
    adiados=[p["nid"] for p in plano if p["nid"] in tela]
    cids=[c["cid"] for p in P for c in p["cards"]]
    antes={}
    for i in range(0,len(cids),500):
        for c in A("cardsInfo",cards=cids[i:i+500]): antes[c["cardId"]]={"deck":c["deckName"],"queue":c["queue"],"flags":c["flags"],"reps":c["reps"],"due":c["due"],"interval":c["interval"]}
    (R/"backup-antes-migracao.json").write_text(json.dumps({"adiados":adiados,"cards":antes},ensure_ascii=False))
    mover=collections.defaultdict(list)
    for p in P:
        if p["dest"]: mover[rotulos.arvore(p["dest"])]+= [c["cid"] for c in p["cards"]]
    des=[c["cid"] for p in P for c in p["cards"] if c["susp"] and not c["want_susp"]]
    sus=[c["cid"] for p in P for c in p["cards"] if not c["susp"] and c["want_susp"]]
    flg=[(c["cid"],c["want_flag"]) for p in P for c in p["cards"] if c["flag"]!=c["want_flag"]]
    print("adiados(tela):",adiados,"mover:",{k.split('::')[-1]:len(v) for k,v in mover.items()},"des:",len(des),"sus:",len(sus),"flags:",len(flg))
    if SIM: return
    t0=time.time()
    with escrita(A,"uc07-prova-migracao",sync=False):
        nomes={rotulos.canonical(n) for n in A("deckNames")}
        for dest in mover:
            if dest not in nomes:
                A("createDeck",deck=dest)
                pai="::".join(dest.split("::")[:-1]); conf=A("getDeckConfig",deck=pai)
                if conf: A("setDeckConfigId",decks=[dest],configId=conf["id"])
        for dest,cs in mover.items():
            for i in range(0,len(cs),500): A("changeDeck",cards=cs[i:i+500],deck=dest)
        nids=[p["nid"] for p in P]
        for i in range(0,len(nids),500): A("addTags",notes=nids[i:i+500],tags=TAG)
        mn=[p["nid"] for p in P if p["dest"]]
        for i in range(0,len(mn),500): A("addTags",notes=mn[i:i+500],tags=TAGM)
        if des: A("unsuspend",cards=des)
        if sus: A("suspend",cards=sus)
        multi([{"action":"setSpecificValueOfCard","params":{"card":c,"keys":["flags"],"newValues":[f],"warning_check":True}} for c,f in flg])
    print("janela de escrita: %.1fs"%(time.time()-t0))
    # conferência
    depois={}
    for i in range(0,len(cids),500):
        for c in A("cardsInfo",cards=cids[i:i+500]): depois[c["cardId"]]=c
    falhas=[]
    for p in P:
        for c in p["cards"]:
            L=depois[c["cid"]]; b=antes[c["cid"]]
            if (L["queue"]==-1)!=c["want_susp"]: falhas.append((c["cid"],"susp"))
            if L["flags"]!=c["want_flag"]: falhas.append((c["cid"],"flag"))
            if p["dest"] and rotulos.canonical(L["deckName"])!=rotulos.arvore(p["dest"]): falhas.append((c["cid"],"deck",L["deckName"]))
            if L["reps"]!=b["reps"] or L["interval"]!=b["interval"]: falhas.append((c["cid"],"historico"))
    (R/"aplicacao-migracao.json").write_text(json.dumps({"adiados":adiados,"falhas":falhas,"n":len(cids)},ensure_ascii=False))
    print("conferidos",len(cids),"falhas",len(falhas),falhas[:10])
main()
