"""Gera no SQLite isolado contra os campos propostos; não escreve no add-on."""
import copy,json,sqlite3,sys
from pathlib import Path
from nebli.decks import Anki
from nebli.explicacoes import generate
C=Path(__file__).parent;A=Anki();P=json.loads((C/'propostas.json').read_text());cards=json.loads((C/'cards-alvo-preparacao.json').read_text());ids={c['cardId']for c in cards};notes={int(k)for k in P};notes=notes.intersection(map(int,sys.argv[1:]))if len(sys.argv)>1 else notes;tags={t for n in json.loads((C/'notas-antes-com-similares.json').read_text())for t in n['tags']if t.startswith(('NEBLI::2026-','NEBLI::run::'))};q='('+' or '.join('"tag:'+t+'"'for t in sorted(tags))+') ('+' or '.join('nid:'+str(n)for n in sorted(notes))+')'
def staged(action,**params):
    answer=A(action,**params)
    if action=='cardsInfo':
        for c in answer:
            if c['note']in notes:
                for k,v in P[str(c['note'])]['fields'].items():c['fields'][k]['value']=v
    return answer
with sqlite3.connect(C/'tabs-preparados.sqlite')as db:generate(staged,q,db=db,backend='codex',workers=5,batch_size=25,pending_only=True)
