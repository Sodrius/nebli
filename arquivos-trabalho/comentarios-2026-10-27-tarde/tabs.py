"""Gera Tabs de todos os irmãos mantidos nas notas alteradas, antes de escrever no Anki."""
import copy
import hashlib
import json
import re
from pathlib import Path

from nebli import explicacoes as e
from nebli.contexto_tab import index

R = Path(__file__).resolve().parent
snap = json.loads((R / 'snapshot/notes.json').read_text())
by = {n['noteId']: n for n in snap}
changes = {x['nid']: x for x in json.loads((R / 'propostas.json').read_text())}
retire = set(json.loads((R / 'retirar.json').read_text()))
cards = json.loads((R / 'snapshot/cards.json').read_text())
ctx = index()
payload, meta = [], {}
for card in cards:
    nid = card['note']
    if nid not in changes or nid in retire or 'Text' not in card['fields']:
        continue
    changed = changes[nid]['after']
    if set(changed) <= {'NEBLI_Comentario', 'NEBLI_Resposta'}:
        continue
    q = copy.deepcopy(card)
    for key, value in changed.items():
        if key in q['fields']:
            q['fields'][key]['value'] = value
    text = q['fields']['Text']['value']
    indices = {int(v) - 1 for v in re.findall(r'\{\{c(\d+)::', text)}
    if q['ord'] not in indices:
        continue
    item, digest, _ = e.item(None, q, contexto=ctx)
    payload.append(item)
    meta[str(q['cardId'])] = {'hash': digest, 'note': nid, 'ord': q['ord']}

(R / 'tabs-payloads.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2))
(R / 'tabs-meta.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2))
system = e.STYLE.read_text() + '\n\nExplique o mecanismo em três parágrafos, do básico a uma relação útil além do card. Evite repetir a frente, listas e texto longo no verso visível. Preserve o recorte da aula e as exceções. Se a frente for ambígua ou incorreta, retorne revisar e diga por quê.'
out = {}
for i in range(0, len(payload), 8):
    batch = payload[i:i + 8]
    fingerprint = hashlib.sha256(json.dumps(batch, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:12]
    path = R / f'tabs-lote-{i // 8}-{fingerprint}.json'
    if path.exists():
        generated = json.loads(path.read_text())
    else:
        generated, _ = e.codex_cli(system, batch)
        path.write_text(json.dumps(generated, ensure_ascii=False, indent=2))
    if set(generated) != {x['id'] for x in batch}:
        raise SystemExit(f'Lote {i // 8}: IDs de Tab divergentes')
    out.update(generated)
    print(f'Tabs {len(out)}/{len(payload)}', flush=True)
issues = [(cid, x.get('motivo') or e.problema_estilo(x.get('texto'))) for cid, x in out.items()
          if x.get('status') != 'ok' or e.problema_estilo(x.get('texto'))]
(R / 'tabs.json').write_text(json.dumps(out, ensure_ascii=False, indent=2))
print('issues', issues)
raise SystemExit(bool(issues))
