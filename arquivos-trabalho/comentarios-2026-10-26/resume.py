"""Retoma somente a sexta cópia e grava Tabs após falha de nome de baralho."""
import json
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki, escrita
from nebli.rotulos import canonical
from nebli.explicacoes import open_store, card_hash, style_version, STYLE

R=Path(__file__).resolve().parent;O=R.parent/'qualidade-2026-10-25'
rows=json.loads((R/'propostas.json').read_text());sources=json.loads((O/'novas-notas-preparadas.json').read_text())
tabs=json.loads((R/'tabs-finais.json').read_text());pred=json.loads((R/'cards-previstos.json').read_text())
A=Anki();stamp=lambda:datetime.now(timezone.utc).isoformat()
ids=[x['nid'] for x in rows];live={n['noteId']:n for i in range(0,len(ids),100) for n in A('notesInfo',notes=ids[i:i+100])}
wrong=[]
for x in rows:
    if x.get('retirar_por_duplicacao'):continue
    if any(live[x['nid']]['fields'][k]['value']!=v for k,v in x.get('after',{}).items()):wrong.append(x['nid'])
assert not wrong,('notas da primeira fase divergentes',wrong[:10])
source_ids={}
for req in sources:
    found=A('findNotes',query=f"tag:NEBLI::source::nid-{req['source_nid']}")
    assert len(found)<=1,(req['source_nid'],found)
    if found:source_ids[req['source_nid']]=found[0]
missing=[req for req in sources if req['source_nid'] not in source_ids]
assert len(missing)==1 and missing[0]['source_nid']==1487117314403,missing
with escrita(A,'Concluir cópia IM22 26/10/2026',sync=False):
    req=missing[0];a=req['associacoes'][0]
    tags=['NEBLI::origem::AnKing',f"NEBLI::source::nid-{req['source_nid']}",'NEBLI::escopo::aula',f"NEBLI::{a['lesson']}",a['ordem_tag'],f"NEBLI::cor::{a['lesson']}::{a['cor']}"]
    nid=A('addNote',note={'deckName':canonical('NEBLI::UC03::P1::Imunologia::Mecanismos efetores imunes'),'modelName':req['model'],'fields':req['fields'],'tags':sorted(set(tags)),'options':{'allowDuplicate':False}})
    assert nid
    source_ids[req['source_nid']]=nid

updated=[x['nid'] for x in rows if not x.get('retirar_por_duplicacao')]
live={n['noteId']:n for i in range(0,len(updated),100) for n in A('notesInfo',notes=updated[i:i+100])}
all_notes=list(live.values())+A('notesInfo',notes=list(source_ids.values()))
all_cids=[cid for n in all_notes for cid in n['cards']]
cards={c['cardId']:c for c in A('cardsInfo',cards=all_cids)}
old=json.loads((R/'apply-before.json').read_text())
oldcards={c['cardId']:c for c in old['cards']}
changed_state=[]
for cid,c in cards.items():
    if cid in oldcards:
        for k in ['type','due','interval','factor','reps','lapses','flags']:
            if c.get(k)!=oldcards[cid].get(k):changed_state.append((cid,k))
# Mudanças de estado feitas pelo próprio usuário durante a revisão não são regravadas.
pred_by={(str(c['note']),c['ord']):c for c in pred}
source_rev={nid:src for src,nid in source_ids.items()}
db=open_store();tab_backup={};written=[]
for cid,c in cards.items():
    key=(f"new-source-{source_rev[c['note']]}" if c['note'] in source_rev else str(c['note']),c['ord'])
    p=pred_by.get(key)
    if not p:continue  # irmão antigo aposentado e suspenso
    t=tabs.get(str(p['cardId']))
    assert t and t['status']=='ok' and t['texto'],('explicação ausente',cid,key)
    tab_backup[str(cid)]=db.execute('select * from explicacoes where card_id=?',(cid,)).fetchone()
    vals=[v['value'] for v in sorted(c['fields'].values(),key=lambda f:f['order'])]
    db.execute('insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)',(cid,c['note'],card_hash(vals,c['ord']),'ok',t['texto'],'',style_version(STYLE.read_text()),'revisao-comentarios-2026-10-26',stamp()))
    written.append(cid)
(R/'tabs-before.json').write_text(json.dumps(tab_backup,ensure_ascii=False,indent=2))
db.commit();db.close()
receipt={'updated':updated,'retired':[x['nid'] for x in rows if x.get('retirar_por_duplicacao')],'new_notes':[{'source_nid':src,'nid':nid} for src,nid in source_ids.items()],'tab_written':written,'personal_state_observed_changes':changed_state,'sync':'não iniciada','at':stamp()}
(R/'receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2))
print(json.dumps({k:len(v) if isinstance(v,list) else v for k,v in receipt.items()},ensure_ascii=False))
