from pathlib import Path
import json,sys,time
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parents[1]))
from nebli.decks import Anki
props=json.loads((P/'destaques/propostas-extra-virologia.json').read_text());q=json.loads((P/'etapa2/plano.json').read_text());A=Anki();ns=A('notesInfo',notes=[e['nid'] for e in props]);by={n['noteId']:n for n in ns}
for e in props:
 n=by[e['nid']];b={k:v['value'] for k,v in n['fields'].items()};fields=e.get('fields',e.get('campos',{}));conf=[k for k,v in e['antes_campos'].items() if b.get(k)!=v]
 if conf:q['falhas'].append({'nid':e['nid'],'conflito':conf});continue
 q['notas'][str(e['nid'])]={'fields':fields,'antes':b,'tags_antes':n['tags'],'cards':n['cards'],'remove_tags':[],'fechar':False}
(P/'etapa2/plano.json').write_text(json.dumps(q,ensure_ascii=False,indent=1));print(len(q['notas']),'notas;falhas',q['falhas']);print('Intervalo',round(time.time()-(P/'readback.json').stat().st_mtime))
