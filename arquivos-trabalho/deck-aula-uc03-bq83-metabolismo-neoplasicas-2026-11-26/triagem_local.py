"""Triagem dos achados da busca por IA local (Ollama), F-20261126-CLAUDE-02. Saída: busca/triagem-local.json com a sugestão de cada
nid exigido pelo gate 13; o que vira decisão é conferido por gates_v21.conferir_motivo, e 'entra' é revisto por Claude antes de ir ao spec."""
import json, sys, urllib.request
from pathlib import Path
RUN = Path(__file__).parent
sys.path.insert(0, str(RUN.parents[1]))
from nebli import gates_v21 as g

MODELO = "qwen3.5:9b"
d = json.loads((RUN / "lista.json").read_text())
itens = {i["id"]: i for i in d["itens"]}
plan = json.loads((RUN / "plan.json").read_text())
dentro = g._no_plano(plan)
req = g.exigidos(RUN)
meta = g.meta_indice()
old = json.loads((RUN / "busca" / "triagem-local.json").read_text()) if (RUN / "busca" / "triagem-local.json").exists() else {}


def ask(prompt):
    body = json.dumps({"model": MODELO, "prompt": prompt, "stream": False, "think": False, "options": {"temperature": 0}}).encode()
    r = json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/generate", body), timeout=300))
    return r["response"].strip()


out = dict(old)
for nid, (acervo, chave) in req.items():
    if nid in out:
        continue
    if nid in dentro:
        out[nid] = {"sugestao": "entra", "por": "já no plano (cópia ou associada)"}
        continue
    m = meta.get(nid) or {}
    item = itens.get(str(chave).split(":")[0], {})
    card = f"{m.get('frente', '')} | {m.get('extra', '')[:300]}"
    prompt = (f"Lecture topic: metabolism of cancer cells (Warburg effect, biomass vs ATP, AMPK, NADPH, glutamine, citrate, HIF-1, cachexia).\n"
              f"Lecture item: {item.get('saber', chave)}\nCandidate flashcard: {card}\n\n"
              "Classify the flashcard with ONE word:\n"
              "entra = teaches a mechanism, definition, number or comparison of this lecture item (basic science, not treatment)\n"
              "clinica = about a disease presentation, diagnosis, drug, treatment or patient management\n"
              "nao-relacionado = about a different subject not in this lecture\n"
              "outra-aula = basic science of a related but different lecture (e.g. glycogen, urea cycle, generic enzyme kinetics)\n"
              "Answer only the word.")
    resp = ask(prompt).lower().split()[0].strip(".:,")
    out[nid] = {"sugestao": resp, "acervo": acervo, "chave": chave, "card": card[:200]}
    (RUN / "busca" / "triagem-local.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
from collections import Counter
print(Counter(v["sugestao"] for v in out.values()))
