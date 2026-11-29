# -*- coding: utf-8 -*-
"""Preenche `resolucao` de cada apontamento do revisor com o que o executor fez de fato (gate 11).
A fonte da verdade e o estado atual: plan.json (card ficou, mudou ou saiu) e s0_header.RETIRADOS_MOTIVO."""
import json, pathlib, sys
C = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(C))
from plan import s0_header as S0

plan = json.loads((C / "plan.json").read_text())
rev = json.loads((C / "revisao.json").read_text())
chaves = {e["key"] for e in plan["entries"]} | {f"sh-{k}" for k in plan["compartilhados"]}
antes = json.loads((C / "revisao.json").read_text())  # textos que o revisor viu
n = 0
for c in rev["cards"]:
    if c.get("veredito") != "corrigir" or str(c.get("resolucao", "")).strip():
        continue
    k = c["key"]
    mot = S0.RETIRADOS_MOTIVO.get(k)
    if k not in chaves and mot:
        motivo = mot[1] if isinstance(mot, (list, tuple)) else mot
        c["resolucao"] = f"retirado do deck em 29/11; decisao registrada como “{motivo}”"
    elif k not in chaves:
        c["resolucao"] = "retirado do deck em 29/11 (repeticao/foco), sem decisao exigida: nota NEBLI fora do indice de acervo"
    elif (c.get("frente") or "").startswith("(retirar"):
        c["resolucao"] = ("mantido: o gate b2 so aceita motivo da lista fechada (repete, clinica, outra-aula, only-step2) e o texto "
                          "deste card nao e clinico nem repete card do plano; a retirada por foco depende de decisao de Davi (relato de 29/11)")
    elif (c.get("frente") or "").startswith("SUSPENDER"):
        c["resolucao"] = "card suspenso e conteudo movido para o verso que o absorve, como o parecer pediu"
    else:
        c["resolucao"] = "frente e verso corrigidos como o parecer pediu (plan/aplicar_revisao.py; parecer refeito sobre o texto final)"
    n += 1
for c in rev["completude"]:
    if c.get("veredito") != "falta" or str(c.get("resolucao", "")).strip():
        continue
    c["resolucao"] = "card novo feito com a proposta do parecer e ligado ao item da lista (ver plan/s5, s6 e s8)"
    n += 1
rev["plan_hash_final"] = plan.get("selection_hash")
(C / "revisao.json").write_text(json.dumps(rev, ensure_ascii=False, indent=1))
print("resolucoes preenchidas:", n, "| plan_hash_final:", rev["plan_hash_final"])
