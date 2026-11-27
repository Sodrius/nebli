import json
import sqlite3
import time
import uuid
from pathlib import Path

from nebli.decks import Anki, SYNC_PENDENTE, em_tela, escrita, now
from nebli.suspensoes import COLECAO

run = Path(__file__).resolve().parent
saved = json.loads((run/'instalado.json').read_text())
selection = json.loads((run/'selecao.json').read_text())
homes = {c['id']:c['odid'] or c['did'] for c in selection}
suspended = {c['id'] for c in selection if c['suspended']}
fid = saved['id']
root = run.parent.parent
request, response = [root/f'anki-acao-{part}.json' for part in ('pedido','resposta')]
backup = run/'antes-encerramento.json'
report = run/'encerrado.json'
args = tuple(homes)
marks = ','.join('?' for _ in args)

def snapshot():
    with sqlite3.connect(COLECAO.as_uri()+'?mode=ro', uri=True) as db:
        db.execute('begin')
        rows = dict((r[0], r[1:]) for r in db.execute(f"""
            select id,nid,did,odid,queue,type,reps,lapses,ivl,due,odue,flags,data
            from cards where id in ({marks})
        """, args))
        logs = db.execute(f'select * from revlog where cid in ({marks}) order by id', args).fetchall()
        present = bool(db.execute('select 1 from decks where id=?',(fid,)).fetchone())
    return rows, logs, present

def confirm(original, logs, live, live_logs, result):
    assert len(live) == 200 and live_logs == logs
    for cid, home in homes.items():
        before, after = original[cid], live[cid]
        assert after[0] == before[0] and after[1:3] == (home,0)
        assert after[-2] == before[-2]
        if cid in suspended:
            assert after[3] == -1
        if not result['respondidos']:
            assert after[4:8] == before[4:8] and after[-1] == before[-1]
            assert after[8:10] == (before[9] if before[2] else before[8],0)
    ledger = json.loads((COLECAO.parent/'nebli-estudo-suspensos.json').read_text())
    assert fid not in ledger.values()
    assert result['fsrs_recalculados'] == result['respondidos']

def wait_for_idle(anki):
    deadline = time.monotonic() + 45
    while True:
        try:
            if not em_tela(anki):
                return
        except RuntimeError as exc:
            if 'operation is active' not in str(exc):
                raise
        if time.monotonic() >= deadline:
            raise RuntimeError('O Anki continua em revisão ou ocupado.')
        time.sleep(5)

def main():
    a = Anki()
    live, logs, present = snapshot()
    if report.exists():
        assert not present
        print(report.read_text())
        return
    if present:
        token = uuid.uuid4().hex
        data = dict(acao='encerrar_selecao', deck=saved['nome'], deck_id=fid,
                    origens=homes, suspensos=sorted(suspended), pedido_id=token)
        wait_for_idle(a)
        with escrita(a, saved['nome'], sync=False):
            if em_tela(a) or request.exists():
                raise SystemExit('Anki voltou à revisão ou há outro pedido pendente.')
            original, before_logs, present = snapshot()
            assert original.keys() == homes.keys() and present
            backup.write_text(json.dumps(dict(cards=original, revlog=before_logs, pedido=data), ensure_ascii=False))
            tmp = run/'encerrar-pedido.tmp'
            tmp.write_text(json.dumps(data,ensure_ascii=False), encoding='utf-8')
            tmp.replace(request)
            deadline = time.monotonic()+20
            while time.monotonic() < deadline:
                try:
                    result = json.loads(response.read_text())
                except (FileNotFoundError,json.JSONDecodeError):
                    result = {}
                if result.get('pedido_id') == token:
                    break
                time.sleep(0.25)
            else:
                if request.exists() and json.loads(request.read_text()).get('pedido_id') == token:
                    request.unlink()
                raise RuntimeError('O complemento não confirmou o pedido.')
            if 'erro' in result:
                raise RuntimeError(result['erro'])
        for _ in range(24):
            if not snapshot()[2]:
                break
            time.sleep(0.5)
    prior = json.loads(backup.read_text())
    result = json.loads(response.read_text())
    assert result['pedido_id'] == prior['pedido']['pedido_id'] and result['id'] == fid
    original = {int(cid):tuple(row) for cid,row in prior['cards'].items()}
    live, live_logs, present = snapshot()
    assert not present
    confirm(original, list(map(tuple,prior['revlog'])), live, live_logs, result)
    result['verificacao'] = 'filtrado removido, 200 IDs com origens e histórico conferidos'
    SYNC_PENDENTE.write_text(now(), encoding='utf-8')
    try:
        if not em_tela(a):
            a('sync')
            SYNC_PENDENTE.unlink(missing_ok=True)
            result['sync'] = 'solicitado ao Anki'
        else:
            result['sync'] = 'pendente'
    except RuntimeError as exc:
        result['sync'] = f'pendente: {exc}'
    report.write_text(json.dumps(result, ensure_ascii=False, indent=1))
    print(result)

if __name__ == '__main__':
    main()
