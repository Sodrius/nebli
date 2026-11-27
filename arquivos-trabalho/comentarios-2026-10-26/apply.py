"""Preflight padrão; --apply grava um lote curto e sem sincronizar."""
import hashlib
import json
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

if '--fetch-cc0-graph' in sys.argv:
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
    from nebli.decks import Anki,escrita
    name='uc19-primeira-ordem-commons-20261027.png'
    url='https://upload.wikimedia.org/wikipedia/commons/d/d6/Varia%C3%A7%C3%A3o_da_concentra%C3%A7%C3%A3o_com_o_tempo_para_uma_cin%C3%A9tica_de_primeira_ordem.png'
    A=Anki()
    with escrita(A,'Imagem de cinética de primeira ordem 27/10/2026',sync=False):
        print(A('storeMediaFile',filename=name,url=url))
    raise SystemExit()
if '--lookup-first-order' in sys.argv or '--lookup-zero-order' in sys.argv:
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
    from nebli.decks import Anki
    A=Anki();ids=A('findNotes',query='"zero-order"' if '--lookup-zero-order' in sys.argv else '"first-order"')[:100]
    for n in A('notesInfo',notes=ids):
        f=n['fields'];txt=f.get('Text',{}).get('value','')
        ex=f.get('Extra',{}).get('value','')
        if 'order' in txt.lower() or 'order' in ex.lower():
            images={k:re.findall(r'<img[^>]+src="([^"]+)',v['value']) for k,v in f.items() if '<img' in v['value']}
            print(n['noteId'],txt[:180],images)
    raise SystemExit()
if '--feedback-27' in sys.argv:
    import feedback_27_apply
    raise SystemExit()
if '--replace-own-image' in sys.argv:
    import replace_own_image
    raise SystemExit()
if '--audit-feedback-27' in sys.argv:
    import feedback_27_audit
    raise SystemExit()

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki, escrita, em_tela
from nebli.explicacoes import open_store, card_hash, style_version, STYLE
from nebli.rotulos import canonical

