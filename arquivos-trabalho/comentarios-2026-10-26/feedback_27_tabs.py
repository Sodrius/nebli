"""Gera Tabs para os irmãos ativos das 14 notas da coleta de 27/10."""
import copy
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli import explicacoes as e
from nebli.contexto_tab import index

R=Path(__file__).resolve().parent
snap=json.loads((R/'feedback-27-snapshot.json').read_text())
changes={x['nid']:x for x in json.loads((R/'feedback-27-propostas.json').read_text())}
by={n['noteId']:n for n in snap['notes']}
cards=[];payload=[];meta={};ctx=index()
for c in snap['cards']:
 if c['note'] not in changes:continue
 q=copy.deepcopy(c);n=by[c['note']]
 for k,v in changes[c['note']]['after'].items():q['fields'][k]['value']=v
 text=q['fields']['Text']['value'];indices={int(v)-1 for v in re.findall(r'\{\{c(\d+)::',text)}
 if c['ord'] not in indices:continue
 cards.append(q);p,digest,_=e.item(None,q,contexto=ctx);payload.append(p);meta[str(c['cardId'])]={'hash':digest,'note':c['note'],'ord':c['ord']}
(R/'feedback-27-cards-previstos.json').write_text(json.dumps(cards,ensure_ascii=False,indent=2))
(R/'feedback-27-tabs-payloads.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2))
system=e.STYLE.read_text()+'\n\nAs explicações Tab podem ter profundidade, mas o comentário visível no verso do card deve ser curto. Explique o mecanismo em três parágrafos sem repetir a resposta. Preserve exceções e recorte da aula. Se a frente for ambígua ou cientificamente errada, retorne revisar com motivo específico.'
out={};chunks=[payload[i:i+8] for i in range(0,len(payload),8)]
for i,chunk in enumerate(chunks):
 fingerprint=hashlib.sha256(json.dumps(chunk,ensure_ascii=False,sort_keys=True).encode()).hexdigest()[:12]
 p=R/f'feedback-27-tabs-lote-{i}-{fingerprint}.json'
 if p.exists():batch=json.loads(p.read_text())
 else:
  batch,_=e.codex_cli(system,chunk);p.write_text(json.dumps(batch,ensure_ascii=False,indent=2))
 assert set(batch)=={x['id'] for x in chunk}
 out.update(batch);print(len(out),'/',len(payload),flush=True)
issues=[(cid,x.get('motivo') or e.problema_estilo(x.get('texto'))) for cid,x in out.items() if x.get('status')!='ok' or e.problema_estilo(x.get('texto'))]
(R/'feedback-27-tabs.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
(R/'feedback-27-tabs-meta.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
print('faces',len(cards),'issues',issues)
assert not issues
