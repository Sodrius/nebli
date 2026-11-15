# -*- coding: utf-8 -*-
"""Dados v6: junta as três fontes em que o texto ruim é certo:
(a) comentário de Davi capturado ANTES da correção; (b) GUIA-3 (Antes/Depois); (c) MODELOS-AUTORAL (✗/✓).
Três partes por nid: 0 ensina, 1 ajuste, 2 prova final."""
import json, re, sys, html, hashlib, random
from pathlib import Path
B=Path('/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15'); sys.path.insert(0,str(B)); sys.path.insert(0,'/Users/davisousa/NEBLI')
import importlib; d5=importlib.import_module('dados5')   # reaproveita neg (a), pos, GAT, sa, txt
neg={d['nid']:dict(d,fonte='comentário antes da correção') for d in d5.neg}
# (b) GUIA-3
for e in json.load(open(B/'guia3.json')):
    c=d5.sa(e['davi']); pads={p for p,gs in d5.GAT.items() if any(g in c for g in gs)}
    if 'comando:escrita' in c or 'comando: comando:escrita' in c: pads.add('escrita')
    if pads and e['antes'] and e['nid'] not in neg and d5.txt(e['antes'])!=d5.txt(e['depois']):
        neg[e['nid']]={'nid':e['nid'],'card':e['antes'],'padroes':sorted(pads),'comentarios':[e['davi']],'depois':e['depois'],'fonte':'GUIA-3 antes/depois'}
# (c) MODELOS-AUTORAL
m=open('/Users/davisousa/NEBLI/flashcards/projeto/MODELOS-AUTORAL.md').read()
SEC={'A1':'nao-ensina','A5':'precisao','A6':'contexto-sigla','B1':'lacuna-ruim','B2':'duas-respostas','B3':'resposta-visivel','B4':'lacuna-ruim','B6':'escrita','B7':'contexto-sigla'}
for sec,pad in SEC.items():
    a=m.find(f'## {sec}.'); b=m.find('\n## ',a+5); bloco=m[a:b]
    for x in re.finditer(r'\*\*Anti (\d{13})[^\n]*\n✗ `([^`]+)`(?:[^\n✓]*✓ `([^`]+)`)?',bloco):
        nid=int(x.group(1)); ruim=x.group(2)
        if ruim.startswith('…') or len(ruim)<30 or nid in neg: continue
        neg[nid]={'nid':nid,'card':ruim,'padroes':[pad],'comentarios':[f'(MODELOS-AUTORAL §{sec})'],'fonte':'MODELOS-AUTORAL ✗'}
        if x.group(3) and not x.group(3).startswith('…'): neg[nid]['depois']=x.group(3)
neg=list(neg.values()); pos=d5.pos
parte=lambda nid: int(hashlib.md5(('v6'+str(nid)).encode()).hexdigest(),16)%3
S={i:{'neg':[d for d in neg if parte(d['nid'])==i],'pos':[d for d in pos if parte(d['nid'])==i]} for i in range(3)}
json.dump(S[0],open(B/'v6-ensina.json','w'),ensure_ascii=False,indent=1)
for i,nome,pre in ((1,'dev','D'),(2,'final','F')):
    rnd=random.Random(60+i); p=S[i]['pos'][:]; rnd.shuffle(p)
    am=S[i]['neg']+p[:40]; rnd.shuffle(am)
    json.dump([{'id':f'{pre}{k:03d}','card':d['card']} for k,d in enumerate(am)],open(B/f'v6-{nome}-cego.json','w'),ensure_ascii=False,indent=1)
    json.dump({f'{pre}{k:03d}':{'nid':d['nid'],'veredito':'defeito' if 'padroes' in d else 'bom','padroes':d.get('padroes',[]),'fonte':d.get('fonte',''),'comentarios':d.get('comentarios',[])} for k,d in enumerate(am)},open(B/f'v6-{nome}-gabarito.json','w'),ensure_ascii=False,indent=1)
    print(nome,': defeito',len(S[i]['neg']),'| bons',len(am)-len(S[i]['neg']))
from collections import Counter
print('ensina: neg',len(S[0]['neg']),'| com par antes→depois',sum(1 for d in S[0]['neg'] if d.get('depois')),'| pos',len(S[0]['pos']))
print('negativos por fonte:',dict(Counter(d['fonte'] for d in neg)),'| total',len(neg))
