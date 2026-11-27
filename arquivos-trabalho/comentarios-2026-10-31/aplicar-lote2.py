"""Segundo lote de respostas textuais aos comentários, sem dessuspender notas."""
import hashlib
import json
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita

ROOT = Path(__file__).resolve().parent
BASE = {x['nid']: x for x in json.loads((ROOT / 'live-review.json').read_text())}
FIX = {
    1792659590325: {
        'Text': 'During <b>midgut development</b>, the intestine and liver outgrow the abdominal cavity, causing {{c1::physiological herniation}}.',
        'Extra': 'The midgut loop temporarily enters the umbilical cord and later returns to the abdomen.'},
    1792695052637: {
        'Text': 'During <b>viral replication</b>, a virus makes {{c1::mRNA}} for proteins and full-length {{c1::genome copies}} for new particles.',
        'Extra': 'In many positive-sense RNA viruses, the incoming genome can itself be translated; new full-length copies also become progeny genomes.'},
    1792788316281: {
        'Text': 'A <b>eukaryotic repressor</b> beside an activator can cover its activation domain and prevent recruitment of {{c1::coactivators}}.',
        'Extra': 'This blocks activation without removing the activator from DNA. Competition for the DNA site is a different mechanism.'},
    1792697128629: {
        'Text': '<div data-nebli-organizacao="true"><b>Plexos dos nervos espinais</b> por região:<br>Pescoço → {{c1::cervical::c…}}<br>Membro superior → {{c1::braquial::b…}}<br>Membro inferior → {{c1::lombossacral::l…}}<br>Tórax → {{c1::nenhum::n…}}</div>',
        'Extra': 'Thoracic ventral rami mostly continue as intercostal nerves. Plexuses redistribute fibers to the neck and limbs.'},
    1792713410554: {
        'Text': 'Na <b>hipertensão portal</b>, as veias {{c1::paraumbilicais}} comunicam-se com as {{c1::epigástricas superficiais}} e produzem a cabeça de medusa.',
        'Extra': 'Paraumbilical veins carry portal blood near the umbilicus. Superficial epigastric veins drain the abdominal wall into the systemic circulation.'},
}


def vals(n):
    return {k: v['value'] for k, v in n['fields'].items()}


def sha(fields):
    return hashlib.sha256(json.dumps(fields, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def main():
    a = Anki()
    live = {n['noteId']: n for n in a('notesInfo', notes=list(FIX))}
    protected = em_tela(a)
    good = [nid for nid in FIX if nid not in protected and sha(vals(live[nid])) == sha(BASE[nid]['fields'])]
    skipped = {str(nid): 'em tela' if nid in protected else 'mudou desde a leitura'
               for nid in FIX if nid not in good}
    if '--apply' not in __import__('sys').argv:
        print(json.dumps({'eligible': good, 'skipped': skipped}, ensure_ascii=False))
        return
    (ROOT / 'before-lote2.json').write_text(json.dumps({str(nid): vals(live[nid]) for nid in good}, ensure_ascii=False, indent=2))
    changed = []
    with escrita(a, 'Comentários de 31/10, lote 2', sync=False):
        protected = em_tela(a)
        fresh = {n['noteId']: n for n in a('notesInfo', notes=good)}
        for nid in good:
            if nid in protected or sha(vals(fresh[nid])) != sha(BASE[nid]['fields']):
                skipped[str(nid)] = 'em tela ou mudou antes da escrita'
                continue
            old = vals(fresh[nid])['NEBLI_Comentario']
            a('updateNoteFields', note={'id': nid, 'fields': dict(FIX[nid], NEBLI_Comentario=old + '<br><br>CORRIGIDO, 31, 10, 26.')})
            changed.append(nid)
    after = {n['noteId']: n for n in a('notesInfo', notes=changed)}
    for nid in changed:
        assert all(vals(after[nid])[k] == v for k, v in FIX[nid].items()), nid
        assert vals(after[nid])['NEBLI_Comentario'].endswith('CORRIGIDO, 31, 10, 26.'), nid
        assert after[nid]['tags'] == live[nid]['tags'], nid
    result = {'changed': changed, 'skipped': skipped, 'readback': True}
    (ROOT / 'receipt-lote2.json').write_text(json.dumps(result, ensure_ascii=False, indent=2))
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
