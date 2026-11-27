"""Coleta serial, invisível e retomável das 35 unidades finais do lote 009."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

BASE = Path.home() / "NEBLI-privado/kenhub/referencia-externa"
CATALOG = BASE / "lote-009/catalogo-descoberto.json"
KENHUB_ROOT = Path.home() / "NEBLI-privado/kenhub"


def run(command: list[str], label: str) -> None:
    for attempt in range(1, 6):
        result = subprocess.run(command)
        if result.returncode == 0:
            return
        print(f"retry {attempt}/5: {label}", flush=True)
    raise SystemExit(f"falhou após 5 tentativas: {label}")


payload = json.loads(CATALOG.read_text())
if len(payload.get("units", [])) != 35:
    raise SystemExit("catálogo final do lote 009 deve conter 35 unidades")
for index, unit in enumerate(payload["units"], 1):
    target = Path(unit["source_dir"])
    relative = target.relative_to(KENHUB_ROOT)
    item_file = target / "itens.json"
    if not item_file.exists():
        print(f"[009 {index:02d}/35] {unit['module']} › {unit['section']} › {unit['title']}", flush=True)
        run([sys.executable, "-m", "nebli.kenhub.coleta", unit["slug"],
             str(relative.parent), relative.name], unit["slug"])
    current = json.loads(item_file.read_text())
    if "texto" not in current or "overview" not in current:
        run([sys.executable, "-m", "nebli.kenhub.coleta_texto", str(relative)], f"texto:{unit['slug']}")
print("LOTE 009 COLETADO", flush=True)