R = Path(__file__).resolve().parent
O = R.parent / 'qualidade-2026-10-25'
rows = json.loads((R/'propostas.json').read_text())
sources = json.loads((O/'novas-notas-preparadas.json').read_text())
tabs = json.loads((R/'tabs-finais.json').read_text())
expected = json.loads((R/'cards-previstos.json').read_text())
idx = json.loads((R/'indices.json').read_text())
A = Anki()
assert A('getActiveProfile') == 'User 1'
ids = [x['nid'] for x in rows]
live = {n['noteId']: n for i in range(0,len(ids),100) for n in A('notesInfo',notes=ids[i:i+100])}
assert set(live) == set(ids), 'nota ausente'
protected = em_tela(A)
drift = []
for x in rows:
    before = {k:v['value'] for k,v in live[x['nid']]['fields'].items()}
    sha = hashlib.sha256(json.dumps(before,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
    if sha != x['before_sha256']:
        drift.append(x['nid'])
assert not drift, ('edição concorrente; rever',drift[:20])
oldcards = {c['cardId']:c for c in A('cardsInfo',cards=[cid for n in live.values() for cid in n['cards']])}
assert all(cid in oldcards for c in idx['aposentados'] for cid in [c['cid']])
assert len(tabs)==len(expected) and all(v['status']=='ok' and v['texto'] for v in tabs.values())
media = Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
assets=set()
for x in rows:
    for value in x.get('after',{}).values():
        assets.update(re.findall(r'<img[^>]+src="([^"]+)',value))
missing={n: next((p for p in (R/'media'/n,O/'media'/n) if p.is_file()),None) for n in assets if not (media/n).is_file()}
assert all(missing.values()), ('mídia sem arquivo',missing)
report={'profile':'User 1','proposals':len(rows),'protected':sorted(protected),'to_update':sum(x['nid'] not in protected and not x.get('retirar_por_duplicacao') for x in rows),'to_retire':sum(x['nid'] not in protected and bool(x.get('retirar_por_duplicacao')) for x in rows),'old_siblings_to_suspend':len(idx['aposentados']),'source_copies':len(sources),'tab_faces':len(tabs),'media_to_add':list(missing)}
(R/'preflight.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
if '--apply' not in sys.argv:
    print(json.dumps(report,ensure_ascii=False));sys.exit()

stamp=lambda:datetime.now(timezone.utc).isoformat()
backup={'notes':list(live.values()),'cards':list(oldcards.values()),'protected':sorted(protected),'at':stamp()}
(R/'apply-before.json').write_text(json.dumps(backup,ensure_ascii=False,indent=2))
new_notes=[];updated=[];retired=[];suspended=[];skipped=[]
with escrita(A,'Correção de comentários 26/10/2026',sync=False):
    for name,path in missing.items():
        assert A('storeMediaFile',filename=name,path=str(path)) == name
    for x in rows:
        nid=x['nid']
        if nid in protected or nid in em_tela(A):
            skipped.append(nid);continue
        if x.get('retirar_por_duplicacao'):
            cids=A('findCards',query=f'nid:{nid}')
            if cids:
                A('suspend',cards=cids);suspended.extend(cids)
            A('addTags',notes=[nid],tags='NEBLI::retirado::duplicacao-20261026')
            retired.append(nid)
            continue
        fields=x.get('after',{})
        if fields:
            A('updateNoteFields',note={'id':nid,'fields':fields})
        if x.get('add_tags'):
            A('addTags',notes=[nid],tags=' '.join(sorted(set(x['add_tags']))))
        updated.append(nid)
    for old in idx['aposentados']:
        if old['nid'] in skipped or old['nid'] in protected:continue
        A('suspend',cards=[old['cid']]);suspended.append(old['cid'])
    for req in sources:
        ass=req['associacoes']
        lesson=ass[0]['lesson']
        deck='NEBLI::UC03::P1::Imunologia::'+('Reconhecimento imune inato' if '-08-' in lesson else 'Mecanismos efetores da resposta imune')
        tags=['NEBLI::origem::AnKing',f"NEBLI::source::nid-{req['source_nid']}",'NEBLI::escopo::aula']
        for a in ass:
            tags += [f"NEBLI::{a['lesson']}",a['ordem_tag'],f"NEBLI::cor::{a['lesson']}::{a['cor']}"]
        new_id=A('addNote',note={'deckName':canonical(deck),'modelName':req['model'],'fields':req['fields'],'tags':sorted(set(tags)),'options':{'allowDuplicate':False}})
        assert new_id, req['source_nid']
        new_notes.append({'source_nid':req['source_nid'],'nid':new_id})

readback={n['noteId']:n for i in range(0,len(updated),100) for n in A('notesInfo',notes=updated[i:i+100])}
wrong=[nid for nid in updated if any(readback[nid]['fields'][k]['value']!=v for k,v in next(x['after'] for x in rows if x['nid']==nid).items())]
assert not wrong,('campos divergentes',wrong[:10])
affected=[cid for nid in updated for cid in readback[nid]['cards']]
affected += [cid for n in new_notes for cid in A('findCards',query=f"nid:{n['nid']}")]
after_cards={c['cardId']:c for c in A('cardsInfo',cards=affected)}
source_map={f"new-source-{n['source_nid']}":n['nid'] for n in new_notes}
predicted={(str(c['note']),c['ord']):c for c in expected}
db=open_store()
old_tabs={cid:db.execute('select * from explicacoes where card_id=?',(cid,)).fetchone() for cid in after_cards}
(R/'tabs-before.json').write_text(json.dumps({str(cid):v for cid,v in old_tabs.items()},ensure_ascii=False,indent=2))
tab_written=[]
for cid,c in after_cards.items():
    key=(str(c['note']),c['ord'])
    p=predicted.get(key)
    if p is None:
        p=predicted.get((next((s for s,n in source_map.items() if n==c['note']),''),c['ord']))
    if not p:continue
    tid=str(p['cardId'])
    tab=tabs.get(tid)
    assert tab and tab['status']=='ok' and tab['texto'],('Tab ausente',cid,tid)
    vals=[v['value'] for v in sorted(c['fields'].values(),key=lambda f:f['order'])]
    db.execute('insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)',(cid,c['note'],card_hash(vals,c['ord']),'ok',tab['texto'],'',style_version(STYLE.read_text()),'revisao-comentarios-2026-10-26',stamp()))
    tab_written.append(cid)
db.commit();db.close()
receipt={'updated':updated,'retired':retired,'new_notes':new_notes,'suspended_cards':sorted(set(suspended)),'skipped_on_screen':skipped,'tab_written':tab_written,'field_readback_errors':wrong,'sync':'não iniciada; usuário pode estar estudando','at':stamp()}
(R/'receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2))
print(json.dumps({k:len(v) if isinstance(v,list) else v for k,v in receipt.items()},ensure_ascii=False))
