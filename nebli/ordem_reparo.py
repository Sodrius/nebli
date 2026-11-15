"""Repara só as etiquetas de ordem (NEBLI::ordem::<curto>-NN) de uma aula instalada, pelo plano: cada nota do plano
(própria ou associada) fica com a posição do plano para ESTE prefixo; posição velha deste prefixo sai. Não toca campos,
cores, bandeiras, suspensão nem a ordem de outras aulas. Uso: python3 -m nebli.ordem_reparo <corrida> [<corrida> ...] [--simular]
Motivo (15/11): rpe_instalar removia a ordem das outras aulas ao atualizar uma nota associada."""
import json, sys
from pathlib import Path
from nebli.decks import Anki, escrita


def alvo(run):
    plan = json.loads((run / "plan.json").read_text()); rec = json.loads((run / "receipt.json").read_text())
    short = plan["short"]; pre = f"NEBLI::ordem::{short}-"
    nid = {n["key"]: n["nid"] for n in rec["notes"] if not n.get("retirado")}
    want = {}
    for e in plan["entries"]:
        t = [x for x in e["tags"] if x.startswith(pre)]
        if t and e["key"] in nid: want[nid[e["key"]]] = t[0]
    for k, s in plan.get("compartilhados", {}).items():
        if s.get("ordem_tag", "").startswith(pre): want[int(k)] = s["ordem_tag"]
    return pre, want


def main(argv):
    sim = "--simular" in argv; runs = [Path(a) for a in argv if not a.startswith("--")]
    A = Anki(); feitos = []
    for run in runs:
        pre, want = alvo(run)
        notes = A("notesInfo", notes=list(want))
        ops = []
        for n in notes:
            if not n: continue
            tira = [t for t in n["tags"] if t.startswith(pre) and t != want[n["noteId"]]]
            poe = want[n["noteId"]] not in n["tags"]
            if tira or poe: ops.append((n["noteId"], tira, want[n["noteId"]] if poe else None))
        plan = json.loads((run / "plan.json").read_text()); L = plan["lesson_id"]; short = plan["short"]
        ids = A("findNotes", query=f'"tag:NEBLI::{L}"')
        sobra = [n for n in A("notesInfo", notes=[i for i in ids if i not in want]) if n]
        soltas = []
        for n in sobra:  # nota com a etiqueta da aula que o plano não tem (retirada ou devolvida à aula dona): sai desta aula
            tags = [t for t in n["tags"] if t == f"NEBLI::{L}" or t.startswith(f"NEBLI::cor::{L}::") or t.startswith(pre)
                    or t == f"NEBLI::compartilhado::{short}"]
            soltas.append((n["noteId"], tags, any(t.startswith("NEBLI::retirado::") for t in n["tags"])))
        ops += [(nid, tags, None) for nid, tags, _ in soltas]
        print(f"{run.name}: {len(ops)} notas a ajustar ({len(soltas)} fora do plano, {sum(r for *_, r in soltas)} delas retiradas)")
        feitos.append((run, ops))
    if sim: return
    with escrita(A, "ordem_reparo", sync=False):
        for run, ops in feitos:
            for nid, tira, poe in ops:
                if tira: A("removeTags", notes=[nid], tags=" ".join(tira))
                if poe: A("addTags", notes=[nid], tags=poe)


if __name__ == "__main__":
    main(sys.argv[1:])
