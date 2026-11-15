# -*- coding: utf-8 -*-
"""Mede o revisor contra o veredito real (comentário de Davi, leech do Anki, retenção alta)."""
import json,sys
from pathlib import Path
from collections import Counter,defaultdict
OUT=Path('/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15')
gab=json.load(open(OUT/'teste2-gabarito.json')); res=json.load(open(OUT/'teste2-resultado.json'))
vp=fn=fp=vn=0; acerto_pad=0; erros_fn=[]; erros_fp=[]; por_pad=defaultdict(lambda:[0,0])
for tid,g in gab.items():
    r=res.get(tid)
    if not r: print('FALTA',tid); continue
    rep=r['veredito']=='reprovado'; defeito=g['veredito']=='defeito'
    if defeito:
        p=g['padroes'][0]; por_pad[p][1]+=1
        if rep:
            vp+=1; por_pad[p][0]+=1
            if set(r.get('padroes',[]))&set(g['padroes']): acerto_pad+=1
        else: fn+=1; erros_fn.append((tid,g['padroes'],(g['comentarios'] or [g['fonte']])[0][:70]))
    else:
        if rep: fp+=1; erros_fp.append((tid,r.get('padroes'),g['fonte'],r.get('analise','')[:70]))
        else: vn+=1
nd,nb=vp+fn,vn+fp
print(f"casos: {nd+nb} | com defeito {nd} | bons {nb}")
print(f"  pegou o defeito ................ {vp}/{nd} ({100*vp/nd:.0f}%)")
print(f"  acertou o padrão ............... {acerto_pad}/{vp} ({100*acerto_pad/max(1,vp):.0f}%)")
print(f"  reprovou card bom (falso alarme) {fp}/{nb} ({100*fp/nb:.0f}%)")
print(f"\npor padrão (pegou/total):")
for p,(a,b) in sorted(por_pad.items(),key=lambda x:-x[1][1]): print(f"   {p:18s} {a}/{b}")
print("\n-- deixou passar:"); [print(f"   {t} {p} | {c}") for t,p,c in erros_fn[:12]]
print("\n-- falso alarme:"); [print(f"   {t} {p} | era: {f} | disse: {a}") for t,p,f,a in erros_fp[:10]]
