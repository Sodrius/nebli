"""Integra Dicer/RISC/Argonaute e responde aos pedidos de imagem sem perder histórico."""
import base64
import hashlib
import json
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita

ROOT = Path(__file__).resolve().parent
IMG = ROOT / 'rnai-dicer-risc-20261031.png'
IMAGE_HTML = '<br><img src="' + IMG.name + '" style="width:100%;max-width:900px;height:auto">'
FIX = {
    1792786399910: {
        'Text': '<div data-nebli-organizacao="true"><b>siRNA pathway</b><br>dsRNA → {{c1::Dicer}} → siRNA guide<br>guide + RISC/{{c2::Argonaute}} → matching mRNA cut<br>guide stays → next target</div>',
        'Extra': 'Dicer makes a short duplex; one strand stays with RISC. Catalytically active Argonaute cuts a sufficiently complementary target, and the guide can act again.' + IMAGE_HTML,
    },
    1792786400257: {
        'Extra': 'The siRNA guide pairs with a matching mRNA in RISC. Catalytically active Argonaute cuts the target; Dicer processed the precursor earlier. See the full Dicer → RISC → cut → guide reuse sequence below.' + IMAGE_HTML,
    },
    1792786400608: {
        'Extra': 'The cleaved mRNA is degraded, while the siRNA guide remains in RISC to find another matching transcript.' + IMAGE_HTML,
    },
}


def vals(n):
    return {k: v['value'] for k, v in n['fields'].items()}


def main():
    a = Anki()
    before = {n['noteId']: n for n in a('notesInfo', notes=list(FIX))}
    protected = em_tela(a)
    eligible = [nid for nid in FIX if nid not in protected]
    skipped = [nid for nid in FIX if nid in protected]
    if '--apply' not in __import__('sys').argv:
        print(json.dumps({'eligible': eligible, 'skipped': skipped}, ensure_ascii=False))
        return
    (ROOT / 'before-rnai.json').write_text(json.dumps({str(nid): vals(before[nid]) for nid in eligible}, ensure_ascii=False, indent=2))
    changed, fields_done = [], {}
    with escrita(a, 'Imagem e organizador RNAi', sync=False):
        protected = em_tela(a)
        fresh = {n['noteId']: n for n in a('notesInfo', notes=eligible)}
        for nid in eligible:
            if nid in protected or vals(fresh[nid]) != vals(before[nid]):
                skipped.append(nid)
                continue
            if not changed:
                data = base64.b64encode(IMG.read_bytes()).decode()
                assert a('storeMediaFile', filename=IMG.name, data=data) == IMG.name
            fields = dict(FIX[nid])
            if nid != 1792786399910:
                fields['NEBLI_Comentario'] = vals(fresh[nid])['NEBLI_Comentario'] + '<br><br>CORRIGIDO, 31, 10, 26.'
            a('updateNoteFields', note={'id': nid, 'fields': fields})
            changed.append(nid)
            fields_done[nid] = fields
    for nid in changed:
        n = a('notesInfo', notes=[nid])[0]
        assert all(vals(n)[k] == v for k, v in fields_done[nid].items()), nid
        assert n['cards'] == before[nid]['cards'] and n['tags'] == before[nid]['tags'], nid
        assert IMG.name in a('cardsInfo', cards=n['cards'])[0]['answer'], nid
    if changed:
        assert a('retrieveMediaFile', filename=IMG.name) == base64.b64encode(IMG.read_bytes()).decode()
    receipt = {'status': 'aplicado_verificado', 'notas': [
        {'nid': nid, 'campos': {k: v for k, v in fields_done[nid].items() if k != 'NEBLI_Comentario'},
         'comentario_corrigido': nid != 1792786399910} for nid in changed],
        'skipped': skipped, 'media_sha256': hashlib.sha256(IMG.read_bytes()).hexdigest(),
        'readback': True, 'render': True}
    p = ROOT / 'receipt-regressao-rnai-20261031.json'
    p.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
    reg = Path('config/correcoes-vigentes.json')
    d = json.loads(reg.read_text())
    d['revisoes'].append({'recibo': str(p), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()})
    reg.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'changed': changed, 'skipped': skipped, 'readback': True}, ensure_ascii=False))


if __name__ == '__main__':
    main()
