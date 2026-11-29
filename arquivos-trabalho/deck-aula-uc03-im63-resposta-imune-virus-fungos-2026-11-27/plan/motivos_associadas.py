# -*- coding: utf-8 -*-
"""Porquê de cada campo em que a nota NEBLI viva (associada) difere da fonte AnKing de origem.
A diferença foi feita na aula em que a nota nasceu, não nesta corrida: o motivo diz o que a diferença é, classificado
pelo próprio diff, e deixa claro que esta corrida não tocou no campo. Saída: bloco para colar em s0_header.py."""
import difflib, json, pathlib, re

C = pathlib.Path(__file__).parent.parent
plan = json.loads((C / "plan.json").read_text())
rel = json.loads((C / "RELATORIO-ANKING.json").read_text())
chaves = {e["key"] for e in (plan.get("anking_compartilhados") or [])}
CRED = re.compile(r"Photo credit|Image licensed|openstax|licensed by", re.I)
motivos = {}
for row in rel["notas"]:
    if row["key"] not in chaves:
        continue
    for ch in row["alteracoes"]:
        if str(ch.get("motivo", "")).strip():
            continue
        ops = [(op, ch["antes"][i1:i2], ch["depois"][j1:j2])
               for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ch["antes"], ch["depois"]).get_opcodes() if op != "equal"]
        tirou = "".join(x for o, x, _ in ops if o in ("delete", "replace"))
        pos = "".join(y for o, _, y in ops if o in ("insert", "replace"))
        if CRED.search(tirou) and not pos.strip():
            m = "credito de imagem retirado do campo quando a nota foi feita (figura sem fonte embaixo); esta corrida nao tocou no campo"
        elif not tirou.strip():
            m = "linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo"
        elif "{{c" in pos or "{{c" in tirou:
            m = "cloze ajustado quando a nota foi feita (lacuna no que se decora); esta corrida nao tocou no campo"
        elif re.search(r"style=|width=|max-width", pos + tirou):
            m = "tamanho da figura ajustado quando a nota foi feita (largura responsiva); esta corrida nao tocou no campo"
        else:
            m = "campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo"
        motivos.setdefault(row["key"], {})[ch["campo"]] = m
print("MOTIVOS_ASSOCIADAS = " + json.dumps(motivos, ensure_ascii=False, indent=1))
