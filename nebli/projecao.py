"""Projeção empírica por renovação de intervalos, sem alterar a agenda/FSRS.

Usa a distribuição observada de próximo intervalo por faixa de intervalo anterior.
Não é uma simulação FSRS: retenção e mudanças de comportamento não são previstas.
"""
from collections import Counter, defaultdict
from math import ceil

BOUNDS = (1, 3, 7, 14, 30, 90, 365, float('inf'))


def bucket(days):
    return next(i for i, bound in enumerate(BOUNDS) if days <= bound)


def project(cards, logs, *, today, now, new_per_day, horizon=365, finite_pool=True):
    """cards: id,type,queue,due,odue,odid,ivl; logs: cid,id,ease,ivl,lastIvl,type.

    Resultado em cards/dia (uma ocorrência por card/dia), não respostas intradiárias.
    Pool finito: para de introduzir cards quando acabarem os novos disponíveis.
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
            kernels[bucket(max(1, previous))][gap] += 1
    sample_count = sum(sum(c.values()) for c in kernels.values())
    if sample_count < 30 or len(first) < 5:
        return dict(available=False, reason='Histórico insuficiente: exige 30 revisões e 5 graduações no recorte.',
                    reviews_sample=sample_count, graduations_sample=len(first))
    def distribution(b):
        available = b if b in kernels else min(kernels, key=lambda i: abs(i-b))
        counts = kernels[available]
        # Compacta caudas longas; >365 não retorna neste horizonte.
        total = sum(counts.values())
        return [(min(366, gap), n/total) for gap, n in counts.items()]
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
            scheduled[day+min(366, gap)][bucket(gap)] += n*count/len(first)
        load = sum(scheduled[day].values())
        daily.append(round(load, 2))
        total += load
        accumulated.append(round(total, 2))
        for b, count in scheduled[day].items():
            for gap, probability in transitions[b]:
                scheduled[day+gap][bucket(gap)] += count*probability
    return dict(available=True, daily=daily, cumulative=accumulated, learned=introduced,
                reviews_sample=sample_count, graduations_sample=len(first), new_per_day=new_per_day)


def observe(answers, firsts, *, cutoff, window_days):
    """Padrão de uso real na janela (F-20261112-CLAUDE-04: “pega realmente meu padrão de uso”).

    answers: (cid, id_ms, type) de todas as respostas da janela (ease>0, type 0–3).
    firsts: (cid, id_ms) da primeira resposta de cada card (de todo o histórico).
    cutoff: timestamp (s) da próxima virada de dia do Anki.
    Devolve novos/dia, respostas/dia feitas, respostas por card de revisão no dia e por card novo no 1º dia.
    """
    day = lambda ms: int((cutoff - ms / 1000) // 86400)  # 0 = hoje, 1 = ontem…
    w = max(1, int(window_days))
    first_day = {cid: day(ms) for cid, ms in firsts}
    new_cards = {cid for cid, d in first_day.items() if d < w}
    groups = defaultdict(list)
    for cid, ms, kind in answers:
        d = day(ms)
        if d < w:
            groups[(cid, d)].append((ms, kind))
    rev_groups = rev_answers = new_answers = 0
    for (cid, d), items in groups.items():
        if cid in new_cards and first_day[cid] == d:
            new_answers += len(items)
        elif min(items)[1] in (1, 2, 3):
            rev_groups += 1
            rev_answers += len(items)
    total = sum(len(v) for v in groups.values())
    return dict(window=w, new_per_day=len(new_cards) / w, answers_per_day=total / w,
                answers_per_review_card=(rev_answers / rev_groups) if rev_groups else 1.0,
                answers_per_new_card=(new_answers / len(new_cards)) if new_cards else 1.0)


def project_usage(cards, logs, usage, *, today, now, horizon=365):
    """Revisões por dia no futuro se Davi continuar exatamente como vem fazendo: mesmo ritmo de novos, revisa tudo
    que vence todo dia, mesmos intervalos observados. Sem meta digitada, sem acumulado."""
    # Padrão de uso: Davi continua começando novos no mesmo ritmo (decks novos chegam), não só o estoque de hoje.
    base = project(cards, logs, today=today, now=now, new_per_day=usage['new_per_day'], horizon=horizon, finite_pool=False)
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
    final = sum(total[-30:]) / max(1, len(total[-30:]))
    ma = [sum(total[max(0, i-6):i+1]) / len(total[max(0, i-6):i+1]) for i in range(len(total))]
    stable = next((i for i in range(len(ma)) if final and all(abs(m - final) <= 0.1 * final for m in ma[i:])), None)
    peak = max(range(len(total)), key=total.__getitem__) if total else 0
    return dict(available=True, total=total, review=review, learn=learn, cards=base['daily'], new=new_today,
                peak_day=peak, peak=total[peak] if total else 0, stable_day=stable, stable_level=round(final, 1),
                usage={k: (round(v, 2) if isinstance(v, float) else v) for k, v in usage.items()},
                reviews_sample=base['reviews_sample'], graduations_sample=base['graduations_sample'],
                new_pool=pool, new_pool_days=(round(pool / usage['new_per_day']) if usage['new_per_day'] else None))
