import json, sys, re
from pathlib import Path
RUN = Path(__file__).parent
sys.path.insert(0, str(RUN.parents[1]))
from nebli import gates_v21 as g
from nebli.semantica import call
plan = json.loads((RUN / "plan.json").read_text()); d = json.loads((RUN / "lista.json").read_text())
req = g.exigidos(RUN); dentro = g._no_plano(plan)
tri = json.loads((RUN / "busca" / "triagem-local.json").read_text())
manual = json.loads((RUN / "busca" / "decisoes-manuais.json").read_text()) if (RUN / "busca" / "decisoes-manuais.json").exists() else {}
# cópias vivas
q = " OR ".join(f'"tag:NEBLI::source::nid-{n}"' for n in req if n not in dentro)
copia = {}
if q:
    for n in call("notesInfo", notes=call("findNotes", query=f"({q})")):
        src = next(t.split("nid-")[1] for t in n["tags"] if t.startswith("NEBLI::source::nid-"))
        aula = next((t.split("::", 1)[1] for t in n["tags"] if re.match(r"NEBLI::2026-", t)), None)
        copia.setdefault(src, aula)
decks = [d_ for d_ in call("deckNames") if d_.startswith("NEBLI")]
def deck_da_aula(lesson):  # 2026-uc03-patologia-09-lesao-celular → "09 Lesão celular..." pelo número + UC
    m = re.match(r"2026-(uc\d+)-[a-z-]+?-(\d+)-", lesson or "")
    if not m: return None
    uc, n = m.group(1).upper(), m.group(2)
    for dk in decks:
        last = dk.split("::")[-1]
        if f"::{uc}" in dk.replace(" (", "::(") and re.match(rf"{n}\b", re.sub(r"\s*\(.*", "", last)):
            return re.sub(r"\s*\(.*", "", last)
    return None
dec, falta = {}, []
anki = lambda a, **p: call(a, **p)
for nid in req:
    if nid in manual: dec[nid] = manual[nid]; continue
    if nid in dentro: dec[nid] = "entra"; continue
    if nid in copia and deck_da_aula(copia[nid]):
        cand = f"outra-aula:{deck_da_aula(copia[nid])}"
        if g.conferir_motivo(nid, cand, plan, RUN, d, anki) is None: dec[nid] = cand; continue
    s = tri.get(nid, {}).get("sugestao", "")
    for cand in ([s] if s in ("clinica", "nao-relacionado") else []) + ["nao-relacionado", "clinica"]:
        if g.conferir_motivo(nid, cand, plan, RUN, d, anki) is None:
            dec[nid] = cand; break
    else:
        falta.append(nid)
(RUN / "busca" / "decisoes.json").write_text(json.dumps({"decisoes": dec, "nota": "pré-triagem local (qwen3.5:9b) revista por Claude; entra = no deck (cópia ou associada); outra-aula = deck onde a cópia viva já mora"}, ensure_ascii=False, indent=1))
from collections import Counter
print(Counter(v.split(":")[0] for v in dec.values()), "faltam", len(falta))
for n in falta: print(n, req[n], tri.get(n, {}).get("sugestao"), (g.meta_indice().get(n) or {}).get("frente", "")[:150])
