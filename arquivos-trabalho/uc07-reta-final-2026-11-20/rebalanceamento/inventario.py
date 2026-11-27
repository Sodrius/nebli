import html
import json
import re
import sqlite3
from collections import Counter
from pathlib import Path

from nebli.rotulos import canonical
from nebli.suspensoes import COLECAO

OUT = Path(__file__).parent

def plain(value):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', value))).strip()

db = sqlite3.connect(COLECAO.as_uri() + '?mode=ro', uri=True)
db.row_factory = sqlite3.Row
db.create_collation('unicase', lambda a, b: (a.casefold()>b.casefold())-(a.casefold()<b.casefold()))
query = """
select c.id,c.nid,c.did,c.odid,c.queue,c.type,c.reps,c.lapses,c.ivl,c.due,c.ord,c.flags,
       n.tags,n.flds,m.name model,d.name deck,
       (select count(*) from revlog r where r.cid=c.id and r.ease>0) answers,
       (select ease from revlog r where r.cid=c.id and r.ease>0 order by id desc limit 1) last
from cards c join notes n on n.id=c.nid
join notetypes m on m.id=n.mid join decks d on d.id=case when c.odid then c.odid else c.did end
where d.name like 'NEBLI%UC07%' or (
    d.name like 'NEBLI%' and (
        n.tags like '%NEBLI::2026-uc07%' or lower(n.flds) like '%ampa%' or lower(n.flds) like '%nmda%'
        or lower(n.flds) like '%miotático%' or lower(n.flds) like '%reflexo%'
        or lower(n.flds) like '%papez%' or lower(n.flds) like '%limbic%' or lower(n.flds) like '%límbic%'
    )
)
order by d.name,c.id
"""
cards = []
for row in db.execute(query):
    c = dict(row)
    c['deck'] = canonical(c['deck'].replace('\x1f','::'))
    fields = c.pop('flds').split('\x1f')
    c['fields'] = [plain(f) for f in fields[:6]]
    c['front'] = c['fields'][0]
    c['imgs'] = re.findall(r'<img[^>]+src=["\']([^"\']+)', '\n'.join(fields))
    cards.append(c)
(OUT/'inventario.json').write_text(json.dumps(cards,ensure_ascii=False,indent=1))
for deck in sorted({c['deck'].split('::')[:][5] if len(c['deck'].split('::'))>5 else c['deck'] for c in cards}):
    group = [c for c in cards if (c['deck'].split('::')[5] if len(c['deck'].split('::'))>5 else c['deck']) == deck]
    print(deck,len(group),Counter((c['queue'],bool(c['answers'])) for c in group))
