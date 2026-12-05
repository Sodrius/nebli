"""Passo 3 do pipeline v20 — a lista do que tem que ser sabido (F-20261112-CLAUDE-03: “UMA LISTA COM TUDO QUE TEM QUE SABER,
CONFORME AS FONTES […] UM PLANEJAMENTO PRÉ-BUSCA DE CARDS”). Substitui compreensão, mapa, matriz, motivações, escopo, inventário e tipos.

    python3 -m nebli.lista esqueleto <corrida>   # cria lista.json com uma linha por lâmina e por questão de prova (a preencher)
    python3 -m nebli.lista ver <corrida>         # o que falta
    python3 -m nebli.lista congelar <corrida>    # confere e congela (etapas/lista-congelada.json); a busca só roda depois

lista.json:
  o_que_a_aula_ensina / onde_se_encaixa / o_que_lembrar   (três frases pensadas, GUIA-4 §1)
  clinica_e_tema (bool) + motivo_clinica                    (só Grand Round, distúrbios…: libera o teto de clínica)
  blocos: [{id, laminas:[a,b], papel: principio|exemplo|motivacao|resumo|repeticao, titulo, ilustra (exemplo → id do princípio)}]
  itens:  [{id, fonte: lamina|transcricao|prova|exercicio|apostila|resumo|livro|video|monitoria, ref, arquivo (id do fontes.json),
            bloco, saber (o que Davi tem de lembrar, como relação, ≥ 25 caracteres), tipo: T1..T7, fora (motivo, se não vira card)}]
  laminas_sem_conteudo: {"1": "capa", …}
Item de prova/exercício só fica fora com motivo que começa por “outra aula:” ou “não dado na aula:” (F-20261112-CLAUDE-08: no deck só o que a aula deu), seguido do porquê. Todo arquivo lido do fontes.json tem ≥ 1 item.

Lista versão 2 (16/11, F-20261116-CLAUDE-03: “não tá cobrindo todo o material da aula (arrumar isso no planejamento e na revisão,
para o planejamento ser completo e a revisão só garantir)”; “card superficial não me agrega entendimento do pq”):
  - cobertura página a página: todo arquivo lido da pasta da aula (transcrição, segundo bloco de lâminas, roteiro) tem cada página
    coberta por item (`paginas: [n]` ou “p. n” no ref) ou declarada em `paginas_sem_conteudo: {"F12": {"7": "repete L7"}}`;
    arquivo lido da UC, de prova, de exercício ou livro com mais de uma página declara `trechos: {"F21": "561-566"}` (as páginas da aula)
    e cada página do trecho fica coberta do mesmo jeito.
  - `porque`: todo item de mecanismo, processo, contraste, conjunto ou clínica (T1–T4, T7) diz o porquê/como que a fonte dá
    (≥ 30 caracteres); é o que o card vai ter de fazer entender, não só lembrar.

Lista versão 3 (26/11, F-20261126-CLAUDE-01: “planejamento pré deck (que deve ser um .md por pipeline, sempre, com gate)”;
“bibliografia também não parece estar entrando sempre, com qualidade e abrangência”; “cards organizadores com essas listas”):
  - `ordem_logica` (≥ 150 caracteres): em que ordem o deck ensina e por quê (princípio antes do exemplo, a progressão real do
    assunto, mesmo que a aula esteja bagunçada).
  - livro: `fontes.json › referencia` declara `arquivo` (o id do texto do livro, extraído com `nebli.fontes --livro`) e
    `trechos[arquivo]` traz as páginas da seção (≥ 3 com texto); itens `fonte: livro` cobrem o trecho, página a página.
  - página/lâmina sem conteúdo só com motivo CONFERIDO: “repete <id de item que existe>” ou página de fato vazia (< 300 caracteres
    de texto; lâmina < 150).
  - lista dentro de um item (fatores, critérios, consequências, tríade, etapas…): `elementos: [≥ 3]` (o gate da montagem exige um
    card organizador que traga todos) ou `nao_lista: motivo` (≥ 20 caracteres).
  - ao congelar, gera PLANEJAMENTO.md (o planejamento legível, com o hash da lista); sem ele, ou desatualizado, o gate 3 reprova.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import time
from pathlib import Path

FONTES = ("lamina", "transcricao", "prova", "exercicio", "apostila", "resumo", "livro", "video", "monitoria")
PAPEIS = ("principio", "exemplo", "motivacao", "resumo", "repeticao")
TIPOS = tuple(f"T{i}" for i in range(1, 8))
TIPOS_COM_PORQUE = ("T1", "T2", "T3", "T4", "T7")
VERSAO = 3
# Desde este instante (16/11, F-20261116-CLAUDE-03/04) a versão 2 é obrigatória: só a corrida cuja lista já estava congelada antes
# segue a regra antiga. Lista sem 'versao' numa corrida nova reprova (não há como escapar da cobertura página a página).
CORTE_V2 = 1794877046
CORTE_V3 = 1795691484  # 26/11 (F-20261126-CLAUDE-01): lista congelada depois disto segue a versão 3
LISTA_RX = re.compile(r"\b(tríade|triade|critérios?|fatores|causas|consequências|efeitos|alterações|sinais|características|etapas|"
                      r"fases|tipos|classifica\w*|mecanismos|funções|componentes|achados)\b", re.I)
PAGINA_VAZIA = 300
LAMINA_VAZIA = 150
RAIZ = Path(__file__).resolve().parent.parent


def _ler(run):
    p = Path(run) / "lista.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def paginas_slides(run):
    p = Path(run) / "fontes" / "slides.txt"
    if not p.exists():
        return {}
    t = p.read_text(encoding="utf-8")
    return {int(m.group(1)): m.group(2).strip() for m in re.finditer(r"===== página (\d+) =====\n(.*?)(?=\n===== página |\Z)", t, re.S)}


def _paginas_texto(txt):
    return {int(m.group(1)): m.group(2).strip() for m in re.finditer(r"===== página (\d+) =====\n(.*?)(?=\n===== página |\Z)", txt, re.S)}


def paginas_arquivo(run, a):
    """Páginas com texto de um arquivo do fontes.json ({n: texto}); {} se o texto não tem marcas de página."""
    for base in (Path(run), RAIZ):
        p = base / str(a.get("texto") or "")
        if a.get("texto") and p.is_file():
            return {n: t for n, t in _paginas_texto(p.read_text(encoding="utf-8", errors="replace")).items() if len(t) >= 40}
    return {}


def paginas_ref(item):
    """Páginas que um item cobre: campo `paginas` ou números do ref depois de p./pág./página/lâmina (aceita intervalo 12-14)."""
    out = set()
    for n in item.get("paginas") or []:
        try:
            out.add(int(n))
        except (TypeError, ValueError):
            pass
    pad = r"(?:pp?\.?|p[aá]g(?:ina)?s?\.?|l[aâ]minas?|slides?)\s*(\d+)(?:\s*[-–]\s*(\d+))?"
    for m in re.finditer(pad, str(item.get("ref", "")), re.I):
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        if 0 <= b - a <= 60:
            out.update(range(a, b + 1))
    return out


def intervalo(txt):
    out = set()
    for m in re.finditer(r"(\d+)(?:\s*[-–]\s*(\d+))?", str(txt or "")):
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        if 0 <= b - a <= 400:
            out.update(range(a, b + 1))
    return out


def questoes_banco(run):
    p = Path(run) / "fontes" / "banco-questoes.txt"
    return re.findall(r"===== (q-\d+) =====", p.read_text(encoding="utf-8")) if p.exists() else []


def esqueleto(run):
    run = Path(run)
    if (run / "lista.json").exists():
        raise SystemExit("lista.json já existe (não sobrescrevo)")
    itens = [{"id": f"L{n}", "fonte": "lamina", "ref": str(n), "bloco": "", "saber": "", "tipo": "", "fora": ""}
             for n, txt in sorted(paginas_slides(run).items())]
    itens += [{"id": q.upper().replace("-", ""), "fonte": "prova", "ref": q, "arquivo": "banco", "bloco": "", "saber": "", "tipo": "", "fora": ""}
              for q in questoes_banco(run)]
    try:
        fontes = json.loads((run / "fontes.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        fontes = {"arquivos": []}
    for i in itens:
        i["porque"] = ""
    for a in fontes.get("arquivos", []):
        if a.get("slides") or a.get("origem") == "banco":
            continue
        cat = {"prova": "prova", "aula": "apostila", "uc": "resumo", "material": "exercicio"}.get(a.get("categoria"), "apostila")
        nome = Path(str(a.get("original", ""))).name[:60]
        pags = paginas_arquivo(run, a) if a.get("categoria") == "aula" else {}
        if pags:  # pasta da aula: uma linha por página, como as lâminas (transcrição, segundo bloco de lâminas, roteiro)
            fonte = "transcricao" if re.search(r"transcri", nome, re.I) else cat
            itens += [{"id": f"{a['id']}p{n}", "fonte": fonte, "ref": f"{nome}, p. {n}", "paginas": [n], "arquivo": a["id"],
                       "bloco": "", "saber": "", "porque": "", "tipo": "", "fora": ""} for n in sorted(pags)]
            continue
        itens.append({"id": f"{a['id']}-1", "fonte": cat, "ref": nome, "arquivo": a["id"], "bloco": "", "saber": "", "porque": "",
                      "tipo": "", "fora": "", "_nota": "ler o trecho da aula; uma linha por ponto, com 'p. N' no ref; declarar trechos[id]"})
    d = {"versao": VERSAO, "pipeline": 22, "o_que_a_aula_ensina": "", "onde_se_encaixa": "", "o_que_lembrar": "", "ordem_logica": "", "clinica_e_tema": False, "motivo_clinica": "",
         "blocos": [], "itens": itens, "laminas_sem_conteudo": {}, "paginas_sem_conteudo": {}, "trechos": {}}
    (run / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"lista.json criada com {len(itens)} linhas para preencher")


PREFIXOS_FORA = ("outra aula:", "não dado na aula:")


def fora_valido(fora):
    """Prova/exercício fora da lista: de outra aula, ou assunto que a aula não deu (F-20261112-CLAUDE-08), com o porquê (≥ 15 caracteres)."""
    f = str(fora).strip().lower()
    return any(f.startswith(p) and len(f) - len(p) >= 15 for p in PREFIXOS_FORA)


def problemas(run):
    run = Path(run)
    d = _ler(run)
    if not d:
        return ["lista.json ausente (python3 -m nebli.lista esqueleto <corrida>)"]
    probs = []
    for campo, n in (("o_que_a_aula_ensina", 150), ("onde_se_encaixa", 60), ("o_que_lembrar", 80)):
        if len(str(d.get(campo, "")).strip()) < n:
            probs.append(f"{campo} não escrito (≥ {n} caracteres)")
    if d.get("clinica_e_tema") and len(str(d.get("motivo_clinica", "")).strip()) < 40:
        probs.append("clinica_e_tema sem motivo (≥ 40 caracteres)")
    blocos = {b.get("id"): b for b in d.get("blocos", []) if isinstance(b, dict)}
    if not blocos:
        probs.append("sem blocos de lâminas (papel princípio/exemplo…)")
    for b in blocos.values():
        if b.get("papel") not in PAPEIS:
            probs.append(f"bloco {b.get('id')}: papel inválido")
        if b.get("papel") == "exemplo" and b.get("ilustra") not in blocos:
            probs.append(f"bloco {b.get('id')}: exemplo sem 'ilustra' (id do bloco de princípio)")
    itens = d.get("itens", [])
    ids = [i.get("id") for i in itens]
    if len(set(ids)) != len(ids):
        probs.append("ids de item repetidos")
    for i in itens:
        rid = i.get("id")
        if i.get("fonte") not in FONTES:
            probs.append(f"{rid}: fonte inválida")
        if len(str(i.get("saber", "")).strip()) < 25:
            probs.append(f"{rid}: 'saber' vazio ou vago (o que Davi tem de lembrar, ≥ 25 caracteres)")
        fora = str(i.get("fora", "")).strip()
        if fora:
            if i.get("fonte") in ("prova", "exercicio") and not fora_valido(fora):
                probs.append(f"{rid}: questão de {i.get('fonte')} só fica fora com 'outra aula: …' ou 'não dado na aula: …' e o porquê")
            elif len(fora) < 20:
                probs.append(f"{rid}: motivo de fora curto")
        else:
            if i.get("tipo") not in TIPOS:
                probs.append(f"{rid}: tipo de card T1–T7 ausente")
            if i.get("bloco") not in blocos:
                probs.append(f"{rid}: bloco ausente/inválido")
    sem = {str(k) for k in (d.get("laminas_sem_conteudo") or {})}
    com_item = {str(i.get("ref")) for i in itens if i.get("fonte") == "lamina"}
    for n, txt in paginas_slides(run).items():
        if str(n) not in com_item and str(n) not in sem:
            probs.append(f"lâmina/página {n} sem item nem motivo em laminas_sem_conteudo")
    for q in questoes_banco(run):
        if not any(i.get("fonte") == "prova" and str(i.get("ref")) == q for i in itens):
            probs.append(f"questão {q} do banco sem item")
    try:
        fontes = json.loads((run / "fontes.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        fontes = {"arquivos": []}
    usados = {str(i.get("arquivo")) for i in itens}
    for a in fontes.get("arquivos", []):
        if a.get("estado") == "lido" and not a.get("slides") and a.get("origem") != "banco" and a["id"] not in usados:
            probs.append(f"arquivo lido {a['id']} ({Path(str(a.get('original'))).name[:40]}) sem nenhum item na lista")
    if fontes.get("referencia") and not exige_v3(run, d) and sum(1 for i in itens if i.get("fonte") == "livro") < 3:
        probs.append("livro de referência com menos de 3 itens")
    if exige_v2(run, d):
        if int(d.get("versao") or 1) < 2:
            probs.append("lista sem 'versao': 2 (obrigatória desde 16/11): recriar pelo esqueleto ou acrescentar e cobrir página a página")
        probs += problemas_v2(run, d, fontes)
    if exige_v3(run, d):
        if int(d.get("versao") or 1) < 3:
            probs.append("lista sem 'versao': 3 (obrigatória desde 26/11): acrescentar ordem_logica, livro, elementos e motivos conferidos")
        probs += problemas_v3(run, d, fontes)
    return probs


def legado(run):
    meta = Path(run) / "etapas" / "lista-congelada.meta.json"
    try:
        return json.loads(meta.read_text())["em"] < CORTE_V2
    except (OSError, ValueError, KeyError):
        return False


def exige_v3(run, d=None):
    """Versão 3 em toda lista nova; só a já congelada antes de 26/11 segue a regra dela."""
    d = d if d is not None else (_ler(run) or {})
    if int(d.get("versao") or 1) >= 3:
        return True
    meta = Path(run) / "etapas" / "lista-congelada.meta.json"
    try:
        return json.loads(meta.read_text())["em"] >= CORTE_V3
    except (OSError, ValueError, KeyError):
        return True


def motivo_conferido(motivo, ids_validos, texto_pagina, limite):
    """Página sem item só com motivo que se confere: repete um item que existe, ou a página não tem texto."""
    m = re.match(r"\s*repete\s+([A-Za-z0-9_.:-]+)", str(motivo or ""), re.I)
    if m and m.group(1).rstrip(".,;:") in ids_validos:
        return True
    return len(str(texto_pagina or "").strip()) < limite


def problemas_v3(run, d, fontes):
    probs = []
    itens = d.get("itens", [])
    validos = {str(i.get("id")) for i in itens if not str(i.get("fora", "")).strip()}
    if len(str(d.get("ordem_logica", "")).strip()) < 150:
        probs.append("ordem_logica não escrita (≥ 150 caracteres): em que ordem o deck ensina e por quê")
    slides = paginas_slides(run)
    for n, mot in (d.get("laminas_sem_conteudo") or {}).items():
        if str(n).isdigit() and not motivo_conferido(mot, validos, slides.get(int(n)), LAMINA_VAZIA):
            probs.append(f"lâmina {n} “sem conteúdo” tem texto ({len(slides.get(int(n), ''))} caracteres): virar item ou “repete <id>”")
    arqs = {a["id"]: a for a in fontes.get("arquivos", [])}
    for fid, pags in (d.get("paginas_sem_conteudo") or {}).items():
        a = arqs.get(fid)
        textos = paginas_arquivo(run, a) if a else {}
        for n, mot in (pags or {}).items():
            if str(n).isdigit() and not motivo_conferido(mot, validos, textos.get(int(n)), PAGINA_VAZIA):
                probs.append(f"{fid} p. {n} “sem conteúdo” tem texto: virar item ou “repete <id de item>” (motivo atual: {str(mot)[:40]})")
    ref = fontes.get("referencia") or {}
    fid = ref.get("arquivo")
    a = arqs.get(fid) if fid else None
    if not a or a.get("estado") != "lido":
        probs.append("livro: referencia.arquivo ausente ou não lido (extrair a seção com nebli.fontes --livro e declarar o id)")
    else:
        pags = paginas_arquivo(run, a)
        alvo = intervalo((d.get("trechos") or {}).get(fid)) & set(pags)
        if len(alvo) < 3:
            probs.append(f"livro {fid}: trechos['{fid}'] com < 3 páginas de texto (a seção da aula inteira)")
        cobertas = set()
        for i in itens:
            if str(i.get("arquivo")) == fid and i.get("fonte") == "livro" and not str(i.get("fora", "")).strip():
                cobertas |= paginas_ref(i)
        if alvo and not (cobertas & alvo):
            probs.append(f"livro {fid}: nenhum item fonte 'livro' que cubra páginas do trecho")
    for i in itens:
        if str(i.get("fora", "")).strip():
            continue
        txt = f"{i.get('saber', '')} {i.get('porque', '')}"
        enumera = len(re.findall(r"[,;]", str(i.get("saber", "")))) >= 3
        m = LISTA_RX.search(txt)
        if (m or enumera) and len(i.get("elementos") or []) < 3 and len(str(i.get("nao_lista", "")).strip()) < 20:
            probs.append(f"{i.get('id')}: parece lista ({m.group(0) if m else 'enumeração'}): `elementos` (≥ 3) para o organizador ou `nao_lista` com motivo")
    return probs


def planejamento_md(run):
    """PLANEJAMENTO.md: o planejamento legível da corrida, gerado da lista congelada (Davi, 26/11: “um .md por pipeline”)."""
    run = Path(run)
    raw = (run / "lista.json").read_bytes()
    d = json.loads(raw)
    try:
        fontes = json.loads((run / "fontes.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        fontes = {"arquivos": []}
    arqs = {a["id"]: a for a in fontes.get("arquivos", [])}
    itens = d.get("itens", [])
    L = [f"# Planejamento — {run.name}", "", f"<!-- lista-sha256: {hashlib.sha256(raw).hexdigest()} -->", "",
         "Gerado ao congelar a lista (`python3 -m nebli.lista congelar`). Tudo o que está aqui termina em card ou em motivo conferido.", ""]
    for t, k in (("O que a aula ensina", "o_que_a_aula_ensina"), ("Onde se encaixa", "onde_se_encaixa"),
                 ("O que lembrar", "o_que_lembrar"), ("Ordem lógica do deck", "ordem_logica")):
        L += [f"## {t}", "", str(d.get(k, "")).strip(), ""]
    L += ["## Fontes, página a página", "", "| arquivo | o quê | páginas com item | sem conteúdo (motivo) |", "|---|---|---|---|"]
    por_arq = {}
    for i in itens:
        por_arq.setdefault(str(i.get("arquivo") or ("slides" if i.get("fonte") == "lamina" else i.get("fonte"))), []).append(i)
    sem = d.get("paginas_sem_conteudo") or {}
    for fid, its in por_arq.items():
        a = arqs.get(fid, {})
        pags = set()
        for i in its:
            pags |= paginas_ref(i)
            if i.get("fonte") == "lamina" and str(i.get("ref")).isdigit():
                pags.add(int(i["ref"]))
        motivos = "; ".join(f"p.{n}: {m}" for n, m in (sem.get(fid) or {}).items())
        if fid == "slides":
            motivos = "; ".join(f"L{n}: {m}" for n, m in (d.get("laminas_sem_conteudo") or {}).items())
        L.append(f"| {fid} | {Path(str(a.get('original', fid))).name[:50]} | {', '.join(map(str, sorted(pags)))[:120]} | {motivos[:160]} |")
    ref = fontes.get("referencia") or {}
    L += ["", "## Bibliografia", "", f"{ref.get('livro', '—')} · {ref.get('secao', '—')} · arquivo {ref.get('arquivo', '—')} · páginas {(d.get('trechos') or {}).get(ref.get('arquivo'), '—')}", ""]
    L += [f"- **{i['id']}** ({i.get('ref')}): {i.get('saber')}" for i in itens if i.get("fonte") == "livro" and not str(i.get("fora", "")).strip()]
    blocos = {b.get("id"): b for b in d.get("blocos", [])}
    L += ["", "## O que tem que ser sabido, por bloco", ""]
    for bid, b in blocos.items():
        L += [f"### {bid} — {b.get('titulo', '')} ({b.get('papel')})", ""]
        for i in itens:
            if i.get("bloco") == bid and not str(i.get("fora", "")).strip():
                L.append(f"- **{i['id']}** [{i.get('tipo')}] {i.get('saber')}" + (f" — *porquê:* {i.get('porque')}" if i.get("porque") else "")
                         + (f" — *organizador:* {', '.join(map(str, i.get('elementos')))}" if i.get("elementos") else ""))
        L.append("")
    fora = [i for i in itens if str(i.get("fora", "")).strip()]
    if fora:
        L += ["## Fora (motivo)", ""] + [f"- {i['id']} ({i.get('fonte')}): {i.get('fora')}" for i in fora] + [""]
    if int(d.get("pipeline") or 0) >= 22:
        L += ["## Busca", "", "Uma passada por item (`nebli.semantica buscar`, chave = id do item) e as seções HY do tema. Registra-se só o que entra.", ""]
        (run / "PLANEJAMENTO.md").write_text("\n".join(L), encoding="utf-8")
        return run / "PLANEJAMENTO.md"
    L += ["## Busca obrigatória (etapa 4)", "",
          "Cada item acima tem consulta própria em `nebli.semantica buscar` (chave = id do item), no AnKing e em todos os acervos de referência;",
          "os 3 primeiros AnKing e o 1º de cada acervo externo (similaridade ≥ 0,68), mais todo HY das seções do tema, recebem decisão",
          "verificada em `busca/decisoes.json` (`nebli/gates_v21.py`).", ""]
    (run / "PLANEJAMENTO.md").write_text("\n".join(L), encoding="utf-8")
    return run / "PLANEJAMENTO.md"


def planejamento_ok(run):
    p = Path(run) / "PLANEJAMENTO.md"
    cong = Path(run) / "etapas" / "lista-congelada.json"
    if not p.exists():
        return "PLANEJAMENTO.md ausente (gerado por python3 -m nebli.lista congelar)"
    m = re.search(r"lista-sha256: ([0-9a-f]{64})", p.read_text(encoding="utf-8"))
    if not cong.exists() or not m or m.group(1) != hashlib.sha256(cong.read_bytes()).hexdigest():
        return "PLANEJAMENTO.md não corresponde à lista congelada (congelar de novo)"
    return None


def exige_v2(run, d=None):
    d = d if d is not None else (_ler(run) or {})
    return int(d.get("versao") or 1) >= 2 or not legado(run)


def problemas_v2(run, d, fontes):
    """Planejamento completo por construção (F-20261116-CLAUDE-03): cada página das fontes da aula e de cada trecho declarado tem item
    ou motivo; cada item de mecanismo diz o porquê. A revisão só confere."""
    probs = []
    itens = d.get("itens", [])
    for i in itens:
        if not str(i.get("fora", "")).strip() and i.get("tipo") in TIPOS_COM_PORQUE and len(str(i.get("porque", "")).strip()) < 30:
            probs.append(f"{i.get('id')}: 'porque' ausente (o porquê/como que o card vai fazer entender, ≥ 30 caracteres)")
    sem = d.get("paginas_sem_conteudo") or {}
    trechos = d.get("trechos") or {}
    for a in fontes.get("arquivos", []):
        if a.get("estado") != "lido" or a.get("slides") or a.get("origem") == "banco":
            continue
        pags = paginas_arquivo(run, a)
        if len(pags) <= 1:
            continue
        fid = a["id"]
        nome = Path(str(a.get("original"))).name[:40]
        if a.get("categoria") == "aula":
            alvo = set(pags)
        elif fid in trechos:
            alvo = intervalo(trechos[fid]) & set(pags)
            if not alvo:
                probs.append(f"{fid} ({nome}): trecho '{trechos[fid]}' sem página com texto")
                continue
        else:
            probs.append(f"{fid} ({nome}): declarar trechos['{fid}'] com as páginas da aula (ex.: \"561-566\")")
            continue
        cobertas = set()
        for i in itens:
            if str(i.get("arquivo")) == fid:
                cobertas |= paginas_ref(i)
        motivos = {int(k): v for k, v in (sem.get(fid) or {}).items() if str(k).isdigit() and len(str(v).strip()) >= 10}
        faltam = sorted(alvo - cobertas - set(motivos))
        if faltam:
            probs.append(f"{fid} ({nome}): {len(faltam)} página(s) sem item nem motivo em paginas_sem_conteudo: {faltam[:12]}")
    return probs


def congelar(run):
    run = Path(run)
    probs = problemas(run)
    if probs:
        raise SystemExit("lista incompleta, não congelada:\n  " + "\n  ".join(probs[:25]))
    raw = (run / "lista.json").read_bytes()
    (run / "etapas").mkdir(exist_ok=True)
    (run / "etapas" / "lista-congelada.json").write_bytes(raw)
    (run / "etapas" / "lista-congelada.meta.json").write_text(json.dumps(
        {"sha256": hashlib.sha256(raw).hexdigest(), "em": time.time()}, indent=1))
    if exige_v3(run):
        print(f"planejamento legível: {planejamento_md(run)}")
    print(f"lista congelada: {len(json.loads(raw)['itens'])} itens")


def emendar(run, motivo):
    """v22 (04/12): corrigir a lista depois da busca sem refazer tudo. Item não some (use 'fora'); o novo ou mudado é rebuscado sozinho.
    A data do primeiro congelamento fica, porque a busca já feita continua posterior a ele."""
    run = Path(run)
    if len(str(motivo).strip()) < 20:
        raise SystemExit("dizer o motivo da emenda (≥ 20 caracteres)")
    velha = congelada(run)
    meta_p = run / "etapas" / "lista-congelada.meta.json"
    if not velha or not meta_p.exists():
        raise SystemExit("lista ainda não congelada: use congelar")
    probs = problemas(run)
    if probs:
        raise SystemExit("lista incompleta:\n  " + "\n  ".join(probs[:25]))
    raw = (run / "lista.json").read_bytes()
    novos = {i["id"]: i for i in json.loads(raw)["itens"]}
    antes = {i["id"]: i for i in velha["itens"]}
    if set(antes) - set(novos):
        raise SystemExit(f"item congelado não some (marcar 'fora' com motivo): {sorted(set(antes) - set(novos))[:6]}")
    chave = lambda i: (i.get("fonte"), str(i.get("ref")), i.get("saber"), str(i.get("fora", "")))
    mudados = sorted(k for k in novos if k not in antes or chave(novos[k]) != chave(antes[k]))
    p = run / "etapas" / "emendas.json"
    hist = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
    n = len(hist) + 1
    hist.append({"n": n, "em": time.time(), "motivo": motivo, "itens": mudados,
                 "rebuscar": [k for k in mudados if not str(novos[k].get("fora", "")).strip()],
                 "antes": {k: antes[k] for k in mudados if k in antes}})
    p.write_text(json.dumps(hist, ensure_ascii=False, indent=1), encoding="utf-8")
    (run / "etapas" / "lista-congelada.json").write_bytes(raw)
    meta = json.loads(meta_p.read_text())
    meta["sha256"] = hashlib.sha256(raw).hexdigest()
    meta_p.write_text(json.dumps(meta, indent=1))
    planejamento_md(run)
    print(f"emenda {n}: {len(mudados)} item(ns) mudado(s); rebuscar com a chave <id>:e{n}: {hist[-1]['rebuscar']}")


def congelada(run):
    p = Path(run) / "etapas" / "lista-congelada.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def main(argv):
    if len(argv) == 3 and argv[0] == "emendar":
        emendar(argv[1], argv[2])
        return 0
    if len(argv) != 2 or argv[0] not in ("esqueleto", "ver", "congelar"):
        print(__doc__)
        return 1
    cmd, run = argv
    if cmd == "esqueleto":
        esqueleto(run)
    elif cmd == "congelar":
        congelar(run)
    else:
        probs = problemas(run)
        print("\n".join(probs[:60]) or "lista completa")
        return 1 if probs else 0
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
