# -*- coding: utf-8 -*-
"""Recupera o HTML ORIGINAL (frente e verso, com negrito e figuras) de cada nota instalada pelo pipeline,
a partir de receipt.json + plan.json de todas as corridas (em disco e compactadas)."""
import json, re, tarfile, html
from pathlib import Path
ROOT=Path('/Users/davisousa/NEBLI'); B=ROOT/'arquivos-trabalho/calibracao-revisor-2026-11-15'
orig={}   # nid -> lista de (corrida, fields)
def usa(nome, plan, rec):
    try:
        ents={e['key']:e for e in plan.get('entries',[]) if e.get('fields')}
        for n in rec.get('notes',[]):
            e=ents.get(n.get('key'))
            if e and n.get('nid'): orig.setdefault(int(n['nid']),[]).append((nome,e['fields'],e.get('origin','')))
    except Exception: pass
n_disk=0
for d in sorted((ROOT/'arquivos-trabalho').iterdir()):
    p,r=d/'plan.json',d/'receipt.json'
    if p.exists() and r.exists():
        try: usa(d.name,json.loads(p.read_text()),json.loads(r.read_text())); n_disk+=1
        except Exception: pass
    # versões anteriores do plano guardadas na corrida
    for pa in list(d.glob('plan-aplicado*.json'))+list(d.glob('plan-antes*.json')):
        if r.exists():
            try: usa(d.name+'/'+pa.name,json.loads(pa.read_text()),json.loads(r.read_text()))
            except Exception: pass
n_tar=0
for tgz in sorted((ROOT/'arquivo/corridas').glob('*.tar.gz')) if (ROOT/'arquivo/corridas').exists() else []:
    try:
        with tarfile.open(tgz) as t:
            nomes={m.name:m for m in t.getmembers() if m.isfile()}
            pk=[k for k in nomes if k.endswith('/plan.json') or k=='plan.json']; rk=[k for k in nomes if k.endswith('/receipt.json') or k=='receipt.json']
            if pk and rk:
                usa(tgz.name,json.load(t.extractfile(nomes[pk[0]])),json.load(t.extractfile(nomes[rk[0]]))); n_tar+=1
    except Exception: pass
json.dump({str(k):[{'corrida':c,'fields':f,'origem':o} for c,f,o in v] for k,v in orig.items()},open(B/'originais.json','w'),ensure_ascii=False)
print('corridas lidas: disco',n_disk,'| compactadas',n_tar,'| notas com HTML original:',len(orig))
# cruza com os comentários
tx=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
raw={}
for l in open(ROOT/'flashcards/projeto/comentarios-cards.jsonl'):
    x=json.loads(l); raw.setdefault(x['nid'],[]).append(x)
com=set(raw); tem=com&set(orig)
conf=0
for nid in tem:
    alvo={tx(r.get('card','')) for r in raw[nid]}
    if any(tx(f.get('Text','')) in alvo for _,f,_ in orig[nid]): conf+=1
print('notas comentadas por Davi:',len(com),'| com HTML original recuperado:',len(tem),'| texto original bate com o texto do comentário:',conf)
