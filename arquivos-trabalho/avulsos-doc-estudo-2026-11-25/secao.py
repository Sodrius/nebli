"""uso: secao.py <regex de tag> [--texto regex] : lista notas AnKing da seção, marcando ★ as já copiadas no NEBLI (mesma frente)."""
import sys, re, pickle, os
sys.path.insert(0, '/Users/davisousa/NEBLI'); sys.path.insert(0, os.path.dirname(__file__))
from lib import texto
c = pickle.load(open(os.path.join(os.path.dirname(__file__), '.cache.pkl'), 'rb'))
a = sys.argv[1:]; tr = re.compile(a[0], re.I)
txt = re.compile(a[a.index('--texto') + 1], re.I) if '--texto' in a else None
norm = lambda s: re.sub(r'\W+', '', texto(s).lower())[:120]
neb = {}
for r in c.values():
    if any('NEBLI::' in d for d in r['decks']):
        neb.setdefault(norm(r['f'][0]), []).append(r)
seen = 0
for r in sorted(c.values(), key=lambda r: r['nid']):
    if any('NEBLI::' in d for d in r['decks']): continue
    if not any(tr.search(t) for t in r['tags']): continue
    if any('Only_Step_2' in t for t in r['tags']): continue
    if txt and not txt.search(texto(' '.join(r['f'][:2]))): continue
    hy = ''.join(sorted({m.group(1) for t in r['tags'] for m in [re.search(r'HighYield::(\d)', t)] if m}))
    hit = neb.get(norm(r['f'][0]))
    mark = '★' + ','.join(sorted({re.sub(r'^.*::', '', d)[:22] for x in hit for d in x['decks']})) if hit else ''
    print(f"{r['nid']} HY{hy or '-'} {mark} :: {texto(r['f'][0])[:210]}")
    seen += 1
print('#', seen)
