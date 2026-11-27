import sys,json,re,hashlib,shutil,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki,escrita,em_tela,SYNC_PENDENTE
def tela():
 for attempt in range(40):
  try:return em_tela(A)
  except RuntimeError as e:
   if 'A collection operation is active.'not in str(e):raise
   time.sleep(.5)
 raise RuntimeError('Coleção ocupada; não escrever.')
P=Path(__file__).parent;A=Anki();D=json.loads((P/'uc07-final/propostas-precisao.json').read_text());M=Path((P/'media-path.txt').read_text().strip());B=P/'backup';B.mkdir(exist_ok=True)
def save(n,x):(P/n).write_text(json.dumps(x,ensure_ascii=False,indent=1))
assert not json.loads((P/'render-precisao.json').read_text())['falhas']
other=json.loads(Path('arquivos-trabalho/comentarios-2026-11-10/propostas.json').read_text());assert not set(D)&set(other),'Outra rodada assumiu estesIDs'
live={str(n['noteId']):n for n in A('notesInfo',notes=list(map(int,D)))};save('backup/precisao-antes.json',list(live.values()));cards=A('cardsInfo',cards=[c for n in live.values()for c in n['cards']]);save('backup/precisao-cards-antes.json',cards)
conf=[(key,f)for key,d in D.items()for f,value in d['fields'].items()if live[key]['fields'][f]['value']not in(d['antes'].get(f,''),value)];save('precisao-conflitos.json',conf);assert not conf,conf
receipt={'aplicadas':[],'protegidas':[],'exclusoes':0};expected={}
with escrita(A,'UC07:3ajustes de precisão científica revisados',sync=False):
 for key,d in D.items():
  if int(key)in tela():receipt['protegidas'].append(int(key));continue
  now=A('notesInfo',notes=[int(key)])[0];assert all(now['fields'][f]['value']in(d['antes'].get(f,''),v)for f,v in d['fields'].items()),key
  for val in d['fields'].values():
   for name in re.findall('src="([^"]+)"',val):
    src=P/'img'/name;dest=M/name
    if not src.exists():assert dest.is_file(),name;continue
    if dest.exists():assert hashlib.sha256(src.read_bytes()).digest()==hashlib.sha256(dest.read_bytes()).digest(),name
    else:shutil.copyfile(src,dest)
  A('updateNoteFields',note={'id':int(key),'fields':d['fields']});expected[key]=d['fields'];receipt['aplicadas'].append(int(key));save('precisao-aplicacao.json',receipt)
 read=A('notesInfo',notes=list(map(int,expected)));save('precisao-readback.json',read)
 for n in read:assert all(n['fields'][k]['value']==v for k,v in expected[str(n['noteId'])].items()),n['noteId']
 after=A('cardsInfo',cards=[c['cardId']for c in cards]);before={c['cardId']:c for c in cards}
 for c in after:
  b=before[c['cardId']];assert c['queue']==b['queue']and c['flags']==b['flags']and c['reps']==b['reps'],c['cardId']
 receipt['readback']=True;receipt['agenda_e_marcas_preservadas']=True;save('precisao-aplicacao.json',receipt)
SYNC_PENDENTE.write_text('Correções09–10/11 e referências aplicadas; sincronizar quando ocioso após próxima rodada.')
print(json.dumps(receipt,ensure_ascii=False))
