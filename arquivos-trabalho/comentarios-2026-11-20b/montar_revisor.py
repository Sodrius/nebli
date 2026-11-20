"""Monta revisor-mestre-lista.json (propostas G1–G3, similares G*/V*, notas novas) e roda nebli.revisor_mestre preparar."""
import glob, json, re, subprocess, sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[2]))
from pathlib import Path
P = Path(__file__).resolve().parent
img = lambda s: re.sub(r'<img[^>]*src="([^"]+)"[^>]*>', r'[IMG \1]', s or '')
R = json.loads((P / 'RODADA.json').read_text())
itens = {int(i['nid']): i for i in R['itens']}
lista = []
for f in sorted(glob.glob(str(P / 'propostas-G*.json'))):
    for p in json.load(open(f)):
        it = itens[int(p['nid'])]
        campos = p.get('campos') or {}
        lista.append({'id': str(p['nid']), 'origem': 'rodada', 'grupo': p.get('grupo', Path(f).stem[-2:]), 'estado': p['estado'],
                      'fala': it.get('fala', ''), 'tipos': it['tipos'],
                      'antes': {k: img(it['antes_campos'].get(k, '')) for k in campos},
                      'depois': {k: img(v) for k, v in campos.items()}, 'comandos': p.get('comandos', []),
                      'modelo': p.get('modelo') or {}, 'pendente': p.get('pendente_motivo', '')})
vivo = {}
sims = [s for f in sorted(glob.glob(str(P / 'similares-*.json'))) for s in json.load(open(f))]
if sims:
    from nebli.decks import Anki
    A = Anki()
    vivo = {n['noteId']: {k: v['value'] for k, v in n['fields'].items()} for n in A('notesInfo', notes=[int(s['nid']) for s in sims])}
for s in sims:
    lista.append({'id': str(s['nid']), 'origem': 'similar', 'estado': 'corrigido', 'fala': '', 'tipos': [],
                  'antes': {k: img(vivo.get(int(s['nid']), {}).get(k, '')) for k in s['campos']},
                  'depois': {k: img(v) for k, v in s['campos'].items()}, 'motivo': s.get('motivo', ''), 'criterio': s.get('criterio', '')})
for f in sorted(glob.glob(str(P / 'novas-*.json'))):
    for n in json.load(open(f)):
        lista.append({'id': 'nova-' + n['key'], 'origem': 'nova', 'estado': 'nova', 'fala': '', 'tipos': [], 'antes': {},
                      'depois': {k: img(v) for k, v in n['fields'].items()}, 'motivo': n.get('motivo', '')})
(P / 'revisor-mestre-lista.json').write_text(json.dumps(lista, ensure_ascii=False, indent=1))
print(len(lista), 'itens')
sys.exit(subprocess.call([sys.executable, '-m', 'nebli.revisor_mestre', 'preparar', str(P), '--entrada', str(P / 'revisor-mestre-lista.json')], cwd=P.parents[1]))
