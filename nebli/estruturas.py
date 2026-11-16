"""Gate de cobertura de estruturas em aula de anatomia (F-20261116-CLAUDE-03).

Davi: “o material guia além do slide e o slide devem ter tudo que está ali + tudo que há na prova de anato coberto / o kenhub cobre
tudo, mas às vezes o deck não aborda realmente tudo desses materiais (tem que ter gate contra isso)”.

O que faz: lê as fontes LIDAS da corrida (lâminas, roteiros, material complementar, provas, banco), procura nelas o nome de cada
estrutura que o Kenhub da Referência Externa tem, e exige que cada estrutura achada esteja no plano (IO do Kenhub copiado ou nota
associada) ou tenha motivo declarado em `ESTRUTURAS_FORA = {nome: motivo}` no spec. Não julga se a estrutura importa: obriga a decidir.

    python3 -m nebli.estruturas inventario <corrida>   # grava <corrida>/estruturas.json e lista o que falta
    python3 -m nebli.estruturas verificar <corrida>    # sai com erro se faltar estrutura sem motivo

Vale para aulas de anatomia (LESSON com "-anatomia-") com corrida de 15/11/2026 em diante. Só leitura no Anki.
"""
import json, re, sys, time, unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CACHE = RAIZ / ".cache" / "estruturas-kenhub.json"
DESDE = 20261115
# nomes do Kenhub que são palavras comuns da língua ou regiões genéricas: não são "estrutura citada" só por aparecerem no texto
GENERICOS = {"anterior", "posterior", "lateral", "medial", "superior", "inferior", "palmar", "plantar", "dorsal", "ventral", "proximal", "distal",
             "superficial", "profundo", "direito", "esquerdo", "cabeca", "pescoco", "tronco", "dorso", "torax", "abdome", "pelve", "perna", "coxa", "braco",
             "antebraco", "mao", "pe", "ombro", "joelho", "tornozelo", "cotovelo", "punho", "quadril", "face", "osso", "musculo", "nervo", "arteria", "veia",
             "ligamento", "tendao", "fascia", "pele", "sangue", "celula", "nucleo", "corpo", "base", "apice", "margem", "colo", "raiz", "lobo", "polo"}


def norm(s):
    s = unicodedata.normalize("NFD", re.sub(r"<[^>]+>", " ", s or "").lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", s)).strip()


def indice(call, max_idade=86400):
    """{nome normalizado: {"nome": nome PT, "nids": [...]}} das notas de referência do Kenhub (cache de um dia)."""
    if CACHE.exists() and time.time() - CACHE.stat().st_mtime < max_idade:
        return json.loads(CACHE.read_text())
    # só as notas de referência: a cópia que uma aula puxou leva NEBLI::source::nid-X e não entra no índice
    ids = call("findNotes", query='"tag:NEBLI::referencia-externa::unidade::*" "note:NEBLI Kenhub Referência v1" -"tag:NEBLI::source::*"')
    out = {}
    for i in range(0, len(ids), 500):
        for n in call("notesInfo", notes=ids[i:i + 500]):
            nome = re.sub(r"<[^>]+>", "", n["fields"]["Nome PT"]["value"]).strip()
            k = norm(nome)
            if k:
                out.setdefault(k, {"nome": nome, "nids": []})["nids"].append(n["noteId"])
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(out, ensure_ascii=False))
    return out


def texto_fontes(run):
    """Texto normalizado das fontes lidas (lâminas + aula + prova + banco), com a origem de cada trecho."""
    run = Path(run)
    partes = []
    for nome in ("fontes/slides.txt", "fontes/banco-questoes.txt"):
        p = run / nome
        if p.exists():
            partes.append((nome, p.read_text(errors="ignore")))
    try:
        fontes = json.loads((run / "fontes.json").read_text()).get("arquivos", [])
    except (OSError, ValueError):
        fontes = []
    for a in fontes:
        nome_arq = Path(a.get("original", "")).name
        # material guia = o que está na pasta da aula (roteiros, material complementar); prova = só a prova de anatomia (a composta mistura matérias)
        guia = a.get("categoria") == "aula" and not re.search(r"Etapas 1 a 3|Mapa mental", nome_arq)
        prova = a.get("categoria") == "prova" and re.search(r"anatomia", nome_arq, re.I)
        if a.get("estado") != "lido" or not (guia or prova):
            continue
        t = a.get("texto") or ""
        for p in (Path(t), run / t, RAIZ / t):
            if t and p.exists():
                partes.append((a.get("id", "?") + " " + Path(a.get("original", "")).name, p.read_text(errors="ignore")))
                break
    return [(o, " " + norm(t) + " ") for o, t in partes]


