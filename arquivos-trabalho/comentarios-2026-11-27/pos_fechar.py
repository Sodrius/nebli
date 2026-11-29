"""Depois de fechar_rodada.py: pendência da nota retirada, pista do parecer na forma visível (texto() separa pontuação de tags),
trecho de negrito normalizado, hash do parecer na versão final, e o comentário de Davi que chegou no fim (tamanho/zoom)."""
import json, re, sys
from pathlib import Path
P = Path(__file__).resolve().parent; sys.path.insert(0, str(P.parents[1]))
from nebli.decks import Anki
from nebli.revisao_feedback import texto, hash_campos
A = Anki(); r = json.loads((P / "RODADA.json").read_text()); F = json.loads((P / "familias.json").read_text())
EDICAO_DAVI = {1794491889244}   # 28/11: Davi pôs {{c2::compensated}} depois da correção; não é reescrita do executor
for it in r["itens"]:
    nid = int(it["nid"])
    if nid in EDICAO_DAVI:
        it["reescrito"] = False; it["edicao_davi_depois"] = True
    if nid == 1795655512361:
        it["corrigido"] = "pendente: nota retirada em 26/11 (sem figura própria); o card vivo 1794421452184 tem o corte horizontal do Kenhub"
        continue
    pr = it.get("revisao_feedback")
    if not pr: continue
    f = A("notesInfo", notes=[nid])[0]["fields"]
    vis = texto(re.sub(r"\{\{c\d+::.*?\}\}", "", f["Text"]["value"], flags=re.S))
    for l in pr["lacunas"]:
        if l["pista"] not in vis:
            m = re.search(r"\s*".join(re.escape(ch) for ch in l["pista"].replace(" ", "")), vis)
            if m: l["pista"] = m.group(0).strip()
    for campo in ("Text", "Extra"):
        bs = re.findall(r"<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>", f.get(campo, {}).get("value", ""), re.I | re.S)
        ev = pr.get("destaques", {}).get(campo, [])
        if len(bs) == len(ev):
            for x, e in zip(bs, ev): e["trecho"] = texto(x)
    pr["sha256"] = hash_campos({k: f[k]["value"] for k in ("Text", "Extra") if k in f})
if not any(int(i["nid"]) == 1794688530885 for i in r["itens"]):
    n = A("notesInfo", notes=[1794688530885])[0]; fam = F["tamanho-imagem"]
    r["itens"].append({"nid": 1794688530885, "tipos": ["comentario"], "chegou_durante_a_rodada": True,
        "fala": "imagens várias ficaram com tamanho em desacordo / lembra que uso 60% de aumenot",
        "antes_campos": {k: v["value"] for k, v in n["fields"].items()}, "aula": "2026-uc08-anatomia-13-cavidade-abdominal-peritonio",
        "familia": "tamanho-imagem", "causa": fam["causa"], "prevencao": fam["prevencao"], "criterio_lateral": fam["criterio_lateral"],
        "modelo": fam["modelo"], "similares": {"busca": "todas as figuras khazul recortadas nesta rodada", "nids": [1794688530885], "corrigidos": []},
        "corrigido": "pendente: perguntar a Davi se o zoom do Anki é 60% ou 160% antes de recalibrar o CSS do Kenhub (o lote desta rodada supôs 160%)"})
    F["tamanho-imagem"]["nids"].append(1794688530885)
    (P / "familias.json").write_text(json.dumps(F, ensure_ascii=False, indent=1))
    with open(P.parents[1] / "flashcards/projeto/MODELOS-AUTORAL.md", "a") as fh:
        fh.write("Mesma família tamanho-imagem, chegou no fim da rodada (comentarios-2026-11-27): 1794688530885 — “imagens várias ficaram com tamanho em desacordo / lembra que uso 60% de aumento”\n")
(P / "RODADA.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))
print("ok")
