# -*- coding: utf-8 -*-
"""Teste A: card isolado, gabarito curado por frase inequívoca de Davi + positivos de retenção/Modelo.
Teste B: deck inteiro com leeches reais, para medir a seção 14 (risco de leech)."""
import json, re, random, sys, html
from pathlib import Path
sys.path.insert(0,'/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15'); sys.path.insert(0,'/Users/davisousa/NEBLI')
from classificar import carregar, classificar, ELOGIO
from nebli.decks import Anki
OUT=Path('/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15'); call=Anki()
txt=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*>','',s or '')))).strip()
def sa(s):
    for a,b in zip('áéíóúâêôãõç','aeiouaeoaoc'): s=s.replace(a,b)
    return s
GATILHO={  # frase inequívoca: só entra no gabarito quem tem uma destas
 'escrita':['card estranho','escrita zuada','mal escrito','frase tem que ser','palavras mt abstratas','linguagem'],
 'lacuna-ruim':['cloze num local','cloze num lugar','cloze em algo','cloze mt grande','cloze pode ser mais curto','cloze zuado','cloze com mt','cloze grande'],
 'nao-ensina':['nao ensina','so decoro','card ruim','card bobo','nao agrega','nao situa','sequer quer dizer'],
 'contexto-sigla':['sentido sozinho','lido do nada','faltou explicar o que','sigla','faltou especificar o contexto','nao fica claro'],
 'resposta-visivel':['resposta ta na','resposta tava','acerta pelo contexto','por oposicao','entrega a resposta','da a resposta'],
 'duas-respostas':['duas respostas','varias respostas','x ou y','uma palavra so','unicidade'],
 'precisao':['nao e crescimento','da a impressao','nao seria','lista tem que ter tudo','conteudo errado'],
 'tamanho-card':['card mt longo','card gigantesco','mt grande o card','pode ser dividido','mt info num card'],
}
U=carregar(); porcard={}
for x in U:
    if x.get('card') and len(x['card'])>25: porcard.setdefault(x['nid'],[]).append(x)
neg=[]
for nid,its in porcard.items():
    if any(re.search(ELOGIO,i['_norm']) for i in its): continue
    pads=set()
    for i in its:
        c=sa(i['_norm'])
        for p,gs in GATILHO.items():
            if p in classificar(i) and any(sa(g) in c for g in gs): pads.add(p)
    if pads: neg.append({'nid':nid,'card':its[0]['card'],'padroes':sorted(pads),'fonte':'comentário de Davi','comentarios':[i['comentario'] for i in its]})
# positivos
pos=[]
bons={c['note'] for c in call('cardsInfo',cards=call('findCards',query='"deck:NEBLI*" prop:reps>=10 prop:lapses=0 -tag:leech'))}-set(porcard)
for n in call('notesInfo',notes=sorted(bons)[:80]):
    f={k:v['value'] for k,v in n['fields'].items()}; t=f.get('Text') or f.get('Front') or ''
    if t and 'nebli-' not in txt(t)[:40] and len(txt(t))>25: pos.append({'nid':n['noteId'],'card':t,'fonte':'retenção alta (10+ revisões, 0 lapsos)','comentarios':[]})
pos+= [{'nid':m['nid'],'card':m['card'],'fonte':'Modelo elogiado','comentarios':[]} for m in json.load(open(OUT/'modelos-elogiados.json'))]
random.Random(3).shuffle(neg); random.Random(3).shuffle(pos)
from collections import Counter
cota=Counter(); am=[]
for d in neg:
    p=d['padroes'][0]
    if cota[p]<5: cota[p]+=1; am.append(d)
am+=pos[:22]; random.Random(11).shuffle(am)
json.dump([{'id':f'A{i:03d}','card':d['card']} for i,d in enumerate(am)],open(OUT/'teste3-cego.json','w'),ensure_ascii=False,indent=1)
json.dump({f'A{i:03d}':{'nid':d['nid'],'veredito':'defeito' if 'padroes' in d else 'bom','padroes':d.get('padroes',[]),'fonte':d['fonte'],'comentarios':d['comentarios']} for i,d in enumerate(am)},open(OUT/'teste3-gabarito.json','w'),ensure_ascii=False,indent=1)
print('TESTE A:',len(am),'casos |',sum(1 for d in am if 'padroes' in d),'defeito |',sum(1 for d in am if 'padroes' not in d),'bons |',dict(cota))
# ---- TESTE B: deck com leeches
alvo='58 Multiplicação viral'
cards=call('cardsInfo',cards=call('findCards',query=f'"deck:NEBLI*{alvo}*"'))
leech={c['note'] for c in cards if 'leech' in call('notesInfo',notes=[c['note']])[0]['tags']} if False else None
nids=sorted({c['note'] for c in cards})
info=call('notesInfo',notes=nids)
leech_nids={n['noteId'] for n in info if 'leech' in n['tags']}
deck=[]
for n in info:
    f={k:v['value'] for k,v in n['fields'].items()}; t=f.get('Text') or f.get('Front') or ''
    if not t or 'nebli-' in txt(t)[:40]: continue
    deck.append({'id':f"D{len(deck):03d}",'card':t})
mapa={d['id']:n['noteId'] for d,n in zip(deck,[x for x in info if (x['fields'].get('Text',{}).get('value') or x['fields'].get('Front',{}).get('value','')) and 'nebli-' not in txt(x['fields'].get('Text',{}).get('value') or x['fields'].get('Front',{}).get('value',''))[:40]])}
json.dump(deck,open(OUT/'teste-deck-cego.json','w'),ensure_ascii=False,indent=1)
json.dump({'deck':alvo,'mapa':mapa,'leech':sorted(leech_nids)},open(OUT/'teste-deck-gabarito.json','w'),ensure_ascii=False,indent=1)
print(f'TESTE B: deck "{alvo}" com {len(deck)} cards de texto, {len([i for i in mapa.values() if i in leech_nids])} deles em leech')
