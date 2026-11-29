# -*- coding: utf-8 -*-
"""REVISAO-AUTORAIS.md: uma linha por autoral, com o Modelo do tipo, o Anti, os trechos literais do MODELOS-AUTORAL e
o que foi herdado/adaptado (escrito card a card em plan/s9_revisao.py; MEMORY §1 proibe lote genérico)."""
import json, pathlib, re, sys
C = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(C.parents[1])); sys.path.insert(0, str(C))
from plan import s1_autorais_virus as A1, s2_autorais_fungos as A2, s8_faltantes as A3
from plan import s5_org_virus as O1, s6_org_fungos as O2, s9_revisao as R

MOD = (C.parents[1] / "flashcards" / "projeto" / "MODELOS-AUTORAL.md").read_text(encoding="utf-8")
FLAT = re.sub(r"\s+", " ", MOD)

def trecho(nid, rotulos=("**Modelo", "**Exemplar", "**Anti")):
    """O texto literal do arquivo logo depois da marca daquele nid (>= 40 caracteres, existe no arquivo)."""
    for r in rotulos:
        i = FLAT.find(f"{r} {nid}")
        if i >= 0:
            t = FLAT[i + len(r) + 14:i + len(r) + 124].strip()
            t = t.strip("*·—-— ").replace('"', "'")
            if len(t) >= 40:
                return t
    raise SystemExit(f"nid {nid} sem trecho no MODELOS-AUTORAL")

plan = json.loads((C / "plan.json").read_text())
aut = {e["key"] for e in plan["entries"] if e.get("origin") == "Autoral"}
L = ["# Revisão dos autorais — UC03 P3 Imunologia 63 (refação de 27/11)", "",
     "Uma linha por autoral: o par do MODELOS-AUTORAL que ele herda (§Tn), o Anti que ele evita, os trechos literais dos dois,",
     "o que foi herdado (semelhança) e o que mudou (adaptação). Gate 6 (`modelos_citados`).", ""]
faltam = []
for a in list(A1.A) + list(A2.A) + list(A3.A):
    if a["key"] not in aut: continue
    sem, ada = R.R.get(a["key"], ("", ""))
    if not sem: faltam.append(a["key"]); continue
    L.append(f"- {a['key']} — par: §{a['tipo']} — tipo: {a['tipo']} — MODELO {a['modelo']} — ANTI {a['anti']} — "
             f"modelo: \"{trecho(a['modelo'])}\" — anti: \"{trecho(a['anti'])}\" — semelhança: {sem} — adaptação: {ada}")
for o in list(O1.O) + list(O2.O):
    if o["key"] not in aut: continue
    L.append(f"- {o['key']} — par: §{o['tipo']} — tipo: {o['tipo']} — MODELO {o['modelo']} — ANTI {o['anti']} — "
             f"modelo: \"{trecho(o['modelo'])}\" — anti: \"{trecho(o['anti'])}\" — "
             f"semelhança: {R.ORG[0]} — adaptação: o eixo aqui é {o['alvo']}")
(C / "REVISAO-AUTORAIS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("linhas:", sum(1 for x in L if x.startswith("- ")), "| sem semelhança/adaptação:", faltam)
