"""Correções curtas de 31/10; preserva IDs, irmãos, comentários e histórico."""
import hashlib
import json
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita

ROOT = Path(__file__).resolve().parent
FIX = {
    1792695019915: {
        'Text': '<div data-nebli-organizacao="true"><b>Influenza: entrada × saída</b><br>Entrada: {{c1::hemagglutinin (HA)}} binds sialic acid on the host cell.<br>Saída: {{c2::neuraminidase (NA)}} cleaves sialic acid so new virions can leave.</div>',
        'Extra': 'HA attaches influenza to the cell. After budding, NA prevents newly formed virions from remaining bound to sialic acid or clumping together.'},
    1792695022241: {
        'Text': 'In viruses with an <b>early/late gene program</b>, early mRNAs produce {{c1::genome-replication proteins}}, and late mRNAs produce {{c2::virion structural proteins}}.',
        'Extra': 'Replication machinery is needed before genomes can be copied and packaged. This timing is not universal: many RNA viruses express their genes together.'},
    1793301694595: {
        'Text': 'During a <b>viral infection</b>, type I interferon makes neighboring cells enter an {{c1::antiviral state}}, reducing viral protein synthesis and spread before T-cell control.',
        'Extra': 'The infected cell releases IFN-α/β; neighboring cells induce antiviral proteins. This slows production of new virions and buys time for the adaptive response, but does not guarantee that neighboring cells avoid infection.'},
    1792695056243: {
        'Text': 'In <b>influenza</b>, {{c1::neuraminidase (NA)}} cleaves sialic acid so newly formed virions detach from the infected cell.',
        'Extra': 'HA binds sialic acid during attachment; NA removes it after budding, preventing new particles from remaining stuck or clumping together.'},
}
FULLY_CORRECTED = {1792695019915, 1792695022241, 1793301694595}


def vals(n):
    return {k: v['value'] for k, v in n['fields'].items()}


def digest(v):
    return hashlib.sha256(json.dumps(v, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def main():
    a = Anki()
    baseline = {n['noteId']: n for n in a('notesInfo', notes=list(FIX))}
    protected = em_tela(a)
    eligible = [nid for nid in FIX if nid not in protected]
    skipped = {str(nid): 'em tela' for nid in FIX if nid in protected}
    if '--apply' not in __import__('sys').argv:
        print(json.dumps({'eligible': eligible, 'skipped': skipped}, ensure_ascii=False))
        return
    (ROOT / 'before-lote3.json').write_text(json.dumps({str(nid): vals(baseline[nid]) for nid in eligible}, ensure_ascii=False, indent=2))
    changed = []
    with escrita(a, 'Comentários 31/10 lote 3', sync=False):
        protected = em_tela(a)
        fresh = {n['noteId']: n for n in a('notesInfo', notes=eligible)}
        for nid in eligible:
            if nid in protected or digest(vals(fresh[nid])) != digest(vals(baseline[nid])):
                skipped[str(nid)] = 'em tela ou alterada antes da escrita'
                continue
            fields = dict(FIX[nid])
            if nid in FULLY_CORRECTED:
                fields['NEBLI_Comentario'] = vals(fresh[nid])['NEBLI_Comentario'] + '<br><br>CORRIGIDO, 31, 10, 26.'
            a('updateNoteFields', note={'id': nid, 'fields': fields})
            changed.append(nid)
    after = {n['noteId']: n for n in a('notesInfo', notes=changed)}
    for nid in changed:
        assert all(vals(after[nid])[k] == v for k, v in FIX[nid].items()), nid
        assert after[nid]['tags'] == baseline[nid]['tags'], nid
        assert after[nid]['cards'] == baseline[nid]['cards'], nid
        if nid in FULLY_CORRECTED:
            assert vals(after[nid])['NEBLI_Comentario'].endswith('CORRIGIDO, 31, 10, 26.'), nid
    receipt = {'changed': changed, 'skipped': skipped, 'readback': True, 'partial': [nid for nid in changed if nid not in FULLY_CORRECTED]}
    (ROOT / 'receipt-lote3.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2))
    print(json.dumps(receipt, ensure_ascii=False))


if __name__ == '__main__':
    main()
