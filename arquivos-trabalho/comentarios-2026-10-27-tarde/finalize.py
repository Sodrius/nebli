"""Fecha e audita o lote depois de uma falha na conferência de campo ausente."""
import json
from datetime import datetime, timezone
from pathlib import Path
from nebli.decks import Anki
from nebli.explicacoes import open_store, card_hash, style_version, STYLE
R=Path(__file__).resolve().parent
rows=json.loads((R/'propostas.json').read_text())
retire=set(json.loads((R/'retirar.json').read_text()))
tabs=json.loads((R/'tabs.json').read_text())
meta=json.loads((R/'tabs-meta.json').read_text())
before=json.loads((R/'before.json').read_text())
a=Anki()
notes={n['noteId']:n for n in a('notesInfo',notes=sorted({x['nid'] for x in rows}|retire))}
issues=[]
for x in rows:
 for key,want in x['after'].items():
  have=notes[x['nid']]['fields'].get(key,{}).get('value')
  if have!=want:issues.append(f"campo {x['nid']} {key}")
for nid in retire:
 if 'NEBLI::retirado::feedback-redundante' not in notes[nid]['tags']:issues.append(f'tag {nid}')
 if any(c['queue']!=-1 for c in a('cardsInfo',cards=notes[nid]['cards'])):issues.append(f'suspensão {nid}')
cids=[cid for n in notes.values() for cid in n['cards']]
cards={c['cardId']:c for c in a('cardsInfo',cards=cids)}
flags={c['cardId']:c['flags'] for c in before['cards']}
for cid,flag in flags.items():
 if cid in cards and cards[cid]['flags']!=flag:issues.append(f'flag {cid}')
for cid,datum in meta.items():
 c=cards.get(int(cid))
 if not c:issues.append(f'card sem dados {cid}');continue
 values=[v['value'] for v in sorted(c['fields'].values(),key=lambda f:f['order'])]
 if card_hash(values,c['ord'])!=datum['hash']:issues.append(f'hash Tab {cid}')
print(json.dumps({'notes':len(notes),'tabs':len(meta),'issues':issues},ensure_ascii=False))
if issues:raise SystemExit(1)
db=open_store();old={};now=datetime.now(timezone.utc).isoformat()
for cid,datum in meta.items():
 c=cards[int(cid)]
 old[cid]=db.execute('select * from explicacoes where card_id=?',(int(cid),)).fetchone()
 db.execute('insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)',
  (int(cid),c['note'],datum['hash'],'ok',tabs[cid]['texto'],'',
   style_version(STYLE.read_text()),'feedback-27-10-2026-tarde',now))
(R/'tabs-before.json').write_text(json.dumps(old,ensure_ascii=False,indent=2))
db.commit();db.close()
receipt={'changed':sorted(x['nid'] for x in rows),'retired_notes':sorted(retire),'tabs_written':sorted(map(int,meta)),'flags_preserved':True,'sync':'não iniciada','at':now}
(R/'receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2))
print(json.dumps({k:len(v) if isinstance(v,list) else v for k,v in receipt.items()},ensure_ascii=False))
