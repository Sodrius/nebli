"""Aplica o lote de 27/10 em uma janela curta, preservando flags e histórico.

Sem --apply apenas verifica o estado vivo. Sync é pedido em etapa separada após auditoria.
"""
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita
from nebli.explicacoes import open_store, card_hash, style_version, STYLE

R = Path(__file__).resolve().parent
rows = json.loads((R / 'propostas.json').read_text())
retire = set(json.loads((R / 'retirar.json').read_text()))
tabs = json.loads((R / 'tabs.json').read_text())
meta = json.loads((R / 'tabs-meta.json').read_text())
if set(tabs) != set(meta) or any(v['status'] != 'ok' or not v['texto'] for v in tabs.values()):
    raise SystemExit('Tabs ausentes ou sem aprovação de estilo')
a = Anki()
ids = sorted({x['nid'] for x in rows} | retire)
live = {n['noteId']: n for n in a('notesInfo', notes=ids)}
if len({x['nid'] for x in rows}) != len(rows):
    raise SystemExit('Propostas com ID de nota duplicado')
missing_fields = {x['nid']: sorted(set(x['after']) - set(live[x['nid']]['fields']))
                  for x in rows if x['nid'] in live and set(x['after']) - set(live[x['nid']]['fields'])}
if missing_fields:
    raise SystemExit(f'Campos ausentes no modelo: {missing_fields}')


def values(note):
    return {k: v['value'] for k, v in note['fields'].items()}


def digest(fields):
    return hashlib.sha256(json.dumps(fields, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


drift = [x['nid'] for x in rows if x['nid'] not in live or digest(values(live[x['nid']])) != x['sha256']]
protected = sorted(em_tela(a))
plan = {'rows': len(rows), 'retire': len(retire), 'tabs': len(tabs), 'drift': drift,
        'em_tela': protected, 'assets': [p.name for p in sorted((R / 'media').glob('*.svg'))]}
print(json.dumps(plan, ensure_ascii=False))
if '--apply' not in sys.argv:
    raise SystemExit(bool(drift))
if drift:
    raise SystemExit('Edição concorrente detectada: atualizar propostas antes de aplicar')

before_cards = a('cardsInfo', cards=[cid for n in live.values() for cid in n['cards']])
(R / 'before.json').write_text(json.dumps({'at': datetime.now(timezone.utc).isoformat(),
                                            'notes': list(live.values()), 'cards': before_cards},
                                           ensure_ascii=False, indent=2))
initial_flags = {c['cardId']: c['flags'] for c in before_cards}
changed, skipped, orphan_cards, retired_cards = [], [], [], []
with escrita(a, 'Comentários 27/10 tarde', sync=False):
    protected = em_tela(a)
    current = {n['noteId']: n for n in a('notesInfo', notes=ids)}
    fresh = [x for x in rows if x['nid'] not in protected and digest(values(current[x['nid']])) == x['sha256']]
    skipped = [x['nid'] for x in rows if x not in fresh]
    media_actions = []
    for path in sorted((R / 'media').glob('*.svg')):
        media_actions.append({'action':'storeMediaFile','version':6,'params':{'filename':path.name,'path':str(path)}})
    if media_actions:
        outcomes = a('multi', actions=media_actions)
        if any(x.get('error') or x.get('result') is None for x in outcomes):
            raise RuntimeError(f'Mídia não armazenada: {outcomes}')
    actions = [{'action':'updateNoteFields','version':6,
                'params':{'note':{'id':x['nid'],'fields':x['after']}}} for x in fresh]
    if actions:
        outcomes = a('multi', actions=actions)
        if len(outcomes) != len(actions) or any(x.get('error') for x in outcomes):
            raise RuntimeError(f'Atualização parcial; conferir backup: {outcomes}')
    changed = [x['nid'] for x in fresh]
    for x in fresh:
        if 'Text' not in x['after']:
            continue
        wanted = {int(i)-1 for i in re.findall(r'\{\{c(\d+)::', x['after']['Text'])}
        for c in a('cardsInfo', cards=current[x['nid']]['cards']):
            if c['ord'] not in wanted and c['queue'] != -1:
                orphan_cards.append(c['cardId'])
    for nid in retire - protected:
        retired_cards.extend(current[nid]['cards'])
    suspend_ids = sorted(set(orphan_cards + retired_cards))
    if suspend_ids:
        a('suspend', cards=suspend_ids)
    tag_nids = sorted(retire - protected)
    if tag_nids:
        a('addTags', notes=tag_nids, tags='NEBLI::retirado::feedback-redundante')
    # O pedido de um organizador substituindo os isolados inclui torná-lo disponível.
    if 1792624477502 in changed:
        a('unsuspend', cards=current[1792624477502]['cards'])

after = {n['noteId']: n for n in a('notesInfo', notes=changed)}
for x in fresh:
    nid = x['nid']
    if any(after[nid]['fields'][k]['value'] != v for k, v in x['after'].items()):
        raise RuntimeError(f'Readback divergiu: {nid}')
card_ids = [cid for n in after.values() for cid in n['cards']]
card_info = {c['cardId']: c for c in a('cardsInfo', cards=card_ids)}
if any(c['flags'] != initial_flags.get(cid, c['flags']) for cid, c in card_info.items()):
    raise RuntimeError('Bandeira pessoal alterada')
db = open_store()
tabs_before, tab_written = {}, []
for cid, c in card_info.items():
    if str(cid) not in tabs:
        continue
    vals = [v['value'] for v in sorted(c['fields'].values(), key=lambda f:f['order'])]
    current_hash = card_hash(vals, c['ord'])
    if current_hash != meta[str(cid)]['hash']:
        raise RuntimeError(f'Tab com hash divergente: {cid}')
    tabs_before[str(cid)] = db.execute('select * from explicacoes where card_id=?', (cid,)).fetchone()
    db.execute('insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)',
               (cid, c['note'], current_hash, 'ok', tabs[str(cid)]['texto'], '',
                style_version(STYLE.read_text()), 'feedback-27-10-2026-tarde',
                datetime.now(timezone.utc).isoformat()))
    tab_written.append(cid)
(R / 'tabs-before.json').write_text(json.dumps(tabs_before, ensure_ascii=False, indent=2))
db.commit(); db.close()
receipt = {'changed':changed, 'skipped':skipped, 'orphans_suspended':sorted(set(orphan_cards)),
           'retired_notes':sorted(retire-protected), 'retired_cards':sorted(set(retired_cards)),
           'tabs_written':sorted(tab_written), 'flags_preserved':True,
           'sync':'não iniciada', 'at':datetime.now(timezone.utc).isoformat()}
(R / 'receipt.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2))
print(json.dumps({k:len(v) if isinstance(v,list) else v for k,v in receipt.items()},ensure_ascii=False))
