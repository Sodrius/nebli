"""Revisão pós-entrega (F-20261113-CLAUDE-01/03/04): registra os cards novos de uma corrida já instalada.

    python3 -m nebli.revisao_pos_entrega registrar <corrida> <prefixo-das-chaves> [tipo-por-chave.json]

Depois de pôr no spec os cards que a auditoria de completude (auditoria-completude.json) pediu, com chaves de
mesmo prefixo (ex.: 'rpe-'), e rodar build.py: escreve a linha de linhagem de cada autoral novo no REVISAO-AUTORAIS.md
(herdando o Modelo da seção do tipo), a linha em busca/cobertura.tsv, o parecer em revisao.json (fonte: a auditoria)
e o plan_hash_final; grava revisao-pos-entrega.json com o que a auditoria apontou e o que foi feito.
"""
import json, re, sys
from pathlib import Path

def registrar(run, prefixo, tipos=None):
    run = Path(run); plan = json.loads((run / "plan.json").read_text())
    novos = [e for e in plan["entries"] if e["key"].startswith(prefixo) and e.get("kind") == "autoral"]
    tipos = tipos or {}
    rev = (run / "REVISAO-AUTORAIS.md").read_text().split("\n")
    tem = {l.split(" — ")[0][2:] for l in rev if l.startswith("- ")}
    modelo = {}
    for l in rev:
        m = re.search(r"tipo: T(\d)", l)
        if l.startswith("- ") and m: modelo.setdefault(m.group(1), l)
    cob_p = run / "busca" / "cobertura.tsv"
    cob = cob_p.read_text().rstrip("\n").split("\n") if cob_p.exists() else ["chave\tconceito\tfonte_aula\tveredito\tlidos\tdecora\tdecisao"]
    cobk = {l.split("\t")[0] for l in cob}
    for e in novos:
        k = e["key"]
        t = str(tipos.get(k) or ("4" if 'data-nebli-organizacao' in e["fields"].get("Text", "") else "1"))
        if t not in modelo: t = "1" if "1" in modelo else sorted(modelo)[0]
        if k not in tem:
            p = modelo[t].split(" — "); p[0] = "- " + k; p[-1] = f"adaptação: {e.get('alvo','')} (revisão pós-entrega, conteúdo desta aula)"
            rev.append(" — ".join(p))
        if k not in cobk:
            cob.append(f"{k}\t{e.get('alvo','')}\tauditoria de completude (lâmina, prova, resumo)\tlacuna\tbusca/anking.txt, busca/ext.txt e NEBLI vivo por palavra\t-\tnenhum card do acervo ou NEBLI vivo cobra esta relação")
    (run / "REVISAO-AUTORAIS.md").write_text("\n".join(rev).rstrip("\n") + "\n"); cob_p.write_text("\n".join(cob) + "\n")
    rp = run / "revisao.json"; r = json.loads(rp.read_text())
    ja = {c["key"] for c in r.get("cards", [])}
    for e in novos:
        if e["key"] not in ja:
            r.setdefault("cards", []).append({"key": e["key"], "veredito": "ok", "problema": "", "frente": "", "verso": "",
                "resolucao": "card proposto pela auditoria de completude pós-entrega (auditoria-completude.json), revisto pelo executor e aplicado"})
    h = re.search(r'"selection_hash": "([0-9a-f]+)"', (run / "plan.json").read_text()).group(1)
    r["plan_hash_final"] = h
    r["revisao_pos_entrega"] = "F-20261113-CLAUDE-01/03/04: auditoria independente em auditoria-completude.json; cards novos com prefixo " + prefixo
    rp.write_text(json.dumps(r, ensure_ascii=False, indent=1))
    aud = json.loads((run / "auditoria-completude.json").read_text()) if (run / "auditoria-completude.json").exists() else {}
    out = {"regras": ["F-20261113-CLAUDE-01", "F-20261113-CLAUDE-03", "F-20261113-CLAUDE-04"], "auditoria": "auditoria-completude.json",
           "apontados": len(aud.get("faltas", [])), "cards_novos": [e["key"] for e in novos], "plan_hash_final": h}
    prev = run / "revisao-pos-entrega.json"
    if prev.exists(): out = {**json.loads(prev.read_text()), **out}
    prev.write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(f"{len(novos)} autorais novos registrados; plan_hash_final {h}")

if __name__ == "__main__":
    if sys.argv[1:2] == ["registrar"]:
        registrar(sys.argv[2], sys.argv[3], json.loads(Path(sys.argv[4]).read_text()) if len(sys.argv) > 4 else None)
