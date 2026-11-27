import json
import re
import sys
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita
from nebli.rotulos import canonical

root = Path(__file__).parent
anki = Anki()
run = 'NEBLI::run::avulsos-doc-estudo-retorno-20261119'
model = 'NEBLI AnKing independente - v3'
anchors = {
    'virologia': (1793199678427, 'microbiologia-60'),
    'rnas': (1792786401784, 'molecular-54'),
    'contrastes': (1793803583523, 'radiologia-56'),
    'b': (1791629594223, 'imunologia-49'),
    't': (1791625427907, 'imunologia-45'),
    'vdj': (1792241903896, 'molecular-18'),
    'figado': (1794330291233, 'anatomia-11'),
    'tumores': (1794420121780, 'patologia-75'),
}
copies = {
    'tumores': [1488158711866, 1475460297979, 1475463214665],
    'figado': [1792591018149, 1792591018152, 1792591018153, 1792591018154],
}
associations = [(1792150763084, 'virologia')]
receptor = 1791629587897

def info(ids):
    return {x['noteId']: x for x in anki('notesInfo', notes=sorted(set(ids)))}

def tags_for(key, colour, origin):
    tag = destinations[key]['tag']
    return [tag, f'NEBLI::cor::{tag.removeprefix("NEBLI::")}::{colour}',
            f'NEBLI::origem::{origin}', 'NEBLI::escopo::aula', run]

def fields(note):
    return {key: entry['value'] for key, entry in note['fields'].items()}

ids = [v[0] for v in anchors.values()] + [n for ids in copies.values() for n in ids]
ids += [n for n, _ in associations]
notes = info(ids)
cards = {c['cardId']: c for c in anki('cardsInfo', cards=[c for n in notes.values() for c in n['cards']])}
destinations = {}
for key, (nid, token) in anchors.items():
    note = notes[nid]
    tag, = [t for t in note['tags'] if t.startswith('NEBLI::2026-') and token in t]
    deck, = {canonical(cards[c]['deckName']) for c in note['cards']}
    destinations[key] = dict(tag=tag, deck=deck)

plan = []
for line in (root / 'plano.tsv').read_text().splitlines():
    key, slug, front, extra = line.split('\t')
    assert 1 <= front.count('{{c1::') <= 3 and front.count('{{') == front.count('}}')
    assert len(extra.split()) <= 51
    tag = f'NEBLI::author::avulsos-20261119-{slug}'
    plan.append((key, tag, model, dict(Text=front, Extra=extra),
                 tags_for(key, 'azul', 'Autoral') + [tag, 'NEBLI_comentario::pendente']))
for key, sources in copies.items():
    for nid in sources:
        n = notes[nid]
        assert not any('Only_Step_2' in tag for tag in n['tags'])
        tag = f'NEBLI::source::nid-{nid}'
        f = fields(n)
        if key == 'figado':
            f['ID (hidden)'] += ':nebli-uc08-avulsos'
            dest_model, origin, colour = n['modelName'], 'Kenhub', 'rosa'
        else:
            f['NEBLI_Comentario'] = f['NEBLI_Resposta'] = ''
            dest_model, origin, colour = model, 'AnKing', 'azul'
        plan.append((key, tag, dest_model, f, tags_for(key, colour, origin) +
                     n['tags'] + [tag] + ([] if key == 'figado' else ['NEBLI_comentario::pendente'])))
(root / 'plano-instalacao.json').write_text(json.dumps(dict(destinos=destinations, novas=plan,
                                               associacoes=associations), ensure_ascii=False, indent=2))
if '--aplicar' not in sys.argv:
    print(destinations)
    raise SystemExit(0)

def log(**record):
    with (root / 'instalacao.jsonl').open('a') as journal:
        journal.write(json.dumps(record, ensure_ascii=False) + '\n')

live = {canonical(d): d for d in anki('deckNames')}
suspended = set()
for key, dest in destinations.items():
    query = f'deck:"{live[dest["deck"]]}"'
    total = anki('findCards', query=query)
    stopped = anki('findCards', query=query + ' is:suspended')
    if total and set(total) == set(stopped):
        suspended.add(key)

with escrita(anki, 'avulsos-doc-estudo-retorno-20261119'):
    protected = em_tela(anki)
    fresh = info(ids)
    assert all(fresh[n]['fields'] == notes[n]['fields'] for n in ids)
    names = set(anki('deckNames'))
    assert all(d['deck'] in names for d in destinations.values())
    for key, tag, dest_model, f, tags in plan:
        if anki('findNotes', query=f'tag:{tag}'):
            raise RuntimeError(f'Cópia já existe para {tag}, conferir diário antes de retomar')
        note_id = anki('addNote', note=dict(deckName=destinations[key]['deck'], modelName=dest_model,
                                           fields=f, tags=sorted(set(tags)),
                                           options={'allowDuplicate': key == 'figado'}))
        log(action='new', key=key, nid=note_id, tag=tag)
        new = info([note_id])[note_id]
        flag = 5 if key == 'figado' else 4
        for cid in new['cards']:
            anki('setSpecificValueOfCard', card=cid, keys=['flags'], newValues=[flag], warning_check=True)
        if key in suspended:
            anki('suspend', cards=new['cards'])
        assert all(fields(new)[k] == v for k, v in f.items())
    if receptor not in protected and receptor not in em_tela(anki):
        receptor_cards = info([receptor])[receptor]['cards']
        anki('unsuspend', cards=receptor_cards)
        assert not anki('findCards', query=f'nid:{receptor} is:suspended')
        log(action='unsuspend', key='b', nid=receptor)
    else:
        log(action='protected', key='b', nid=receptor)
    for nid, key in associations:
        if nid in protected or nid in em_tela(anki):
            log(action='protected', key=key, nid=nid)
            continue
        tag = destinations[key]['tag']
        if tag not in info([nid])[nid]['tags']:
            anki('addTags', notes=[nid], tags=tag)
            log(action='associate', key=key, nid=nid)
        assert tag in info([nid])[nid]['tags']
