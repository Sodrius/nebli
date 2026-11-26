"""Roda dentro do Anki, carregado pelo add-on nebli_decks e recarregado quando muda.

A cada tique: com arquivos-trabalho/ANKI-ESCRITA.lock presente, deixa a árvore
NEBLI com os nomes canônicos (quem escreve procura por eles) e não faz mais nada;
sem lock, põe total|dessuspensos|novos disponíveis no nome de cada deck e mantém os decks filtrados
"<ramo>: todos os novos" pedidos em config/anki-decks.json.

Por que filtrado, e fora da árvore NEBLI: no Anki desta coleção o limite diário do
deck de cima (preset NEBLI) vale também quando se clica numa aula ou num filtrado
dentro dela, então nem um limite "Este baralho" maior nem um filtrado aninhado
liberam nada (medido em 25/09). Um filtrado no nível de cima reúne todos os novos
do ramo sem mexer no preset do resto do NEBLI.
"""
from __future__ import annotations

import json
import time
import re
from pathlib import Path

from nebli import rotulos

REPO = Path(__file__).resolve().parents[1]
LOCK = REPO / "arquivos-trabalho" / "ANKI-ESCRITA.lock"
CONFIG = REPO / "config" / "anki-decks.json"
ORDER_ADDED = 5  # DYN_ADDED: novos na ordem em que as aulas foram instaladas
SUFFIX = ": todos os novos"
TRAIN_SUFFIX = ": treino dos novos"
STUDY_SUFFIX = ": estudo para prova"
# Treino: só Fácil (f) tira o card; Bom (d) volta mais tarde na sessão (Davi, 30/09).
TRAIN_DELAYS = {"previewAgainSecs": 60, "previewHardSecs": 600, "previewGoodSecs": 1800}
_delays_failed = set()


def relabel(col, strip, log):
    decks = {d.id: d.name for d in col.decks.all_names_and_ids()}
    home = dict(col.db.all(
        "select case when odid then odid else did end, count() from cards group by 1"))
    home_stats = {did: (available, new) for did, available, new in col.db.all(
        "select case when odid then odid else did end, "
        "sum(case when queue != -1 then 1 else 0 end), "
        "sum(case when type = 0 and queue in (0, -3) then 1 else 0 end) "
        "from cards group by 1")}
    filtered = {did: n for did, n in col.db.all("select did, count() from cards group by did")
                if did in decks and col.decks.is_filtered(did)}
    filtered_stats = {did: (available, new) for did, available, new in col.db.all(
        "select did, sum(case when queue != -1 then 1 else 0 end), "
        "sum(case when type = 0 and queue in (0, -3) then 1 else 0 end) "
        "from cards group by did") if did in filtered}
    steps, conflicts = rotulos.plan(decks, home, filtered, strip=strip,
                                    home_stats=home_stats, filtered_stats=filtered_stats)
    if not strip:
        from nebli.contagem_unica import counts
        ids = [did for did, name in decks.items() if rotulos.in_tree(name)]
        unique = counts(decks, col.db.all(
            "select c.id,c.nid,c.ord,c.did,c.odid,c.queue,c.type,n.tags,'' "  # 12/11: sem n.flds (não usado; pesava a cada tick)
            'from cards c join notes n on n.id=c.nid '
            'where c.did in (' + ','.join(map(str, ids or [0])) + ') '
            'or c.odid in (' + ','.join(map(str, ids or [0])) + ')'), filtered)
        steps = [(did, f"{rotulos.canonical(leaf)} ({'|'.join(map(str, unique[did]))})")
                 for did, leaf in steps]
    for path in conflicts:
        log(f"conflito: mais de um deck com o nome {path}; ramo sem contagem")
    changed = 0
    for did, leaf in steps:
        live = col.decks.get(did)["name"]
        parent, _, current = live.rpartition("::")
        if current == leaf:
            continue
        new = f"{parent}::{leaf}" if parent else leaf
        other = col.decks.id_for_name(new)
        if other and other != did:
            log(f"conflito: {new} já existe; {live} não renomeado")
            continue
        col.decks.rename(did, new)
        changed += 1
    return changed


def filtered_name(branch):
    """Fora da árvore NEBLI: dentro dela o teto diário do preset também limitaria o filtrado."""
    return f"NEBLI · {branch.rsplit('::', 1)[-1]}{SUFFIX}"


def _branch_ids(col, branch):
    return [d.id for d in col.decks.all_names_and_ids()
            if not col.decks.is_filtered(d.id)
            and (rotulos.canonical(d.name) == branch or rotulos.canonical(d.name).startswith(branch + "::"))]


def _filtered_id(col, name):
    return next((d.id for d in col.decks.all_names_and_ids()
                 if col.decks.is_filtered(d.id) and rotulos.canonical(d.name) == name), None)


def train_name(branch):
    return f"NEBLI · {branch.rsplit('::', 1)[-1]}{TRAIN_SUFFIX}"


def _train_delays(col, did, log):
    """Atrasos do treino direto na configuração do filtrado: sem reconstruir, nada volta."""
    deck = col.decks.get(did)
    if did in _delays_failed or all(deck.get(k) == v for k, v in TRAIN_DELAYS.items()):
        return 0
    deck.update(TRAIN_DELAYS)
    col.decks.save(deck)
    saved = col.decks.get(did)
    if not all(saved.get(k) == v for k, v in TRAIN_DELAYS.items()):
        _delays_failed.add(did)
        log(f"atrasos do treino não gravaram em {deck['name']}: conferir versão do Anki")
        return 0
    log(f"atrasos do treino: {deck['name']} (Bom volta em 30 min; só Fácil tira)")
    return 1


