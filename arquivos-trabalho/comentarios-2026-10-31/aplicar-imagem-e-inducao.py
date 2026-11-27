"""Finaliza imagem HA/NA e encurta o organizador de antivirais."""
import base64
import hashlib
import json
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita

ROOT = Path(__file__).resolve().parent
IMAGE = ROOT / 'influenza-ha-na-20261031.png'
MEDIA = IMAGE.name
FIX = {
    1792695056243: {
        'Extra': 'HA binds sialic acid during attachment; NA cleaves it after budding, so new particles do not remain stuck to the cell.<br><img src="' + MEDIA + '" style="width:100%;max-width:760px;height:auto">'},
    1792695057292: {
        'Text': '<div data-nebli-organizacao="true"><b>Limits of antiviral therapy</b><br><u>Drug design</u><br>Use of host pathways → {{c1::few selective targets}}<br>Different viral families → {{c1::limited broad coverage}}<br><u>Treatment</u><br>Latent infected cells → {{c2::no active replication}}<br>Late tissue injury → {{c2::less reversible benefit}}</div>',
        'Extra': 'Host dependence and viral diversity constrain drug design. Latency and late injury constrain treatment for infections where those problems apply.'},
}


def vals(n):
    return {k: v['value'] for k, v in n['fields'].items()}


def digest(v):
    return hashlib.sha256(json.dumps(v, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def main():
    a = Anki()
    before = {n['noteId']: n for n in a('notesInfo', notes=list(FIX))}
    protected = em_tela(a)
    eligible = [nid for nid in FIX if nid not in protected]
    skipped = {str(nid): 'em tela' for nid in FIX if nid in protected}
    if '--apply' not in __import__('sys').argv:
        print(json.dumps({'eligible': eligible, 'skipped': skipped}, ensure_ascii=False))
        return
    (ROOT / 'before-imagem-e-inducao.json').write_text(json.dumps({str(nid): vals(before[nid]) for nid in eligible}, ensure_ascii=False, indent=2))
    changed = []
    with escrita(a, 'Imagem influenza e indução antiviral', sync=False):
        protected = em_tela(a)
        fresh = {n['noteId']: n for n in a('notesInfo', notes=eligible)}
        for nid in eligible:
            if nid in protected or digest(vals(fresh[nid])) != digest(vals(before[nid])):
                skipped[str(nid)] = 'em tela ou alterada antes da escrita'
                continue
            if nid == 1792695056243:
                result = a('storeMediaFile', filename=MEDIA, data=base64.b64encode(IMAGE.read_bytes()).decode())
                assert result == MEDIA, result
            fields = dict(FIX[nid])
            fields['NEBLI_Comentario'] = vals(fresh[nid])['NEBLI_Comentario'] + '<br><br>CORRIGIDO, 31, 10, 26.'
            a('updateNoteFields', note={'id': nid, 'fields': fields})
            changed.append(nid)
    after = {n['noteId']: n for n in a('notesInfo', notes=changed)}
    for nid in changed:
        assert all(vals(after[nid])[k] == v for k, v in FIX[nid].items()), nid
        assert vals(after[nid])['NEBLI_Comentario'].endswith('CORRIGIDO, 31, 10, 26.'), nid
        assert after[nid]['tags'] == before[nid]['tags'] and after[nid]['cards'] == before[nid]['cards'], nid
    if 1792695056243 in changed:
        assert a('retrieveMediaFile', filename=MEDIA) == base64.b64encode(IMAGE.read_bytes()).decode()
    receipt = {'changed': changed, 'skipped': skipped, 'readback': True, 'media_sha256': hashlib.sha256(IMAGE.read_bytes()).hexdigest() if 1792695056243 in changed else None}
    (ROOT / 'receipt-imagem-e-inducao.json').write_text(json.dumps(receipt, ensure_ascii=False, indent=2))
    print(json.dumps(receipt, ensure_ascii=False))


if __name__ == '__main__':
    main()
