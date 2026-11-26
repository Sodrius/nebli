"""Confere o revisao_feedback de propostas-<G>.json contra os campos finais (mesmo teste do aplicador).

    python3 arquivos-trabalho/comentarios-2026-11-25/conferir_rf.py G9
"""
import json, sys
from pathlib import Path
P = Path(__file__).resolve().parent
sys.path.insert(0, str(P.parents[1]))
from nebli.revisao_feedback import conferir, hash_campos
R = {i['nid']: i for i in json.loads((P / 'RODADA.json').read_text())['itens']}
ruins = 0
for p in json.loads((P / f'propostas-{sys.argv[1]}.json').read_text()):
    if not p.get('reescrito'):
        continue
    c = dict(R[int(p['nid'])]['antes_campos']); c.update(p.get('campos') or {})
    f = {k: c[k] for k in ('Text', 'Extra') if k in c}
    prob = conferir(f, dict(p.get('revisao_feedback') or {}, sha256=hash_campos(f)))
    if prob:
        ruins += 1
        print(p['nid'], prob)
print('ok' if not ruins else f'{ruins} com problema')
