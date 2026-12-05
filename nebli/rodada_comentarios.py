"""Rodada de comentários em sete passos, com gate (F-20261101-CLAUDE-04).

Davi (01/11): "aprende a sempre ler os comentários seguindo o seguinte passo a passo: ver os novos / reavaliar cards
com problemas similares / pensar porque teve aquele problema / pensar como não ter mais esse problema de forma
definitiva, mesmo em outra conversa (no geral com gates + indicações precisas e exemplos) / anotar nos exemplares,
anti-exemplares e guia / corrigir os cards todos com problema, seja comentário seja comando / aplicar tudo de volta".

    python3 -m nebli.rodada_comentarios abrir <pasta>      # passo 1: pendências vivas → <pasta>/RODADA.json
    python3 -m nebli.rodada_comentarios verificar <pasta>  # gate dos passos 2–7 (lê o Anki)

Pendência = comentário com fala de Davi depois do último CORRIGIDO (crítica) ou VISTO (elogio aprendido), tag `NEBLI::comando::*` ou bandeira vermelha.
Para cada item, RODADA.json registra:
  similares   {"busca": como procurou, "nids": [inspecionados], "corrigidos": [com o mesmo defeito, corrigidos]}
  causa       por que o card teve o problema (≥ 40 caracteres)
  prevencao   {"gate": função em nebli/ que agora reprova, ou "nao_mecanizavel": motivo; "indicacao": regra precisa
              escrita no GUIA-1; "exemplo": antes → depois}
  anotado     o nid aparece no GUIA-2 (elogio/X) ou GUIA-3 (erro), e a indicação no GUIA-1
  corrigido   true, ou "pendente: motivo" (pedido de interface que depende de reinício)
Itens da mesma família podem repetir causa e prevenção ("familia": nome). O passo 7 (aplicar) é conferido no vivo:
comentário termina em CORRIGIDO, tag de comando removida, bandeira vermelha devolvida, e "sync": true.

Pipeline v19 (F-20261112-CLAUDE-03, F-20261112-CODEX-01: "nos comentários, se atém bem aos exemplares"):
  leitura     antes de corrigir, `python3 -m nebli.leitura registrar <pasta>` com aprendizados próprios; o MODELOS-AUTORAL.md
              registrado tem de ser a versão de quando a rodada abriu (ou a atual)
  anotado     vale nid/indicação no MODELOS-AUTORAL.md (regra principal) além dos GUIA-1/2/3 (histórico)
  reescrito   true/false em todo item corrigido; quando true: "modelo": {"tipo": "T<n>", "nid": Modelo elogiado da §T<n>}
              e "tab": "atual" (conferido no vivo) ou "pendente: motivo"
Pendência também = Tab marcado como ruim (tecla do add-on) cujo card ainda existe e cuja explicação não mudou.

20/11 (Davi): rodadas abertas com "varredura_lateral": 1 exigem `criterio_lateral` por item, a varredura persistente
(`nebli.varredura_lateral fila|registrar`, até 3 verificações por nota) e a seção da rodada no APRENDIZADO-REVISOR.md
(feedback ao revisor consultivo, ≥ 3 lições). Defeito lateral não corrigido vai em "varredura_pendentes": {nid: motivo}.
"""
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
GUIAS = {g: RAIZ / "flashcards" / "projeto" / f"{g}.md" for g in ("GUIA-1-REGRAS", "GUIA-2-EXEMPLARES", "GUIA-3-ANTI")}
COMANDO = "NEBLI::comando::"
DESTAQUES = COMANDO + "destaques::"
_CORR = re.compile(r"\b(?:CORRIGIDO|VISTO)[ \t]*,?[ \t]*\d{1,2}[ \t]*[,/][ \t]*\d{1,2}[ \t]*[,/][ \t]*\d{2,4}[ \t]*\.?(?:[ \t]*\((?:Claude|Codex)\)[^\n.]*(?:\.|(?=\n)|$))?", re.I)


def _clean(s):
    import html
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def fala_pendente(comentario):
    """Texto de Davi depois do último CORRIGIDO (vazio = nada pendente)."""
    import html
    texto = re.sub(r'<br\s*/?>|</(?:div|p)>', '\n', comentario or '', flags=re.I)
    texto = html.unescape(re.sub(r'<[^>]+>', ' ', texto))
    partes = _CORR.split(texto)
    return _clean(partes[-1]).strip(" .") if partes else ""


