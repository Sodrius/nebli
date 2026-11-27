"""Atende dois pedidos explícitos de suspender o outro card, preservando a informação."""
import hashlib
import json
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita

ROOT = Path(__file__).resolve().parent
KEEP_CANDIDA = 1792175044837
DROP_CANDIDA = 1792175045237
KEEP_RNA = 1792695053292
DROP_HCV = 1792753636542
IDS = [KEEP_CANDIDA, DROP_CANDIDA, KEEP_RNA, DROP_HCV]
TAG = 'NEBLI::retirado::duplicacao-feedback-20261031'
RNA_EXTRA = ('RNA-dependent RNA polymerases are often error-prone, so RNA-virus genomes change quickly. '
             'In HCV this helps envelope antigens vary; influenza also changes through reassortment of genome segments.')


def vals(note):
    return {k: v['value'] for k, v in note['fields'].items()}


def sha(note):
    return hashlib.sha256(json.dumps(vals(note), ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def main():
    a = Anki()
    notes = {n['noteId']: n for n in a('notesInfo', notes=IDS)}
    cards = {nid: a('cardsInfo', cards=notes[nid]['cards']) for nid in IDS}
    protected = em_tela(a)
    allowed = not (protected & set(IDS))
    if not allowed:
        print(json.dumps({'eligible': False, 'protected': sorted(protected & set(IDS))}))
        return
    if not (len(cards[DROP_CANDIDA]) == len(cards[DROP_HCV]) == 1 and
            all(cards[nid][0]['queue'] != -1 for nid in (DROP_CANDIDA, DROP_HCV))):
        raise SystemExit('Estado das duplicatas mudou; revisar antes de suspender.')
    (ROOT / 'before-duplicatas.json').write_text(json.dumps({str(nid): {
        'fields': vals(notes[nid]), 'tags': notes[nid]['tags'],
        'cards': [{k: c[k] for k in ('cardId', 'queue', 'reps', 'flags', 'deckName')} for c in cards[nid]]}
        for nid in IDS}, ensure_ascii=False, indent=2))
    if '--apply' not in __import__('sys').argv:
        print(json.dumps({'eligible': True, 'keep': [KEEP_CANDIDA, KEEP_RNA],
                          'suspend': [DROP_CANDIDA, DROP_HCV]}, ensure_ascii=False))
        return
    with escrita(a, 'Deduplicação por feedback 31/10', sync=False):
        if em_tela(a) & set(IDS):
            raise SystemExit('Um dos cards entrou na tela; nada foi escrito.')
        fresh = {n['noteId']: n for n in a('notesInfo', notes=IDS)}
        if any(sha(fresh[nid]) != sha(notes[nid]) or fresh[nid]['tags'] != notes[nid]['tags'] for nid in IDS):
            raise SystemExit('Notas mudaram antes da escrita; nada foi escrito.')
        for nid in (DROP_CANDIDA, DROP_HCV):
            a('suspend', cards=notes[nid]['cards'])
            a('addTags', notes=[nid], tags=TAG)
        for nid in (KEEP_CANDIDA, KEEP_RNA):
            comment = vals(notes[nid])['NEBLI_Comentario']
            fields = {'NEBLI_Comentario': comment + '<br><br>CORRIGIDO, 31, 10, 26.'}
            if nid == KEEP_RNA:
                fields['Extra'] = RNA_EXTRA
            a('updateNoteFields', note={'id': nid, 'fields': fields})
    after = {n['noteId']: n for n in a('notesInfo', notes=IDS)}
    for nid in (DROP_CANDIDA, DROP_HCV):
        assert TAG in after[nid]['tags'] and all(c['queue'] == -1 for c in a('cardsInfo', cards=after[nid]['cards'])), nid
    for nid in (KEEP_CANDIDA, KEEP_RNA):
        assert vals(after[nid])['NEBLI_Comentario'].endswith('CORRIGIDO, 31, 10, 26.'), nid
    assert vals(after[KEEP_RNA])['Extra'] == RNA_EXTRA
    assert all(vals(after[nid]) == vals(notes[nid]) for nid in (DROP_CANDIDA, DROP_HCV))
    receipt = {'kept': [KEEP_CANDIDA, KEEP_RNA], 'suspended': [DROP_CANDIDA, DROP_HCV], 'readback': True}
    (ROOT / 'receipt-duplicatas.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2))
    print(json.dumps(receipt, ensure_ascii=False))


if __name__ == '__main__':
    main()
