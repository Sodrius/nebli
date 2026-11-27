"""Busca do AnKing e de TODOS os acervos externos por significado + palavra (fusão RRF) e leitura de seções de recurso (F-20261015-CLAUDE-06).

Rotas de busca obrigatórias antes de qualquer autoral (MEMORY §5, gate `cobertura_anking`):
  (a) palavra: termos e sinônimos (pontuação BM25 local sobre o mesmo texto do índice);
  (b) seção de recurso: tags #FirstAid/#Pathoma/#B&B/#Sketchy*/#NinjaNerd… do tema, lidas inteiras;
  (c) significado (inclui os cards NEBLI já instalados de outras aulas, acervo “NEBLI-vivo”): embeddings locais (fastembed, BAAI/bge-small-en-v1.5; nada sai do Mac).
(a) e (c) são fundidas por Reciprocal Rank Fusion, como no anki-semantic-search.

    /usr/bin/python3 -m nebli.semantica indexar                       # uma vez (e quando o AnKing atualizar)
    /usr/bin/python3 -m nebli.semantica buscar <corrida> "chave=frase em inglês" ["chave=..." ...] [--k 12]
    /usr/bin/python3 -m nebli.semantica sugerir <corrida>             # seções onde caiu o ranking AnKing da aula (gate s1)
    /usr/bin/python3 -m nebli.semantica secoes <corrida> "termo da tag" [...]   # lista seções e grava as notas de cada uma

Saídas na corrida (evidência lida pelo gate): busca/semantica.jsonl (uma linha por consulta) e busca/secoes/<tag>.txt +
busca/secoes.jsonl. O índice fica em .cache/indice-anking/ (fora do git).
"""
from __future__ import annotations

import html
import json
import math
import re
import sys
import urllib.request
from collections import Counter
from pathlib import Path
from nebli.acervos import catalogar, validar_indice, salvar_catalogo, registrar, digest

ROOT = Path(__file__).resolve().parents[1]
IDX = ROOT / ".cache" / "indice-anking"
MODEL = "BAAI/bge-small-en-v1.5"  # base levava ~45 min para 45 mil notas no M5; small ~12 min
DECK = '"deck:Referências::Anking Step Deck*"'
# F-20261015-CLAUDE-06: "SEMPRE BUSCA EM TODOS ESSES DECKS DE REF EXTERNA - GATE HARD". Toda consulta roda em cada acervo.
ACERVOS = {
    "AnKing": DECK,
    "AnKing-MCAT": '"deck:Referências::Referências Externas::AnKing-MCAT*"',
    "Histology": '"deck:Referências::Referências Externas::Histology"',
    "LLU Histology": '"deck:Referências::Referências Externas::LLU Histology"',
    "BlueLink": '"deck:Referências::Referências Externas::University of Michigan - BlueLink Atlas*"',
    "AnatoKing": '"deck:Referências::Referências Externas::AnatoKing*"',
    "Dope Anatomy": '"deck:Referências::Referências Externas::Dope Anatomy*"',
    "Ankisthesia": '"deck:Referências::Referências Externas::Ankisthesia*"',
    "Dorian 100": '"deck:Referências::Referências Externas::100 Concepts (Dorian)*"',
    "Lab Values": '"deck:Referências::Referências Externas::USMLE Lab Values*"',
}
# 27/11 (Davi): “busca muito completa […] prioridade sempre para os de referência”. Antes 12 AnKing e 4 por acervo externo.
K_ANKING = 30
K_EXTERNO = 10  # melhores de cada acervo externo, além dos k do AnKing
RECURSOS = ("#FirstAid", "#Pathoma", "#B&B", "#SketchyMicro", "#SketchyPath", "#SketchyPharm", "#SketchyBiochem",
            "#SketchyPhysiology", "#NinjaNerd", "#DirtyMedicine", "#Costanzo", "#Bootcamp", "#Physeo", "#Pixorize", "#OME", "#AMBOSS")


def call(a, **p):
    r = json.load(urllib.request.urlopen(urllib.request.Request(
        "http://127.0.0.1:8765", json.dumps({"action": a, "version": 6, "params": p}).encode()), timeout=300))
    if r["error"]:
        raise RuntimeError(r["error"])
    return r["result"]


def clean(s):
    s = re.sub(r"\{\{c\d+::(.*?)(::[^}]*)?\}\}", r"\1", s or "")
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def texto(fields):
    for k in ("Text", "Front", "Header"):
        if k in fields and fields[k]["value"].strip():
            frente = clean(fields[k]["value"])
            break
    else:
        frente = clean(next(iter(fields.values()))["value"])
    extra = clean(fields.get("Extra", {}).get("value", "") or fields.get("Back", {}).get("value", ""))[:300]
    return frente, extra


