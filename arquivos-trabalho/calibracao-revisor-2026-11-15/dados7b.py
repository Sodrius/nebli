# -*- coding: utf-8 -*-
"""v7: negativos (card original inteiro que Davi comentou) + positivos pareados por origem e por deck
(notas do mesmo tipo que ele viu 5+ vezes sem errar, sem comentar, sem marcar, texto igual ao instalado).
Três partes por nid: ensina / dev / final. Entrada do revisor: frente e verso com negrito, figuras em arquivo,
lint, reuso da figura no deck e 4 vizinhos da parte que ensina."""
import json, re, html, hashlib, random, shutil, sys, os
from pathlib import Path
from collections import Counter, defaultdict
ROOT=Path('/Users/davisousa/NEBLI'); B=ROOT/'arquivos-trabalho/calibracao-revisor-2026-11-15'; sys.path.insert(0,str(ROOT))
from nebli.decks import Anki
call=Anki()
IMG=Path('/private/tmp/claude-501/-Users-davisousa-NEBLI/5c12404a-44fd-4d94-9d42-e572c8a65d5b/scratchpad/v7-img'); IMG.mkdir(parents=True,exist_ok=True)
MEDIA=Path(os.path.expanduser('~/Library/Application Support/Anki2/User 1/collection.media'))
tx=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
SRC=re.compile(r'<img[^>]+src="?([^" >]+)')
orig=json.load(open(B/'originais.json')); bruto=json.load(open(B/'v7-bruto.json')); neg=bruto['neg']
comentados={int(json.loads(l)['nid']) for l in open(ROOT/'flashcards/projeto/comentarios-cards.jsonl')}
# reuso de figura por corrida
uso=defaultdict(Counter); corrida_de={}
for nid,vs in orig.items():
    v=vs[-1]; corrida_de[int(nid)]=v['corrida']
    for i in set(SRC.findall(' '.join(str(x) for x in v['fields'].values()))): uso[v['corrida']][i]+=1
for d in neg: d['corrida']=corrida_de.get(int(d['nid']),'')
# positivos
cards=call('cardsInfo',cards=call('findCards',query='"deck:NEBLI*" prop:reps>=5 prop:lapses=0 -tag:leech -tag:NEBLI::comando::* -tag:NEBLI::comentario*'))
nids=sorted({c['note'] for c in cards}-comentados); print('candidatos a bom:',len(nids))
info={}
for i in range(0,len(nids),400):
    for n in call('notesInfo',notes=nids[i:i+400]): info[n['noteId']]=n
cand=defaultdict(list)
for nid,n in info.items():
    vs=orig.get(str(nid))
    if not vs: continue
    v=vs[-1]; f=n['fields']
    if tx(f.get('NEBLI_Comentario',{}).get('value','')): continue
    chave='Text' if 'Text' in v['fields'] else None
    if not chave or tx(f.get('Text',{}).get('value',''))!=tx(v['fields']['Text']) or len(tx(v['fields']['Text']))<25: continue
    cand[v['origem']].append({'nid':nid,'fields':v['fields'],'origem':v['origem'],'corrida':v['corrida']})
print('bons por origem:',{k:len(v) for k,v in cand.items()})
rnd=random.Random(7); pos=[]
corr_neg=Counter(d['corrida'] for d in neg)
for o,k in Counter(d['origem'] for d in neg).items():
    pool=cand.get(o,[]); rnd.shuffle(pool)
    pool.sort(key=lambda d: -corr_neg.get(d['corrida'],0)>0 and 0 or 1)   # primeiro os do mesmo deck dos negativos
    pos+=pool[:int(k*1.2)+1]
for d in bruto['elog']:
    if d['nid'] not in {p['nid'] for p in pos}: pos.append(dict(d,corrida=corrida_de.get(int(d['nid']),''),elogiado=True))
print('positivos:',len(pos),dict(Counter(d['origem'] for d in pos)),'| com figura:',sum(1 for d in pos if SRC.search(' '.join(map(str,d['fields'].values())))),'| negativos com figura:',sum(1 for d in neg if SRC.search(' '.join(map(str,d['fields'].values())))))
parte=lambda nid: int(hashlib.md5(('v7'+str(nid)).encode()).hexdigest(),16)%3
CLOZE=re.compile(r'\{\{c(\d+)::(.*?)(?:::(.*?))?\}\}',re.S)
def limpa(s,pid):
    figs=[]
    def troca(m):
        nome=m.group(1); src=MEDIA/nome
        if src.exists():
            dst=IMG/f'{pid}-{len(figs)}{src.suffix.lower()}'
            shutil.copy(src,dst)
            figs.append(str(dst)); return f' [figura {len(figs)}] '
        return ' [figura ausente] '
    s=re.sub(r'<img[^>]+src="?([^" >]+)[^>]*>',troca,s or '')
    s=re.sub(r'<(br|/div|/p|/li|/tr)[^>]*>','\n',s); s=re.sub(r'<(?!/?(b|u|i|strong)\b)[^>]+>',' ',s)
    return re.sub(r'[ \t]+',' ',html.unescape(s)).strip(), figs
