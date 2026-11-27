"""Aplicação conservadora do lote conferido; conteúdo vivo prevalece em conflitos."""
import sys,json,re,sqlite3,shutil,hashlib,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki,escrita,em_tela,SYNC_PENDENTE
from nebli.rotulos import canonical
P=Path(__file__).parent.resolve();A=Anki();M=Path(Path('arquivos-trabalho/comentarios-2026-11-08/media-path.txt').read_text().strip());B=P/'backup';B.mkdir(exist_ok=True)
def save(name,data):(P/name).write_text(json.dumps(data,ensure_ascii=False,indent=1))
if '--cores' in sys.argv:
 changes=json.loads((P/'propostas-cores.json').read_text());current=A('cardsInfo',cards=[x['cid']for x in changes]);by={c['cardId']:c for c in current};notes={n['noteId']:n for n in A('notesInfo',notes=sorted({x['nid']for x in changes}))};save('backup/cores-antes.json',[{k:v for k,v in c.items()if k not in ('question','answer','fields')}for c in current]);applied=[];skipped=[]
 with escrita(A,'Correção09–10/11:rubrica de cores IO UC07',sync=False):
  for start in range(0,len(changes),20):
   screen=em_tela(A);actions=[]
   for x in changes[start:start+20]:
    c=by[x['cid']];nid=x['nid']
    if nid in screen or not canonical(c['deckName']).startswith('NEBLI::UC07::')or c['flags']in(1,2)or c['flags']not in(x['antes'],x['depois']):skipped.append(x['cid']);continue
    n=notes[nid];oldtags=[t for t in n['tags']if t.startswith('NEBLI::cor::')];lessons=[t.removeprefix('NEBLI::')for t in n['tags']if t.startswith('NEBLI::2026-uc07-anatomia-')];color={3:'verde',4:'azul',5:'rosa'}[x['depois']]
    if oldtags:actions.append({'action':'removeTags','params':{'notes':[nid],'tags':' '.join(oldtags)}})
    if lessons:actions.append({'action':'addTags','params':{'notes':[nid],'tags':' '.join('NEBLI::cor::'+l+'::'+color for l in lessons)}})
    if c['flags']!=x['depois']:actions.append({'action':'setSpecificValueOfCard','params':{'card':x['cid'],'keys':['flags'],'newValues':[x['depois']],'warning_check':True}})
    applied.append(x['cid'])
   if actions:
    r=A('multi',actions=actions);assert all(z is None or z is True or isinstance(z,list)and all(v is True for v in z)or isinstance(z,dict)and not z.get('error')for z in r),r
 read=A('cardsInfo',cards=applied);desired={x['cid']:x['depois']for x in changes};assert all(c['flags']==desired[c['cardId']]for c in read);save('cores-aplicacao.json',{'cards':len(applied),'preservados_ou_retirados':skipped,'cores':{str(flag):sum(c['flags']==flag for c in read)for flag in(3,4,5)},'motivos':changes});print('Cores conferidas',len(applied));raise SystemExit
assert (P/'parecer3-independente-textos.json').exists(),'Parecer final ausente'
assert not json.loads((P/'render-conferencia.json').read_text())['falhas']
propostas=json.loads((P/'propostas-io.json').read_text())|json.loads((P/'propostas-textos.json').read_text())
dups=json.loads((P/'duplicatas-io.json').read_text());ret=json.loads((P/'retiradas-textos.json').read_text());resolved={1792697131149,1792697131903,1792697132916,1792338715108,1792338896538,1792342683551,1792697127429,1792697132656,1792697133330,1792697134942,1792697136205,1792588686967}
oldreceipt=json.loads((P/'aplicacao.json').read_text())if(P/'aplicacao.json').exists()else{};done=set(oldreceipt.get('notas_aplicadas',[]));ids=set(map(int,propostas))|{n for x in dups for n in [x['manter']]+x['retirar']}|{x['nid']for x in ret}|{x['manter']for x in ret}
notes=A('notesInfo',notes=sorted(ids));live={n['noteId']:n for n in notes};save('backup/notas-'+str(int(time.time()))+'.json',notes)
cards=A('cardsInfo',cards=[c for n in notes for c in n['cards']]);save('backup/cards-'+str(int(time.time()))+'.json',[{k:v for k,v in c.items()if k not in ('question','answer')}for c in cards])
if not(B/'collection.anki2').exists():
 with sqlite3.connect('file:'+str(M.parent/'collection.anki2')+'?mode=ro',uri=True)as source,sqlite3.connect(B/'collection.anki2')as target:source.backup(target,pages=1024,sleep=.05)
conf=[]
for key,p in propostas.items():
 nid=int(key)
 if nid in done:continue
 for field in p['fields']:
  current=live[nid]['fields'].get(field,{}).get('value','')
  if current!=p['antes'].get(field,'') and current!=p['fields'][field]:conf.append({'nid':nid,'campo':field})
