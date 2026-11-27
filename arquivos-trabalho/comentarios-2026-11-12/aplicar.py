"""Janela protegida: aplica só propostas renderizadas e compara o vivo com o antes."""
import json,re,sys,hashlib,sqlite3,shutil,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki,escrita,em_tela,SYNC_PENDENTE
from nebli.rodada_comentarios import pendencias,fala_pendente
from nebli.qualidade_comentarios import organizador_adicional
P=Path(__file__).parent;A=Anki();D=json.loads((P/'propostas.json').read_text());R=json.loads((P/'RODADA.json').read_text());NEW=json.loads((P/'novas-notas.json').read_text());I={i['nid']:i for i in R['itens']};M=Path((P/'media-path.txt').read_text());B=P/'backup';B.mkdir(exist_ok=True)
def save(n,x):(P/n).write_text(json.dumps(x,ensure_ascii=False,indent=1))
assert not json.loads((P/'render-conferencia.json').read_text())['falhas']
for item in NEW:
 nid=item['parent_nid'];d=D[str(nid)];assert organizador_adicional(d['antes'],{**d['antes'],**d['fields']},NEW,nid)
prev=json.loads((P/'aplicacao.json').read_text())if(P/'aplicacao.json').exists()else{'aplicados':[]};done=set(prev['aplicados']);ids=sorted(int(k)for k in D if int(k)not in done);live=A('notesInfo',notes=ids);cards=A('cardsInfo',cards=[c for n in live for c in n['cards']]);beforecards={c['cardId']:c for c in cards};save('backup/notas.json',live);save('backup/cards.json',cards)
conf=[]
for n in live:
 d=D[str(n['noteId'])]
 for k in set(d['fields'])|{'NEBLI_Comentario'}:
  if n['fields'].get(k,{}).get('value','')!=d['antes'].get(k,''):conf.append([n['noteId'],k])
 if {t for t in n['tags']if t.startswith('NEBLI::comando::')}!={t for t in d['antes_tags']if t.startswith('NEBLI::comando::')}:conf.append([n['noteId'],'comandos'])
newpending=pendencias(A);save('pendencias-pre-aplicacao.json',newpending);uncovered=sorted(set(newpending)-set(I));save('conflitos.json',conf);assert not conf,conf;assert not uncovered,uncovered
if '--preflight'in sys.argv:print(len(live),'notas sem conflito;',len(cards),'cards; tela',em_tela(A));raise SystemExit
if not(B/'collection.anki2').exists():
 with sqlite3.connect('file:'+str(M.parent/'collection.anki2')+'?mode=ro',uri=True)as src,sqlite3.connect(B/'collection.anki2')as dst:src.backup(dst,pages=1024,sleep=.02)
protected=em_tela(A);expected={};newids=[];positive={1792713391529,1793199692880,1793875231450,1793986738340}
with escrita(A,'comentários12/11:figuras,exemplares e dois organizadores adicionais',sync=False):
 protected|=em_tela(A)
 chosen=[n for n in live if n['noteId']not in protected]
 refs={fn for n in chosen for v in D[str(n['noteId'])]['fields'].values()for fn in re.findall('src="([^"]+)"',v)}
 refs.update(fn for i in NEW if i['parent_nid']not in protected for fn in i.get('images',[]))
 for fn in refs:
  src=P/'img'/fn
  if not src.exists():continue
  dst=M/fn
  if dst.exists():assert hashlib.sha256(src.read_bytes()).digest()==hashlib.sha256(dst.read_bytes()).digest(),fn
  else:shutil.copyfile(src,dst)
 for item in NEW:
  if item['parent_nid']in protected:continue
  found=A('findNotes',query='tag:'+item['key']);parent=next((n for n in live if n['noteId']==item['parent_nid']),None)
  if parent is None:parent=A('notesInfo',notes=[item['parent_nid']])[0]
  pc=A('cardsInfo',cards=parent['cards']);extra=item['extra']+'<br><br>'+''.join('<img src="'+fn+'" style="width:100%;height:auto!important;max-height:none!important">'for fn in item.get('images',[]));fields={'Text':item['text'],'Extra':extra}
  if not found:
   tags=[t for t in parent['tags']if t.startswith('NEBLI::2026-')]+[item['key'],'NEBLI::origem::Autoral','NEBLI::escopo::aula','NEBLI::run::comentarios-20261112']
   found=A('addNotes',notes=[{'deckName':pc[0]['deckName'],'modelName':parent['modelName'],'fields':fields,'tags':tags,'options':{'allowDuplicate':False}}]);assert found[0],found
   note=A('notesInfo',notes=found)[0]
   if all(c['queue']==-1 for c in pc):A('suspend',cards=note['cards'])
   for cid in note['cards']:A('setSpecificValueOfCard',card=cid,keys=['flags'],newValues=[pc[0]['flags']],warning_check=True)
  after=A('notesInfo',notes=found)[0];assert all(after['fields'][k]['value']==v for k,v in fields.items());newids+=found
 for n in chosen:
  nid=n['noteId'];fs=dict(D[str(nid)]['fields']);comment=n['fields'].get('NEBLI_Comentario',{}).get('value','')
  if nid in I and fala_pendente(comment):fs['NEBLI_Comentario']=comment+'<br>'+('VISTO'if nid in positive else'CORRIGIDO')+',12,11,26.'
  expected[nid]=fs
 actions=[{'action':'updateNoteFields','params':{'note':{'id':nid,'fields':fs}}}for nid,fs in expected.items()if fs]
 commands={}
 for n in chosen:
  tags=tuple(t for t in n['tags']if t.startswith('NEBLI::comando::'))
  if tags:commands.setdefault(tags,[]).append(n['noteId'])
 for tags,nids in commands.items():actions.append({'action':'removeTags','params':{'notes':nids,'tags':' '.join(tags)}})
 start=time.monotonic();out=A('multi',actions=actions);assert all(x is None or x is True or isinstance(x,dict)and not x.get('error')for x in out),out
 read=A('notesInfo',notes=list(expected));save('readback.json',read)
 for n in read:
  assert all(n['fields'][k]['value']==v for k,v in expected[n['noteId']].items()),n['noteId']
 after=A('cardsInfo',cards=[c for n in read for c in n['cards']]);fresh=[]
 for c in after:
  old=beforecards.get(c['cardId'])
  if old:
   assert c['flags']==old['flags']and c['reps']>=old['reps']and c['lapses']>=old['lapses'],c['cardId']
   assert c['queue']==old['queue']or c['reps']>old['reps'],c['cardId']
  else:
   fresh.append(c['cardId']);siblings=[v for v in beforecards.values()if v['note']==c['note']]
   if siblings and all(s['queue']==-1 for s in siblings):A('suspend',cards=[c['cardId']])
   if siblings:A('setSpecificValueOfCard',card=c['cardId'],keys=['flags'],newValues=[siblings[0]['flags']],warning_check=True)
 done.update(expected);save('aplicacao.json',{'aplicados':sorted(done),'protegidos':sorted(protected.intersection(map(int,D))),'novas_notas':newids,'novos_irmaos':fresh,'exclusoes':0,'escrita_segundos':round(time.monotonic()-start,2),'cards_antes':len(cards)})
for it in R['itens']:
 if it['nid']in done:it['corrigido']=True
if not em_tela(A):A('sync');SYNC_PENDENTE.unlink(missing_ok=True);R['sync']=True
(P/'RODADA.json').write_text(json.dumps(R,ensure_ascii=False,indent=1));print(len(done),'notas conferidas;',len(newids),'notas novas;',len(fresh),'irmão novo; sync',R['sync'])
