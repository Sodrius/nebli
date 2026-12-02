import json
from pathlib import Path
from nebli.decks import Anki
from nebli.rodada_comentarios import decks_destaques
from nebli.explicacoes import liked_cards
P=Path(__file__).parent;A=Anki()
itens=json.loads((P.parent/'novas-pendencias.json').read_text())
d=decks_destaques(A,itens)
cids=sorted({c for x in d.values() for c in x['cards']});cs=[]
for j in range(0,len(cids),300):cs+=A('cardsInfo',cards=cids[j:j+300])
nids=sorted({c['note'] for c in cs});ns=[]
for j in range(0,len(nids),150):ns+=A('notesInfo',notes=nids[j:j+150])
(P/'inventario-extra.json').write_text(json.dumps({'decks':d,'cards':cs,'notes':ns},ensure_ascii=False,indent=1))
(P/'gosteis-extra.json').write_text(json.dumps(liked_cards(verbose=False),ensure_ascii=False,indent=1))
print([(k,x['nome'],len(x['cards'])) for k,x in d.items()]);print(len(ns),'notas')
