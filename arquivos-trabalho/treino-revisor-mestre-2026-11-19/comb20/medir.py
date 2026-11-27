import json,re
from pathlib import Path
from collections import Counter

d=Path(__file__).resolve().parent
gold=json.loads((d/'gabarito.json').read_text())
configs=[(n,n,'unico',1) for n in 'ERCFAQ']+[
 ('E+R sensível','ER','quorum',1),('E+R concordância','ER','quorum',2),
 ('E+C sensível','EC','quorum',1),('E+F concordância','EF','quorum',2),
 ('C+F sensível','CF','quorum',1),('C+F concordância','CF','quorum',2),
 ('E+A filtro','EA','filtro',1),('E+Q filtro','EQ','filtro',1),
 ('E+C+F painel sensível','ECF','quorum',1),('E+C+F painel majoritário','ECF','quorum',2),
 ('E+R+Q painel majoritário','ERQ','quorum',2),('E+R+Q unanimidade','ERQ','quorum',3),
 ('E+R+F confirmação por um','ERF','ancora',1),('E+C+F+A+Q painel majoritário','ECFAQ','quorum',3),
]
assert len(configs)==20
def combine(votes, mode,k):
    if mode=='unico':return votes[0]
    if mode=='filtro':
        if votes[0]!='defeito':return votes[0]
        return votes[1]
    if mode=='ancora':
        if votes[0]!='defeito':return votes[0]
        if 'defeito' in votes[1:]:return 'defeito'
        return 'incerto' if 'incerto' in votes[1:] else 'bom'
    if votes.count('defeito')>=k:return 'defeito'
    if votes.count('defeito')+votes.count('incerto')>=k:return 'incerto'
    return 'bom'
raw={}; usage={}
for n in 'ERCFAQ':
    raw[n]=dict(re.findall(r'^\s*(K\d+)\s+(bom|defeito|incerto)\b',(d/f'{n}.txt').read_text(),re.M))
    assert set(raw[n])==set(gold),(n,set(gold)-set(raw[n]))
    events=[json.loads(l) for l in (d/f'{n}.log').read_text().splitlines()]
    assert not any(x.get('item',{}).get('type') in {'command_execution','mcp_tool_call','web_search','file_change'} for x in events),n
    u=next(x['usage'] for x in reversed(events) if 'usage' in x)
    usage[n]={'tokens':u['input_tokens']+u['output_tokens'],
              'segundos':json.loads((d/f'{n}-exec.json').read_text())['segundos']}
def metric(pred,split):
    c=Counter((gold[i]['veredito'],v) for i,v in pred.items() if gold[i]['particao']==split)
    return {'acertos':c['bom','bom']+c['defeito','defeito'],'detecao':c['defeito','defeito'],
            'falso_alarme':c['bom','defeito'],'omitidos':c['defeito','bom'],
            'abstencoes':c['defeito','incerto']+c['bom','incerto']}
res=[]
for j,(nome,arms,mode,k) in enumerate(configs,1):
    pred={i:combine([raw[n][i] for n in arms],mode,k) for i in gold}
    res.append({'id':f'F{j:02}','nome':nome,'papeis':arms,'regra':mode,'quorum':k,
                'selecao':metric(pred,'selecao'),'tokens_estimados':sum(usage[n]['tokens'] for n in arms),
                'confirmacao':metric(pred,'confirmacao'),'predicoes':pred})
def ranking(x):
    m=x['selecao']
    return (m['acertos'],-m['falso_alarme'],m['detecao'],-x['tokens_estimados'])
res.sort(key=ranking,reverse=True)
(d/'resultado.json').write_text(json.dumps({'melhor_selecao':res[0]['id'],'configuracoes':res,'consumo_papeis':usage},ensure_ascii=False,indent=2))
for x in res:
    print(x['id'],x['nome'],x['selecao'],x['confirmacao'],x['tokens_estimados'])
