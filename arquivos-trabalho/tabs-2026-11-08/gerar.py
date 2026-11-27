import json
import sqlite3
from pathlib import Path
from nebli.decks import Anki
from nebli.explicacoes import collect, card_hash, store_path, generate, cobertura

root = Path(__file__).resolve().parent
call = Anki()
cards = collect(call, 'deck:NEBLI*')
with sqlite3.connect(store_path()) as db:
    db.backup(sqlite3.connect(root / 'tabs-antes.sqlite'))
    saved = {r[0]: r[1:] for r in db.execute('select card_id, hash, status from explicacoes')}
pending = []
tags = set()
note_ids = sorted({c['note'] for c in cards})
note_tags = {}
for start in range(0, len(note_ids), 500):
    note_tags.update({n['noteId']: n['tags'] for n in call('notesInfo', notes=note_ids[start:start + 500])})
for card in cards:
    if 'NEBLI Teste gestos' in card['deckName']:
        continue
    fields = [f['value'] for f in sorted(card['fields'].values(), key=lambda f: f['order'])]
    old = saved.get(card['cardId'])
    if old and old == (card_hash(fields, card['ord']), 'ok'):
        continue
    pending.append(card['cardId'])
    tags.update(t for t in note_tags[card['note']] if t.startswith('NEBLI::') and '2026-' in t and not any(x in t for x in ('::ordem::', '::cor::')))
if pending and not tags:
    raise RuntimeError('Pendências sem tags de aula')
query = '(' + ' or '.join('"tag:' + t + '"' for t in sorted(tags)) + ') deck:NEBLI* -"deck:NEBLI Teste gestos"'
(root / 'inventario.json').write_text(json.dumps({'pending': pending, 'tags': sorted(tags), 'query': query}, ensure_ascii=False, indent=2))
print(f'{len(pending)} pendências; {len(tags)} tags', flush=True)
if pending:
    generate(call, query, backend='codex', workers=5, batch_size=25, pending_only=True)
result = cobertura('deck:NEBLI* -"deck:NEBLI Teste gestos"', call=call)
(root / 'cobertura-final.json').write_text(json.dumps(result, ensure_ascii=False, indent=2))
print(json.dumps(result, ensure_ascii=False), flush=True)
