# -*- coding: utf-8 -*-
"""Dados v5: três partes por nid — 0 ensina (rubrica + vizinhos), 1 ajuste (dev), 2 prova final intocada.
Negativo = texto do card numa captura ANTERIOR à correção + frase inequívoca de Davi.
Par antes→depois = card que Davi comentou e cujo texto vivo hoje é outro."""
import json, re, sys, html, hashlib, random
from pathlib import Path
B=Path('/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15'); sys.path.insert(0,'/Users/davisousa/NEBLI')
from nebli.decks import Anki
call=Anki()
txt=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*>','',s or '')))).strip()
def sa(s):
    s=(s or '').lower()
    for a,b in zip('áéíóúâêôãõç','aeiouaeoaoc'): s=s.replace(a,b)
    return s
GAT={
 'escrita':['card estranho','escrita zuada','escrita estranha','mal escrito','frase tem que ser','palavras mt abstratas','linguagem'],
 'lacuna-ruim':['cloze num local','cloze num lugar','cloze em algo','cloze mt grande','cloze pode ser mais curto','cloze zuado','cloze com mt','cloze grande','cloze deveria','clozes com'],
 'nao-ensina':['nao ensina','so decoro','card ruim','card bobo','nao agrega','nao situa','sequer quer dizer','storytelling'],
 'contexto-sigla':['sentido sozinho','lido do nada','faltou explicar o que','sigla','faltou especificar','nao fica claro','faltou falar que'],
 'resposta-visivel':['resposta ta na','resposta tava','acerta pelo contexto','acerto por contexto','por oposicao','entrega a resposta','da a resposta','entrega o cloze'],
 'duas-respostas':['duas respostas','varias respostas','outra resposta','x ou y','uma palavra so','unicidade'],
 'precisao':['nao e crescimento','da a impressao','nao seria','lista tem que ter tudo','conteudo errado','incorret'],
 'tamanho-card':['card mt longo','card gigantesco','mt grande o card','pode ser dividido','mt info num card','seria melhor dividir'],
}
ELOG=re.compile(r'gostei|otimo|bom card|boa imagem|ficou top|lindo|exemplar|perfeito|bom exemplo')
COR=re.compile(r'corrigido|visto,',re.I)
raw={}
for l in open('/Users/davisousa/NEBLI/flashcards/projeto/comentarios-cards.jsonl'):
    x=json.loads(l); raw.setdefault(x['nid'],[]).append(x)
neg=[]
for nid,recs in raw.items():
    recs=sorted(recs,key=lambda r:r.get('visto_em',''))
    if any(ELOG.search(sa(r['comentario'])) and 'nao gostei' not in sa(r['comentario']) for r in recs): continue
    antes=[r for r in recs if not COR.search(r['comentario']) and r.get('card') and len(r['card'])>25]
    pads=set(); com=[]
    for r in antes:
        c=sa(r['comentario'])
        for p,gs in GAT.items():
            if any(g in c for g in gs): pads.add(p)
        com.append(r['comentario'])
    if pads: neg.append({'nid':nid,'card':antes[0]['card'],'padroes':sorted(pads),'comentarios':list(dict.fromkeys(com))})
# texto vivo: pares antes→depois
vivo={n['noteId']:n for n in call('notesInfo',notes=[d['nid'] for d in neg]) if n}
for d in neg:
    n=vivo.get(d['nid'])
    if n:
        t=n['fields'].get('Text',{}).get('value','')
        if t and txt(t)!=txt(d['card']) and 'retirado' not in ' '.join(n['tags']): d['depois']=t
# positivos
mods=json.load(open(B/'modelos-elogiados.json'))
comentados=set(raw)
# positivos justos: AUTORAIS que Davi viu 5+ vezes sem errar, sem comentar e sem marcar (régua de autoral, não de AnKing)
bons={c['note'] for c in call('cardsInfo',cards=call('findCards',query='"deck:NEBLI*" tag:NEBLI::origem::Autoral prop:reps>=5 prop:lapses=0 -tag:leech -tag:NEBLI::comando::*'))}-comentados
pos=[{'nid':m['nid'],'card':m['card'],'fonte':'Modelo elogiado'} for m in mods if not re.search(r'::[^}]{0,3}…',m['card'])]
for n in call('notesInfo',notes=sorted(bons)):
    t=n['fields'].get('Text',{}).get('value','') or n['fields'].get('Front',{}).get('value','')
    if t and 'nebli-' not in txt(t)[:40] and len(txt(t))>25 and not re.search(r'::[^}]{0,3}…',t): pos.append({'nid':n['noteId'],'card':t,'fonte':'retenção alta'})
parte=lambda nid: int(hashlib.md5(('v5'+str(nid)).encode()).hexdigest(),16)%3
S={i:{'neg':[d for d in neg if parte(d['nid'])==i],'pos':[d for d in pos if parte(d['nid'])==i]} for i in range(3)}
json.dump(S[0],open(B/'v5-ensina.json','w'),ensure_ascii=False,indent=1)
for i,nome in ((1,'dev'),(2,'final')):
    rnd=random.Random(50+i); p=S[i]['pos'][:]; rnd.shuffle(p)
    am=S[i]['neg']+p[:max(30,len(S[i]['neg']))]; rnd.shuffle(am)
    pre='D' if i==1 else 'F'
    json.dump([{'id':f'{pre}{k:03d}','card':d['card']} for k,d in enumerate(am)],open(B/f'v5-{nome}-cego.json','w'),ensure_ascii=False,indent=1)
    json.dump({f'{pre}{k:03d}':{'nid':d['nid'],'veredito':'defeito' if 'padroes' in d else 'bom','padroes':d.get('padroes',[]),'comentarios':d.get('comentarios',[])} for k,d in enumerate(am)},open(B/f'v5-{nome}-gabarito.json','w'),ensure_ascii=False,indent=1)
    print(nome,': defeito',len(S[i]['neg']),'| bons',len(am)-len(S[i]['neg']))
print('ensina: neg',len(S[0]['neg']),'(com par antes→depois:',sum(1 for d in S[0]['neg'] if d.get('depois')),') | pos',len(S[0]['pos']))
print('total negativos válidos:',len(neg))
