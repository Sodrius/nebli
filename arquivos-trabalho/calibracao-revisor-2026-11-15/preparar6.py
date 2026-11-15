# -*- coding: utf-8 -*-
"""Monta a rubrica (exemplos só da parte que ensina), o lint mecânico e os vizinhos mais parecidos de cada card do teste.
uso: preparar6.py dev            -> ensina = parte 0;      testa na parte 1
     preparar6.py final          -> ensina = partes 0 + 1; testa na parte 2 (prova final)"""
import json, re, sys, html
from pathlib import Path
B=Path('/Users/davisousa/NEBLI/arquivos-trabalho/calibracao-revisor-2026-11-15')
alvo=sys.argv[1]
txt=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<img[^>]*>','',s or '')))).strip()
cl=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<img[^>]*>','[figura]',re.sub(r'<(?!/?(b|u|i)\b)[^>]+>',' ',s or '')))).strip()
CORR=re.compile(r'\s*(CORRIGIDO|VISTO)[\s,0-9/]*(\(\w+\))?\.?',re.I)
ens=json.load(open(B/'v6-ensina.json'))
if alvo=='final':   # a parte de ajuste passa a ensinar também
    gd=json.load(open(B/'v6-dev-gabarito.json')); cd={x['id']:x['card'] for x in json.load(open(B/'v6-dev-cego.json'))}
    import importlib; sys.path.insert(0,str(B)); d6=importlib.import_module('dados6')
    por_nid={d['nid']:d for d in d6.neg}
    for t,g in gd.items():
        if g['veredito']=='defeito': ens['neg'].append(por_nid.get(g['nid'],{'nid':g['nid'],'card':cd[t],'padroes':g['padroes'],'comentarios':g['comentarios']}))
        else: ens['pos'].append({'nid':g['nid'],'card':cd[t],'fonte':'aprovado'})
# ---------- rubrica: seção de casos reais
sec=["## Casos reais, para calibrar o olho\n","Cards como estavam no Anki, a frase que Davi escreveu e, quando ele ou o executor consertou, **como ficou**. O par antes → depois é a melhor régua do gosto dele.\n","### Reprovados por Davi\n"]
for d in ens['neg']:
    com=CORR.sub('',' / '.join(dict.fromkeys(d.get('comentarios',[]))))[:200]
    sec.append(f"- **{', '.join(d['padroes'])}** — `{cl(d['card'])[:230]}`\n  - Davi: *{com}*"+(f"\n  - depois: `{cl(d['depois'])[:230]}`" if d.get('depois') else ''))
sec.append("\n### Aprovados (elogiados por Davi ou retidos sem erro em 7+ revisões) — card com esta cara não se reprova\n")
for d in ens['pos'][:28]: sec.append(f"- `{cl(d['card'])[:200]}`")
r=open('/Users/davisousa/NEBLI/config/revisor-calibrado.md').read()
a=r.index('## Casos reais, para calibrar o olho'); b=r.index('## O que NÃO reprovar')
r=r[:a]+"\n".join(sec)+"\n\n"+r[b:]
open('/Users/davisousa/NEBLI/config/revisor-calibrado.md','w').write(r)
# ---------- lint mecânico
CLOZE=re.compile(r'\{\{c(\d+)::(.*?)(?:::(.*?))?\}\}',re.S)
def lint(card):
    L=[]; cz=CLOZE.findall(card); vis=txt(CLOZE.sub(lambda m:m.group(2),card)); fora=txt(CLOZE.sub(' ',card))
    mx=max([len(txt(c[1]).split()) for c in cz],default=0)
    if mx>3: L.append(f'lacuna de {mx} palavras (limite 3)')
    if len(vis.split())>30: L.append(f'frente com {len(vis.split())} palavras')
    if ';' in vis: L.append('tem ponto e vírgula')
    idx={}
    for c in cz: idx.setdefault(c[0],0); idx[c[0]]+=1
    if any(v>=4 for v in idx.values()): L.append(f'{max(idx.values())} lacunas no mesmo índice')
    if any(re.fullmatch(r'.{0,3}…',(c[2] or '').strip()) for c in cz): L.append('inicial usada como dica')
    sig=[s for s in set(re.findall(r'\b[A-Z][A-Za-z]*\d*[A-Z0-9]+\b|\b[A-Z]-\d\b',vis)) if len(s)>=2 and not re.search(re.escape(s)+r'\s*\(|\(\s*'+re.escape(s)+r'\s*\)',vis)]
    if sig: L.append('sigla sem nome por extenso no card: '+', '.join(sorted(sig)[:4]))
    for c in cz:
        resp=txt(c[1]).lower()
        for w in re.findall(r'[a-záéíóúâêôãõç]{5,}',resp):
            if re.search(r'\b'+re.escape(w[:max(5,len(w)-2)]),fora.lower()): L.append(f'raiz da resposta aparece na frente: "{w}"'); break
    if not re.search(r'<(b|strong)\b',CLOZE.sub(' ',card)): L.append('sem negrito de contexto (não reprova sozinho)')
    return L
# ---------- vizinhos por significado
pool=[{'card':cl(d['card'])[:220],'veredito':'reprovado por Davi','davi':CORR.sub('',' / '.join(dict.fromkeys(d.get('comentarios',[]))))[:160]} for d in ens['neg']]+\
     [{'card':cl(d['card'])[:220],'veredito':'aprovado','davi':''} for d in ens['pos']]
teste=json.load(open(B/f'v6-{alvo}-cego.json'))
from fastembed import TextEmbedding
import numpy as np
emb=TextEmbedding('BAAI/bge-small-en-v1.5')
E=np.array(list(emb.embed([txt(p['card']) for p in pool]))); T=np.array(list(emb.embed([txt(x['card']) for x in teste])))
E/=np.linalg.norm(E,axis=1,keepdims=True); T/=np.linalg.norm(T,axis=1,keepdims=True)
S=T@E.T
out=[]
for i,x in enumerate(teste):
    top=np.argsort(-S[i])[:4]
    out.append({'id':x['id'],'card':x['card'],'lint':lint(x['card']),'vizinhos':[dict(pool[j],semelhanca=round(float(S[i][j]),2)) for j in top]})
json.dump(out,open(B/f'v6-{alvo}-entrada.json','w'),ensure_ascii=False,indent=1)
# nenhum card do teste pode estar na rubrica
rt=txt(re.sub(r'\{\{c\d+::(.*?)(::.*?)?\}\}',r'\1',r)).lower()
vaz=[x['id'] for x in teste if txt(re.sub(r'\{\{c\d+::(.*?)(::.*?)?\}\}',r'\1',x['card']))[:38].lower() in rt]
json.dump(vaz,open(B/f'v6-{alvo}-vazados.json','w'))
print(alvo,'| ensina:',len(ens['neg']),'reprovados,',len(ens['pos']),'aprovados | cards do teste:',len(teste),'| citados na rubrica (excluídos da medida):',vaz)
print('rubrica:',len(r.split()),'palavras | cards com alerta de lint:',sum(1 for o in out if [l for l in o['lint'] if 'negrito' not in l]))
