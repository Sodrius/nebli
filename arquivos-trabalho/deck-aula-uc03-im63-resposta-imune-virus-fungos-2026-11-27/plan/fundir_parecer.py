# -*- coding: utf-8 -*-
"""Funde a segunda passada do revisor (revisao-2.json: todo autoral, sobre o texto corrigido) no parecer unico
(revisao.json), preservando a completude, o risco de leech e os apontamentos de cards que nao sao autorais."""
import json, pathlib, sys
C = pathlib.Path(__file__).parent.parent
plan = json.loads((C / "plan.json").read_text())
r1 = json.loads((C / "revisao.json").read_text())
r2 = json.loads((C / (sys.argv[1] if len(sys.argv) > 1 else "revisao-2.json")).read_text())
novos = {c["key"]: c for c in r2["cards"]}
saiu = {e["key"] for e in plan["entries"]}
fundidos, vistos = [], set()
for c in r1["cards"]:
    k = c["key"]
    if k in novos:
        n = dict(novos[k])
        n["resolucao"] = c.get("resolucao", "")
        fundidos.append(n); vistos.add(k)
    else:
        fundidos.append(c)
for k, c in novos.items():
    if k not in vistos:
        fundidos.append(c)
r1["cards"] = fundidos
r1["revisor"] = {"identidade": f"{r1['revisor']['identidade']} + segunda passada {r2['revisor'].get('identidade','')}".strip(),
                 "execucao": f"{r1['revisor']['execucao']} | {r2['revisor'].get('execucao','')}".strip()}
r1["plan_hash_revisado"] = r2.get("plan_hash_revisado", r1.get("plan_hash_revisado"))
r1["plan_hash_final"] = plan.get("selection_hash")
(C / "revisao.json").write_text(json.dumps(r1, ensure_ascii=False, indent=1))
print("cards no parecer:", len(fundidos), "| hash final:", r1["plan_hash_final"])