def pendencias(A):
    itens = {}
    # O campo identifica o fluxo NEBLI mesmo quando a nota foi movida para reserva.
    nids = A("findNotes", query='NEBLI_Comentario:_*')
    for i in range(0, len(nids), 500):
        for n in A("notesInfo", notes=nids[i:i + 500]):
            f = fala_pendente(n["fields"].get("NEBLI_Comentario", {}).get("value", ""))
            if f:
                itens[n["noteId"]] = {"nid": n["noteId"], "tipos": ["comentario"], "fala": f}
    cmd = A("findNotes", query=f'"deck:NEBLI*" "tag:{COMANDO}*"')
    for n in A("notesInfo", notes=cmd) if cmd else []:
        tags = [t[len(COMANDO):] for t in n["tags"] if t.startswith(COMANDO) and "::" not in t[len(COMANDO):]]
        if not tags:
            continue
        it = itens.setdefault(n["noteId"], {"nid": n["noteId"], "tipos": [], "fala": ""})
        it["tipos"].append("comando:" + ",".join(tags))
    marcados = A("findNotes", query=f'"tag:{DESTAQUES}*"')
    for n in A("notesInfo", notes=marcados) if marcados else []:
        marks = []
        for tag in n["tags"]:
            match = re.fullmatch(rf"{re.escape(DESTAQUES)}(\d+)::(\d+)", tag, re.I)
            if match:
                cid, did = map(int, match.groups())
                marks.append({"cid": cid, "did": did, "tag": tag})
        if marks:
            it = itens.setdefault(n["noteId"], {"nid": n["noteId"], "tipos": [], "fala": ""})
            it["tipos"].append("comando:destaques")
            it["destaques"] = marks
    red = A("findCards", query='"deck:NEBLI*" flag:1')
    for c in A("cardsInfo", cards=red) if red else []:
        it = itens.setdefault(c["note"], {"nid": c["note"], "tipos": [], "fala": ""})
        if "bandeira-vermelha" not in it["tipos"]:
            it["tipos"].append("bandeira-vermelha")
    for cid, nid in _tabs_ruins(A):
        it = itens.setdefault(nid, {"nid": nid, "tipos": [], "fala": ""})
        if "tab-ruim" not in it["tipos"]:
            it["tipos"].append("tab-ruim")
    return itens


def decks_destaques(A, itens):
    """Inventário exato do deck de origem, inclusive suspensos e cards em filtrado."""
    dids = {mark["did"] for it in itens for mark in it.get("destaques", ())}
    if not dids:
        return {}
    nomes = {did: nome for nome, did in A("deckNamesAndIds").items()}
    saida = {}
    for did in sorted(dids):
        nome, atual = nomes.get(did), did
        if nome is None:
            # Renomear/mover pode eliminar o deck registrado na marcação. Só
            # recuperamos a origem quando TODOS os cards marcados ainda existem
            # e agora pertencem ao mesmo deck; nunca aceitar inventário vazio.
            cids = {m["cid"] for it in itens for m in it.get("destaques", ()) if m["did"] == did}
            destinos = A("getDecks", cards=sorted(cids)) if cids else {}
            if len(destinos) == 1 and set(next(iter(destinos.values()))) == cids:
                candidato = next(iter(destinos))
                atual = next((i for i, n in nomes.items() if n == candidato), None)
                if atual is not None:
                    nome = candidato
        saida[str(did)] = {"nome": nome, "did_atual": atual if nome else None,
                           "cards": sorted(set(A("findCards", query=f"did:{atual}"))) if nome else [],
                           "exemplares": [], "avaliados": {}}
    return saida


