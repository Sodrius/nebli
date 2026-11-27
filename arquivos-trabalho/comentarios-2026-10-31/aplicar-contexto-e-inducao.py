"""Corrige seis comentários textuais; preserva estado de revisão e suspensões."""
import hashlib
import json
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita

RUN = Path(__file__).resolve().parent
SNAP = {n['nid']: n for n in json.loads((RUN / 'live-review.json').read_text())}
FIX = {
    1790972067861: {
        'Text': 'Which <b>liver lobe</b> contacts the anterior surface of the stomach? {{c1::Left lobe}}',
        'Extra': 'The diaphragm and anterior abdominal wall also face the anterior stomach.'},
    1791023363069: {
        'Text': 'In <b>gastric glands</b>, progenitor cells migrating toward the base become {{c1::secretory cells}}.',
        'Extra': 'They replace parietal, chief and enteroendocrine cells. The surface epithelium renews faster.'},
    1792081480814: {
        'Text': 'In <b>granulomas</b>, peripheral T cells support macrophages through {{c1::cytokine signaling}}.',
        'Extra': 'T-cell cytokines help keep macrophages activated around material that is hard to eliminate.'},
    1792695021189: {
        'Text': 'During <b>viral entry</b>, uncoating releases the genome in the cytoplasm, after {{c1::endosomal acidification}}, or at the {{c2::nuclear pore}}.',
        'Extra': 'The route depends on the virus and where its genome must function.'},
    1792659606977: {
        'Text': '<div data-nebli-organizacao="true"><b>Hepatocyte ER</b> functions:<br>Rough ER → {{c1::protein synthesis}}<br>Smooth ER → {{c1::drug metabolism}}</div>',
        'Extra': 'Rough ER supplies secreted plasma proteins. Smooth ER modifies lipophilic drugs, often helping their elimination.'},
    1793199675757: {
        'Text': '<div data-nebli-organizacao="true"><b>Virus isolation</b> needs living host cells:<br>{{c1::Cell culture::C…}}<br>{{c1::Embryonated eggs::E…}}<br>{{c1::Laboratory animals::A…}}</div>',
        'Extra': 'Viruses cannot multiply in cell-free culture medium. Eggs and animal inoculation remain useful for selected viruses; cell culture is the usual laboratory system.'},
}


def digest(fields):
    return hashlib.sha256(json.dumps(fields, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def values(note):
    return {k: v['value'] for k, v in note['fields'].items()}


def main():
    a = Anki()
    live = {n['noteId']: n for n in a('notesInfo', notes=list(FIX))}
    protected = em_tela(a)
    eligible = [nid for nid in FIX if nid not in protected and digest(values(live[nid])) == digest(SNAP[nid]['fields'])]
    skipped = {str(nid): 'card em tela' if nid in protected else 'mudou desde a leitura'
               for nid in FIX if nid not in eligible}
    if '--apply' not in __import__('sys').argv:
        print(json.dumps({'eligible': eligible, 'skipped': skipped}, ensure_ascii=False))
        return
    backup = {str(nid): {'fields': values(live[nid]), 'cards': SNAP[nid]['cards'], 'tags': live[nid]['tags']}
              for nid in eligible}
    (RUN / 'before-contexto-e-inducao.json').write_text(json.dumps(backup, ensure_ascii=False, indent=2))
    changed = []
    with escrita(a, 'Correções de contexto e indução 31/10', sync=False):
        protected = em_tela(a)
        fresh = {n['noteId']: n for n in a('notesInfo', notes=eligible)}
        for nid in eligible:
            if nid in protected or digest(values(fresh[nid])) != digest(SNAP[nid]['fields']):
                skipped[str(nid)] = 'card em tela ou mudou antes da escrita'
                continue
            old_comment = values(fresh[nid])['NEBLI_Comentario']
            fields = dict(FIX[nid], NEBLI_Comentario=old_comment + '<br><br>CORRIGIDO, 31, 10, 26.')
            a('updateNoteFields', note={'id': nid, 'fields': fields})
            changed.append(nid)
    final = {n['noteId']: n for n in a('notesInfo', notes=changed)}
    for nid in changed:
        fields = values(final[nid])
        assert all(fields[k] == v for k, v in FIX[nid].items()), nid
        assert fields['NEBLI_Comentario'].endswith('CORRIGIDO, 31, 10, 26.'), nid
        assert final[nid]['tags'] == live[nid]['tags'], nid
    result = {'changed': changed, 'skipped': skipped, 'readback': True}
    (RUN / 'receipt-contexto-e-inducao.json').write_text(json.dumps(result, ensure_ascii=False, indent=2))
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