def release_new(col, mw, store, log):
    """Filtrados de novos por ramo; encerra os que saíram do config.

    "todos os novos" (liberar_novos) conta para o agendamento e é reconstruído a cada
    tique. "treino dos novos" (treino_novos) é cram sem reagendar: os cards continuam
    novos; é montado uma vez só, e recomeçar o treino ou apagar o deck fica com Davi
    (botão Reconstruir/Excluir do Anki).

    Apagar à mão encerra (Davi, 30/09: "eles devem poder ser deletados a mão"): filtrado
    já criado que sumiu sai do config e não é recriado; os cards já voltaram às aulas.
    """
    config = json.loads(CONFIG.read_text(encoding="utf-8")) if CONFIG.exists() else {}
    wanted = {filtered_name(branch): (branch, True) for branch in config.get("liberar_novos", [])}
    wanted.update({train_name(branch): (branch, False) for branch in config.get("treino_novos", [])})
    state_file = store / "filtrados.json"
    managed = set(json.loads(state_file.read_text(encoding="utf-8"))) if state_file.exists() else set()
    kept = set(managed)
    changed = 0
    for name in sorted(managed - set(wanted)):
        did = _filtered_id(col, name)
        if did:
            col.sched.empty_filtered_deck(did)
            col.decks.remove([did])
            log(f"filtrado encerrado, cards de volta às aulas: {name}")
            changed += 1
        kept.discard(name)
    dropped = []
    for name, (branch, reschedule) in wanted.items():
        if name in managed and _filtered_id(col, name) is None:
            dropped.append((branch, "liberar_novos" if reschedule else "treino_novos"))
            kept.discard(name)
            log(f"filtrado apagado à mão, sai do config e não é recriado: {name}")
            changed += 1
            continue
        if not reschedule and name in managed:
            did = _filtered_id(col, name)
            changed += _train_delays(col, did, log) if did else 0
            continue
        ids = _branch_ids(col, branch)
        if not ids:
            log(f"ramo não encontrado para filtrar: {branch}")
            continue
        did = _filtered_id(col, name)
        pending = col.db.scalar(
            f"select count() from cards where did in ({','.join(map(str, ids))}) and type = 0 and queue = 0")
        if not pending or mw.state == "review":
            continue  # nada a reunir, ou revisão em andamento: não mexer no filtrado agora
        deck = col.sched.get_or_create_filtered_deck(deck_id=did or 0)
        if did is None:
            deck.name = name
        del deck.config.search_terms[:]
        deck.config.search_terms.add(search="(" + " or ".join(f"did:{i}" for i in ids) + ") is:new",
                                     limit=9999, order=ORDER_ADDED)
        deck.config.reschedule = reschedule
        out = col.sched.add_or_update_filtered_deck(deck)
        if not reschedule:
            _train_delays(col, did or out.id, log)
        kept.add(name)
        log(f"filtrado {'criado' if did is None else 'reconstruído'}: {name} ({pending} novos a reunir"
            f"{'' if reschedule else ', sem reagendar'})")
        changed += 1
    if dropped:
        for branch, key in dropped:
            config[key] = [b for b in config.get(key, []) if b != branch]
        CONFIG.write_text(json.dumps(config, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if kept != managed:
        store.mkdir(parents=True, exist_ok=True)
        state_file.write_text(json.dumps(sorted(kept), ensure_ascii=False), encoding="utf-8")
    return changed


def undo_deck_limits(col, store, log):
    """Remove o limite "Este baralho" da primeira versão, que o teto do preset tornava inócuo."""
    old = store / "limites-aplicados.json"
    if not old.exists():
        return 0
    for did in json.loads(old.read_text(encoding="utf-8")):
        deck = col.decks.get(did, default=False)
        if deck and (deck.get("newLimit") is not None or deck.get("newLimitToday") is not None):
            deck["newLimit"] = None
            deck["newLimitToday"] = None
            col.decks.save(deck)
    old.unlink()
    log("limites por deck da primeira versão removidos")
    return 1


def answer_count_request(mw):
    """Conferência para o repositório: quantos novos/aprender/revisar aparecem ao clicar num deck."""
    request = REPO / "arquivos-trabalho" / "anki-contagem-pedido.json"
    if not request.exists():
        return
    name = json.loads(request.read_text(encoding="utf-8"))["deck"]
    col = mw.col
    did = next((d.id for d in col.decks.all_names_and_ids() if rotulos.canonical(d.name) == name), None)
    result = {"deck": name, "encontrado": did is not None}
    if did is not None and mw.state != "review":
        current = col.decks.get_current_id()
        col.decks.select(did)
        result["novos"], result["aprender"], result["revisar"] = col.sched.counts()
        col.decks.select(current)
    request.unlink()
    (REPO / "arquivos-trabalho" / "anki-contagem-resposta.json").write_text(
        json.dumps(result, ensure_ascii=False), encoding="utf-8")



# Estudo completo: desde 05/11 NÃO inclui suspensos (revoga F-20261104-CODEX-04); o registro de suspensão só limpa resíduos antigos.
# F-20261011-CLAUDE-02/03: filtrado com todos os cards do ramo,
# reagendando pelo FSRS (Davi: "reagenda tb"), sem mexer em configuração. Fora da árvore NEBLI, como os outros filtrados.

def study_name(branch):
    return f"NEBLI · {branch.rsplit('::', 1)[-1]}{STUDY_SUFFIX}"


def _study_suspension_path(mw):
    # Perfil local: o registro não deve entrar no Git nem ser compartilhado entre coleções.
    return Path(mw.pm.profileFolder()) / "nebli-estudo-suspensos.json"


def _save_study_suspensions(path, records):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(records), encoding="utf-8")
    temporary.replace(path)


def restore_study_suspensions(mw, log):
    """Restaura suspensão assim que o card sai do estudo, inclusive ao apagar o filtrado."""
    if mw.state == "review" or LOCK.exists():
        return 0
    path = _study_suspension_path(mw)
    if not path.exists():
        return 0
    records = json.loads(path.read_text(encoding="utf-8"))
    returned, missing = [], []
    for cid, fid in records.items():
        row = mw.col.db.first("select did, odid from cards where id=?", int(cid))
        if row is None:
            missing.append(cid)
        elif int(row[0]) != int(fid) or not int(row[1]):
            returned.append(int(cid))
    if returned:
        mw.col.sched.suspend_cards(returned)
        log(f"estudo para prova: suspensão original restaurada em {len(returned)} cards")
    for cid in [str(c) for c in returned] + missing:
        records.pop(cid, None)
    if returned or missing:
        _save_study_suspensions(path, records)
    return len(returned)


def build_selected_study(mw, name, groups, suspended, replace=None):
    """Cria ou recompõe um filtrado independente de IDs exatos, sem abrir o deck."""
    col = mw.col
    ids = [int(cid) for group in groups for cid in group]
    suspended = {int(cid) for cid in suspended}
    if not LOCK.exists() or not name or "::" in name or not 1 <= len(groups) <= 2:
        raise ValueError("É necessária uma janela de escrita, um nome no topo e até dois termos.")
    if not ids or len(ids) != len(set(ids)) or not all(groups) or not suspended <= set(ids):
        raise ValueError("Seleção vazia, repetida ou suspensão fora da seleção.")
    existing = next((d.id for d in col.decks.all_names_and_ids()
                     if d.name.casefold() == name.casefold()), None)
    if existing is not None and (not replace or _filtered_id(col, name) != existing):
        raise ValueError(f"Já existe um deck com o nome {name}.")
    members = set(col.decks.cids(existing)) if existing else set()
    if replace and (existing != replace["id"] or members != set(replace["members"])):
        raise ValueError("O filtrado mudou desde a seleção.")
    old_deck = col.sched.get_or_create_filtered_deck(deck_id=existing) if existing else None

    def query(group):
        return "cid:" + ",".join(str(int(cid)) for cid in group)

    for group in groups:
        if set(col.find_cards(query(group))) != set(map(int, group)):
            raise ValueError("A busca nativa não recuperou todos os IDs pedidos.")
    path = _study_suspension_path(mw)
    records = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    prior_suspended = {int(cid) for cid, fid in records.items() if existing and fid == existing}
    if not prior_suspended <= members or suspended & members != prior_suspended & set(ids):
        raise ValueError("O registro de suspensões do filtrado mudou.")
    outside_records = {cid: fid for cid, fid in records.items() if int(cid) not in prior_suspended}
    if set(map(str, ids)) & outside_records.keys():
        raise ValueError("Há cards desta seleção com restauração de suspensão pendente.")
    for cid in set(ids) | members:
        card = col.get_card(cid)
        in_deck = cid in members
        expected_queue = -1 if cid in suspended and not in_deck else 0
        if bool(card.odid) != in_deck or card.type != 0 or card.reps or card.queue != expected_queue:
            raise ValueError(f"O estado de estudo do card {cid} mudou desde a seleção.")

    deck = col.sched.get_or_create_filtered_deck(deck_id=existing or 0)
    deck.name = name
    del deck.config.search_terms[:]
    for group in groups:
        deck.config.search_terms.add(search=query(group), limit=len(group), order=ORDER_ADDED)
    deck.config.reschedule = True
    dropped_suspensions = prior_suspended - suspended
    added_suspensions = suspended - prior_suspended
    try:
        if suspended or prior_suspended:
            pending = dict.fromkeys(map(str, suspended | prior_suspended), existing or 0)
            _save_study_suspensions(path, {**outside_records, **pending})
        if existing:
            col.sched.empty_filtered_deck(existing)
        if dropped_suspensions:
            col.sched.suspend_cards(sorted(dropped_suspensions))
        if added_suspensions:
            col.sched.unsuspend_cards(sorted(added_suspensions))
        fid = col.sched.add_or_update_filtered_deck(deck).id
        if set(col.decks.cids(fid)) != set(ids):
            raise RuntimeError("Os cards no filtrado diferem dos IDs pedidos.")
        if suspended or prior_suspended:
            _save_study_suspensions(path, {**outside_records, **dict.fromkeys(map(str, suspended), fid)})
    except Exception:
        fid = _filtered_id(col, name)
        if fid is not None:
            col.sched.empty_filtered_deck(fid)
            if old_deck is None:
                col.decks.remove([fid])
        if added_suspensions:
            col.sched.suspend_cards(sorted(added_suspensions))
        if old_deck is not None:
            if dropped_suspensions:
                col.sched.unsuspend_cards(sorted(dropped_suspensions))
            col.sched.add_or_update_filtered_deck(old_deck)
        if suspended or prior_suspended:
            _save_study_suspensions(path, records)
        raise
    return {"nome": name, "id": fid, "cards": len(ids), "suspensos_temporarios": len(suspended)}


def study_deck(col, mw, deck_id, log):
    """Cria ou reconstrói o filtrado de estudo do ramo clicado e abre a visão geral. Devolve (nome, cards)."""
    deck = col.decks.get(deck_id)
    branch = rotulos.canonical(deck["name"])
    ids = _branch_ids(col, branch)
    name = study_name(branch)
    fid = _filtered_id(col, name)
    # Enterrados também ficam fora (05/11): o Anki já os exclui do filtrado; não desenterrar.
    # 05/11 (Davi: "não quero que apareçam os cards suspensos"): suspensos NÃO entram no estudo.
    # Se uma versão anterior deixou cards liberados neste filtrado, esvazia e devolve a suspensão antes de reconstruir.
    if fid is not None and _study_suspension_path(mw).exists():
        try:
            col.sched.empty_filtered_deck(fid)
        except Exception:
            pass
        restore_study_suspensions(mw, log)
    query = "(" + " or ".join(f"did:{i}" for i in ids) + ") -is:suspended -is:buried"
    cards = col.find_cards(query)
    filtered = col.sched.get_or_create_filtered_deck(deck_id=fid or 0)
    if fid is None:
        filtered.name = name
    del filtered.config.search_terms[:]
    # Novos aleatórios; revisões pela prioridade nativa do preset do deck.
    # Termos separados impedem a ordem de criação de dominar os cards antigos.
    filtered.config.search_terms.add(search=f'({query}) is:new',
                                     limit=max(9999, len(cards)), order=1)
    filtered.config.search_terms.add(search=f'({query}) -is:new',
                                     limit=max(9999, len(cards)), order=6)
    filtered.config.reschedule = True
    out = col.sched.add_or_update_filtered_deck(filtered)
    fid = fid or out.id
    col.decks.select(fid)
    log(f"estudo para prova: {name} ({len(cards)} cards, suspensos e enterrados fora, reagenda pelo FSRS)")
    mw.moveToState("overview")
    return name, len(cards)


def recompute_memory(col, deck_id, log):
    """Recalcula o estado de memória FSRS (estabilidade/dificuldade) dos cards revisados do ramo, a partir do histórico."""
    cids = col.decks.cids(deck_id, children=True)
    done = failed = 0
    for cid in cids:
        card = col.get_card(cid)
        if card.type == 0:
            continue
        try:
            state = col.compute_memory_state(cid)
            if failed == 0 and done == 0:
                log(f"memória FSRS: campos {[a for a in dir(state) if not a.startswith('_')]}; card.memory_state={card.memory_state!r}")
            return_state = getattr(state, "state", None) or state
            stability, difficulty = getattr(return_state, "stability", None), getattr(return_state, "difficulty", None)
            if stability is None or difficulty is None:
                continue
            from anki.cards import FSRSMemoryState
            card.memory_state = FSRSMemoryState(stability=stability, difficulty=difficulty)
            col.update_card(card)
            done += 1
        except Exception as exc:  # versão do Anki sem a API ou FSRS desligado
            failed += 1
            if failed == 1:
                log(f"memória FSRS: {type(exc).__name__}: {exc}")
    log(f"memória FSRS recalculada em {done} cards ({failed} falhas)")
    return done, failed


def _memory_for(col, cids, log):
    """Recalcula a memória FSRS de cards específicos a partir do histórico; devolve quantos mudaram."""
    from anki.cards import FSRSMemoryState
    done = 0
    for cid in cids:
        try:
            card = col.get_card(cid)
            state = col.compute_memory_state(cid)
            state = getattr(state, "state", None) or state
            stability, difficulty = getattr(state, "stability", None), getattr(state, "difficulty", None)
            if stability is None or difficulty is None:
                continue
            card.memory_state = FSRSMemoryState(stability=stability, difficulty=difficulty)
            col.update_card(card)
            done += 1
        except Exception as exc:
            log(f"memória FSRS automática: {type(exc).__name__}: {exc}")
            break
    return done


def _selected_study_registry(mw):
    return Path(mw.pm.profileFolder()) / "nebli-estudo-fsrs.json"


def arm_selected_study(mw, deck_id, name, groups, suspended):
    """Guarda o escopo mesmo depois que o Anki apagar o deck filtrado."""
    col = mw.col
    ids = {int(cid) for group in groups for cid in group}
    homes = dict(col.db.all("select id, odid from cards where did=?", deck_id))
    if homes.keys() != ids or not all(homes.values()):
        raise RuntimeError("Não foi possível registrar os decks de origem do filtrado.")
    path = _selected_study_registry(mw)
    registry = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    registry[str(deck_id)] = {
        "nome": name, "origens": homes, "suspensos": sorted(map(int, suspended)),
        "revlog_inicial": col.db.scalar("select max(id) from revlog") or 0,
    }
    _save_study_suspensions(path, registry)


def finalize_deleted_selected_studies(mw, log):
    """Após a exclusão nativa, recalcula somente cards respondidos neste estudo."""
    if mw.state == "review" or LOCK.exists():
        return 0
    path = _selected_study_registry(mw)
    if not path.exists():
        return 0
    registry = json.loads(path.read_text(encoding="utf-8"))
    col = mw.col
    finished = {}
    for key, study in registry.items():
        fid = int(key)
        if col.db.scalar("select 1 from decks where id=?", fid):
            continue
        homes = {int(cid): home for cid, home in study["origens"].items()}
        ids = ",".join(map(str, homes))
        returned = dict(col.db.all(f"select id, did from cards where id in ({ids}) and odid=0"))
        if returned != homes:
            log(f"estudo para prova: retorno ao deck de origem pendente ({study['nome']})")
            continue
        suspended = set(study["suspensos"])
        needs_suspension = sorted(suspended - set(col.db.list(
            f"select id from cards where id in ({ids}) and queue=-1")))
        if needs_suspension:
            col.sched.suspend_cards(needs_suspension)
        reviewed = col.db.list(
            f"select distinct cid from revlog where cid in ({ids}) and id>? and ease>0",
            study["revlog_inicial"],
        )
        done = _memory_for(col, reviewed, log) if reviewed else 0
        if done != len(reviewed):
            continue
        finished[key] = {"nome": study["nome"], "cards": len(homes),
                         "fsrs_recalculados": done, "suspensoes": len(suspended)}
    if finished:
        _save_study_suspensions(path.with_name("nebli-estudo-fsrs-ultimo.json"), finished)
        _save_study_suspensions(path, {key: study for key, study in registry.items() if key not in finished})
        for result in finished.values():
            log(f"estudo encerrado pelo Anki: {result['nome']}; {result['fsrs_recalculados']} memórias FSRS")
    return len(finished)


def close_selected_study(mw, name, deck_id, homes, suspended, log):
    """Devolve os cards de um filtrado por IDs e encerra a sessão de estudo."""
    col = mw.col
    homes = {int(cid): int(home) for cid, home in homes.items()}
    suspended = set(map(int, suspended))
    if not LOCK.exists() or _filtered_id(col, name) != deck_id or not homes or not suspended <= homes.keys():
        raise ValueError("O filtrado ou o manifesto de retorno não confere.")
    members = set(col.decks.cids(deck_id))
    if not members <= homes.keys():
        raise ValueError("O filtrado contém cards fora do manifesto.")
    path = _study_suspension_path(mw)
    records = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    tracked = {int(cid) for cid, fid in records.items() if fid == deck_id}
    if not tracked <= suspended:
        raise ValueError("Há suspensões registradas fora do manifesto.")
    for cid, home in homes.items():
        card = col.get_card(cid)
        if (card.odid if cid in members else card.did) != home or (cid not in members and card.odid):
            raise ValueError(f"O deck de origem do card {cid} mudou.")
    reviewed = sorted(cid for cid in homes if col.db.scalar(
        "select 1 from revlog where cid=? and ease>0 limit 1", cid))
    newly_suspended = {cid for cid in members if col.get_card(cid).queue == -1}
    col.sched.empty_filtered_deck(deck_id)
    if col.decks.cids(deck_id):
        raise RuntimeError("O filtrado não esvaziou.")
    to_suspend = tracked | newly_suspended
    if to_suspend:
        col.sched.suspend_cards(sorted(to_suspend))
    for cid, home in homes.items():
        card = col.get_card(cid)
        if card.did != home or card.odid or (cid in to_suspend and card.queue != -1):
            raise RuntimeError(f"O retorno do card {cid} não confere.")
    done = _memory_for(col, reviewed, log) if reviewed else 0
    if done != len(reviewed):
        raise RuntimeError(f"FSRS recalculado em {done} de {len(reviewed)} cards respondidos.")
    col.decks.remove([deck_id])
    if tracked:
        _save_study_suspensions(path, {cid: fid for cid, fid in records.items() if fid != deck_id})
    log(f"filtrado encerrado: {name}; {len(homes)} cards conferidos, {done} memórias FSRS")
    return {"id": deck_id, "nome": name, "cards": len(homes), "respondidos": len(reviewed),
            "fsrs_recalculados": done, "suspensoes_restauradas": len(tracked)}


def auto_memory(mw, store, log):
    """Depois do "estudar tudo" (F-20261011-CLAUDE-06, Davi: "quero que já recalcule o FSRS sem eu pedir"), fora da revisão:
    recalcula pelo histórico a memória FSRS dos cards respondidos num filtrado de estudo desde a última passada.
    O filtrado já reagenda a cada resposta com o intervalo real decorrido (revisão adiantada conta como adiantada);
    esta passada garante o estado coerente sem clique, mesmo para cards que voltaram às aulas."""
    if mw.state == "review":
        return 0
    col = mw.col
    path = store / "memoria-auto.json"
    try:
        last = json.loads(path.read_text(encoding="utf-8"))["revlog"]
    except Exception:
        last = None
    newest = col.db.scalar("select max(id) from revlog") or 0
    if last is None or newest <= last:
        if last is None:
            store.mkdir(exist_ok=True)
            path.write_text(json.dumps({"revlog": newest}), encoding="utf-8")
        return 0
    study = [d.id for d in col.decks.all_names_and_ids() if d.name.endswith(STUDY_SUFFIX)]
    cids = col.db.list(f"select distinct cid from revlog where id > {int(last)}")
    targets = []
    for cid in cids:
        try:
            card = col.get_card(cid)
        except Exception:
            continue
        # revisões feitas no filtrado de estudo: card ainda nele, ou resposta tipo "filtrado/cram" (type 3) no revlog
        cram = col.db.scalar(f"select count() from revlog where cid={cid} and id>{int(last)} and type=3")
        if card.did in study or cram:
            targets.append(cid)
    done = _memory_for(col, targets, log) if targets else 0
    path.write_text(json.dumps({"revlog": newest}), encoding="utf-8")
    if done:
        log(f"memória FSRS automática: {done} card(s) do estudo para prova")
    return 0


def deck_menu(menu, deck_id, mw, log):
    """Itens no menu de engrenagem do deck (tela de baralhos)."""
    from aqt.utils import tooltip
    menu.addSeparator()

    def study():
        name, n = study_deck(mw.col, mw, deck_id, log)
        tooltip(f"{name}: {n} cards (reagenda pelo FSRS)")

    def memory():
        done, failed = recompute_memory(mw.col, deck_id, log)
        tooltip(f"Memória FSRS recalculada em {done} cards" + (f" ({failed} falhas, ver log)" if failed else ""))

    menu.addAction("NEBLI: estudar tudo deste deck (prova)").triggered.connect(study)
    menu.addAction("NEBLI: recalcular memória FSRS deste deck").triggered.connect(memory)


def capture_interface(mw, data, log):
    """Captura a própria janela Qt sem alterar notas, agenda ou feedback pessoal."""
    from aqt.qt import QTimer
    import sys
    out = Path(data['arquivo']).resolve()
    if not out.is_relative_to((REPO / 'arquivos-trabalho').resolve()):
        raise ValueError('captura deve ficar em arquivos-trabalho')
    out.parent.mkdir(parents=True, exist_ok=True)
    reviewer = getattr(mw, 'reviewer', None)
    card = getattr(reviewer, 'card', None) if mw.state == 'review' else None
    if 'simular_gostei' in data:
        if not card or rotulos.canonical(mw.col.decks.get(card.odid or card.did)['name']) != 'NEBLI Teste gestos':
            raise ValueError('simulação visual só no deck técnico, sem registrar X')
        addon = next(m for m in list(sys.modules.values())
                     if str(getattr(m, '__file__', '')).endswith('nebli_explicacoes/__init__.py'))
        # No teste técnico, executar a função confiável que será carregada no próximo
        # reinício. Trocar o code object conserva as referências já registradas em hooks.
        if data.get('recarregar_funcao_badge'):
            import ast
            source = REPO / 'anki-addon/nebli_explicacoes/__init__.py'
            tree = ast.parse(source.read_text())
            fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == '_show_like_badge')
            namespace = dict(addon.__dict__)
            exec(compile(ast.Module(body=[fn], type_ignores=[]), str(source), 'exec'), namespace)
            addon._show_like_badge.__code__ = namespace['_show_like_badge'].__code__
        original = addon._is_liked
        try:
            addon._is_liked = lambda cid: bool(data['simular_gostei'])
            addon._show_like_badge()
        finally:
            addon._is_liked = original

    def save():
        ok = mw.grab().save(str(out))
        report = {'arquivo': str(out), 'salvo': bool(ok), 'estado': mw.state,
                  'card': card.id if card else None, 'simulacao_visual_sem_feedback': data.get('simular_gostei')}
        def finish(metrics=None):
            report['badge'] = metrics
            out.with_suffix('.json').write_text(json.dumps(report, ensure_ascii=False))
            log(f'captura da interface: {out.name}, salvo={ok}')
        if card:
            reviewer.web.evalWithCallback("""(()=>{const n=document.querySelector('#nebli-like-badge');
                const f=document.querySelector('#_flag, #flag, #flagButton, [data-action=flag], .flagButton');
                if(!n||!f)return {encontrado:false};const a=n.getBoundingClientRect(),b=f.getBoundingClientRect();
                return {encontrado:true,texto:n.textContent,bandeira_visivel:b.width>0&&b.height>0,coracao_visivel:a.x>=0&&a.y>=0&&a.right<=innerWidth+1,gap:b.width>0?b.left-a.right:null,
                        coracao:{x:a.x,y:a.y,width:a.width,height:a.height},
                        bandeira:{x:b.x,y:b.y,width:b.width,height:b.height}};})()""", finish)
        else:
            finish()
    QTimer.singleShot(600, save)