save('conflitos-aplicacao.json',conf)
assert not conf,'Edição concorrente detectada: reavaliar antes de gravar'
protected=em_tela(A);expected={};moved=set(oldreceipt.get('cards_retirados',[]));names=set();dest='Referências::Referências Externas::Reserva histórica UC07 antes da refação 2026-11-05::Correção 2026-11-10 — redundantes preservados'
with escrita(A,'Correção09–10/11:nomes e alvos IO,organizadores e deduplicação',sync=False):
 # Import new uniquely named media only; originals are never overwritten.
 for p in propostas.values():
  for value in p['fields'].values():names.update(re.findall(r'<img[^>]+src="([^"]+)"',value))
 for name in names:
  source=P/'img'/name
  if not source.exists():assert(M/name).is_file(),name;continue
  target=M/name
  if target.exists():assert hashlib.sha256(target.read_bytes()).digest()==hashlib.sha256(source.read_bytes()).digest(),name
  else:shutil.copyfile(source,target)
 # Each multi is atomic in Anki's main thread; recheck the current note per batch.
 pending=[n for n in sorted(map(int,propostas))if n not in done]
 for i in range(0,len(pending),10):
  screen=em_tela(A);protected|=screen;batch=[n for n in pending[i:i+10]if n not in screen];actions=[]
  for nid in batch:
   f=dict(propostas[str(nid)]['fields']);n=live[nid]
   if nid in resolved:
    current_note=A('notesInfo',notes=[nid])[0]
    comment=current_note['fields'].get('NEBLI_Comentario',{}).get('value','')
    if comment:f['NEBLI_Comentario']=comment+'<br>CORRIGIDO, 10, 11, 26.'
   actions.append({'action':'updateNoteFields','params':{'note':{'id':nid,'fields':f}}});expected[nid]=f
   commands=[t for t in n['tags']if t.startswith('NEBLI::comando::')]
   # Retire only commands fulfilled by this precise proposal.
   if nid in resolved and commands:actions.append({'action':'removeTags','params':{'notes':[nid],'tags':' '.join(commands)}})
  if actions:
   result=A('multi',actions=actions);assert all(x is None or isinstance(x,dict)and not x.get('error')for x in result),result
   done.update(batch);save('aplicacao.json',{'notas_aplicadas':sorted(done),'cards_retirados':sorted(moved),'protegidos':sorted(protected),'sync':False})
 # Retire semantic duplicate notes, keeping history and union of lesson membership.
 A('createDeck',deck=dest)
 for x in dups+[{**x,'retirar':[x['nid']]}for x in ret]:
  group={x['manter']}|set(x['retirar']);screen=em_tela(A);protected|=screen
  if group&screen:continue
  keep=x['manter'];tags=set()
  for nid in x['retirar']:
   if nid==keep:continue
   n=live[nid];tags.update(t for t in n['tags']if t.startswith(('NEBLI::2026-uc07-anatomia-','NEBLI::compartilhado::','NEBLI::ordem::u7an')))
   cids=[c['cardId']for c in cards if c['note']==nid and canonical(c['deckName']).startswith('NEBLI::UC07::')]
   if not cids:continue
   A('suspend',cards=cids);A('changeDeck',cards=cids,deck=dest);A('addTags',notes=[nid],tags='NEBLI::retirado::duplicacao-20261110 NEBLI::canonico::nid-'+str(keep));moved.update(cids)
  if tags:A('addTags',notes=[keep],tags=' '.join(sorted(tags)))
 # Preserve empty siblings outside the course; no deletion or rescheduling.
 for c in cards:
  nid=c['note']
  if not canonical(c['deckName']).startswith('NEBLI::UC07::')or c['cardId']in moved:continue
  text=propostas.get(str(nid),{}).get('fields',{}).get('Text',live[nid]['fields'].get('Text',{}).get('value',''))
  indices={int(k)-1 for k in re.findall(r'\{\{c(\d+)::',text)}
  if indices and c['ord']not in indices:
   screen=em_tela(A);protected|=screen
   if nid in screen or nid in propostas and nid not in done:continue
   A('suspend',cards=[c['cardId']]);A('changeDeck',cards=[c['cardId']],deck=dest);moved.add(c['cardId'])
 read=A('notesInfo',notes=sorted(expected));save('readback-aplicacao.json',read)
 for n in read:assert all(n['fields'][k]['value']==v for k,v in expected[n['noteId']].items()),n['noteId']
 save('aplicacao.json',{'notas_aplicadas':sorted(done),'cards_retirados':sorted(moved),'protegidos':sorted(protected),'sync':False,'exclusoes':0,'alteracoes_fsrs':0})
SYNC_PENDENTE.write_text('Correção09–10/11:campos e deduplicação aplicados; concluir rodada/Tabs e sincronizar ocioso.')
print(json.dumps({'notas_aplicadas':len(done),'cards_retirados':len(moved),'protegidos':sorted(protected),'sync':False}))
