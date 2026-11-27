"""Gera 50 Tabs isolados, lote 4; não toca na coleção nem no banco compartilhado."""
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from nebli.explicacoes import (
    STYLE, card_hash, claude, codex_cli, drop_empty_link,
    item, problema_estilo, store_path, style_version,
)

RUN = Path(__file__).resolve().parent
cards = json.loads((RUN / "snapshot/cards.json").read_text())
db = sqlite3.connect(store_path().resolve().as_uri() + "?mode=ro", uri=True)
saved = {int(cid): (digest, style, status, text) for cid, digest, style, status, text in
         db.execute("select card_id, hash, estilo, status, texto from explicacoes")}
style = style_version(STYLE.read_text())
pending = []
for card in cards:
    if not card.get("deckName", "").startswith("NEBLI"):
        continue
    fields = [f["value"] for f in sorted(card["fields"].values(), key=lambda f: f["order"])]
    current = card_hash(fields, card["ord"])
    previous = saved.get(card["cardId"])
    if not previous or previous[:2] != (current, style) or previous[2] != "ok" or problema_estilo(previous[3]):
        pending.append(card)
pending.sort(key=lambda card: card["cardId"])
batch = pending[150:200]
assert len(batch) == 50, len(batch)
payload = [item(None, card) for card in batch]
system = STYLE.read_text()
system += "\n\nNão use planos como fonte científica. Explique o alvo oculto específico de cada irmão."
results = {}
for start in range(0, len(payload), 10):
    rows = payload[start:start + 10]
    requested = [row[0] for row in rows]
    failures = []
    for producer in (claude, codex_cli):
        try:
            output, _cost = producer(system, requested)
            break
        except Exception as exc:
            failures.append(f"{producer.__name__}: {exc}")
    else:
        raise RuntimeError("; ".join(failures))
    for (request, digest, nid) in rows:
        answer = output.get(request["id"], {"status": "revisar", "motivo": "sem resposta"})
        answer["texto"] = drop_empty_link(answer.get("texto"))
        problem = problema_estilo(answer["texto"]) if answer.get("status") == "ok" else None
        if problem:
            answer = {"status": "revisar", "motivo": f"estilo: {problem}", "texto": None}
        results[request["id"]] = {"card_id": int(request["id"]), "note_id": nid, "hash": digest,
                                  "estilo": style, "status": answer.get("status", "revisar"),
                                  "texto": answer.get("texto"), "motivo": answer.get("motivo"),
                                  "gerado_em": datetime.now(timezone.utc).isoformat()}
    (RUN / "tabs-agent4.json").write_text(json.dumps(results, ensure_ascii=False, indent=2))
    print(f"{len(results)}/50", flush=True)
print(json.dumps({"total": len(results), "ok": sum(r["status"] == "ok" for r in results.values())}))
