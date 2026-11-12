"""Limpeza reversível das corridas substituídas (reforma v20, F-20261112-CLAUDE-03).

    python3 -m nebli.limpeza planejar     # lista as corridas substituídas por versão mais nova da mesma aula e as referências vivas
    python3 -m nebli.limpeza aplicar      # compacta cada uma em arquivo/corridas/<nome>.tar.gz (manifesto + sha256), confere e só então remove
    python3 -m nebli.limpeza restaurar    # devolve todas (ou: restaurar <nome>)

Nunca entra: a corrida mais nova de cada aula, corrida citada por código/JSON vivo fora dela, corrida reivindicada no ESTADO-ATUAL
como “em andamento”. Roda com prioridade baixa (nice) para não pesar no Anki.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tarfile
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
TRAB = RAIZ / "arquivos-trabalho"
DEST = RAIZ / "arquivo" / "corridas"
REGISTRO = DEST / "REGISTRO.json"
PAT = re.compile(r"^deck-aula-(uc\d\d)-([a-z]+\d+)-(.*?)-(v(\d+)-)?(\d{4}-\d{2}-\d{2})$")


def candidatas():
    grupos = defaultdict(list)
    for d in TRAB.iterdir():
        m = PAT.match(d.name)
        if m and d.is_dir():
            uc, code, _, _, v, data = m.groups()
            grupos[(uc, code)].append((int(v) if v else 1, data, d.name))
    out = []
    for lst in grupos.values():
        lst.sort()
        out += [(x[2], lst[-1][2]) for x in lst[:-1]]
    return sorted(out)


def referencias(nomes):
    """Arquivos .py/.json/.sh/.tsv fora das próprias candidatas que citam o nome (leitura leve, sem imagens/PDF)."""
    alvo = set(nomes)
    refs = defaultdict(list)
    for base in (RAIZ / "nebli", RAIZ / "config", RAIZ / "flashcards", TRAB):
        for p in base.rglob("*"):
            if p.suffix not in (".py", ".json", ".sh", ".tsv") or not p.is_file():
                continue
            rel = p.relative_to(RAIZ).parts
            if len(rel) > 1 and rel[0] == "arquivos-trabalho" and rel[1] in alvo:
                continue
            try:
                if p.stat().st_size > 5_000_000:
                    continue
                txt = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for n in alvo:
                if n in txt:
                    refs[n].append(str(p.relative_to(RAIZ)))
    estado = (RAIZ / "ESTADO-ATUAL.md").read_text(encoding="utf-8")
    for n in alvo:
        for linha in estado.splitlines():
            if n in linha and re.search(r"EM ANDAMENTO|REIVINDICADA|em curso", linha) and not re.search(r"ENTREGUE|FECHADA|INSTALADA E FECHADA", linha):
                refs[n].append("ESTADO-ATUAL (em andamento)")
    return refs


def _sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def aplicar(nomes):
    DEST.mkdir(parents=True, exist_ok=True)
    reg = json.loads(REGISTRO.read_text()) if REGISTRO.exists() else {}
    for n in nomes:
        src = TRAB / n
        if not src.is_dir() or n in reg:
            continue
        arquivos = [p for p in src.rglob("*") if p.is_file()]
        manifesto = {str(p.relative_to(TRAB)): [p.stat().st_size, _sha(p)] for p in arquivos}
        tgz = DEST / f"{n}.tar.gz"
        with tarfile.open(tgz, "w:gz") as t:
            t.add(src, arcname=n)
        with tarfile.open(tgz, "r:gz") as t:
            nomes_tar = {m.name for m in t.getmembers() if m.isfile()}
        if nomes_tar != set(manifesto):
            tgz.unlink()
            print(f"FALHOU (pacote incompleto, original mantido): {n}")
            continue
        (DEST / f"{n}.manifesto.json").write_text(json.dumps(manifesto, ensure_ascii=False, indent=0))
        reg[n] = {"pacote": tgz.name, "sha256": _sha(tgz), "arquivos": len(manifesto)}
        REGISTRO.write_text(json.dumps(reg, ensure_ascii=False, indent=1))
        subprocess.run(["rm", "-rf", str(src)], check=True)
        print(f"compactada: {n} ({len(manifesto)} arquivos)")


def restaurar(nomes=None):
    reg = json.loads(REGISTRO.read_text()) if REGISTRO.exists() else {}
    for n in (nomes or list(reg)):
        info = reg.get(n)
        if not info or (TRAB / n).exists():
            continue
        tgz = DEST / info["pacote"]
        if _sha(tgz) != info["sha256"]:
            print(f"pacote alterado, não restaurado: {n}")
            continue
        with tarfile.open(tgz, "r:gz") as t:
            t.extractall(TRAB, filter="data") if sys.version_info >= (3, 12) else t.extractall(TRAB)
        print(f"restaurada: {n}")


def main(argv):
    if not argv or argv[0] not in ("planejar", "aplicar", "restaurar"):
        print(__doc__)
        return
    if argv[0] == "restaurar":
        restaurar(argv[1:] or None)
        return
    cands = candidatas()
    refs = referencias([n for n, _ in cands])
    livres = [n for n, _ in cands if n not in refs]
    for n, novo in cands:
        print(("LIVRE " if n in livres else "FICA  ") + f"{n}  →  {novo}" + (f"   [{'; '.join(refs[n][:2])}]" if n in refs else ""))
    print(f"{len(livres)} livres de {len(cands)}")
    if argv[0] == "aplicar":
        try:
            os.nice(19)
        except OSError:
            pass
        aplicar(livres)


if __name__ == "__main__":
    main(sys.argv[1:])
