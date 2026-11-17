"""Janela final, idempotente e comparada ao vivo. Executar só depois da preparação."""
import base64,json,re,sqlite3,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki,em_tela,escrita,SYNC_PENDENTE
from nebli.revisao_feedback import conferir,comandos_cumpridos

R=Path(__file__).resolve().parent
A=Anki();props=json.loads((R/'propostas.json').read_text());reviews=json.loads((R/'revisoes-preparadas.json').read_text())
rod=json.loads((R/'RODADA.json').read_text());itens={i['nid']:i for i in rod['itens']}
receipt_path=R/'aplicacao.json'
rec=json.loads(receipt_path.read_text()) if receipt_path.exists() else {'aplicados':[],'novos':{},'pendentes':[],'orfaos_suspensos':[]}
def save():receipt_path.write_text(json.dumps(rec,ensure_ascii=False,indent=1))
def fields(n):return {k:v['value'] for k,v in n['fields'].items()}
def check(p,n):
 live=fields(n)
 conflict=[k for k in p['campos'] if live.get(k) not in [p['antes'].get(k),p['depois'].get(k)]]
 # Também detecta edição de contexto por outro executor, mesmo em campo não escrito.
 conflict += [k for k in p['antes'] if k not in p['campos'] and live.get(k)!=p['antes'][k]]
 if conflict:raise RuntimeError(f'{p["nid"]}: edição concorrente em {conflict}; preservar e reconciliar')
 return live

metrics=json.loads((R/'render-metricas.json').read_text())
assert len(metrics)>=500 and not any(m['overflow'] or any(not i['loaded'] for i in m['images']) for m in metrics)
for p in props:
 it=itens.get(p['nid'])
 if it and it['reescrito']:assert not conferir({k:v for k,v in p['depois'].items() if k in ['Text','Extra']},reviews[str(p['nid'])])
 if it:assert not comandos_cumpridos(p['antes'],p['depois'],list(it['comandos_evidencias']),it['comandos_evidencias'])

live={n['noteId']:n for n in A('notesInfo',notes=[p['nid'] for p in props])}
for p in props:check(p,live[p['nid']])
backup=R/'backup-collection-antes.anki2'
if not backup.exists():
 source=Path('/Users/davisousa/Library/Application Support/Anki2/User 1/collection.anki2')
 with sqlite3.connect(source.as_uri()+'?mode=ro',uri=True) as src,sqlite3.connect(backup) as dst:src.backup(dst)
if not (R/'backup-notas-final.json').exists():
 (R/'backup-notas-final.json').write_text(json.dumps(list(live.values()),ensure_ascii=False,indent=1))
cards=A('cardsInfo',cards=[c for n in live.values() for c in n['cards']]);by_note={}
for c in cards:by_note.setdefault(c['note'],[]).append(c)
if not (R/'backup-cards-final.json').exists():
 (R/'backup-cards-final.json').write_text(json.dumps(cards,ensure_ascii=False,indent=1))

