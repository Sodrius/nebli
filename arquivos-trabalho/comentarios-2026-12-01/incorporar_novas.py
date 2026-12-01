import json,sys
from pathlib import Path
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parents[1]))
from nebli.decks import Anki
from nebli.rodada_comentarios import decks_destaques
r=json.loads((P/'RODADA.json').read_text());old={i['nid']:i for i in r['itens']};novas=json.loads((P/'novas-pendencias.json').read_text());A=Anki()
for n in A('notesInfo',notes=[i['nid'] for i in novas]):
 it=next(i for i in novas if i['nid']==n['noteId']);nid=n['noteId']; campos={k:v['value'] for k,v in n['fields'].items()}
 if nid in old:
  i=old[nid];i.update({k:v for k,v in it.items()});i['antes_campos']['NEBLI_Comentario']=campos.get('NEBLI_Comentario','');i['feedback_original']=campos.get('NEBLI_Comentario','')
 else:
  i=dict(it,antes_campos=campos,feedback_original=campos.get('NEBLI_Comentario',''),card=campos.get('Text','')[:300],aula=next((t[7:] for t in n['tags'] if t.startswith('NEBLI::2026-')),''),similares={'busca':'Inventário e triagem dos decks de origem nesta rodada; nova marca recebida antes da janela final.','nids':[x['nid'] for x in r['itens'][:10]],'corrigidos':[]},corrigido=False,reescrito=None,tab='')
  t=' '.join(i['tipos']);i['familia']='imagem' if 'imagem' in t else 'destaques' if 'destaques' in t else 'verso';base=next(x for x in r['itens'] if x['familia']==i['familia']);i['criterio_lateral']=base['criterio_lateral'];r['itens'].append(i)
 for k,v in decks_destaques(A,[i]).items():
  if k not in r['decks_destaques']:r['decks_destaques'][k]=v
(P/'RODADA.json').write_text(json.dumps(r,ensure_ascii=False,indent=1));print(len(r['itens']),'itens')
