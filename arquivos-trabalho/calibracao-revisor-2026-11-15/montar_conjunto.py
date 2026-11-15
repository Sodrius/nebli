# -*- coding: utf-8 -*-
"""Conjunto de calibração com veredito conhecido de Davi.
POSITIVO: todos os comentários do card são elogio puro (sem nenhum padrão de defeito e sem negação).
NEGATIVO: há comentário com padrão de defeito e o card nunca foi elogiado puro."""
import json, re, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from classificar import carregar, classificar, ELOGIO
ROOT = Path('/Users/davisousa/NEBLI')
NEGA = r"\bnao gostei\b|\bnao curti\b|zuad|ruim|pessim|estranh|falta|pouco|melhor(ar|ia)|poderia|deveria|mas "
U = carregar()
porcard = {}
for x in U:
    if not x.get('card') or len(x['card']) < 25: continue
    porcard.setdefault(x['nid'], {'nid': x['nid'], 'card': x['card'], 'itens': []})['itens'].append(x)
pos, neg = [], []
for nid, d in porcard.items():
    elogio_puro = all(re.search(ELOGIO, i['_norm']) and not re.search(NEGA, i['_norm']) and not classificar(i) for i in d['itens'])
    defeitos = sorted({p for i in d['itens'] for p in classificar(i)})
    if elogio_puro:
        pos.append({'nid': nid, 'card': d['card'], 'comentarios': [i['comentario'] for i in d['itens']]})
    elif defeitos:
        neg.append({'nid': nid, 'card': d['card'], 'padroes': defeitos, 'comentarios': [i['comentario'] for i in d['itens']]})
neg.sort(key=lambda d: d['nid']); pos.sort(key=lambda d: d['nid'])
random.Random(20261115).shuffle(neg); random.Random(20261115).shuffle(pos)
dev = {'negativos': neg[:len(neg)//2], 'positivos': pos[:len(pos)//2]}
tes = {'negativos': neg[len(neg)//2:], 'positivos': pos[len(pos)//2:]}
out = ROOT/'arquivos-trabalho/calibracao-revisor-2026-11-15'
json.dump(dev, open(out/'conjunto-dev.json','w'), ensure_ascii=False, indent=1)
json.dump(tes, open(out/'conjunto-teste.json','w'), ensure_ascii=False, indent=1)
# amostra cega estratificada para medir (custo controlado)
from collections import Counter
alvo = Counter()
amostra = []
for d in tes['negativos']:
    p = d['padroes'][0]
    if alvo[p] < 6: alvo[p] += 1; amostra.append(d)
amostra = amostra[:34] + tes['positivos'][:14]
random.Random(7).shuffle(amostra)
cego = [{'id': f'T{i:03d}', 'card': d['card']} for i, d in enumerate(amostra)]
gab = {f'T{i:03d}': {'nid': d['nid'], 'veredito': 'defeito' if 'padroes' in d else 'bom',
                      'padroes': d.get('padroes', []), 'comentarios': d['comentarios']}
       for i, d in enumerate(amostra)}
json.dump(cego, open(out/'teste-cego.json','w'), ensure_ascii=False, indent=1)
json.dump(gab, open(out/'teste-gabarito.json','w'), ensure_ascii=False, indent=1)
print(f"negativos {len(neg)} | positivos {len(pos)} | amostra cega {len(cego)} ({sum(1 for g in gab.values() if g['veredito']=='defeito')} com defeito, {sum(1 for g in gab.values() if g['veredito']=='bom')} bons)")
print('padrões na amostra:', dict(Counter(p for g in gab.values() for p in g['padroes'])))
