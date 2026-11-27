"""Somente cores; a seleção por fontes será aplicada após incorporar as provas novas."""
import json
from pathlib import Path
from collections import Counter
from nebli.decks import Anki, escrita, em_tela, now
from nebli.preflight import chunks

P=Path(__file__).resolve().parent
plan=json.loads((P/'plano.json').read_text())['cards']
A=Anki()
def infos(ids): return [c for b in chunks(ids) for c in A('cardsInfo',cards=b)]
def stable(c):
    return {k:c[k] for k in ['note','ord','reps','lapses','due','interval','factor','queue','type','fields']}
receipt={'inicio':now(),'alterados':[],'protegidos':[],'estado':'iniciado'}
with escrita(A,'UC07 cores por origem 11/11',sync=False):
    before=infos([r['card_id'] for r in plan])
    (P/'antes-cores.json').write_text(json.dumps(before,ensure_ascii=False,indent=1))
    want={r['card_id']:r['flag'] for r in plan}
    protected=em_tela(A)
    todo=[]
    for c in before:
        if c['note'] in protected:
            receipt['protegidos'].append(c['cardId']); continue
        if c['flags']!=want[c['cardId']]: todo.append(c['cardId'])
    for batch in chunks(todo,100):
        protected=em_tela(A)
        bm={c['cardId']:c for c in before}
        safe=[cid for cid in batch if bm[cid]['note'] not in protected]
        receipt['protegidos'].extend(cid for cid in batch if cid not in safe)
        actions=[{'action':'setSpecificValueOfCard','params':{'card':cid,'keys':['flags'],'newValues':[want[cid]],'warning_check':True}} for cid in safe]
        result=A('multi',actions=actions)
        assert len(result)==len(actions)
        assert not any(isinstance(r,dict) and r.get('error') for r in result), result
        receipt['alterados'].extend(safe)
        (P/'cores-aplicacao.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=1))
    after=infos([r['card_id'] for r in plan])
    bm={c['cardId']:c for c in before}
    for c in after:
        assert stable(c)==stable(bm[c['cardId']]),f"Mudança fora de cor: {c['cardId']}"
        if c['cardId'] not in receipt['protegidos']: assert c['flags']==want[c['cardId']]
    receipt.update(fim=now(),estado='conferido',cores=dict(Counter(c['flags'] for c in after)))
    (P/'cores-depois.json').write_text(json.dumps(after,ensure_ascii=False,indent=1))
    (P/'cores-aplicacao.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=1))
print(json.dumps({k:v if k!='alterados' else len(v) for k,v in receipt.items()},ensure_ascii=False))
