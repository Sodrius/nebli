# -*- coding: utf-8 -*-
"""Compara o veredito do revisor com o gabarito (comentários reais de Davi)."""
import json, sys
from pathlib import Path
from collections import Counter, defaultdict
out = Path('/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15')
gab = json.load(open(out/'teste-gabarito.json'))
res = json.load(open(sys.argv[1] if len(sys.argv) > 1 else out/'teste-resultado.json'))
# o revisor não vê verso, imagem nem os outros cards: esses padrões não contam contra ele
CEGOS = {'verso-ruim', 'imagem', 'repeticao'}
vp = fn = fp = vn = 0
erros_fn, erros_fp, acertos_padrao = [], [], []
for tid, g in gab.items():
    r = res.get(tid)
    if not r: print('FALTA', tid); continue
    reprovou = r['veredito'] == 'reprovado'
    tem_defeito = g['veredito'] == 'defeito'
    # defeito que só existia no verso/imagem/duplicata é invisível para ele: não conta como falha
    visivel = tem_defeito and not set(g['padroes']) <= CEGOS
    if tem_defeito and not visivel:
        continue  # caso fora do alcance desta rodada
    if visivel and reprovou:
        vp += 1
        if set(r.get('padroes', [])) & set(g['padroes']): acertos_padrao.append(tid)
    elif visivel and not reprovou: fn += 1; erros_fn.append((tid, g['padroes'], g['comentarios'][0][:80]))
    elif not tem_defeito and reprovou: fp += 1; erros_fp.append((tid, r.get('padroes'), r.get('analise','')[:80]))
    else: vn += 1
tot_def, tot_bom = vp+fn, vn+fp
print(f"casos julgados: {tot_def+tot_bom} ({tot_def} com defeito visível, {tot_bom} aprovados por Davi)")
print(f"  pegou o defeito ............ {vp}/{tot_def}  ({100*vp/max(1,tot_def):.0f}%)")
print(f"  e acertou o padrão ......... {len(acertos_padrao)}/{max(1,vp)}  ({100*len(acertos_padrao)/max(1,vp):.0f}% dos que pegou)")
print(f"  deixou passar .............. {fn}")
print(f"  reprovou card que Davi aprovou {fp}/{tot_bom}  ({100*fp/max(1,tot_bom):.0f}%)")
if erros_fn:
    print("\n-- deixou passar:")
    for t, p, c in erros_fn[:10]: print(f"   {t} {p} | Davi: {c}")
if erros_fp:
    print("\n-- reprovou indevidamente:")
    for t, p, a in erros_fp[:10]: print(f"   {t} {p} | disse: {a}")
