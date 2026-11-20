"""Projeção empírica por renovação de intervalos, sem alterar a agenda/FSRS.

Usa a distribuição observada de próximo intervalo por faixa de intervalo anterior.
Não é uma simulação FSRS: retenção e mudanças de comportamento não são previstas.
"""
from collections import Counter, defaultdict
from math import ceil

BOUNDS = (1, 3, 7, 14, 30, 90, 365, float('inf'))


def bucket(days):
    return next(i for i, bound in enumerate(BOUNDS) if days <= bound)


def project(cards, logs, *, today, now, new_per_day, horizon=365, finite_pool=True, keep=1.0):
    """cards: id,type,queue,due,odue,odid,ivl; logs: cid,id,ease,ivl,lastIvl,type.

    Resultado em cards/dia (uma ocorrência por card/dia), não respostas intradiárias.
    Pool finito: para de introduzir cards quando acabarem os novos disponíveis.
    keep: fração que continua ativa depois de cada dia em que o card aparece (1 − chance de Davi suspendê-lo).
    """
    if not 1 <= horizon <= 365 or not 0 <= new_per_day <= 10000:
        raise ValueError('horizonte ou ritmo inválido')
    kernels = defaultdict(Counter)
    first = {}
    for cid, timestamp, ease, interval, previous, kind in logs:
        if ease not in (1, 2, 3, 4) or kind not in (0, 1, 2):
            continue  # não usar remarcações manuais ou cram
        gap = max(1, int(interval))
        if kind == 0 and interval > 0:
            if cid not in first or timestamp < first[cid][0]:
                first[cid] = (timestamp, gap)
        if kind == 1:
            kernels[bucket(max(1, previous))][(gap, max(1, int(previous)))] += 1
    sample_count = sum(sum(c.values()) for c in kernels.values())
    if sample_count < 30 or len(first) < 5:
        return dict(available=False, reason='Histórico insuficiente: exige 30 revisões e 5 graduações no recorte.',
                    reviews_sample=sample_count, graduations_sample=len(first))
    def distribution(b):
        # Faixa com dados: os próximos intervalos que Davi teve de fato.
        # Faixa sem dados (coleção jovem: nada revisado com intervalo > ~30 d): NÃO copiar os dias absolutos da faixa
        # vizinha — isso prendia o card em ~40 d para sempre e a carga crescia em reta sem platô (Davi, 15/11).
        # Usa a proporção observada (próximo/anterior) aplicada ao meio da faixa; erro (intervalo encolheu) mantém o
        # intervalo curto absoluto. >365 não retorna neste horizonte.
        if b in kernels:
            counts = Counter()
            for (gap, _), n in kernels[b].items():
                counts[min(366, gap)] += n
        else:
            lower = [i for i in kernels if i < b]
            source = max(lower) if lower else min(kernels, key=lambda i: abs(i-b))
            low = (BOUNDS[b-1] + 1) if b else 1
            high = BOUNDS[b] if BOUNDS[b] != float('inf') else 2 * BOUNDS[b-1]
            mid = (low * high) ** 0.5
            counts = Counter()
            for (gap, previous), n in kernels[source].items():
                counts[min(366, max(1, round(mid * gap / previous)) if gap >= previous else gap)] += n
        total = sum(counts.values())
        return [(gap, n/total) for gap, n in counts.items()]
    transitions = {i: distribution(i) for i in range(len(BOUNDS))}
    scheduled = [defaultdict(float) for _ in range(horizon+367)]
    pool = sum(typ == 0 and queue != -1 for _, typ, queue, *_ in cards)
    learned = sum(typ != 0 and queue != -1 for _, typ, queue, *_ in cards)
    for cid, typ, queue, due, odue, odid, interval in cards:
        if queue == -1 or typ == 0:
            continue
        actual_due = odue if odid and odue else due
        seconds_due = queue == 1 or (typ == 1 and actual_due > 1_000_000_000)
        day = max(0, ceil((actual_due-now)/86400)) if seconds_due else max(0, actual_due-today)
        if day <= horizon:
            scheduled[day][bucket(max(1, interval))] += 1
    starts = Counter(gap for _, gap in first.values())
    daily, introduced, accumulated = [], [], []
    total = 0
    for day in range(horizon):
        n = min(pool, new_per_day) if finite_pool else new_per_day
        pool -= n
        learned += n
        introduced.append(learned)
        for gap, count in starts.items():
            scheduled[day+min(366, gap)][bucket(gap)] += n*count/len(first)*keep
        load = sum(scheduled[day].values())
        daily.append(round(load, 2))
        total += load
        accumulated.append(round(total, 2))
        for b, count in scheduled[day].items():
            for gap, probability in transitions[b]:
                scheduled[day+gap][bucket(gap)] += count*probability*keep
    return dict(available=True, daily=daily, cumulative=accumulated, learned=introduced,
                reviews_sample=sample_count, graduations_sample=len(first), new_per_day=new_per_day)


