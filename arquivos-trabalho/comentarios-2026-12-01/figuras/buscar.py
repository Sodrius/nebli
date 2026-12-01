import json,re
from pathlib import Path
from nebli.decks import Anki
A=Anki(); out={}
qs={'ghrelin':'ghrelin','nutrient':'SGLT1','glycocalyx':'glycocalyx','sphincter':'"internal anal sphincter"','cd40':'CD40L macrophage','candida':'Candida pseudohyphae','mycelium':'mycelium','striatum':'"dorsal striatum"','ventricle':'"lateral ventricle"','pelvic':'"pelvic splanchnic"','mesoderm':'peritoneum mesoderm','influenza':'hemagglutinin neuraminidase','trigeminal':'trigeminal','cytopathic':'cytopathic','interferon':'interferon antiviral','complexes':'"immune complexes"','embolism':'"systemic embolism"','fistula':'rectovaginal','pancreatic':'"pancreatic secretion"','zymogen':'zymogen granule','tongue':'tongue innervation','ganglia':'"prevertebral ganglia"','tumor':'"clonal selection"','editing':'immunoediting','Lynch':'"Lynch syndrome"','shortreflex':'"short reflex"','vagus':'"vagal trunk"','rectum':'"inferior hypogastric"'}
for k,q in qs.items():
 ids=A('findNotes',query='deck:*AnKing* '+q)
 if not ids: ids=A('findNotes',query=q)
 ns=A('notesInfo',notes=ids[:80]) if ids else []
 out[k]={'query':q,'total':len(ids),'notes':[{'nid':n['noteId'],'fields':{k:v['value'] for k,v in n['fields'].items() if v['value'] and (k in ['Text','Extra'] or '<img' in v['value'])}} for n in ns]}
Path('arquivos-trabalho/comentarios-2026-12-01/figuras/busca.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
print([(k,v['total'],sum(any('<img' in x for x in n['fields'].values()) for n in v['notes'])) for k,v in out.items()])