def action_request(mw, log):
    """Gatilho por arquivo para operações locais que precisam da coleção aberta."""
    request = REPO / "arquivos-trabalho" / "anki-acao-pedido.json"
    if not request.exists():
        return
    data = json.loads(request.read_text(encoding="utf-8"))
    if mw.state == "review" and data.get('acao') != 'capturar_interface':
        return
    request.unlink()
    if data.get('acao') == 'capturar_interface':
        capture_interface(mw, data, log)
        return
    col = mw.col
    if data.get("acao") in {"estudar_selecao", "encerrar_selecao"}:
        try:
            if data["acao"] == "encerrar_selecao":
                result = close_selected_study(mw, data["deck"], data["deck_id"], data["origens"],
                                              data["suspensos"], log)
            else:
                result = build_selected_study(mw, data["deck"], data["grupos"], data["suspensos"],
                                              replace=data.get("substituir"))
                if data.get("fsrs_ao_excluir"):
                    arm_selected_study(mw, result["id"], data["deck"], data["grupos"], data["suspensos"])
                    result["fsrs_ao_excluir"] = True
        except Exception as exc:
            result = {"erro": str(exc)}
        result["pedido_id"] = data["pedido_id"]
        (REPO / "arquivos-trabalho" / "anki-acao-resposta.json").write_text(
            json.dumps(result, ensure_ascii=False), encoding="utf-8")
        return
    if data.get('acao') == 'auditar_fila':
        queued = col.sched.get_queued_cards(fetch_limit=10000, intraday_learning_only=False)
        cards = [dict(id=q.card.id, did=q.card.deck_id, tipo=q.card.ctype) for q in queued.cards]
        (REPO/'arquivos-trabalho/farmaco-pipeline-2026-11-11/fila-nativa.json').write_text(json.dumps(cards))
        return
    did = next((d.id for d in col.decks.all_names_and_ids() if rotulos.canonical(d.name) == data.get("deck")), None)
    result = {"pedido": data, "encontrado": did is not None}
    if data["acao"] == "renomear_decks":
        # F-20261019: renomeia o próprio deck, não move cards. IDs, histórico,
        # agendamento, flags e suspensão ficam intactos. O chamador segura o lock.
        pares = data.get("mapeamentos", [])
        atuais = {rotulos.canonical(d.name): d.id for d in col.decks.all_names_and_ids()}
        fontes = {p["de"] for p in pares}
        if len(fontes) != len(pares) or any(p["de"] == p["para"] for p in pares):
            raise ValueError("renomeação de decks inválida ou duplicada")
        ausentes = sorted(fontes - set(atuais))
        conflitos = sorted(p["para"] for p in pares if p["para"] in atuais and atuais[p["para"]] != atuais.get(p["de"]))
        if ausentes or conflitos:
            raise ValueError(f"renomeação recusada; ausentes={ausentes}, conflitos={conflitos}")
        ids = [(atuais[p["de"]], p["de"], p["para"]) for p in pares]
        feitos = []
        for deck_id, antigo, novo in sorted(ids, key=lambda x: x[1].count("::")):
            col.decks.rename(deck_id, novo)
            feitos.append({"id": deck_id, "de": antigo, "para": novo})
        result.update({"encontrado": True, "renomeados": feitos})
        log(f"decks renomeados em lote: {len(feitos)} (IDs preservados)")
        (REPO / "arquivos-trabalho" / "anki-acao-resposta.json").write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
        return
    if data["acao"] == "mover_deck_por_id":
        # 03/11 ("deck de biomol da p3 fugiu"): dois decks P3 com o mesmo nome canônico; o renomeador pula conflito,
        # então o ramo é movido pelo ID para o pai certo. Só o deck muda de lugar; cards, histórico e agendamento ficam.
        filho, pai = col.decks.get(int(data["deck_id"])), col.decks.get(int(data["para_pai_id"]))
        novo = pai["name"] + "::" + filho["name"].split("::")[-1]
        col.decks.rename(filho["id"], novo)
        vazio, apagado = data.get("apagar_vazio_id"), False
        if vazio:
            vazio = int(vazio)
            cards = col.db.scalar("select count() from cards where did=? or odid=?", vazio, vazio)
            if not list(col.decks.children(vazio)) and not cards:
                col.decks.remove([vazio]); apagado = True
        result.update({"encontrado": True, "movido": {"id": filho["id"], "para": novo}, "duplicado_apagado": apagado})
        log(f"deck {filho['id']} movido para {novo}; duplicado apagado={apagado}")
        (REPO / "arquivos-trabalho" / "anki-acao-resposta.json").write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
        return
    if did is not None:
        if data["acao"] == "estudar":
            result["nome"], result["cards"] = study_deck(col, mw, did, log)
        elif data["acao"] == "encerrar":  # esvazia e apaga o filtrado de estudo do ramo; os cards voltam às aulas
            fid = _filtered_id(col, study_name(data["deck"]))
            if fid:
                col.sched.empty_filtered_deck(fid)
                col.decks.remove([fid])
            result["encerrado"] = bool(fid)
        elif data["acao"] == "memoria":
            result["feitos"], result["falhas"] = recompute_memory(col, did, log)
        elif data["acao"] == "reposicionar":  # fila de novos na ordem da aula; AnkiConnect recente recusa escrever `due` (14/10)
            cids = [int(c) for c in data["cards"]]
            col.sched.reposition_new_cards(card_ids=cids, starting_from=int(data["inicio"]), step_size=1,
                                           randomize=False, shift_existing=False)
            result["reposicionados"] = len(cids)
            log(f"fila de novos reposicionada: {data['deck']} ({len(cids)} cards a partir de {data['inicio']})")
        elif data["acao"] == "remover_vazios":  # só cartões pedidos que o Anki confirma vazios (cloze retirado da nota)
            pedidos = {int(c) for c in data["cards"]}
            vazios = [cid for n in col.get_empty_cards().notes for cid in n.card_ids if cid in pedidos]
            if vazios:
                col.remove_cards_and_orphaned_notes(vazios)
            result["removidos"] = vazios
            log(f"cartões vazios removidos: {vazios}")
    (REPO / "arquivos-trabalho" / "anki-acao-resposta.json").write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")


