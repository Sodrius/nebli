"""Confere campos, irmãos, mídia e explicações do lote de 27/10 no Anki vivo."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki
from nebli.explicacoes import open_store,card_hash

R=Path(__file__).resolve().parent
rows={x['nid']:x for x in json.loads((R/'feedback-27-propostas.json').read_text())}
receipt=json.loads((R/'feedback-27-receipt.json').read_text())
A=Anki();ids=receipt['changed'];notes={n['noteId']:n for n in A('notesInfo',notes=ids)}
assert set(notes)==set(ids)
errors=[];card_ids=[cid for n in notes.values() for cid in n['cards']]
cards={c['cardId']:c for c in A('cardsInfo',cards=card_ids)}
db=open_store();tab_ok=0;orphan_ok=0
for nid,n in notes.items():
    for field,value in rows[nid]['after'].items():
        if n['fields'][field]['value']!=value:errors.append([nid,'campo',field])
    text=n['fields']['Text']['value'];wanted={int(v)-1 for v in re.findall(r'\{\{c(\d+)::',text)}
    for cid in n['cards']:
        c=cards[cid]
        if c['ord'] not in wanted:
            if c['queue']!=-1:errors.append([nid,'órfão ativo',cid])
            else:orphan_ok+=1
            continue
        row=db.execute('select hash,status,texto from explicacoes where card_id=?',(cid,)).fetchone()
        vals=[v['value'] for v in sorted(c['fields'].values(),key=lambda f:f['order'])]
        if not row or row[0]!=card_hash(vals,c['ord']) or row[1]!='ok' or not row[2]:
            errors.append([nid,'Tab ausente/desatualizada',cid])
        else:tab_ok+=1
db.close()
media=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
for nid,n in notes.items():
    for value in [f['value'] for f in n['fields'].values()]:
        for filename in re.findall(r'<img[^>]+src="([^"]+)',value):
            if not (media/filename).is_file():errors.append([nid,'mídia',filename])
own=A('notesInfo',notes=[1792695018715])[0]
if 'mb58-ciclo-geral-20261027.svg' in own['fields']['Extra']['value'] or 'mb58-slide08-20261027.png' not in own['fields']['Extra']['value']:
    errors.append([1792695018715,'esquema próprio ainda presente'])
report={'notes':len(ids),'tabs_ok':tab_ok,'old_orphans_suspended':orphan_ok,'errors':errors,'sync':'não iniciada'}
(R/'feedback-27-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False))
assert not errors
