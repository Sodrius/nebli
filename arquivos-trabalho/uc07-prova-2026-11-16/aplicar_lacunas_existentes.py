import json,sys,time
from pathlib import Path
R=Path(__file__).resolve().parent; sys.path.insert(0,str(R.parents[1]))
from nebli.decks import Anki,escrita,em_tela
A=Anki(); SIM="--simular" in sys.argv
UC07=[1792346378696,1792341816055,1792697326995,1792338038064,1792332225227,1794790687038,1794790686989,1794790685914,1792332215675,
 1792351365006,1792425556885,1792348031994,1792329766616,1792329950086,1792329952140,1792340195338,1792329459767,1792343443853,1792697328803,
 1794421451968,1792347673417,1792347671869,1792338182686,1794421451773,1794421451774,1794421451630,1792346804871,1792350123966,1794495646616,
 1792447783666,1794245963907,1792447805013,1792341115260,1792346818692,1792439728501,1794245955089,1792329952836,1792328929113,1792350119360,
 1792345320950,1794421451629,1792447781192]
DIVIDIDOS=[1794421451770,1794421452248,1794491811543,1794491811442,1794421452400]
UC01=[1794534410053,1794534410559,1794534418509,1794534418758,1794561711260,1794534418004,1794561715659,1794561709559,1794561710610,1794534421185,
 1794534417434,1794534418256,1794561712209,1794561712460,1794534412383,1794561716334,1794532957759,1794532957510,1794532959359]
for d in DIVIDIDOS: UC07+=A("findNotes",query=f"tag:NEBLI::uc07::dividido-de::{d}")
notas=UC07+UC01
for _ in range(60):
    try: tela=em_tela(A); break
    except RuntimeError as e:
        if "collection operation" not in str(e): raise
        time.sleep(20)
cs=A("cardsInfo",cards=A("findCards",query="nid:"+",".join(map(str,notas))))
alvo=[c["cardId"] for c in cs if c["queue"]==-1 and c["reps"]==0 and c["note"] not in tela]
mantidos=[c["cardId"] for c in cs if c["queue"]==-1 and c["reps"]>0]
print("notas",len(notas),"cards a liberar",len(alvo),"suspensos com histórico mantidos",len(mantidos))
(R/"lacunas-existentes.json").write_text(json.dumps({"uc07":UC07,"uc01":UC01,"liberados":alvo,"mantidos":mantidos}))
if SIM: sys.exit()
with escrita(A,"uc07-prova-liberar-existentes",sync=False):
    A("unsuspend",cards=alvo)
    A("addTags",notes=notas,tags="NEBLI::uc07::prova-2026-11-16")
    A("addTags",notes=UC01,tags="NEBLI::uc07::assoc::prova-2026-11-16")
print("ainda suspensos:",sum(1 for c in A("cardsInfo",cards=alvo) if c["queue"]==-1))
