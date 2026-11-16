"""Fase A: migração do Kenhub neuro para a UC07 + seleção pela prova (só planeja; não escreve)."""
import json,re,collections,html,unicodedata,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki
R=Path(__file__).resolve().parent
A=Anki()
d=json.load(open(R/"inventario.json")); cz=json.load(open(R/"cruzamento.json"))
AN="NEBLI::UC07::P1::Anatomia::"
T3=AN+"03 Medula, plexos, nervos, tronco encefálico, nervos cranianos e cerebelo::"
T4=AN+"04 Diencéfalo, núcleos da base, telencéfalo e irrigação::"
T6=AN+"06 Meninges, ventrículos e líquor::"
UNID={"01":AN+"01 Construção morfofuncional do sistema nervoso","02":AN+"01 Construção morfofuncional do sistema nervoso",
 **{k:T4+"02 Telencéfalo" for k in ("03","04","05","06","07","08","09")},"10":T4+"03 Núcleos da base",
 "11":AN+"07 Cortes seriados do SNC","12":AN+"07 Cortes seriados do SNC",
 **{k:T4+"01 Diencéfalo" for k in ("13","14","15","16","17")},"18":T3+"04 Cerebelo","19":T3+"04 Cerebelo",
 **{k:T3+"02 Tronco encefálico" for k in ("20","21","22")},"23":T6+"01 Meninges e seios","28":T6+"01 Meninges e seios",
 "24":T6+"03 Ventrículos","25":T6+"04 Líquor","26":T4+"04 Irrigação","27":T4+"04 Irrigação",
 **{k:T3+"01 Medula espinal" for k in ("29","30","31","32","33","34","35","50")},
 **{k:T3+"03 Nervos cranianos" for k in [str(i) for i in range(36,50)]},
 "51":"NEBLI::UC07::P1::Fisiologia::05 Sistemas neurovegetativos"}
def unidade(leaf):
    m=re.match(r"(\d\d) ",leaf)
    if m: return m.group(1)
    return {"Via coluna posterior-lemnisco medial":"34","Nervos oculomotor, troclear e abducente":"40"}[leaf]
ESC={"cerebelo":"18","estruturas-subcorticais":"13","introducao-ao-sistema-nervoso":"01","medula-espinal":"29",
 "meninges-ventriculos-e-liquor":"23","nervos-cranianos":"37","sistema-nervoso-periferico-e-autonomo":"51",
 "telencefalo-e-cortex-cerebral":"03","tronco-encefalico":"20","vascularizacao-do-encefalo":"26","vias-neurais":"34","aula":None}
def norm(s):
    s=html.unescape(re.sub(r"<[^>]+>"," ",s or "")); s=re.sub(r"\{\{c\d+::(.*?)(::[^}]*)?\}\}",r"\1",s)
    return re.sub(r"[^a-z0-9]+"," ",unicodedata.normalize("NFKD",s).encode("ascii","ignore").decode().lower()).strip()
img=lambda n:set(re.findall(r'src="([^"]+)"',n["fields"].get("Imagem","")))
ch=lambda n:{t for t in n["tags"] if t.startswith("NEBLI::chave::")}
U=d["uc07"]["notes"]
uimg=set().union(*[img(n) for n in U.values() if n["model"]=="NEBLI Kenhub IO v1"])
uch=set().union(*[ch(n) for n in U.values()])
utxt={norm(n["fields"].get("Text",""))[:90] for n in U.values() if "Text" in n["fields"]}
cards=collections.defaultdict(list)
for g in ("ref","reserva","uc07"):
    for c in d[g]["cards"]: cards[str(c["nid"])].append(c)
allc=[c["cid"] for v in cards.values() for c in v]
live={}
for i in range(0,len(allc),500):
    for c in A("cardsInfo",cards=allc[i:i+500]): live[c["cardId"]]=c
plano=[];motivos=collections.Counter()
reftxt=set()
for g in ("ref","reserva","uc07"):
    for nid,n in d[g]["notes"].items():
        io=n["model"]=="NEBLI Kenhub IO v1"
        ken="NEBLI::fonte::kenhub" in n["tags"] or "NEBLI::origem::Kenhub" in n["tags"]
        if not (io or ken): continue
        if any(re.search(r"retirado::(duplicacao|comentarios-2026-11-10|motivo::(repete|trocado|lacuna-generica))",t) for t in n["tags"]):
            motivos[(g,"retirado-dup")]+=1; continue
        dest=None
        if g!="uc07":
            if io and img(n)&uimg: motivos[(g,"io-ja-na-uc07")]+=1; continue
            if not io:
                t=norm(n["fields"].get("Text",""))[:90]
                if ch(n)&uch or t in utxt or (g=="reserva" and t in reftxt): motivos[(g,"txt-ja-na-uc07")]+=1; continue
                if g=="ref": reftxt.add(t)
            if g=="ref": u=unidade(cards[nid][0]["deck"].split("::")[-1])
            else:
                es=[t.split("::")[-1] for t in n["tags"] if t.startswith("NEBLI::escopo::")]
                u=ESC.get(es[0]) if es else None
                if not u: motivos[(g,"sem-escopo")]+=1; continue
            dest=UNID[u]
        cob = bool(cz["io"].get(nid,{}).get("hits")) if io else bool(cz["txt"].get(nid,{}).get("ok"))
        flag = 3 if io else 5
        cs=[]
        for c in cards[nid]:
            L=live.get(c["cid"]); 
            if not L: continue
            susp=L["queue"]==-1; reps=L["reps"]
            if cob: want_susp=False
            else: want_susp = not (reps>0 and not susp)   # não-cobrado: suspende, salvo o que Davi já estuda
            if susp and not want_susp and reps>0 and g=="uc07": want_susp=True; motivos[("uc07","suspenso-com-historico-mantido")]+=1
            cs.append({"cid":c["cid"],"susp":susp,"want_susp":want_susp,"reps":reps,"flag":L["flags"],
                       "want_flag": flag if L["flags"] in (0,3,4,5) else L["flags"]})
        plano.append({"nid":int(nid),"grp":g,"io":io,"cob":cob,"nome":n["fields"].get("Nome PT") or norm(n["fields"].get("Text",""))[:80],"dest":dest,"cards":cs})
        motivos[(g,"entra" if g!="uc07" else "ja-uc07")]+=1
json.dump(plano,open(R/"plano-migracao.json","w"),ensure_ascii=False,indent=0)
for k,v in sorted(motivos.items()): print(v,k)
cc=[c for p in plano for c in p["cards"]]
print("cards no plano",len(cc),"mover",sum(len(p["cards"]) for p in plano if p["dest"]))
print("dessuspender",sum(1 for c in cc if c["susp"] and not c["want_susp"]),"suspender",sum(1 for c in cc if not c["susp"] and c["want_susp"]),
      "ativos ao fim",sum(1 for c in cc if not c["want_susp"]),"bandeira",sum(1 for c in cc if c["flag"]!=c["want_flag"]))
print("ativos ao fim IO",sum(1 for p in plano if p["io"] for c in p["cards"] if not c["want_susp"]),"txt",sum(1 for p in plano if not p["io"] for c in p["cards"] if not c["want_susp"]))
print("por destino",collections.Counter(p["dest"].split("::")[-1] for p in plano if p["dest"]))
