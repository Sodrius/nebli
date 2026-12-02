from nebli.decks import Anki
from pathlib import Path
import json,re
A=Anki();qs={'ACA':'"anterior cerebral artery"','MCA':'"middle cerebral artery"','PCA':'"posterior cerebral artery"','lenticulo':'lenticulostriate','territory':'"cerebral" "territory"','labyrinthine':'"labyrinthine artery"','veins':'"cerebral veins"','sinuses':'"transverse sinus"','straight':'"straight sinus"','ICA':'"internal carotid"','ophthalmic':'"ophthalmic artery"','vertebral':'"vertebral artery"','circle':'"circle of Willis"','cyclophosphamide':'cyclophosphamide','bicarbonate':'"pancreatic" "bicarbonate"','splanchnic':'"greater splanchnic"'}
out={}
for k,q in qs.items():
 ids=A('findNotes',query='"deck:*AnKing*" '+q)
 if not ids:ids=A('findNotes',query=q)
 ns=A('notesInfo',notes=ids[:90]) if ids else []
 out[k]={'query':q,'total':len(ids),'notes':[{'nid':n['noteId'],'campos':{k:v['value'] for k,v in n['fields'].items() if v['value'] and (k in ['Text','Extra'] or '<img' in v['value'])}} for n in ns]}
Path('arquivos-trabalho/comentarios-2026-12-01b/figuras/busca-anking.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
print([(k,v['total']) for k,v in out.items()])
