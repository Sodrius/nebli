import json
from pathlib import Path

from nebli.decks import Anki
from nebli.rodada_comentarios import pendencias
from nebli.lint_cards import plain

p = Path(__file__).parent
def load(file):
    return json.loads((p / file).read_text())
def save(file, obj):
    (p / file).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + '\n')

r = load('RODADA.json')
plan = load('plano-final.json')
journal = load('diario.json')
after = {n['noteId']: {k:v['value'] for k,v in n['fields'].items()} for n in load('readback.json')}
if (p / 'complemento/readback.json').exists():
    for n in load('complemento/readback.json'):
        after[n['noteId']] = {k:v['value'] for k,v in n['fields'].items()}
    journal.update(load('complemento/diario.json'))
live = pendencias(Anki())
for i in r['itens']:
    nid = i['nid']
    k = str(nid)
    e = journal.get(k, {})
    if e.get('estado') != 'conferido':
        continue
    pe = plan['notas'][k]
    i['comandos_evidencias'] = pe['motivos']
    i['depois_campos'] = after[nid]
    i['corrigido'] = nid not in live
    i['reescrito'] = plain(i['antes_campos'].get('Text', '')) != plain(after[nid].get('Text', ''))
    i['tab'] = 'pendente: conferir vínculo após edição' if i['reescrito'] else 'sem geração'
    i['memoria'] = {
        'estado': 'aplicado_conferido' if i['corrigido'] else 'parcial_conferido',
        'como_melhorou': ' '.join(v['motivo'] for v in pe['motivos'].values() if v.get('motivo')) or 'Pedido explícito tratado no lote final.',
        'evidencia': 'plano-final.json, backup-notas-antes.json, diario.json e readback.json',
        'validacao_davi': 'Ainda sem avaliação após a aplicação.',
    }
save('RODADA.json', r)
save('pendencias-finais.json', live)
print('Conferidas:',len(after),'| encerradas da rodada:',sum(i['corrigido'] is True for i in r['itens']),'| vivas:',len(live))
