"""Verificação independente do lote vivo, inclusive estado e hash das explicações."""
import json
import re
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki
from nebli.explicacoes import open_store,card_hash

R=Path(__file__).resolve().parent
rows=json.loads((R/'propostas.json').read_text());receipt=json.loads((R/'receipt.json').read_text())
indices=json.loads((R/'indices.json').read_text());A=Anki()
ids=[x['nid'] for x in rows]+[x['nid'] for x in receipt['new_notes']]
live={n['noteId']:n for i in range(0,len(ids),100) for n in A('notesInfo',notes=ids[i:i+100])}
field_errors=[];comment_errors=[];retire_errors=[]
for x in rows:
    nid=x['nid'];n=live[nid]
    if x.get('retirar_por_duplicacao'):
        if 'NEBLI::retirado::duplicacao-20261026' not in n['tags']:retire_errors.append(nid)
        continue
    for k,v in x.get('after',{}).items():
        if n['fields'][k]['value']!=v:field_errors.append((nid,k))
    if x.get('comentario_resolvido') and x['before'].get('NEBLI_Comentario') and 'CORRIGIDO, 26, 10, 26.' not in n['fields']['NEBLI_Comentario']['value']:
        comment_errors.append(nid)
cards={c['cardId']:c for c in A('cardsInfo',cards=[cid for n in live.values() for cid in n['cards']])}
index_errors=[x for x in indices['aposentados'] if cards[x['cid']]['queue']!=-1]
retire_card_errors=[x['nid'] for x in rows if x.get('retirar_por_duplicacao') and any(cards[cid]['queue']!=-1 for cid in live[x['nid']]['cards'])]
db=open_store();tab_errors=[];tab_checked=0
for cid in receipt['tab_written']:
    c=cards[cid]
    row=db.execute('select hash,status,texto from explicacoes where card_id=?',(cid,)).fetchone()
    vals=[v['value'] for v in sorted(c['fields'].values(),key=lambda f:f['order'])]
    if not row or row[0]!=card_hash(vals,c['ord']) or row[1]!='ok' or not row[2]:tab_errors.append(cid)
    tab_checked+=1
db.close()
media=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
media_errors=[name for name in json.loads((R/'preflight.json').read_text())['media_to_add'] if not (media/name).is_file()]
guide=(R.parents[1]/'flashcards/projeto/GUIA_CARDS.md').read_text()
report={'updated':len(receipt['updated']),'retired':len(receipt['retired']),'new_notes':len(receipt['new_notes']),'old_siblings_suspended':len(indices['aposentados']),'tab_checked':tab_checked,'field_errors':field_errors,'comment_errors':comment_errors,'retire_tag_errors':retire_errors,'retire_card_errors':retire_card_errors,'index_errors':index_errors,'tab_errors':tab_errors,'media_errors':media_errors,'guide_missing_analysis':guide.count('SEM ANÁLISE'),'sync':receipt['sync']}
(R/'audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False))
assert not any(report[k] for k in ('field_errors','comment_errors','retire_tag_errors','retire_card_errors','index_errors','tab_errors','media_errors','guide_missing_analysis'))
