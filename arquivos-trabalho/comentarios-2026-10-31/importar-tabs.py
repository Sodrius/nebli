"""Importa apenas Tabs gerados com estilo atual e hash do card vivo."""
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from nebli.decks import Anki
from nebli.explicacoes import STYLE, card_hash, problema_estilo, store_path, style_version

RUN = Path(__file__).resolve().parent
files = [RUN / f'tabs-agent{i}.json' for i in range(1, 6)]
if any(not p.exists() for p in files):
    raise SystemExit('Ainda faltam lotes de Tabs')
rows = []
for path in files:
    data = json.loads(path.read_text())
    rows.extend(data.values() if isinstance(data, dict) else data)
ids = [int(r['card_id']) for r in rows]
if len(ids) != 250 or len(set(ids)) != 250:
    raise SystemExit('Esperados 250 IDs únicos')
style = style_version(STYLE.read_text())
if any(r.get('status') != 'ok' or (r.get('estilo') or r.get('style')) != style or
       problema_estilo(r.get('texto') or r.get('text')) for r in rows):
    raise SystemExit('Um ou mais Tabs não passaram no formato/estilo')
a = Anki()
cards = {}
for start in range(0, len(ids), 100):
    cards.update((c['cardId'], c) for c in a('cardsInfo', cards=ids[start:start + 100]) if c)
valid, stale = [], []
for row in rows:
    cid = int(row['card_id'])
    card = cards.get(cid)
    if not card or card['note'] != int(row['note_id']):
        stale.append(cid)
        continue
    fields = [f['value'] for f in sorted(card['fields'].values(), key=lambda f: f['order'])]
    if card_hash(fields, card['ord']) != row['hash']:
        stale.append(cid)
        continue
    valid.append(row)
if '--apply' in __import__('sys').argv:
    db = sqlite3.connect(store_path())
    before = {cid: db.execute('select * from explicacoes where card_id=?', (cid,)).fetchone()
              for cid in ids}
    (RUN / 'tabs-before-import.json').write_text(json.dumps(before, ensure_ascii=False))
    stamp = datetime.now(timezone.utc).isoformat()
    db.executemany('insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)', [
        (int(r['card_id']), int(r['note_id']), r['hash'], 'ok', r.get('texto') or r.get('text'),
         '', style, 'feedback-31-10-2026', stamp) for r in valid])
    db.commit()
    for r in valid:
        got = db.execute('select hash,estilo,status from explicacoes where card_id=?', (r['card_id'],)).fetchone()
        assert got == (r['hash'], style, 'ok')
    db.close()
receipt = {'generated': len(rows), 'imported' if '--apply' in __import__('sys').argv else 'eligible': len(valid),
           'stale': stale, 'style': style}
(RUN / 'tabs-import-receipt.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2))
print(json.dumps(receipt, ensure_ascii=False))
