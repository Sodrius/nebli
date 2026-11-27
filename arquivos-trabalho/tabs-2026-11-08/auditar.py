import json
import sqlite3
from pathlib import Path
from nebli.decks import Anki
from nebli.explicacoes import collect, card_hash, store_path, problema_estilo, STYLE, style_version

root = Path(__file__).resolve().parent
call = Anki()
cards = collect(call, 'deck:NEBLI*')
with sqlite3.connect(store_path()) as db:
    saved = {r[0]: r[1:] for r in db.execute('select card_id, hash, status, texto, estilo from explicacoes')}
version = style_version(STYLE.read_text())
counts = dict(cards=0, faltando=0, desatualizada=0, revisar=0, vazio=0, formato_incompleto=0)
pending = []
samples = []
initial = set(json.loads((root / 'inventario.json').read_text())['pending'])
for card in cards:
    if 'NEBLI Teste gestos' in card['deckName']:
        continue
    counts['cards'] += 1
    fields = [f['value'] for f in sorted(card['fields'].values(), key=lambda f: f['order'])]
    row = saved.get(card['cardId'])
    reason = None
    if not row: reason = 'faltando'
    elif row[0] != card_hash(fields, card['ord']): reason = 'desatualizada'
    elif row[1] != 'ok': reason = 'revisar'
    elif not (row[2] or '').strip(): reason = 'vazio'
    elif row[3] == version and problema_estilo(row[2]): reason = 'formato_incompleto'
    if reason:
        counts[reason] += 1
        pending.append({'card': card['cardId'], 'reason': reason, 'deck': card['deckName']})
    if card['cardId'] in initial and row and row[1] == 'ok':
        samples.append({'card': card['cardId'], 'deck': card['deckName'], 'fields': card['fields'], 'texto': row[2]})
result = {'counts': counts, 'pending': pending}
(root / 'auditoria-final.json').write_text(json.dumps(result, ensure_ascii=False, indent=2))
(root / 'textos-gerados.json').write_text(json.dumps(samples, ensure_ascii=False, indent=2))
print(json.dumps(result, ensure_ascii=False), flush=True)
