"""Instala NOVOS (novos_cards.py), libera suspensões nossas de itens cobrados e migra as artérias hipofisárias.  [--simular]"""
import json,sys,time,re,glob
from pathlib import Path
R=Path(__file__).resolve().parent; sys.path.insert(0,str(R.parents[1])); sys.path.insert(0,str(R))
import importlib, novos_cards; importlib.reload(novos_cards)
from novos_cards import NOVOS,ASSOC_UC03
from nebli.decks import Anki,escrita,em_tela
from nebli import rotulos
A=Anki(); SIM="--simular" in sys.argv
STYLE='style="display:block;width:100%;max-width:850px;height:auto;margin:12px auto"'
def livre():
    for _ in range(60):
        try: return em_tela(A)
        except RuntimeError as e:
            if "collection operation" not in str(e): raise
            time.sleep(20)
    raise SystemExit("Anki ocupado")
# suspensões nossas de cards cobrados (plano de migração) + tela coroide
p=json.load(open(R/"plano-migracao.json"))
logs=" ".join(open(f).read() for f in glob.glob(str(R.parents[0]/"uc07-*/aplicacao*.json"))+glob.glob(str(R.parents[0]/"deck-aula-uc07-*/*.json")))
lib=[c["cid"] for x in p for c in x["cards"] if x["grp"]=="uc07" and x["cob"] and c["susp"] and c["reps"]>0 and str(c["cid"]) in logs]
tela_cor=[c["cardId"] for c in A("cardsInfo",cards=A("findCards",query="nid:1792696998455")) if c["queue"]==-1 and str(c["cardId"]) in logs]
lib+=tela_cor
uc03=[c["cardId"] for c in A("cardsInfo",cards=A("findCards",query="nid:"+",".join(map(str,ASSOC_UC03)))) if c["queue"]==-1]
hip=A("findNotes",query='"deck:Referências::Referências Externas::Kenhub*" ("Nome PT:Artéria hipofisária superior" OR "Nome PT:Artéria hipofisária inferior")')
tela=livre()
print("novos",len(NOVOS),"liberar(nossos)",len(lib),"uc03",len(uc03),"hipofisárias",hip)
if SIM:
    for n in NOVOS: print(n["tipo"][:3],n["deck"].split("::")[-1],"|",re.sub("<[^>]+>","",n["text"])[:90])
    sys.exit()
criados=[]
with escrita(A,"uc07-prova-novos",sync=False):
    nomes={rotulos.canonical(x) for x in A("deckNames")}
    for n in NOVOS:
        d=rotulos.arvore(n["deck"])
        if d not in nomes:
            A("createDeck",deck=d); conf=A("getDeckConfig",deck="::".join(d.split("::")[:-1]))
            if conf: A("setDeckConfigId",decks=[d],configId=conf["id"])
            nomes.add(d)
        extra=n["extra"]+"<br><br>"+(f'<img src="{n["img"]}" {STYLE}>' if n.get("img") else "")
        tags=["NEBLI::uc07::prova-2026-11-16","NEBLI::uc07::novo-2026-11-16",f"NEBLI::origem::{'AnKing' if n['tipo']=='anking' else 'Autoral'}"]
        if n.get("src"): tags.append(f"NEBLI::anking-fonte::{n['src']}")
        nid=A("addNote",note={"deckName":d,"modelName":"NEBLI UC07 AnKing v1","fields":{"Text":n["text"],"Extra":extra},"tags":tags,"options":{"allowDuplicate":True}})
        cs=A("findCards",query=f"nid:{nid}")
        A("multi",actions=[{"action":"setSpecificValueOfCard","params":{"card":c,"keys":["flags"],"newValues":[4 if n["tipo"]=="anking" else 5],"warning_check":True}} for c in cs])
        criados.append(nid)
    if lib: A("unsuspend",cards=lib)
    if uc03: A("unsuspend",cards=uc03)
    A("addTags",notes=ASSOC_UC03,tags="NEBLI::uc07::assoc::prova-2026-11-16 NEBLI::uc07::prova-2026-11-16")
    if hip:
        hc=A("findCards",query="nid:"+",".join(map(str,hip)))
        A("changeDeck",cards=hc,deck=rotulos.arvore("NEBLI::UC07::P1::Anatomia::04 Diencéfalo, núcleos da base, telencéfalo e irrigação::04 Irrigação"))
        A("unsuspend",cards=hc); A("addTags",notes=hip,tags="NEBLI::uc07::prova-2026-11-16 NEBLI::uc07::kenhub-migrado-2026-11-16")
        A("multi",actions=[{"action":"setSpecificValueOfCard","params":{"card":c,"keys":["flags"],"newValues":[3],"warning_check":True}} for c in hc])
(R/"novos-instalados.json").write_text(json.dumps({"criados":criados,"liberados":lib,"uc03":uc03,"hipofisarias":hip}))
ok=all(n["fields"]["Text"]["value"]==x["text"] for n,x in zip(A("notesInfo",notes=criados),NOVOS))
print("criados",len(criados),"texto conferido",ok,"ainda suspensos liberados:",sum(1 for c in A("cardsInfo",cards=lib) if c["queue"]==-1) if lib else 0)
