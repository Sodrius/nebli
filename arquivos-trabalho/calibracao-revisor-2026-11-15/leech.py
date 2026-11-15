# -*- coding: utf-8 -*-
"""O que distingue card que vira leech de card que gruda. Medido no Anki vivo."""
import json, re, html, sys, statistics as st
sys.path.insert(0,'/Users/davisousa/NEBLI')
from nebli.decks import Anki
call=Anki()
txt=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*>','',s or '')))).strip()
CLOZE=re.compile(r'\{\{c(\d+)::(.*?)(?:::.*?)?\}\}',re.S)

def medir(nids):
    info=call('notesInfo',notes=nids); out=[]
    for n in info:
        f={k:v['value'] for k,v in n['fields'].items()}
        t=f.get('Text') or f.get('Front') or next(iter(f.values()),'')
        e=f.get('Extra') or f.get('Back') or ''
        if 'nebli-' in txt(t)[:40] or '<img' in t and not CLOZE.search(t):   # IO: medir à parte
            out.append({'io':True}); continue
        cl=CLOZE.findall(t)
        out.append({'io':False,
          'palavras_frente':len(txt(t).split()),
          'n_lacunas':len({c[0] for c in cl}),
          'n_clozes':len(cl),
          'palavras_lacuna_max':max([len(txt(c[1]).split()) for c in cl],default=0),
          'tem_negrito':bool(re.search(r'<(b|strong)\b',re.sub(r'\{\{c\d+::.*?\}\}','',t,flags=re.S))),
          'tem_imagem':('<img' in t or '<img' in e),
          'tem_verso':bool(txt(e)),
          'palavras_verso':len(txt(e).split())})
    return [o for o in out if not o['io']], sum(1 for o in out if o['io'])

leech_cards=call('findCards',query='"deck:NEBLI*" tag:leech')
leech_nids=sorted({c['note'] for c in call('cardsInfo',cards=leech_cards)})
bons_cards=call('findCards',query='"deck:NEBLI*" prop:reps>=8 prop:lapses=0 -tag:leech')
bons_nids=sorted({c['note'] for c in call('cardsInfo',cards=bons_cards)})[:400]
L,ioL=medir(leech_nids); B,ioB=medir(bons_nids)
print(f"LEECH: {len(leech_nids)} notas ({ioL} são IO de imagem) | GRUDARAM: {len(bons_nids)} notas ({ioB} IO)\n")
campos=['palavras_frente','n_lacunas','n_clozes','palavras_lacuna_max','palavras_verso']
print(f"{'medida':24s} {'leech':>8s} {'grudou':>8s}")
for c in campos:
    a=st.median([o[c] for o in L]); b=st.median([o[c] for o in B])
    print(f"{c:24s} {a:8.1f} {b:8.1f}")
for c in ['tem_negrito','tem_imagem','tem_verso']:
    a=100*sum(o[c] for o in L)/max(1,len(L)); b=100*sum(o[c] for o in B)/max(1,len(B))
    print(f"{c:24s} {a:7.0f}% {b:7.0f}%")
json.dump({'leech_nids':leech_nids,'bons_nids':bons_nids},open('/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15/leech-nids.json','w'))
