# -*- coding: utf-8 -*-
"""Mede os revisores no card vivo inteiro (frente, verso, negrito, figura) contra o que Davi marcou."""
import json
from pathlib import Path
from collections import defaultdict
B=Path('/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15')
gab=json.load(open(B/'vivo-gabarito.json'))
R={k:(json.load(open(B/f'vivo-{k}.json')) if (B/f'vivo-{k}.json').exists() else None) for k in ('v1','v2','v3','opus')}
def medir(f,rot):
    vp=fn=fp=vn=0; tema_ok=0; por=defaultdict(lambda:[0,0])
    for t,g in gab.items():
        r=f(t)
        if r is None: return
        m,temas=r
        if g['veredito']=='defeito':
            for x in g['temas']: por[x][1]+=1
            if m:
                vp+=1; ok=set(temas)&set(g['temas']); tema_ok+=bool(ok)
                for x in g['temas']: por[x][0]+= (x in temas)
            else: fn+=1
        else: fp+=m; vn+=(not m)
    print(f"{rot:34s} marcados por Davi pegos {vp:2d}/{vp+fn} ({100*vp/max(1,vp+fn):3.0f}%) | mesmo tema {100*tema_ok/max(1,vp):3.0f}% | falso alarme {fp:2d}/{fp+vn} ({100*fp/max(1,fp+vn):3.0f}%)")
    print('      por tema (acertou o tema/total):',{k:f"{a}/{b}" for k,(a,b) in por.items()})
ind=lambda k: (lambda t:(R[k][t]['veredito']=='reprovado',R[k][t].get('temas',[]))) if R[k] else (lambda t:None)
def uni(ks,minimo):
    if not all(R[k] for k in ks): return lambda t:None
    return lambda t:(sum(R[k][t]['veredito']=='reprovado' for k in ks)>=minimo,[x for k in ks for x in R[k][t].get('temas',[])])
print(f"vivo: {sum(1 for g in gab.values() if g['veredito']=='defeito')} marcados por Davi, {sum(1 for g in gab.values() if g['veredito']=='bom')} aprovados\n")
medir(ind('v1'),'V1 checklist'); medir(ind('v2'),'V2 simula Davi'); medir(ind('v3'),'V3')
medir(uni(('v1','v2'),1),'V1 ou V2'); medir(uni(('v1','v2'),2),'V1 e V2'); medir(ind('opus'),'Sonnets + Opus organiza')
