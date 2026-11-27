import json, random, re
from pathlib import Path

dest=Path(__file__).parent
root=dest.parent.parent
old=dest.parent/'calibracao-revisor-2026-11-15'
raw=json.loads((old/'v7-bruto.json').read_text())
rubrica=(root/'config/revisor-calibrado.md').read_text()
vistos={v['nid'] for v in json.loads((old/'v7-final-gabarito.json').read_text()).values()}
vistos.update(map(int,re.findall(r'\b\d{13}\b',rubrica)))
pos=[x for x in raw['elog'] if re.match(r'(?i)bom (exemplo|card)|isso é um bom|exemplo de bom|esse ficou top|ótimo card|lindo card',x['davi'])]
neg=[x for x in raw['neg'] if set(x['temas']) & {'inducao','escrita','ensino','negrito','verso','tamanho'} and 'imagem' not in x['temas']]
rng=random.Random(1911)
rng.shuffle(neg)
novos=[x for x in neg if x['nid'] not in vistos]
neg_teste=(novos+[x for x in neg if x['nid'] in vistos])[:16]
rng.shuffle(pos)
pos_teste=pos[:7]
ids={x['nid'] for x in neg_teste+pos_teste}
def html(s):
    return re.sub(r'(<img\b[^>]*?\bsrc=)[\x22\x27][^\x22\x27]*[\x22\x27]',r'\1"figura"',s,flags=re.I)
def card(x):
    f=x['fields']
    return {'frente':html(f.get('Text','')), 'verso':html(f.get('Extra',''))}
def dump(name, data):
    (dest/name).write_text(json.dumps(data,ensure_ascii=False,indent=2))
treino=[(x,'defeito') for x in neg if x['nid'] not in ids][:16]+[(x,'bom') for x in pos if x['nid'] not in ids]
dump('treino.json',[{**card(x),'rotulo':y,'feedback':x['davi'],'nid':x['nid']} for x,y in treino])
teste=[(x,'defeito') for x in neg_teste]+[(x,'bom') for x in pos_teste]
rng.shuffle(teste)
dump('entrada.json',[dict(id=f'C{i:02}',**card(x)) for i,(x,y) in enumerate(teste)])
dump('gabarito.json',{f'C{i:02}':{'nid':x['nid'],'rotulo':y,'feedback':x['davi'],'temas':x.get('temas',[]),'ja_visto':x['nid'] in vistos} for i,(x,y) in enumerate(teste)})
print('Treino:',len(treino),'Teste:',len(teste),'Positivos explícitos:',len(pos_teste),'Negativos fora do índice conhecido:',len([x for x in neg_teste if x['nid'] not in vistos]))