def problemas_destaques(A, itens, registro):
    """Uma revisão comum ou uma amostra não encerram a marcação Shift."""
    encerrados = [it for it in itens if it.get("corrigido") is True and it.get("destaques")]
    if not encerrados:
        return []
    erros = []
    from nebli.explicacoes import liked_cards
    gostados = {int(evento["card"]) for evento in liked_cards(verbose=False)}
    for did, deck in decks_destaques(A, encerrados).items():
        feito = registro.get(did, {})
        if deck["nome"] is None:
            erros.append(f"{did}: deck de origem indisponível")
            continue
        if not gostados.intersection(feito.get("exemplares", ())):
            erros.append(f"{did}: falta exemplar real marcado com X/gostei")
        avaliados = feito.get("avaliados", {})
        esperados = set(deck["cards"]) | {m["cid"] for it in encerrados for m in it["destaques"]
                                        if str(m["did"]) == did}
        faltam = []
        for cid in sorted(esperados):
            p = avaliados.get(str(cid), {})
            if p.get("veredito") not in ("bom", "corrigido") or len(p.get("evidencia", "").strip()) < 15:
                faltam.append(cid)
        if faltam:
            erros.append(f"{did}: {len(faltam)} card(s) sem revisão de destaques, incluindo {faltam[:5]}")
    return erros


def _tabs_ruins(A):
    """[(card, nota)] dos Tabs marcados como ruins ainda na mesma explicação, só de cards que existem."""
    try:
        import contextlib, io
        from nebli import explicacoes
        with contextlib.redirect_stdout(io.StringIO()):
            ev = explicacoes.bad_tabs()
    except Exception:
        return []
    cids = [int(e["card"]) for e in ev]
    vivos = {c["cardId"]: c["note"] for c in (A("cardsInfo", cards=cids) if cids else []) if c and c.get("cardId")}
    return [(c, vivos[c]) for c in cids if c in vivos]


MODELOS = RAIZ / "flashcards" / "projeto" / "MODELOS-AUTORAL.md"


def _sha(p):
    import hashlib
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ""


