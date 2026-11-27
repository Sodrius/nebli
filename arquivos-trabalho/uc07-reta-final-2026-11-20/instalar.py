import json
import sqlite3
import time
import uuid
from pathlib import Path

from nebli.decks import Anki, SYNC_PENDENTE, em_tela, escrita, now
from nebli.suspensoes import COLECAO

run = Path(__file__).resolve().parent
selection = json.loads((run / 'selecao.json').read_text())
name = 'UC07 · Reta final de Neuroanatomia'
ids = [c['id'] for c in selection]
groups = [
    [c['id'] for c in selection if c['topic'].startswith('Pares cranianos')],
    [c['id'] for c in selection if c['topic'].startswith('Neuroanatomia')],
]
assert len(ids) == len(set(ids)) == 200

def snapshot():
    placeholders = ','.join('?' for _ in ids)
    with sqlite3.connect(COLECAO.as_uri() + '?mode=ro', uri=True) as db:
        db.create_collation('unicase', lambda a,b: (a.casefold()>b.casefold())-(a.casefold()<b.casefold()))
        cards = db.execute(f"""
            select id,nid,did,odid,queue,type,reps,lapses,ivl,due,odue,flags,data from cards
            where id in ({placeholders}) order by id
        """, ids).fetchall()
        logs = db.execute(f'select * from revlog where cid in ({placeholders}) order by id', ids).fetchall()
        notes = db.execute(f'select id, flds, tags from notes where id in (select nid from cards where id in ({placeholders})) order by id',ids).fetchall()
    return cards,logs,notes

anki = Anki()
installed = run / 'instalado.json'

def sync_if_idle():
    SYNC_PENDENTE.write_text(now(), encoding='utf-8')
    try:
        if em_tela(anki):
            return 'pendente: Anki em revisão'
        anki('sync')
    except RuntimeError as exc:
        return f'pendente: {exc}'
    SYNC_PENDENTE.unlink(missing_ok=True)
    return 'solicitado ao Anki'

if installed.exists():
    result = json.loads(installed.read_text())
    cards, _, _ = snapshot()
    assert {row[0] for row in cards if row[2] == result['id']} == set(ids)
    result['sync'] = sync_if_idle()
    installed.write_text(json.dumps(result,ensure_ascii=False,indent=1))
    print(result)
    raise SystemExit(0)
if em_tela(anki):
    raise SystemExit('Anki em revisão. Aguardar intervalo.')
request = run.parent / 'anki-acao-pedido.json'
response = run.parent / 'anki-acao-resposta.json'
token = uuid.uuid4().hex
payload = dict(acao='estudar_selecao', deck=name, grupos=groups,
               suspensos=[c['id'] for c in selection if c['queue']==-1], pedido_id=token)

with escrita(anki, name, sync=False):
    if em_tela(anki) or request.exists():
        raise SystemExit('Anki voltou à revisão ou existe outro pedido pendente.')
    before, logs, notes = snapshot()
    manifest = {'payload':payload, 'antes':before, 'revlog_total':len(logs)}
    (run / 'manifesto.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=1))
    temporary = run / 'pedido.tmp'
    temporary.write_text(json.dumps(payload,ensure_ascii=False), encoding='utf-8')
    temporary.replace(request)
    deadline = time.monotonic()+18
    while time.monotonic() < deadline:
        try:
            result = json.loads(response.read_text())
        except (FileNotFoundError, json.JSONDecodeError):
            result = {}
        if result.get('pedido_id') == token:
            break
        time.sleep(0.25)
    else:
        if request.exists() and json.loads(request.read_text()).get('pedido_id') == token:
            request.unlink()
        raise RuntimeError('O complemento não confirmou o pedido no intervalo de escrita.')
    if result.get('erro'):
        raise RuntimeError(result['erro'])
    deadline = time.monotonic() + 5
    after, later_logs, later_notes = snapshot()
    while any(row[2] != result['id'] for row in after) and time.monotonic() < deadline:
        time.sleep(0.25)
        after, later_logs, later_notes = snapshot()
    assert len(after) == len(before) == 200
    assert logs == later_logs and notes == later_notes
    for original, filtered in zip(before, after):
        cid, nid, did, odid, queue, kind, reps, lapses, ivl, due, odue, flags, data = original
        assert filtered[:4] == (cid,nid,result['id'],did)
        assert filtered[4:9] == (0,kind,reps,lapses,ivl)
        assert filtered[-3:] == (due,flags,data)
    assert sorted(anki('findCards',query=f'did:{result["id"]} -is:suspended')) == sorted(ids)
    live = next(d for d,i in anki('deckNamesAndIds').items() if i == result['id'])
    assert live == name
    installed.write_text(json.dumps({**result, 'ids_conferidos':len(after),
        'notas_conferidas':len(notes), 'historico_preservado':True}, ensure_ascii=False,indent=1))
    print(result)
