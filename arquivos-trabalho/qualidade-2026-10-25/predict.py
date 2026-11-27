"""Materializa cards previstos, inclusive novos irmãos/cópias, sem coleção."""
import json,re,copy
from pathlib import Path
R=Path(__file__).resolve().parent
changes={c['nid']:c for c in json.loads((R/'correcoes-fechamento.json').read_text())}
notes={n['noteId']:n for n in json.loads((R/'snapshot/notes.json').read_text())}
original=json.loads((R/'snapshot/cards.json').read_text());by_n={}
for c in original:by_n.setdefault(c['note'],[]).append(c)
model_order=['Text','Extra','Lecture Notes','Missed Questions','Pathoma','Boards and Beyond','First Aid','Sketchy','Sketchy 2','Sketchy Extra','Picmonic','Pixorize','Physeo','Bootcamp','OME','Additional Resources','One by one','NEBLI_Comentario','NEBLI_Resposta','ankihub_id']
cards=[]
for nid,change in changes.items():
 if change.get('retirar_por_duplicacao'):continue
 fields=copy.deepcopy(notes[nid]['fields'])
 for k,v in change['before'].items():
  if k in fields:fields[k]['value']=v
 after=dict(change['after'])
 if change['comentario_resolvido']:
  after['NEBLI_Comentario']=change['before'].get('NEBLI_Comentario','')+'<br>CORRIGIDO, 26, 10, 26.'
 for k,v in after.items():
  if k in fields:fields[k]['value']=v
 change['after']=after
 ords={int(x)-1 for x in re.findall(r'\{\{c(\d+)::',fields.get('Text',{}).get('value',''))}
 old={c['ord']:c for c in by_n[nid]}
 for ord_ in sorted(ords):
  c=copy.deepcopy(old.get(ord_) or by_n[nid][0]);c['ord']=ord_;c['fields']=fields
  if ord_ not in old:c['cardId']=f'new-sibling-{nid}-{ord_}';c['predicted_new']=True
  c['question']='';c['answer']='';cards.append(c)
source=json.loads((R/'lacunas-p1-propostas.json').read_text());css=next(c['css'] for c in original if c['modelName']=='NEBLI AnKing independente - v3')
for req in source:
 fields={k:{'value':req['source_fields'].get(k,''),'order':i} for i,k in enumerate(model_order)}
 fields['NEBLI_Comentario']['value']='';fields['NEBLI_Resposta']['value']='';fields['ankihub_id']['value']=''
 if req.get('extra_correcao'):fields['Extra']['value']=req['extra_correcao']
 # Créditos de curadoria não fazem parte do enunciado; proveniência permanece no manifesto.
 fields['Extra']['value']=re.sub(r'<i><span[^>]*>Photo credit:.*?</span></i>','',fields['Extra']['value'],flags=re.S)
 req['fields']={k:v['value'] for k,v in fields.items()}
 for ord_ in sorted({int(x)-1 for x in re.findall(r'\{\{c(\d+)::',fields['Text']['value'])}):
  cards.append({'cardId':f'new-source-{req["source_nid"]}-{ord_}','note':f'new-source-{req["source_nid"]}','ord':ord_,'fields':fields,'modelName':req['model'],'css':css,'deckName':'NEBLI::UC03::P1::Imunologia::'+('Reconhecimento imune inato' if '08-' in req['associacoes'][0]['lesson'] else 'Mecanismos efetores da resposta imune'),'question':'','answer':'','flags':4,'predicted_new':True})
(R/'correcoes-preparadas.json').write_text(json.dumps(list(changes.values()),ensure_ascii=False,indent=2));(R/'novas-notas-preparadas.json').write_text(json.dumps(source,ensure_ascii=False,indent=2));(R/'cards-previstos.json').write_text(json.dumps(cards,ensure_ascii=False,indent=2))
print(len(cards),'faces de recuperação previstas;',sum(c.get('predicted_new',False) for c in cards),'novas; nada aplicado.')
