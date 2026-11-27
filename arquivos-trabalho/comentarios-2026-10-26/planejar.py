"""Materializa cards previstos e confirma preservação dos índices/IDs, sem Anki."""
import json,re,copy
from pathlib import Path
R=Path(__file__).resolve().parent;O=R.parent/'qualidade-2026-10-25'
notes={n['noteId']:n for n in json.loads((R/'snapshot/notes.json').read_text())}
base=json.loads((R/'snapshot/cards.json').read_text());by={}
for card in base:by.setdefault(card['note'],[]).append(card)
changes={c['nid']:c for c in json.loads((R/'propostas.json').read_text())}
cards=[];removed=[];created=[]
for nid,c in changes.items():
 if c.get('retirar_por_duplicacao'):continue
 fields=copy.deepcopy(notes[nid]['fields'])
 after=dict(c['after'])
 if c.get('comentario_resolvido') and c['before'].get('NEBLI_Comentario') and 'CORRIGIDO, 26, 10, 26.' not in c['before']['NEBLI_Comentario']:
  after['NEBLI_Comentario']=c['before']['NEBLI_Comentario']+'<br>CORRIGIDO, 26, 10, 26.'
 for k,v in after.items():
  assert k in fields,(nid,k)
  fields[k]['value']=v
 c['after']=after
 expected={int(i)-1 for i in re.findall(r'\{\{c(\d+)::',fields.get('Text',{}).get('value',''))}
 old={x['ord']:x for x in by[nid]}
 for ord_ in sorted(expected):
  card=copy.deepcopy(old.get(ord_) or next(iter(old.values())))
  card['ord']=ord_;card['fields']=fields;card['question']='';card['answer']=''
  if ord_ not in old:
   card['cardId']=f'new-sibling-{nid}-{ord_}';card['predicted_new']=True;created.append(card['cardId'])
  cards.append(card)
 for ord_ in sorted(set(old)-expected):
  assert ord_ in c.get('aposentar_indices',[]),(nid,'órfão sem decisão',ord_)
  removed.append({'nid':nid,'ord':ord_,'cid':old[ord_]['cardId'],'destino':'suspenso, não apagado'})
source=json.loads((O/'novas-notas-preparadas.json').read_text())
css=next(c['css'] for c in base if c['modelName']=='NEBLI AnKing independente - v3')
for req in source:
 fields={k:{'value':v,'order':i} for i,(k,v) in enumerate(req['fields'].items())}
 for ord_ in sorted({int(i)-1 for i in re.findall(r'\{\{c(\d+)::',fields['Text']['value'])}):
  card={'cardId':f'new-source-{req["source_nid"]}-{ord_}','note':f'new-source-{req["source_nid"]}','ord':ord_,'fields':fields,'modelName':req['model'],'css':css,'deckName':'NEBLI::UC03::P1::Imunologia::'+('Reconhecimento imune inato' if '08-' in req['associacoes'][0]['lesson'] else 'Mecanismos efetores da resposta imune'),'question':'','answer':'','flags':4,'predicted_new':True}
  cards.append(card);created.append(card['cardId'])
(R/'cards-previstos.json').write_text(json.dumps(cards,ensure_ascii=False,indent=2))
(R/'propostas.json').write_text(json.dumps(list(changes.values()),ensure_ascii=False,indent=2))
(R/'indices.json').write_text(json.dumps({'novos':created,'aposentados':removed},ensure_ascii=False,indent=2))
print('faces previstas',len(cards),'novas',len(created),'índices aposentados',len(removed))
