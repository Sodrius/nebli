"""Valida propostas, imagens, clozes e deriva readback esperado sem escrever no Anki."""
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from nebli.decks import Anki, em_tela

R = Path(__file__).resolve().parent
rows = json.loads((R / 'propostas.json').read_text())
retire = json.loads((R / 'retirar.json').read_text())
a = Anki()
ids = sorted({x['nid'] for x in rows} | set(retire))
live = {n['noteId']: n for n in a('notesInfo', notes=ids)}
cards = {c['cardId']: c for c in a('cardsInfo', cards=[cid for n in live.values() for cid in n['cards']])}
media_dir = Path.home() / 'Library/Application Support/Anki2/User 1/collection.media'
errors = []
if len({x['nid'] for x in rows}) != len(rows):
    errors.append('IDs de nota duplicados nas propostas')


def digest(fields):
    return hashlib.sha256(json.dumps(fields, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


assets = set()
for row in rows:
    nid = row['nid']
    if nid not in live:
        errors.append(f'{nid}: nota ausente')
        continue
    current = {k: v['value'] for k, v in live[nid]['fields'].items()}
    absent = sorted(set(row['after']) - set(current))
    if absent:
        errors.append(f'{nid}: campos ausentes no modelo {absent}')
    if digest(current) != row['sha256']:
        errors.append(f'{nid}: edição concorrente')
    if not row['source'] or not row['why']:
        errors.append(f'{nid}: justificativa/fonte vazia')
    text = row['after'].get('Text', current.get('Text', ''))
    if 'Text' in row['after']:
        nums = {int(x) for x in re.findall(r'\{\{c(\d+)::', text)}
        if not nums or nums != set(range(1, max(nums) + 1)):
            errors.append(f'{nid}: índices cloze inválidos {nums}')
    for value in row['after'].values():
        for name in re.findall(r'<img[^>]+src="([^"]+)"', value):
            if not (media_dir / name).is_file():
                path = R / 'media' / name
                if not path.is_file():
                    errors.append(f'{nid}: mídia ausente {name}')
                else:
                    assets.add(name)
                    if name.endswith('.svg'):
                        try:
                            ET.parse(path)
                        except ET.ParseError as exc:
                            errors.append(f'{name}: SVG inválido: {exc}')
    if 'NEBLI_Comentario' in row['after'] and not row['after']['NEBLI_Comentario'].startswith(current['NEBLI_Comentario']):
        errors.append(f'{nid}: comentário original alterado')

report = {
    'propostas': len(rows),
    'notas_aposentar': len(retire),
    'cartoes_aposentar': sum(len(live[n]['cards']) for n in retire if n in live),
    'assets_novos': sorted(assets),
    'nota_em_tela': sorted(em_tela(a)),
    'flags_antes': {str(nid): {str(cid): cards[cid]['flags'] for cid in live[nid]['cards']} for nid in ids if nid in live},
    'errors': errors,
}
(R / 'preflight.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
print(json.dumps({k: v for k, v in report.items() if k != 'flags_antes'}, ensure_ascii=False))
raise SystemExit(bool(errors))
