"""Ponte entre a janela de Estatísticas do Anki e o motor FSRS (nebli/projecao_fsrs.py). Só leitura.

20/11 (Davi: "a matemática não bate"): o painel antigo (arquivo/2026-11-20-projecao-antiga) supunha novos infinitos e
não usava o FSRS. Agora: simulação card a card, em segundo plano; a página pergunta a cada 0,8 s até ficar pronta.
"""
import importlib
import json
import time
from pathlib import Path

from nebli import projecao_fsrs as F
importlib.reload(F)  # o cálculo muda junto com a ponte

SCRIPT = Path(__file__).with_suffix('.js')
_registered = False
_source_mtime = max(Path(__file__).stat().st_mtime_ns, Path(F.__file__).stat().st_mtime_ns)
_cache, _running, _backtest = {}, set(), {}


def _versao(col):
    """Muda quando Davi responde, suspende ou libera algo: aí a projeção é refeita."""
    return (col.sched.today, col.db.scalar('select max(id) from revlog'),
            col.db.scalar('select count(*) from cards where queue = -1'))


def calcular(col, req):
    A = F.Colecao.de_anki(col)
    only = None
    if req.get('only_search') and str(req.get('search', '')).strip():
        only = set(col.find_cards(str(req['search'])))
    st = F.estado(A, only=only)
    if not st['existing'] and not st['queue_new']:
        return dict(available=False, reason='Nenhum card do NEBLI neste recorte.')
    m = F.medir(A, st)
    per_day = req.get('per_day')
    per_day = None if per_day in (None, '') else max(0.0, min(500.0, float(per_day)))
    blocks = [b for b in req.get('blocks') or [] if b in m['blocks']]
    r = F.projetar(A, per_day=per_day, blocks=blocks, st=st, m=m, runs=10)
    if A.today not in _backtest:
        _backtest.clear()
        _backtest[A.today] = F.backtest(A, quiet=True, runs=8)
    r['backtest'] = _backtest[A.today]
    r['blocks_on'] = blocks
    for k in ('total', 'p10', 'p90', 'review', 'learn'):
        r[k] = [round(v) for v in r[k]]
    return r


def bridge(handled, message, context):
    if handled[0] or not message.startswith('nebli-projecao:'):
        return handled
    from aqt.stats import NewDeckStats
    if not isinstance(context, NewDeckStats):
        return handled
    req = {}
    try:
        req = json.loads(message.split(':', 1)[1])
        mw = context.mw
        col = mw.col
        key = json.dumps([_versao(col), req.get('per_day'), sorted(req.get('blocks') or []),
                          bool(req.get('only_search')), req.get('search') if req.get('only_search') else ''])
        if key in _cache:
            return True, dict(_cache[key], status='ok', request_id=req.get('request_id'))
        if key not in _running:
            _running.add(key)
            started = time.time()

            def done(fut, key=key):
                _running.discard(key)
                try:
                    out = fut.result()
                    out['seconds'] = round(time.time() - started, 1)
                except Exception as exc:  # aparece no painel, não derruba o Anki
                    out = dict(available=False, reason=f'Erro no cálculo: {exc}')
                if len(_cache) > 12:
                    _cache.clear()
                _cache[key] = out

            mw.taskman.run_in_background(lambda: calcular(col, req), done)
        return True, dict(status='pending', request_id=req.get('request_id'))
    except Exception as exc:
        return True, dict(status='ok', available=False, reason=str(exc), request_id=req.get('request_id'))


def attach(dialog):
    from aqt.qt import QTimer
    timer = QTimer(dialog)

    def inject():
        if getattr(dialog.form, 'web', None):
            dialog.form.web.eval(SCRIPT.read_text())
    timer.timeout.connect(inject)
    timer.start(1200)
    dialog._nebli_projection_timer = timer


def register():
    global _registered
    from aqt import gui_hooks
    if not _registered:
        gui_hooks.stats_dialog_will_show.append(attach)
        gui_hooks.webview_did_receive_js_message.append(bridge)
        _registered = True
