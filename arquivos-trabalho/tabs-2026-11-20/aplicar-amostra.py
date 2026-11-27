import json
import sqlite3
import time
from pathlib import Path
from nebli import explicacoes as exp
from nebli.decks import Anki, em_tela

pasta = Path(__file__).resolve().parent
rows = {int(cid): row for cid, row in json.loads((pasta/'ajustes-de-amostra.json').read_text()).items()}
a = Anki()
cards = a('cardsInfo', cards=list(rows))
on_screen = em_tela(a)
style = exp.style_version(exp.STYLE.read_text())
now = time.strftime('%Y-%m-%d %H:%M:%S')
sources = {}
with sqlite3.connect(exp.store_path(), timeout=10) as db:
    for card in cards:
        cid = card['cardId']
        if card['note'] in on_screen:
            continue
        text = rows[cid]['texto']
        assert exp.problema_estilo(text) is None
        values = sorted(card['fields'].values(), key=lambda f: f['order'])
        digest = exp.card_hash([f['value'] for f in values], card['ord'])
        updated = db.execute("update explicacoes set texto=?,modelo=?,gerado_em=? "
                             "where card_id=? and hash=? and estilo=? and modelo='sonnet'",
                             (text, 'codex-revisado', now, cid, digest, style))
        if updated.rowcount:
            sources[cid] = [dict(titulo='Conferência editorial', url=url) for url in rows[cid]['fontes']]
if sources:
    with (pasta/'fontes.jsonl').open('a') as file:
        file.write(json.dumps(sources, ensure_ascii=False) + '\n')
print('Ajustes aplicados:', sorted(sources))
