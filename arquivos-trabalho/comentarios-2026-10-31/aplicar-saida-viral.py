"""Separa liberação de vírions de transmissão por fusão sem perder os irmãos."""
import hashlib
import json
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita

NID = 1792695055212
ROOT = Path(__file__).resolve().parent
TEXT = ('<div data-nebli-organizacao="true"><b>Viral exit and spread</b>:<br>'
        'Free naked virions usually leave by {{c1::lysis}}.<br>'
        'Enveloped virions acquire membrane by {{c1::budding}}.<br>'
        'Direct cell-to-cell fusion may form {{c2::syncytia}}.</div>')
EXTRA = ('The figure shows budding and membrane acquisition. Cell fusion spreads infection directly. '
         'Naked virions usually leave by lysis, with exceptions.<br><img src="mb58-brotamento.png" width="460">')


def fields(note):
    return {k: v['value'] for k, v in note['fields'].items()}


def sha(note):
    return hashlib.sha256(json.dumps(fields(note), ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def main():
    a = Anki()
    before = a('notesInfo', notes=[NID])[0]
    if NID in em_tela(a):
        print('Card em tela; adiado.')
        return
    cards = a('cardsInfo', cards=before['cards'])
    assert len(cards) == 2 and {c['ord'] for c in cards} == {0, 1}
    (ROOT / 'before-saida-viral.json').write_text(json.dumps({'fields': fields(before),
        'cards': [{k: c[k] for k in ('cardId', 'queue', 'reps', 'flags')} for c in cards]}, ensure_ascii=False, indent=2))
    if '--apply' not in __import__('sys').argv:
        print(json.dumps({'eligible': NID, 'cards': before['cards']}))
        return
    with escrita(a, 'Correção de saída viral 31/10', sync=False):
        if NID in em_tela(a):
            raise SystemExit('Card entrou na tela; nada foi escrito.')
        fresh = a('notesInfo', notes=[NID])[0]
        if sha(fresh) != sha(before):
            raise SystemExit('Card mudou; nada foi escrito.')
        comment = fields(fresh)['NEBLI_Comentario']
        a('updateNoteFields', note={'id': NID, 'fields': {'Text': TEXT, 'Extra': EXTRA,
                                                       'NEBLI_Comentario': comment + '<br><br>CORRIGIDO, 31, 10, 26.'}})
    after = a('notesInfo', notes=[NID])[0]
    assert fields(after)['Text'] == TEXT and fields(after)['Extra'] == EXTRA
    assert set(after['cards']) == set(before['cards'])
    assert {c['cardId']: (c['queue'], c['reps'], c['flags']) for c in a('cardsInfo', cards=after['cards'])} == {
        c['cardId']: (c['queue'], c['reps'], c['flags']) for c in cards}
    result = {'changed': NID, 'readback': True, 'siblings_preserved': True}
    (ROOT / 'receipt-saida-viral.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result))


if __name__ == '__main__':
    main()
