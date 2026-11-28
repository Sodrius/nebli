"""Aceita as correções do revisor independente (revisao-parecer.json, reprovas), com ajustes do principal; roda depois de ajustes.py."""
import json, re
from pathlib import Path
A = Path(__file__).resolve().parent
T = json.loads((A/"texto.json").read_text()); N = {n["chave"]: n for n in json.loads((A/"novas.json").read_text())}
P = json.loads((A/"revisao-parecer.json").read_text())
aceitos = []
for k, v in P.items():
    if v.get("veredito") != "reprova": continue
    c = v.get("correcao") or {}
    alvo = T[k]["fields"] if k in T else N[k]
    for campo in ("Text", "Extra"):
        if c.get(campo):
            alvo[campo] = c[campo]
    aceitos.append(k)
# ajustes do principal
T["1792347669041"]["fields"]["Text"] = 'O núcleo {{c2::<b>lentiforme</b>}} <u>reúne</u> o {{c1::<b>putâmen</b>}} e o globo {{c1::<b>pálido</b>}}'
t = N["an14-ordem-ganglios"]["Text"]
t = t.replace("3. {{c1::<b>mesentérico superior</b>}}", "3. {{c2::<b>mesentérico superior</b>}}").replace("4. {{c1::<b>mesentérico inferior</b>}}", "4. {{c2::<b>mesentérico inferior</b>}}")
N["an14-ordem-ganglios"]["Text"] = t
(A/"texto.json").write_text(json.dumps(T, ensure_ascii=False, indent=1))
(A/"novas.json").write_text(json.dumps(list(N.values()), ensure_ascii=False, indent=1))
(A/"revisao-entrada-2.json").write_text(json.dumps([dict(id=k, depois={"Text": (T[k]["fields"] if k in T else N[k])["Text"],
    "Extra": (T[k]["fields"].get("Extra") if k in T else N[k]["Extra"]) or ""}) for k in aceitos], ensure_ascii=False, indent=1))
print(len(aceitos))
T = json.loads((A/"texto.json").read_text())
T["1794420135379"]["fields"]["Extra"] = 'p21 blocks the cyclin–CDK complexes that push the cell into S phase<br><br><img src="coment2511-checkpoints.png" style="width:100%;max-width:850px;height:auto">'
T["1794506375794"]["fields"]["Extra"] = 'CTLA-4 binds B7 more strongly than CD28 does, so priming fails'
(A/"texto.json").write_text(json.dumps(T, ensure_ascii=False, indent=1))
