"""Busca local: python3 busca.py "rótulo=termo1|termo2&termo3" ...  (| = ou; & = e). Procura no AnKing neuro e nas referências (PT)."""
import json, re, sys, html, unicodedata
from pathlib import Path
R = Path(__file__).parent
def norm(t):
    t = unicodedata.normalize("NFD", html.unescape(re.sub(r"<[^>]+>", " ", t or "")).lower())
    return re.sub(r"\s+", " ", "".join(c for c in t if unicodedata.category(c) != "Mn"))
AK = json.load(open(R / "anking-neuro.json")); RF = json.load(open(R / "referencias.json"))
EXTRA = json.load(open(R / "anking-extra.json")) if (R / "anking-extra.json").exists() else []
pools = [("AK", AK + EXTRA), ("RF", [r for r in RF if "Kenhub" in r["deck"] or "Machado" in r["deck"] or "Reserva" in r["deck"]])]
for o in AK + EXTRA + RF: o["_n"] = norm(o["texto"])
mx = 8
for arg in sys.argv[1:]:
    if arg.startswith("--max="): mx = int(arg[6:]); continue
    lab, q = arg.split("=", 1)
    alts = [[norm(t) for t in a.split("&")] for a in q.split("|")]
    print(f"### {lab}")
    for pn, pool in pools:
        hits = [o for o in pool if any(all(t in o["_n"] for t in a) for a in alts)]
        hits.sort(key=lambda o: len(o["texto"]))
        for o in hits[:mx]:
            txt = re.sub(r"\| (Extra|Back|Lecture Notes|Additional Resources|First Aid|Missed Questions)[^|]*", "", o["texto"])
            dk = o.get("deck", "").split("::")[-1][:25]
            print(f"  {pn} {o['nid']} [{dk}] {norm(txt)[:230]}")
        if len(hits) > mx: print(f"  {pn} ... +{len(hits)-mx}")