with escrita(A,'Comentários e QWER 17/11 — aplicação final',sync=False):
 rec['pendentes']=[]
 # Upload apenas dos arquivos efetivamente referidos nos campos finais.
 assets={s for p in props for s in re.findall(r'<img[^>]+src=["\x27]([^"\x27]+)',' '.join(p['depois'].values()),re.I) if (R/'img'/s).exists()}
 for s in sorted(assets):A('storeMediaFile',filename=s,data=base64.b64encode((R/'img'/s).read_bytes()).decode())
 css=A('modelStyling',modelName='NEBLI Kenhub IO v1')['css']
 if not (R/'backup-io-css-final.txt').exists():(R/'backup-io-css-final.txt').write_text(css)
 addon=(R/'io-css-proposto.txt').read_text()
 tela=em_tela(A)
 if tela:
  models=A('notesInfo',notes=list(tela))
  if any(n['modelName']=='NEBLI Kenhub IO v1' for n in models):raise RuntimeError('Modelo IO em tela; aguardar antes de alterar CSS')
 if addon not in css:A('updateModelStyling',model={'name':'NEBLI Kenhub IO v1','css':css+addon})
 rec['css_aplicado']=True;save()
 for p in props:
  nid=p['nid']
  if nid in em_tela(A):rec['pendentes'].append({'nid':nid,'motivo':'nota e irmãos em tela'});save();continue
  n=A('notesInfo',notes=[nid])[0];actual=check(p,n)
  content={k:v for k,v in p['campos'].items() if k!='NEBLI_Comentario' and actual.get(k)!=v}
  if content:A('updateNoteFields',note={'id':nid,'fields':content})
  read=fields(A('notesInfo',notes=[nid])[0])
  assert all(read.get(k)==v for k,v in content.items()),nid
  # O marcador e os comandos vêm somente depois da conferência do conteúdo.
  if nid in em_tela(A):rec['pendentes'].append({'nid':nid,'motivo':'entrou em tela antes do fechamento'});save();continue
  if 'NEBLI_Comentario' in p['campos'] and read.get('NEBLI_Comentario')!=p['depois']['NEBLI_Comentario']:
   A('updateNoteFields',note={'id':nid,'fields':{'NEBLI_Comentario':p['depois']['NEBLI_Comentario']}})
  done=[t for t in n['tags'] if t.startswith('NEBLI::comando::') and t in p['tags_antes']]
  if nid in itens and itens[nid]['fala'] and 'NEBLI_comentario::pendente' in n['tags']:done.append('NEBLI_comentario::pendente')
  if done:A('removeTags',notes=[nid],tags=' '.join(done))
  # Nunca apagar cartões vazios: conservar IDs e revisões, retirar apenas os
  # índices que esta própria reescrita tornou obsoletos.
  if 'Text' in p['campos']:
   old={int(i) for i in re.findall(r'{{c(\d+)::',p['antes'].get('Text',''))}
   new={int(i) for i in re.findall(r'{{c(\d+)::',p['depois'].get('Text',''))}
   orphan=[c['cardId'] for c in by_note[nid] if c['ord']+1 in old-new and c['queue']!=-1]
   if orphan:
    A('suspend',cards=orphan);rec['orfaos_suspensos']+= [c for c in orphan if c not in rec['orfaos_suspensos']]
  if p['opcoes'].get('dessuspender'):
   valid={int(i) for i in re.findall(r'{{c(\d+)::',p['depois'].get('Text',''))}
   targets=[c['cardId'] for c in by_note[nid] if c['queue']==-1 and c['ord']+1 in valid]
   if targets:A('unsuspend',cards=targets)
  if nid not in rec['aplicados']:rec['aplicados'].append(nid)
  save()

 for novo in json.loads((R/'novos.json').read_text()):
  key=novo['key'];tag='NEBLI::author::feedback-1711-'+key
  found=A('findNotes',query='tag:'+tag)
  if found:rec['novos'][key]=found[0];continue
  parent=A('notesInfo',notes=[novo['parent']])[0]
  if novo['parent'] in em_tela(A):rec['pendentes'].append({'novo':key,'motivo':'pai em tela'});continue
  pcs=A('cardsInfo',cards=parent['cards']);deck=pcs[0]['deckName']
  tags=[t for t in parent['tags'] if t.startswith('NEBLI::2026-')]
  if key=='citocinas-ativacao':tags=[t for t in tags if 'imunologia-45' in t]
  tags += [tag,'NEBLI::origem::Autoral','NEBLI::escopo::aula','NEBLI::run::comentarios-20261117']
  nid=A('addNote',note={'deckName':deck,'modelName':'NEBLI AnKing independente - v3','fields':{'Text':novo['text'],'Extra':novo['extra']},'tags':tags,'options':{'allowDuplicate':False}})
  rec['novos'][key]=nid;save()
  n=A('notesInfo',notes=[nid])[0]
  assert n['fields']['Text']['value']==novo['text'] and n['fields']['Extra']['value']==novo['extra']
  if all(c['queue']==-1 for c in pcs):A('suspend',cards=n['cards'])
  for c in n['cards']:A('setSpecificValueOfCard',card=c,keys=['flags'],newValues=[3],warning_check=True)
 save()

# Conferência final completa, incluindo preservação de comentários e tags pessoais.
readback=A('notesInfo',notes=rec['aplicados']+list(rec['novos'].values()))
(R/'readback.json').write_text(json.dumps(readback,ensure_ascii=False,indent=1))
index={n['noteId']:n for n in readback}
for p in props:
 nid=p['nid']
 if nid not in rec['aplicados']:continue
 got=index[nid];assert all(got['fields'][k]['value']==v for k,v in p['campos'].items()),nid
 personal=[t for t in p['tags_antes'] if not t.startswith('NEBLI::comando::') and t!='NEBLI_comentario::pendente']
 assert set(personal)<=set(got['tags']),nid
 if nid in itens:
  itens[nid]['conteudo_corrigido']=True
  itens[nid]['corrigido']=True if nid!=1792328896320 else 'pendente: conteúdo e IO corrigidos; bandeira vermelha preservada, pois histórico anterior à marcação não foi encontrado'
rod['novos']=rec['novos'];rod['similares_corrigidos']=[1791780576172,1791780601643,1791780603148,1791780606400]
if not em_tela(A):A('sync');rod['sync']=True;SYNC_PENDENTE.unlink(missing_ok=True)
else:rod['sync']=False;SYNC_PENDENTE.write_text('Comentários 17/11: sync pendente por revisão em curso')
(R/'RODADA.json').write_text(json.dumps(rod,ensure_ascii=False,indent=1));save()
print(json.dumps({'aplicados':len(rec['aplicados']),'novos':rec['novos'],'pendentes':rec['pendentes'],'sync':rod['sync']},ensure_ascii=False))
