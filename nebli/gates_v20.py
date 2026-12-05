"""Os 12 gates do pipeline v20 (reforma de 12/11/2026, F-20261112-CLAUDE-03/06).

“simplificar o pipeline é deixá-lo mais simples e direcionado para o objetivo: gerar o deck como já especifiquei, não ficar cumprindo
metazinha”. Cada gate trava um erro que Davi já apontou; nenhum confere formulário. Corridas com PIPELINE_VERSAO >= 20 usam só estes
(mais os das frentes: relatório AnKing, UC07, UC19, correções vigentes, Only_Step_2); corridas antigas seguem pelos gates da versão delas.

    python3 -m nebli.gates <corrida> [--sem-anki]     # escolhe v20 sozinho pelo plan.json
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
LEITURA = ("MEMORY.md", "flashcards/projeto/MODELOS-AUTORAL.md", "flashcards/projeto/GUIA-4-AULA.md",
           "flashcards/projeto/EXECUCAO-DECK-AULA.md")
CLINICA = re.compile(r"\b(treat(?:ed|ment|s)?|therap(?:y|ies)|drug of choice|first[- ]line|management|prophyla\w*|dos(?:e|ing)|"
                     r"presents? with|presenting|patients?|symptoms?|diagnos\w*|most common cause|epidemiolog\w*|prevalen\w*|"
                     r"inciden\w*|risk factors?|prognos\w*|mortality|IV drug users?|demographic|age group|elderly|pregnan\w*)\b", re.I)
CLOZE = re.compile(r"\{\{c\d+::(.*?)\}\}", re.S)


# 20/11 (consolidação pedida por Davi: “consolide bem essas coisas como etapas funcionais do pipeline”): três regras que só
# existiam no texto viram trava, para corrida cuja lista foi congelada a partir deste instante (as entregues não reabrem).
CORTE_20_11 = 1795167815
CORTE_FIGURA_LAMINA = 1795280000  # 20/11 noite: figura declara a lâmina de origem (erro da UC03 82)
MEDIA_MAX = 45  # palavras por autoral, frente + verso, média do deck (F-20261115-CLAUDE-01: “média grande de cards grandes”)


def _nova(run, corte=CORTE_20_11):
    meta = _json(Path(run) / "etapas" / "lista-congelada.meta.json") or {}
    return meta.get("em", 0) >= corte


def figura_sem_lamina(run, plan):
    """F-20261120-CLAUDE-14: na UC03 82 oito de onze cards ficaram com figura de outra lâmina, porque as
    imagens foram renderizadas por número sem ninguém abrir o arquivo. O gate de largura mede pixels, não
    assunto. Aqui cada figura declara em `imagens-vistas.json` a lâmina de onde saiu, e a lâmina declarada
    tem de bater com a evidência (Slide N) do card que a usa — declarar é o ato de ter olhado."""
    vistas = _json(Path(run) / "imagens-vistas.json") or {}
    pend = []
    for e in plan.get("entries", []):
        if e.get("origin") != "Autoral":
            continue
        campos = " ".join(str(v) for v in (e.get("fields") or {}).values())
        usadas = re.findall(r'<img[^>]*src="([^"]+)"', campos)
        if not usadas:
            continue
        slide = re.search(r"\d+", str(e.get("evid") or ""))
        slide = int(slide.group()) if slide else None
        for src in usadas:
            nome = src.rsplit("/", 1)[-1]
            if (vistas.get(nome) or {}).get("origem") == "acervo":  # 04/12: mídia do acervo não vem de lâmina; foi vista e descrita
                continue
            lam = (vistas.get(nome) or {}).get("lamina")
            if lam is None:
                pend.append(f"{e['key']}: {nome[:34]} sem lâmina declarada em imagens-vistas.json")
            elif slide is not None and int(lam) != slide:
                pend.append(f"{e['key']}: figura da lâmina {lam}, card do slide {slide}")
    return pend


def _palavras(h):
    h = re.sub(r"<img[^>]*>", " ", str(h or ""))
    h = re.sub(r"\{\{c\d+::(.*?)(?:::[^}]*)?\}\}", r"\1", h, flags=re.S)
    return len(_txt(h).split())


def media_autorais(plan):
    au = [e for e in plan.get("entries", []) if e.get("origin") == "Autoral"]
    if not au:
        return 0.0
    f = lambda e: (e.get("fields") or {})
    return sum(_palavras(f(e).get("Text", "")) + _palavras(f(e).get("Extra", "")) for e in au) / len(au)


def figuras_repetidas(plan):
    """Mesma figura (arquivo) em dois autorais do deck = imagem repetida (GUIA-4 §3b.5; 1794495621569). Recorte diferente da
    mesma base é outro arquivo e passa; repetição pedida declara `figura_repetida_ok` com o ganho."""
    uso = {}
    for e in plan.get("entries", []):
        if e.get("origin") != "Autoral" or e.get("figura_repetida_ok"):
            continue
        for src in set(re.findall(r'<img[^>]*src="([^"]+)"', json.dumps(e.get("fields", {})).replace('\\"', '"'))):
            uso.setdefault(src, []).append(e["key"])
    return {s: ks for s, ks in uso.items() if len(ks) > 1}


def conferencia_final(run):
    """Conferência final registrada (F-20261112-CLAUDE-12): deck vivo lido contra lâminas e lista, nada da aula sem card."""
    c = _json(Path(run) / "conferencia-final.json")
    if not isinstance(c, dict):
        return ["conferencia-final.json ausente (ler o deck vivo com as associadas contra lâminas e lista)"]
    pend = []
    if not str(c.get("veredito", "")).strip():
        pend.append("conferencia-final.json sem 'veredito'")
    if "itens_sem_card" not in c:
        pend.append("conferencia-final.json sem 'itens_sem_card'")
    elif c["itens_sem_card"]:
        pend.append(f"itens da aula sem card na conferência final: {list(c['itens_sem_card'])[:4]}")
    return pend


def _json(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _txt(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", str(h or ""))).strip()


def _frente(e):
    f = e.get("fields") or {}
    return f.get("Text") or f.get("Front") or f.get("Nome PT") or ""


def _itens_card(plan):
    """{chave_do_card: [ids de itens]} para entradas e associados."""
    out = {e["key"]: list(e.get("itens") or []) for e in plan.get("entries", [])}
    out.update({f"sh-{n}": list(v.get("itens") or []) for n, v in (plan.get("compartilhados") or {}).items()})
    return out


# 1 ─ leitura nesta conversa
def g1_leitura(run):
    from nebli.gates import aprendizados_copiados, ultimo_feedback
    d = _json(Path(run) / "exemplares-lidos.json") or {}
    sha, aps = d.get("leitura_sha256") or {}, d.get("leitura_aprendizados") or {}
    pend = [f"{r} não lido na versão vigente" for r in LEITURA if sha.get(r) != _sha(RAIZ / r)]
    pend += [f"{r}: < 2 aprendizados próprios" for r in LEITURA if sum(len(str(x).strip()) >= 50 for x in aps.get(r, [])) < 2]
    pend += aprendizados_copiados(run, aps)
    if d.get("feedbacks_lidos_ate") != ultimo_feedback():
        pend.append(f"FEEDBACKS não lidas até {ultimo_feedback()}")
    return ("[1] leitura inteira nesta conversa (MEMORY, MODELOS-AUTORAL, GUIA-4, pipeline; aprendizados próprios)" + (f": {pend[:3]}" if pend else ""), not pend)


# 2 ─ fontes amplas, Drive pessoal primeiro
def g2_fontes(run):
    run = Path(run)
    d = _json(run / "fontes.json")
    if not d or "arquivos" not in d:
        return ("[2] fontes amplas: fontes.json do nebli.fontes ausente", False)
    pend = []
    onde = " ".join(b.get("onde", "") for b in d.get("buscas", []))
    for alvo in ("drive pessoal: pasta da aula", "drive pessoal: provas", "drive da turma: pasta da aula"):
        if alvo not in onde:
            pend.append(f"busca não feita: {alvo}")
    if not d.get("slides") or not (run / str(d.get("slides"))).exists():
        pend.append("sem lâmina (UC01: aula sem lâmina não é feita)")
    busca = d.get("busca_uc") or {}
    achados = {a["arquivo"] for a in busca.get("achados", [])}
    if len(busca.get("termos", [])) < 3:
        pend.append("busca_uc ausente (python3 -m nebli.fontes buscar <corrida> ≥ 3 termos da aula)")
    for a in d["arquivos"]:
        est = a.get("estado")
        if est == "lido":
            t = a.get("texto")
            if not t or not ((run / t).exists() or (RAIZ / t).exists()):
                pend.append(f"{a['id']} lido sem texto extraído")
        elif est == "descartado":
            if len(str(a.get("motivo", "")).strip()) < 20:
                pend.append(f"{a['id']} descartado sem motivo")
        elif a.get("categoria") in ("prova", "uc") and busca and a["id"] not in achados:
            continue  # coberto pela busca registrada na UC inteira
        else:
            pend.append(f"{a['id']} ({Path(str(a.get('original'))).name[:35]}) sem decisão: lido ou descartado")
    for f in achados:
        a = next((x for x in d["arquivos"] if x["id"] == f), None)
        if a and a.get("estado") not in ("lido", "descartado"):
            pend.append(f"{f} tem trecho da aula (busca_uc) e não foi lido")
    ref = d.get("referencia") or {}
    if not (len(str(ref.get("livro", ""))) >= 3 and len(str(ref.get("secao", ""))) >= 3):
        pend.append("referência da aula (livro + seção) não declarada; se não souber, perguntar a Davi")
    return ("[2] fontes amplas: Drive pessoal, provas, turma, banco e bibliografia procurados; todo arquivo decidido" + (f": {pend[:4]}" if pend else ""), not pend)


# 3 ─ lista completa e congelada antes da busca
def g3_lista(run):
    from nebli import lista
    run = Path(run)
    pend = lista.problemas(run)
    if lista.exige_v3(run):  # 26/11 (F-20261126-CLAUDE-01): “planejamento pré deck (que deve ser um .md por pipeline, sempre, com gate)”
        erro_md = lista.planejamento_ok(run)
        if erro_md:
            pend.append(erro_md)
    meta = _json(run / "etapas" / "lista-congelada.meta.json")
    cong = run / "etapas" / "lista-congelada.json"
    if not meta or not cong.exists() or _sha(cong) != meta.get("sha256"):
        pend.append("lista não congelada (python3 -m nebli.lista congelar <corrida>) antes da busca")
    else:
        busca = [p for p in (run / "busca").rglob("*") if p.is_file()] if (run / "busca").is_dir() else []
        cedo = [p.name for p in busca if p.stat().st_mtime < meta["em"]]
        if cedo:
            pend.append(f"busca feita antes de congelar a lista: {cedo[:2]}")
    return ("[3] lista do que tem que ser sabido, de todas as fontes, completa e congelada antes da busca" + (f": {pend[:4]}" if pend else ""), not pend)


# 4 ─ lista cumprida
def g4_cumprida(run, plan):
    from nebli import lista
    d = _json(Path(run) / "lista.json") or {}
    cong = lista.congelada(run) or {"itens": []}
    atual = {i.get("id"): i for i in d.get("itens", [])}
    usos = {}
    for k, ids in _itens_card(plan).items():
        for i in ids:
            usos.setdefault(i, []).append(k)
    pend = []
    for c in cong.get("itens", []):
        a = atual.get(c.get("id"))
        if a is None or (a.get("fonte"), str(a.get("ref")), a.get("saber")) != (c.get("fonte"), str(c.get("ref")), c.get("saber")):
            pend.append(f"item congelado {c.get('id')} sumiu ou mudou")
    for i in d.get("itens", []):
        fora = str(i.get("fora", "")).strip()
        if fora:
            if i.get("fonte") in ("prova", "exercicio") and not lista.fora_valido(fora):
                pend.append(f"{i['id']} ({i.get('fonte')}) fora sem ser de outra aula nem assunto não dado")
        elif not usos.get(i.get("id")):
            pend.append(f"{i['id']} sem card que o faça lembrar")
    return ("[4] todo item da lista termina em card (prova/exercício só sai por outra aula ou assunto não dado; item congelado não some)" + (f": {pend[:5]}" if pend else ""), not pend)


# 5 ─ AnKing a serviço da aula
def g5_anking(run, plan):
    d = _json(Path(run) / "lista.json") or {}
    validos = {i.get("id") for i in d.get("itens", []) if not str(i.get("fora", "")).strip()}
    pend = []
    for k, ids in _itens_card(plan).items():
        if not ids:
            pend.append(f"{k} sem item da aula")
        elif set(ids) - validos:
            pend.append(f"{k}: item inexistente {sorted(set(ids) - validos)[:2]}")
    for e in plan.get("entries", []):
        if e.get("origin") == "Autoral" and len(str(e.get("lacuna", "")).strip()) < 30:
            pend.append(f"{e['key']} autoral sem 'lacuna' (busca do item em AnKing e acervos sem card que sirva)")
    from nebli import lista as _lista
    if _lista.exige_v2(run, d):
        pend += varredura_anking(run, plan)
    return ("[5] AnKing a serviço da aula: todo card aponta o item que faz lembrar; autoral só com lacuna registrada; HY das seções do tema decidido" + (f": {pend[:5]}" if pend else ""), not pend)


HY_PUXAR = ("1-HighYield", "2-RelativelyHighYield", "3-HighYield-temporary")


def _anki_ou_nada():
    """AnkiConnect, se o Anki estiver aberto (para conferir motivos que dependem de decks/tags); senão None (a trava reprova)."""
    try:
        from nebli.busca_acervos import call
        call("version")
        return call
    except Exception:
        return None


# 13 ─ v21 (26/11): busca ampla por item, decisão verificada, porquê no card, organizador das listas
def g13_busca_v21(run, plan):
    from nebli import gates_v21
    pend = gates_v21.montagem(run, plan, _anki_ou_nada()) if gates_v21.aplica(run) else []
    return ("[13] busca ampla (todo item em AnKing + todos os acervos), toda decisão sustentada pelo texto, porquê da lista no autoral, "
            "organizador das listas" + (f": {pend[:4]}" if pend else ""), not pend)


def varredura_anking(run, plan):
    """F-20261116-CLAUDE-03 (“pode puxar mais anking hy tbm”): nas seções do recurso que cobrem o tema da aula
    (`busca/varredura-anking.json` › `secoes`), todo card HY 1–3 listado por `nebli.semantica secoes` tem decisão:
    "entra" (e está no plano) ou "fora: <motivo>" (clínica/conduta, outra aula, repete, Only_Step_2). Entrar é o padrão."""
    run = Path(run)
    v = _json(run / "busca" / "varredura-anking.json")
    if not v:
        return ["busca/varredura-anking.json ausente (seções do tema e decisão de cada HY 1–3)"]
    secoes = set(v.get("secoes") or [])
    if not secoes:
        return ["varredura-anking.json sem 'secoes' do tema"]
    arquivos = {}
    log = run / "busca" / "secoes.jsonl"
    if log.exists():
        for linha in log.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(linha)
            except ValueError:
                continue
            arquivos[r.get("tag")] = r.get("arquivo")
    pend = []
    hy = set()
    for t in sorted(secoes):
        arq = arquivos.get(t)
        if not arq or not (run / arq).exists():
            pend.append(f"seção do tema sem listagem de `nebli.semantica secoes`: {t[-60:]}")
            continue
        for linha in (run / arq).read_text(encoding="utf-8").splitlines()[1:]:
            partes = linha.split(" ", 2)
            if len(partes) >= 2 and partes[0].isdigit() and partes[1] in HY_PUXAR:
                hy.add(partes[0])
    dec = {str(k): str(x).strip() for k, x in (v.get("decisoes") or {}).items()}
    no_plano = {str(e.get("src")) for e in plan.get("entries", []) if e.get("origin") != "Autoral"}
    no_plano |= {str(n) for n in (plan.get("compartilhados") or {})}
    sem = sorted(hy - set(dec))
    if sem:
        pend.append(f"{len(sem)} HY das seções do tema sem decisão: {sem[:4]}")
    for nid in sorted(hy & set(dec)):
        x = dec[nid]
        if x == "entra":
            if nid not in no_plano:
                pend.append(f"HY {nid} marcado 'entra' e ausente do plano")
        elif not (x.lower().startswith("fora:") and len(x) >= 20):
            pend.append(f"HY {nid}: decisão inválida (\"entra\" ou \"fora: motivo\")")
    return pend


# 6 ─ autoral filho de modelo elogiado
def g6_modelo(run, plan):
    from nebli.gates import modelos_citados
    r = modelos_citados(run, plan)
    return ("[6] " + r[0][0].replace("[duro] ", ""), r[0][1]) if r else ("[6] autoral filho de modelo", True)


# 7 ─ forma do card
def g7_forma(run, plan):
    from nebli import lint_cards
    from nebli.gates import inducao_clozes, cores_rubrica
    from nebli.verificador_casos import forma_das_lacunas
    pend = []
    if (Path(run) / "plan.json").exists():  # antes do build a etapa 4 ainda nem começou; o gate 4 já cobra o plano
        for key, _t, _x, issues in lint_cards.from_plan(Path(run) / "plan.json"):
            pend += [f"{key}: {m[:60]}" for nivel, m in issues if nivel == "dura"]
    for e in plan.get("entries", []):
        v21 = int(plan.get("pipeline_versao") or 1) >= 21  # 26/11: resposta em negrito dentro da lacuna é o padrão aprovado
        pend += [f"{e['key']}: {p[:60]}" for p in (forma_das_lacunas(e, e.get("origin") == "Autoral", v21=v21) or [])]
    pend += [lab for lab, ok in inducao_clozes(plan) + cores_rubrica(plan) if ok is not True]
    pend += lint_cards.idioma_problemas(plan)  # 27/11: anatomia sempre com frente em português
    from nebli.qualidade_comentarios import verso_com_hifen  # F-20261116-CLAUDE-01
    for e in plan.get("entries", []):
        if e.get("origin") == "Autoral" and verso_com_hifen((e.get("fields") or {}).get("Extra", "")):
            pend.append(f"{e['key']}: verso com hífen no início da linha")
    from nebli.qualidade_comentarios import linha_nebli_em_anking  # F-20261120-CLAUDE-12
    for e in plan.get("entries", []):
        if _nova(run) and e.get("origin") != "Autoral":
            pend += [f"{e['key']}: {m}" for m in linha_nebli_em_anking(e.get("extra_add", ""))]
    if _nova(run) and media_autorais(plan) > MEDIA_MAX:  # primeiro da lista: é do deck inteiro, não de um card
        pend.insert(0, f"média de {media_autorais(plan):.1f} palavras por autoral (frente + verso) > {MEDIA_MAX}: encurtar os maiores")
    return ("[7] forma: lacuna curta e única, sem inicial, negrito fora da lacuna, sigla com nome, verso curto, cor pela rubrica" + (f": {pend[:5]}" if pend else ""), not pend)


# 8 ─ imagem
def g8_imagem(run, plan):
    from nebli.gates import imagens_legiveis
    d = _json(Path(run) / "lista.json") or {}
    visuais = {i.get("id") for i in d.get("itens", []) if i.get("tipo") == "T6"}
    pend = [lab for lab, ok in imagens_legiveis(run, plan) if ok is not True]
    for e in plan.get("entries", []):
        if set(e.get("itens") or []) & visuais and "<img" not in json.dumps(e.get("fields", {})):
            pend.append(f"{e['key']}: item visual (T6) sem figura real")
    if _nova(run):
        pend += [f"figura repetida {s.rsplit('/', 1)[-1][:40]} em {ks[:3]}" for s, ks in figuras_repetidas(plan).items()]
    if _nova(run, CORTE_FIGURA_LAMINA):
        pend += figura_sem_lamina(run, plan)
    return ("[8] imagem real, focal, legível a 390 px, sem fonte embaixo; conceito visual com figura" + (f": {pend[:5]}" if pend else ""), not pend)


# 9 ─ sem duplicata
def g9_duplicata(plan):
    vistos, pend = {}, []
    for e in plan.get("entries", []):
        resp = frozenset(_txt(m.split("::")[0]).lower() for m in CLOZE.findall(_frente(e)))
        if not resp:
            continue
        if resp in vistos and not e.get("duplicacao_ok"):
            pend.append(f"{e['key']} repete a resposta de {vistos[resp]}")
        vistos.setdefault(resp, e["key"])
    return ("[9] sem card repetido (mesma resposta só com ganho declarado)" + (f": {pend[:4]}" if pend else ""), not pend)


# 10 ─ peso do princípio e clínica
def g10_foco(run, plan):
    d = _json(Path(run) / "lista.json") or {}
    blocos = {b.get("id"): b for b in d.get("blocos", [])}
    papel_item = {i.get("id"): blocos.get(i.get("bloco"), {}).get("papel") for i in d.get("itens", [])}
    n = {"principio": 0, "exemplo": 0}
    for k, ids in _itens_card(plan).items():
        papeis = {papel_item.get(i) for i in ids}
        if "principio" in papeis:
            n["principio"] += 1
        elif "exemplo" in papeis:
            n["exemplo"] += 1
    pend = []
    if n["exemplo"] > n["principio"]:
        pend.append(f"exemplo ({n['exemplo']}) pesa mais que princípio ({n['principio']})")
    entries = plan.get("entries", [])
    # 12/11 (UC19 02): em aula de farmacologia a dose é o objeto da farmacocinética (ataque, manutenção, fração da dose), não conduta;
    # “dose” sozinha não conta como clínica ali. Tratamento, paciente, idoso etc. continuam contando.
    rx = CLINICA
    # 26/11 (UC03 84): em radioterapia a dose (Gy) é a grandeza física do mecanismo (curva de sobrevida, tolerância, fração), não conduta.
    alvo = (str(plan.get("lesson_id") or plan.get("lesson") or plan.get("deck") or "") + " " + str(d.get("aula", ""))).lower()
    if "farmacologia" in alvo or "radioterapia" in alvo:
        rx = re.compile(CLINICA.pattern.replace(r"dos(?:e|ing)|", r"dosing|dosage|"), re.I)
    clin = [e["key"] for e in entries if rx.search(_txt(_frente(e)))]
    share = len(clin) / max(1, len(entries))
    if not d.get("clinica_e_tema") and share > 0.05:
        pend.append(f"clínica {share:.0%} > 5% (aula de processo): {clin[:4]}")
    return (f"[10] foco na aula: princípio pesa mais que exemplo; clínica ≤ 5% fora de aula clínica (medida: {share:.0%})" + (f": {pend[:3]}" if pend else ""), not pend)


# 11 ─ revisão única
def g11_revisao(run, plan):
    r = _json(Path(run) / "revisao.json") or {}
    pend = []
    if r.get("plan_hash_final") != plan.get("selection_hash"):
        pend.append("revisao.json não corresponde ao plano atual (rever ou registrar as correções e o hash final)")
    rev = r.get("revisor") or {}
    if not (rev.get("identidade") and rev.get("execucao")):
        pend.append("revisor sem identidade/execução rastreável")
    autorais = {e["key"] for e in plan.get("entries", []) if e.get("origin") == "Autoral"}
    vistos = {c.get("key") for c in r.get("cards", [])}
    if autorais - vistos:
        pend.append(f"autorais sem parecer: {sorted(autorais - vistos)[:3]}")
    abertos = [p.get("key") or p.get("item") for p in r.get("cards", []) + r.get("completude", [])
               if p.get("veredito") in ("corrigir", "falta") and len(str(p.get("resolucao", "")).strip()) < 10]
    if abertos:
        pend.append(f"apontamentos sem resolução: {abertos[:4]}")
    from nebli import lista as _lista
    if _lista.exige_v2(run):
        # F-20261116-CLAUDE-03: “pé pra ser mais que realmente explica, quando autoral”; o revisor julga cada autoral
        prof = {c.get("key"): c for c in r.get("cards", []) if c.get("key") in autorais}
        sem = sorted(k for k in autorais if (prof.get(k) or {}).get("profundidade") not in ("explica", "descreve"))
        if sem:
            pend.append(f"autorais sem 'profundidade' (explica|descreve) no parecer: {sem[:3]}")
        rasos = [k for k, c in prof.items() if c.get("profundidade") == "descreve" and len(str(c.get("resolucao", "")).strip()) < 10]
        if rasos:
            pend.append(f"autorais descritivos sem correção: {rasos[:3]}")
    if (_json(Path(run) / 'lista.json') or {}).get('revisao_feedback') == 1:
        from nebli.revisao_feedback import conferir
        cards = {c.get('key'): c for c in r.get('cards', [])}
        for e in plan.get('entries', []):
            if e.get('origin') == 'Autoral':
                campos = {k: v for k, v in (e.get('fields') or {}).items() if k in ('Text', 'Extra')}
                erros = conferir(campos, cards.get(e['key'], {}).get('revisao_feedback'))
                if erros:
                    pend.append(f"{e['key']}: " + '; '.join(erros[:2]))
    from nebli import gates_v21
    pend += gates_v21.revisao(run, plan)  # 26/11: “explica” só com o trecho literal do card que carrega o porquê
    return ("[11] um revisor (completude + qualidade), apontamentos resolvidos, ligado ao plano final" + (f": {pend[:4]}" if pend else ""), not pend)


ETAPAS = (  # F-20261116-CLAUDE-04: “planejamento e revisão sempre no pipeline, que deve ocorrer em etapas”
    ("1 abrir", "leitura inteira registrada", lambda run, plan: [g1_leitura(run)]),
    ("2 fontes", "fontes amplas, todo arquivo decidido", lambda run, plan: [g2_fontes(run)]),
    ("3 planejamento", "lista completa página a página, com porquê, congelada", lambda run, plan: [g3_lista(run)]),
    ("4 montagem", "AnKing HY varrido, cards de todos os itens, forma, foco", lambda run, plan: [
        g4_cumprida(run, plan), g5_anking(run, plan), g6_modelo(run, plan), g7_forma(run, plan), g8_imagem(run, plan),
        g9_duplicata(plan), g10_foco(run, plan), g13_busca_v21(run, plan)]),
    ("5 revisão", "revisor único: completude conferida, profundidade de cada autoral", lambda run, plan: [g11_revisao(run, plan)]),
)


def exigir(run, antes_de, plan=None, acao=""):
    """Recusa `acao` enquanto alguma etapa anterior a `antes_de` (número 2–6) não estiver verde. Chamado pela busca (antes da 4),
    pelo build (antes da 4), pelo revisor_entrada (antes da 5) e pelo apply (antes da 6)."""
    run = Path(run)
    if plan is None:
        plan = _json(run / "plan.json") or {"entries": []}
    from nebli import gates_v22  # 04/12: corrida v22 usa as cinco travas
    if gates_v22.aplica(run, plan):
        return gates_v22.exigir(run, antes_de, plan, acao)
    falhas = []
    for nome, _, f in ETAPAS[: antes_de - 1]:
        falhas += [f"etapa {nome}: {lab}" for lab, ok in f(run, plan) if ok is not True]
    if falhas:
        raise SystemExit(f"{acao or 'passo'} recusado: etapas anteriores incompletas\n  " + "\n  ".join(falhas[:8]))


def situacao(run):
    run = Path(run)
    plan = _json(run / "plan.json") or {"entries": []}
    from nebli import gates_v22
    if gates_v22.aplica(run, plan):
        return gates_v22.situacao(run)
    for nome, oque, f in ETAPAS:
        res = f(run, plan)
        ok = all(o is True for _, o in res)
        print(f"{'✓' if ok else '✗'} {nome}: {oque}")
        for lab, o in res:
            if o is not True:
                print(f"    {lab[:220]}")
        if not ok:
            print(f"→ próxima coisa a fazer: etapa {nome}")
            return 1
    print("→ etapas 1–5 verdes: python3 apply.py, Tabs, conferência final, relato")
    return 0


def verificar(run, plan, fase="pre", com_anki=True):
    """fase 'pre' (antes de instalar) ou 'pos' (depois do apply: inclui o 12)."""
    from nebli.gates import plan_checks_frentes, live_checks
    run = Path(run)
    from nebli import gates_v22
    if gates_v22.aplica(run, plan):
        return gates_v22.verificar(run, plan, fase=fase, com_anki=com_anki)
    out = [g1_leitura(run), g2_fontes(run), g3_lista(run), g4_cumprida(run, plan), g5_anking(run, plan), g6_modelo(run, plan),
           g7_forma(run, plan), g8_imagem(run, plan), g9_duplicata(plan), g10_foco(run, plan), g13_busca_v21(run, plan),
           g11_revisao(run, plan)]
    out += plan_checks_frentes(run, plan)
    # F-20261116-CLAUDE-03: em aula de anatomia, toda estrutura do Kenhub citada nas fontes está no deck ou tem motivo (precisa do Anki aberto)
    from nebli import estruturas
    if estruturas.aplica(plan):
        if com_anki:
            from nebli.decks import Anki
            out.append(estruturas.gate(run, plan, Anki(), estruturas._fora_do_spec(run)))
        else:
            rel = _json(run / "estruturas.json") or {}
            ok = rel.get("selection_hash") == plan.get("selection_hash") and not rel.get("faltando")
            out.append(("[duro F-20261116-CLAUDE-03] estruturas das fontes no deck (rodar python3 -m nebli.estruturas verificar <corrida> com o plano atual)", ok))
    if fase == "pos":
        if com_anki:
            vivos = live_checks(plan, run)
            falhas = [lab for lab, ok in vivos if ok is not True]
            if _nova(run):
                falhas += conferencia_final(run)
            from nebli.decks import Anki
            from nebli.puxar_suspensos import fora_do_deck  # F-20261127-CLAUDE-01: associada mora no deck da aula, dessuspensa
            fora, susp = fora_do_deck(Anki(), plan)
            if fora or susp:
                falhas.append(f"associadas fora do deck {fora[:4]} ou suspensas {susp[:4]} (python3 -m nebli.puxar_suspensos puxar <corrida>)")
            out.append(("[12] instalado = plano (ordem, texto vivo, árvore)" + (f": {falhas[:3]}" if falhas else ""), not falhas))
        else:
            out.append(("[12] instalado = plano: conferir com o Anki aberto (sem --sem-anki)", None))
    return out


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("uso: python3 -m nebli.gates_v20 <corrida>   # mostra a etapa em que a corrida está e o que falta")
        sys.exit(2)
    sys.exit(situacao(sys.argv[1]))
