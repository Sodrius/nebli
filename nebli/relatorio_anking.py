"""Diff verificável da fonte AnKing, com motivo por campo alterado."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

FIELDS = ('Text', 'Front', 'Back', 'Extra', 'Header', 'Remarks')


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def generate(run, plan, sources, reasons=None):
    reasons = reasons or {}
    rows = []
    for entry in plan.get('entries', []) + plan.get('anking_compartilhados', []):
        if entry.get('origin') != 'AnKing':
            continue
        source = sources.get(int(entry['src']))
        if not source:
            raise ValueError(f"fonte AnKing ausente: {entry['key']}")
        before = {k: v['value'] if isinstance(v, dict) else v for k, v in source['fields'].items()}
        after = entry['fields']
        changes = []
        for field in FIELDS:
            if field in after and before.get(field, '') != after[field]:
                reason = reasons.get(entry['key'], {}).get(field, '')
                changes.append(dict(campo=field, antes=before.get(field, ''), depois=after[field], motivo=reason))
        rows.append(dict(key=entry['key'], source_nid=entry['src'],
                         fields_hash=digest(after), source_hash=digest(before), alteracoes=changes))
    report = dict(selection_hash=plan['selection_hash'], notas=rows)
    run = Path(run)
    (run/'RELATORIO-ANKING.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    lines = ['# Relatório AnKing', '', 'Comparação com a fonte capturada no build. IDs de origem preservados.', '']
    for row in rows:
        lines += [f"## {row['key']} — fonte {row['source_nid']}", '']
        if not row['alteracoes']:
            lines += ['Sem alteração nos campos de conteúdo.', '']
        for change in row['alteracoes']:
            lines += [f"**{change['campo']}** — {change['motivo'] or 'PENDENTE: justificar alteração'}", '',
                      'Antes:', '```html', change['antes'], '```', 'Depois:', '```html', change['depois'], '```', '']
    if not rows:
        lines += ['Nenhuma nota AnKing própria nesta corrida; conferir os compartilhados no plano.', '']
    (run/'RELATORIO-ANKING.md').write_text('\n'.join(lines))
    return report


def verify(run, plan):
    if int(plan.get('pipeline_versao', 0)) < 18:
        return []
    errors = []
    try:
        report = json.loads((Path(run)/'RELATORIO-ANKING.json').read_text())
        rows = {r['key']: r for r in report['notas']}
        if report['selection_hash'] != plan['selection_hash']:
            errors.append('relatório desatualizado')
        expected = [e for e in plan.get('entries', []) + plan.get('anking_compartilhados', []) if e.get('origin') == 'AnKing']
        if set(rows) != {e['key'] for e in expected}:
            errors.append('inventário AnKing divergente')
        for e in expected:
            row = rows.get(e['key'], {})
            if row.get('fields_hash') != digest(e['fields']) or not row.get('source_hash'):
                errors.append(e['key'] + ': conteúdo mudou')
            if any(not str(c.get('motivo', '')).strip() for c in row.get('alteracoes', [])):
                errors.append(e['key'] + ': falta porquê')
        if not plan.get('entries'):
            errors.append('plano vazio')
        if not (Path(run)/'RELATORIO-ANKING.md').is_file():
            errors.append('relatório legível ausente')
    except (OSError, ValueError, KeyError, TypeError):
        errors.append('relatório ausente ou inválido')
    return [('[duro F-20261111-CODEX-03] relatório AnKing antes/depois/porquê atual' +
             (': ' + '; '.join(errors[:4]) if errors else ''), not errors)]
