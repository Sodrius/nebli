# -*- coding: utf-8 -*-
"""Teste vivo: notas que Davi marcou e AINDA não foram consertadas (comando q/w/e/r ou comentário pendente),
com o card inteiro — frente, verso, negrito e figuras — mais notas que ele aprova ou retém sem errar."""
import json, re, sys, html, hashlib, base64, random
from pathlib import Path
from collections import Counter, defaultdict
sys.path.insert(0,'/Users/davisousa/NEBLI')
from nebli.decks import Anki
B=Path('/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15')
IMG=Path('/private/tmp/claude-501/-Users-davisousa-NEBLI/5c12404a-44fd-4d94-9d42-e572c8a65d5b/scratchpad/vivo-img'); IMG.mkdir(parents=True,exist_ok=True)
call=Anki()
tx=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
COR=re.compile(r'(CORRIGIDO|VISTO)\s*,?\s*\d{1,2}\s*[,/]\s*\d{1,2}\s*[,/]\s*\d{2,4}[^A-Za-z]*(\(\w+\))?\.?\s*$',re.I)
def pend(c):
    m=list(re.finditer(r'(CORRIGIDO|VISTO)\s*,?\s*\d{1,2}\s*[,/]\s*\d{1,2}\s*[,/]\s*\d{2,4}[^A-Za-z]*(\(\w+\))?\.?',c,re.I))
    return c[m[-1].end():].strip() if m else c.strip()
def temas(c):
    c=c.lower(); r=set()
    if re.search(r'imagem|figura|seta|foto',c): r.add('imagem')
    if re.search(r'negrito|sublinh|itálic|italic',c): r.add('negrito')
    if re.search(r'coment|porqu|explica',c): r.add('verso')
    if re.search(r'induç|induz|cloze|resposta|oposi|contexto|sigla',c): r.add('inducao')
    if re.search(r'estranh|escrit|frase|ruim|não ensina|decor',c): r.add('escrita')
    if re.search(r'organizador|tópico|tabela',c): r.add('organizador')
    if re.search(r'repetid|igual|parecid',c): r.add('repeticao')
    return r
TAG={'NEBLI::comando::imagem':'imagem','NEBLI::comando::comentario':'verso','NEBLI::comando::escrita':'escrita'}
neg={}
for tag,tema in TAG.items():
    for n in call('notesInfo',notes=call('findNotes',query=f'tag:{tag}')):
        com=tx(n['fields'].get('NEBLI_Comentario',{}).get('value',''))
        if com and not pend(com): continue      # tudo já marcado como corrigido
        io=('Image' in n['fields'] and 'Question Mask' in n['fields']) or n['modelName'].startswith('NEBLI Kenhub')
        neg.setdefault(n['noteId'],{'n':n,'temas':set(),'davi':pend(com)})['temas'].add('imagem' if (io and tema=='escrita') else tema)
for n in call('notesInfo',notes=call('findNotes',query='"deck:NEBLI*" -NEBLI_Comentario:')):
    com=tx(n['fields'].get('NEBLI_Comentario',{}).get('value','')); p=pend(com)
    if p and len(p)>4 and not re.search(r'gostei|ótimo|bom card|top|lindo',p.lower()) and not re.match(r'\W*(claude|codex)\)?\s*[:)]',p.lower()):
        t=temas(p)
        if t: neg.setdefault(n['noteId'],{'n':n,'temas':set(),'davi':p}); neg[n['noteId']]['temas']|=t; neg[n['noteId']]['davi']=p
# positivos: Modelos elogiados + retidos sem erro, sem comentário e sem comando
mods=[m['nid'] for m in json.load(open(B/'modelos-elogiados.json'))]
bons={c['note'] for c in call('cardsInfo',cards=call('findCards',query='"deck:NEBLI*" tag:NEBLI::origem::Autoral prop:reps>=5 prop:lapses=0 -tag:leech -tag:NEBLI::comando::* NEBLI_Comentario:'))}
pos_n=[n for n in call('notesInfo',notes=sorted(set(mods)|bons)) if n and n['noteId'] not in neg]
random.Random(77).shuffle(pos_n)
# uso de cada imagem por deck (repetição)
cards=call('cardsInfo',cards=call('findCards',query='"deck:NEBLI*"'))
deck={c['note']:c['deckName'].split('::')[-1] for c in cards}
uso=defaultdict(lambda: defaultdict(set))
for i in range(0,len(deck),2000):
    for n in call('notesInfo',notes=sorted(deck)[i:i+2000]):
        for f in n['fields'].values():
            for s in re.findall(r'<img[^>]+src="([^"]+)"',f['value']): uso[deck[n['noteId']]][s].add(n['noteId'])