def abrir(pasta, A):
    pasta = Path(pasta); pasta.mkdir(parents=True, exist_ok=True)
    itens = pendencias(A)
    for nid, it in itens.items():
        n = A("notesInfo", notes=[nid])[0]
        it["antes_campos"] = {nome: campo["value"] for nome, campo in n["fields"].items()}
        it["cards_antes"] = sorted(n["cards"])  # 03/12: irmão recriado pelo Anki aparece como card fora desta lista
        it["feedback_original"] = it["antes_campos"].get("NEBLI_Comentario", "")
        it["card"] = _clean(n["fields"].get("Text", n["fields"].get("Front", {"value": ""}))["value"])[:300]
        it["aula"] = next((t[7:] for t in n["tags"] if t.startswith("NEBLI::2026-")), "")
        it.update({"familia": "", "similares": {"busca": "", "nids": [], "corrigidos": []}, "causa": "",
                   "prevencao": {"gate": "", "nao_mecanizavel": "", "indicacao": "", "exemplo": ""}, "corrigido": False,
                   "reescrito": None, "modelo": {"tipo": "", "nid": ""}, "tab": "",
                   "criterio_lateral": {"texto": "", "dimensao": ""}})
    r = {"aberta_em": datetime.now(timezone.utc).isoformat(), "banco": 1, "modelos_sha256": _sha(MODELOS),
         "itens": [itens[k] for k in sorted(itens)], "sync": False,
         "varredura_lateral": 1, "varredura_pendentes": {}, "fechamento": 1}
    from nebli.fechamento_comentarios import marcar_reincidencias  # Davi, 03/12: remarcação = reincidência
    marcar_reincidencias(pasta, itens)
    decks = decks_destaques(A, itens.values())
    if decks:
        r["decks_destaques"] = decks
    (pasta / "RODADA.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    return len(itens)


def _gates_existentes():
    nomes = set()
    for p in (RAIZ / "nebli").glob("*.py"):
        defs = set(re.findall(r"(?m)^def (\w+)", p.read_text(encoding="utf-8")))
        nomes |= defs | {f"{p.stem}.{d}" for d in defs}
    return nomes


def verificar(pasta, A):
    pasta = Path(pasta)
    try:
        r = json.loads((pasta / "RODADA.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return [("[duro] passo 1: RODADA.json aberto por `nebli.rodada_comentarios abrir`", False)]
    itens = {int(i["nid"]): i for i in r.get("itens", [])}
    guia = {k: p.read_text(encoding="utf-8") if p.exists() else "" for k, p in GUIAS.items()}
    modelos_txt = MODELOS.read_text(encoding="utf-8") if MODELOS.exists() else ""
    from nebli.gates import modelos_por_tipo
    tipos = modelos_por_tipo(modelos_txt)
    gates = _gates_existentes()
    out, por_passo = [], {k: [] for k in range(2, 8)}
    v19 = "modelos_sha256" in r  # rodadas abertas antes de 12/11 seguem o contrato antigo
    if itens and v19:  # rodada vazia não corrige card, não exige leitura
        out.append(_leitura(pasta, r))
    sem_modelo, tab_conferir = [], {}
    from nebli import banco_exemplares as exemplares
    do_banco = exemplares.nids() if r.get("banco") else set()
    for nid, it in itens.items():
        s = it.get("similares") or {}
        if len(str(s.get("busca", "")).strip()) < 15 or not s.get("nids"):
            por_passo[2].append(nid)
        novo = bool(r.get("banco"))  # 04/12: causa, prevenção e anotação viram a família no banco de exemplares
        if not novo and len(str(it.get("causa", "")).strip()) < 40:
            por_passo[3].append(nid)
        pv = it.get("prevencao") or {}
        mecan = pv.get("gate") in gates or len(str(pv.get("nao_mecanizavel", "")).strip()) >= 40
        if not novo and (not mecan or len(str(pv.get("indicacao", "")).strip()) < 30 or len(str(pv.get("exemplo", "")).strip()) < 20):
            por_passo[4].append(nid)
        ind = str(pv.get("indicacao", "")).strip()[:60]
        if not novo and (str(nid) not in guia["GUIA-2-EXEMPLARES"] + guia["GUIA-3-ANTI"] + modelos_txt
                or (ind and ind not in guia["GUIA-1-REGRAS"] + modelos_txt)):
            por_passo[5].append(nid)
        if it.get("corrigido") is not True and not str(it.get("corrigido", "")).startswith("pendente:"):
            por_passo[6].append(nid)
        if it.get("corrigido") is True and v19:
            mo = it.get("modelo") or {}
            if it.get("reescrito") not in (True, False):
                sem_modelo.append(nid)
            elif it["reescrito"]:
                if (str(mo.get("nid", "")) not in do_banco) if novo else (str(mo.get("nid", "")) not in tipos.get(str(mo.get("tipo", "")), set())):
                    sem_modelo.append(nid)
                tab = str(it.get("tab", ""))
                if tab == "atual":
                    tab_conferir[nid] = True
                elif not tab.startswith("pendente:"):
                    sem_modelo.append(nid)
    # passo 7, no vivo: o que foi dado como corrigido não continua pendente
    vivos = pendencias(A)
    for nid, it in itens.items():
        if it.get("corrigido") is True and nid in vivos:
            por_passo[7].append(nid)
    novos = sorted(set(vivos) - set(itens))
    rot = {2: "reavaliou cards com problema similar (busca + nids inspecionados)",
           3: "pensou por que teve o problema (causa)",
           4: "prevenção definitiva: gate existente (ou motivo de não ser mecanizável) + indicação precisa + exemplo",
           5: "anotou nos exemplares/anti-exemplares (nid no GUIA-2/3) e a indicação no GUIA-1",
           6: "corrigiu todos os cards com problema, de comentário ou comando",
           7: "aplicou de volta: nada dado como corrigido segue pendente no Anki"}
    out.append((f"[duro] passo 1: todas as pendências vivas estão na rodada" + (f": novas {novos[:6]}" if novos else ""), not novos))
    if r.get("banco"):
        for k in (3, 4, 5):
            rot.pop(k)
        pb = exemplares.gate_rodada(pasta, r)
        out.append(("[duro] a rodada alimentou o banco de exemplares: cada família com regra, poucos casos novos, cartilha refeita"
                    + (f": {pb[:3]}" if pb else ""), not pb))
    for k in rot:
        out.append((f"[duro] passo {k}: {rot[k]}" + (f": faltam {por_passo[k][:6]}" if por_passo[k] else ""), not por_passo[k]))
    if v19:
        out.append(("[duro] passo 6 (v19): card reescrito é filho de um Modelo elogiado do seu tipo (modelo.tipo/nid da §Tn do "
                "MODELOS-AUTORAL) e tem Tab atual ou pendência declarada; todo corrigido diz se foi reescrito"
                    + (f": faltam {sem_modelo[:6]}" if sem_modelo else ""), not sem_modelo))
    if tab_conferir:
        try:
            from nebli import explicacoes
            q = "nid:" + ",".join(str(n) for n in tab_conferir)
            c = explicacoes.cobertura(q, call=A)
            ruim = {k: v for k, v in c.items() if k != "atual" and v}
        except Exception as e:  # sem base do Tab não há como provar "atual"
            ruim = {"erro": str(e)[:80]}
        out.append(("[duro] passo 7 (v19): Tab dos cards reescritos atual no vivo" + (f": {ruim}" if ruim else ""), not ruim))
    if r.get('revisao_feedback') == 1 or r.get('banco'):
        from nebli.revisao_feedback import conferir, comandos_cumpridos
        erros = []
        corrigidos = [i for i in itens.values() if i.get('corrigido') is True]
        notas = {n['noteId']: n for n in A('notesInfo', notes=[i['nid'] for i in corrigidos])} if corrigidos else {}
        for it in corrigidos:
            n = notas.get(it['nid']) or {}
            campos = {k: v['value'] for k, v in n.get('fields', {}).items() if k in ('Text', 'Extra')}
            problemas = conferir(campos, it.get('revisao_feedback')) if r.get('revisao_feedback') == 1 and campos and it.get('reescrito') else []
            evidencia = it.get('comandos_evidencias') or {}
            comandos = [c for t in it['tipos'] if t.startswith('comando:') for c in t[8:].split(',')]
            depois = {k: v['value'] for k, v in n.get('fields', {}).items()}
            problemas += comandos_cumpridos(it.get('antes_campos') or {}, depois, comandos, evidencia)
            from nebli.revisao_feedback import imagens_perdidas
            problemas += imagens_perdidas(it.get('antes_campos') or {}, depois, evidencia)
            if problemas:
                erros.append(f"{it['nid']}: {problemas[0]}")
        out.append(('[duro] escrita/negrito/unicidade e cumprimento dos comandos conferidos na versão final' + (f': {erros[:6]}' if erros else ''), not erros))
    try:  # 28/11: o CSS dos modelos Kenhub/IO no vivo passa na trava de tamanho (zoom de 60% de Davi)
        from nebli.kenhub import tamanho
        probs = tamanho.verificar_vivo(A)
        out.append(("[duro] CSS dos modelos Kenhub/IO no vivo com figura de altura explícita (zoom 60%)" + (f": {probs[:2]}" if probs else ""), not probs))
    except ImportError:
        pass
    if any(it.get("destaques") and it.get("corrigido") is True for it in itens.values()):
        erros = problemas_destaques(A, itens.values(), r.get("decks_destaques", {}))
        out.append(("[duro] Shift: revisão de destaques do deck inteiro, com exemplares gostei"
                    + (f": {erros[:5]}" if erros else ""), not erros))
    if r.get("varredura_lateral") == 1 and itens:
        # Davi, 20/11: cards próximos com o mesmo erro, até 3 verificações por nota, fila guardada entre sessões.
        from nebli.varredura_lateral import problemas as _varredura
        pv = _varredura(pasta, r)
        out.append(("[duro] varredura lateral: critério por item, mesma aula dos comentados verificada, defeitos corrigidos "
                    "ou pendentes com motivo (nebli.varredura_lateral)" + (f": {pv[:3]}" if pv else ""), not pv))
        # Davi, 20/11: "sempre dar feedback ao revisor consultivo do pipeline de criação de deck".
        from nebli.revisao_profunda import problemas_aprendizado
        apr = RAIZ / "flashcards" / "projeto" / "APRENDIZADO-REVISOR.md"
        pa = [] if r.get("banco") else problemas_aprendizado(apr.read_text(encoding="utf-8") if apr.exists() else "", pasta.name)
        out.append(("[duro] feedback ao revisor consultivo: seção desta rodada no APRENDIZADO-REVISOR.md com ≥ 3 lições "
                    "(dimensão; chave)" + (f": {pa[0]}" if pa else ""), not pa))
    if r.get("fechamento") == 1 and itens:
        # Davi, 03/12: evidência junto da proposta, reincidência explicada, irmãos preservados, relatório por nota/deck.
        from nebli.fechamento_comentarios import problemas as _fech
        pf = _fech(pasta, r, A)
        out.append(("[duro] fechamento: reincidência explicada, imagem com alvo e melhora, nenhum irmão novo não "
                    "declarado, FECHAMENTO.md por nota e por deck" + (f": {pf[:4]}" if pf else ""), not pf))
    out.append(("[duro] passo 7: sincronizado depois da escrita (\"sync\": true)", r.get("sync") is True or not itens))
    return out


def _leitura(pasta, r):
    """F-20261112-CLAUDE-03: MODELOS-AUTORAL lido inteiro NESTA rodada (nebli.leitura registrar <pasta>), na versão de quando a
    rodada abriu ou na atual (o passo 5 pode reescrevê-lo), com ≥ 2 aprendizados próprios."""
    rot = "[duro] leitura v19: MODELOS-AUTORAL.md lido nesta rodada (nebli.leitura registrar <pasta>, ≥ 2 aprendizados)"
    try:
        d = json.loads((pasta / "exemplares-lidos.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return (rot + ": exemplares-lidos.json ausente", False)
    if r.get("banco"):
        ok = "flashcards/exemplares/CARTILHA.md" in (d.get("leitura_sha256") or {})
        return ("[duro] leitura: CARTILHA registrada nesta rodada (nebli.leitura registrar <pasta>)", ok)
    rel = "flashcards/projeto/MODELOS-AUTORAL.md"
    lido = (d.get("leitura_sha256") or {}).get(rel, "")
    apr = [a for a in (d.get("leitura_aprendizados") or {}).get(rel, []) if len(str(a).strip()) >= 50]
    ok = bool(lido) and lido in {r.get("modelos_sha256"), _sha(MODELOS)} and len(apr) >= 2
    return (rot + ("" if ok else ": versão lida ≠ vigente ou aprendizados < 2"), ok)


def _vazio(v):
    """Campo ausente ou só com valores vazios (o Codex abre a rodada com dicts em branco)."""
    if isinstance(v, dict):
        return all(_vazio(x) for x in v.values())
    if isinstance(v, list):
        return not v
    return not str(v or "").strip()


CAMPOS_FAMILIA = ("causa", "prevencao", "criterio_lateral", "modelo", "anti", "similares")


def familias(pasta):
    """Davi, 26/11: “gastou mt token atoa, sem realmente compreender o problema […] prioriza deixar como os bons exemplares”.
    O diagnóstico é da FAMÍLIA de defeito, não do item: escrito uma vez em `<pasta>/familias.json`
    ({"<familia>": {"nids": [...], "causa", "prevencao", "criterio_lateral", "modelo": {"tipo","nid"}, "anti": "<nid>"}})
    e copiado aqui para cada item da família. Campo que o item já tem (caso particular) não é sobrescrito."""
    pasta = Path(pasta)
    r = json.loads((pasta / "RODADA.json").read_text(encoding="utf-8"))
    fams = json.loads((pasta / "familias.json").read_text(encoding="utf-8"))
    por_nid = {int(i["nid"]): i for i in r.get("itens", [])}
    n, sem = 0, set(por_nid)
    for nome, f in fams.items():
        for nid in f.get("nids", []):
            it = por_nid.get(int(nid))
            if it is None:
                continue
            sem.discard(int(nid))
            it["familia"] = nome
            for k in CAMPOS_FAMILIA:
                if f.get(k) and _vazio(it.get(k)):
                    it[k] = f[k]; n += 1
    (pasta / "RODADA.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    return n, sorted(sem)


def main(argv=None):
    a = argv if argv is not None else sys.argv[1:]
    if len(a) == 2 and a[0] == "familias":
        n, sem = familias(a[1])
        print(f"{n} campo(s) copiados das famílias; itens sem família: {sem[:10]}{' …' if len(sem) > 10 else ''}")
        return 1 if sem else 0
    if len(a) != 2 or a[0] not in ("abrir", "verificar"):
        print(__doc__); return 2
    from nebli.decks import Anki
    A = Anki()
    if a[0] == "abrir":
        print(f"{abrir(a[1], A)} pendência(s) → {Path(a[1]) / 'RODADA.json'}"); return 0
    falhas = 0
    for nome, ok in verificar(a[1], A):
        print(("OK   " if ok else "FALHA ") + nome); falhas += not ok
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
