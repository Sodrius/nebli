import json,sys
from pathlib import Path
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parents[1]))
from nebli.decks import Anki
from nebli.explicacoes import liked_cards
A=Anki();r=json.loads((P/'RODADA.json').read_text());d=r['decks_destaques']
ids=sorted({c for x in d.values() for c in x['cards']});cs=[]
for j in range(0,len(ids),300):cs+=A('cardsInfo',cards=ids[j:j+300])
nids=sorted({c['note'] for c in cs});ns=[]
for j in range(0,len(nids),150):ns+=A('notesInfo',notes=nids[j:j+150])
out=P/'destaques';out.mkdir(exist_ok=True)
(out/'inventario.json').write_text(json.dumps({'decks':d,'cards':cs,'notes':ns},ensure_ascii=False,indent=1))
likes=liked_cards(verbose=False)
(out/'gosteis.json').write_text(json.dumps(likes,ensure_ascii=False,indent=1))
print(len(d),'decks;',len(cs),'cards;',len(ns),'notes;',len(likes),'likes')