def tokens(s):
    return re.findall(r"[a-z0-9α-ω]+", s.lower())


def indexar():
    from fastembed import TextEmbedding
    import numpy as np
    IDX.mkdir(parents=True, exist_ok=True)
    catalog = catalogar(call)
    meta = []
    for corpus in catalog["corpora"]:
      acervo, q = corpus["nome"], corpus["consulta"]
      nids = call("findNotes", query=q)
      for i in range(0, len(nids), 500):
        for n in call("notesInfo", notes=nids[i:i + 500]):
            frente, extra = texto(n["fields"])
            hy = next((t.split("::")[-1] for t in n["tags"] if "HighYield" in t), "")
            rec = sorted({t.split("::")[1] for t in n["tags"] if t.startswith("#AK_Step1_v12::#")})
            meta.append({"acervo": acervo, "nid": n["noteId"], "modelo": n["modelName"], "hy": hy, "frente": frente, "extra": extra, "recursos": rec})
    docs = [f"{m['frente']} {m['extra']}"[:600] for m in meta]
    (IDX / "meta.jsonl").write_text("\n".join(json.dumps(m, ensure_ascii=False) for m in meta) + "\n", encoding="utf-8")
    emb = TextEmbedding(MODEL)
    vec = []
    for i, v in enumerate(emb.embed(docs, batch_size=64)):
        vec.append(v)
        if i % 5000 == 0:
            print(f"{i}/{len(docs)}", flush=True)
    vec = np.array(vec, dtype="float32")
    vec /= np.linalg.norm(vec, axis=1, keepdims=True)
    np.save(IDX / "vetores.npy", vec)
    (IDX / "meta.jsonl").write_text("\n".join(json.dumps(m, ensure_ascii=False) for m in meta) + "\n", encoding="utf-8")
    (IDX / "info.json").write_text(json.dumps({"modelo": MODEL, "notas": len(meta), "acervos": dict(Counter(m["acervo"] for m in meta))}, ensure_ascii=False), encoding="utf-8")
    validar_indice(catalog, meta, catalog)
    (IDX / "acervos.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2))
    print(f"índice: {len(meta)} notas, modelo {MODEL}:", dict(Counter(m["acervo"] for m in meta)))


class Indice:
    def __init__(self):
        import numpy as np
        from fastembed import TextEmbedding
        self.np = np
        self.meta = [json.loads(l) for l in (IDX / "meta.jsonl").read_text(encoding="utf-8").splitlines() if l]
        self.catalog = catalogar(call)
        indexed = json.loads((IDX / "acervos.json").read_text()) if (IDX / "acervos.json").exists() else None
        validar_indice(self.catalog, self.meta, indexed)
        self.vec = np.load(IDX / "vetores.npy")
        if len(self.vec) != len(self.meta):
            raise RuntimeError("Índice inconsistente; reindexar com nebli.semantica indexar")
        self.emb = TextEmbedding(MODEL)
        self.docs = [Counter(tokens(f"{m['frente']} {m['extra']}")) for m in self.meta]
        self.df = Counter(t for d in self.docs for t in d)
        self.avg = sum(sum(d.values()) for d in self.docs) / len(self.docs)
        self.acervos = sorted({m["acervo"] for m in self.meta}, key=lambda a: (a != "AnKing", a))
        self._vivo()

    def _vivo(self):
        """F-20261016-CLAUDE-03 (“os decks não se repitam nas informações”): os cards NEBLI já instalados de outras aulas entram na
        busca como acervo “NEBLI-vivo”; o que já existe é associado por sh() em vez de virar card novo. Embutidos na hora (~1 min)."""
        np = self.np
        excl = getattr(self, "excluir_tag", "")
        nids = call("findNotes", query='"tag:NEBLI::2026-*"' + (f' -"tag:{excl}"' if excl else ""))
        meta = []
        for i in range(0, len(nids), 500):
            for n in call("notesInfo", notes=nids[i:i + 500]):
                frente, extra = texto(n["fields"])
                aula = next((t for t in n["tags"] if re.fullmatch(r"NEBLI::2026-uc\d\d-[^:]+", t)), "")
                meta.append({"acervo": "NEBLI-vivo", "nid": n["noteId"], "modelo": n["modelName"], "hy": aula[7:], "frente": frente, "extra": extra, "recursos": []})
        if not meta:
            return
        vec = np.array(list(self.emb.embed([f"{m['frente']} {m['extra']}"[:600] for m in meta], batch_size=64)), dtype="float32")
        vec /= np.linalg.norm(vec, axis=1, keepdims=True)
        self.vec = np.vstack([self.vec, vec])
        self.meta += meta
        docs = [Counter(tokens(f"{m['frente']} {m['extra']}")) for m in meta]
        self.docs += docs
        for d in docs:
            self.df.update(d.keys())
        self.acervos.append("NEBLI-vivo")
        self.avg = sum(sum(d.values()) for d in self.docs) / len(self.docs)

    def bm25(self, q, n_top=100, k1=1.2, b=0.75):
        qt = set(tokens(q)); n = len(self.docs); out = []
        for i, d in enumerate(self.docs):
            s = 0.0; ln = sum(d.values())
            for t in qt:
                if t in d:
                    idf = math.log(1 + (n - self.df[t] + 0.5) / (self.df[t] + 0.5))
                    s += idf * d[t] * (k1 + 1) / (d[t] + k1 * (1 - b + b * ln / self.avg))
            if s:
                out.append((s, i))
        return [i for _, i in sorted(out, reverse=True)[:n_top]]

    def semantica(self, q, n_top=100):
        v = self.np.array(next(iter(self.emb.query_embed([q]))), dtype="float32")
        v /= self.np.linalg.norm(v)
        sims = self.vec @ v
        top = self.np.argsort(-sims)[:n_top]
        return [int(i) for i in top], sims

    def buscar(self, q, k=K_ANKING):
        """k melhores do AnKing + K_EXTERNO de cada acervo externo (cada acervo é buscado em toda consulta)."""
        # Rankings completos: truncar globalmente antes do filtro excluía acervos pequenos.
        # O limite de 100 só é aplicado DEPOIS de isolar cada acervo.
        sem, sims = self.semantica(q, None)
        kw = self.bm25(q, None)
        out = []
        for acervo in self.acervos:
            s_ = [i for i in sem if self.meta[i]["acervo"] == acervo][:100]
            k_ = [i for i in kw if self.meta[i]["acervo"] == acervo][:100]
            score = Counter()
            for lista in (s_, k_):
                for r, i in enumerate(lista):
                    score[i] += 1 / (60 + r)
            top = [i for i, _ in score.most_common(k if acervo == "AnKing" else K_EXTERNO)]
            out += [dict(self.meta[i], sim=round(float(sims[i]), 3), rank_sem=(s_.index(i) + 1 if i in s_ else None),
                         rank_kw=(k_.index(i) + 1 if i in k_ else None)) for i in top]
        return out


def buscar(run: Path, pares, k=K_ANKING):
    plan = run / "plan.json"
    lesson = json.loads(plan.read_text()).get("lesson_id", "") if plan.exists() else ""
    if not lesson and (run / "spec.py").exists():
        m = re.search(r'LESSON = "([^"]+)"', (run / "spec.py").read_text(encoding="utf-8"))
        lesson = m.group(1) if m else ""
    Indice.excluir_tag = f"NEBLI::{lesson}" if lesson else ""
    ix = Indice()
    (run / "busca").mkdir(exist_ok=True)
    salvar_catalogo(run, ix.catalog)
    for par in pares:
        chave, q = par.split("=", 1)
        res = ix.buscar(q, k)
        coverage = [{"acervo": c["nome"], "total_acervo": c["total"], "consulta": q,
                     "status": "consultado", "avaliados": c["total"],
                     "retornados": sum(r["acervo"] == c["nome"] for r in res)} for c in ix.catalog["corpora"]]
        registrar(run, "semantica", {"chave": chave, "consulta": q, "acervos": ix.acervos,
                  "catalogo_sha256": ix.catalog["sha256"], "cobertura_acervos": coverage,
                  "top": [{x: r[x] for x in ("acervo", "nid", "sim", "rank_sem", "rank_kw", "hy", "frente")} for r in res]})
        print(f"### {chave} | {q}")
        for r in res:
            if r["acervo"] != "AnKing" and r["sim"] < 0.6:
                continue  # gravado no recibo; só não polui a tela
            print(f"  {r['acervo'][:9]:9s} {r['nid']} {r['sim']:.2f} {r['hy'] or '-'} {r['frente'][:150]}")


def secoes(run: Path, termos):
    tags = [t for t in call("getTags") if t.startswith("#AK_Step1_v12::#") and t.split("::")[1] in RECURSOS]
    pasta = run / "busca" / "secoes"; pasta.mkdir(parents=True, exist_ok=True)
    with open(run / "busca" / "secoes.jsonl", "a", encoding="utf-8") as log:
        for termo in termos:
            casam = [t for t in tags if termo.lower().replace(" ", "_") in t.lower()]
            folha = lambda t: not any(o != t and o.startswith(t + "::") for o in tags)
            # a seção mais específica; tag-mãe também entra quando tem notas próprias (30/10: o B&B Dose-Response tem 26 notas na
            # mãe e só 6 na filha ::Extra, e listar só folhas as perdia)
            alvo = [(t, f'{DECK} "tag:{t}"') for t in casam if folha(t)]
            alvo += [(t, f'{DECK} "tag:{t}" -"tag:{t}::*"') for t in casam if not folha(t)
                     and call("findNotes", query=f'{DECK} "tag:{t}" -"tag:{t}::*"')]
            print(f"### {termo}: {len(alvo)} seções")
            for t, consulta in sorted(alvo):
                nids = call("findNotes", query=consulta)
                linhas = []
                for n in call("notesInfo", notes=nids):
                    frente, _ = texto(n["fields"])
                    hy = next((x.split("::")[-1] for x in n["tags"] if "HighYield" in x), "")
                    linhas.append(f"{n['noteId']} {hy or '-'} {frente[:200]}")
                nome = re.sub(r"[^A-Za-z0-9]+", "_", t.split("::", 1)[1])[:120]
                (pasta / f"{nome}.txt").write_text(f"# {t} ({len(nids)} notas)\n" + "\n".join(linhas) + "\n", encoding="utf-8")
                log.write(json.dumps({"termo": termo, "tag": t, "notas": len(nids), "arquivo": f"busca/secoes/{nome}.txt"}, ensure_ascii=False) + "\n")
                print(f"  {len(nids):3d}  {t.split('::', 1)[1]}")


def sugerir(run: Path, sim_min=0.75):
    """27/11: as seções de recurso (#FirstAid/#B&B/#Pathoma/#Sketchy…) onde caíram os AnKing do ranking da aula (sim ≥ sim_min),
    contadas pela tag mais específica de cada nota. Seção com ≥ 2 vira obrigatória na varredura (gates_v21.s1) e é lida inteira
    com `secoes`, para que entre o resto do conteúdo do tema que a consulta por item não alcançou."""
    nids = set()
    for linha in (run / "busca" / "semantica.jsonl").read_text(encoding="utf-8").splitlines():
        if linha.strip():
            for t in json.loads(linha).get("top", []):
                if t.get("acervo") == "AnKing" and float(t.get("sim") or 0) >= sim_min:
                    nids.add(int(t["nid"]))
    cont = Counter()
    lst = sorted(nids)
    for i in range(0, len(lst), 200):
        for n in call("notesInfo", notes=lst[i:i + 200]):
            tags = [t for t in n["tags"] if t.startswith("#AK_Step1_v12::#") and t.split("::")[1] in RECURSOS]
            folhas = {t for t in tags if not any(o != t and o.startswith(t + "::") for o in tags)}
            cont.update(folhas)
    # Calibrado na 85 (27/11): ≥ 2 do ranking E ≥ 30% da seção no ranking separa as seções do tema (reparo, Lynch, apoptose,
    # telomerase, BCL-2, p53, HDAC: 85 seções, ~1.000 notas com sobreposição) das gerais onde o tema só esbarra. Tags utilitárias
    # (^…) e a marcação alternativa duplicada do Pathoma não são seção.
    fortes, todas = {}, {}
    for t, c in cont.most_common():
        if "::^" in t or "Alt_Tagging" in t:
            continue
        total = len(call("findNotes", query=f'{DECK} "tag:{t}"')) or 1
        todas[t] = {"no_ranking": c, "total": total}
        if c >= 2 and c / total >= 0.3:
            fortes[t] = c
    out = {"sim_min": sim_min, "notas": len(nids), "criterio": ">= 2 do ranking e >= 30% da secao", "secoes": fortes, "todas": todas}
    (run / "busca" / "secoes-sugeridas.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(nids)} AnKing do ranking (sim ≥ {sim_min}); {len(fortes)} seções do tema — ler todas com `secoes` e pôr na varredura:")
    for t, c in fortes.items():
        print(f"  {c:3d}/{todas[t]['total']:<3d} {t}")


def main(argv):
    if not argv or argv[0] not in ("indexar", "buscar", "secoes", "sugerir"):
        print(__doc__); return 2
    if argv[0] == "indexar":
        indexar(); return 0
    k = int(argv[argv.index("--k") + 1]) if "--k" in argv else 12
    args = [a for i, a in enumerate(argv[2:]) if a != "--k" and (i == 0 or argv[2:][i - 1] != "--k")]
    run = Path(argv[1])
    from nebli.etapa import exigir_planejamento
    exigir_planejamento(run, "a busca nos acervos")  # F-20261023-CLAUDE-02
    if argv[0] == "buscar":
        buscar(run, [a for a in args if "=" in a], k)
    elif argv[0] == "sugerir":
        sugerir(run)
    else:
        secoes(run, args)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
