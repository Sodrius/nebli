"""Gera Tabs para a versão prevista em arquivos locais, sem abrir o cache vivo."""
import json,copy
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
from nebli import explicacoes as e
from nebli.contexto_tab import index
R=Path(__file__).resolve().parent;out=R/'tabs';out.mkdir(exist_ok=True)
cards=json.loads((R/'cards-previstos.json').read_text());context=index();sources={x['source_nid']:x for x in json.loads((R/'novas-notas-preparadas.json').read_text())};payloads=[];hashes={}
for c in cards:
 q=copy.deepcopy(c)
 if str(q['note']).startswith('new-source-'):q['note']=sources[int(str(q['note']).rsplit('-',1)[1])]['old_nid']
 payload,digest,nid=e.item(None,q,contexto=context);payloads.append(payload);hashes[payload['id']]={'hash':digest,'note':c['note'],'ord':c['ord']}
(R/'tabs-payloads.json').write_text(json.dumps(payloads,ensure_ascii=False,indent=2));(R/'tabs-hashes-previstos.json').write_text(json.dumps(hashes,ensure_ascii=False,indent=2))
system=e.STYLE.read_text()+'\n\nUse planejamento como intenção de encaixe, não como fonte científica. Mantenha relações básicas, explique siglas e evite extrapolação clínica. Cada irmão tem alvo próprio. Não atribua ausência de imagem a defeito de card textual. Se o enunciado for uma simplificação, explique o fundamento com qualificação correta.'
chunks=[payloads[i:i+12] for i in range(0,len(payloads),12)]
def produce(i,chunk):
 path=out/f'lote-{i:02d}.json'
 if path.exists():return i,json.loads(path.read_text())
 result,_=e.codex_cli(system,chunk)
 missing=set(x['id'] for x in chunk)-set(result)
 if missing:raise RuntimeError(f'Lote {i} incompleto: {missing}')
 path.write_text(json.dumps(result,ensure_ascii=False,indent=2));return i,result
all_results={}
with ThreadPoolExecutor(max_workers=2) as pool:
 fs=[pool.submit(produce,i,chunk) for i,chunk in enumerate(chunks)]
 for f in as_completed(fs):
  i,result=f.result();all_results.update(result);print(f'Lote {i} preparado; {len(all_results)}/{len(payloads)} Tabs',flush=True)
problems=[]
for cid,x in all_results.items():
 problem=e.problema_estilo(x.get('texto')) if x.get('status')=='ok' else x.get('motivo','status ausente')
 if problem:problems.append({'id':cid,'problema':problem})
(R/'tabs-preparados.json').write_text(json.dumps(all_results,ensure_ascii=False,indent=2));(R/'tabs-validacao.json').write_text(json.dumps(problems,ensure_ascii=False,indent=2));print('Geração offline concluída; problemas formais:',len(problems),flush=True)
