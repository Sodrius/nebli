import json
from pathlib import Path

p = Path(__file__).parent
plan = json.loads((p / 'plano-final.json').read_text())
affected = []
reasons = {}
for directory in (p, p / 'complemento'):
    if not (directory / 'readback.json').is_file():
        continue
    before = json.loads((directory / 'backup-notas-antes.json').read_text())
    after = {
        n['noteId']: n for n in json.loads((directory / 'readback.json').read_text())
    }
    for n in before:
        nid = n['noteId']
        a = after.get(nid)
        if not a or 'NEBLI::origem::AnKing' not in n['tags']:
            continue
        changed = [k for k in ('Text','Extra') if k in n['fields'] and n['fields'][k]['value'] != a['fields'][k]['value']]
        if changed:
            source = next((t.removeprefix('NEBLI::source::nid-') for t in n['tags'] if t.startswith('NEBLI::source::nid-')), 'ver tag de origem no backup')
            reasons_for_note = '. '.join(f"{k} — {v['motivo']}" for k,v in plan['notas'][str(nid)]['motivos'].items())
            if 'hanahan-2022-fig6.png' in a['fields'].get('Extra',{}).get('value',''):
                reasons_for_note += ' Quadro de hallmarks solicitado por Davi, com a figura 6 e tabela de consulta.'
            reasons[nid] = reasons_for_note or 'Alteração solicitada no comentário da nota de estudo.'
            affected.append((nid,changed,source,'complemento/' if directory != p else ''))
lines = ['# Alterações nas cópias AnKing', '',
         'Os campos exatos de cada nota estão nos backups e no readback, indexados pelo ID da nota. A coluna de origem usa a tag da própria nota quando disponível.', '',
         '| Nota de estudo | Origem | Campos | Evidência |', '|---|---|---|---|']
for nid, changed, src, prefix in sorted(affected):
    lines.append(f"| {nid} | {src} | {', '.join(changed)} | [Antes]({prefix}backup-notas-antes.json) · [Depois]({prefix}readback.json) |")
lines += ['', '## Motivos', '']
for nid,text in sorted(reasons.items()):
    lines.append(f'- {nid} — {text.lstrip()}')
(p / 'RELATORIO-ANKING-CORRECOES.md').write_text('\n'.join(lines)+'\n')
print(len(affected), 'registros de cópias alteradas')