_RELABEL = {}


def tick(mw, store, log):
    # 20/11 (Davi: "só apaga o addon de stats como um todo"): painel de projeção removido; desliga o que ainda estiver
    # registrado na sessão aberta do Anki. Código guardado em arquivo/2026-11-20-projecao-removida/.
    import sys as _sys
    _proj = _sys.modules.get('nebli.projecao_stats')
    if _proj is not None and getattr(_proj, '_registered', False):
        from aqt import gui_hooks
        for _hook, _fn in ((gui_hooks.stats_dialog_will_show, 'attach'), (gui_hooks.webview_did_receive_js_message, 'bridge')):
            try:
                _hook.remove(getattr(_proj, _fn))
            except (ValueError, AttributeError):
                pass
        _proj._registered = False
    browser_setup_open(mw)
    answer_count_request(mw)
    restore_study_suspensions(mw, log)
    action_request(mw, log)
    restore_study_suspensions(mw, log)
    finalize_deleted_selected_studies(mw, log)
    auto_memory(mw, store, log)
    locked = LOCK.exists()
    # 12/11 (Anki lento): relabel varre a tabela de cards; só roda quando a coleção mudou ou a cada 2 min.
    chave = (mw.col.mod, mw.col.db.scalar("select max(id) from revlog"), locked)
    agora = time.time()
    # 26/11 (V desfazia “Rename Deck” em vez da ação de Davi): na revisão, a contagem nos nomes espera; com a escrita
    # travada o nome canônico continua obrigatório (changedeck-nome-canonico), então aí roda mesmo na revisão.
    em_revisao = mw.state == "review" and not locked
    if em_revisao:
        changed = 0
    elif chave != _RELABEL.get("chave") or agora - _RELABEL.get("em", 0) > 120:
        changed = relabel(mw.col, strip=locked, log=log)
        _RELABEL.update(chave=(mw.col.mod, mw.col.db.scalar("select max(id) from revlog"), locked), em=agora)
    else:
        changed = 0
    if not locked and not em_revisao:
        changed += undo_deck_limits(mw.col, store, log)
        changed += release_new(mw.col, mw, store, log)
    if changed and mw.state == "deckBrowser":
        mw.deckBrowser.refresh()
    elif changed and mw.state == "overview":
        mw.overview.refresh()
    return changed


