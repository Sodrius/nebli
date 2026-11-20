"""Projeção de revisões pelo FSRS-6, card a card, com Monte Carlo (Davi, 20/11: "a matemática não bate").

Puro (sem aqt): o painel das Estatísticas e a linha de comando usam as mesmas contas.
Plano e números: arquivos-trabalho/addon-projecao-2026-11-20/PLANO.md.

    python3 -m nebli.projecao_fsrs conferir   # FSRS daqui x estabilidade guardada pelo Anki
    python3 -m nebli.projecao_fsrs backtest   # prevê os últimos 28 dias a partir do estado de 28 dias atrás
    python3 -m nebli.projecao_fsrs projetar   # cenários para o NEBLI inteiro

Lê sempre uma cópia de leitura da coleção; nunca grava.
"""
import json
import math
import os
import random
import sqlite3
import struct
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

COLECAO = Path(os.environ.get('NEBLI_COLECAO', Path.home() / 'Library/Application Support/Anki2/User 1/collection.anki2'))
DEFAULT_W = [0.212, 1.2931, 2.3065, 8.2956, 6.4133, 0.8334, 3.0194, 0.001, 1.8722, 0.1666, 0.796, 1.4835,
             0.0614, 0.2629, 1.6483, 0.6014, 1.8729, 0.5425, 0.0912, 0.0658, 0.1542]
S_MIN, S_MAX = 0.001, 36500.0


# ---------------------------------------------------------------- FSRS-6 (mesmas fórmulas do fsrs-rs)

class FSRS:
    def __init__(self, w, retention=0.9, max_ivl=36500):
        w = list(w) if w and len(w) >= 19 else DEFAULT_W
        if len(w) == 19:  # FSRS-5: sem w19 (termo curto) e decay fixo 0,5
            w = w + [0.0, 0.5]
        self.w, self.retention, self.max_ivl = w, retention, max_ivl
        self.decay = -w[20]
        self.factor = 0.9 ** (1 / self.decay) - 1

    def r(self, t, s):
        return (1 + self.factor * max(0.0, t) / s) ** self.decay

    def interval(self, s):
        ivl = s / self.factor * (self.retention ** (1 / self.decay) - 1)
        return int(min(self.max_ivl, max(1, round(ivl))))

    def d0(self, g):
        w = self.w
        return w[4] - math.exp(w[5] * (g - 1)) + 1

    def init(self, g):
        return max(S_MIN, self.w[g - 1]), min(10.0, max(1.0, self.d0(g)))

    def next_d(self, d, g):
        w = self.w
        d2 = d + (-w[6] * (g - 3)) * (10 - d) / 9
        d3 = w[7] * self.d0(4) + (1 - w[7]) * d2
        return min(10.0, max(1.0, d3))

    def step(self, s, d, t, g):
        """Estado depois de responder g com t dias desde a última resposta (t = 0: mesmo dia)."""
        w = self.w
        if t == 0:
            sinc = math.exp(w[17] * (g - 3 + w[18])) * s ** (-w[19])
            if g >= 3:
                sinc = max(1.0, sinc)
            s2 = s * sinc
        else:
            r = self.r(t, s)
            if g == 1:
                s2 = w[11] * d ** (-w[12]) * ((s + 1) ** w[13] - 1) * math.exp(w[14] * (1 - r))
                s2 = min(s2, s / math.exp(w[17] * w[18]))
            else:
                hard = w[15] if g == 2 else 1.0
                easy = w[16] if g == 4 else 1.0
                s2 = s * (1 + math.exp(w[8]) * (11 - d) * s ** (-w[9]) * (math.exp(w[10] * (1 - r)) - 1) * hard * easy)
        return min(S_MAX, max(S_MIN, s2)), self.next_d(d, g)


def replay(fsrs, entries):
    """entries: (dia, nota, tipo) em ordem. Devolve (s, d, último dia) ou None. tipo 4/nota 0 = remarcação manual:
    "esquecer" (ivl 0) zera o card, as outras não mudam a memória."""
    s = d = last = None
    for day, g, kind, ivl in entries:
        if g == 0 or kind == 4:
            if ivl == 0:
                s = d = last = None
            continue
        if s is None:
            s, d = fsrs.init(g)
        else:
            s, d = fsrs.step(s, d, day - last, g)
        last = day
    return None if s is None else (s, d, last)


