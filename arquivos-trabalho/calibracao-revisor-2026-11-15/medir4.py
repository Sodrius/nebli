# -*- coding: utf-8 -*-
"""Compara arranjos de revisores no teste limpo (97 cards que a rubrica nunca viu)."""
import json, sys
from pathlib import Path
B=Path('/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15')
gab=json.load(open(B/'teste4-gabarito.json'))
if '--limpo' in sys.argv:
    _v=set(json.load(open(B/'teste4-validos.json'))); gab={k:v for k,v in gab.items() if k in _v}
def carrega(n):
    p=B/n
    return json.load(open(p)) if p.exists() else None
def medir(rep, rot):
    vp=fn=fp=vn=pad=0
    for t,g in gab.items():
        r=rep(t)
        if r is None: continue
        marcou,pads=r
        if g['veredito']=='defeito':
            if marcou:
                vp+=1; pad+= bool(set(pads)&set(g['padroes']))
            else: fn+=1
        else:
            fp+=marcou; vn+= (not marcou)
    rec=100*vp/max(1,vp+fn); fa=100*fp/max(1,fp+vn); prec=100*vp/max(1,vp+fp)
    print(f"{rot:44s} pegou {vp:2d}/{vp+fn} ({rec:3.0f}%) | padrão certo {100*pad/max(1,vp):3.0f}% | falso alarme {fp:2d}/{fp+vn} ({fa:3.0f}%) | precisão {prec:3.0f}%")
R={k:carrega(f'teste4-{k}.json') for k in ('r1','r2','r3','opus2','opus3','r4')}
ind=lambda k: (lambda t: (R[k][t]['veredito']=='reprovado', R[k][t].get('padroes',[])) if R[k] and t in R[k] else None)
def comb(ks, regra):
    def f(t):
        vs=[ind(k)(t) for k in ks]
        if any(v is None for v in vs): return None
        n=sum(v[0] for v in vs); pads=[p for v in vs if v[0] for p in v[1]]
        return ({'qualquer':n>=1,'maioria':n>=(len(ks)//2+1),'todos':n==len(ks)}[regra], pads)
    return f
print(f"teste limpo: {len(gab)} cards\n")
for k,rot in (('r1','R1 holístico (1 Sonnet)'),('r2','R2 checklist binário (1 Sonnet)'),('r3','R3 simula o Davi (1 Sonnet)')):
    if R[k]: medir(ind(k),rot)
if R['r1'] and R['r2']:
    print(); medir(comb(('r1','r2'),'qualquer'),'R1+R2 — qualquer um reprova')
    if R['r3']:
        medir(comb(('r1','r3'),'qualquer'),'R1+R3 — qualquer um reprova')
        medir(comb(('r2','r3'),'qualquer'),'R2+R3 — qualquer um reprova')
        medir(comb(('r1','r2','r3'),'qualquer'),'3 Sonnet — qualquer um reprova')
        medir(comb(('r1','r2','r3'),'maioria'),'3 Sonnet — maioria (2 de 3)')
        medir(comb(('r1','r2','r3'),'todos'),'3 Sonnet — unânime')
print()
for k,rot in (('opus2','2 Sonnet + Opus organiza'),('opus3','3 Sonnet + Opus organiza'),('r4','R4 (rodada extra)')):
    if R[k]: medir(ind(k),rot)
