# -*- coding: utf-8 -*-
"""Correcao mecanica de forma nas copias de acervo: tira italico/sublinhado de dentro da lacuna e reduz o negrito
de contexto ao primeiro trecho curto. Cada troca entra em REESCREVER com motivo em REESCRITA_MOTIVOS (o RELATORIO-ANKING
registra antes e depois). Rodar, conferir a lista impressa e colar em plan/s0_header.py."""
import json, pathlib, re, sys
C = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(C.parents[1]))
from nebli import lint_cards
from nebli.verificador_casos import forma_das_lacunas

plan = json.loads((C / "plan.json").read_text())
por_chave = {e["key"]: e for e in plan["entries"]}
trocas, motivos = {}, {}
for key, e in por_chave.items():
    if e.get("origin") == "Autoral":
        continue
    issues = [("dura", m) for m in (forma_das_lacunas(e, False, v21=True) or [])]
    if not issues:
        continue
    txt = e["fields"].get("Text", "")
    novo = txt
    quais = [m for n, m in issues if n == "dura"]
    if any("dentro da lacuna" in m for m in quais):
        def limpa(m):
            return "{{c" + m.group(1) + "::" + re.sub(r"</?(i|u|em)>", "", m.group(2)) + "}}"
        novo = re.sub(r"\{\{c(\d+)::(.*?)\}\}", limpa, novo, flags=re.S)
    if any("excesso de negrito" in m for m in quais):
        fora = [(m.start(), m.group(0), m.group(2)) for m in re.finditer(r"<(b|strong)>(.*?)</\1>", novo, re.S)
                if "{{c" not in m.group(2)]
        for _i, (_pos, inteiro, dentro) in enumerate(sorted(fora, key=lambda x: -len(x[2]))[:max(0, len(fora) - 1)]):
            novo = novo.replace(inteiro, dentro, 1)
    if novo != txt:
        pares = []
        for a, b in zip(re.split(r"(\{\{c\d+::.*?\}\})", txt, flags=re.S), re.split(r"(\{\{c\d+::.*?\}\})", novo, flags=re.S)):
            if a != b and a.strip():
                pares.append((a, b))
        trocas[key] = pares or [(txt, novo)]
        motivos[key] = {"Text": "forma: destaque dentro da lacuna retirado e negrito de contexto reduzido ao trecho que discrimina (MODELOS-AUTORAL C1, padrao de 26/11)"}
print(json.dumps({"REESCREVER": trocas, "MOTIVOS": motivos}, ensure_ascii=False, indent=1))
