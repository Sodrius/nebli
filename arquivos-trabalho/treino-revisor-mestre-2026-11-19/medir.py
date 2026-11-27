import json
from pathlib import Path
from collections import Counter

root=Path(__file__).parent
def load(name):
    return json.loads((root/f'{name}.json').read_text())
def result(name, key, expected):
    txt=(root/f'{name}.json').read_text()
    rows=json.loads(txt[txt.index('{'):txt.rindex('}')+1])['resultados']
    assert len(rows)==len(expected) and {row['id'] for row in rows}==set(expected),name
    return {row['id']:row[key] for row in rows}
def usage(name):
    events=[json.loads(l) for l in (root/f'{name}.eventos.jsonl').read_text().splitlines()]
    assert not any(e.get('item',{}).get('type') in {'command_execution','mcp_tool_call','web_search','file_change'} for e in events),name
    u=next(e['usage'] for e in reversed(events) if 'usage' in e)
    return {'entrada':u['input_tokens'],'saida':u['output_tokens'],'segundos':load(name+'.execucao')['segundos']}
def summarize(p):
    assert all(x in {'bom','defeito','incerto'} for x in p.values())
    c=Counter((gold[k]['rotulo'],v) for k,v in p.items())
    return {'acertos':c['bom','bom']+c['defeito','defeito'],'total':len(gold),
            'defeitos_detectados':c['defeito','defeito'],'defeitos_total':16,
            'falso_alarme':c['bom','defeito'],'bons_total':7,
            'falso_negativo':c['defeito','bom'],'incerto':sum(v=='incerto' for v in p.values())}
gold=load('gabarito')
arms={n:result(n,'veredito',gold) for n in ('base','geral','conteudo','forma','organizador')}
def union(*names):
    return {k: ('defeito' if any(arms[n][k]=='defeito' for n in names) else
                'bom' if any(arms[n][k]=='bom' for n in names) else 'incerto') for k in gold}
pred={'base':arms['base'],'geral':arms['geral'],'dois':union('conteudo','forma'),
      'tres_organizador':union('conteudo','forma','organizador')}
arbitrados=result('arbitro','veredito',load('arbitro-ids'))
pred['terceiro_sob_demanda']={**arms['conteudo'],**arbitrados}
pares=load('pares-gabarito')
pref=result('preferencia','preferida',pares)
res={'cards':{k:summarize(v) for k,v in pred.items()},'predicoes':pred,
     'preferencia':{'total':len(pares),'acertos':sum(v==pares[k]['preferida'] for k,v in pref.items())},
     'recursos':{n:usage(n) for n in ['base','geral','conteudo','forma','organizador','arbitro','preferencia','cobertura-geral','cobertura-especialista','rubrica-treinada']}}
ordem=load('ordem-gabarito')
res['composicao']={n:{'acertos':sum(x==ordem[k] for k,x in result(n,'veredito',ordem).items()),
                       'total':len(ordem),**usage(n)}
                    for n in ('ordem-didatica','ordem-organizador')}
if (root/'geral-refinado.execucao.json').exists():
    regressao=result('geral-refinado','veredito',gold)
    res['regressao_exposta']={**summarize(regressao),**usage('geral-refinado')}
formatos=['formato-exemplos','formato-recuperacao','formato-defesa','formato-rubrica-curta']
if all((root/f'{n}.execucao.json').exists() for n in formatos):
    formatos_pred={n:result(n,'veredito',gold) for n in formatos}
    res['formatos']={n:{**summarize(v),**usage(n)} for n,v in formatos_pred.items()}
    res['predicoes_formatos']=formatos_pred
pares_formatos=['pares-recuperacao','pares-defesa']
if all((root/f'{n}.execucao.json').exists() for n in pares_formatos):
    res['preferencia_formatos']={}
    for n in pares_formatos:
        p=result(n,'preferida',pares)
        res['preferencia_formatos'][n]={'acertos':sum(v==pares[k]['preferida'] for k,v in p.items()),
                                        'total':len(pares),'predicoes':p,**usage(n)}
(root/'metricas.json').write_text(json.dumps(res,ensure_ascii=False,indent=2))
print(json.dumps({k:v for k,v in res.items() if k!='predicoes'},ensure_ascii=False,indent=2))
