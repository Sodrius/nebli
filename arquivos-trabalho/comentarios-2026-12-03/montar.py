import json
import re
from pathlib import Path

from nebli.lint_cards import CLOZE, check_v21_destaques
from nebli.revisao_feedback import comandos_cumpridos, imagens_perdidas

p = Path(__file__).parent.resolve()

def load(file):
    return json.loads((p / file).read_text())

items = {str(i['nid']): i for i in load('RODADA.json')['itens']}
inv = load('destaques/inventario.json')
snapshot = {str(n['noteId']): {k: v['value'] for k,v in n['fields'].items()} for n in inv['notes']}
snapshot.update({nid:i['antes_campos'] for nid,i in items.items()})
notas, midia, conflitos = {}, {}, []

def entry(nid):
    if nid not in notas:
        notas[nid] = {'fields': {}, 'antes': {}, 'motivos': {}, 'remover_tags': []}
    return notas[nid]

def merge(nid, fields, why=None):
    e = entry(nid)
    for k, v in fields.items():
        e['fields'][k] = v
        e['antes'][k] = snapshot.get(nid, {}).get(k, '')
    if why:
        e['motivos'].update(why)
    return e

for nid, pr in load('destaques/propostas.json').items():
    why = {'destaques': {'motivo': pr['evidencia']}}
    merge(nid, pr['fields'], why)

for nid, pr in load('escrita-propostas.json').items():
    assert all(snapshot[nid][k] == v for k,v in pr['antes_campos'].items())
    merge(nid, pr['fields'], {'escrita': {'motivo': pr['diagnostico']}})
entry('1792350080085')['motivos']['destaques'] = {
    'motivo': 'Sublinha o contorno do joelho e o trajeto no dorso do corpo caloso, as duas pistas do ramo.'
}
verse_proposals = load('propostas-versos.json')
for nid, pr in verse_proposals.items():
    fs = dict(pr['fields'])
    if nid in notas and notas[nid]['fields'].get('Text') and 'Text' in fs:
        if 'escrita' in notas[nid]['motivos']:
            conflitos.append({'nid': nid, 'campo': 'Text', 'motivo': 'prevaleceu a frente revisada para escrita'})
            del fs['Text']
    merge(nid, fs, pr['comandos_evidencias'])
for nid, pr in load('casos-especiais.json').items():
    e = merge(nid, pr.get('fields', {}))
    if pr.get('fala_cumprida'):
        e['antes']['NEBLI_Comentario'] = snapshot[nid]['NEBLI_Comentario']
    e.update({k:v for k,v in pr.items() if k != 'fields'})

# Hallmarks is an optional reference panel below the focal study content.
hallmarks = load('hallmarks-tabela-selecao.json')
img = hallmarks['figura']
midia[img] = str(p / img)
panel = (
    '<details style="margin:1em auto;max-width:720px"><summary>Hallmarks of cancer</summary>'
    f'<img src="{img}" alt="Hallmarks of cancer, Hanahan 2022" '
    'style="display:block;width:100%;max-width:650px;height:auto;margin:.65em auto">'
    + hallmarks['tabela_html'] + '</details>'
)
for nid, item in hallmarks['notas'].items():
    old = item['antes_extra']
    if nid in snapshot:
        assert snapshot[nid]['Extra'] == old, nid
    else:
        snapshot[nid] = {'Extra': old}
    e = entry(nid)
    extra = e['fields'].get('Extra', old)
    merge(nid, {'Extra': extra + '<br><br>' + panel})

# Image proposals were individually approved by the visual pass.
image_file = p / 'imagem-propostas.json'
if image_file.is_file():
    imgs = load(image_file.name)
    for nid, pr in imgs['notas'].items():
        old = snapshot[nid]
        fs = dict(pr['fields'])
        prior = notas.get(nid, {}).get('fields', {}).get('Extra')
        if 'Extra' in fs and prior is not None and prior != old['Extra']:
            visual = pr.get('html_figura') or '<br>'.join(re.findall(r'<img\b[^>]*>', fs['Extra']))
            if not visual:
                conflitos.append({'nid': nid, 'campo': 'Extra', 'motivo': 'imagem e verso precisam de fusão manual'})
                continue
            verse = verse_proposals.get(nid, {}).get('verso_texto')
            fs['Extra'] = (verse or prior) + '<br><br>' + visual
        merge(nid, fs, {'imagem': pr['evidencia']})
        if pr.get('fala_cumprida'):
            entry(nid)['fala_cumprida'] = True
            entry(nid)['antes']['NEBLI_Comentario'] = old['NEBLI_Comentario']
    midia.update(imgs['midia'])

if '1795205212979' in notas:
    e = entry('1795205212979')
    e['fala_cumprida'] = True
    e['antes']['NEBLI_Comentario'] = snapshot['1795205212979']['NEBLI_Comentario']

def indexes(t):
    return {m.group(1) for m in CLOZE.finditer(t)}

pending = {}
for nid, i in items.items():
    e = notas.get(nid, {})
    base = snapshot[nid]
    after = {**base, **e.get('fields', {})}
    directives = [tag for t in i['tipos'] if t.startswith('comando:') for tag in t[8:].split(',')]
    due = set(directives)
    if 'comentario' in i['tipos'] and not e.get('fala_cumprida'):
        due.add('fala')
    for t in i['tipos']:
        if t in ('tab-ruim', 'bandeira-vermelha'):
            due.add(t)
    for cmd in directives:
        if not e or cmd not in e['motivos']:
            continue
        if comandos_cumpridos(base, after, [cmd], e['motivos']):
            continue
        if cmd == 'destaques':
            e['remover_tags'] += [m['tag'] for m in i['destaques']]
        else:
            e['remover_tags'].append('NEBLI::comando::' + cmd)
        due.discard(cmd)
    if due:
        pending[nid] = sorted(due)
    if e:
        e['encerramento_previsto'] = not due

for nid, e in notas.items():
    old = snapshot[nid]
    after = {**old, **e['fields']}
    if 'Text' in e['fields'] and CLOZE.search(e['fields']['Text']):
        assert indexes(old.get('Text','')) == indexes(after['Text']), nid
        assert not check_v21_destaques(after['Text']), nid
    assert not imagens_perdidas(old, after, e['motivos']), nid

for nid in [key for key,e in notas.items() if not (e['fields'] or e.get('fala_cumprida') or e['remover_tags'])]:
    del notas[nid]
midia = {name: path for name,path in midia.items() if any(name in ''.join(e['fields'].values()) for e in notas.values())}
(p / 'plano-final.json').write_text(json.dumps({'notas': notas, 'midia': midia, 'pendentes': pending, 'conflitos': conflitos}, ensure_ascii=False, indent=2)+'\n')
print(len(notas), 'notas;',len(midia),'mídias;', len(pending),'pendências previstas;',len(conflitos),'conflitos')
print(pending)
