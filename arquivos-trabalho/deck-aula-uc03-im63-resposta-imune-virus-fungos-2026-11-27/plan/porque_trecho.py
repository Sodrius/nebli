# -*- coding: utf-8 -*-
"""Realinha `porque=` de cada autoral de mecanismo com um trecho literal do proprio card que carrega a ligacao causal
(gate p1, F-20261126). Escolhe no texto do card a oracao com o marcador causal; nao inventa nem reescreve o card."""
import json, pathlib, re, sys
C = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(C.parents[1]))
from nebli import gates_v21 as G
from nebli.lista import TIPOS_COM_PORQUE

plan = json.loads((C / "plan.json").read_text())
d = json.loads((C / "lista.json").read_text())
mec = {i.get("id") for i in d["itens"] if not str(i.get("fora", "")).strip() and i.get("tipo") in TIPOS_COM_PORQUE}
novos, sem = {}, []
for e in plan["entries"]:
    if e.get("origin") != "Autoral" or not (set(e.get("itens") or []) & mec):
        continue
    corpo = G._corpo(e)
    m = G.CAUSAL.search(corpo)
    if not m:
        sem.append(e["key"]); continue
    ini = max(corpo.rfind(",", 0, m.start()), corpo.rfind(":", 0, m.start())) + 1
    palavras = corpo[ini:].split()
    trecho = " ".join(palavras[:14]).strip()
    while trecho and len(trecho.split()) >= 5 and trecho not in corpo:
        trecho = " ".join(trecho.split()[:-1])
    if len(trecho.split()) >= 5 and G.CAUSAL.search(trecho):
        novos[e["key"]] = trecho
    else:
        sem.append(e["key"])

for f in sorted((C / "plan").glob("s*.py")):
    s = orig = f.read_text()
    for k, v in novos.items():
        m = re.search(r'dict\(key="%s".*?porque="((?:[^"\\]|\\.)*)"' % re.escape(k), s, re.S)
        if m:
            s = s[:m.start(1)] + v.replace('"', "'") + s[m.end(1):]
    if s != orig:
        f.write_text(s)
print("realinhados:", len(novos), "| sem marcador causal no card:", sem)
