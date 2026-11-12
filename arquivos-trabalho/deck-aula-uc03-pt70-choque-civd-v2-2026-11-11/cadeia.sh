set -e
cd /Users/davisousa/NEBLI/arquivos-trabalho/deck-aula-uc03-pt70-choque-civd-v2-2026-11-11
export PYTHONPATH=/Users/davisousa/NEBLI
/usr/bin/python3 planejar.py
/usr/bin/python3 build.py >/dev/null 2>&1 || true
/usr/bin/python3 escopo_extra.py
/usr/bin/python3 artefatos_e5.py | tail -1
/usr/bin/python3 build.py 2>&1 | grep -E "ISSUES"
/usr/bin/python3 revisao_e6e7.py | tail -1
/usr/bin/python3 inv_completa.py | tail -1
/usr/bin/python3 - <<'PY'
g=open('REVISAO-AUTORAIS-gerado.md').read(); r=open('REVISAO-AUTORAIS.md').read()
a,sep,b=r.partition("## Revisão final no deck vivo")
open('REVISAO-AUTORAIS.md','w').write(g+("\n"+sep+b if sep else ""))
PY
