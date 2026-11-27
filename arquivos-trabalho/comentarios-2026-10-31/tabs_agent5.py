"""Prepare only batch five of fifty Tab explanations from the read-only snapshot."""
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from nebli.explicacoes import (
    STYLE, card_hash, claude, codex_cli, item, problema_estilo,
    store_path, style_version,
)

RUN = Path(__file__).resolve().parent
cards = json.loads((RUN / "snapshot/cards.json").read_text())
db = sqlite3.connect(store_path().resolve().as_uri() + "?mode=ro", uri=True)
saved = {r[0]: r[1:] for r in db.execute(
    "select card_id, hash, estilo, status, texto from explicacoes")}
db.close()
system = STYLE.read_text()
version = style_version(system)
missing, stale = [], []
for card in cards:
    if not card.get("deckName", "").startswith("NEBLI"):
        continue
    ordered = [f["value"] for f in sorted(card["fields"].values(), key=lambda f: f["order"])]
    current = card_hash(ordered, card["ord"])
    old = saved.get(card["cardId"])
    if old is None or not old[3]:
        missing.append(card)
    elif old[:2] != (current, version) or old[2] != "ok" or problema_estilo(old[3]):
        stale.append(card)
pending = sorted(missing + stale, key=lambda c: c["cardId"])
batch = pending[200:250]
if len(batch) != 50:
    raise SystemExit(f"Expected 50 cards, found {len(batch)}")
payloads = [item(None, card) for card in batch]
result = {}
for start in range(0, len(payloads), 10):
    part = payloads[start:start + 10]
    errors = []
    for generator in (claude, codex_cli):
        try:
            generated, _ = generator(system, [p for p, _, _ in part])
            break
        except Exception as exc:
            errors.append(f"{generator.__name__}: {exc}")
    else:
        raise RuntimeError("; ".join(errors))
    for payload, digest, note_id in part:
        answer = generated.get(payload["id"], {})
        content = answer.get("texto") or ""
        status = answer.get("status", "revisar")
        if status == "ok" and problema_estilo(content):
            status = "revisar"
        result[payload["id"]] = {
            "card_id": int(payload["id"]), "note_id": note_id, "hash": digest,
            "style": version, "status": status, "text": content,
            "reason": answer.get("motivo", ""),
            "generated_at": datetime.now(timezone.utc).isoformat(),
        }
    print(f"batch 5: {len(result)}/50", flush=True)
(RUN / "tabs-agent5.json").write_text(json.dumps(result, ensure_ascii=False, indent=2))
print(json.dumps({"count": len(result), "ok": sum(v["status"] == "ok" for v in result.values())}))