# Coluna "Ordem da aula" no Browser: mostra e ordena pela tag NEBLI::ordem::<curto>-<NN>.

def browser_setup(browser):
    """Enter suspende e Delete/Backspace apagam, só na tabela; as ações nativas conservam seleção, desfazer e atualização.

    Delete (F-20261011-CLAUDE-06, Davi: "quero que o botão de excluir do teclado exclua o card no browse"): apaga a nota
    selecionada como o Ctrl+Delete nativo (desfazer em Editar), e a ordem da aula se renumera (renumber_after_delete).
    """
    from aqt.qt import QKeySequence, Qt
    from nebli import ordem
    if getattr(browser, "_nebli_browser_v4", False):
        return
    table = browser.table
    browser_columns(table._model.columns)
    action = browser.form.actionToggle_Suspend
    action.setShortcuts([QKeySequence("Return"), QKeySequence("Enter")])
    action.setShortcutContext(Qt.ShortcutContext.WidgetWithChildrenShortcut)
    table._view.addAction(action)
    delete = browser.form.actionDelete
    keys = [QKeySequence(k) for k in ("Delete", "Backspace")]
    keys += [k for k in delete.shortcuts() if k.toString() not in ("Del", "Backspace")]
    delete.setShortcuts(keys)
    delete.setShortcutContext(Qt.ShortcutContext.WidgetWithChildrenShortcut)
    table._view.addAction(delete)
    for key in (ordem.KEY, "nebliSuspenso"):
        if table._model.active_column_index(key) is None:
            table._on_column_toggled(True, key)
    if table._state.sort_column in ("noteFld", "noteCrt", "cardDue", "deck", "noteMod", "cardMod", "template"):
        table._state.sort_column = ordem.KEY
        table._state.sort_backwards = False
        table._set_sort_indicator()
        if table._model._items:
            browser.search()
    browser._nebli_browser_v4 = True


