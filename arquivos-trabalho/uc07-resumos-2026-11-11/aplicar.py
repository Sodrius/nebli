"""Aplicação por IDs, snapshot integral, proteção de tela e auditoria do resultado."""
import json, hashlib, sys, time
from pathlib import Path
from collections import Counter
from nebli.decks import Anki, escrita, em_tela, now
from nebli.preflight import chunks, deck_query
from nebli.rotulos import canonical

P=Path(__file__).resolve().parent
plan=json.loads((P/'plano.json').read_text())
assert hashlib.sha256((P/'antes.json').read_bytes()).hexdigest()==plan['snapshot_sha256']
before=json.loads((P/'antes.json').read_text())
original={c['cardId']:c for c in before['cards']}
rows={r['card_id']:r for r in plan['cards']}
assert len(rows)==len(original)>0
A=Anki()
def tela_segura():
    for _ in range(60):
        try: return em_tela(A)
        except RuntimeError as exc:
            if str(exc) != 'guiCurrentCard: A collection operation is active.': raise
            time.sleep(.5)
    raise RuntimeError('Anki ocupado; lote adiado sem tocar a tela.')
def infos(ids): return [c for b in chunks(list(ids)) for c in A('cardsInfo',cards=b)]
def check_source(c):
    old=original[c['cardId']]
    assert c['note']==old['note'] and c['ord']==old['ord']
    assert c['fields']==old['fields'], f"Conteúdo mudou: {c['cardId']}"
    assert canonical(c['deckName'])==canonical(old['deckName'])

live=infos(rows)
for c in live: check_source(c)
if '--aplicar' not in sys.argv:
    print(Counter((r['ativo'],r['flag']) for r in rows.values()))
    print('Somente leitura; usar --aplicar para aplicar o plano por IDs.')
    raise SystemExit

receipt={'inicio':now(),'alterados':[],'protegidos':[],'estado':'em andamento'}
def save(): (P/'aplicacao.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=1))
save()
with escrita(A,'UC07: cores por origem e seleção temporária por resumos 11/11',sync=False):
    root=[d for d in A('deckNames') if canonical(d)=='NEBLI::UC07']
    assert len(root)==1
    assert set(A('findCards',query=deck_query(root[0])))==set(rows), 'Árvore UC07 mudou; refazer inventário.'
    current=infos(rows)
    baseline={c['cardId']:c for c in current}
    (P/'antes-selecao.json').write_text(json.dumps(current,ensure_ascii=False,indent=1))
    for c in current: check_source(c)
    todo=[c['cardId'] for c in current if (c['queue']!=-1)!=rows[c['cardId']]['ativo']]
    for batch in chunks(todo,100):
        protected=tela_segura()
        safe=[cid for cid in batch if baseline[cid]['note'] not in protected]
        receipt['protegidos'].extend(cid for cid in batch if cid not in safe)
        # Verifica de novo o estado do lote; conteúdo alterado ou suspensão pessoal
        # durante a janela é adiado em vez de sobrescrito silenciosamente.
        live_batch=infos(safe)
        actions=[]
        for c in live_batch:
            check_source(c)
            cid=c['cardId']; b=baseline[cid]
            if c['queue']!=b['queue'] or c['reps']!=b['reps']:
                receipt['protegidos'].append(cid); continue
            actions.append({'action':'unsuspend' if rows[cid]['ativo'] else 'suspend','params':{'cards':[cid]}})
        result=A('multi',actions=actions) if actions else []
        assert len(result)==len(actions)
        assert not any(isinstance(r,dict) and r.get('error') for r in result), result
        receipt['alterados'].extend(act['params']['cards'][0] for act in actions); save()
    after=infos(rows)
    wrong=[]
    for c in after:
        check_source(c)
        old=baseline[c['cardId']]
        assert (c['reps'],c['lapses'])==(old['reps'],old['lapses'])
        # Suspensão não altera o vencimento, intervalo nem histórico.
        assert (c['due'],c['interval'],c['factor'],c['type'])==(old['due'],old['interval'],old['factor'],old['type'])
        r=rows[c['cardId']]
        if c['cardId'] not in receipt['protegidos'] and (c['queue']!=-1)!=r['ativo']: wrong.append(c['cardId'])
    receipt.update(fim=now(),divergentes=wrong,estado='conferido' if not wrong else 'divergente',
                   ativos=sum(c['queue']!=-1 for c in after),suspensos=sum(c['queue']==-1 for c in after),
                   cores=dict(Counter(c['flags'] for c in after)))
    (P/'depois.json').write_text(json.dumps(after,ensure_ascii=False,indent=1)); save()
assert not wrong
print(json.dumps({k:len(v) if k=='alterados' else v for k,v in receipt.items()},ensure_ascii=False))
