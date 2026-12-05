"""Entrada do revisor calibrado (F-20261115-CLAUDE-02/03): para cada card do plano, o que é mensurável já vem medido
e os casos reais mais parecidos de Davi vêm ao lado, para o revisor comparar antes de julgar.

    /usr/bin/python3 -m nebli.revisor_entrada <corrida>      # grava <corrida>/revisor-entrada.json

Por card: `lint` (lacuna longa, frente longa, ponto e vírgula, 4+ lacunas no índice, inicial como dica, sigla sem nome,
raiz da resposta repetida, negrito ausente/dentro da lacuna/em excesso, verso longo), `figuras` com o número de notas do
plano que usam a mesma imagem (imagem repetida deixa de agregar) e `vizinhos`: os 4 casos mais parecidos de
`config/revisor-casos.json` (reprovados com a frase de Davi e o conserto; elogiados). Nada aqui julga: mede e aproxima.
"""
from __future__ import annotations
import html, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLOZE = re.compile(r"\{\{c(\d+)::(.*?)(?:::(.*?))?\}\}", re.S)
txt = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<img[^>]*>", "", s or "")))).strip()


def lint(frente: str, verso: str = "") -> list[str]:
    out, cz = [], CLOZE.findall(frente)
    vis = txt(CLOZE.sub(lambda m: m.group(2), frente)); fora_html = CLOZE.sub(" ", frente); fora = txt(fora_html)
    mx = max([len(txt(c[1]).split()) for c in cz], default=0)
    if mx > 3: out.append(f"lacuna de {mx} palavras (limite 3)")
    if len(vis.split()) > 30: out.append(f"frente com {len(vis.split())} palavras")
    if ";" in vis: out.append("tem ponto e vírgula")
    idx = Counter(c[0] for c in cz)
    if idx and max(idx.values()) >= 5: out.append(f"{max(idx.values())} lacunas no mesmo índice")
    if any(re.fullmatch(r".{0,3}…", (c[2] or "").strip()) for c in cz): out.append("inicial usada como dica")
    sig = [s for s in set(re.findall(r"\b[A-Z][A-Za-z]*\d*[A-Z0-9]+\b|\b[A-Z]-\d\b", vis))
           if len(s) >= 2 and not re.search(re.escape(s) + r"\s*\(|\(\s*" + re.escape(s) + r"\s*\)", vis)]
    if sig: out.append("sigla sem nome por extenso no card: " + ", ".join(sorted(sig)[:4]))
    for c in cz:
        for w in re.findall(r"[a-záéíóúâêôãõç]{5,}", txt(c[1]).lower()):
            if re.search(r"\b" + re.escape(w[:max(5, len(w) - 2)]), fora.lower()):
                out.append(f'raiz da resposta aparece na frente: "{w}"'); break
    neg = re.findall(r"<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>", fora_html, re.S)
    pal_neg = sum(len(txt(x).split()) for x in neg)
    # 26/11: padrão aprovado por Davi na rodada de 25/11 — resposta em negrito dentro da lacuna, assunto/pista sublinhado fora,
    # negrito fora só no qualificador que discrimina (lint_cards.check_v21_destaques)
    if not neg and not re.search(r"<u\b", fora_html): out.append("nenhum destaque fora da lacuna (sublinhar a pista/assunto)")
    elif pal_neg > 0.4 * max(1, len(fora.split())): out.append(f"negrito em {pal_neg} de {len(fora.split())} palavras da frente")
    if any(not re.search(r"<(b|strong)\b", c[1]) for c in cz): out.append("resposta da lacuna sem negrito")
    pv = len(txt(verso).split())
    if pv > 45: out.append(f"verso com {pv} palavras")
    if pv == 0: out.append("verso vazio")
    return out


