set -e
cd /Users/davisousa/NEBLI/arquivos-trabalho/deck-aula-uc08-fi12-figado-pancreas-2026-11-12
export PYTHONPATH=/Users/davisousa/NEBLI
/usr/bin/python3 planejar.py
/usr/bin/python3 build.py >/dev/null 2>&1 || true
/usr/bin/python3 escopo_extra.py
/usr/bin/python3 artefatos_e5.py | tail -1
/usr/bin/python3 build.py 2>&1 | grep -E "ISSUES|notas"
/usr/bin/python3 inv_completa.py | tail -1
/usr/bin/python3 fontes_extra.py
/usr/bin/python3 - <<'PY'
import pathlib
g=pathlib.Path('REVISAO-AUTORAIS-gerado.md').read_text(); p=pathlib.Path('REVISAO-AUTORAIS.md')
r=p.read_text() if p.exists() else ""
a,sep,b=r.partition("## Revisão final no deck vivo")
p.write_text(g+("\n"+sep+b if sep else ""))
PY
PYTHONPATH=/Users/davisousa/NEBLI /usr/bin/python3 revisao_e6e7.py | tail -1
