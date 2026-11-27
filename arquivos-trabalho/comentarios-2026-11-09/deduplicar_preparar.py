import json,re,collections
from pathlib import Path
from nebli.rotulos import canonical
P=Path(__file__).parent;ns={n['noteId']:n for n in json.loads((P/'inventario-notas.json').read_text())};cs=json.loads((P/'inventario-cards.json').read_text());groups=collections.defaultdict(list)
for c in cs:
 if not canonical(c['deckName']).startswith('NEBLI::UC07::'):continue
 n=ns[c['note']]
 if n['modelName']!='NEBLI Kenhub IO v1':continue
 f=n['fields'];img=f['Imagem']['value'];m=re.search(r'src="(kh-[^"]+)"',img)
 if m:groups[m[1]].append(c)
result=[]
for image,group in groups.items():
 if len(group)<2:continue
 group.sort(key=lambda c:(-c['reps'],-bool(ns[c['note']]['fields'].get('NEBLI_Comentario',{}).get('value')),c['note']))
 keep=group[0];result.append({'imagem':image,'manter':keep['note'],'retirar':[c['note']for c in group[1:]],'cards':group,'nomes':[ns[c['note']]['fields']['Nome PT']['value']for c in group],'motivo':'Mesmo alvo Kenhub e mesma figura de identificação; manter maior histórico e associar a outra aula, sem excluir notas.'})
(P/'duplicatas-io.json').write_text(json.dumps(result,ensure_ascii=False,indent=1));print('grupos',len(result),'excedentes',sum(len(x['retirar'])for x in result))
for r in result:print(r['manter'],r['retirar'],r['nomes'])
