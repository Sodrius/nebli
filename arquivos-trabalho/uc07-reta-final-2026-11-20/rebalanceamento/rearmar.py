import json
import sqlite3
import time
import uuid
from pathlib import Path

from nebli.decks import Anki, SYNC_PENDENTE, em_tela, escrita, now
from nebli.suspensoes import COLECAO
from encerrar import wait_for_idle

run = Path(__file__).resolve().parent
initial = json.loads((run/'instalado.json').read_text())
selection = json.loads((run/'selecao.json').read_text())
name = initial['nome']
groups = [[c['id'] for c in selection if c['core']==core] for core in (True,False)]
origins = {c['id']: c['odid'] or c['did'] for c in selection}
suspended = sorted(c['id'] for c in selection if c['suspended'])
assert len(origins) == 200

root = run.parent.parent
request = root/'anki-acao-pedido.json'
response = root/'anki-acao-resposta.json'
receipt = run/'rearmado.json'
pending = run/'pedido-rearmar.json'
anki = Anki()

def members(fid):
    with sqlite3.connect(COLECAO.as_uri()+'?mode=ro', uri=True) as db:
        db.execute('begin')
        marks = ','.join('?' for _ in origins)
        rows = db.execute(
            f'select id,did,odid from cards where id in ({marks})', tuple(origins)
        ).fetchall()
        if not db.execute('select 1 from decks where id=?',(fid,)).fetchone():
            return {}
        return {cid: odid if did==fid else did for cid,did,odid in rows if did==fid or not odid}

def verify(result):
    fid = result['id']
    deadline = time.monotonic() + 20
    while members(fid) != origins:
        if time.monotonic() >= deadline:
            raise RuntimeError('O banco do Anki ainda não confirmou a seleção.')
        time.sleep(0.5)
    profile = COLECAO.parent
    registry = json.loads((profile/'nebli-estudo-fsrs.json').read_text())
    entry = registry[str(fid)]
    assert {int(cid):home for cid,home in entry['origens'].items()} == origins
    assert entry['nome'] == name and entry['suspensos'] == suspended
    suspension_log = json.loads((profile/'nebli-estudo-suspensos.json').read_text())
    assert {int(cid) for cid,value in suspension_log.items() if value==fid} <= set(suspended)

def accepted(data):
    try:
        result = json.loads(response.read_text())
    except (FileNotFoundError,json.JSONDecodeError):
        return None
    if result.get('pedido_id') != data['pedido_id']:
        return None
    if result.get('erro'):
        raise RuntimeError(result['erro'])
    return result

def save_with_sync(result):
    SYNC_PENDENTE.write_text(now(),encoding='utf-8')
    try:
        if not em_tela(anki):
            anki('sync')
            SYNC_PENDENTE.unlink(missing_ok=True)
            result['sync'] = 'solicitado ao Anki'
        else:
            result['sync'] = 'pendente: em revisão'
    except RuntimeError as exc:
        result['sync'] = f'pendente: {exc}'
    receipt.write_text(json.dumps(result,ensure_ascii=False,indent=1))
    print(result)

if receipt.exists():
    result = json.loads(receipt.read_text())
    verify(result)
    if str(result.get('sync','')).startswith('pendente'):
        save_with_sync(result)
    else:
        print(result)
    raise SystemExit(0)

result = accepted(json.loads(pending.read_text())) if pending.exists() else None
if not result:
    wait_for_idle(anki)
    data = dict(acao='estudar_selecao', deck=name, grupos=groups, suspensos=suspended,
                pedido_id=uuid.uuid4().hex, fsrs_ao_excluir=True)
    with escrita(anki, name, sync=False):
        if em_tela(anki) or request.exists():
            raise SystemExit('Anki voltou à revisão ou há outro pedido pendente.')
        pending.write_text(json.dumps(data,ensure_ascii=False,indent=1))
        temporary = run/'pedido-rearmar.tmp'
        temporary.write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
        temporary.replace(request)
        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            result = accepted(data)
            if result:
                break
            time.sleep(0.25)
        else:
            if request.exists() and json.loads(request.read_text()).get('pedido_id') == data['pedido_id']:
                request.unlink()
            raise RuntimeError('O complemento não confirmou a instalação.')
assert result['cards'] == 200 and result['fsrs_ao_excluir']
verify(result)
save_with_sync(result)