def entrada_v22(run, plan):
    """04/12: pacote enxuto do revisor único. Cada autoral vem com os exemplares do banco mais parecidos; as cópias, em uma linha."""
    from nebli import banco_exemplares as exemplares, gates_v22
    ents = plan.get("entries", [])
    aut = [e for e in ents if e.get("origin") == "Autoral"]
    perto = [[dict(x, frente=x["frente"][:220], verso=x["verso"][:120], comentario=x["comentario"][:140]) for x in p]
             for p in exemplares.parecidos([txt(e["fields"].get("Text", "")) for e in aut], 2)]
    uso = {}
    for k, ids in [(e["key"], e.get("itens") or []) for e in ents] + [(f"sh-{n}", v.get("itens") or []) for n, v in (plan.get("compartilhados") or {}).items()]:
        for i in ids:
            uso.setdefault(i, []).append(k)
    lista = json.loads((run / "lista.json").read_text(encoding="utf-8"))
    out = {"como": "config/revisor-v22.md", "cartilha": "flashcards/exemplares/CARTILHA.md", "plan_hash": plan.get("selection_hash"),
           "avisos": gates_v22.avisos(run, plan), "hy_fora": f"{len(gates_v22.hy_fora(run, plan))} linhas em busca/hy-fora.txt (procurar nele o que a aula ensina)",
           "autorais": [{"key": e["key"], "itens": e.get("itens"), "frente_html": e["fields"].get("Text", ""), "verso_html": e["fields"].get("Extra", ""),
                         "lint": lint(e["fields"].get("Text", ""), e["fields"].get("Extra", "")), "exemplares": p} for e, p in zip(aut, perto)],
           "copias": [{"key": e["key"], "origem": e.get("origin"), "itens": e.get("itens"), "frente": txt(CLOZE.sub(lambda m: m.group(2), e["fields"].get("Text", "")))[:220]}
                      for e in ents if e.get("origin") != "Autoral"],
           "itens": [{"id": i["id"], "saber": i.get("saber"), "porque": i.get("porque", ""), "cards": uso.get(i["id"], [])}
                     for i in lista.get("itens", []) if not str(i.get("fora", "")).strip()]}
    (run / "revisor-entrada.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"revisor-entrada.json: {len(aut)} autorais com exemplares, {len(out['copias'])} cópias, {len(out['itens'])} itens")


def main(argv):
    run = Path(argv[0]).resolve()
    plan = json.loads((run / "plan.json").read_text(encoding="utf-8"))
    if int(plan.get("pipeline_versao") or 1) >= 20:  # 16/11: o revisor só entra com planejamento e montagem verdes (etapas 1–4)
        from nebli import gates_v20
        gates_v20.exigir(run, 5, plan, acao="revisão")
    from nebli import gates_v22
    if gates_v22.aplica(run, plan):
        return entrada_v22(run, plan)
    casos = json.loads((ROOT / "config" / "revisor-casos.json").read_text(encoding="utf-8"))
    ents = [e for e in plan.get("entries", []) if (e.get("fields") or {}).get("Text")]
    uso = Counter(s for e in plan.get("entries", []) for s in set(re.findall(r'<img[^>]+src="([^"]+)"', json.dumps(e.get("fields", {})).replace('\\"', '"'))))
    from fastembed import TextEmbedding
    import numpy as np
    emb = TextEmbedding("BAAI/bge-small-en-v1.5")
    E = np.array(list(emb.embed([c["card"] for c in casos]))); E /= np.linalg.norm(E, axis=1, keepdims=True)
    T = np.array(list(emb.embed([txt(e["fields"]["Text"]) for e in ents]))); T /= np.linalg.norm(T, axis=1, keepdims=True)
    S = T @ E.T
    out = []
    for i, e in enumerate(ents):
        f = e["fields"]; verso = f.get("Extra", "")
        figs = [{"arquivo": s, "notas_do_plano_com_esta_figura": uso[s]} for s in re.findall(r'<img[^>]+src="([^"]+)"', f["Text"] + verso)]
        viz = [{k: casos[j][k] for k in ("veredito", "padroes", "card", "davi", "depois")} | {"semelhanca": round(float(S[i][j]), 2)}
               for j in np.argsort(-S[i])[:4]]
        out.append({"key": e["key"], "origem": e.get("origin"), "frente_html": f["Text"], "verso_html": verso,
                    "lint": lint(f["Text"], verso), "figuras": figs, "vizinhos": viz})
    (run / "revisor-entrada.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    from nebli.revisor_mestre import preparar
    try:
        preparar(run)
    except (OSError, ValueError, KeyError) as error:
        print(f"Revisor Mestre indisponível no preparo: {error}", file=sys.stderr)
    rep = [s for s, n in uso.items() if n >= 4]
    print(f"{len(out)} cards; com alerta de lint: {sum(1 for o in out if o['lint'])}; figuras em 4+ notas do plano: {len(rep)}")


if __name__ == "__main__":
    main(sys.argv[1:])