def browser_setup_open(mw):
    from aqt import dialogs, gui_hooks
    if not getattr(mw, "_nebli_browser_setup_hook", False):
        # Indireção conserva o hot reload da implementação.
        gui_hooks.browser_will_show.append(lambda browser: browser_setup(browser))
        mw._nebli_browser_setup_hook = True
    entry = dialogs._dialogs.get("Browser")
    if entry and entry[1] is not None:
        browser_setup(entry[1])
        b = entry[1]
        if b.isVisible() and not getattr(b, "_nebli_columns_visible", False):
            header = b.table._view.horizontalHeader()
            for position, (key, width) in enumerate((("nebliOrdem", 165), ("nebliSuspenso", 80))):
                index = b.table._model.active_column_index(key)
                header.showSection(index)
                header.moveSection(header.visualIndex(index), position)
                header.resizeSection(index, width)
            b.table._view.horizontalScrollBar().setValue(0)
            b._nebli_columns_visible = True



def browser_columns(columns):
    from anki.collection import BrowserColumns
    from nebli import ordem
    wanted = dict(
        key=ordem.KEY, cards_mode_label=ordem.LABEL, notes_mode_label=ordem.LABEL,
        sorting_cards=BrowserColumns.SORTING_ASCENDING, sorting_notes=BrowserColumns.SORTING_ASCENDING,
        sorting=BrowserColumns.SORTING_ASCENDING, uneditable=True, alignment=BrowserColumns.ALIGNMENT_START,
        cards_mode_tooltip="Posição do card na sequência da aula", notes_mode_tooltip="Posição da nota na sequência da aula")
    # os campos da coluna mudam entre versões do Anki: usar só os que esta versão tem
    known = BrowserColumns.Column.DESCRIPTOR.fields_by_name
    columns[ordem.KEY] = BrowserColumns.Column(**{k: v for k, v in wanted.items() if k in known})
    wanted.update(key="nebliSuspenso", cards_mode_label="Suspenso", notes_mode_label="Suspensos",
                  sorting_cards=BrowserColumns.SORTING_NONE, sorting_notes=BrowserColumns.SORTING_NONE,
                  sorting=BrowserColumns.SORTING_NONE,
                  cards_mode_tooltip="Suspensão real do card, independente da bandeira",
                  notes_mode_tooltip="Quantidade de cards suspensos nesta nota")
    columns["nebliSuspenso"] = BrowserColumns.Column(**{k: v for k, v in wanted.items() if k in known})