# ---------------------------------------------------------------- leitura da coleção

def _varint(b, i):
    r = sh = 0
    while True:
        x = b[i]; i += 1; r |= (x & 0x7f) << sh; sh += 7
        if x < 128:
            return r, i


def _pb(b):
    out, i = [], 0
    while i < len(b):
        k, i = _varint(b, i)
        f, t = k >> 3, k & 7
        if t == 0:
            v, i = _varint(b, i)
        elif t == 5:
            v = struct.unpack('<f', b[i:i + 4])[0]; i += 4
        elif t == 1:
            v = struct.unpack('<d', b[i:i + 8])[0]; i += 8
        elif t == 2:
            n, i = _varint(b, i); v = b[i:i + n]; i += n
        else:
            raise ValueError('protobuf')
        out.append((f, v))
    return out


def presets(q):
    """{deck_id: FSRS} a partir dos presets (campo 6 = parâmetros, 37 = retenção, 16 = intervalo máximo)."""
    conf = {}
    for cid, blob in q('select id, config from deck_config'):
        f = dict(_pb(blob))
        raw = f.get(6) or b''
        w = list(struct.unpack('<%df' % (len(raw) // 4), raw)) if raw else None
        conf[cid] = FSRS(w, retention=round(f.get(37) or 0.9, 4), max_ivl=f.get(16) or 36500)
    out = {}
    for did, kind in q('select id, kind from decks'):
        f = dict(_pb(kind))
        normal = f.get(1)
        cid = dict(_pb(normal)).get(1, 1) if isinstance(normal, bytes) else 1
        out[did] = conf.get(cid) or conf.get(1) or FSRS(None)
    return out


class Colecao:
    """Cópia de leitura + calendário de dias do Anki (virada às `rollover` horas)."""

    def __init__(self, path=COLECAO, copy=True):
        if copy:
            tmp = Path(os.environ.get('TMPDIR', '/tmp')) / 'nebli-projecao-leitura.anki2'
            src = sqlite3.connect(f'file:{path}?mode=ro', uri=True)
            dst = sqlite3.connect(tmp)
            src.backup(dst); src.close()
            self.db = dst
        else:
            self.db = sqlite3.connect(f'file:{path}?mode=ro', uri=True)
        self.q = lambda sql, *a: self.db.execute(sql, a).fetchall()
        crt = self.q('select crt from col')[0][0]
        rollover = self.q("select val from config where key='rollover'")
        self.rollover = int(json.loads(rollover[0][0])) if rollover else 4
        self.crt_day = self._date(crt)
        self.today = self.day_of(time.time())

    @classmethod
    def de_anki(cls, col):
        """Dentro do Anki: lê a coleção aberta (só SELECT), sem cópia."""
        self = cls.__new__(cls)
        self.db = None
        self.q = lambda sql, *a: col.db.all(sql, *a)
        self.rollover = int(col.get_config('rollover', 4) or 4)
        self.crt_day = self._date(col.crt)
        self.today = col.sched.today
        return self

    def _date(self, ts):
        return (datetime.fromtimestamp(ts) - timedelta(hours=self.rollover)).date()

    def day_of(self, ts):
        """Número do dia do Anki (0 = criação da coleção)."""
        return (self._date(ts) - self.crt_day).days


def historico(col, card_filter='1'):
    """{cid: [(dia, nota, tipo, ivl)]} de todo o revlog, em ordem."""
    out = defaultdict(list)
    for cid, ms, ease, kind, ivl in col.q(f'select r.cid, r.id, r.ease, r.type, r.ivl from revlog r join cards c on c.id=r.cid '
                                          f'where {card_filter} order by r.id'):
        out[cid].append((col.day_of(ms / 1000), ease, kind, ivl))
    return out


# ---------------------------------------------------------------- comportamento medido

def _dist(counter, default):
    tot = sum(counter.values())
    if not tot:
        return default
    return [(g, n / tot) for g, n in sorted(counter.items())]


def _pick(rng, dist):
    x, acc = rng.random(), 0.0
    for g, p in dist:
        acc += p
        if x < acc:
            return g
    return dist[-1][0]


def comportamento(hist, until, window=28):
    """Como Davi responde, medido nos `window` dias antes de `until` (dia exclusivo):
    1ª nota dos novos, notas nos passos curtos (aprender/reaprender), nota quando lembra numa revisão,
    chance de pular um dia e a correção da 1ª revisão depois de aprender (onde o FSRS erra para cima)."""
    lo = until - window
    first, learn, relearn, recall = Counter(), Counter(), Counter(), Counter()
    active_days = set()
    for ents in hist.values():
        seen = False
        prev = None
        for day, g, kind, ivl in ents:
            if g == 0 or kind == 4:
                continue
            if lo <= day < until:
                active_days.add(day)
                if not seen:
                    first[g] += 1
                elif kind == 0:
                    learn[g] += 1
                elif kind == 2:
                    relearn[g] += 1
                elif kind in (1, 3) and g > 1 and prev is not None and day > prev:
                    recall[g] += 1
            seen = True
            prev = day
    return dict(
        first=_dist(first, [(1, .3), (3, .7)]),
        learn=_dist(learn, [(1, .2), (3, .8)]),
        relearn=_dist(relearn, [(1, .2), (3, .8)]),
        recall=_dist(recall, [(3, .9), (4, .1)]),
        skip=1 - len(active_days) / window,
    )


def calibracao(fs_of, hist, until):
    """Desvio do FSRS na 1ª revisão depois de aprender (logit real − logit previsto). Demais revisões: FSRS puro
    (conferido em 20/11: 77,7% real × 79,3% previsto em 11.649 revisões)."""
    pred = real = n = 0
    for cid, ents in hist.items():
        st = None
        f = fs_of(cid)
        for day, g, kind, ivl in ents:
            if day >= until:
                break
            if g == 0 or kind == 4:
                if ivl == 0:
                    st = None
                continue
            if st is None:
                st = f.init(g) + (day, 0)
                continue
            s, d, last, k = st
            t = day - last
            if t > 0 and k == 0:
                pred += f.r(t, s); real += g > 1; n += 1
            s, d = f.step(s, d, t, g)
            st = (s, d, day, k + (t > 0))
    if n < 50:
        return 0.0
    lg = lambda p: math.log(p / (1 - p))
    return lg(min(.99, real / n)) - lg(min(.99, pred / n))


def _faixa_ivl(p):
    return 1 if p <= 1 else 3 if p <= 3 else 7 if p <= 7 else 20 if p <= 20 else 99


def fatores(fs_of, hist, until, window=28):
    """Intervalo que o Anki de fato marcou ÷ intervalo da fórmula do FSRS, por faixa e fase ('grad' = saiu de
    aprender/reaprender; 'rev' = revisão lembrada). Medido em 20/11: revisão "Bom" de 1 dia vira 2 (regra do Anki),
    demais revisões ≈ 1,3–1,4× (sorteio, balanceamento, easy days). Sem isso o backtest erra +13%."""
    out = defaultdict(list)
    for cid, ents in hist.items():
        f = fs_of(cid)
        s = d = last = None
        for day, g, kind, ivl in ents:
            if day >= until:
                break
            if g == 0 or kind == 4:
                if ivl == 0:
                    s = d = last = None
                continue
            if s is None:
                s, d = f.init(g)
            else:
                s, d = f.step(s, d, day - last, g)
            last = day
            if ivl > 0 and day >= until - window and g > 1:
                p = f.interval(s)
                out[(_faixa_ivl(p), 'rev' if kind in (1, 3) else 'grad')].append(ivl / p)
    return {k: v[-600:] for k, v in out.items()}


def _ivl(rng, f, s, phase, fat):
    p = f.interval(s)
    v = fat.get((_faixa_ivl(p), phase)) if fat else None
    if not v:
        return p
    return int(min(f.max_ivl, max(1, round(p * v[int(rng.random() * len(v))]))))


def sobrevivencia(spans):
    """Kaplan–Meier da idade (dias desde a 1ª resposta) em que Davi suspende um card estudado.
    spans: (idade, suspenso?) — suspenso: idade na última resposta; ativo: idade hoje (censura)."""
    events = Counter(a for a, e in spans if e)
    exits = Counter(a for a, _ in spans)
    at_risk, surv, out = len(spans), 1.0, []
    for age in range(0, max(exits) + 1 if exits else 1):
        if at_risk:
            surv *= 1 - events.get(age, 0) / at_risk
        out.append(surv)
        at_risk -= exits.get(age, 0)
    return out


# ---------------------------------------------------------------- simulação

def _timeline(rng, f, s, d, last, due, end, start_age, kill_age, skip, beh, bias, out_rev, out_learn, first_day=None,
              fat=None):
    """Futuro de um card até `end`. Soma respostas por dia em out_rev (cards já estudados) e out_learn (novos no 1º dia).
    first_day: card novo começado nesse dia (s/d ignorados). kill_age: idade em que Davi o suspende (None = nunca)."""
    def learn_loop(day, s, d, dist):
        n = 0
        while True:
            g = _pick(rng, dist)
            s, d = f.step(s, d, 0, g)
            n += 1
            if g >= 3 or n >= 8:
                return s, d, n
    born = first_day if first_day is not None else last - start_age
    if first_day is not None:
        day = first_day
        g = _pick(rng, beh['first'])
        s, d = f.init(g)
        n = 1
        if g < 3:
            s, d, k = learn_loop(day, s, d, beh['learn'])
            n += k
        out_learn[day] += n
        last, due, reviews = day, day + _ivl(rng, f, s, 'grad', fat), 0
    else:
        reviews = 1
    while True:
        day = max(due, last + 1)
        while day < end and skip[day]:
            day += 1
        if day >= end or (kill_age is not None and day - born > kill_age):  # a última resposta acontece na idade da suspensão
            return
        t = day - last
        r = f.r(t, s)
        if reviews == 0 and bias:
            r = 1 / (1 + math.exp(-(math.log(r / (1 - r)) + bias))) if 0 < r < 1 else r
        n = 1
        if rng.random() < r:
            g = _pick(rng, beh['recall'])
            s, d = f.step(s, d, t, g)
            phase = 'rev'
        else:
            s, d = f.step(s, d, t, 1)
            s, d, k = learn_loop(day, s, d, beh['relearn'])
            n += k
            phase = 'grad'
        out_rev[day] += n
        last, due, reviews = day, day + _ivl(rng, f, s, phase, fat), reviews + 1


def simular(existing, new_plan, beh, surv, *, start, horizon, runs=20, seed=7, bias=0.0, skip_days=None, fat=None):
    """existing: (fsrs, s, d, last, due, idade_hoje); new_plan: {dia: [fsrs, …]} cards novos começados em cada dia.
    Devolve, por rodada, respostas/dia de revisão e de aprendizagem (índice 0 = `start`)."""
    end = start + horizon
    res = []
    for k in range(runs):
        rng = random.Random(seed + k)
        rev = defaultdict(int); lrn = defaultdict(int)
        skip = defaultdict(bool)
        if skip_days is not None:
            for dday in skip_days:
                skip[dday] = True
        else:
            for dday in range(start + 1, end):
                skip[dday] = rng.random() < beh['skip']

        def kill(age_now, new=False):
            if not surv:
                return None
            # novo: ainda não passou por nenhuma idade (a suspensão no próprio dia 0 conta); ativo hoje: já sobreviveu
            base = 1.0 if new else surv[min(age_now, len(surv) - 1)]
            x = rng.random() * base  # sobrevivência condicionada a estar ativo hoje
            for a in range(age_now, len(surv)):
                if surv[a] < x:
                    return a
            return None  # além do medido: não suspende mais

        for f, s, d, last, due, age in existing:
            _timeline(rng, f, s, d, last, due, end, age, kill(age), skip, beh, 0.0, rev, lrn, fat=fat)
        for dday, fl in new_plan.items():
            if skip[dday]:
                continue
            for f in fl:
                _timeline(rng, f, 0, 0, dday, dday, end, 0, kill(0, new=True), skip, beh, bias, rev, lrn, first_day=dday, fat=fat)
        res.append(([rev[start + i] for i in range(horizon)], [lrn[start + i] for i in range(horizon)]))
    return res


def faixa_semana(res):
    """P10 e P90 da média de 7 dias de cada rodada (a faixa diária pega só o dia seguinte a um dia pulado)."""
    days = len(res[0][0])
    runs = []
    for rv, ln in res:
        t = [a + b for a, b in zip(rv, ln)]
        runs.append([sum(t[max(0, i - 3):i + 4]) / len(t[max(0, i - 3):i + 4]) for i in range(days)])
    q = lambda v, p: sorted(v)[min(len(v) - 1, int(p * len(v)))]
    return [q([r[i] for r in runs], .1) for i in range(days)], [q([r[i] for r in runs], .9) for i in range(days)]


def faixa(res, which=None):
    """Mediana, P10 e P90 por dia das respostas totais (ou só revisão: which=0, só aprendizagem: which=1)."""
    days = len(res[0][0])
    tot = [[(r[0][i] + r[1][i]) if which is None else r[which][i] for r in res] for i in range(days)]
    q = lambda v, p: sorted(v)[min(len(v) - 1, int(p * len(v)))]
    return [q(v, .5) for v in tot], [q(v, .1) for v in tot], [q(v, .9) for v in tot]


# ---------------------------------------------------------------- estado da coleção

def _nebli(col):
    import re
    names = {i: re.sub(r' \([0-9|]+\)', '', n) for i, n in col.q('select id, name from decks')}
    return {i for i, n in names.items() if n.split('\x1f')[0] == 'NEBLI'}, names


def estado(col, at=None, only=None):
    """Tudo o que o motor precisa, no dia `at` (padrão: hoje). Com `at` no passado, reconstrói o estado pelo revlog
    (backtest). Só cards do NEBLI; retirados pelo pipeline (NEBLI::retirado) ficam fora."""
    at = col.today if at is None else at
    decks, names = _nebli(col)
    fs = presets(col.q)
    cards = {}
    for cid, did, odid, queue, typ, tags in col.q('select c.id, c.did, c.odid, c.queue, c.type, n.tags from cards c '
                                                 'join notes n on n.id=c.nid'):
        deck = odid or did
        if deck in decks and 'NEBLI::retirado' not in tags and (only is None or cid in only):
            cards[cid] = (deck, queue, typ)
    hist = {c: e for c, e in historico(col).items() if c in cards}
    first, lastans = {}, {}
    for c, ents in hist.items():
        days = [dd for dd, g, k, _ in ents if g > 0 and k != 4]
        if days:
            first[c], lastans[c] = days[0], days[-1]
    fs_of = lambda c: fs[cards[c][0]]
    # suspensão: idade na última resposta (suspensos) ou idade hoje (ativos)
    spans = [((lastans[c] if cards[c][1] == -1 else col.today) - first[c], cards[c][1] == -1) for c in first]
    surv = sobrevivencia(spans)
    existing = []
    for c, ents in (hist.items() if at < col.today else ()):
        if c not in first or first[c] >= at:
            continue
        if at == col.today and cards[c][1] == -1:
            continue
        if at < col.today and cards[c][1] == -1 and lastans[c] < at:
            continue  # já estava suspenso antes do ponto de partida
        st = replay(fs_of(c), [e for e in ents if e[0] < at])
        if not st:
            continue
        s, d, last = st
        f = fs_of(c)
        sched = [ivl for dd, g, k, ivl in ents if dd < at and g > 0 and k != 4]
        due = last + sched[-1] if sched and sched[-1] > 0 else last + (0 if sched and sched[-1] < 0 else f.interval(s))
        existing.append((f, s, d, last, max(at, due), at - first[c]))
    if at == col.today:  # hoje: vencimento real do Anki (respeita o que já foi remarcado)
        due_real = {}
        for cid, due, odue, odid, queue in col.q('select id, due, odue, odid, queue from cards where queue in (2,3)'):
            due_real[cid] = (odue if odid and odue else due)
        existing = []
        for c, ents in hist.items():
            if c not in first or cards[c][1] == -1:
                continue
            st = replay(fs_of(c), ents)
            if not st:
                continue
            s, d, last = st
            f = fs_of(c)
            due = due_real.get(c, last + f.interval(s))
            existing.append((f, s, d, last, max(at, due) if cards[c][1] in (2, 3) else at, at - first[c]))
    # estoque de novos
    unseen_open = [c for c, (deck, q, t) in cards.items() if q == 0 and c not in first]
    closed = defaultdict(list)
    for c, (deck, q, t) in cards.items():
        if q == -1 and c not in first:
            parts = names[deck].split('\x1f')
            uc = next((p for p in parts if p.startswith('UC')), parts[1] if len(parts) > 1 else parts[0])
            closed[uc].append(c)
    return dict(at=at, cards=cards, hist=hist, first=first, existing=existing, surv=surv, fs_of=fs_of,
                queue_new=unseen_open, closed=dict(closed))


def plano_novos(st, ids, per_day, start, horizon, skip_on_sight=0.0, rng=None):
    """Começa `per_day` novos por dia, na ordem de `ids`, até acabar o estoque ou o horizonte."""
    rng = rng or random.Random(1)
    pool = [c for c in ids if rng.random() >= skip_on_sight]
    plan, i, acc = {}, 0, 0.0
    for dday in range(start, start + horizon):
        acc += per_day
        take = int(acc); acc -= take
        if i >= len(pool):
            break
        plan[dday] = [st['fs_of'](c) for c in pool[i:i + take]]
        i += take
    return plan, len(pool)


# ---------------------------------------------------------------- projeção (o que o painel mostra)

def _bloco(names, deck):
    parts = names[deck].split('\x1f')
    uc = next((i for i, p in enumerate(parts) if p.startswith('UC')), None)
    return ' '.join(parts[uc:uc + 2]) if uc is not None else parts[1] if len(parts) > 1 else parts[0]


def medir(col, st):
    """Tudo o que é medido (não digitado) e vira premissa visível no painel."""
    today = col.today
    _, names = _nebli(col)
    beh = comportamento(st['hist'], today)
    started = [c for c, d in st['first'].items() if today - 28 <= d < today]
    # suspensão ao ver: em deck aberto (≥ 30% respondido), novos suspensos sem resposta ÷ (esses + começados)
    size, ans = Counter(), Counter()
    for c, (deck, q, t) in st['cards'].items():
        size[deck] += 1
        ans[deck] += c in st['first']
    open_decks = {d for d in size if ans[d] >= 0.3 * size[d]}
    seen = sum(1 for c, (deck, q, t) in st['cards'].items() if q == -1 and c not in st['first'] and deck in open_decks)
    began = sum(1 for c, (deck, q, t) in st['cards'].items() if c in st['first'] and deck in open_decks)
    blocks = defaultdict(list)
    for c, (deck, q, t) in st['cards'].items():
        if q == -1 and c not in st['first'] and deck not in open_decks:
            blocks[_bloco(names, deck)].append(c)
    surv = st['surv']
    since_ms = int((time.time() - 28 * 86400) * 1000)
    secs = col.q('select avg(time) from revlog where id >= ? and ease > 0 and time < 120000', since_ms)[0][0] or 0
    return dict(beh=beh, seconds_per_answer=secs / 1000, new_per_day=len(started) / 28, on_sight=seen / (seen + began) if seen + began else 0.0,
                bias=calibracao(st['fs_of'], st['hist'], today), fat=fatores(st['fs_of'], st['hist'], today),
                blocks={k: v for k, v in blocks.items() if len(v) >= 30},
                kept_30=surv[min(30, len(surv) - 1)], kept_end=surv[-1], surv_days=len(surv) - 1)


def projetar(col, *, per_day=None, blocks=(), horizon=365, runs=12, ceiling=500, st=None, m=None):
    st = st or estado(col)
    m = m or medir(col, st)
    today = col.today
    per_day = m['new_per_day'] if per_day is None else per_day
    ids = list(st['queue_new'])
    for b in blocks:
        ids += m['blocks'].get(b, [])
    plan, pool = plano_novos(st, ids, per_day, today, horizon, skip_on_sight=m['on_sight'])
    kw = dict(start=today, horizon=horizon, runs=runs, bias=m['bias'], fat=m['fat'])
    res = simular(st['existing'], plan, m['beh'], st['surv'], **kw)
    med = faixa(res)[0]
    lo, hi = faixa_semana(res)
    rev, lrn = faixa(res, 0)[0], faixa(res, 1)[0]
    last_new = max(plan) - today if plan else None
    # Teto: carga é soma de coortes independentes (sem limite de revisões ligado) → fixo(d) + N × custo_acumulado(d).
    base = faixa(simular(st['existing'], {}, m['beh'], st['surv'], **kw))[0]
    probe_n = 400
    f0 = st['fs_of'](ids[0]) if ids else (st['existing'][0][0] if st['existing'] else FSRS(None))
    coh = faixa(simular([], {today: [f0] * probe_n}, m['beh'], st['surv'], **{**kw, 'runs': 4}))[0]
    per_card = [v / probe_n for v in coh]
    cum = [sum(per_card[max(0, d - a)] for a in range(0, min(d, horizon - 1) + 1)) for d in range(horizon)]
    week = lambda arr, i: sum(arr[max(0, i - 3):i + 4]) / len(arr[max(0, i - 3):i + 4])
    smooth = [week(med, i) for i in range(horizon)]
    fit = [max(0.0, (ceiling - week(base, d)) / cum[d]) for d in range(7, horizon) if cum[d] > 0]
    peak = max(range(1, horizon), key=smooth.__getitem__)
    hist_rev, hist_new = historico_diario(col, st)
    return dict(
        base=[round(v) for v in base], cum=[round(v, 3) for v in cum], history_review=hist_rev, history_new=hist_new,
        available=True, today=today, horizon=horizon, total=med, p10=lo, p90=hi, review=rev, learn=lrn,
        next7=sum(med[:7]) / 7, peak=round(smooth[peak]), peak_day=peak,
        last_new_day=last_new, after_new=round(smooth[min(horizon - 1, last_new + 30)]) if last_new is not None else None,
        end=round(smooth[-1]), pool=pool, per_day=per_day, ceiling=ceiling,
        max_per_day_for_ceiling=round(min(fit), 1) if fit else None,
        reviews_per_new_after_year=round(sum(per_card), 1),
        premissas=dict(new_per_day=round(m['new_per_day'], 1), on_sight=round(m['on_sight'], 3),
                       kept_30=round(m['kept_30'], 3), bias=round(m['bias'], 2), skip=round(m['beh']['skip'], 3),
                       first_again=round(dict(m['beh']['first']).get(1, 0), 3),
                       seconds_per_answer=round(m['seconds_per_answer'], 2), queue=len(st['queue_new']),
                       active=len(st['existing'])),
        blocks={k: len(v) for k, v in sorted(m['blocks'].items())},
    )


def historico_diario(col, st, days=56):
    """Respostas reais por dia (revisão, 1º dia dos novos), do mais antigo para ontem."""
    rev, lrn = Counter(), Counter()
    for c, ents in st['hist'].items():
        fd = st['first'].get(c)
        for dd, g, k, _ in ents:
            if col.today - days <= dd < col.today and g > 0 and k != 4:
                (lrn if dd == fd else rev)[dd] += 1
    return [rev[col.today - days + i] for i in range(days)], [lrn[col.today - days + i] for i in range(days)]


# ---------------------------------------------------------------- linha de comando

def cli_projetar(col):
    t0 = time.time()
    st = estado(col)
    m = medir(col, st)
    print(f'medido: {m["new_per_day"]:.1f} novos/dia (28 d), suspensos ao ver {m["on_sight"]:.0%}, '
          f'mantidos aos 30 d {m["kept_30"]:.0%}, viés 1ª revisão {m["bias"]:+.2f}, pula {m["beh"]["skip"]:.0%} dos dias')
    print('blocos fechados:', {k: len(v) for k, v in sorted(m['blocks'].items())})
    for label, blocks in (('só a fila', ()), ('fila + UC01 + UC02', [b for b in m['blocks'] if b.startswith(('UC01', 'UC02'))])):
        r = projetar(col, blocks=blocks, st=st, m=m)
        print(f'\n[{label}] estoque efetivo {r["pool"]}, último novo em {r["last_new_day"]} d')
        print(f'  próximos 7 dias {r["next7"]:.0f}/dia · pico {r["peak"]}/dia em {r["peak_day"]} d · '
              f'30 d depois do último novo {r["after_new"]}/dia · em 1 ano {r["end"]}/dia')
        print(f'  para caber em {r["ceiling"]}/dia: até {r["max_per_day_for_ceiling"]} novos/dia · '
              f'cada novo/dia vira ~{r["reviews_per_new_after_year"]} revisões/dia em 1 ano')
        for d in (0, 7, 30, 60, 90, 180, 270, 364):
            print(f'   dia {d:3d}: {r["total"][d]:5.0f}  (P10 {r["p10"][d]:.0f} – P90 {r["p90"][d]:.0f})')
    print(f'\n{time.time() - t0:.1f} s')


def backtest(col, days=28, quiet=False, runs=20):
    """Parte do estado de `days` dias atrás, usa os novos que Davi de fato começou e os dias que ele de fato pulou,
    e compara as respostas previstas com as reais (NEBLI). Mede o motor, não o ritmo de novos (que é cenário)."""
    at = col.today - days
    st = estado(col, at)
    beh = comportamento(st['hist'], at)
    bias = calibracao(st['fs_of'], st['hist'], at)
    fat = fatores(st['fs_of'], st['hist'], at)
    actual = Counter()
    new_plan = defaultdict(list)
    for c, ents in st['hist'].items():
        for dd, g, k, _ in ents:
            if at <= dd < col.today and g > 0 and k != 4:
                actual[dd] += 1
        if at <= st['first'].get(c, -1) < col.today:
            new_plan[st['first'][c]].append(st['fs_of'](c))
    skip_days = {dd for dd in range(at, col.today) if not actual[dd]}
    t0 = time.time()
    res = simular(st['existing'], dict(new_plan), beh, st['surv'], start=at, horizon=days, runs=runs,
                  bias=bias, skip_days=skip_days, fat=fat)
    med, lo, hi = faixa(res)
    real = [actual[at + i] for i in range(days)]
    error = (sum(med) - sum(real)) / max(1, sum(real))
    weekly = [(sum(med[w:w + 7]) - sum(real[w:w + 7])) / max(1, sum(real[w:w + 7])) for w in range(0, days - 6, 7)]
    if quiet:
        return dict(error=error, weekly=weekly, days=days)
    print(f'backtest {days} d a partir do dia {at}: {len(st["existing"])} cards ativos, '
          f'{sum(len(v) for v in new_plan.values())} novos reais, viés 1ª revisão {bias:+.2f}, {time.time() - t0:.1f} s')
    for w in range(0, days, 7):
        p, r = sum(med[w:w + 7]), sum(real[w:w + 7])
        print(f'  semana {w // 7 + 1}: previsto {p / 7:6.0f}/dia  real {r / 7:6.0f}/dia  erro {100 * (p - r) / max(1, r):+5.1f}%')
    tot_p, tot_r = sum(med), sum(real)
    inside = sum(lo[i] <= real[i] <= hi[i] for i in range(days) if real[i])
    print(f'  total: erro {100 * (tot_p - tot_r) / tot_r:+.1f}%; dias reais dentro da faixa P10–P90: '
          f'{inside}/{sum(1 for v in real if v)}')
    return dict(error=error, weekly=weekly, days=days)


def conferir(col):
    """Reproduz o revlog com os parâmetros do preset e compara com a estabilidade que o Anki guardou."""
    fs = presets(col.q)
    hist = historico(col)
    diffs, n = [], 0
    for cid, did, odid, data in col.q("select id, did, odid, data from cards where queue=2 and data like '%\"s\"%'"):
        m = json.loads(data)
        st = replay(fs[odid or did], hist.get(cid, []))
        if not st:
            continue
        n += 1
        diffs.append(abs(math.log(st[0] / m['s'])))
    diffs.sort()
    p = lambda x: diffs[int(x * (len(diffs) - 1))]
    print(f'{n} cards; |log(S nosso / S Anki)| mediana {p(.5):.3f}, p90 {p(.9):.3f}, p99 {p(.99):.3f}; '
          f'iguais (±5%) {sum(x < 0.049 for x in diffs) / n:.1%}')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'projetar'
    col = Colecao(Path(sys.argv[2]) if len(sys.argv) > 2 else COLECAO)
    {'conferir': conferir, 'backtest': backtest, 'projetar': cli_projetar}[cmd](col)
