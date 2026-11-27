"""Aplicação autorizada, depois da preparação integral. Reexecutável sem regravar concluídos."""
import json,re,sys,sqlite3,hashlib,time,shutil
from pathlib import Path
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki,escrita,em_tela,SYNC_PENDENTE
from nebli.rodada_comentarios import pendencias,fala_pendente
P=Path(__file__).parent;A=Anki();D=json.loads((P/'propostas.json').read_text());R=json.loads((P/'RODADA.json').read_text());I={i['nid']:i for i in R['itens']};B=P/'backup';B.mkdir(exist_ok=True);M=Path(Path('arquivos-trabalho/comentarios-2026-11-08/media-path.txt').read_text().strip())
def save(name,x):(P/name).write_text(json.dumps(x,ensure_ascii=False,indent=1))
assert not json.loads((P/'render-conferencia.json').read_text())['falhas']
prev=json.loads((P/'aplicacao.json').read_text())if(P/'aplicacao.json').exists()else{'aplicados':[]};done=set(prev['aplicados']);ids=sorted(int(k)for k in D if int(k)not in done)
new=pendencias(A);uncovered=sorted(set(new)-set(I));save('pendencias-pre-aplicacao.json',new)
assert not uncovered,('Novos pedidos precisam leitura antes de escrever',uncovered)
live=[]
for k in range(0,len(ids),400):live+=A('notesInfo',notes=ids[k:k+400])
cs=A('cardsInfo',cards=[c for n in live for c in n['cards']]);save('backup/notas-'+str(len(done))+'.json',live);save('backup/cards-'+str(len(done))+'.json',cs)
conf=[]
for n in live:
 d=D[str(n['noteId'])]
 for key in d['fields']:
  if n['fields'].get(key,{}).get('value','')!=d['antes'].get(key,''):conf.append({'nid':n['noteId'],'field':key,'live':n['fields'].get(key,{}).get('value','')})
 if n['noteId']in I and n['fields'].get('NEBLI_Comentario',{}).get('value','')!=d['antes'].get('NEBLI_Comentario',''):conf.append({'nid':n['noteId'],'field':'NEBLI_Comentario'})
 cmd={t for t in n['tags']if t.startswith('NEBLI::comando::')};before={t for t in d['antes_tags']if t.startswith('NEBLI::comando::')}
 if cmd!=before:conf.append({'nid':n['noteId'],'field':'tags de comando'})
save('conflitos.json',conf);assert not conf,'Não sobrescrever edição concorrente'
if '--preflight'in sys.argv:print('Preflight vivo:sem conflitos;',len(live),'notas;',len(cs),'cards; tela',em_tela(A));raise SystemExit
if not(B/'collection.anki2').exists():
 with sqlite3.connect('file:'+str(M.parent/'collection.anki2')+'?mode=ro',uri=True)as source,sqlite3.connect(B/'collection.anki2')as target:source.backup(target,pages=1024,sleep=.02)
