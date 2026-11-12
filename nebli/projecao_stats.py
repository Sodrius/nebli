"""Integração de leitura com a janela moderna de estatísticas do Anki."""
import json
import time
from pathlib import Path
import importlib
from nebli import projecao as _projecao
importlib.reload(_projecao)  # o cálculo muda junto com a ponte
from nebli.projecao import project, observe, project_usage

SCRIPT = Path(__file__).with_suffix('.js')
_registered = False
_source_mtime = max(Path(__file__).stat().st_mtime_ns, Path(_projecao.__file__).stat().st_mtime_ns)


def collect(col, query):
    ids = col.find_cards(f'({query}) -is:suspended' if query.strip() else '-is:suspended')
    if not ids:
        return [], [], 0
    sql_ids = ','.join(map(str, ids))
    cards = col.db.all('select id,type,queue,due,odue,odid,ivl from cards where id in ('+sql_ids+')')
    cutoff = int((time.time()-180*86400)*1000)
    logs = col.db.all('select cid,id,ease,ivl,lastIvl,type from revlog where cid in ('+sql_ids+') and id>=?', cutoff)
    first = col.db.all('select cid,min(id) from revlog where type=0 and ease>0 and cid in ('+sql_ids+') group by cid')
    recent = sum(t >= int((time.time()-28*86400)*1000) for _, t in first)
    return cards, logs, round(recent/28, 1)


def collect_usage(col, query, window):
    """Cards do recorte, revlog para os intervalos (janela; 180 dias se a janela tiver amostra pequena) e o padrão de uso real."""
    ids = col.find_cards(f'({query}) -is:suspended' if query.strip() else '-is:suspended')
    if not ids:
        return [], [], None
    sql = ','.join(map(str, ids))
    cards = col.db.all('select id,type,queue,due,odue,odid,ivl from cards where id in ('+sql+')')
    now_ms = int(time.time()*1000)
    cut_w = now_ms - int(window)*86400*1000
    logs = col.db.all('select cid,id,ease,ivl,lastIvl,type from revlog where cid in ('+sql+') and id>=?', cut_w)
    if sum(1 for l in logs if l[5] == 1 and l[2] in (1, 2, 3, 4)) < 30:
        logs = col.db.all('select cid,id,ease,ivl,lastIvl,type from revlog where cid in ('+sql+') and id>=?', now_ms-180*86400*1000)
    answers = col.db.all('select cid,id,type from revlog where cid in ('+sql+') and id>=? and ease>0 and type in (0,1,2,3)', cut_w)
    firsts = col.db.all('select cid,min(id) from revlog where ease>0 and type in (0,1,2,3) and cid in ('+sql+') group by cid')
    usage = observe(answers, firsts, cutoff=col.sched.day_cutoff, window_days=window)
    return cards, logs, usage


def bridge(handled, message, context):
    if handled[0] or not message.startswith('nebli-projecao:'):
        return handled
    from aqt.stats import NewDeckStats
    if not isinstance(context, NewDeckStats):
        return handled
    request = {}
    try:
        request = json.loads(message.split(':', 1)[1])
        query = str(request.get('search', 'deck:current'))
        window = int(request.get('window') or 30)
        if window not in (30, 60, 90):
            window = 30
        cards, logs, usage = collect_usage(context.mw.col, query, window)
        if usage is None:
            result = dict(available=False, reason='Nenhum card neste recorte.')
        else:
            result = project_usage(cards, logs, usage, today=context.mw.col.sched.today, now=time.time(), horizon=365)
        result.update(search=query, window=window, request_id=request.get('request_id'))
    except Exception as exc:
        result = dict(available=False, reason=str(exc), request_id=request.get('request_id'))
    return True, result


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
