"""Reusa só versões pedagógicas idênticas; gera explicação nova quando o conteúdo muda."""
import json,copy,re,sqlite3,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
from nebli import explicacoes as e
from nebli.contexto_tab import index
R=Path(__file__).resolve().parent;O=R.parent/'qualidade-2026-10-25';folder=R/'tabs-incrementais';folder.mkdir(exist_ok=True)
cards=json.loads((R/'cards-previstos.json').read_text());context=index();sources={x['source_nid']:x for x in json.loads((O/'novas-notas-preparadas.json').read_text())};snapshot={c['cardId']:c for c in json.loads((R/'snapshot/cards.json').read_text())}
old_payload={x['id']:x for x in json.loads((O/'tabs-payloads-finais.json' if (O/'tabs-payloads-finais.json').exists() else O/'tabs/primeira-tabs-payloads.json').read_text())};old_results=json.loads((O/'tabs-finais.json' if (O/'tabs-finais.json').exists() else O/'tabs-preparados.json').read_text())
db=sqlite3.connect('file:'+str(O/'tab-cache-before.sqlite')+'?mode=ro&immutable=1',uri=True);cached={str(x[0]):{'hash':x[1],'status':x[2],'texto':x[3],'modelo':x[4]} for x in db.execute('select card_id,hash,status,texto,modelo from explicacoes')};db.close()
def signature(payload):return {k:v for k,v in payload.items() if k not in ('id',)}
def text_key(c):
 return [e.plain(c['fields'].get(k,{}).get('value','')) for k in ('Text','Extra')]+[c['ord']]
results={};meta={};todo=[];payloads=[]
for c in cards:
 q=copy.deepcopy(c)
 if str(q['note']).startswith('new-source-'):q['note']=sources[int(str(q['note']).rsplit('-',1)[1])]['old_nid']
 p,digest,_=e.item(None,q,contexto=context);cid=p['id'];payloads.append(p);meta[cid]={'hash':digest,'note':c['note'],'ord':c['ord']}
 old=old_results.get(cid,{})
 if (cid in old_payload and signature(p)==signature(old_payload[cid]) and old.get('status')=='ok' and not e.problema_estilo(old.get('texto'))):
  results[cid]=old;meta[cid]['metodo']='gerado nesta revisão, payload pedagógico idêntico';continue
 base=snapshot.get(c['cardId']);existing=cached.get(cid,{})
 if base and text_key(base)==text_key(c) and existing.get('status')=='ok' and existing.get('texto') and not e.problema_estilo(existing['texto']):
  fields=[f['value'] for f in sorted(base['fields'].values(),key=lambda x:x['order'])]
  if existing.get('hash')==e.card_hash(fields,base['ord']):
   results[cid]={'status':'ok','texto':existing['texto']};meta[cid]['metodo']='revalidado: somente imagem/HTML; conteúdo e alvo idênticos; texto anterior preservado';continue
 todo.append(p)
system=e.STYLE.read_text()+'\n\nUse planejamento como intenção, não fonte científica. Explique o mecanismo com qualificação correta; três parágrafos autossuficientes. Se algum trecho do enunciado for cientificamente incompatível com fonte, retorne revisar com razão específica. O tamanho acompanha o assunto, sem preencher com detalhes laterais.'
chunks=[todo[i:i+12] for i in range(0,len(todo),12)]
print(len(results),'Tabs reaproveitados com critério explícito;',len(todo),'a gerar.',flush=True)
def generate(chunk):
 fingerprint=hashlib.sha256((system+json.dumps(chunk,sort_keys=True,ensure_ascii=False)).encode()).hexdigest();path=folder/(fingerprint+'.json')
 if path.exists():return json.loads(path.read_text())
 result,_=e.codex_cli(system,chunk)
 if set(result)!={x['id'] for x in chunk}:raise RuntimeError('Lote incompleto ou com IDs extras')
 path.write_text(json.dumps(result,ensure_ascii=False,indent=2));return result
with ThreadPoolExecutor(max_workers=2) as pool:
 for f in as_completed([pool.submit(generate,x) for x in chunks]):
  batch=f.result();results.update(batch)
  for cid in batch:meta[cid]['metodo']='gerado para conteúdo corrigido'
  print(len(results),'/',len(cards),'preparados',flush=True)
problems=[]
for cid,x in results.items():
 issue=e.problema_estilo(x.get('texto')) if x.get('status')=='ok' else x.get('motivo','sem status')
 if issue:problems.append({'id':cid,'problema':issue})
(R/'tabs-finais.json').write_text(json.dumps(results,ensure_ascii=False,indent=2));(R/'tabs-finais-meta.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2));(R/'tabs-finais-problemas.json').write_text(json.dumps(problems,ensure_ascii=False,indent=2));(R/'tabs-payloads-finais.json').write_text(json.dumps(payloads,ensure_ascii=False,indent=2));print('Concluído, problemas',len(problems),flush=True)
