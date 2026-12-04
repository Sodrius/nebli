# -*- coding: utf-8 -*-
"""busca/cobertura.tsv: uma linha por autoral, com os candidatos AnKing lidos na consulta do item que ele serve."""
import sys, re, pathlib
H = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(H)); sys.path.insert(0, str(H.parents[1]))
from plan import s3_autorais as S, s3b_organizadores as B
from nebli import gates_v21 as V
cons = {c['chave']: c for c in V.consultas(H)}
rows = ["chave\tconceito\tfonte_aula\tveredito\tlidos\tdecora\tdecisao"]
for a in S.A + B.O:
    nids = []
    for i in a['itens']:
        for t in cons.get(i, {}).get('top', []):
            if t.get('acervo') == 'AnKing' and str(t['nid']) not in nids: nids.append(str(t['nid']))
    cl = re.sub(r'<[^>]+>', '', re.findall(r'\{\{c\d+::(.*?)(?:::[^}]*)?\}\}', a['text'])[0])
    rows.append("\t".join([a['key'], re.sub(r'<[^>]+>', '', a['alvo']), 'apostila da aula (roteiro, fotos e Micopratica): ' + ', '.join(a['itens'][:3]), 'lacuna', ' '.join(nids[:5]), cl, a['lacuna']]))
(H / 'busca/cobertura.tsv').write_text('\n'.join(rows) + '\n')
print(len(rows) - 1)
