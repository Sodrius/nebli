from collections import Counter
import sqlite3

from nebli.decks import Anki
from nebli.explicacoes import STYLE, card_hash, collect, problema_estilo, store_path, style_version

call = Anki()
cards = collect(call, 'deck:NEBLI*')
with sqlite3.connect(store_path()) as db:
    saved = {row[0]: row[1:] for row in db.execute('select card_id, hash, status, texto, estilo from explicacoes')}
missing = Counter()
changed = Counter()
review = Counter()
empty = Counter()
format_invalid = Counter()
current_style = style_version(STYLE.read_text(encoding='utf-8'))
for card in cards:
    fields = [f['value'] for f in sorted(card['fields'].values(), key=lambda f: f['order'])]
    row = saved.get(card['cardId'])
    if row is None:
        missing[card['deckName']] += 1
    elif row[0] != card_hash(fields, card['ord']):
        changed[card['deckName']] += 1
    elif row[1] != 'ok':
        review[card['deckName']] += 1
    elif not (row[2] or '').strip():
        empty[card['deckName']] += 1
    elif row[3] == current_style and problema_estilo(row[2]):
        format_invalid[card['deckName']] += 1
print('cards', len(cards), 'missing', sum(missing.values()), 'changed', sum(changed.values()), 'review', sum(review.values()), 'empty', sum(empty.values()), 'invalid_current_format', sum(format_invalid.values()))
for deck, n in missing.most_common():
    print(f'{n:4} missing | {changed[deck]:4} changed | {review[deck]:4} review | {deck}')
for deck, n in changed.most_common():
    if deck not in missing:
        print(f'{0:4} missing | {n:4} changed | {review[deck]:4} review | {deck}')
for deck, n in review.most_common():
    if deck not in missing and deck not in changed:
        print(f'{0:4} missing | {0:4} changed | {n:4} review | {deck}')
for deck, n in (empty + format_invalid).most_common():
    print(f'{empty[deck]:4} empty | {format_invalid[deck]:4} invalid_current_format | {deck}')
