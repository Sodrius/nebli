from nebli.decks import Anki
from pathlib import Path
import json
A=Anki();out={}
for k,q in {'car-t':'"deck:*AnKing*" ("chimeric antigen" OR "CAR-T")','cadaver':'"deck:*Referências*" ("cerebral arter" OR "cerebral vein" OR "dural sinus")'}.items():
 ids=A('findNotes',query=q);ns=A('notesInfo',notes=ids[:70]) if ids else []
 out[k]=[{'nid':n['noteId'],'fields':{k:v['value'] for k,v in n['fields'].items() if v['value']}} for n in ns]
 print(k,len(ids))
Path('arquivos-trabalho/comentarios-2026-12-01b/figuras/busca-extra.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
for n in out['car-t']:
 print(n['nid'], [(k,v[:400]) for k,v in n['fields'].items() if k=='Text' or '<img' in v][:4])
