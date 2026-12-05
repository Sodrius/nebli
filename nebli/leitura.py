"""Leitura obrigatória INTEIRA em toda conversa (F-20261112-CLAUDE-03: “TIRA ISSO DE PODER PULAR ESSA LEITURA PQ OUTRA CONVERSA LEU”).

    python3 -m nebli.leitura lista               # os arquivos a ler inteiros nesta conversa (com tamanho)
    python3 -m nebli.leitura registrar <corrida> # depois de ler: grava os hashes em exemplares-lidos.json

Não existe mais leitura por diferença (a v17 comparava com a leitura de outra conversa e deixava pular). Quem escreve os cards lê,
nesta conversa, cada arquivo de `gates_v20.LEITURA` (MEMORY, MODELOS-AUTORAL, GUIA-4, pipeline) inteiro — e escreve os próprios
aprendizados (≥ 2 por arquivo, ≥ 50 caracteres). O gate `exemplares_lidos` reprova aprendizado copiado de outra corrida.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def _arquivos(run=None):
    from nebli import gates_v20, gates_v22
    # v22 (04/12): corrida nova e rodada de comentários nova leem o conjunto curto
    if run is None or gates_v22.aplica(run) or (gates_v20._json(Path(run) / "RODADA.json") or {}).get("banco"):
        return gates_v22.LEITURA
    return gates_v20.LEITURA


def lista(out=sys.stdout):
    from nebli import gates
    total = 0
    for rel in _arquivos():
        n = (RAIZ / rel).stat().st_size
        total += n
        print(f"LER INTEIRO  {n / 1024:6.1f} KB  {rel}", file=out)
    print(f"total {total / 1024:.0f} KB; e as FEEDBACKS novas até {gates.ultimo_feedback()}", file=out)


def registrar(run):
    from nebli import gates
    run = Path(run)
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    p = run / "exemplares-lidos.json"
    d = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    arquivos = _arquivos(run)
    d["leitura_sha256"] = {r: sha(RAIZ / r) for r in arquivos}
    d["guias_sha256"] = {g: sha(RAIZ / "flashcards/projeto" / g) for g in gates.GUIAS}
    d["guia_sha256"] = sha(RAIZ / "flashcards/projeto/GUIA_CARDS.md")
    d["feedbacks_lidos_ate"] = gates.ultimo_feedback()
    d.setdefault("leitura_aprendizados", {})
    d.setdefault("guias_aprendizados", {})
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1))
    from nebli import gates_v22
    if arquivos == gates_v22.LEITURA:
        print("leitura registrada")
        return
    faltam = [r for r in arquivos if len(d["leitura_aprendizados"].get(r, [])) < 2]
    copiados = gates.aprendizados_copiados(run, d["leitura_aprendizados"])
    print("registrado;", "faltam aprendizados em: " + ", ".join(faltam) if faltam else "aprendizados completos")
    for c in copiados:
        print("REPROVA:", c)


if __name__ == "__main__":
    if sys.argv[1:2] == ["lista"]:
        lista()
    elif sys.argv[1:2] == ["registrar"] and len(sys.argv) > 2:
        registrar(sys.argv[2])
    else:
        print(__doc__)
