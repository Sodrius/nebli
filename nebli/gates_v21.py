"""Travas do pipeline v21 (26/11/2026, F-20261126-CLAUDE-01), somadas às 12 do v20 em corrida com lista versão 3.

Davi (26/11): “os decks tem saído rasos: planejamento tem sido ruim, não tem colocado no planejamento pré deck (que deve ser um .md
por pipeline, sempre, com gate para quando não há) tudo que há no material fonte e deve estar no deck. busca dos ankings não tem sido
ampla também, colocando realmente tudo que há (anking e todo deck de referência, sempre!!! devem ser sempre buscados)”; “autorais
estão descritivos de fenômenos genéricos e superficiais”; “bibliografia também não parece estar entrando sempre, com qualidade e
abrangência”; “quero que o pipeline […] incorpore essas ideias sempre […] e com gate para cada uma dessas coisas”; “aplica de forma
que […] essas mudanças serão cumpridas e não […] burladas com lateralidades ou defeitos, tipo gate que passa e não avalia nada”.

Por que o v20 deixava passar (medido em 26/11 nas aulas 81, 82 e AN14): a varredura aceitava qualquer “fora: …” de 20 caracteres
(82: 26 de 29 HY fora; AN14: 64 de 64), o livro passava com 3 itens (81: 2 do Abbas), e o “explica” do autoral era declarado pelo
próprio executor. Cada trava abaixo confere o conteúdo contra o texto (do card, da fonte, do índice), não a existência de um campo:

  b1 busca por item     todo item que vira card tem consulta própria em `nebli.semantica buscar` (chave = id do item), que roda
                        no AnKing e em TODOS os acervos de referência a cada consulta.
  s1 seções do ranking  toda seção de recurso com ≥ SECAO_MIN AnKing do ranking da aula está na varredura e foi lida (27/11).
  b2 decisão verificada os 5 primeiros AnKing de cada consulta, todo AnKing ≥ SIM_ANKING e todo externo ≥ SIM_EXTERNO têm decisão
                        em busca/decisoes.json, e todo card das seções da varredura também (27/11: HY ou não); “fora” só com motivo de lista fechada,
                        e o motivo é CONFERIDO: repete → outro card de referência do plano com as mesmas palavras; clinica → o texto
                        do card é clínico; outra-aula → deck NEBLI que existe e o card
                        não foi achado por item desta aula com similaridade ≥ SIM_PROPRIO; only-step2 → a tag está na nota; nao-relacionado → as
                        palavras do card não aparecem no material da aula.
  p1 porquê no card     autoral de item de mecanismo (T1–T4, T7) aponta em `porque_no_card` o trecho literal do card que traz o
                        porquê, com ligação causal (comparar palavras PT×EN reprovava card bom: medido em 26/11).
  o1 organizador        item com `elementos` (lista de fatores, critérios, consequências…) tem um card que traz todos eles.
  a1 proporção         autoral ≤ 50% dos cards do deck (próprios + associadas), como o deck-modelo 70 (F-20261127-CLAUDE-01).
  r1 explica provado    autoral julgado “explica” cita em `evidencia_porque` o trecho literal do card que carrega o porquê.
A cobertura do livro e as páginas sem conteúdo verificadas ficam no planejamento (`nebli.lista`, versão 3).
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
IDX = RAIZ / ".cache" / "indice-anking"
# 27/11 (Davi, depois da 85): “não está buscando todos os ankings daquele conteúdo […] busque dos outros decks o que tiver, deixe o
# deck completo. Prioridade sempre para os de referência e que essa seja uma busca muito completa.” Medido na 85: só os 3 primeiros
# AnKing e o 1º de cada acervo externo pediam decisão; seção só nos HY 1–3; e 172 AnKing saíram como “outra-aula”, que passava
# com qualquer deck NEBLI existente — inclusive “UV → NER” e “deficiência de MMR → Lynch”, centro da aula.
TOP_ANKING = 5             # os 5 primeiros AnKing de cada consulta, sempre…
SIM_ANKING = 0.75          # …e todo AnKing do ranking com similaridade ≥ 0,75 (85: mediana dos “entra” = 0,80)
SIM_EXTERNO = 0.68         # 26/11: p90 dos acervos externos nas consultas da 82 fica entre 0,63 e 0,72; desde 27/11, TODOS acima
SIM_PROPRIO = 0.78         # achado por um item DESTA aula com essa similaridade é desta aula: “outra-aula” não vale (vira associada)
SECAO_MIN = 2              # seção de recurso com ≥ 2 AnKing do ranking (≥ SIM_ANKING) tem de estar na varredura
SEM_DECISAO = ("NEBLI-vivo", "Kenhub")   # NEBLI-vivo vira associada pelo sh(); Kenhub tem rota própria (nebli.estruturas)
MOTIVOS = ("repete:", "clinica", "outra-aula:", "only-step2", "nao-relacionado")
# 26/11 (UC03 84): o Osler, acervo de referência clínico, é em português; a conferência de “clinica” lia só o vocabulário em inglês.
CLINICA_PT = re.compile(r"\b(tratamento|tratar|conduta|paciente|pacientes|diagnostic\w*|exame|exames|indicac\w*|indicad\w*|sintoma\w*|"
                        r"prognostic\w*|estadiamento|quadro clinico|manifesta-se|terapia|quimioterapia|radioterapia|cirurgia|"
                        r"rastreio|rastreamento|criterio\w* diagnostic\w*|mulher de|homem de|anos com|dor|febre|"
                        r"disease|indications?|exam|suggests?|apgar|scan)\b")
# 27/11 (UC03 63): o acervo Lab Values e uma tabela de valores de referencia de exame — clinica por natureza, mas sem nenhuma das
# palavras acima; e um card curto de tabela nunca passa no teste lexical de “nao-relacionado” (1 radical em comum ja da 33%).
CLINICA_LAB = re.compile(r"\b(serum|plasma|reference range|urine|cerebrospinal fluid|mg/dL|mEq/L|mmHg|g/dL|units?/L|"
                         r"hematocrit|leukocyte count|erythrocyte|platelet count|postprandial|fasting|clearance|"
                         r"lab(?:oratory)? values?|normal values?|CSF|RBCs?|WBCs?|CXR|chest x-?ray|radiograph\w*|"
                         r"MRI|CT scan|biopsy|culture|clinical (?:manifestation|presentation|course|feature)\w*|"
                         r"skin test|opening pressure|titer|titre|presents? (?:in|as)|effusion)\b", re.I)
# 29/11 (UC03 63): o revisor pediu para tirar cards de fármaco e de conduta que a lista fechada de motivos chama de "clinica",
# mas cujo texto não traz nenhuma das palavras acima — o nome do remédio e o do esquema é que fazem o card ser clínico.
CLINICA_FARMACO = re.compile(r"(\b\w+(?:mab|nib|cept)\b|\b\w+vir\b|corticosteroid\w*|glucocorticoid\w*|prednis\w*|dexamethasone|"
                             r"\bsteroids?\b|immunosuppress\w*|antiretroviral|antirretroviral|\bTARV\b|\bHAART\b|chemotherap\w*|"
                             r"vaccin\w*|vacina\w*|immuni[sz]ation|interferon beta|interferon-beta|transplant\w*|"
                             r"antifungal|antibiotic|antiviral (?:therapy|drug|agent)|carga viral|viral load|"
                             r"contraindicat\w*|adverse (?:effect|event)\w*|reativa\w* de|monoclonal antibod\w*)", re.I)
ELEMENTOS_MIN = 0.8
_STOP = set("""de da do das dos em no na nos nas um uma que se por para com como ao aos pela pelo pelas pelos mais menos não sua seu
isso esse essa este esta entre sobre quando onde também ser são está estão tem têm cada qual porque pois assim então ainda depois
antes the and for with from that this which when where into than""".split())


def _json(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _norm(t):
    t = unicodedata.normalize("NFKD", str(t or "").lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def radicais(t, minimo=4):
    """Radicais de 5 letras das palavras de conteúdo (aproxima “ativa/ativação”, “angiogênese/angiogenesis”); siglas inteiras."""
    out = set()
    for w in re.findall(r"[a-z0-9]+", _norm(re.sub(r"<[^>]+>", " ", str(t or "")))):
        if len(w) >= minimo and w not in _STOP:
            out.add(w[:5])
    for s in re.findall(r"\b[A-Z][A-Z0-9]{1,6}\b", str(t or "")):
        out.add(s.lower())
    return out


def _texto_entry(e):
    return " ".join(str(v) for v in (e.get("fields") or {}).values()) + " " + str(e.get("extra_add", "")) + " " + str(e.get("kh_com", ""))


def aplica(run):
    from nebli import lista
    return lista.exige_v3(run)


# b1 ─ busca por item ────────────────────────────────────────────────────────────────────────────────────────────────────────
def consultas(run):
    out = []
    p = Path(run) / "busca" / "semantica.jsonl"
    if p.exists():
        for linha in p.read_text(encoding="utf-8").splitlines():
            try:
                out.append(json.loads(linha))
            except ValueError:
                pass
    return out


def b1_busca_por_item(run):
    d = _json(Path(run) / "lista.json") or {}
    chaves = {str(c.get("chave", "")) for c in consultas(run)}
    pend = []
    for i in d.get("itens", []):
        if str(i.get("fora", "")).strip():
            continue
        iid = str(i.get("id"))
        if not any(k == iid or k.startswith(iid + ":") for k in chaves):
            pend.append(iid)
    return [f"{len(pend)} item(ns) sem consulta própria em nebli.semantica buscar (chave = id do item, ex.: \"{pend[0]}=…\"): {pend[:8]}"] if pend else []


# b2 ─ decisão verificada sobre o que a busca achou ──────────────────────────────────────────────────────────────────────────
def exigidos(run):
    """{nid: (acervo, consulta)} que precisam de decisão: top-5 AnKing por consulta e todo AnKing ≥ SIM_ANKING, todo externo
    ≥ SIM_EXTERNO, e TODO card das seções da varredura (HY ou não; 27/11)."""
    req = {}
    for c in consultas(run):
        ak = [t for t in c.get("top", []) if t.get("acervo") == "AnKing"]
        for i, t in enumerate(ak):
            if i < TOP_ANKING or float(t.get("sim") or 0) >= SIM_ANKING:
                req.setdefault(str(t["nid"]), ("AnKing", c.get("chave")))
        for t in c.get("top", []):
            a = t.get("acervo")
            if a in ("AnKing",) + SEM_DECISAO:
                continue
            if float(t.get("sim") or 0) >= SIM_EXTERNO:
                req.setdefault(str(t["nid"]), (a, c.get("chave")))
    v = _json(Path(run) / "busca" / "varredura-anking.json") or {}
    log = Path(run) / "busca" / "secoes.jsonl"
    arquivos = {}
    if log.exists():
        for linha in log.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(linha)
                arquivos[r.get("tag")] = r.get("arquivo")
            except ValueError:
                pass
    for tag in v.get("secoes") or []:
        arq = arquivos.get(tag)
        if arq and (Path(run) / arq).exists():
            for linha in (Path(run) / arq).read_text(encoding="utf-8").splitlines()[1:]:
                partes = linha.split(" ", 2)
                if len(partes) >= 2 and partes[0].isdigit():
                    req.setdefault(partes[0], ("AnKing", f"seção {tag[-40:]}"))
    return req


_META = None


def meta_indice():
    global _META
    if _META is None:
        _META = {}
        p = IDX / "meta.jsonl"
        if p.exists():
            for linha in p.read_text(encoding="utf-8").splitlines():
                try:
                    m = json.loads(linha)
                    _META[str(m["nid"])] = m
                except (ValueError, KeyError):
                    pass
    return _META


def _texto_aula(run, d):
    partes = [json.dumps(d.get("itens", []), ensure_ascii=False)]
    for nome in ("slides.txt", "transcricao.txt"):
        p = Path(run) / "fontes" / nome
        if p.exists():
            partes.append(p.read_text(encoding="utf-8", errors="replace"))
    return " ".join(partes)


def _no_plano(plan):
    """nids que entraram: cópias e associadas (inclusive a nota de origem da cópia NEBLI viva associada)."""
    dentro = {str(e.get("src")) for e in plan.get("entries", []) if e.get("src")}
    for nid, c in (plan.get("compartilhados") or {}).items():
        dentro.add(str(nid))
        if isinstance(c, dict) and c.get("source_nid"):
            dentro.add(str(c["source_nid"]))
    return dentro


def conferir_motivo(nid, motivo, plan, run, d, anki=None):
    """None se o motivo se sustenta no texto; senão, o porquê de não se sustentar."""
    m = meta_indice().get(str(nid)) or {}
    texto = f"{m.get('frente', '')} {m.get('extra', '')}"
    x = str(motivo).strip()
    xl = x.lower()
    if xl == "entra":
        return None if str(nid) in _no_plano(plan) else "marcado “entra” e ausente do plano (nem cópia nem associada)"
    if not any(xl.startswith(p) for p in MOTIVOS):
        return f"motivo fora da lista fechada {MOTIVOS}: “{x[:50]}”"
    if not m:
        return "nota fora do índice (rodar nebli.semantica indexar)"
    if not texto.strip():  # nota indexada só com imagem: não tem palavra que a ligue à aula
        return None if xl.startswith("nao-relacionado") else "nota sem texto: só “nao-relacionado” ou “entra”"
    if xl.startswith("repete:"):
        ref = x.split(":", 1)[1].strip()
        alvo = next((e for e in plan.get("entries", []) if ref in (e.get("key"), str(e.get("src")))), None)
        if alvo is None:
            return f"repete “{ref}”: não é card do plano"
        if str(alvo.get("src")) == str(nid):
            return f"repete “{ref}”: é a cópia desta mesma nota (então é “entra”)"
        if alvo.get("origin") == "Autoral":
            return f"repete o autoral {ref}: autoral que diz o que um HY diz é trocado pelo HY (pipeline §4)"
        a, b = radicais(texto), radicais(_texto_entry(alvo))
        if not a or len(a & b) / len(a) < 0.5:
            return f"repete “{ref}”: menos da metade das palavras do card aparece em {ref}"
        return None
    if xl.startswith("clinica"):
        from nebli.gates_v20 import CLINICA
        if d.get("clinica_e_tema"):
            return "aula marcada clinica_e_tema: clínica do tema entra"
        if CLINICA.search(texto) or CLINICA_PT.search(_norm(texto)) or CLINICA_LAB.search(texto) or CLINICA_FARMACO.search(texto):
            return None
        return "o texto do card não é clínico (tratamento, paciente, diagnóstico…)"
    if xl.startswith("outra-aula:"):
        nome = _norm(x.split(":", 1)[1]).strip()
        if len(nome) < 5:
            return "outra-aula sem o nome da aula"
        if anki is None:
            return "outra-aula: conferir com o Anki aberto (o nome tem de ser de um deck NEBLI)"
        s, chave = melhor_sim(run).get(str(nid), (0.0, ""))
        if s >= SIM_PROPRIO:
            return (f"outra-aula, mas a busca do item {chave} desta aula achou o card com similaridade {s:.2f} (≥ {SIM_PROPRIO}): "
                    "é desta aula; entra (cópia, ou associada puxada se já existe cópia NEBLI)")
        decks = [_norm(n) for n in anki("deckNames") if n.startswith("NEBLI")]
        return None if any(nome in n for n in decks) else f"outra-aula “{nome}”: nenhum deck NEBLI com esse nome"
    if xl.startswith("only-step2"):
        if anki is None:
            return "only-step2: conferir com o Anki aberto"
        info = anki("notesInfo", notes=[int(nid)]) or [{}]
        return None if any("Only_Step_2" in t for t in (info[0] or {}).get("tags", [])) else "a nota não tem a tag Only_Step_2"
    if xl.startswith("nao-relacionado"):
        proprias = radicais(texto)
        comuns = proprias & radicais(_texto_aula(run, d))
        if len(comuns) >= 2 or (proprias and len(comuns) / len(proprias) >= 0.25):
            return f"nao-relacionado, mas o card fala de {sorted(comuns)[:5]}, que está no material da aula"
        return None
    return "motivo inválido"


def melhor_sim(run):
    """{nid: (maior similaridade, chave do item)} em todas as consultas desta corrida."""
    best = {}
    for c in consultas(run):
        for t in c.get("top", []):
            s = float(t.get("sim") or 0)
            if s > best.get(str(t.get("nid")), (0.0,))[0]:
                best[str(t.get("nid"))] = (s, c.get("chave"))
    return best


def s1_secoes_sugeridas(run):
    """Seções de recurso onde caiu o ranking AnKing da aula (busca/secoes-sugeridas.json, `nebli.semantica sugerir`) estão todas na
    varredura e foram lidas inteiras (`nebli.semantica secoes`): é assim que entra o resto do conteúdo que a consulta por item não pega."""
    sug = _json(Path(run) / "busca" / "secoes-sugeridas.json")
    if sug is None:
        return ["busca/secoes-sugeridas.json ausente: rodar `python3 -m nebli.semantica sugerir <corrida>` depois das buscas por item"]
    v = _json(Path(run) / "busca" / "varredura-anking.json") or {}
    declaradas = set(v.get("secoes") or [])
    faltam = [t for t, n in (sug.get("secoes") or {}).items() if n >= SECAO_MIN and t not in declaradas]
    lidas = set()
    log = Path(run) / "busca" / "secoes.jsonl"
    if log.exists():
        for linha in log.read_text(encoding="utf-8").splitlines():
            try:
                lidas.add(json.loads(linha).get("tag"))
            except ValueError:
                pass
    sem_leitura = [t for t in declaradas if t not in lidas]
    pend = []
    if faltam:
        pend.append(f"{len(faltam)} seção(ões) onde caiu o ranking AnKing da aula fora da varredura: {[t.split('::', 1)[-1] for t in faltam[:5]]}")
    if sem_leitura:
        pend.append(f"{len(sem_leitura)} seção(ões) da varredura sem leitura em busca/secoes/ (`nebli.semantica secoes`): {sem_leitura[:3]}")
    return pend


def b2_decisoes(run, plan, anki=None):
    d = _json(Path(run) / "lista.json") or {}
    dec = {str(k): v for k, v in ((_json(Path(run) / "busca" / "decisoes.json") or {}).get("decisoes") or {}).items()}
    req = exigidos(run)
    pend = []
    sem = sorted(set(req) - set(dec))
    if sem:
        pend.append(f"{len(sem)} achado(s) da busca sem decisão em busca/decisoes.json: {[(n, req[n][0], req[n][1]) for n in sem[:4]]}")
    ruins = []
    for nid in sorted(set(req) & set(dec)):
        erro = conferir_motivo(nid, dec[nid], plan, run, d, anki)
        if erro:
            ruins.append(f"{nid} ({req[nid][0]}): {erro}")
    if ruins:
        pend.append(f"{len(ruins)} decisão(ões) que o texto não sustenta: {ruins[:4]}")
    return pend


def metricas_busca(run, plan):
    dec = {str(k): str(v) for k, v in ((_json(Path(run) / "busca" / "decisoes.json") or {}).get("decisoes") or {}).items()}
    req = exigidos(run)
    entra = sum(1 for n in req if dec.get(n, "").lower() == "entra")
    return {"achados": len(req), "entra": entra, "externos": sum(1 for a, _ in req.values() if a != "AnKing")}


# p1 ─ o porquê da lista está no card ───────────────────────────────────────────────────────────────────────────────────────
# Medido em 26/11: comparar as palavras do `porque` (PT) com o card erra (UC03 escreve o autoral em inglês; AN14 põe o porquê no
# verso em inglês): “vagotomia → piloroplastia” explica e teria 30%. Trava que reprova card bom ensina a encher de palavra-chave.
# Então o autor APONTA o trecho literal do card que carrega o porquê (`porque_no_card` no au()), o trecho tem de existir no card e
# ter uma ligação causal; o revisor, separado, confirma com a própria citação (r1). Descritivo puro não tem trecho para apontar.
CAUSAL = re.compile(r"\b(because|since|so that|so|thus|therefore|hence|leads? to|causes?|caused|drives?|allows?|prevents?|depends? on|"
                    r"due to|which means|without|unless|instead|rather than|in order to|porque|pois|por isso|logo|então|assim|leva|levam|"
                    r"causa|causam|permite|permitem|impede|impedem|depende|dependem|graças|devido|de modo que|faz com que|para que|sem|"
                    r"senão|em vez de|ao invés|quando|enquanto|à medida)\b|→|:", re.I)


def _corpo(e):
    t = re.sub(r"\{\{c\d+::(.*?)(::[^}]*)?\}\}", r"\1", _texto_entry(e))
    return re.sub(r"\s+", " ", _norm(re.sub(r"<[^>]+>", " ", t)))


def p1_porque_no_card(run, plan):
    from nebli.lista import TIPOS_COM_PORQUE
    d = _json(Path(run) / "lista.json") or {}
    mecanismo = {i.get("id") for i in d.get("itens", []) if not str(i.get("fora", "")).strip() and i.get("tipo") in TIPOS_COM_PORQUE}
    pend = []
    for e in plan.get("entries", []):
        if e.get("origin") != "Autoral" or not (set(e.get("itens") or []) & mecanismo):
            continue
        trecho = re.sub(r"\s+", " ", _norm(e.get("porque_no_card")))
        if len(trecho.split()) < 5 or trecho not in _corpo(e):
            pend.append(f"{e['key']} (porque_no_card ausente ou não copiado do card)")
        elif not CAUSAL.search(trecho):
            pend.append(f"{e['key']} (o trecho apontado não tem ligação causal: “{trecho[:50]}”)")
    return [f"{len(pend)} autoral(is) de mecanismo sem o trecho que carrega o porquê: {pend[:5]}"] if pend else []


# o1 ─ organizador das listas ───────────────────────────────────────────────────────────────────────────────────────────────
def o1_organizadores(run, plan):
    d = _json(Path(run) / "lista.json") or {}
    pend = []
    for i in d.get("itens", []):
        els = [e for e in (i.get("elementos") or []) if str(e).strip()]
        if str(i.get("fora", "")).strip() or len(els) < 3:
            continue
        cards = [e for e in plan.get("entries", []) if i.get("id") in (e.get("itens") or [])]
        cards += [c for c in (plan.get("compartilhados") or {}).values() if isinstance(c, dict) and i.get("id") in (c.get("itens") or [])]

        def cobre(c):
            t = radicais(_texto_entry(c)) if "fields" in c else set()
            return sum(1 for el in els if radicais(el) & t) / len(els)
        melhor = max([cobre(c) for c in cards] or [0])
        if melhor < ELEMENTOS_MIN:
            pend.append(f"{i['id']} ({len(els)} elementos; melhor card traz {round(melhor * 100)}%)")
    return [f"lista sem card organizador que traga todos os elementos: {pend[:4]}"] if pend else []


# r1 ─ “explica” com prova literal ──────────────────────────────────────────────────────────────────────────────────────────
def r1_explica_provado(run, plan):
    r = _json(Path(run) / "revisao.json") or {}
    cards = {c.get("key"): c for c in r.get("cards", [])}
    pend = []
    for e in plan.get("entries", []):
        if e.get("origin") != "Autoral":
            continue
        c = cards.get(e["key"]) or {}
        if c.get("profundidade") != "explica":
            continue
        ev = re.sub(r"\s+", " ", _norm(c.get("evidencia_porque")))
        corpo = re.sub(r"\s+", " ", _norm(re.sub(r"<[^>]+>", " ", re.sub(r"\{\{c\d+::(.*?)(::[^}]*)?\}\}", r"\1", _texto_entry(e)))))
        if len(ev.split()) < 5 or ev not in corpo:
            pend.append(e["key"])
    return [f"autoral “explica” sem evidencia_porque literal (≥ 5 palavras copiadas do card que mostram o porquê): {pend[:5]}"] if pend else []


AUTORAL_MAX = 0.50  # F-20261127-CLAUDE-01: deck-modelo 70 Choque e CIVD tem 37 autorais em 75 cards (49%); a 85 saiu com 56/75


def _n_cards(e):
    return len(e.get("cards") or []) or 1


def a1_proporcao_autoral(run, plan):
    """Davi (27/11, deck 85): “autorais ficaram fora do padrão dos exemplares, ficou com falta de anking e excesso de autoral e deck
    ficou incompleto”. Conta os cards do deck da aula: próprios (AnKing, MCAT, referência, autoral) + associadas, que desde 27/11 moram
    no deck novo. Autoral acima de AUTORAL_MAX reprova: o AnKing a serviço da aula carrega o volume (GUIA-4 §2)."""
    aut = sum(_n_cards(e) for e in plan.get("entries", []) if e.get("origin") == "Autoral")
    tot = sum(_n_cards(e) for e in plan.get("entries", [])) + sum(int(x.get("n_cards") or 1) for x in (plan.get("compartilhados") or {}).values())
    if tot and aut / tot > AUTORAL_MAX:
        return [f"autoral em {aut} de {tot} cards do deck ({aut / tot:.0%} > {AUTORAL_MAX:.0%}; modelo 70: 49%): trocar por AnKing da seção ou associada puxada o autoral que diz o mesmo"]
    return []


def montagem(run, plan, anki=None):
    """Pendências v21 da etapa 4 (lista vazia = verde)."""
    if not aplica(run):
        return []
    return (b1_busca_por_item(run) + s1_secoes_sugeridas(run) + b2_decisoes(run, plan, anki) + p1_porque_no_card(run, plan) + o1_organizadores(run, plan)
            + a1_proporcao_autoral(run, plan))


def revisao(run, plan):
    return r1_explica_provado(run, plan) if aplica(run) else []