CLOZE=re.compile(r'\{\{c\d+::(.*?)(?:::.*?)?\}\}',re.S)
def item(n,pre,k):
    f={a:b['value'] for a,b in n['fields'].items()}
    eh_io=('Image' in f and 'Question Mask' in f) or n['modelName'].startswith('NEBLI Kenhub')
    if eh_io:
        nome=tx(f.get('Nome PT','') or f.get('Header','') or '')
        frente=(f.get('Image','') or f.get('Figura','') or f.get('Frente','') or '')+(f'<div>[card de identificação na figura; resposta: {nome}]</div>' if nome else '<div>[card de oclusão de imagem]</div>')
        verso=f.get('Remarks','') or f.get('Extra','') or f.get('Extra 1','') or f.get('Verso','') or ''
    else:
        frente=f.get('Text') or f.get('Front') or ''; verso=f.get('Extra') or f.get('Back') or ''
    figs=[]
    for campo,val in (('frente',frente),('verso',verso)):
        for j,s in enumerate(re.findall(r'<img[^>]+src="([^"]+)"',val)):
            if s.endswith('.svg'): continue
            d=call('retrieveMediaFile',filename=s)
            if not d: continue
            p=IMG/f"{n['noteId']}-{campo}-{j}{Path(s).suffix or '.png'}"; p.write_bytes(base64.b64decode(d))
            figs.append({'onde':campo,'arquivo':str(p),'usada_em_quantas_notas_do_deck':len(uso[deck.get(n['noteId'],'?')][s])})
    fora=CLOZE.sub(' ',frente)
    neg_fora=re.findall(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>',fora,re.S)
    lint={'negrito_fora_da_lacuna':len(neg_fora),'negrito_dentro_da_lacuna':bool(re.search(r'\{\{c\d+::[^}]*<(b|strong)\b',frente)),
          'sublinhado_ou_italico':bool(re.search(r'<(u|i|em)\b',fora)),
          'palavras_em_negrito':sum(len(tx(x).split()) for x in neg_fora),'palavras_frente':len(tx(CLOZE.sub(r'\1',frente)).split()),
          'palavras_verso':len(tx(re.sub(r'<img[^>]*>','',verso)).split()),'figuras':len(figs),
          'lacuna_max_palavras':max([len(tx(c).split()) for c in CLOZE.findall(frente)],default=0)}
    return {'id':f'{pre}{k:03d}','tipo':'oclusão de imagem' if eh_io else 'texto','deck':deck.get(n['noteId'],''),'frente_html':frente,'verso_html':re.sub(r'<img[^>]*>','[figura]',verso),'figuras':figs,'medidas':lint}
parte=lambda nid: int(hashlib.md5(('vivo'+str(nid)).encode()).hexdigest(),16)%3
ens=[];tes=[];gab={}
N=sorted(neg.items()); P=pos_n[:int(len(neg)*0.9)]
k=0
for nid,d in N:
    if parte(nid)==0: ens.append({'card':item(d['n'],'E',len(ens)),'temas':sorted(d['temas']),'davi':d['davi'][:220]}); continue
    it=item(d['n'],'V',k); tes.append(it); gab[it['id']]={'nid':nid,'veredito':'defeito','temas':sorted(d['temas']),'davi':d['davi'][:200]}; k+=1
for n in P:
    if parte(n['noteId'])==0: ens.append({'card':item(n,'E',len(ens)),'temas':[],'davi':'(aprovado: elogiado ou retido sem erro)'}); continue
    it=item(n,'V',k); tes.append(it); gab[it['id']]={'nid':n['noteId'],'veredito':'bom','temas':[],'davi':''}; k+=1
ordem=list(range(len(tes))); random.Random(9).shuffle(ordem)
novo={tes[o]['id']:f'V{i:03d}' for i,o in enumerate(ordem)}
tes2=[dict(tes[o],id=novo[tes[o]['id']]) for o in ordem]; gab2={novo[k]:v for k,v in gab.items()}
json.dump(tes2,open(B/'vivo-teste.json','w'),ensure_ascii=False,indent=1); json.dump(gab2,open(B/'vivo-gabarito.json','w'),ensure_ascii=False,indent=1)
json.dump(ens,open(B/'vivo-ensina.json','w'),ensure_ascii=False,indent=1)
print('notas marcadas e pendentes:',len(neg),'| temas:',dict(Counter(t for d in neg.values() for t in d['temas'])))
print('TESTE vivo:',len(tes2),'| defeito',sum(1 for v in gab2.values() if v['veredito']=='defeito'),'| bons',sum(1 for v in gab2.values() if v['veredito']=='bom'))
print('ENSINA vivo:',len(ens),'| reprovados',sum(1 for e in ens if e['temas']),'| aprovados',sum(1 for e in ens if not e['temas']))
print('temas no teste:',dict(Counter(t for v in gab2.values() for t in v['temas'])))
