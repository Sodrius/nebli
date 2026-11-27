"""Gera explicações próprias para cada irmão dos cinco cards corrigidos."""
import copy
import json
import sqlite3
import sys
from pathlib import Path

if '--feedback-27' in sys.argv:
    import feedback_27_tabs
    raise SystemExit()

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli import explicacoes as e
from nebli.contexto_tab import index

R=Path(__file__).resolve().parent
snapshot=json.loads((R/'novos-snapshot.json').read_text())
changes={x['nid']:x for x in json.loads((R/'novos-propostas.json').read_text())}
cards=[];payload=[];mapping={}
for c in snapshot['cards']:
    if c['note'] not in changes:continue
    q=copy.deepcopy(c)
    for k,v in changes[c['note']]['after'].items():q['fields'][k]['value']=v
    cards.append(q)
    p,digest,_=e.item(None,q,contexto=index())
    payload.append(p);mapping[p['id']]={'cardId':c['cardId'],'note':c['note'],'hash':digest,'ord':c['ord']}
(R/'novos-cards-previstos.json').write_text(json.dumps(cards,ensure_ascii=False,indent=2))
(R/'novos-tabs-payloads.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2))
system=e.STYLE.read_text()+'\n\nEscreva três parágrafos autossuficientes em português simples. Use o conteúdo da aula MB58 como escopo; preserve exceções. Se uma afirmação estiver cientificamente errada ou a pergunta ambígua, retorne status revisar com motivo específico. Imagens são no verso e não são prova de que toda família viral siga o mesmo ciclo.'
result,_=e.codex_cli(system,payload)
assert set(result)==set(mapping)
issues=[(cid,v.get('motivo') or e.problema_estilo(v.get('texto'))) for cid,v in result.items() if v.get('status')!='ok' or e.problema_estilo(v.get('texto'))]
(R/'novos-tabs.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
(R/'novos-tabs-meta.json').write_text(json.dumps(mapping,ensure_ascii=False,indent=2))
print('faces',len(cards),'problemas',issues)
assert not issues
