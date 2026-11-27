"""Corrige duas lacunas criticadas sobre inclusões, em aulas distintas."""
import hashlib
import json
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita

ROOT = Path(__file__).resolve().parent
FIX = {
    1792695054492: {
        'Text': 'During <b>viral infection</b>, accumulated viral proteins may cluster into {{c1::inclusion bodies}} visible by microscopy.',
        'Extra': 'Some inclusions also contain viral genomes or host factors. Their nuclear or cytoplasmic position can help narrow the diagnosis.'},
    1793301691345: {
        'Text': 'In <b>virion assembly</b>, particle output is capped by the {{c1::least abundant component}} when viral parts are produced unequally.',
        'Extra': 'If genomes are scarce, excess proteins cannot become complete virions and may accumulate in inclusions.'},
}


def vals(note):
    return {k: v['value'] for k, v in note['fields'].items()}


def sha(note):
    return hashlib.sha256(json.dumps(vals(note), ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def main():
    a = Anki()
    live = {n['noteId']: n for n in a('notesInfo', notes=list(FIX))}
    eligible = [nid for nid in FIX if nid not in em_tela(a)]
    if '--apply' not in __import__('sys').argv:
        print(json.dumps({'eligible': eligible, 'protected': sorted(set(FIX)-set(eligible))}))
        return
    (ROOT / 'before-inclusoes.json').write_text(json.dumps({str(nid): {'fields': vals(live[nid]),
        'tags': live[nid]['tags'], 'cards': live[nid]['cards']} for nid in eligible}, ensure_ascii=False, indent=2))
    changed = []
    with escrita(a, 'Inclusões virais por comentário 31/10', sync=False):
        protected = em_tela(a)
        fresh = {n['noteId']: n for n in a('notesInfo', notes=eligible)}
        for nid in eligible:
            if nid in protected or sha(fresh[nid]) != sha(live[nid]):
                continue
            comment = vals(fresh[nid])['NEBLI_Comentario']
            a('updateNoteFields', note={'id': nid, 'fields': dict(FIX[nid],
              NEBLI_Comentario=comment + '<br><br>CORRIGIDO, 31, 10, 26.')})
            changed.append(nid)
    after = {n['noteId']: n for n in a('notesInfo', notes=changed)}
    for nid in changed:
        assert all(vals(after[nid])[k] == v for k, v in FIX[nid].items()), nid
        assert after[nid]['tags'] == live[nid]['tags'] and after[nid]['cards'] == live[nid]['cards'], nid
    result = {'changed': changed, 'readback': True}
    (ROOT / 'receipt-inclusoes.json').write_text(json.dumps(result, ensure_ascii=False, indent=2))
    print(json.dumps(result))


if __name__ == '__main__':
    main()