def observe(answers, firsts, *, cutoff, window_days, suspended=(), seen_suspended=0):
    """Padrão de uso real na janela (F-20261112-CLAUDE-04: “pega realmente meu padrão de uso”).

    answers: (cid, id_ms, type) de todas as respostas da janela (ease>0, type 0–3).
    firsts: (cid, id_ms) da primeira resposta de cada card (de todo o histórico).
    cutoff: timestamp (s) da próxima virada de dia do Anki.
    Devolve novos/dia, respostas/dia feitas, respostas por card de revisão no dia e por card novo no 1º dia.
    suspended: cards que Davi suspendeu (sem NEBLI::retirado); os que têm resposta na janela contam como suspensos
    depois de estudados, na data da última resposta. seen_suspended: suspensos ao ver (nunca respondidos, em deck já
    começado) — vira a fração dos novos vistos que ele suspende.
    """
    day = lambda ms: int((cutoff - ms / 1000) // 86400)  # 0 = hoje, 1 = ontem…
    w = max(1, int(window_days))
    first_day = {cid: day(ms) for cid, ms in firsts}
    new_cards = {cid for cid, d in first_day.items() if d < w}
    groups = defaultdict(list)
    last_day = {}
    for cid, ms, kind in answers:
        d = day(ms)
        if d < w:
            groups[(cid, d)].append((ms, kind))
            last_day[cid] = min(d, last_day.get(cid, d))
    rev_groups = rev_answers = new_answers = 0
    hist_new, hist_rev = [0] * w, [0] * w  # índice 0 = hoje
    for (cid, d), items in groups.items():
        if cid in new_cards and first_day[cid] == d:
            new_answers += len(items)
            hist_new[d] += len(items)
        else:
            hist_rev[d] += len(items)
            if min(items)[1] in (1, 2, 3):
                rev_groups += 1
                rev_answers += len(items)
    total = sum(len(v) for v in groups.values())
    after = sum(1 for cid in set(suspended) if cid in last_day)
    started_all = len(first_day)
    return dict(window=w, new_per_day=len(new_cards) / w, answers_per_day=total / w,
                answers_per_review_card=(rev_answers / rev_groups) if rev_groups else 1.0,
                answers_per_new_card=(new_answers / len(new_cards)) if new_cards else 1.0,
                suspended_after_per_day=after / w,
                # chance de suspender depois de um dia em que o card apareceu (renovação: cada aparição é uma chance)
                suspend_per_appearance=(after / len(groups)) if groups else 0.0,
                suspend_on_sight=(seen_suspended / (seen_suspended + started_all)) if seen_suspended + started_all else 0.0,
                # histórico real, do mais antigo para ontem (hoje fica fora: o dia ainda não acabou)
                history_new=hist_new[:0:-1], history_review=hist_rev[:0:-1])


def project_usage(cards, logs, usage, *, today, now, horizon=365, with_suspensions=True):
    """Revisões por dia no futuro se Davi continuar exatamente como vem fazendo: mesmo ritmo de novos, revisa tudo
    que vence todo dia, mesmos intervalos observados. Sem meta digitada, sem acumulado."""
    # Padrão de uso: Davi continua começando novos no mesmo ritmo (decks novos chegam), não só o estoque de hoje.
    h = usage.get('suspend_per_appearance', 0.0) if with_suspensions else 0.0
    base = project(cards, logs, today=today, now=now, new_per_day=usage['new_per_day'], horizon=horizon,
                   finite_pool=False, keep=1 - h)
    if not base.get('available'):
        return base
    fr, fn = usage['answers_per_review_card'], usage['answers_per_new_card']
    learned = base['learned']
    start = sum(t != 0 and q != -1 for _, t, q, *_ in cards)
    pool = sum(t == 0 and q != -1 for _, t, q, *_ in cards)
    new_today = [round(learned[i] - (learned[i-1] if i else start), 2) for i in range(len(learned))]
    review = [round(v * fr, 1) for v in base['daily']]
    learn = [round(n * fn, 1) for n in new_today]
    total = [round(a + b, 1) for a, b in zip(review, learn)]
    if h:  # mesma conta sem suspensões, para comparar
        plain = project(cards, logs, today=today, now=now, new_per_day=usage['new_per_day'], horizon=horizon, finite_pool=False)
        review_plain = [round(v * fr, 1) for v in plain['daily']]
    else:
        review_plain = review
    total_plain = [round(a + b, 1) for a, b in zip(review_plain, learn)]
    # A carga é linear no ritmo de novos: total(d) = fixo(d) + novos/dia × por_novo(d). Com isso a página acha, sem
    # recalcular, quantos novos/dia (e quanto suspender) cabem num teto de revisões/dia (Davi, 15/11: "até 500 por dia").
    def capacity(k, run):
        zero = project(cards, logs, today=today, now=now, new_per_day=0, horizon=horizon, finite_pool=False, keep=k)['daily']
        n = usage['new_per_day']
        fixed = [round(z * fr, 2) for z in zero]
        per_new = [round(((r - z) * fr / n if n else 0) + fn, 4) for r, z in zip(run, zero)]
        return dict(fixed=fixed, per_new=per_new)
    cap = capacity(1 - h, base['daily'])
    cap_plain = capacity(1.0, plain['daily']) if h else cap
    final = sum(total[-30:]) / max(1, len(total[-30:]))
    ma = [sum(total[max(0, i-6):i+1]) / len(total[max(0, i-6):i+1]) for i in range(len(total))]
    stable = next((i for i in range(len(ma)) if final and all(abs(m - final) <= 0.1 * final for m in ma[i:])), None)
    peak = max(range(len(total)), key=total.__getitem__) if total else 0
    return dict(available=True, total=total, review=review, learn=learn, cards=base['daily'], new=new_today,
                peak_day=peak, peak=total[peak] if total else 0, stable_day=stable, stable_level=round(final, 1),
                usage={k: (round(v, 4) if isinstance(v, float) else v) for k, v in usage.items()},
                reviews_sample=base['reviews_sample'], graduations_sample=base['graduations_sample'],
                capacity=cap, capacity_without_suspensions=cap_plain, total_without_suspensions=total_plain, review_without_suspensions=review_plain, with_suspensions=bool(h),
                # dos novos que aparecem, a fração suspensa ao ver não vira card começado: o estoque rende mais dias
                new_pool_days_without_suspensions=(round(pool / usage['new_per_day']) if usage['new_per_day'] else None),
                new_pool=pool, new_pool_days=(round(pool * (1 - usage.get('suspend_on_sight', 0.0) * with_suspensions)
                                                    / usage['new_per_day']) if usage['new_per_day'] else None))
