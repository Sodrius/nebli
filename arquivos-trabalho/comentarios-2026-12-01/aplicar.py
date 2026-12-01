"""Aplica apenas o plano final conferido; notas em tela e edições concorrentes são excluídas."""
import json,sys,shutil,hashlib
from pathlib import Path
from datetime import datetime,timezone
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parents[1]))
from nebli.decks import Anki,escrita,em_tela,SYNC_PENDENTE
from nebli.revisao_feedback import hash_campos
A=Anki();plan=json.loads((P/'plano.json').read_text());r=json.loads((P/'RODADA.json').read_text());items={i['nid']:i for i in r['itens']}
if plan['falhas']:raise SystemExit('Plano ainda tem falhas: aplicação recusada')
if '--aplicar' not in sys.argv:raise SystemExit('Usar --aplicar somente depois da inspeção final')
notas=plan['notas'];m=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
# Mídia com nome novo; nunca sobrescreve a existente.
for nome,path in plan['midia'].items():
 src=Path(path);dst=m/nome
 if not src.is_file():raise SystemExit('Mídia ausente: '+str(src))
 if dst.exists() and hashlib.sha256(dst.read_bytes()).digest()!=hashlib.sha256(src.read_bytes()).digest():raise SystemExit('Conflito de mídia: '+nome)
# Backup dos campos/tags e estado de todos os irmãos antes de abrir a escrita.
ids=list(map(int,notas));before=[]
for j in range(0,len(ids),150):before+=A('notesInfo',notes=ids[j:j+150])
cids=[c for n in before for c in n['cards']];cards=[]
for j in range(0,len(cids),300):cards+=A('cardsInfo',cards=cids[j:j+300])
(P/'backup-notas-antes.json').write_text(json.dumps(before,ensure_ascii=False,indent=1));(P/'backup-cards-antes.json').write_text(json.dumps(cards,ensure_ascii=False,indent=1))
logs=[];applied=[];closed=[]
with escrita(A,'Comentários 01/12 — aplicação final',sync=False):
 for nome,path in plan['midia'].items():
  if not (m/nome).exists():shutil.copy2(path,m/nome)
 for j in range(0,len(ids),100):
  batch=ids[j:j+100];now={n['noteId']:n for n in A('notesInfo',notes=batch)};protected=set(em_tela(A));grava=[];remove=[];fechados=[]
  for nid in batch:
   e=notas[str(nid)];n=now[nid]
   if nid in protected:logs.append({'nid':nid,'estado':'protegido_em_tela'});continue
   touched=set(e['fields'])|({'NEBLI_Comentario'} if e['fechar'] else set())
   if any(n['fields'].get(k,{}).get('value')!=e['antes'].get(k) for k in touched):logs.append({'nid':nid,'estado':'edicao_concorrente_preservada'});continue
   # Marca nova em uma dimensão não revisada não é retirada por este lote.
   if e['fields']:grava.append({'action':'updateNoteFields','params':{'note':{'id':nid,'fields':e['fields']}}})
   tags=[t for t in e['remove_tags'] if t in n['tags']]
   if tags:remove.append({'action':'removeTags','params':{'notes':[nid],'tags':' '.join(tags)}})
   applied.append(nid)
   if e['fechar']:fechados.append(nid)
  if grava:
   result=A('multi',actions=grava)
   if any(isinstance(x,dict) and x.get('error') for x in result):raise RuntimeError('multi retornou erro: '+str(result))
  if remove:A('multi',actions=remove)
  if grava or remove:
   read={n['noteId']:n for n in A('notesInfo',notes=[n for n in batch if n in applied])}
   for nid,n in read.items():
    e=notas[str(nid)];ok=all(n['fields'][k]['value']==v for k,v in e['fields'].items()) and not set(e['remove_tags']).intersection(n['tags'])
    logs.append({'nid':nid,'estado':'aplicado_conferido' if ok else 'readback_divergiu'})
    if not ok:raise RuntimeError('Readback divergiu: '+str(nid))
    if nid in fechados:closed.append(nid)
   (P/'diario.json').write_text(json.dumps(logs,ensure_ascii=False,indent=1))
  print(min(j+100,len(ids)),'/',len(ids),flush=True)
 # Bandeira anterior confiável do log do add-on, sem modificar agenda ou suspensão.
 if 1793986738340 in closed and 1793986738340 not in em_tela(A):
  hs=Path.home()/'Library/Application Support/Anki2/addons21/nebli_atalhos/user_files/flag-history.jsonl'
  ev=[json.loads(x) for x in hs.read_text().splitlines() if x.strip()];ev=[x for x in ev if x.get('card')==1793986738340]
  if ev:
   A('setSpecificValueOfCard',card=1793986738340,keys=['flags'],newValues=[ev[-1]['previous_flag']],warning_check=True)
   logs.append({'nid':1793986738340,'estado':'bandeira_restaurada','evidencia':ev[-1]})
# Readback global de campos e irmãos; agenda só observada, nunca ajustada.
after=[]
for j in range(0,len(applied),150):after+=A('notesInfo',notes=applied[j:j+150])
(P/'readback.json').write_text(json.dumps(after,ensure_ascii=False,indent=1));after_by={n['noteId']:n for n in after}
for nid,i in items.items():
 if nid in closed:
  n=after_by[nid];i['corrigido']=True;i['depois_campos']={k:v['value'] for k,v in n['fields'].items()};i['memoria']={'estado':'aplicado_conferido','como_melhorou':i.get('diagnostico') or (i.get('comandos_evidencias',{}).get('imagem',{}).get('motivo')) or 'Destaques corrigidos conforme o modelo; elogios preservados com a versão aprendida.','evidencia':'plano.json, backup-notas-antes.json e readback.json; comparação campo a campo sem divergência.','validacao_davi':'elogio explícito à versão anterior preservada' if nid in (1791000307177,1794491899516) else 'sem validação posterior à correção desta rodada'}
 elif nid in ids and i.get('fecho_planejado'):i['corrigido']='pendente: nota em tela ou edição concorrente preservada; ver diario.json'
# Sync só quando não há card na tela.
r['sync']=False
if not em_tela(A):
 try:A('sync');r['sync']=True;SYNC_PENDENTE.unlink(missing_ok=True)
 except Exception as e:logs.append({'estado':'sync_pendente','erro':str(e)});SYNC_PENDENTE.write_text(datetime.now(timezone.utc).isoformat())
else:SYNC_PENDENTE.write_text(datetime.now(timezone.utc).isoformat())
(P/'RODADA.json').write_text(json.dumps(r,ensure_ascii=False,indent=1));(P/'diario.json').write_text(json.dumps(logs,ensure_ascii=False,indent=1))
print(len(applied),'notas conferidas;',len(closed),'itens fechados; sync',r['sync'])
