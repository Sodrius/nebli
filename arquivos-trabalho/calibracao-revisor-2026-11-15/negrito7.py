# -*- coding: utf-8 -*-
"""Negrito: medidas mecânicas no HTML original e comparação entre cards que Davi marcou por negrito e cards bons."""
import json, re, html, sys
from collections import Counter
B='/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15/'
tx=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
CLOZE=re.compile(r'\{\{c\d+::(.*?)(?:::.*?)?\}\}',re.S)
DEST=re.compile(r'<(b|strong|u|i|em)\b[^>]*>(.*?)</\1>',re.S|re.I)
def medidas(card):
    card=re.sub(r'<img[^>]*>','',card or '')
    # destaque que envolve a lacuna por fora (<b>{{c1::x}}</b>) conta como dentro da lacuna
    fora=CLOZE.sub(' ⟦⟧ ',card)
    vis=[(m.group(1).lower(),tx(m.group(2).replace('⟦⟧',''))) for m in DEST.finditer(fora)]
    vis=[(t,s) for t,s in vis if s]
    neg=[s for t,s in vis if t in('b','strong')]; sub=[s for t,s in vis if t in('u','i','em')]
    dentro=sum(1 for c in CLOZE.findall(card) if re.search(r'<(b|strong)\b',c))+len(re.findall(r'<(b|strong)\b[^>]*>\s*\{\{c',card))
    pal=len(tx(fora.replace('⟦⟧','')).split()); pn=sum(len(s.split()) for s in neg)
    linhas=[l for l in re.split(r'<br\s*/?>|</div>|</li>|\n',fora) if len(tx(l).split())>=3]
    lsem=sum(1 for l in linhas if not DEST.search(l)) if len(linhas)>=3 else 0
    return {'neg_visivel':len(neg),'sub_visivel':len(sub),'neg_na_lacuna':dentro,'palavras':pal,'frac_neg':pn/max(1,pal),'maior_neg':max([len(s.split()) for s in neg],default=0),'linhas':len(linhas),'linhas_sem':lsem,'trechos':neg}
def alertas(card):
    m=medidas(card); A=[]
    if m['palavras']>=6 and m['neg_visivel']+m['sub_visivel']==0:
        A.append('sem destaque visível'+(' (o negrito está só dentro da lacuna)' if m['neg_na_lacuna'] else ''))
    elif m['palavras']>=6 and m['neg_visivel']==0: A.append('sem negrito visível (só sublinhado/itálico)')
    if m['neg_na_lacuna'] and m['neg_visivel']+m['sub_visivel']>0: A.append('negrito dentro da lacuna')
    if m['frac_neg']>0.45 and m['palavras']>=8: A.append(f"excesso: {round(100*m['frac_neg'])}% das palavras visíveis em negrito")
    if m['maior_neg']>=6: A.append(f"trecho de {m['maior_neg']} palavras em negrito")
    if m['linhas']>=3 and m['linhas_sem']>=m['linhas']-1 and m['neg_visivel']>=1: A.append('negrito só no título; itens sem destaque')
    return A
if __name__=='__main__':
    orig=json.load(open(B+'originais.json'))
    MARK=re.compile(r'(CORRIGIDO|VISTO)\s*,?\s*\d{1,2}\s*[,/]\s*\d{1,2}\s*[,/]\s*\d{2,4}[^A-Za-z]*(\(\w+\))?\.?',re.I)
    negs={}
    for l in open('/Users/davisousa/NEBLI/flashcards/projeto/comentarios-cards.jsonl'):
        x=json.loads(l)
        if not re.search(r'negrito|sublinhad',x['comentario'],re.I) or re.search(r'melhorei|deveria se manter|bom uso',x['comentario'],re.I): continue
        for v in orig.get(str(x['nid']),[]):
            if tx(v['fields'].get('Text',''))==tx(x.get('card','')): negs[x['nid']]=(v['fields']['Text'],x['comentario'][:70],v['origem'])
    bons={}
    for nome in ('v7-ensina.json',):
        pass
    br=json.load(open(B+'v7-ensina.json'))['pos']
    # todos os bons: reconstruir das três partes a partir do dados7b (ensina tem campos; dev/final só entrada) -> usa originais + gabaritos
    for al in ('dev','final'):
        g=json.load(open(B+f'v7-{al}-gabarito.json'))
        for t,v in g.items():
            if v['veredito']=='bom': bons[v['nid']]=orig[str(v['nid'])][-1]['fields'].get('Text','')
    for d in br: bons[d['nid']]=d['fields'].get('Text','')
    for n in list(bons):
        if n in negs: del bons[n]
    print('marcados por negrito (texto original confirmado):',len(negs),'| bons:',len(bons))
    cn=Counter(); cb=Counter(); pn=pb=0
    for nid,(c,_,_) in negs.items():
        a=alertas(c); pn+=bool(a)
        for x in a: cn[re.sub(r'\d+','N',x)]+=1
    for nid,c in bons.items():
        a=alertas(c); pb+=bool(a)
        for x in a: cb[re.sub(r'\d+','N',x)]+=1
    print(f'algum alerta: marcados {pn}/{len(negs)} ({100*pn/len(negs):.0f}%) | bons {pb}/{len(bons)} ({100*pb/len(bons):.0f}%)')
    for k in sorted(set(cn)|set(cb)): print(f'   {k:62s} {cn[k]:2d} | {cb[k]:2d}')
    print('\nmarcados SEM alerta:')
    for nid,(c,com,o) in negs.items():
        if not alertas(c): print('  ',o[:6],'|',com[:50],'|',html.unescape(re.sub(r'<(?!/?(b|u|i)\b)[^>]+>',' ',c))[:170])
    print('\nbons COM alerta:')
    for nid,c in bons.items():
        if alertas(c): print('  ',alertas(c),'|',html.unescape(re.sub(r'<(?!/?(b|u|i)\b)[^>]+>',' ',c))[:150])
