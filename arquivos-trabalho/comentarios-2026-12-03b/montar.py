import json
import re
from pathlib import Path

from nebli.lint_cards import CLOZE
from nebli.revisao_feedback import comandos_cumpridos, imagens_perdidas

p = Path(__file__).parent.resolve()

def load(path, default=None):
    path = p / path
    return json.loads(path.read_text()) if path.is_file() else default

r = load('RODADA.json')
items = {str(i['nid']): i for i in r['itens']}
inv = load('destaques/inventario.json')
snapshot = {str(n['noteId']): {k: v['value'] for k,v in n['fields'].items()} for n in inv['notes']}
snapshot.update({nid:i['antes_campos'] for nid,i in items.items()})
edits, midia, conflicts = {}, {}, []

def entry(nid):
    return edits.setdefault(nid, {'fields': {}, 'antes': {}, 'motivos': {}, 'remover_tags': []})

def merge(nid, fields, evidence=None, close=False):
    e = entry(nid)
    for k, v in fields.items():
        e['fields'][k] = v
        e['antes'][k] = snapshot[nid][k]
    if evidence:
        e['motivos'].update(evidence)
    if close:
        e['fala_cumprida'] = True
        e['antes']['NEBLI_Comentario'] = snapshot[nid]['NEBLI_Comentario']

for nid, pr in load('destaques/propostas.json', {}).items():
    merge(nid, pr['fields'], {'destaques': {'motivo': pr['evidencia']}})
for nid, pr in load('escrita-propostas.json', {}).items():
    evidence = {'escrita': {'motivo': pr.get('diagnostico') or pr.get('motivo'),
                            **pr.get('comandos_evidencias', {}).get('escrita', {})}}
    if pr.get('midia'):
        midia.update(pr['midia'])
        evidence['escrita']['io_kenhub'] = True
        evidence['imagem'] = {'troca':True, **pr['evidencia']}
    merge(nid, pr['fields'], evidence, pr.get('fala_cumprida', False))
verses = load('propostas-versos.json', {})
for nid, pr in verses.items():
    fs = dict(pr['fields'])
    if 'Text' in fs and 'escrita' in edits.get(nid, {}).get('motivos', {}):
        if fs['Text'] != edits[nid]['fields']['Text']:
            conflicts.append({'nid':nid,'campo':'Text','decisao':'frente da família de escrita, conferir compatibilidade com o verso'})
        del fs['Text']
    merge(nid, fs, pr.get('comandos_evidencias'), pr.get('fala_cumprida',False))
for nid, pr in load('casos-especiais.json', {}).items():
    merge(nid, pr['fields'], pr.get('comandos_evidencias'), close=pr.get('fala_cumprida', False))
images = load('imagem-propostas.json', {'notas':{},'midia':{}})
local_images = load('imagem-propostas-locais.json', {'notas':{},'midia':{}})
images['notas'].update(local_images['notas'])
images['midia'].update(local_images['midia'])
midia.update(images['midia'])
for nid, pr in images['notas'].items():
    fs = dict(pr['fields'])
    existing = edits.get(nid, {}).get('fields', {})
    if 'Extra' in fs and 'Extra' in existing and fs['Extra'] != existing['Extra']:
        proposed = pr.get('html_figura')
        if not proposed:
            proposed = '<br>'.join(re.findall(r'<img\b[^>]*>',fs['Extra']))
        if not proposed:
            conflicts.append({'nid':nid,'campo':'Extra','decisao':'pendente: figura não separável'})
            continue
        prior = existing['Extra']
        if '<details' in prior:
            kept = prior[prior.index('<details'):]
            prior = prior[:prior.index('<details')]
        else:
            kept = ''
        if pr['evidencia'].get('troca'):
            prior = re.sub(r'<img\b[^>]*>', '', prior)
        for img in re.findall(r'<img\b[^>]*>', proposed):
            if img not in prior and img not in kept:
                prior += '<br><br>' + img
        fs['Extra'] = prior + kept
    merge(nid, fs, {'imagem': pr['evidencia']}, pr.get('fala_cumprida',False))

def indexes(front):
    return {m.group(1) for m in CLOZE.finditer(front)}

pending = {}
for nid, i in items.items():
    e = edits.get(nid, {})
    base = snapshot[nid]
    updated = {**base, **e.get('fields', {})}
    directives = {tag for t in i['tipos'] if t.startswith('comando:') for tag in t[8:].split(',')}
    due = set(directives)
    if 'comentario' in i['tipos'] and not e.get('fala_cumprida'):
        due.add('fala')
    due.update(t for t in i['tipos'] if t in ('tab-ruim','bandeira-vermelha'))
    for cmd in sorted(directives):
        if not e or cmd not in e['motivos'] or comandos_cumpridos(base, updated, [cmd], e['motivos']):
            continue
        if cmd == 'destaques':
            e['remover_tags'] += [m['tag'] for m in i['destaques']]
        else:
            e['remover_tags'].append('NEBLI::comando::'+cmd)
        due.remove(cmd)
    if due:
        pending[nid] = sorted(due)

for nid, e in edits.items():
    before = snapshot[nid]
    after = {**before, **e['fields']}
    if 'Text' in e['fields']:
        assert indexes(before.get('Text','')) == indexes(after['Text']), nid
    assert not imagens_perdidas(before, after, e['motivos']), nid

midia = {k:v for k,v in midia.items() if any(k in ''.join(e['fields'].values()) for e in edits.values())}
(p / 'plano-final.json').write_text(json.dumps({'notas':edits,'midia':midia,'pendentes':pending,'conflitos':conflicts},ensure_ascii=False,indent=1)+'\n')
print(len(edits), 'notas',len(midia),'mídias',len(pending),'pendentes',len(conflicts),'conflitos')
print(pending)
