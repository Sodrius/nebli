"""Confronto offline plano instalado × snapshot, sem declarar leitura de fontes."""
import json,re
from pathlib import Path
R=Path(__file__).resolve().parent;root=R.parent
notes={n['noteId']:n for n in json.loads((R/'snapshot/notes.json').read_text())}
latest={}
for f in root.glob('*/plan-aplicado.json'):
 try:p=json.loads(f.read_text())
 except (OSError,ValueError):continue
 if '::UC03::P1::' not in p.get('deck',''):continue
 lesson=p.get('lesson_id')
 if not lesson:continue
 if lesson not in latest or f.stat().st_mtime>latest[lesson][0].stat().st_mtime:latest[lesson]=(f,p)
out=[]
for lesson,(f,p) in sorted(latest.items()):
 try:receipt=json.loads((f.parent/'receipt.json').read_text())
 except (OSError,ValueError):receipt={}
 installed=receipt.get('notes',[]);installed=installed if isinstance(installed,list) else []
 keys={x.get('key'):x.get('nid') for x in installed if isinstance(x,dict)}
 for nid in p.get('compartilhados',{}):
  if str(nid).isdigit():keys['sh-'+str(nid)]=int(nid)
 expected=set(keys.values())-{None};tag='NEBLI::'+lesson
 live={nid for nid,n in notes.items() if tag in n['tags'] and not any(t.startswith('NEBLI::retirado::') for t in n['tags'])}
 absent=sorted(expected-set(notes));untagged=sorted(nid for nid in expected&set(notes) if tag not in notes[nid]['tags']);retired=sorted(nid for nid in expected&set(notes) if any(t.startswith('NEBLI::retirado::') for t in notes[nid]['tags']))
 out.append({'lesson':lesson,'run':str(f.parent),'notas_previstas_recibo':len(expected),'notas_vivas_com_tag':len(live),'notas_ausentes_snapshot':absent,'notas_sem_associacao':untagged,'notas_retiradas':retired,'escopo':p.get('escopo',{}).get('objetivo',''),'limite':'Confronto estrutural não comprova completude didática nem leitura de fontes. Snapshot pode não incluir cópia que saiu de NEBLI.'})
(R/'p1-auditoria-estrutural.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print(len(out),'aulas P1 com plano instalado')
for x in out:
 if x['notas_ausentes_snapshot'] or x['notas_sem_associacao'] or x['notas_retiradas']:print(x['lesson'], 'ausentes',len(x['notas_ausentes_snapshot']),'sem tag',len(x['notas_sem_associacao']),'retiradas',len(x['notas_retiradas']))
