"""busca/cobertura.tsv: para cada autoral, os 3 primeiros AnKing lidos nas consultas dos seus itens (busca/semantica.jsonl) e a lacuna."""
import json, re, sys
sys.path.insert(0, '.')
import spec
top = {}
for l in open('busca/semantica.jsonl'):
    c = json.loads(l)
    top[c['chave']] = [str(t['nid']) for t in c['top'] if t['acervo'] == 'AnKing'][:3]
rows = ["chave\tconceito\tfonte_aula\tveredito\tlidos\tdecora\tdecisao"]
for c in spec.CARDS:
    if c["kind"] != "autoral":
        continue
    lidos = list(dict.fromkeys(n for i in c.get("itens", []) for n in top.get(i, [])))[:6]
    dec = re.findall(r"\{\{c\d+::(.*?)(?:::[^}]*)?\}\}", c["text"]); dec = re.sub(r"<[^>]+>", "", dec[0]) if dec else ""
    rows.append("\t".join([c["key"], c["alvo"], c["evid"], "lacuna", " ".join(lidos), dec,
        "busquei nas 16 seções do tema (busca/secoes), por palavra em AnKing e Referências Externas (busca/anking.txt, busca/ext.txt), "
        "por significado com uma consulta por item (busca/semantica.jsonl) e nas notas NEBLI vivas: " + c.get("lacuna", "")]))
open("busca/cobertura.tsv", "w").write("\n".join(rows) + "\n")
print(len(rows) - 1)