expected={};commands=defaultdict(list);retire=[];associate=defaultdict(set);protected=em_tela(A);positive={1791630905768,1792786399910,1792787231967,1792695024689,1791625427907,1792713403703,1792713406304};oldcards={c['cardId']:c for c in cs};retired_ghosts=[]
with escrita(A,'correção integral10/11:110pedidos e similares;aplicação final',sync=False):
 protected|=em_tela(A)
 for n in live:
  nid=n['noteId'];d=D[str(nid)]
  if nid in protected or d.get('retirar_para') in protected:continue
  fs=dict(d['fields']);it=I.get(nid)
  if it and fala_pendente(n['fields'].get('NEBLI_Comentario',{}).get('value','')):
   marker='VISTO'if nid in positive and not any(t.startswith('comando:')for t in it['tipos'])else'CORRIGIDO'
   fs['NEBLI_Comentario']=n['fields']['NEBLI_Comentario']['value']+'<br>'+marker+', 10, 11, 26.'
  expected[nid]=fs
  tags=tuple(sorted(t for t in n['tags']if t.startswith('NEBLI::comando::')))
  if tags:commands[tags].append(nid)
  if d.get('retirar_para'):
   keep=d['retirar_para']
   if keep in protected:continue # associação será feita só quando o alvo sair da tela
   retire+=n['cards'];associate[keep].update(t for t in n['tags']if re.match(r'NEBLI::2026-',t))
  oldtext=d['antes'].get('Text','');newtext=fs.get('Text',oldtext)
  if oldtext!=newtext:
   indices={int(x)-1 for x in re.findall(r'\{\{c(\d+)::',newtext)}
   for cid in n['cards']:
    c=oldcards[cid]
    if c['ord']not in indices:retired_ghosts.append(cid)
 # Only media actually referenced by changed fields, unique immutable names.
 newio=json.loads((P/'novos-io.json').read_text()); names={x for f in list(expected.values())+[i['fields'] for i in newio] for v in f.values()for x in re.findall(r'<img[^>]+src="([^"]+)"',v)}
 for name in sorted(names):
  src=P/'img'/name
  if not src.is_file():continue
  dest=M/name
  if dest.exists():assert hashlib.sha256(src.read_bytes()).digest()==hashlib.sha256(dest.read_bytes()).digest(),('Mídia concorrente',name)
  else:shutil.copyfile(src,dest)
 added_io=[]
 for item in newio:
  if item['parent_nid'] in protected:continue
  found=A('findNotes',query='tag:'+item['key'])
  if not found:
   parent=A('notesInfo',notes=[item['parent_nid']])[0];pc=A('cardsInfo',cards=parent['cards'])
   result=A('addNotes',notes=[{'deckName':pc[0]['deckName'],'modelName':item['modelName'],'fields':item['fields'],'tags':item['tags'],'options':{'allowDuplicate':False}}]);assert result[0],result;found=result
   fresh=A('notesInfo',notes=found);newcids=[c for note in fresh for c in note['cards']]
   for cid in newcids:A('setSpecificValueOfCard',card=cid,keys=['flags'],newValues=[item['flag']],warning_check=True)
   if all(c['queue']==-1 for c in pc):A('suspend',cards=newcids)
  check=A('notesInfo',notes=found)[0];assert all(check['fields'][k]['value']==v for k,v in item['fields'].items())
  added_io+=found
 save('novos-io-instalados.json',added_io)
 actions=[{'action':'updateNoteFields','params':{'note':{'id':nid,'fields':fs}}}for nid,fs in expected.items()if fs]
 for tags,nids in commands.items():actions.append({'action':'removeTags','params':{'notes':nids,'tags':' '.join(tags)}})
 retire_notes=[n for n in expected if D[str(n)].get('retirar_para')]
 if retire_notes:actions.append({'action':'addTags','params':{'notes':retire_notes,'tags':'NEBLI::retirado::comentarios-2026-11-10'}})
 for keep,tags in associate.items():
  if tags:actions.append({'action':'addTags','params':{'notes':[keep],'tags':' '.join(sorted(tags))}})
 active_retire=[cid for cid in sorted(set(retire+retired_ghosts))if oldcards[cid]['queue']!=-1]
 if active_retire:actions.append({'action':'suspend','params':{'cards':active_retire}})
 start=time.monotonic();results=A('multi',actions=actions);save('multi-'+str(len(done))+'.json',results);assert all(x is None or x is True or(isinstance(x,dict)and not x.get('error'))for x in results),results
 read=A('notesInfo',notes=list(expected));save('readback-'+str(len(done))+'.json',read)
 for n in read:assert all(n['fields'][key]['value']==value for key,value in expected[n['noteId']].items()),n['noteId']
 # New siblings inherit the parent's current suspension choice; old cards untouched.
 after=A('cardsInfo',cards=[c for n in read for c in n['cards']]);newcards=[c for c in after if c['cardId']not in oldcards];suspendnew=[]
 for c in newcards:
  siblings=[oldcards[x]for x in next(n for n in live if n['noteId']==c['note'])['cards']]
  if siblings and all(s['queue']==-1 for s in siblings):suspendnew.append(c['cardId'])
  if siblings and len({s['flags']for s in siblings})==1:A('setSpecificValueOfCard',card=c['cardId'],keys=['flags'],newValues=[siblings[0]['flags']],warning_check=True)
 if suspendnew:A('suspend',cards=suspendnew)
 for c in after:
  old=oldcards.get(c['cardId'])
  if old:
   assert c['flags']==old['flags'],('bandeira pessoal mudou',c['cardId'])
   assert c['reps']>=old['reps']and c['lapses']>=old['lapses'],('histórico mudou',c['cardId'])
   if c['cardId']not in active_retire:assert c['queue']==old['queue']or c['reps']>old['reps'],('suspensão alterada',c['cardId'])
 done.update(expected);save('aplicacao.json',{'aplicados':sorted(done),'protegidos':sorted(protected.intersection(map(int,D))),'novos_cards':[c['cardId']for c in newcards],'retiradas_curriculares':sorted(set(retire)),'irmaos_sem_lacuna':retired_ghosts,'suspensos_apos_substituicao':active_retire,'novos_suspensos_com_mae':suspendnew,'exclusoes':0,'escrita_segundos':round(time.monotonic()-start,2)})
for it in R['itens']:
 if it['nid']in done:it['corrigido']=True;it['similares']['corrigidos']=[n for n in it['similares']['nids']if n in done]
if not em_tela(A):A('sync');SYNC_PENDENTE.unlink(missing_ok=True);R['sync']=True
else:SYNC_PENDENTE.write_text('Rodada10/11 aplicada; sincronizar ao ficar ocioso.');R['sync']=False
save('RODADA.json',R);print(json.dumps({'aplicados':len(done),'protegidos':sorted(protected.intersection(map(int,D))),'novos_cards':len(newcards),'sync':R['sync']},ensure_ascii=False))