def browser_row(col, item_id, is_note, row, columns):
    from nebli import ordem
    if "nebliSuspenso" in columns:
        if is_note:
            queues = col.db.list("select queue from cards where nid = ?", item_id)
            text = f"{queues.count(-1)}/{len(queues)}" if queues else "—"
        else:
            text = "Sim" if col.db.scalar("select queue from cards where id = ?", item_id) == -1 else "Não"
        row.cells[list(columns).index("nebliSuspenso")].text = text
    if ordem.KEY not in columns:
        return
    nid = item_id if is_note else col.db.scalar("select nid from cards where id = ?", item_id)
    tags = col.db.scalar("select tags from notes where id = ?", nid) or ""
    row.cells[list(columns).index(ordem.KEY)].text = ordem.label(
        tags.split(), getattr(col, "_nebli_browser_order_main", None))


def browser_search(col, ctx):
    """Ordenação própria: o backend não conhece a coluna, então a busca é feita e ordenada aqui."""
    from nebli import ordem
    chave = getattr(ctx.order, "key", None)
    col._nebli_browser_order_main = None
    # O cabeçalho reflete a ordenação real. Um clique noutra coluna é respeitado.
    if chave != ordem.KEY:
        return
    notes_mode = ctx.browser.table.is_notes_mode()
    ids = list(col.find_notes(ctx.search, order=False) if notes_mode else col.find_cards(ctx.search, order=False))
    rows = col.db.all("select n.id, n.tags from notes n" if notes_mode else
                      "select c.id, n.tags, c.ord, n.id from cards c join notes n on n.id = c.nid")
    wanted = set(ids)
    rows = [r for r in rows if r[0] in wanted]
    main = ordem.dominant(r[1].split() for r in rows)
    col._nebli_browser_order_main = main
    def key(r):
        return ordem.sort_key(r[1].split(), main) + ((r[0],) if notes_mode else (r[3], r[2]))
    ctx.ids = [r[0] for r in sorted(rows, key=key, reverse=bool(ctx.reverse))]


