"""Coleta serial e retomável dos lotes 005–009, sem abrir interface gráfica."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

BASE = Path.home() / "NEBLI-privado/kenhub/referencia-externa"


def run_with_retry(command: list[str], label: str) -> None:
    for attempt in range(1, 6):
        result = subprocess.run(command)
        if result.returncode == 0:
            return
        print(f"retry {attempt}/5: {label}", flush=True)
    raise SystemExit(f"falhou após 5 tentativas: {label}")


for batch_number in range(5, 10):
    catalog = BASE / f"lote-{batch_number:03d}" / "catalogo-descoberto.json"
    payload = json.loads(catalog.read_text())
    for index, unit in enumerate(payload["units"], 1):
        target = Path(unit["source_dir"])
        relative = target.relative_to(Path.home() / "NEBLI-privado/kenhub")
        item_file = target / "itens.json"
        if not item_file.exists():
            print(f"[{batch_number:03d} {index:02d}/{len(payload['units'])}] {unit['module']} › {unit['section']} › {unit['title']}", flush=True)
            run_with_retry([sys.executable, "-m", "nebli.kenhub.coleta", unit["slug"], str(relative.parent), relative.name], unit["slug"])
        current = json.loads(item_file.read_text())
        if "texto" not in current or "overview" not in current:
            run_with_retry([sys.executable, "-m", "nebli.kenhub.coleta_texto", str(relative)], f"texto:{unit['slug']}")
    print(f"LOTE {batch_number:03d} COLETADO", flush=True)
