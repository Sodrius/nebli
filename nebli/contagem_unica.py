"""Contagem por identidade de origem + ordinal; irmãos continuam diferentes."""
import re
from collections import defaultdict
from nebli.rotulos import canonical, in_tree


def counts(decks, rows, filtered=()):
    """rows: cid,nid,ord,did,odid,queue,type,tags,flds. Sem escrita."""
    buckets = defaultdict(lambda: [set(), set(), set()])
    filtered = set(filtered)
    for cid, nid, ordinal, did, odid, queue, typ, tags, fields in rows:
        source = re.search(r'(?:^|\s)NEBLI::source::nid-(\d+)(?:\s|$)', tags)
        # Somente cópias da mesma origem são equivalentes automaticamente.
        # Igualdade semântica exige curadoria; não colapsar irmãos ou IOs distintos.
        identity = (int(source.group(1)) if source else nid, ordinal)
        homes = [odid or did] + ([did] if did in filtered and odid else [])
        paths = set()
        for home in homes:
            name = decks.get(home, '')
            if not in_tree(name):
                continue
            parts = canonical(name).split('::')
            paths.update('::'.join(parts[:i]) for i in range(1, len(parts)+1))
        for path in paths:
            sets = buckets[path]
            sets[0].add(identity)
            if queue != -1:
                sets[1].add(identity)
            if typ == 0 and queue in (0, -3):
                sets[2].add(identity)
    return {did: tuple(len(s) for s in buckets[canonical(name)])
            for did, name in decks.items() if in_tree(name)}
