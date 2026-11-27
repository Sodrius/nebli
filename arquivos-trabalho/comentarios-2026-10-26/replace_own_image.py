"""Substitui no card MB58 o esquema próprio por slide original, com backup."""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki,escrita,em_tela
from nebli.explicacoes import open_store,card_hash

R=Path(__file__).resolve().parent
A=Anki();nid=1792695018715
n=A('notesInfo',notes=[nid])[0]
before=n['fields']['Extra']['value']
assert 'mb58-ciclo-geral-20261027.svg' in before or 'mb58-slide08-20261027.png' in before
assert nid not in em_tela(A), 'nota aberta no estudo'
new='Attachment/entry → uncoating → synthesis → assembly/maturation → release. Antivirals target selected steps; the mechanisms vary by virus.<br><img src="mb58-slide08-20261027.png" style="width:100%;max-width:1100px;height:auto;display:block;margin:18px auto">'
asset=R/'media/mb58-slide08-20261027.png'
assert asset.is_file()
backup={'at':datetime.now(timezone.utc).isoformat(),'note':n,'cards':A('cardsInfo',cards=n['cards'])}
(R/'replace-own-image-before.json').write_text(json.dumps(backup,ensure_ascii=False,indent=2))
with escrita(A,'Substituir esquema próprio por slide MB58 27/10/2026',sync=False):
    media=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
    if not (media/asset.name).is_file():
        assert A('storeMediaFile',filename=asset.name,path=str(asset))==asset.name
    assert A('notesInfo',notes=[nid])[0]['fields']['Extra']['value']==before
    if before != new:
        A('updateNoteFields',note={'id':nid,'fields':{'Extra':new}})
after=A('notesInfo',notes=[nid])[0]
assert after['fields']['Extra']['value']==new
cards=A('cardsInfo',cards=after['cards']);db=open_store();updated=[]
for c in cards:
    vals=[v['value'] for v in sorted(c['fields'].values(),key=lambda f:f['order'])]
    db.execute('update explicacoes set hash=? where card_id=?',(card_hash(vals,c['ord']),c['cardId']))
    updated.append(c['cardId'])
db.commit();db.close()
(R/'replace-own-image-receipt.json').write_text(json.dumps({'nid':nid,'tab_hashes_updated':updated,'source':'aula MB58, slide 8','sync':'não iniciada'},ensure_ascii=False,indent=2))
print('source image replaced',nid,'tabs',len(updated))
