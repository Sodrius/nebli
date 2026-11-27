"""Isolated first fifty Tab explanations from the 31 October snapshot."""
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from nebli.explicacoes import (STYLE, card_hash, claude, codex_cli, item,
                               problema_estilo, store_path, style_version)

BASE = Path(__file__).resolve().parent
cards = json.loads((BASE / "snapshot/cards.json").read_text())
style = STYLE.read_text()
version = style_version(style)
live = sqlite3.connect(store_path().resolve().as_uri() + "?mode=ro", uri=True)
saved = {cid: (digest, old_style, status, text) for cid, digest, old_style, status, text
         in live.execute("select card_id,hash,estilo,status,texto from explicacoes")}
todo = []
for card in cards:
    if not card.get("deckName", "").startswith("NEBLI"):
        continue
    values = [v["value"] for v in sorted(card["fields"].values(), key=lambda x: x["order"])]
    digest = card_hash(values, card["ord"])
    old = saved.get(card["cardId"])
    if old and old[:2] == (digest, version) and old[2] == "ok" and not problema_estilo(old[3]):
        continue
    todo.append(card)
todo.sort(key=lambda c: c["cardId"])
selected = todo[:50]
print("selected", len(selected), "from", len(todo), "pending", flush=True)
payloads = [item(None, c)[0] for c in selected]
db = sqlite3.connect(BASE / "tabs-agent1.sqlite")
db.execute("create table if not exists explicacoes (card_id integer primary key, note_id integer, hash text, status text, texto text, motivo text, estilo text, modelo text, gerado_em text)")
outputs = []
for start in range(0, 50, 10):
    batch = payloads[start:start + 10]
    try:
        answer, _ = claude(style, batch)
        producer = "claude"
    except Exception as exc:
        print("Claude fallback:", str(exc)[:160], flush=True)
        answer, _ = codex_cli(style, batch)
        producer = "codex"
    for card, prompt in zip(selected[start:start + 10], batch):
        response = answer.get(prompt["id"], {})
        text = response.get("texto")
        issue = problema_estilo(text) if response.get("status") == "ok" else response.get("motivo", "missing answer")
        status = "ok" if not issue else "revisar"
        values = [v["value"] for v in sorted(card["fields"].values(), key=lambda x: x["order"])]
        row = (card["cardId"], card["note"], card_hash(values, card["ord"]), status,
               text if status == "ok" else None, issue or "", version, producer,
               datetime.now(timezone.utc).isoformat())
        db.execute("insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)", row)
        outputs.append(dict(zip(("card_id", "note_id", "hash", "status", "texto", "motivo", "estilo", "modelo", "gerado_em"), row)))
    db.commit()
    (BASE / "tabs-agent1.json").write_text(json.dumps(outputs, ensure_ascii=False, indent=2))
    print("done", len(outputs), "ok", sum(x["status"] == "ok" for x in outputs), flush=True)
