# -*- coding: utf-8 -*-
"""medir6.py dev|final — mede cada revisor, as combinações e o organizador contra o veredito real."""
import json, sys
from pathlib import Path
B=Path('/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15'); alvo=sys.argv[1]
gab=json.load(open(B/f'v6-{alvo}-gabarito.json')); vaz=set(json.load(open(B/f'v6-{alvo}-vazados.json')))
gab={k:v for k,v in gab.items() if k not in vaz}
def L(n):
    p=B/f'v6-{alvo}-{n}.json'; return json.load(open(p)) if p.exists() else None
R={k:L(k) for k in ('s1','s2','s3','opus','opus_b','opus_c')}
def medir(f,rot,mostra=False):
    vp=fn=fp=vn=0; perdeu=[]; alarme=[]
    for t,g in gab.items():
        m=f(t)
        if m is None: return
        if g['veredito']=='defeito':
            vp+=m; fn+=(not m)
            if not m: perdeu.append((t,g['padroes']))
        else:
            fp+=m; vn+=(not m)
            if m: alarme.append(t)
    print(f"{rot:40s} defeitos {vp:2d}/{vp+fn} ({100*vp/max(1,vp+fn):3.0f}%) | falso alarme {fp:2d}/{fp+vn} ({100*fp/max(1,fp+vn):3.0f}%)")
    if mostra: print('     perdeu:',perdeu,'\n     alarmou:',alarme)
ind=lambda k: (lambda t: R[k][t]['veredito']=='reprovado') if R[k] else (lambda t: None)
def voto(ks,minimo): return (lambda t: sum(R[k][t]['veredito']=='reprovado' for k in ks)>=minimo) if all(R[k] for k in ks) else (lambda t: None)
print(f"{alvo}: {sum(1 for g in gab.values() if g['veredito']=='defeito')} com defeito, {sum(1 for g in gab.values() if g['veredito']=='bom')} bons\n")
medir(ind('s1'),'S1 checklist'); medir(ind('s2'),'S2 simula Davi'); medir(ind('s3'),'S3 caçador')
medir(voto(('s1','s2','s3'),1),'qualquer um dos 3'); medir(voto(('s1','s2','s3'),2),'2 de 3'); medir(voto(('s1','s2'),1),'S1 ou S2'); medir(voto(('s2','s3'),1),'S2 ou S3')
print()
for k,rot in (('opus','3 Sonnet + Opus organiza'),('opus_b','variante B'),('opus_c','variante C')): medir(ind(k),rot,mostra=True)
