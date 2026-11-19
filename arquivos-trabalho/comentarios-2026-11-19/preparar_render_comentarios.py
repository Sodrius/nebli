"""Expande os templates reais para prévia local com arquivos de mídia da proposta."""
from pathlib import Path
import json
import re
import sys
from restaurar_io import A, MIDIA, PASTA, campos, ler, notas

antes = len(sys.argv) > 1 and sys.argv[1]=='antes'
propostas = ler('propostas-comentarios.json')
novos = ler('novos-comentarios.json')
if antes:
    rodada = ler('RODADA.json')
    propostas = {str(i['nid']):{'campos':{k:v for k,v in i['antes_campos'].items() if '<img' in v.lower()}}
                 for i in rodada['itens'] if any(t.startswith('comando:') and 'imagem' in t for t in i['tipos'])}
    novos = []
live = notas(int(n) for n in propostas)
models = {n['modelName'] for n in live.values()} | {'NEBLI AnKing independente - v3'}
template = {name: next(iter(A('modelTemplates',modelName=name).values())) for name in models}
css = {name:A('modelStyling',modelName=name)['css'] for name in models}

def expand(t, fields):
    pattern = r'{{([#^])([^}]+)}}((?:(?!{{[#^]).)*?){{/\2}}'
    while re.search(pattern,t, re.S):
        t = re.sub(pattern,lambda m: m[3] if bool(fields.get(m[2])) == (m[1]=='#') else '',t,flags=re.S)
    return re.sub(r'{{([^}]+)}}',lambda m:fields.get(m[1],fields.get(m[1].removeprefix('edit:'),'')),t)

def card_faces(key, fields, name):
    folder=PASTA/'renders-io'
    folder.mkdir(exist_ok=True)
    model = template[name]
    indices = sorted({int(x) for x in re.findall(r'{{c(\d+)::',fields.get('Text',''))}) or [1]
    for idx in indices:
        dados = dict(id=f'{key}-{idx}', css=css[name])
        for side, way in [('question','Front'),('answer','Back')]:
            f = fields.copy()
            if 'Text' in f:
                def sub(m):
                    response,*hint=m[2].split('::',1)
                    if int(m[1]) != idx:
                        return response
                    return '<span class="cloze">'+(response if way=='Back' else '['+(hint[0] if hint else '...')+']')+'</span>'
                f['cloze:Text'] = re.sub(r'{{c(\d+)::(.*?)}}',sub,f['Text'],flags=re.S)
            f['FrontSide'] = dados.get('question','')
            body = expand(model[way],f)
            dados[side]=re.sub(r'<script\b.*?</script>','',body,flags=re.S|re.I)
            if 'Question Mask' in fields:
                dados[side]+='<style>#io-original{visibility:visible}</style>'
        yield dados

render=[]
for n,d in propostas.items():
    if d['campos']:
        nota=live[int(n)]
        render.extend(card_faces(n,campos(nota) if antes else campos(nota)|d['campos'],nota['modelName']))
for d in novos:
    render.extend(card_faces(d['key'],{k:d[k] for k in ('Text','Extra')},'NEBLI AnKing independente - v3'))
(PASTA/('antes-comentarios-render-entrada.json' if antes else 'comentarios-render-entrada.json')).write_text(json.dumps(render,ensure_ascii=False))
print(len(render),'pares frente/verso para render')