def aplica(plan):
    lesson = str(plan.get("lesson_id") or plan.get("lesson") or "")
    m = re.search(r"(20\d{6})", str(plan.get("run_id") or ""))
    return "-anatomia-" in lesson and bool(m) and int(m.group(1)) >= DESDE


def cobertos(plan, call):
    """nids de origem do Kenhub que o plano já traz: entradas copiadas e notas associadas (pela tag NEBLI::source::nid-X)."""
    nids = {int(e["src"]) for e in plan.get("entries", []) if e.get("origin") == "Kenhub" and str(e.get("src", "")).isdigit()}
    assoc = [int(k) for k in plan.get("compartilhados", {})]
    for i in range(0, len(assoc), 400):
        for n in call("notesInfo", notes=assoc[i:i + 400]):
            for t in n.get("tags", []):
                m = re.match(r"NEBLI::source::nid-(\d+)$", t)
                if m:
                    nids.add(int(m.group(1)))
    return nids


def inventario(run, plan, call, fora=None):
    run = Path(run)
    fora = {norm(k): v for k, v in (fora or {}).items()}
    idx = indice(call)
    textos = texto_fontes(run)
    tem = cobertos(plan, call)
    achadas = {}
    bruto = (run / "fontes/slides.txt").read_text(errors="ignore") if (run / "fontes/slides.txt").exists() else ""
    lams = [(int(n), " " + norm(t) + " ") for n, t in re.findall(r"===== Lâmina (\d+) =====(.*?)(?=\n===== Lâmina |\Z)", bruto, re.S)]
    for k, v in idx.items():
        if len(k) < 5 or k in GENERICOS:
            continue
        onde = [o for o, t in textos if f" {k} " in t or f" {k}s " in t]
        if onde:
            achadas[k] = {"nome": v["nome"], "fontes": onde[:4], "nids": v["nids"], "laminas": [n for n, t in lams if f" {k} " in t or f" {k}s " in t]}
    # um nome que é parte de outro nome achado e mais longo no mesmo texto não conta duas vezes quando o longo já está coberto
    falta, dentro, declarado = [], [], []
    for k, a in sorted(achadas.items()):
        if any(n in tem for n in a["nids"]):
            dentro.append(a["nome"])
        elif len(str(fora.get(k, "")).strip()) >= 15:
            declarado.append(a["nome"])
        else:
            falta.append(a)
    rel = {"gerado_em": time.strftime("%Y-%m-%d %H:%M"), "selection_hash": plan.get("selection_hash"), "fontes": [o for o, _ in textos],
           "achadas": len(achadas), "no_deck": sorted(dentro), "fora_com_motivo": sorted(declarado),
           "faltando": [{"nome": a["nome"], "fontes": a["fontes"], "nids": a["nids"][:2], "laminas": a["laminas"]} for a in falta]}
    (run / "estruturas.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1))
    return rel


def gate(run, plan, call, fora=None):
    """(rótulo, ok) para o gates_v20; ok None quando a aula não é de anatomia ou é anterior à regra."""
    label = "[duro F-20261116-CLAUDE-03] toda estrutura do Kenhub citada nas fontes da aula está no deck ou tem motivo (nebli.estruturas)"
    if not aplica(plan):
        return (label + ": não se aplica", True)
    rel = inventario(run, plan, call, fora)
    falta = [f["nome"] for f in rel["faltando"]]
    return (label + (f": {len(falta)} sem card nem motivo: {falta[:8]}" if falta else f": {len(rel['no_deck'])} no deck, {len(rel['fora_com_motivo'])} fora com motivo"), not falta)


def _fora_do_spec(run):
    """Lê ESTRUTURAS_FORA do spec.py sem executar o spec (avaliação literal do dicionário)."""
    import ast
    try:
        arv = ast.parse((Path(run) / "spec.py").read_text())
    except (OSError, SyntaxError):
        return {}
    for n in arv.body:
        if isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "ESTRUTURAS_FORA" for t in n.targets):
            try:
                return ast.literal_eval(n.value)
            except ValueError:
                return {}
    return {}


def main(argv):
    if len(argv) != 3 or argv[1] not in ("inventario", "verificar"):
        raise SystemExit(__doc__)
    from nebli.decks import Anki
    run = Path(argv[2])
    plan = json.loads((run / "plan.json").read_text())
    rel = inventario(run, plan, Anki(), _fora_do_spec(run))
    print(f"{rel['achadas']} estruturas do Kenhub citadas nas fontes; {len(rel['no_deck'])} no deck; {len(rel['fora_com_motivo'])} fora com motivo; {len(rel['faltando'])} faltando")
    for f in rel["faltando"]:
        print("  FALTA", f["nome"], "|", f["nids"], "| lâminas", f["laminas"], "|", "; ".join(f["fontes"])[:70])
    if argv[1] == "verificar" and rel["faltando"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main(sys.argv)
