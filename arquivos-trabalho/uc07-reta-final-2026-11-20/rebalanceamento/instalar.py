import json
import sqlite3
import time
import uuid
from pathlib import Path

from nebli.decks import Anki, SYNC_PENDENTE, em_tela, escrita, now
from nebli.suspensoes import COLECAO

run = Path(__file__).resolve().parent
initial = json.loads((run.parent / 'instalado.json').read_text())
old = {c['id']: c for c in json.loads((run.parent / 'selecao.json').read_text())}
selected = {c['id']: c for c in json.loads((run / 'selecao.json').read_text())}
deck_id = initial['id']
name = initial['nome']
groups = [[cid for cid,c in selected.items() if c['core']==core] for core in (True,False)]
suspended = {cid for cid,c in selected.items() if c['suspended']}
assert len(selected) == len(old) == 200
ids = sorted(old.keys() | selected.keys())
placeholders = ','.join('?' for _ in ids)

def snapshot():
    with sqlite3.connect(COLECAO.as_uri() + '?mode=ro', uri=True) as db:
        cards = {row[0]: row[1:] for row in db.execute(f"""
            select id,nid,did,odid,queue,type,reps,lapses,ivl,due,odue,flags,data
            from cards where id in ({placeholders})
        """, ids)}
        logs = db.execute(f'select * from revlog where cid in ({placeholders}) order by id', ids).fetchall()
        notes = db.execute(f'select id,flds,tags from notes where id in (select nid from cards where id in ({placeholders})) order by id',ids).fetchall()
        members = {row[0] for row in db.execute('select id from cards where did=?',(deck_id,))}
    return cards,logs,notes,members

def check(before, after):
    rows, logs, notes, members = after
    assert (before[1],before[2]) == (logs,notes)
    assert set(rows) == set(before[0]) == set(ids)
    assert members == set(selected)
    for cid, prior in before[0].items():
        nid,did,odid,queue,kind,reps,lapses,ivl,due,odue,flags,data = prior
        home = odid or did
        position = odue if odid else due
        cur = rows[cid]
        assert cur[0] == nid and cur[4:8] == (kind,reps,lapses,ivl) and cur[-2:] == (flags,data),cid
        if cid in members:
            assert cur[1:4] == (deck_id,home,0) and cur[9] == position,cid
        else:
            restored = -1 if old[cid]['queue']==-1 else 0
            assert cur[1:4] == (home,0,restored) and cur[8:10] == (position,0),cid
    assert max(rows[cid][8] for cid in groups[0]) < min(rows[cid][8] for cid in groups[1])
    ledger = json.loads((COLECAO.parent/'nebli-estudo-suspensos.json').read_text())
    assert {int(cid) for cid,fid in ledger.items() if fid==deck_id} == suspended
    return len(notes)

def read_result(result, before, after):
    len_notes=check(before,after)
    result.update(mantidos=len(old.keys()&selected.keys()), novatos=len(selected.keys()-old.keys()),
                  restaurados=sum(c['queue']==-1 for cid,c in old.items() if cid not in selected),
                  notas_conferidas=len({after[0][cid][0] for cid in selected}),
                  notas_intactas=len_notes, verificacao='origens, filas, revlog, flags e ordem confirmados')
    return result

def sync_result(result):
    SYNC_PENDENTE.write_text(now(), encoding='utf-8')
    try:
        if not em_tela(anki):
            anki('sync')
            SYNC_PENDENTE.unlink(missing_ok=True)
            result['sync']='solicitado ao Anki'
        else:
            result['sync']='pendente: em revisão'
    except RuntimeError as exc:
        result['sync']=f'pendente: {exc}'
    installed.write_text(json.dumps(result,ensure_ascii=False,indent=1))
    print(result)

anki = Anki()
installed = run/'instalado.json'
request = run.parent.parent/'anki-acao-pedido.json'
response = run.parent.parent/'anki-acao-resposta.json'
if installed.exists():
    _, _, _, members = snapshot()
    assert members == set(selected)
    print(installed.read_text())
    raise SystemExit(0)
manifest_path = run/'manifesto.json'
if manifest_path.exists():
    previous = json.loads(manifest_path.read_text())
    answer = json.loads(response.read_text())
    if answer.get('pedido_id') == previous['pedido']['pedido_id'] and answer.get('id') == deck_id:
        live = snapshot()
        assert not live[1], 'Houve estudo depois da instalação e antes da conferência.'
        saved = {int(cid):tuple(row) for cid,row in previous['antes'].items()}
        sync_result(read_result(answer, (saved, [], live[2], set(old)), live))
        raise SystemExit(0)
if em_tela(anki):
    raise SystemExit('Anki em revisão. Aguardar intervalo.')
token = uuid.uuid4().hex
payload = dict(acao='estudar_selecao', deck=name, grupos=groups, suspensos=sorted(suspended),
               substituir={'id':deck_id,'members':sorted(old)}, pedido_id=token)
with escrita(anki, name, sync=False):
    if em_tela(anki) or request.exists():
        raise SystemExit('Anki voltou à revisão ou existe outro pedido pendente.')
    before = snapshot()
    assert before[3] == set(old) and not before[1], 'Algum card já foi estudado ou saiu do filtrado.'
    manifest = {'pedido':payload,'antes':before[0],'suspensos_anteriores':sorted(c for c in old if old[c]['queue']==-1)}
    manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=1))
    tmp = run/'pedido.tmp'
    tmp.write_text(json.dumps(payload,ensure_ascii=False), encoding='utf-8')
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
        raise RuntimeError('O complemento não confirmou o pedido no intervalo de escrita.')
    if result.get('erro'):
        raise RuntimeError(result['erro'])
    assert result['id']==deck_id and result['cards']==len(selected),result
    deadline=time.monotonic()+6
    after=snapshot()
    while after[3]!=set(selected) and time.monotonic()<deadline:
        time.sleep(0.25)
        after=snapshot()
    result = read_result(result,before,after)
    installed.write_text(json.dumps(result,ensure_ascii=False,indent=1))
sync_result(result)
