"""Cobertura textual da UC07: termo citado no texto das fontes × texto dos cards (curso e reserva/Kenhub/AnKing)."""
import json, re, sys, unicodedata
from pathlib import Path
R = Path(__file__).parent
def norm(t):
    t = unicodedata.normalize("NFD", (t or "").lower())
    return re.sub(r"\s+", " ", "".join(c for c in t if unicodedata.category(c) != "Mn"))
viv = json.load(open(R / "uc07-vivo.json", encoding="utf-8"))
curso = [v for v in viv if v["deck"].startswith("NEBLI::UC07")]
def onde(term):
    n = norm(term)
    hit = [v for v in curso if n in norm(v["texto"])]
    return hit
if __name__ == "__main__":
    termos = json.load(open(sys.argv[1], encoding="utf-8"))
    for aula, lst in termos.items():
        falta = [t for t in lst if not onde(t)]
        print(f"## {aula}: {len(lst)-len(falta)}/{len(lst)} cobertos; faltam: {falta}")
