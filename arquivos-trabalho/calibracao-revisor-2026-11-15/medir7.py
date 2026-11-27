# -*- coding: utf-8 -*-
"""medir7.py dev|final — mede cada revisor do v7, combinações, e um peso por checagem (ajustado no dev; no final só aplica)."""
import json, sys, re
from pathlib import Path
import numpy as np
B=Path('/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15'); alvo=sys.argv[1]
def carrega(al):
    g=json.load(open(B/f'v7-{al}-gabarito.json')); E={x['id']:x for x in json.load(open(B/f'v7-{al}-entrada.json'))}
    R={k:json.load(open(B/f'v7-{al}-{k}.json')) for k in ('a','b','img') if (B/f'v7-{al}-{k}.json').exists()}
    return g,E,R
g,E,R=carrega(alvo)
y=lambda t,g=g: g[t]['veredito']=='defeito'
def medir(f,rot,gg=g,mostra=False):
    ids=list(gg); vp=sum(1 for t in ids if y(t,gg) and f(t)); P=sum(1 for t in ids if y(t,gg)); fp=sum(1 for t in ids if not y(t,gg) and f(t)); N=len(ids)-P
    print(f"{rot:44s} defeitos {vp:2d}/{P} ({100*vp/max(1,P):3.0f}%) | falso alarme {fp:2d}/{N} ({100*fp/max(1,N):3.0f}%)")
    if mostra:
        print('   perdeu:',[(t,gg[t]['temas'],gg[t]['davi'][:40]) for t in ids if y(t,gg) and not f(t)]); print('   alarmou:',[(t,gg[t]['origem']) for t in ids if not y(t,gg) and f(t)])
rep=lambda k,R=R: (lambda t: R[k].get(t,{}).get('veredito')=='reprovado')
conf=lambda k,c,R=R: (lambda t: R[k].get(t,{}).get('confianca',0)>=c)
print(alvo,':',sum(y(t) for t in g),'defeito,',sum(not y(t) for t in g),'bons\n')
for k in R: medir(rep(k),f'{k} veredito')
if 'a' in R and 'b' in R:
    medir(lambda t: rep('a')(t) or rep('b')(t),'a OU b'); medir(lambda t: rep('a')(t) and rep('b')(t),'a E b')
    if 'img' in R: medir(lambda t: rep('a')(t) or rep('b')(t) or rep('img')(t),'qualquer um'); medir(lambda t: sum((rep('a')(t),rep('b')(t),rep('img')(t)))>=2,'2 de 3')
    for c in (40,50,60,70): medir(lambda t,c=c: (R['a'][t].get('confianca',0)+R['b'][t].get('confianca',0))/2>=c,f'média da confiança a,b >= {c}')
    medir(lambda t: any(R[k][t].get('gravidade')=='grave' and R[k][t]['veredito']=='reprovado' for k in 'ab'),'grave em a ou b')
# por checagem: precisão no conjunto
print('\nchecagem (quantos defeitos / quantos bons acendem):')
CH=sorted({c for k in R for v in R[k].values() for c in v.get('checks',{})})
for k in R:
    for c in CH:
        vp=sum(1 for t in g if y(t) and R[k].get(t,{}).get('checks',{}).get(c)); fp=sum(1 for t in g if not y(t) and R[k].get(t,{}).get('checks',{}).get(c))
        if vp+fp: print(f'  {k:4s}{c:22s} {vp:2d} / {fp:2d}')
# vetor de características e modelo com peso
def feats(t,E,R):
    f=[]
    for k in ('a','b','img'):
        ch=R.get(k,{}).get(t,{}).get('checks',{})
        f+= [float(bool(ch.get(c))) for c in CH if (k!='img' or c.startswith('img'))]
        f.append(R.get(k,{}).get(t,{}).get('confianca',0)/100)
    L=' | '.join(E[t]['lint'])
    m=re.search(r'em (\d+) notas',L); f.append(min(int(m.group(1)),12)/12 if m else 0)
    f.append(float('negrito na frente: 0' in L)); f.append(float('card sem figura' in L)); f.append(float('raiz da resposta' in L))
    return f
def ajusta(X,Y,l2=1.0):
    X=np.c_[np.ones(len(X)),X]; w=np.zeros(X.shape[1])
    for _ in range(3000):
        p=1/(1+np.exp(-X@w)); gr=X.T@(p-Y)/len(Y)+l2*np.r_[0,w[1:]]/len(Y); w-=0.5*gr
    return w
pred=lambda w,X: 1/(1+np.exp(-np.c_[np.ones(len(X)),X]@w))
gd,Ed,Rd=carrega('dev')
if len(Rd)==3:
    ids=list(gd); X=np.array([feats(t,Ed,Rd) for t in ids]); Y=np.array([float(gd[t]['veredito']=='defeito') for t in ids])
    # validação deixando um de fora, no dev
    loo=np.array([pred(ajusta(np.delete(X,i,0),np.delete(Y,i)),X[i:i+1])[0] for i in range(len(ids))])
    print('\npeso por checagem — dev, cada card previsto sem ele no ajuste:')
    melhor=None
    for c in (0.3,0.4,0.5,0.6,0.7):
        vp=int(((loo>=c)&(Y==1)).sum()); fp=int(((loo>=c)&(Y==0)).sum()); print(f'  corte {c}: defeitos {vp}/{int(Y.sum())} ({100*vp/Y.sum():.0f}%) | falso alarme {fp}/{int((1-Y).sum())} ({100*fp/(1-Y).sum():.0f}%)')
    if alvo=='final' and len(R)==3:
        w=ajusta(X,Y); idf=list(g); Xf=np.array([feats(t,E,R) for t in idf]); pf=dict(zip(idf,pred(w,Xf)))
        print('\npeso ajustado no dev, aplicado ao final (sem olhar o final):')
        for c in (0.3,0.4,0.5,0.6,0.7): medir(lambda t,c=c: pf[t]>=c,f'  corte {c}',mostra=(c==0.5))
