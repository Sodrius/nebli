"""Checagem padrão; --apply corrige cinco notas e explica quatro retiradas."""
import hashlib
import json
import sys
from datetime import datetime,timezone
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki,escrita,em_tela
from nebli.explicacoes import open_store,card_hash,style_version,STYLE

R=Path(__file__).resolve().parent
rows=json.loads((R/'novos-propostas.json').read_text())
retired={int(k):v for k,v in json.loads((R/'aposentados-respostas.json').read_text()).items()}
tabs=json.loads((R/'novos-tabs.json').read_text());meta=json.loads((R/'novos-tabs-meta.json').read_text())
ids=[x['nid'] for x in rows]+list(retired);A=Anki();notes={n['noteId']:n for n in A('notesInfo',notes=ids)}
assert set(notes)==set(ids)
blocked=em_tela(A)
assert not set(ids)&blocked,('cartão em estudo; adiar lote',list(set(ids)&blocked))
drift=[]
for x in rows:
 f={k:v['value'] for k,v in notes[x['nid']]['fields'].items()}
 if hashlib.sha256(json.dumps(f,sort_keys=True,ensure_ascii=False).encode()).hexdigest()!=x['sha256']:drift.append(x['nid'])
assert not drift,('edição concorrente',drift)
for nid in retired:
 n=notes[nid]
 assert 'NEBLI::retirado::duplicacao-20261026' in n['tags'],('retirada não aplicada',nid)
 assert 'CORRIGIDO, 27, 10, 26.' not in n['fields']['NEBLI_Comentario']['value']
assets={name:R/'media'/name for name in ['mb58-ciclo-geral-20261027.svg']}
assert all(p.is_file() for p in assets.values())
assert len(tabs)==len(meta)==9 and all(v['status']=='ok' and v['texto'] for v in tabs.values())
report={'novos':len(rows),'aposentados_a_explicar':len(retired),'faces_tab':len(tabs),'em_tela':list(blocked),'drift':drift}
(R/'novos-preflight.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
if '--apply' not in sys.argv:print(json.dumps(report,ensure_ascii=False));sys.exit()
stamp=lambda:datetime.now(timezone.utc).isoformat()
backup={'notes':list(notes.values()),'cards':A('cardsInfo',cards=[cid for n in notes.values() for cid in n['cards']]),'at':stamp()}
(R/'novos-before.json').write_text(json.dumps(backup,ensure_ascii=False,indent=2))
with escrita(A,'Comentários novos MB58 27/10/2026',sync=False):
 for name,path in assets.items():
  assert A('storeMediaFile',filename=name,path=str(path))==name
 for x in rows:
  assert x['nid'] not in em_tela(A),('entrou em estudo',x['nid'])
  A('updateNoteFields',note={'id':x['nid'],'fields':x['after']})
 for nid,response in retired.items():
  assert nid not in em_tela(A),('entrou em estudo',nid)
  n=notes[nid];f=n['fields'];comment=f['NEBLI_Comentario']['value'];old=f['NEBLI_Resposta']['value']
  A('updateNoteFields',note={'id':nid,'fields':{'NEBLI_Comentario':comment+'<br>CORRIGIDO, 27, 10, 26.','NEBLI_Resposta':(old+'<br>' if old else '')+response}})
live={n['noteId']:n for n in A('notesInfo',notes=ids)}
assert all(live[x['nid']]['fields'][k]['value']==v for x in rows for k,v in x['after'].items())
assert all('CORRIGIDO, 27, 10, 26.' in live[nid]['fields']['NEBLI_Comentario']['value'] for nid in retired)
cards={c['cardId']:c for c in A('cardsInfo',cards=[cid for x in rows for cid in live[x['nid']]['cards']])}
db=open_store();backup_tabs={};written=[]
for cid,c in cards.items():
 t=tabs.get(str(cid));assert t and t['status']=='ok' and t['texto'],('Tab ausente',cid)
 backup_tabs[str(cid)]=db.execute('select * from explicacoes where card_id=?',(cid,)).fetchone()
 vals=[v['value'] for v in sorted(c['fields'].values(),key=lambda f:f['order'])]
 db.execute('insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)',(cid,c['note'],card_hash(vals,c['ord']),'ok',t['texto'],'',style_version(STYLE.read_text()),'comentarios-2026-10-27',stamp()))
 written.append(cid)
(R/'novos-tabs-before.json').write_text(json.dumps(backup_tabs,ensure_ascii=False,indent=2))
db.commit();db.close()
receipt={'updated':[x['nid'] for x in rows],'retired_explained':list(retired),'tab_written':written,'sync':'não iniciada','at':stamp()}
(R/'novos-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2))
print(json.dumps({k:len(v) if isinstance(v,list) else v for k,v in receipt.items()},ensure_ascii=False))
