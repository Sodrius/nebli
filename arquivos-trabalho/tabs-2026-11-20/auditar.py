"""Confere o alcance vivo sem confundir mudança de estilo com pendência."""
from collections import Counter
from contextlib import closing
import json
import sqlite3

from nebli.decks import Anki
from nebli import explicacoes as exp
from rodar import PASTA, BUSCA
from publicar import COLECAO


def main():
    ids = set(Anki()('findCards', query=BUSCA))
    version = exp.style_version(exp.STYLE.read_text())
    with closing(sqlite3.connect(exp.store_path().as_uri() + '?mode=ro', uri=True)) as db:
        saved = {r[0]: r[1:] for r in db.execute(
            'select card_id,hash,status,texto,estilo from explicacoes') if r[0] in ids}
    counts = Counter()
    pending = []
    empty = json.loads((PASTA / 'vazios-conferidos.json').read_text())
    with closing(sqlite3.connect(COLECAO.as_uri() + '?mode=ro', uri=True)) as db:
        for cid,nid,ord_,fields,tags in db.execute(
                'select c.id,c.nid,c.ord,n.flds,n.tags from cards c join notes n on c.nid=n.id'):
            if cid not in ids:
                continue
            data = fields.split('\x1f')
            digest = exp.card_hash(data, ord_)
            row = saved.get(cid)
            if str(cid) in empty and not exp.hidden_target(
                    {str(i): {'value': value} for i, value in enumerate(data)}, ord_):
                counts['irmao_sem_cloze'] += 1
                continue
            if not row or row[1]=='ok' and not (row[2] or '').strip():
                status = 'faltando'
            elif row[0] != digest:
                status = 'alterado'
            elif row[1] != 'ok':
                status = 'revisar'
            elif row[3] == version and exp.problema_estilo(row[2]):
                status = 'formato_incompleto'
            else:
                counts['valido'] += 1
                continue
            counts[status] += 1
            pending.append(dict(cid=cid,nid=nid,ord=ord_,hash=digest,status=status,
                                tags=[t for t in tags.split() if t.startswith('NEBLI::2026-')]))
    report = {'total': len(ids), 'contagens': dict(counts), 'pendentes': pending}
    (PASTA / 'auditoria-viva.json').write_text(json.dumps(report,ensure_ascii=False,indent=1))
    print(report['total'], report['contagens'])


if __name__ == '__main__':
    main()
