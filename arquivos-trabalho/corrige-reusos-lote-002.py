"""Resolve cadeias de reuso pós-deduplicação e aplica apenas tags faltantes."""
import json
from pathlib import Path
from nebli.decks import Anki, escrita, em_tela
B=Path.home()/"NEBLI-privado/kenhub/referencia-externa/lote-002/build-ciano/relatorio.json"
r=json.loads(B.read_text()); A=Anki()
live=A("notesInfo",notes=A("findNotes",query="tag:NEBLI::referencia-externa::kenhub"))
ids={}
for n in live:
 s=n["fields"].get("ID (hidden)",{}).get("value") or n["fields"].get("ankihub_id",{}).get("value")
 if s: ids[s]=n["noteId"]
redirect={f"khref:{x['unit']}:{x['structure']}:ciano":x["canonical"] for x in r["reused"] if x["canonical"] in ids}
def resolve(s):
 seen=set()
 while s not in ids and s in redirect and s not in seen: seen.add(s);s=redirect[s]
 return s
for x in r["reused"]: x["canonical"]=resolve(x["canonical"])
actions=[]
for unit in sorted({x["unit"] for x in r["reused"]}):
 nids=sorted({ids[x["canonical"]] for x in r["reused"] if x["unit"]==unit and x["canonical"] in ids})
 if nids: actions.append({"action":"addTags","version":6,"params":{"notes":nids,"tags":f"NEBLI::referencia-externa::unidade::{unit}"}})
touched={n for a in actions for n in a["params"]["notes"]}
if em_tela(A).intersection(touched): raise SystemExit("adiado: nota de reuso está em tela")
with escrita(A,"corrigir vínculos de reuso do lote 002",sync=False):
 out=A("multi",actions=actions)
 if any(x.get("error") for x in out): raise RuntimeError(out)
B.write_text(json.dumps(r,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"unit_groups":len(actions),"notes_linked":len(touched)}))
