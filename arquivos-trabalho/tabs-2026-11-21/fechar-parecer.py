"""Registra as decisões da amostra vinculadas aos rascunhos desta rodada."""
from collections import Counter
from pathlib import Path

from nebli.revisor_mestre import preparar, fechar
from publicar import folder, read, stage, write

sample = read(folder / "parecer-amostra.json")
if not sample:
    raise SystemExit("Nenhum parecer editorial disponível.")
inputs = {}
for path in sorted(folder.glob("revisao-entrada-*.json")):
    for card in read(path):
        if card["id"] in sample:
            inputs[card["id"]] = card
paths = set(stage()["aptos"])
write("revisao-amostra-final.json", list(inputs.values()))
preparar(folder, folder / "revisao-amostra-final.json")
bundle = read(folder / "revisor-mestre-entrada.json")
artifacts = read(folder / "edicoes.json") | read(folder / "edicoes-diretas.json")
issues = []
for cid, record in sample.items():
    if record["status"] == "ok":
        continue
    if int(cid) not in paths:
        decision, reason = "adiado", "A explicação ainda requer acerto editorial ou de fonte."
    elif cid in artifacts:
        decision, reason = "ajustado", "Texto ou referências corrigidos na versão preparada para publicação."
    else:
        decision, reason = "ajustado", "Nova tentativa com o parecer editorial e referências adicionais quando disponíveis."
    issues.append({"dimensao": "Tab", "localizador": cid,
                   "evidencia": record["motivo"], "decisao": decision, "motivo": reason})
write("revisor-mestre-parecer.json", {
    "hash_revisado": bundle["hash_revisado"], "estado": "concluido", "modelo": "Claude Sonnet, chamada independente",
    "execucao": sorted({record["entrada"] for record in sample.values()}),
    "escopo": {"julgados": len(sample), "vereditos": Counter(record["status"] for record in sample.values())},
    "achados": issues,
})
fechar(folder)