# Tela de baralhos (F-20261011-CLAUDE-04/05): nome da aula em negrito, números sem negrito; deck todo suspenso em vermelho.
_DECK_LINK = re.compile(r"(<a[^>]*class=\"?deck\"?[^>]*>)([^<]+?)( \((\d+)(?:\|(\d+)\|(\d+))?\))?(</a>)")


def deck_browser_html(html):
    """Reescreve os links de deck: <b>Nome</b> <span>(total|ativos|novos)</span>; vermelho se ativos == 0 e total > 0."""
    def fix(m):
        name, label, total, active = m.group(2), m.group(3) or "", m.group(4), m.group(5)
        red = total is not None and active is not None and int(total) > 0 and int(active) == 0
        style = ' style="color:#d32f2f"' if red else ""
        lab = f'<span style="font-weight:normal">{label}</span>' if label else ""
        return f"{m.group(1)}<b{style}>{name}</b>{lab}{m.group(7)}"
    return _DECK_LINK.sub(fix, html)


# Apagar no Browser (F-20261011-CLAUDE-04): a nota sai e as posições seguintes da mesma aula descem uma casa.
_pending_gaps = []


def note_deletion(col, note_ids):
    """Chamado antes de apagar: guarda (curto, número) de cada posição que vai sumir."""
    from nebli import ordem
    for nid in note_ids:
        try:
            note = col.get_note(nid)
        except Exception:
            continue
        for tag in note.tags:
            m = ordem.ORDER.match(tag)
            if m:
                _pending_gaps.append((m.group(1), int(m.group(2))))


def renumber_after_delete(col, log):
    """Depois de apagar: fecha os buracos na numeração de cada aula afetada (sem mexer em agendamento)."""
    from nebli import ordem
    if not _pending_gaps:
        return 0
    gaps = {}
    for short, n in _pending_gaps:
        gaps.setdefault(short, set()).add(n)
    _pending_gaps.clear()
    changed = 0
    for short, removed in gaps.items():
        nids = col.find_notes(f'"tag:NEBLI::ordem::{short}-*"')
        moves = []
        for nid in nids:
            note = col.get_note(nid)
            for tag in note.tags:
                m = ordem.ORDER.match(tag)
                if m and m.group(1) == short:
                    n = int(m.group(2))
                    shift = sum(1 for r in removed if r < n)
                    if shift:
                        moves.append((note, tag, ordem.tag(short, n - shift)))
        for note, old, new in moves:
            note.tags = [t for t in note.tags if t != old] + [new]
            col.update_note(note)
            changed += 1
        log(f"ordem {short}: {len(removed)} posição(ões) apagada(s), {changed} nota(s) renumerada(s)")
    return changed
