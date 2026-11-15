# -*- coding: utf-8 -*-
"""Conjunto v2: comentários variados + leech (card que Davi erra sempre) + cards que grudaram.
Veredito vem de Davi (comentário) ou do comportamento real no Anki (leech / retenção)."""
import json, re, random, sys, html
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0,'/Users/davisousa/NEBLI')
from classificar import carregar, classificar, ELOGIO
from nebli.decks import Anki
ROOT = Path('/Users/davisousa/NEBLI'); OUT = ROOT/'arquivos-trabalho/calibracao-revisor-2026-11-15'
call = Anki()
txt = lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*>','',s or '')))).strip()
VISIVEL = {'escrita','lacuna-ruim','nao-ensina','contexto-sigla','precisao','resposta-visivel','duas-respostas','tamanho-card','negrito-destaque','fora-da-aula','idioma','organizador'}
NEGA = r"\bnao gostei\b|zuad|ruim|pessim|estranh|falta|melhor(ar|ia)|poderia|deveria"

U = carregar(); porcard = {}
for x in U:
    if not x.get('card') or len(x['card']) < 25: continue
    porcard.setdefault(x['nid'], []).append(x)
neg, pos = [], []
for nid, its in porcard.items():
    elogio_puro = all(re.search(ELOGIO,i['_norm']) and not re.search(NEGA,i['_norm']) and not classificar(i) for i in its)
    # crítica clara: comentário com padrão visível e SEM elogio no mesmo comentário
    crits = [(i, [p for p in classificar(i) if p in VISIVEL]) for i in its if not re.search(ELOGIO, i['_norm'])]
    pads = sorted({p for _, ps in crits for p in ps})
    if elogio_puro: pos.append({'nid':nid,'card':its[0]['card'],'fonte':'elogio de Davi','comentarios':[i['comentario'] for i in its]})
    elif pads: neg.append({'nid':nid,'card':its[0]['card'],'fonte':'comentário de Davi','padroes':pads,'comentarios':[i['comentario'] for i in its]})
# leech: o Anki diz que o card não gruda
lap = {c['note']: c['lapses'] for c in call('cardsInfo', cards=call('findCards', query='"deck:NEBLI*" tag:leech'))}
piores = sorted(lap, key=lambda n: -lap[n])[:90]
for n in call('notesInfo', notes=piores):
    f = {k:v['value'] for k,v in n['fields'].items()}
    t = f.get('Text') or f.get('Front') or next(iter(f.values()),'')
    if 'nebli-' in txt(t)[:40]: continue
    neg.append({'nid':n['noteId'],'card':t,'fonte':f"leech ({lap[n['noteId']]} lapsos)",'padroes':['risco-leech'],'comentarios':[]})
# grudaram: muitas revisões, zero lapsos, sem comentário de crítica
bons = {c['note'] for c in call('cardsInfo', cards=call('findCards', query='"deck:NEBLI*" prop:reps>=10 prop:lapses=0 -tag:leech'))}
bons -= set(porcard)
for n in call('notesInfo', notes=sorted(bons)[:60]):
    f = {k:v['value'] for k,v in n['fields'].items()}
    t = f.get('Text') or f.get('Front') or next(iter(f.values()),'')
    if 'nebli-' in txt(t)[:40] or len(txt(t)) < 25: continue
    pos.append({'nid':n['noteId'],'card':t,'fonte':'retenção alta (10+ revisões, 0 lapsos)','comentarios':[]})
mod = json.load(open(OUT/'modelos-elogiados.json'))
pos += [{'nid':m['nid'],'card':m['card'],'fonte':'Modelo elogiado (MODELOS-AUTORAL)','comentarios':[]} for m in mod]
random.Random(20261115).shuffle(neg); random.Random(20261115).shuffle(pos)
from collections import Counter
cota = Counter(); amostra = []
for d in neg:   # variedade: no máximo 6 por padrão
    p = d['padroes'][0]
    lim = 14 if p == 'risco-leech' else 5
    if cota[p] < lim: cota[p] += 1; amostra.append(d)
amostra += pos[:24]
random.Random(7).shuffle(amostra)
cego = [{'id': f'C{i:03d}', 'card': d['card']} for i, d in enumerate(amostra)]
gab = {f'C{i:03d}': {'nid':d['nid'],'veredito':'defeito' if 'padroes' in d else 'bom','padroes':d.get('padroes',[]),
                      'fonte':d['fonte'],'comentarios':d['comentarios']} for i, d in enumerate(amostra)}
json.dump(cego, open(OUT/'teste2-cego.json','w'), ensure_ascii=False, indent=1)
json.dump(gab, open(OUT/'teste2-gabarito.json','w'), ensure_ascii=False, indent=1)
print(f"casos: {len(cego)} | defeito {sum(1 for g in gab.values() if g['veredito']=='defeito')} | bons {sum(1 for g in gab.values() if g['veredito']=='bom')}")
print('padrões:', dict(Counter(p for g in gab.values() for p in g['padroes'])))
print('fontes dos bons:', dict(Counter(g['fonte'] for g in gab.values() if g['veredito']=='bom')))
