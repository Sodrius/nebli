# -*- coding: utf-8 -*-
"""Dados v7: card ORIGINAL inteiro (frente e verso em HTML, figuras) de cada nota comentada por Davi,
na versão que ele viu ao comentar. Rótulo = a parte PENDENTE do comentário naquela data."""
import json, re, html, hashlib, random, base64, sys
from pathlib import Path
from collections import Counter
ROOT=Path('/Users/davisousa/NEBLI'); B=ROOT/'arquivos-trabalho/calibracao-revisor-2026-11-15'; sys.path.insert(0,str(ROOT))
IMG=Path('/private/tmp/claude-501/-Users-davisousa-NEBLI/5c12404a-44fd-4d94-9d42-e572c8a65d5b/scratchpad/v7-img'); IMG.mkdir(parents=True,exist_ok=True)
tx=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
def sa(s):
    s=(s or '').lower()
    for a,b in zip('áéíóúâêôãõç','aeiouaeoaoc'): s=s.replace(a,b)
    return s
MARK=re.compile(r'(CORRIGIDO|VISTO)\s*,?\s*\d{1,2}\s*[,/]\s*\d{1,2}\s*[,/]\s*\d{2,4}[^A-Za-z]*(\(\w+\))?\.?',re.I)
def pend(c):
    m=list(MARK.finditer(c)); return (c[m[-1].end():] if m else c).strip()
TEMAS={
 'imagem':['imagem','figura','seta ','foto'],
 'negrito':['negrito','sublinhad','italic'],
 'verso':['comentario','cade o porque','explicasse','explicar o porque'],
 'inducao':['cloze','lacuna','inducao','induz','resposta ta','resposta tava','acerta pelo','acerto por','por oposicao','entrega','duas respostas','varias respostas','outra resposta','x ou y','uma palavra so','unicidade'],
 'escrita':['card estranho','escrita','mal escrito','frase','linguagem','palavras mt abstratas','estranh'],
 'ensino':['nao ensina','so decoro','card ruim','card bobo','nao agrega','nao situa','sequer quer dizer','storytelling','contexto','sentido sozinho','do nada','sigla','nao fica claro'],
 'tamanho':['mt longo','gigantesco','mt grande','dividido','dividir','mt info'],
 'organizador':['organizador','em topicos','em pe','tabela'],
}
ELOG=re.compile(r'gostei|otimo|bom card|boa imagem|ficou top|lindo|exemplar|perfeito|bom exemplo|belo uso')
orig=json.load(open(B/'originais.json'))
data=lambda nome: (re.search(r'(\d{4}-\d{2}-\d{2})',nome) or [None,'0000'])[1]
raw={}
for l in open(ROOT/'flashcards/projeto/comentarios-cards.jsonl'):
    x=json.loads(l); raw.setdefault(x['nid'],[]).append(x)
neg=[]; elog=[]
for nid,recs in raw.items():
    vs=orig.get(str(nid))
    if not vs: continue
    recs=sorted(recs,key=lambda r:r.get('visto_em',''))
    for r in recs:
        p=pend(r['comentario'])
        if not p or len(p)<4: continue
        cands=[v for v in vs if tx(v['fields'].get('Text',''))==tx(r.get('card','')) and data(v['corrida'])<=r.get('visto_em','9999')[:10]]
        if not cands: continue
        v=sorted(cands,key=lambda v:data(v['corrida']))[-1]
        c=sa(p)
        if ELOG.search(c) and 'nao gostei' not in c:
            elog.append({'nid':nid,'fields':v['fields'],'davi':p,'origem':v['origem']}); break
        temas=sorted(t for t,gs in TEMAS.items() if any(g in c for g in gs))
        if temas:
            neg.append({'nid':nid,'fields':v['fields'],'temas':temas,'davi':p[:300],'origem':v['origem'],'visto':r.get('visto_em','')[:10]}); break
print('negativos com card original inteiro:',len(neg),'| temas:',dict(Counter(t for d in neg for t in d['temas'])))
print('origem dos negativos:',dict(Counter(d['origem'] for d in neg)),'| elogiados com original:',len(elog))
json.dump({'neg':neg,'elog':elog},open(B/'v7-bruto.json','w'),ensure_ascii=False)
