"""Reancora só Tabs cujo conteúdo do card não mudou; não gera nem reescreve Tab."""
import json,sys,sqlite3
from pathlib import Path
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parents[1]))
from nebli.explicacoes import store_path,card_hash
plan=json.loads((P/'plano.json').read_text())['notas'];before={n['noteId']:n for n in json.loads((P/'backup-notas-antes.json').read_text())};after={n['noteId']:n for n in json.loads((P/'readback.json').read_text())}
def h(n,ord):return card_hash([v['value'] for v in sorted(n['fields'].values(),key=lambda v:v['order'])],ord)
# Ordinais dos cards existentes, nunca coleção SQLite viva.
cs=json.loads((P/'backup-cards-antes.json').read_text());old=[];db=sqlite3.connect(store_path(),timeout=10);db.execute('pragma busy_timeout=10000');count=0
for c in cs:
 nid=c['note'];e=plan[str(nid)]
 if nid not in after or set(e['origens'])-{'destaques'}:continue
 if set(e['fields'])-{'Text','NEBLI_Comentario'}:continue
 oldhash=h(before[nid],c['ord']);newhash=h(after[nid],c['ord'])
 if oldhash==newhash:continue
 row=db.execute('select card_id,note_id,hash,status from explicacoes where card_id=? and hash=?',(c['cardId'],oldhash)).fetchone()
 if not row:continue
 old.append({'card':c['cardId'],'antes':oldhash,'depois':newhash,'status':row[3]})
 count+=db.execute('update explicacoes set hash=? where card_id=? and hash=?',(newhash,c['cardId'],oldhash)).rowcount
 if db.execute("select 1 from sqlite_master where type='table' and name='explicacao_imagens'").fetchone():db.execute('update explicacao_imagens set hash=? where card_id=? and hash=?',(newhash,c['cardId'],oldhash))
(P/'tabs-reancorados.json').write_text(json.dumps(old,ensure_ascii=False,indent=1));db.commit();db.close();print(count,'Tabs preservados, sem gerar texto novo')
