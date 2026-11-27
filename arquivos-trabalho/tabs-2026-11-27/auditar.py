"""Triagem de formato e amostra representativa, sem declarar revisão científica."""
from collections import Counter,defaultdict
from pathlib import Path
import json
import re
import sqlite3
from nebli import explicacoes as e

P=Path(__file__).resolve().parent
cards={c['cardId']:c for c in json.loads((P/'cards.json').read_text())}

def main():
    db=sqlite3.connect(P/'rascunhos.sqlite')
    report={'aptos':[],'pendentes':{},'amostra':[]}
    groups=defaultdict(list)
    for cid,status,body,reason in db.execute('select card_id,status,texto,motivo from explicacoes'):
        if status!='ok': report['pendentes'][cid]=reason; continue
        answer=json.loads((P/'respostas'/f'{cid}.json').read_text())
        c=cards[cid]
        payload=e.item(None,c)[0]
        problem=e.problema_estilo(body) or e.problema_abertura(body,payload,answer.get('abertura_nova',[]))
        blocks=re.split(r'\n\s*\n',body.strip())
        if not problem and (not re.search(r'\*\*[^*]+\*\*',blocks[0]) or not re.search(r'\*\*[^*]+\*\*',blocks[-1])): problem='abertura/fim sem destaque'
        if not problem and e.TOPICO.match(blocks[-1]): problem='fim em tópicos'
        if not problem and not e.ler_fontes(db,cid,body): problem='fontes ausentes'
        if problem: report['pendentes'][cid]=problem
        else:
            report['aptos'].append(cid)
            groups[c['deckName']].append(cid)
    for deck,ids in groups.items():
        chosen=sorted(ids)[len(ids)//2]
        report['amostra'].append(chosen)
    (P/'triagem.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
    print('Formato:',len(report['aptos']),'aptos;',len(report['pendentes']),'pendentes; amostra',len(report['amostra']))
    print(Counter(report['pendentes'].values()))

if __name__=='__main__':main()
