"""Confere a escrita na base usada pelo complemento e sorteia exemplos reais."""
from collections import Counter
from contextlib import closing
import json
from pathlib import Path
import random
import sqlite3
from statistics import mean

from nebli import explicacoes as exp
from publicar import folder, queue, ready_path, read, write

journal = read(folder / "publicados.json")
installed = {cid for commit in journal for cid in commit["publicados"]}
old = installed.intersection(queue["antigos"] + queue["antigos_reserva"])
missing = installed.intersection(queue["faltantes"])
coverage = read(folder / "cobertura.json")
inventory = read(folder / "inventario.json")
details = inventory["cards"] | read(folder / "cobertura-inicial.json").get("cards", {})
latest = {}
for round_ in journal:
    latest.update(round_["pendentes"])
latest = {key: val for key, val in latest.items() if int(key) not in installed}
reviewed = read(folder / "parecer-amostra.json")
with closing(sqlite3.connect(exp.store_path().as_uri() + "?mode=ro", uri=True)) as live, \
        closing(sqlite3.connect(ready_path.as_uri() + "?mode=ro", uri=True)) as stage:
    stored = {}
    links = {}
    figs = set()
    mismatches = []
    for cid in sorted(installed):
        saved = live.execute("select hash,estilo,texto,status from explicacoes where card_id=?", (cid,)).fetchone()
        expected = stage.execute("select hash,estilo,texto,status from explicacoes where card_id=?", (cid,)).fetchone()
        if not saved or saved != expected or saved[3] != "ok":
            mismatches.append(cid)
            continue
        stored[cid] = saved[2]
        links[cid] = exp.ler_fontes(live, cid, saved[2])
        if live.execute("select 1 from explicacao_imagens where card_id=? and hash=? limit 1",
                        (cid, saved[0])).fetchone():
            figs.add(cid)

stats = {
    "publicados": len(installed), "faltantes_publicados": len(missing),
    "antigos_substituidos": len(old), "antigos_por_prova": Counter(
        "P4" if "::P4::" in details.get(str(cid), {}).get("deck", "") else "P3" for cid in old),
    "confirmados_na_base": len(stored), "divergencias": mismatches, "com_figura": len(figs),
    "com_fontes": sum(bool(notes) for notes in links.values()),
    "pares_na_amostra_consultiva": len(reviewed),
    "pares_publicados_na_amostra_consultiva": sum(str(cid) in reviewed for cid in stored),
    "media_blocos": round(mean(len(text.split("\n\n")) for text in stored.values()), 2) if stored else None,
    "total_vivo_auditado": coverage["total"], "irmaos_sem_cloze": len(coverage["irmaos_sem_cloze"]),
    "pendencias_auditadas": len(coverage["faltantes"]), "motivos_pendencias": coverage["motivos"],
    "pendencias_publicacao": latest,
}
write("resultado.json", stats)

rng = random.Random(20261121)
selected = rng.sample(sorted(old.intersection(stored)), min(2, len(old.intersection(stored))))
selected += rng.sample(sorted(missing.intersection(stored)), min(2, len(missing.intersection(stored))))
examples = ["# Exemplos de Tabs publicados em 21/11", ""]
for cid in selected:
    detail = details.get(str(cid), {})
    deck = detail.get("deck", "NEBLI").rsplit("::", 1)[-1]
    target = detail.get("alvo") or "resposta da frente"
    examples.extend([f"## {deck} · {target}", "", f"Card `{cid}`", "", stored[cid], "",
                     " · ".join(f"[{title}]({url})" for title, url in links[cid]), ""])
(folder / "EXEMPLOS.md").write_text("\n".join(examples))
print(json.dumps(stats, ensure_ascii=False, indent=2))
