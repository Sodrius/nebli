"""Correções com texto definido e conferência de versão; exclui a nota em revisão."""
import hashlib
import json
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita

ROOT = Path(__file__).resolve().parent
SNAP = {n['noteId']: n for n in json.loads((ROOT / 'snapshot/notes.json').read_text())}
FIX = {
    1792787231967: {
        'Text': '<b>Regulatory RNAs</b> act by:<br>Folding into a ligand-sensitive shape: {{c1::riboswitch}}<br>Base-pairing with a target RNA: {{c1::siRNA}}<br>Recruiting silencing proteins onto its own chromosome: {{c1::Xist}}',
        'Extra': 'A riboswitch changes shape when a molecule binds. siRNA guides Argonaute to complementary RNA. Xist coats the X chromosome that produces it and recruits proteins that establish repressive chromatin.'},
    1792695057693: {
        'Text': '<div data-nebli-organizacao="true"><b>Antiviral targets in the viral life cycle</b><br>Entry inhibitors block {{c1::entry}} into the host cell.<br>Polymerase inhibitors block genome {{c1::replication}}.<br>Protease inhibitors block virion {{c1::maturation}}.</div>',
        'Extra': 'Each drug class acts at a different step. Blocking genome copying prevents new templates; blocking protein processing prevents infectious progeny.'},
}


def digest(note):
    fields = {k: v['value'] for k, v in note['fields'].items()}
    return hashlib.sha256(json.dumps(fields, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def main():
    a = Anki()
    live = {n['noteId']: n for n in a('notesInfo', notes=list(FIX))}
    protected = em_tela(a)
    eligible = [nid for nid in FIX if nid not in protected and digest(live[nid]) == digest(SNAP[nid])]
    skipped = {str(nid): 'em tela' if nid in protected else 'mudou desde o retrato'
               for nid in FIX if nid not in eligible}
    if '--apply' not in __import__('sys').argv:
        print(json.dumps({'eligible': eligible, 'skipped': skipped}, ensure_ascii=False))
        return
    with escrita(a, 'Correções de comentários 31/10', sync=False):
        protected = em_tela(a)
        fresh = {n['noteId']: n for n in a('notesInfo', notes=eligible)}
        eligible = [nid for nid in eligible if nid not in protected and digest(fresh[nid]) == digest(SNAP[nid])]
        actions = []
        for nid in eligible:
            old_comment = fresh[nid]['fields']['NEBLI_Comentario']['value']
            after = dict(FIX[nid])
            after['NEBLI_Comentario'] = old_comment + '<br><br>CORRIGIDO, 31, 10, 26.'
            actions.append({'action': 'updateNoteFields', 'version': 6,
                            'params': {'note': {'id': nid, 'fields': after}}})
        outcomes = a('multi', actions=actions) if actions else []
        if any(x.get('error') for x in outcomes):
            raise RuntimeError(outcomes)
    final = {n['noteId']: n for n in a('notesInfo', notes=eligible)}
    for nid in eligible:
        for key, value in FIX[nid].items():
            assert final[nid]['fields'][key]['value'] == value, (nid, key)
        assert final[nid]['fields']['NEBLI_Comentario']['value'].endswith('CORRIGIDO, 31, 10, 26.')
    receipt = {'changed': eligible, 'skipped': skipped, 'readback': True}
    (ROOT / 'receipt-seguros.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2))
    print(json.dumps(receipt, ensure_ascii=False))


if __name__ == '__main__':
    main()
