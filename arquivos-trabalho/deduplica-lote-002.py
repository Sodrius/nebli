"""Converte cópias exatas do lote 002 já existentes no lote 001 em reusos."""
import json
from pathlib import Path
from nebli.kenhub.referencia_externa import checkpoint_gate
B=Path.home()/"NEBLI-privado/kenhub/referencia-externa"
old=json.loads((B/"lote-001/build-ciano/relatorio.json").read_text())
p=B/"lote-002/build-ciano/relatorio.json"; new=json.loads(p.read_text())
known={(c["structure"],c["source_sha256"]):c["stable_id"] for c in old["cards"]}
drop=[]
for c in new["cards"]:
 canonical=known.get((c["structure"],c["source_sha256"]))
 if canonical: drop.append((c,canonical))
if drop:
 ids={c["stable_id"] for c,_ in drop}; new["cards"]=[c for c in new["cards"] if c["stable_id"] not in ids]
 by={u["slug"]:u for u in new["units"]}
 for c,canonical in drop:
  by[c["unit"]]["built"]-=1; by[c["unit"]]["reused"]+=1
  new["reused"].append({"unit":c["unit"],"structure":c["structure"],"canonical":canonical})
new["gate_problems"]=checkpoint_gate({"units":new["units"]});new["gate_ok"]=not new["gate_problems"]
p.write_text(json.dumps(new,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"cross_batch_reused":len(drop),"cards":len(new["cards"]),"reused":len(new["reused"]),"gate_ok":new["gate_ok"]}))
