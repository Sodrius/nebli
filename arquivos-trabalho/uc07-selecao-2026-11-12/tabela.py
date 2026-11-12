import json,re,html
from corpus import fold,PF,RF
D=json.load(open('antes.json'))
N={n['noteId']:n for n in D['notes']}
def strip(s): return html.unescape(re.sub(r'<[^>]+>',' ',s)).strip()
STOP=set('de da do das dos e a o as os em no na nos nas para por com sem the of and'.split())
def hits(term):
    f=fold(term).strip()
    if not f: return ('','')
    p= f in PF; r= f in RF
    if p or r: return ('P' if p else '', 'R' if r else '')
    ws=[w for w in f.split() if w not in STOP and len(w)>3]
    if len(ws)>=2:
        p=all(w in PF for w in ws); r=all(w in RF for w in ws)
        return ('p' if p else '','r' if r else '')
    return ('','')
rows=[]
for c in D['cards']:
    n=N[c['note']]; F={k:v['value'] for k,v in n['fields'].items()}
    deck=re.sub(r' \(\d+\|\d+\|\d+\)','',c['deckName']).split('::')
    d='/'.join(x[:2] for x in deck[4:6])
    m=n['modelName']
    if 'Kenhub' in m:
        name=strip(F.get('Nome PT','')); terms=[name]+[t.strip() for t in strip(F.get('Sinonimos','')).split(',') if t.strip()]
        text=name; kind='IO' if 'IO' in m else 'REF'
    else:
        t=F['Text']; o=c['ord']+1
        ans=[strip(a) for a in re.findall(r'\{\{c%d::(.*?)(?:::[^}]*)?\}\}'%o,t)]
        terms=ans; text=strip(re.sub(r'\{\{c\d+::(.*?)(::[^}]*)?\}\}',r'[\1]',t)); kind='AK' if 'independente' in m else 'UC'
    h=[hits(x) for x in terms]
    P=''.join(sorted({a for a,b in h if a})); R=''.join(sorted({b for a,b in h if b}))
    tags=n['tags']; orig='anking' if any('source' in x.lower() for x in tags) else ''
    rows.append(dict(cid=c['cardId'],nid=c['note'],ord=c['ord'],deck=d,kind=kind,susp=int(c['suspended']),reps=c['reps'],lapses=c['lapses'],flag=c.get('flags',0),P=P,R=R,terms=terms,text=text[:230],tags=[x for x in tags if 'cor::' in x or 'source' in x.lower()][:3]))
json.dump(rows,open('tabela.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
print(Counter((r['kind'],r['susp'],bool(r['P'] or r['R'])) for r in rows))
