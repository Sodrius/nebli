from pathlib import Path
import json, re, random
d=Path(__file__).parent
s=(d.parent.parent/'flashcards/projeto/MODELOS-AUTORAL.md').read_text()
pairs=[]
gold={}
rng=random.Random(18)
for nid in [1793784423639,1794245993191]:
    line=next(x for x in s.splitlines() if f'{nid} (edição de Davi' in x)
    before,after,*_=re.findall(r'`([^`]+)`',line)
    for j,(a,b) in enumerate([(before,after),(after,before)]):
        key=f'V{len(pairs)+1}'
        pairs.append({'id':key,'A':a,'B':b})
        gold[key]={'nid':nid,'preferida':'B' if j==0 else 'A'}
rng.shuffle(pairs)
for name,value in [('pares-entrada',pairs),('pares-gabarito',gold)]:
    (d/f'{name}.json').write_text(json.dumps(value,ensure_ascii=False,indent=2))
