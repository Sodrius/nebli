"""Preflight padrão; --apply grava revisão de 27/10 sem perder comentário concorrente."""
import hashlib
import json
import re
import sys
from datetime import datetime,timezone
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki,escrita,em_tela
from nebli.explicacoes import open_store,card_hash,style_version,STYLE

R=Path(__file__).resolve().parent
rows=json.loads((R/'feedback-27-propostas.json').read_text())
tabs=json.loads((R/'feedback-27-tabs.json').read_text())
meta=json.loads((R/'feedback-27-tabs-meta.json').read_text())
assert len(tabs)==len(meta)==18 and all(x['status']=='ok' and x['texto'] for x in tabs.values())
A=Anki();ids=[x['nid'] for x in rows]
live={n['noteId']:n for n in A('notesInfo',notes=ids)}
assert set(live)==set(ids)
def digest(n):
 fields={k:v['value'] for k,v in n['fields'].items()}
 return hashlib.sha256(json.dumps(fields,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
drift=[x['nid'] for x in rows if digest(live[x['nid']])!=x['sha256']]
blocked=em_tela(A)
media=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
assets={name:R/'media'/name for name in ['mb58-slide33-figura-20261027.png','an11-anastomoses-moore-recorte-20261027.png']}
assert all(p.is_file() for p in assets.values())
report={'proposals':len(rows),'faces_tab':len(tabs),'drift':drift,'em_tela':list(blocked),'assets':[n for n in assets if not (media/n).is_file()]}
(R/'feedback-27-preflight.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
if '--apply' not in sys.argv:
 print(json.dumps(report,ensure_ascii=False));sys.exit(bool(drift))
assert not drift,('edição concorrente',drift)
stamp=lambda:datetime.now(timezone.utc).isoformat()
before={'notes':list(live.values()),'cards':A('cardsInfo',cards=[cid for n in live.values() for cid in n['cards']]),'at':stamp()}
(R/'feedback-27-before.json').write_text(json.dumps(before,ensure_ascii=False,indent=2))
changed=[];skipped=[];orphans=[]
with escrita(A,'Comentários surgidos em 27/10/2026',sync=False):
 for name,path in assets.items():
  if not (media/name).is_file():assert A('storeMediaFile',filename=name,path=str(path))==name
 for x in rows:
  nid=x['nid']
  if nid in em_tela(A):skipped.append(nid);continue
  cur=A('notesInfo',notes=[nid])[0]
  if digest(cur)!=x['sha256']:skipped.append(nid);continue
  A('updateNoteFields',note={'id':nid,'fields':x['after']});changed.append(nid)
  text=x['after'].get('Text',x['before']['Text'])
  wanted={int(i)-1 for i in re.findall(r'\{\{c(\d+)::',text)}
  for c in A('cardsInfo',cards=cur['cards']):
   if c['ord'] not in wanted:
    if c['queue']!=-1:A('suspend',cards=[c['cardId']])
    orphans.append(c['cardId'])
after={n['noteId']:n for n in A('notesInfo',notes=changed)}
assert all(after[x['nid']]['fields'][k]['value']==v for x in rows if x['nid'] in changed for k,v in x['after'].items())
card_ids=[cid for n in after.values() for cid in n['cards']]
cards={c['cardId']:c for c in A('cardsInfo',cards=card_ids)}
db=open_store();tabs_before={};written=[]
for cid,c in cards.items():
 if str(cid) not in tabs:continue
 t=tabs[str(cid)];tabs_before[str(cid)]=db.execute('select * from explicacoes where card_id=?',(cid,)).fetchone()
 vals=[v['value'] for v in sorted(c['fields'].values(),key=lambda f:f['order'])]
 current_hash=card_hash(vals,c['ord'])
 assert current_hash==meta[str(cid)]['hash'],('Tab desatualizada',cid)
 db.execute('insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)',(cid,c['note'],current_hash,'ok',t['texto'],'',style_version(STYLE.read_text()),'feedback-27-10-2026',stamp()))
 written.append(cid)
(R/'feedback-27-tabs-before.json').write_text(json.dumps(tabs_before,ensure_ascii=False,indent=2))
db.commit();db.close()
receipt={'changed':changed,'skipped_due_to_study_or_concurrent_edit':skipped,'old_orphans_suspended':sorted(set(orphans)),'tab_written':written,'sync':'não iniciada','at':stamp()}
(R/'feedback-27-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2))
print(json.dumps({k:len(v) if isinstance(v,list) else v for k,v in receipt.items()},ensure_ascii=False))
