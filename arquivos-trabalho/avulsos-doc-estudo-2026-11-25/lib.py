"""Leitura somente-leitura da coleção para a rodada de avulsos de 25/11."""
import re, sqlite3, html
from pathlib import Path
from nebli.rotulos import canonical

P = Path.home() / 'Library/Application Support/Anki2/User 1/collection.anki2'

def db():
    c = sqlite3.connect(P.as_uri() + '?mode=ro', uri=True)
    c.create_collation('unicase', lambda a, b: (a.casefold() > b.casefold()) - (a.casefold() < b.casefold()))
    return c

def texto(s):
    s = re.sub(r'<br\s*/?>', ' / ', s or '')
    s = re.sub(r'<img[^>]*>', '[img]', s)
    s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(s).strip()

def cards():
    """Uma linha por nota: nid, deck canônico, tags, campos, modelo, filas."""
    c = db()
    decks = {i: canonical(n.replace('\x1f', '::')) for i, n in c.execute('select id,name from decks')}
    models = dict(c.execute('select id,name from notetypes'))
    out = {}
    for nid, mid, tags, flds, did, queue, flags in c.execute(
            'select n.id,n.mid,n.tags,n.flds,c.did,c.queue,c.flags from notes n join cards c on c.nid=n.id'):
        r = out.setdefault(nid, dict(nid=nid, model=models.get(mid), tags=tags.split(), f=flds.split('\x1f'),
                                     decks=set(), queues=[], flags=[]))
        r['decks'].add(decks.get(did, '?')); r['queues'].append(queue); r['flags'].append(flags)
    return out