def lint(d):
    card=d['fields'].get('Text',''); L=[]; cz=CLOZE.findall(card); vis=tx(CLOZE.sub(lambda m:m.group(2),card)); fora=tx(CLOZE.sub(' ',card))
    mx=max([len(tx(c[1]).split()) for c in cz],default=0)
    if mx>3: L.append(f'lacuna de {mx} palavras')
    if len(vis.split())>30: L.append(f'frente com {len(vis.split())} palavras')
    idx=Counter(c[0] for c in cz)
    if idx and max(idx.values())>=4: L.append(f'{max(idx.values())} lacunas no mesmo índice')
    for c in cz:
        for w in re.findall(r'[a-záéíóúâêôãõç]{5,}',tx(c[1]).lower()):
            if re.search(r'\b'+re.escape(w[:max(5,len(w)-2)]),fora.lower()): L.append(f'raiz da resposta aparece fora da lacuna: "{w}"'); break
    nb=len(re.findall(r'<(b|strong)\b',card)); pal=len(vis.split())
    bt=sum(len(tx(x).split()) for x in re.findall(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>',card,re.S))
    L.append(f'negrito na frente: {nb} trechos, {bt} de {pal} palavras')
    if re.search(r'<(b|strong)\b[^>]*>[^<]*\{\{c\d+::|\{\{c\d+::[^}]*<(b|strong)\b',card): L.append('negrito encosta na lacuna')
    ex=tx(d['fields'].get('Extra','')); L.append(f'verso com {len(ex.split())} palavras')
    for i in set(SRC.findall(' '.join(map(str,d['fields'].values())))):
        k=uso[d.get('corrida','')].get(i,1)
        if k>=3: L.append(f'a mesma figura está em {k} notas deste deck')
    if not SRC.search(' '.join(map(str,d['fields'].values()))): L.append('card sem figura')
    return L
def entrada(d,pid):
    fr,f1=limpa(d['fields'].get('Text') or d['fields'].get('Nome PT') or '',pid+'f')
    outros={k:v for k,v in d['fields'].items() if v and k not in('Text','ankihub_id','ID (hidden)','NEBLI_Comentario','NEBLI_Resposta','Question Mask','Answer Mask','Original Mask','MascaraP','MascaraR') and isinstance(v,str)}
    vs,f2=limpa('\n'.join(outros.values()),pid+'v')
    return {'id':pid,'frente':fr,'figuras_frente':f1,'verso':vs[:900],'figuras_verso':f2,'lint':lint(d)}
S={i:{'neg':[d for d in neg if parte(d['nid'])==i],'pos':[d for d in pos if parte(d['nid'])==i]} for i in range(3)}
json.dump(S[0],open(B/'v7-ensina.json','w'),ensure_ascii=False)
for i,nome,pre in ((1,'dev','D'),(2,'final','F')):
    r=random.Random(70+i); am=S[i]['neg']+S[i]['pos']; r.shuffle(am)
    json.dump([entrada(d,f'{pre}{k:03d}') for k,d in enumerate(am)],open(B/f'v7-{nome}-entrada.json','w'),ensure_ascii=False,indent=1)
    json.dump({f'{pre}{k:03d}':{'nid':d['nid'],'veredito':'defeito' if 'temas' in d else 'bom','temas':d.get('temas',[]),'davi':d.get('davi',''),'origem':d['origem']} for k,d in enumerate(am)},open(B/f'v7-{nome}-gabarito.json','w'),ensure_ascii=False,indent=1)
    print(nome,'| defeito',len(S[i]['neg']),'| bons',len(S[i]['pos']),'| temas',dict(Counter(t for d in S[i]['neg'] for t in d['temas'])))
json.dump([dict(entrada(d,f'E{k:03d}'),veredito='reprovado por Davi' if 'temas' in d else 'aprovado',davi=d.get('davi','') if 'temas' in d else '',temas=d.get('temas',[])) for k,d in enumerate(S[0]['neg']+S[0]['pos'])],open(B/'v7-ensina-entrada.json','w'),ensure_ascii=False,indent=1)
print('ensina | defeito',len(S[0]['neg']),'| bons',len(S[0]['pos']))
