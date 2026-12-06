"""Pipeline v22 (04/12/2026, F-20261204-CLAUDE-01/02): cinco travas no que importa; o resto vira aviso para o revisor.

Davi (04/12): “vamos reduzir o pipeline […] sem perder qualidade […] garante que vai ter mais destaque o que importa e menos o que não
importa”; “Não quero que tenha limite do tamanho. Também quero que o card King realmente entre como é […] a lacuna e o negrito não
precisa ser justificado. O que precisa realmente é que tenha e que seja de boa qualidade, sempre comparado com os exemplares.”

    1 fontes     leitura curta registrada; todo arquivo da aula lido ou descartado
    2 lista      tudo da aula, página a página, feita antes da busca (correção posterior = `nebli.lista emendar`)
    3 cobertura  todo item com card e com busca; seções HY do tema listadas
    4 forma      SÓ autoral: lacuna, negrito, idioma, resposta escondida, figura certa e legível
    5 entrega    um revisor comparando com exemplares do banco, sem pendência; (pós) Anki igual ao plano

Sai: decisão obrigatória por achado da busca, similaridade que força card, REVISAO-AUTORAIS/cobertura.tsv/porque_no_card/
evidencia_porque, análise escrita por lacuna e por negrito, reprovação de forma em cópia, segundo revisor.
Corridas v20/v21 seguem nos gates delas (`gates_v20`), que desviam para cá quando a corrida é v22.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from nebli import gates_v20 as v20

RAIZ = Path(__file__).resolve().parents[1]
LEITURA = ("MEMORY.md", "flashcards/exemplares/CARTILHA.md", "flashcards/projeto/EXECUCAO-DECK-AULA.md")
CLOZE = re.compile(r"\{\{c\d+::((?:(?!\}\}).)*?)\}\}", re.S)


def aplica(run, plan=None):
    if int((plan or {}).get("pipeline_versao") or 0) >= 22:
        return True
    run = Path(run)
    if int((v20._json(run / "lista.json") or {}).get("pipeline") or 0) >= 22:
        return True
    from nebli.etapa import versao
    return versao(run) >= 22


def _autorais(plan):
    return [e for e in plan.get("entries", []) if e.get("origin") == "Autoral"]


def _res(rotulo, pend):
    return (rotulo + (f": {pend[:5]}" if pend else ""), not pend)


# 1 ─ fontes
def g1_fontes(run):
    d = v20._json(Path(run) / "exemplares-lidos.json") or {}
    lidos = d.get("leitura_sha256") or {}
    pend = [f"{r} não registrado (python3 -m nebli.leitura registrar <corrida>)" for r in LEITURA if r not in lidos]
    ok_fontes = v20.g2_fontes(run)
    if ok_fontes[1] is not True:
        pend.append(ok_fontes[0])
    return _res("[1] leitura curta registrada e fontes amplas, todo arquivo decidido", pend)


# 2 ─ lista
def g2_lista(run):
    lab, ok = v20.g3_lista(run)
    return (lab.replace("[3]", "[2]"), ok)


# 3 ─ cobertura
def hy_da_varredura(run):
    """(pendências, {HY 1–3 das seções do tema})."""
    run = Path(run)
    v = v20._json(run / "busca" / "varredura-anking.json") or {}
    secoes = set(v.get("secoes") or [])
    if not secoes:
        return ["busca/varredura-anking.json sem 'secoes' do tema"], set()
    arquivos = {}
    log = run / "busca" / "secoes.jsonl"
    if log.exists():
        for linha in log.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(linha)
            except ValueError:
                continue
            arquivos[r.get("tag")] = r.get("arquivo")
    pend, hy = [], {}
    for t in sorted(secoes):
        arq = arquivos.get(t)
        if not arq or not (run / arq).exists():
            pend.append(f"seção do tema sem listagem de `nebli.semantica secoes`: {t[-60:]}")
            continue
        for linha in (run / arq).read_text(encoding="utf-8").splitlines()[1:]:
            partes = linha.split(" ", 2)
            if len(partes) >= 2 and partes[0].isdigit() and partes[1] in v20.HY_PUXAR:
                hy[partes[0]] = linha
    return pend, hy


def hy_fora(run, plan):
    _, hy = hy_da_varredura(run)
    no_plano = {str(e.get("src")) for e in plan.get("entries", [])}
    for n, v in (plan.get("compartilhados") or {}).items():
        no_plano |= {str(n), str(v.get("source_nid"))}
    return [linha for nid, linha in (hy or {}).items() if nid not in no_plano]


def buscas_pendentes(run):
    from nebli import gates_v21
    pend = list(gates_v21.b1_busca_por_item(run))
    chaves = {str(c.get("chave", "")) for c in gates_v21.consultas(run)}
    for em in v20._json(Path(run) / "etapas" / "emendas.json") or []:
        faltam = [i for i in em.get("rebuscar", []) if not any(k.startswith(f"{i}:e{em['n']}") for k in chaves)]
        if faltam:
            pend.append(f"emenda {em['n']}: rebuscar só os itens mudados (chave \"{faltam[0]}:e{em['n']}=…\"): {faltam[:6]}")
    return pend


def g3_cobertura(run, plan):
    pend = []
    lab, ok = v20.g4_cumprida(run, plan)
    if ok is not True:
        pend.append(lab)
    d = v20._json(Path(run) / "lista.json") or {}
    validos = {i.get("id") for i in d.get("itens", []) if not str(i.get("fora", "")).strip()}
    for k, ids in v20._itens_card(plan).items():
        if not ids or set(ids) - validos:
            pend.append(f"{k} sem item válido da aula")
    pend += buscas_pendentes(run)
    pend += hy_da_varredura(run)[0]
    return _res("[3] cobertura: todo item da aula com card e com busca; seções HY do tema listadas", pend)


# 4 ─ forma, só autoral
def forma_autoral(entry):
    from nebli.lint_cards import check_v21_destaques, check_v9, check_v10_feedback
    f = entry.get("fields") or {}
    texto = f.get("Text") or ""
    out = []
    corpos = CLOZE.findall(texto)
    if not corpos:
        return ["sem lacuna"]
    if len(re.findall(r"\{\{c\d+::", texto)) != len(corpos):
        out.append("lacuna mal fechada")
    out += [m for n, m in check_v21_destaques(texto) if n == "dura"]
    fora = v20._txt(CLOZE.sub(" ", texto)).lower()
    for c in corpos:
        r = v20._txt(c.split("::")[0]).lower()
        if len(r) > 3 and re.search(r"\b" + re.escape(r) + r"\b", fora):
            out.append(f"resposta visível na frente ({r[:30]})")
    out += [m for n, m in check_v10_feedback(texto) if n == "dura" and "genérica" in m]
    return out


def g4_forma(run, plan):
    from nebli import lint_cards
    from nebli.gates import imagens_legiveis, cores_rubrica
    pend = [f"{e['key']}: {m[:70]}" for e in _autorais(plan) for m in forma_autoral(e)]
    pend += lint_cards.idioma_problemas(plan)
    pend += [lab for lab, ok in cores_rubrica(plan) if ok is not True]
    so_autoral = dict(plan, entries=_autorais(plan))
    pend += [lab for lab, ok in imagens_legiveis(run, so_autoral) if ok is not True]
    d = v20._json(Path(run) / "lista.json") or {}
    visuais = {i.get("id") for i in d.get("itens", []) if i.get("tipo") == "T6"}
    for e in plan.get("entries", []):
        if set(e.get("itens") or []) & visuais and "<img" not in json.dumps(e.get("fields", {})):
            pend.append(f"{e['key']}: item visual (T6) sem figura")
    pend += [f"figura repetida {s.rsplit('/', 1)[-1][:40]} em {ks[:3]}" for s, ks in v20.figuras_repetidas(plan).items()]
    pend += v20.figura_sem_lamina(run, plan)
    return _res("[4] forma do autoral: lacuna, negrito, resposta escondida, idioma, cor, figura certa e legível", pend)


# avisos: não travam; o revisor lê e o relato conta
def avisos(run, plan):
    from nebli import gates_v21
    from nebli.gates import inducao_clozes
    run = Path(run)
    out = []
    if not plan.get("entries"):
        return out
    aut = _autorais(plan)
    if dispensa(run, plan):
        out.append("revisão dispensada por Davi: cards desta instalação sem parecer final")
    if v20.media_autorais(plan) > v20.MEDIA_MAX:
        out.append(f"média de {v20.media_autorais(plan):.0f} palavras por autoral (referência ≤ {v20.MEDIA_MAX})")
    out += [m.replace("trocar por", "ver se há como trocar por") for m in gates_v21.a1_proporcao_autoral(run, plan)]
    for f in (v20.g9_duplicata(plan), v20.g10_foco(run, plan)):
        if f[1] is not True:
            out.append(f[0])
    out += gates_v21.o1_organizadores(run, plan)
    out += [lab for lab, ok in inducao_clozes(plan) if ok is not True]
    from nebli.verificador_casos import forma_das_lacunas
    longos = [f"{e['key']}: {p[:60]}" for e in aut for p in (forma_das_lacunas(e, True, v21=True) or [])]
    if longos:
        out.append(f"forma a olhar em {len(longos)} ponto(s): {longos[:6]}")
    from nebli.lint_cards import avisos_destaque
    destaque = [f"{e['key']}: {m[:90]}" for e in aut for m in avisos_destaque((e.get("fields") or {}).get("Text", ""))]
    if destaque:
        out.append(f"destaque a olhar em {len(destaque)} ponto(s) (o revisor decide a pista): {destaque[:6]}")
    fora = hy_fora(run, plan)
    if fora:
        (run / "busca" / "hy-fora.txt").write_text("\n".join(fora) + "\n", encoding="utf-8")
        out.append(f"{len(fora)} AnKing HY das seções do tema fora do deck (entra por padrão: conferir busca/hy-fora.txt)")
    return out


# 5 ─ entrega
def dispensa(run, plan):
    """Davi pode mandar instalar sem o parecer. Vale só com a fala literal dele, amarrada ao plano exato; não é parecer e aparece como aviso."""
    d = v20._json(Path(run) / "dispensa-revisao.json") or {}
    ok = d.get("quem") == "Davi" and len(str(d.get("fala", "")).strip()) >= 8 and d.get("plan_hash") == plan.get("selection_hash")
    return d if ok else None


def g5_revisao(run, plan):
    d = dispensa(run, plan)
    if d:
        return (f"[5] revisão DISPENSADA por Davi em {d.get('data')} (sem parecer; não é card revisado)", True)
    from nebli import banco_exemplares as exemplares
    r = v20._json(Path(run) / "revisao.json") or {}
    pend = []
    if r.get("plan_hash_final") != plan.get("selection_hash"):
        pend.append("revisao.json não corresponde ao plano atual")
    rev = r.get("revisor") or {}
    if not (rev.get("identidade") and rev.get("execucao")):
        pend.append("revisor sem identidade/execução")
    if not isinstance(r.get("completude"), list):
        pend.append("revisor não respondeu se falta algo da aula ('completude': lista, vazia se nada)")
    cards = {c.get("key"): c for c in r.get("cards", [])}
    conhecidos = {n for n, _, _ in exemplares.auditados()}
    for e in _autorais(plan):
        c = cards.get(e["key"])
        if not c or c.get("veredito") not in ("ok", "corrigir"):
            pend.append(f"{e['key']} sem veredito (ok|corrigir)")
        elif str(c.get("exemplar")) not in conhecidos:
            pend.append(f"{e['key']}: sem 'exemplar' (Modelo ou Anti auditado) com que foi comparado")
        elif c.get("profundidade") not in ("explica", "descreve"):
            pend.append(f"{e['key']} sem profundidade (explica|descreve)")
        elif c["profundidade"] == "descreve" and len(str(c.get("resolucao", "")).strip()) < 10:
            pend.append(f"{e['key']} descritivo sem correção")
    abertos = [p.get("key") or p.get("item") for p in r.get("cards", []) + (r.get("completude") or [])
               if p.get("veredito") in ("corrigir", "falta") and len(str(p.get("resolucao", "")).strip()) < 10]
    if abertos:
        pend.append(f"apontamentos sem resolução: {abertos[:4]}")
    return _res("[5] revisor único comparou com os exemplares, conferiu a completude e não deixou pendência", pend)


ETAPAS = (
    ("1 fontes", "leitura curta e fontes decididas", lambda run, plan: [g1_fontes(run)]),
    ("2 lista", "tudo da aula, página a página, antes da busca", lambda run, plan: [g2_lista(run)]),
    ("3-4 montagem", "cobertura da aula e forma dos autorais", lambda run, plan: [g3_cobertura(run, plan), g4_forma(run, plan)]),
    ("5 revisão", "um revisor contra os exemplares", lambda run, plan: [g5_revisao(run, plan)]),
)
# `exigir(antes_de)` usa a numeração do v20 (2 fontes, 3 lista, 4 montagem, 5 revisão, 6 instalar)
_ANTES = {2: 0, 3: 1, 4: 2, 5: 3, 6: 4}


def exigir(run, antes_de, plan=None, acao=""):
    run = Path(run)
    if plan is None:
        plan = v20._json(run / "plan.json") or {"entries": []}
    falhas = []
    for nome, _, f in ETAPAS[: _ANTES.get(antes_de, 4)]:
        falhas += [f"etapa {nome}: {lab}" for lab, ok in f(run, plan) if ok is not True]
    if falhas:
        raise SystemExit(f"{acao or 'passo'} recusado: etapas anteriores incompletas\n  " + "\n  ".join(falhas[:8]))


def situacao(run):
    run = Path(run)
    plan = v20._json(run / "plan.json") or {"entries": []}
    for nome, oque, f in ETAPAS:
        res = f(run, plan)
        ok = all(o is True for _, o in res)
        print(f"{'✓' if ok else '✗'} {nome}: {oque}")
        for lab, o in res:
            if o is not True:
                print(f"    {lab[:220]}")
        if not ok:
            break
    for a in avisos(run, plan):
        print(f"  aviso: {a[:220]}")
    if not ok:
        print(f"→ próxima coisa a fazer: etapa {nome}")
        return 1
    print("→ verde: python3 apply.py, conferência final, relato")
    return 0


def verificar(run, plan, fase="pre", com_anki=True):
    from nebli.gates import plan_checks_frentes, live_checks
    run = Path(run)
    out = [g1_fontes(run), g2_lista(run), g3_cobertura(run, plan), g4_forma(run, plan), g5_revisao(run, plan)]
    out += plan_checks_frentes(run, plan)
    from nebli import estruturas
    if estruturas.aplica(plan):
        if com_anki:
            from nebli.decks import Anki
            out.append(estruturas.gate(run, plan, Anki(), estruturas._fora_do_spec(run)))
        else:
            rel = v20._json(run / "estruturas.json") or {}
            ok = rel.get("selection_hash") == plan.get("selection_hash") and not rel.get("faltando")
            out.append(("[duro] estruturas das fontes no deck (nebli.estruturas verificar)", ok))
    if fase == "pos":
        if not com_anki:
            out.append(("[5] instalado = plano: conferir com o Anki aberto", None))
        else:
            falhas = [lab for lab, ok in live_checks(plan, run) if ok is not True]
            falhas += v20.conferencia_final(run)
            from nebli.decks import Anki
            from nebli.puxar_suspensos import fora_do_deck
            fora, susp = fora_do_deck(Anki(), plan)
            if fora or susp:
                falhas.append(f"associadas fora do deck {fora[:4]} ou suspensas {susp[:4]}")
            out.append(_res("[5] instalado = plano e nada da aula sem card na conferência final", falhas))
    for a in avisos(run, plan):
        print("aviso:", a[:220])
    return out
