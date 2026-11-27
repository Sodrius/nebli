import json
import sqlite3
from collections import Counter
from pathlib import Path

from nebli.rotulos import canonical
from nebli.suspensoes import COLECAO

base = Path(__file__).parent
cards = json.loads((base/'inventario.json').read_text())
originals = {c['id']: c for c in json.loads((base.parent/'selecao.json').read_text())}
deck_id = json.loads((base.parent/'instalado.json').read_text())['id']

# Primeiros itens de cada tema são os alvos mais cobrados ou fundamentais.
groups = {
    'Arco reflexo': '''
        @1792624810931 3005 @1782836115418 3006 3007 3008 @1792624810934
        @1792624810938 @1792624810939 @1782836115421 @1782836115423 361 731 732
    ''',
    'AMPA, NMDA e plasticidade': '''
        0 1 3 2 4 10 7 8 9 11 5
    ''',
    'Irrigação arterial': '''
        2830 2633 2686 2622 2810 2638 2648 2788 2621 2632 2639 2619 2637 2823
        2616 2627 2625 2643 2649 2654 2655 2656 2681 2615 2653
    ''',
    'Núcleos da base e cápsula interna': '''
        2552 2531 2530 2542 2610 2601 2613 2594 2596 2555 2514 2556 2553
        2560 2559 2584 2585 2611 2589 2167 2606 2607
    ''',
    'Pares cranianos': '''
        1745 1746 1747 1748 1713 1053 1749 1750 1627 1201 1632 799 1629
        1615 1547 1545 1622 1742 1744 1633 1634 1635 1644 1645 1646
        1668 1640 1641 1642 1351 1751 1752 1648 1649 1650 1653 1655
        1154 1604 1631 1643 1647 1046 1652 1610 1609 1619 1730 1734
        1691 1672
    ''',
    'Sistema límbico': '''
        2506 2182 2183 2223 2054 2195 2192 2186 2466 2441 2222 2308 2561
    ''',
    'Sistema nervoso autônomo': '''
        3030 3028 3166 1411 3119 3091 3092 3099 3100 3086 3115 3116 3118
        3165 3162 3157 3158 3159 3146 3179
    ''',
    'Ventrículos, líquor e meninges': '''
        2992 2991 2984 2987 2988 1963 2885 2935 2890 2936 2937 2957
        2960 2961 2952 2942 2176 2177 1771
    ''',
    'Estruturas macroscópicas e cortes': '''
        1980 2446 2226 2447 @1782836115480 @1782836116099 2051 2149 2449 2451 2272 2454 2229 2461 2462 2464 2465
        2504 2467 2493 1975 2005 3218 1007 2487
    ''',
}

extra_ids = [int(x[1:]) for source in groups.values() for x in source.split() if x.startswith('@')]
cx=sqlite3.connect(COLECAO.as_uri()+'?mode=ro', uri=True)
cx.row_factory=sqlite3.Row

def from_database(cid):
    row=cx.execute('''
        select c.id,c.nid,c.did,c.odid,c.queue,c.type,c.reps,c.lapses,c.ivl,c.due,c.ord,c.flags,
               n.tags,n.flds,m.name model,d.name deck,
               (select count(*) from revlog r where r.cid=c.id and r.ease>0) answers
        from cards c join notes n on n.id=c.nid join notetypes m on m.id=n.mid
        join decks d on d.id=c.did where c.id=?
    ''',(cid,)).fetchone()
    c=dict(row)
    c['deck']=canonical(c['deck'].replace('\x1f','::'))
    c['front']=c.pop('flds').split('\x1f')[0]
    return c

extra={str(cid):from_database(cid) for cid in extra_ids}
result=[]
for topic, raw in groups.items():
    count=len(raw.split())
    for pos, key in enumerate(raw.split(),1):
        if '?' in key:
            print('PENDENTE',topic,key)
            continue
        c=extra[key[1:]] if key.startswith('@') else cards[int(key)]
        assert c['queue'] in (0,-1) and c['type']==0 and not c['answers'] and not c['reps'],(topic,key,c)
        assert c['flags']&7!=1 and 'NEBLI::retirado' not in c['tags'],(topic,key,c['id'])
        assert not c['odid'] or c['did']==deck_id,(topic,key,c['did'])
        suspended=originals[c['id']]['queue']==-1 if c['id'] in originals else c['queue']==-1
        result.append(dict(c, serial=key, topic=topic, core=pos <= (count+1)//2, suspended=suspended))
assert len({c['id'] for c in result}) == len(result)
print('Total',len(result),'núcleo',sum(c['core'] for c in result),'suspensos',sum(c['suspended'] for c in result))
print('Mantidos',sum(c['id'] in originals for c in result))
print(Counter(c['topic'] for c in result))
(base/'selecao.json').write_text(json.dumps(result,ensure_ascii=False,indent=1))
