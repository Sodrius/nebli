from nebli.decks import Anki
from nebli.preflight import chunks
from pathlib import Path
import json,re
a=Anki()
qs=['"Nome PT:*central*"','"Nome PT:*ínsula*"','"Nome PT:*insular*"','"Nome PT:*temporal inferior*"','"Nome PT:*hipocampo*"','"Nome PT:*rostro*"','"Nome PT:*arqueado*"','"Nome PT:*cíngulo*"','"Nome PT:*pariet*occipital*"']
ids=set()
for q in qs: ids.update(a("findNotes",query=q))
ns=[n for b in chunks(sorted(ids)) for n in a("notesInfo",notes=b)]
ns=[n for n in ns if "Kenhub" in n["modelName"]]
Path(__file__).with_name('candidatos-io.json').write_text(json.dumps(ns,ensure_ascii=False,indent=1))
for n in ns: print(n['noteId'],n['fields'].get('Nome PT',{}).get('value'),n['modelName'])
