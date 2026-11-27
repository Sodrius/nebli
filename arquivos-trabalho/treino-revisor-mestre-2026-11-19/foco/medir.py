import json
import re
from pathlib import Path

from nebli.revisor_mestre import medir

d = Path(__file__).resolve().parent
def load(path):
    return json.loads(path.read_text())

report = {}
for kind, chave in [('cards', 'dimensao'), ('cobertura', 'escopo'), ('historico', 'dimensao')]:
    gold = load(d / f'{kind}-gabarito.json')
    tags = {c['id']: c[chave] for c in load(d / f'{kind}-entrada.json')}
    styles = ['base', 'foco']
    if kind == 'historico' and (d / 'historico-regressao.execucao.json').exists():
        styles.append('regressao')
    for style in styles:
        name = f'{kind}-{style}'
        raw = (d / f'{name}.txt').read_text()
        answers = re.findall(r'(?m)^\s*(?:[-*]\s*)?\**([CH]\d+)\**[\s:–—-]+\**(bom|defeito|incerto)\b', raw, re.I)
        predictions = {key.upper(): val.lower() for key, val in answers}
        assert len(answers) == len(predictions) and set(predictions) == set(gold), (name, sorted(set(gold) - set(predictions)))
        events = [json.loads(l) for l in (d / f'{name}.jsonl').read_text().splitlines()]
        assert not any(e.get('item',{}).get('type') in {'command_execution','mcp_tool_call','web_search','file_change'} for e in events), name
        usage = next(e['usage'] for e in reversed(events) if 'usage' in e)
        cells = {}
        for tag in sorted(set(tags.values())):
            g = {i: x['rotulo'] for i,x in gold.items() if tags[i] == tag}
            cells[tag] = medir(g, {i: predictions[i] for i in g})
        report[name] = {'resultados': cells, 'vereditos': predictions, 'uso': usage,
                        'execucao': load(d / f'{name}.execucao.json')}
        for tag, cell in cells.items():
            fmt = lambda k:f"{cell[k]['n']}/{cell[k]['d']}"
            print(name, tag, 'acerto',fmt('acerto'),'detecção',fmt('deteccao'),'alarme',fmt('falso_alarme'),'abstenção',fmt('abstencao'))
(d / 'metricas.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
