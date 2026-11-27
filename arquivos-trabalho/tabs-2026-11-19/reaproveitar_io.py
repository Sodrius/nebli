"""Revalida um Tab apenas se a única edição foi a restauração documentada de mídia."""
import json
from pathlib import Path
import sqlite3

from nebli import explicacoes as exp

pasta = Path(__file__).resolve().parent
corrida = pasta.parent / 'comentarios-2026-11-19'
plano = json.loads((corrida / 'io-plano.json').read_text())['notas']
notas = json.loads((corrida / 'io-notas-antes.json').read_text())
ordens = {n['noteId']: sorted(n['fields'], key=lambda k: n['fields'][k]['order']) for n in notas}
alvos = json.loads((pasta / 'alvos.json').read_text())
stage = pasta / 'explicacoes.sqlite'
colecao = exp.anki_base() / 'User 1' / 'collection.anki2'
novos = set(json.loads((pasta / 'novos.json').read_text()))
versao = exp.style_version(exp.STYLE.read_text())
reusados, gerar = [], []
with sqlite3.connect(colecao.as_uri()+'?mode=ro', uri=True) as col, sqlite3.connect(stage, timeout=15) as db:
    rows = {cid: (nid, ord_, fields) for cid, nid, ord_, fields in col.execute(
        'select cards.id, cards.nid, cards.ord, notes.flds from cards join notes on notes.id=cards.nid')
        if str(nid) in plano}
    saved = {r[0]: r[1:] for r in db.execute('select card_id, hash, status, texto, estilo from explicacoes')}
    updates = []
    for item in alvos:
        cid = item['cid']
        if cid in novos:
            continue
        row = rows.get(cid)
        if row:
            nid, ord_, fields = row
            alteracao = plano[str(nid)]
            antes = alteracao['antes']
            depois = antes | alteracao['depois']
            ordem = ordens[nid]
            original = exp.card_hash([antes[k] for k in ordem], ord_)
            esperado = [depois[k] for k in ordem]
            h, status, texto, estilo = saved[cid]
            if (h == original and fields.split('\x1f') == esperado and status == 'ok' and (texto or '').strip()
                    and (estilo != versao or not exp.problema_estilo(texto))):
                atual = exp.card_hash(esperado, ord_)
                updates.append((atual, cid))
                reusados.append({'cid': cid, 'nid': nid, 'antes': h, 'depois': atual})
                continue
        gerar.append(cid)
    db.executemany('update explicacoes set hash=? where card_id=?', updates)
(pasta/'reaproveitados.json').write_text(json.dumps(reusados, indent=1))
(pasta/'refazer.json').write_text(json.dumps(gerar))
print(f'{len(reusados)} revalidados após restauração de mídia; {len(gerar)} outros a gerar')
