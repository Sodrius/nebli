"""Confere a versão dos cards e publica somente os Tabs completos do lote."""
from collections import Counter
from contextlib import closing
import json
import hashlib
import sqlite3
import re

from nebli import explicacoes as exp
from nebli.decks import Anki, em_tela
from rodar import PASTA, STAGE

MEDIA = exp.anki_base() / 'User 1' / 'collection.media'
COLECAO = MEDIA.parent / 'collection.anki2'
LINK = re.compile(r'\[([^\[\]\n]*(?:\[[^\[\]\n]*\][^\[\]\n]*)*)\]\((https?://[^\s)]+)\)')
SERIE_LINKS = re.compile(r'[ \t]*' + LINK.pattern + r'(?:[ \t]*[·;,]?[ \t]*' + LINK.pattern + r')*')


def texto_para_tab(text):
    links = [{"titulo": label, "url": url} for label, url in LINK.findall(text)]
    text = SERIE_LINKS.sub('', text)
    text = re.sub(r'\*\*([^*\n]+)\*\*', r'\1', text)
    return '\n'.join(line.rstrip() for line in text.splitlines()).strip(), links


def main():
    targets = json.loads((PASTA / 'recortes.json').read_text())
    sensitive = set(targets['sensivel'])
    reviewed_path = PASTA / 'conceituais-conferidos.json'
    reviewed = json.loads(reviewed_path.read_text()) if reviewed_path.exists() else {}
    figures_path = PASTA / 'figuras-candidatas.json'
    figures = json.loads(figures_path.read_text()) if figures_path.exists() else {}
    ids = sensitive.union(targets['gerar'])
    with closing(sqlite3.connect(COLECAO.as_uri()+'?mode=ro', uri=True)) as db:
        digests = {cid: (nid, exp.card_hash(fields.split('\x1f'), ord_)) for cid,nid,ord_,fields in db.execute(
            'select c.id,c.nid,c.ord,n.flds from cards c join notes n on n.id=c.nid') if cid in ids}
    version = exp.style_version(exp.STYLE.read_text())
    with closing(sqlite3.connect(STAGE.as_uri()+'?mode=ro', uri=True)) as db:
        ready = {row[0]: row for row in db.execute(
            'select * from explicacoes where estilo=?', (version,)) if row[0] in ids}
    published, already, attached, pending, expected, sources = [], [], [], {}, {}, {}
    with closing(sqlite3.connect(exp.store_path(), timeout=15)) as db, db:
        on_screen = em_tela(Anki())
        db.execute('begin immediate')
        existing = {row[0]:row[1:] for row in db.execute(
            'select card_id,hash,status,texto,estilo from explicacoes') if row[0] in ids}
        for cid in sorted(ids):
            if cid not in digests:
                pending[cid] = 'card retirado durante o lote'
                continue
            nid, digest = digests[cid]
            old = existing.get(cid)
            if old and old[:2] == (digest, 'ok') and (old[2] or '').strip() and (
                    old[3] != version or not exp.problema_estilo(old[2])):
                already.append(cid)
                continue
            row = ready.get(cid)
            if row is None or row[1:3] != (nid,digest):
                pending[cid] = 'aguarda Tab para o card atual'
                continue
            if row[3] != 'ok' or exp.problema_estilo(row[4]):
                pending[cid] = 'resposta incompleta ou marcada para revisão'
                continue
            if cid in sensitive and str(cid) not in reviewed:
                pending[cid] = 'aguarda conferência do conteúdo'
                continue
            if cid in sensitive and reviewed[str(cid)] != hashlib.sha256(row[4].encode()).hexdigest():
                pending[cid] = 'conteúdo mudou depois da conferência'
                continue
            if nid in on_screen:
                pending[cid] = 'nota em tela'
                continue
            text, links = texto_para_tab(row[4])
            if exp.problema_estilo(text):
                pending[cid] = 'formato incompleto depois da extração de links'
                continue
            row = (*row[:4], text, *row[5:])
            expected[cid] = row
            if links:
                sources[cid] = links
            db.execute('insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)', row)
            published.append(cid)
            figure = figures.get(str(cid))
            if figure and figure['hash'] == digest and (MEDIA / figure['arquivo']).is_file():
                name = figure['nome']
                cur = db.execute(
                    'insert or ignore into explicacao_imagens(card_id,hash,arquivo,alternativo,legenda) '
                    'values (?,?,?,?,?)', (cid, digest, figure['arquivo'],
                                           f'Ilustração com destaque para {name}.', 'Kenhub'))
                if cur.rowcount:
                    attached.append(cid)
        for cid in published:
            check = db.execute('select * from explicacoes where card_id=?', (cid,)).fetchone()
            if check != expected[cid]:
                raise RuntimeError(f'Releitura divergente para {cid}.')
    if sources:
        with (PASTA / 'fontes.jsonl').open('a') as file:
            file.write(json.dumps(sources, ensure_ascii=False) + '\n')
    log = PASTA / 'publicacao.jsonl'
    with log.open('a') as file:
        file.write(json.dumps(dict(publicados=published, ja_validos=already, imagens=attached, pendentes=pending),
                              ensure_ascii=False) + '\n')
    print(f'{len(published)} publicados, {len(already)} já válidos, {len(attached)} imagens.')
    print(Counter(pending.values()))


if __name__ == '__main__':
    main()
