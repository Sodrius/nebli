"""Apply the reviewed batch and verify changes against the Anki collection."""
import json
import shutil
import sys
from pathlib import Path

from nebli.decks import Anki, SYNC_PENDENTE, em_tela, escrita, now
from nebli.rotulos import canonical

p = Path(__file__).parent
a = Anki()

def read(name):
    return json.loads((p / name).read_text())

def save(name, data):
    path = p / name
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
    tmp.replace(path)

def chunks(ids, size):
    for off in range(0, len(ids), size):
        yield ids[off:off+size]

def fields(note):
    return {k: v['value'] for k, v in note['fields'].items()}

def note_batch(ids):
    return {n['noteId']: n for group in chunks(ids, 60) for n in a('notesInfo', notes=group)}

def card_batch(ids):
    return [c for group in chunks(ids, 100) for c in a('cardsInfo', cards=group)]

def main():
    plan = read('plano-final.json')
    if '--aplicar' not in sys.argv:
        raise SystemExit(f"{len(plan['notas'])} notas prontas para comparar. Use --aplicar para gravar.")
    edits = {int(nid): e for nid,e in plan['notas'].items()}
    ids = sorted(edits)
    media_dir = Path(a('getMediaDirPath'))
    for name, source in plan['midia'].items():
        file = Path(source)
        assert file.is_file(), source
        dest = media_dir / name
        if dest.exists():
            assert dest.read_bytes() == file.read_bytes(), name
    before = note_batch(ids)
    card_ids = sorted({cid for note in before.values() for cid in note['cards']})
    cards = card_batch(card_ids)
    save('backup-notas-antes.json', list(before.values()))
    save('backup-cards-antes.json', cards)
    cards_by_id = {c['cardId']: c for c in cards if 'cardId' in c}
    journal, applied_notes, created = {}, [], {}
    with escrita(a, 'Comentários 03/12 — lote final', sync=False):
        for name, source in plan['midia'].items():
            dest = media_dir / name
            if not dest.exists():
                shutil.copyfile(source, dest)
        for group in chunks(ids, 40):
            for nid, note in note_batch(group).items():
                e = edits[nid]
                current = fields(note)
                if nid in em_tela(a):
                    journal[str(nid)] = {'estado': 'em tela'}
                    continue
                if current != fields(before[nid]) or set(note['tags']) != set(before[nid]['tags']) or any(
                    current.get(k) != v for k,v in e.get('antes', {}).items()
                ):
                    journal[str(nid)] = {'estado': 'mudou desde a preparação'}
                    continue
                if not set(e.get('remover_tags', ())).issubset(note['tags']):
                    journal[str(nid)] = {'estado': 'marcação mudou desde a preparação'}
                    continue
                new_fields = dict(e.get('fields', {}))
                if e.get('nova_nota'):
                    sid = note['cards'][0]
                    deck = canonical(cards_by_id[sid]['deckName'])
                    parent_tags = [t for t in note['tags'] if t.startswith(('NEBLI::2026-', 'NEBLI::escopo::'))]
                    opts = {
                        'deckName': deck, 'modelName': note['modelName'],
                        'fields': e['nova_nota'],
                        'options': {'allowDuplicate': False},
                        'tags': parent_tags + ['NEBLI::origem::Autoral', 'NEBLI::comentarios-2026-12-03',
                                               'NEBLI::author::c0312-nucleos-base-conjuntos'],
                    }
                    existing = a('findNotes', query='tag:NEBLI::author::c0312-nucleos-base-conjuntos')
                    new_id = existing[0] if len(existing) == 1 else a('addNote', note=opts)
                    got = a('notesInfo', notes=[new_id])[0]
                    if any(fields(got).get(k) != v for k,v in e['nova_nota'].items()) or not got['cards']:
                        raise RuntimeError(f'Organizador não verificado {new_id}')
                    created[str(nid)] = new_id
                if cid := e.get('retirar_card'):
                    other = cards_by_id[cid]['note']
                    if other in em_tela(a):
                        journal[str(nid)] = {'estado': 'duplicata em tela'}
                        continue
                    a('suspend', cards=[cid])
                    if a('areSuspended', cards=[cid]) != [True]:
                        raise RuntimeError(f'Suspensão não confirmada {cid}')
                    a('addTags', notes=[other], tags='NEBLI::retirado::duplicata-20261203')
                if e.get('fala_cumprida'):
                    marker = 'VISTO' if e.get('visto') else 'CORRIGIDO'
                    new_fields['NEBLI_Comentario'] = current['NEBLI_Comentario'] + '<br><br>' + marker + ', 03, 12, 26.'
                if new_fields:
                    a('updateNoteFields', note={'id': nid, 'fields': new_fields})
                tags = e.get('remover_tags', [])
                if tags:
                    a('removeTags', notes=[nid], tags=' '.join(tags))
                journal[str(nid)] = {'estado': 'escrito', 'fields': new_fields, 'tags_removidas': tags}
                applied_notes.append(nid)
            save('diario.json', journal)
        # Anki rematerialized a missing pre-existing index during the first batch.
        # Keep the new ID but avoid adding an unintended card to the study queue.
        generated_id = 1796298316430
        generated = a('cardsInfo', cards=[generated_id])[0]
        if generated.get('note') == 1792697136205 and generated.get('reps') == 0 and generated.get('queue') == 0 and generated['note'] not in em_tela(a):
            save('irmao-regenerado-antes.json', generated)
            a('suspend', cards=[generated_id])
            if a('areSuspended', cards=[generated_id]) != [True]:
                raise RuntimeError(f'Suspensão não confirmada {generated_id}')
            save('irmao-regenerado-depois.json', a('cardsInfo', cards=[generated_id])[0])
    after = note_batch(applied_notes)
    for nid in applied_notes:
        n, e = after[nid], journal[str(nid)]
        if set(n['cards']) != set(before[nid]['cards']):
            raise RuntimeError(f'Índices geraram irmãos diferentes para {nid}')
        if any(fields(n).get(k) != v for k,v in e['fields'].items()) or set(e['tags_removidas']).intersection(n['tags']):
            raise RuntimeError(f'Readback divergente {nid}')
        e['estado'] = 'conferido'
    save('readback.json', list(after.values()))
    save('diario.json', journal)
    save('novas-notas.json', created)
    SYNC_PENDENTE.write_text(now(), encoding='utf-8')
    print(len(applied_notes), 'notas conferidas;', len(created), 'novas;', len(edits)-len(applied_notes), 'adiadas')

if __name__ == '__main__':
    main()
