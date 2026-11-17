"""Refinamentos do readback, após o intervalo entre janelas exigido no MEMORY."""
import json,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki,em_tela,escrita,SYNC_PENDENTE
R=Path(__file__).resolve().parent
rec=json.loads((R/'aplicacao.json').read_text())
deadline=(R/'aplicacao.json').stat().st_mtime+600
print('Respeitando intervalo entre escritas; janela final às',time.strftime('%H:%M:%S',time.localtime(deadline)),flush=True)
while time.time()<deadline:time.sleep(min(30,max(.1,deadline-time.time())))
A=Anki();props=json.loads((R/'propostas.json').read_text());old={x['nid']:x for x in json.loads((R/'propostas-aplicacao-inicial.json').read_text())}
updates=[]
for p in props:
 delta={k:v for k,v in p['depois'].items() if v!=old[p['nid']]['depois'].get(k)}
 if delta:updates.append((p['nid'],delta,old[p['nid']]['depois']))
initial={n['noteId']:{k:v['value'] for k,v in n['fields'].items()} for n in json.loads((R/'readback.json').read_text())}
for n in json.loads((R/'novos.json').read_text()):
 nid=rec['novos'][n['key']];f={'Text':n['text'],'Extra':n['extra']}
 delta={k:v for k,v in f.items() if initial[nid].get(k)!=v}
 if delta:updates.append((nid,delta,initial[nid]))
live={n['noteId']:n for n in A('notesInfo',notes=[x[0] for x in updates])}
(R/'backup-refinamento.json').write_text(json.dumps(list(live.values()),ensure_ascii=False,indent=1))
with escrita(A,'Comentários 17/11 — refinamentos do readback',sync=False):
 for nid,delta,before in updates:
  if nid in em_tela(A):raise RuntimeError(f'{nid} em tela; refinamento aguardará outra janela')
  current=A('notesInfo',notes=[nid])[0]
  assert all(current['fields'][k]['value'] in [before[k],v] for k,v in delta.items()),f'{nid}: edição concorrente'
  A('updateNoteFields',note={'id':nid,'fields':delta})
  after=A('notesInfo',notes=[nid])[0]
  assert all(after['fields'][k]['value']==v for k,v in delta.items()),nid
back=A('notesInfo',notes=rec['aplicados']+list(rec['novos'].values()))
(R/'readback.json').write_text(json.dumps(back,ensure_ascii=False,indent=1))
index={n['noteId']:n for n in back}
for p in props:assert all(index[p['nid']]['fields'][k]['value']==v for k,v in p['campos'].items()),p['nid']
rod=json.loads((R/'RODADA.json').read_text())
for i in rod['itens']:
 if i['nid']==1792713392280:i['corrigido']=True
if not em_tela(A):A('sync');rod['sync']=True;SYNC_PENDENTE.unlink(missing_ok=True)
else:rod['sync']=False;SYNC_PENDENTE.write_text('Sync final dos comentários 17/11 pendente')
(R/'RODADA.json').write_text(json.dumps(rod,ensure_ascii=False,indent=1))
(R/'refinamento-aplicado.json').write_text(json.dumps({'notas':[x[0] for x in updates],'sync':rod['sync'],'at':time.strftime('%Y-%m-%dT%H:%M:%S%z')},indent=1))
print('Refinamentos aplicados e conferidos:',len(updates),'sync',rod['sync'],flush=True)
