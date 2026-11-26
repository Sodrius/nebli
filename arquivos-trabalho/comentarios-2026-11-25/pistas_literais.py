"""Troca pista parafraseada por trecho literal vizinho da lacuna (o resto da análise é do grupo).

    python3 arquivos-trabalho/comentarios-2026-11-25/pistas_literais.py G3a G9
"""
import json, re, sys
from pathlib import Path
P = Path(__file__).resolve().parent
sys.path.insert(0, str(P.parents[1]))
from nebli.revisao_feedback import texto
R = {i['nid']: i for i in json.loads((P / 'RODADA.json').read_text())['itens']}
for g in sys.argv[1:]:
    arq = P / f'propostas-{g}.json'
    ps, trocas = json.loads(arq.read_text()), 0
    for p in ps:
        if not p.get('reescrito'):
            continue
        c = dict(R[int(p['nid'])]['antes_campos']); c.update(p.get('campos') or {})
        frente = c.get('Text', '')
        visivel = texto(re.sub(r'\{\{c\d+::.*?\}\}', '', frente, flags=re.S))
        marcado = texto(re.sub(r'\{\{c\d+::.*?\}\}', ' \x00 ', frente, flags=re.S))
        partes = marcado.split('\x00')
        for k, j in enumerate(p['revisao_feedback'].get('lacunas', [])):
            if j.get('pista') and j['pista'] in visivel:
                continue
            depois = partes[k + 1] if k + 1 < len(partes) else ''
            antes = partes[k] if k < len(partes) else ''
            cand = re.split(r'[.;:]|\n', depois.strip())[0].split()[:9] or antes.strip().split()[-9:]
            pista = ' '.join(cand).strip(' ,')
            while pista and pista not in visivel:
                pista = ' '.join(pista.split()[:-1])
            if pista:
                j['pista'] = pista; trocas += 1
    arq.write_text(json.dumps(ps, ensure_ascii=False, indent=1), encoding='utf-8')
    print(g, trocas, 'pistas trocadas')
