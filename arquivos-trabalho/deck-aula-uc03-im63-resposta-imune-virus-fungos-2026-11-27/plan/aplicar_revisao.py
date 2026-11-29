# -*- coding: utf-8 -*-
"""Aplica aos modulos do plano as frentes e versos que o revisor unico entregou prontos (revisao.json).
Uso: aplicar_revisao.py <chave> [<chave> ...]  |  --todos-autorais
So mexe em `text=` e `extra=` do card; a figura que ja estava no verso e mantida (a troca do revisor e de texto).
As chaves que o revisor mandou suspender, retirar, ou que pedem figura nova, ficam de fora e sao resolvidas a mao."""
import json, pathlib, re, sys

C = pathlib.Path(__file__).parent.parent
rev = json.loads((C / (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith(".json") else "revisao.json")).read_text())
prop = {}
for c in rev["cards"]:
    if c.get("veredito") != "corrigir":
        continue
    f, v = (c.get("frente") or "").strip(), (c.get("verso") or "").strip()
    if f.startswith("SUSPENDER") or f.startswith("(retirar") or v.startswith("Verso proposto"):
        continue
    v = re.sub(r"(<br>)+$", "", v)
    v = re.sub(r"<br>\((trocar|usar) [^)]*\)$", "", v).strip()
    prop[c["key"]] = {"text": f, "extra": v}

alvos = [a for a in sys.argv[1:] if not a.endswith(".json")]
if alvos == ["--todos-autorais"]:
    plan = json.loads((C / "plan.json").read_text())
    aut = {e["key"] for e in plan["entries"] if e.get("origin") == "Autoral"}
    alvos = [k for k in prop if k in aut]

ASPAS = re.compile(r"\n  extra=('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"),")
feitas = []
for mod in sorted((C / "plan").glob("s*.py")):
    src = txt = mod.read_text()
    for k in alvos:
        if k not in prop or f'key="{k}"' not in txt:
            continue
        novo = prop[k]
        blocos = re.split(r'(?= dict\(key=")', txt)
        for i, b in enumerate(blocos):
            if not b.startswith(f' dict(key="{k}"'):
                continue
            b2 = b
            if novo["text"]:
                b2 = re.sub(r'\n  text="(?:[^"\\]|\\.)*",', "\n  text=" + json.dumps(novo["text"], ensure_ascii=False) + ",", b2, count=1)
            if novo["extra"]:
                velho = ASPAS.search(b2)
                if velho:
                    img = re.search(r"<img [^>]*>", velho.group(1))  # a figura do card fica
                    texto = novo["extra"]
                    if img and "<img" not in texto:
                        texto += "<br><br>" + img.group(0)
                    b2 = b2[:velho.start(1)] + json.dumps(texto, ensure_ascii=False) + b2[velho.end(1):]
            m = re.search(r'porque="((?:[^"\\]|\\.)*)"', b2)
            if m and novo["text"]:
                pq = m.group(1)
                limpo = re.sub(r"<[^>]+>", "", re.sub(r"\{\{c\d+::(.*?)(?:::[^}]*)?\}\}", r"\1", novo["text"])).replace("&nbsp;", " ")
                if pq not in limpo:  # trecho velho saiu da frente: usar a oracao com o marcador causal
                    cand = max(re.split(r",|:|\bso\b|\bbecause\b|\bwhereas\b", limpo), key=len)
                    for marca in (" so ", " because ", " whereas ", " after ", " when "):
                        if marca in limpo:
                            cand = limpo[limpo.index(marca):].strip()
                            break
                    b2 = b2.replace(f'porque="{pq}"', "porque=" + json.dumps(cand.strip(), ensure_ascii=False))
            blocos[i] = b2
        txt = "".join(blocos)
        feitas.append(k)
    if txt != src:
        mod.write_text(txt)
print("aplicadas:", len(set(feitas)))
print("fora (a mao):", sorted(set(alvos) - set(feitas)))
