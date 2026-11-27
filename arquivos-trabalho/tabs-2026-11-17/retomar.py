"""Retoma as correções de hoje e depois a fila geral, sem sobrepor geradores."""
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STAMP = datetime.now().strftime("%Y%m%d-%H%M%S")
QUERIES = [
    ("comentarios", (ROOT / "arquivos-trabalho/comentarios-2026-11-17/tabs-pendentes-query.txt").read_text().strip()),
    ("geral", "deck:NEBLI*"
     " -tag:NEBLI::2026-uc02-bioquimica-01-via-pentoses-radicais"
     " -tag:NEBLI::2026-uc02-bioquimica-02-metabolismo-lipidios"
     " -tag:NEBLI::2026-uc02-bioquimica-03-funcoes-depuracao"
     " -tag:NEBLI::2026-uc02-histologia-01-tecidos-epiteliais"),
]
for name, query in QUERIES:
    log = Path(__file__).parent / f"retomada-{STAMP}-{name}.log"
    print(f"Iniciando {name}: {log}", flush=True)
    with log.open("w") as output:
        done = subprocess.run(
            [sys.executable, "-u", "-m", "nebli.explicacoes", "gerar", query,
             "--pendentes", "--backend", "codex", "--lote", "50", "--workers", "8"],
            cwd=ROOT, stdout=output, stderr=subprocess.STDOUT)
    text = log.read_text()
    if done.returncode or "usage limit" in text or "8 lotes seguidos falharam" in text:
        raise SystemExit(f"Execução interrompida; resultados salvos preservados. Conferir {log}")
    print(f"Passagem {name} terminou; conferir saldo após a fila geral.", flush=True)
