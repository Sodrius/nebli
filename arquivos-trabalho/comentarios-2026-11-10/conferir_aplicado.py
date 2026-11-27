import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki,em_tela,SYNC_PENDENTE
from nebli.rodada_comentarios import pendencias
P=Path(__file__).parent;A=Anki();D=json.loads((P/'propostas.json').read_text());R=json.loads((P/'RODADA.json').read_text());ids=list(map(int,D));live=[]
for k in range(0,len(ids),300):live+=A('notesInfo',notes=ids[k:k+300])
old={c['cardId']:c for c in json.loads((P/'backup/cards-0.json').read_text())};done=[];mismatches=[];pending=pendencias(A)
for n in live:
 nid=n['noteId'];d=D[str(nid)];bad=[k for k,v in d['fields'].items()if n['fields'][k]['value']!=v]
 if not bad and nid not in pending:done.append(nid)
 elif not bad and nid not in {i['nid']for i in R['itens']}:done.append(nid)
 else:mismatches.append({'nid':nid,'campos':bad,'pendencia':pending.get(nid)})
cs=[];cids=[c for n in live for c in n['cards']]
for k in range(0,len(cids),300):cs+=A('cardsInfo',cards=cids[k:k+300])
for c in cs:
 if c['cardId']in old:
  o=old[c['cardId']];assert c['flags']==o['flags'];assert c['reps']>=o['reps']and c['lapses']>=o['lapses']
for i in R['itens']:
 if i['nid']in done:i['corrigido']=True;i['similares']['corrigidos']=[n for n in i['similares']['nids']if n in done]
R['sync']=False
if not em_tela(A):
 A('sync');SYNC_PENDENTE.unlink(missing_ok=True);R['sync']=True
else:SYNC_PENDENTE.write_text('Rodada10/11 aplicada e readback conferido; sincronizar ocioso.')
for name,data in [('readback-final.json',live),('RODADA.json',R),('aplicacao.json',{'aplicados':done,'divergencias':mismatches,'novos_io':json.loads((P/'novos-io-instalados.json').read_text()),'exclusoes':0,'historico_e_flags_preservados':True,'sync':R['sync']}),('pendencias-pos-aplicacao.json',pending)]: (P/name).write_text(json.dumps(data,ensure_ascii=False,indent=1))
print('aplicados',len(done),'divergencias',mismatches,'sync',R['sync'])
