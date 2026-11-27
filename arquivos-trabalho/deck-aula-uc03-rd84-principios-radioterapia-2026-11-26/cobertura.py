# busca/cobertura.tsv: por autoral, os 3 primeiros AnKing lidos na consulta do 1º item do card (busca semântica por item) e o motivo da lacuna.
import ast, json, re
from pathlib import Path
RUN = Path(__file__).parent
SEM = RUN / "busca" / "semantica.jsonl"
if not SEM.exists() or sum(1 for _ in SEM.open()) < 100:
    SEM = RUN / "busca-pre-recongelar" / "semantica.jsonl"  # mesma consulta, rodada antes do recongelamento (lida na triagem)
sem = {json.loads(l)["chave"]: json.loads(l) for l in SEM.open()}
src = (RUN / "spec.py").read_text()
rows = ["chave\tconceito\tfonte_aula\tveredito\tlidos\tdecora\tdecisao"]
for node in ast.walk(ast.parse(src)):
    if isinstance(node, ast.Call) and getattr(node.func, "id", "") == "au":
        key, text, alvo, slide = node.args[0].value, node.args[1].value, node.args[4].value, node.args[5].value
        kw = {k.arg: k.value for k in node.keywords}
        itens = ast.literal_eval(kw["itens"]) if "itens" in kw else []
        lac = kw["lacuna"] if "lacuna" in kw else None
        L_ = re.search(r'^L_ = "(.*)"$', src, re.M).group(1)
        lacuna = (L_ + lac.right.value) if isinstance(lac, ast.BinOp) else (lac.value if lac is not None else "")
        lidos = []
        for it in itens:
            for t in (sem.get(it) or {}).get("top", []):
                if t["acervo"] == "AnKing" and str(t["nid"]) not in lidos:
                    lidos.append(str(t["nid"]))
            if len(lidos) >= 3:
                break
        dec = re.findall(r"\{\{c\d+::(.*?)\}\}", text)
        dec = re.sub(r"<[^>]+>", "", dec[0]).split("::")[0] if dec else ""
        rows.append("\t".join([key, alvo, f"Slide {slide}", "lacuna", " ".join(lidos[:3]), dec,
                    "busquei por item (busca/semantica.jsonl), nas 6 seções do tema (busca/secoes) e por palavra em AnKing e Referências Externas (busca/anking.txt, busca/ext.txt): " + lacuna]))
(RUN / "busca" / "cobertura.tsv").write_text("\n".join(rows) + "\n")
print(len(rows) - 1, "autorais;", sum(1 for r in rows[1:] if len(r.split("\t")[4].split()) < 3), "com menos de 3 lidos")
