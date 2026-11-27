"""Troca a figura do triângulo pela imagem AnKing que mostra os três limites."""
import hashlib
import json
from pathlib import Path

from nebli.decks import Anki, em_tela, escrita

NID = 1792713407379
ROOT = Path(__file__).resolve().parent
NEW = ('The hepatocystic triangle usually contains the cystic artery, which is identified before cholecystectomy.'
       '<br><img src="paste-1416338480300033.jpg" style="width:100%;max-width:584px;height:auto">')


def vals(n):
    return {k: v['value'] for k, v in n['fields'].items()}


def sha(n):
    return hashlib.sha256(json.dumps(vals(n), ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def main():
    a = Anki()
    before = a('notesInfo', notes=[NID])[0]
    if NID in em_tela(a):
        print('Card em tela; adiado.')
        return
    image = Path.home() / 'Library/Application Support/Anki2/User 1/collection.media/paste-1416338480300033.jpg'
    assert image.is_file() and image.stat().st_size > 10000
    (ROOT / 'before-figura-calot.json').write_text(json.dumps({'fields': vals(before),
        'tags': before['tags'], 'cards': before['cards']}, ensure_ascii=False, indent=2))
    if '--apply' not in __import__('sys').argv:
        print(json.dumps({'eligible': NID, 'image': image.name}))
        return
    with escrita(a, 'Figura do triângulo cisto-hepático', sync=False):
        if NID in em_tela(a):
            raise SystemExit('Card entrou na tela; nada foi escrito.')
        fresh = a('notesInfo', notes=[NID])[0]
        if sha(fresh) != sha(before):
            raise SystemExit('Card mudou; nada foi escrito.')
        comment = vals(fresh)['NEBLI_Comentario']
        a('updateNoteFields', note={'id': NID, 'fields': {'Extra': NEW,
            'NEBLI_Comentario': comment + '<br><br>CORRIGIDO, 31, 10, 26.'}})
    after = a('notesInfo', notes=[NID])[0]
    assert vals(after)['Extra'] == NEW and vals(after)['Text'] == vals(before)['Text']
    assert after['tags'] == before['tags'] and after['cards'] == before['cards']
    result = {'changed': NID, 'image': image.name, 'readback': True}
    (ROOT / 'receipt-figura-calot.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result))


if __name__ == '__main__':
    main()
