"""uso: busca.py <regex frente+extra> [--deck regex] [--so nebli|ak|ref] [--max N] [--extra]
Imprime notas vivas: NEBLI (com aula), AnKing e Referências, frente resumida."""
import sys, re, json, pickle, os
sys.path.insert(0, "/Users/davisousa/NEBLI")
sys.path.insert(0, os.path.dirname(__file__))
from lib import cards, texto
cache = os.path.join(os.path.dirname(__file__), '.cache.pkl')
if os.path.exists(cache) and os.path.getmtime(cache) > __import__('time').time() - 3600:
    allc = pickle.load(open(cache, 'rb'))
else:
    allc = cards(); pickle.dump(allc, open(cache, 'wb'))
a = sys.argv[1:]
pat = re.compile(a[0], re.I)
deckre = re.compile(a[a.index('--deck') + 1], re.I) if '--deck' in a else None
so = a[a.index('--so') + 1] if '--so' in a else None
mx = int(a[a.index('--max') + 1]) if '--max' in a else 60
showx = '--extra' in a
def kind(r):
    d = ' '.join(r['decks'])
    if 'NEBLI::' in d: return 'NEBLI'
    if 'AnKing' in d or any(t.startswith('#AK_Step1') for t in r['tags']): return 'AK'
    if 'Refer' in d: return 'REF'
    return 'OUT'
n = 0
for r in allc.values():
    k = kind(r)
    if so and k.lower() != so: continue
    if k == 'OUT': continue
    if any('Only_Step_2' in t for t in r['tags']): continue
    body = ' '.join(r['f'][:2])
    if not pat.search(texto(body)): continue
    d = sorted(r['decks'])[0]
    if deckre and not deckre.search(d): continue
    d = re.sub(r'^NEBLI::Primeiro ano::\w+ semestre::', '', d)
    d = re.sub(r'^.*AnKing[^:]*::', 'AK::', d)
    susp = 'S' if all(q == -1 for q in r['queues']) else ''
    hy = ''.join(sorted({m.group(1) for t in r['tags'] for m in [re.search(r'HighYield::(\d)|::(\d)_?High', t)] if m and m.group(1)}))
    print(f"{k:5}{susp:1} {r['nid']} [{d[-55:]}]{(' HY'+hy) if hy else ''} :: {texto(r['f'][0])[:230]}")
    if showx: print('        └', texto(r['f'][1])[:200] if len(r['f']) > 1 else '')
    n += 1
    if n >= mx: print('... (corte)'); break
print(f'# {n} notas')
