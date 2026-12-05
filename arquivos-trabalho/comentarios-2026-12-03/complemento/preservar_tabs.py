import json,sys,sqlite3,re,html
from pathlib import Path
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parents[1]))
from nebli.explicacoes import store_path,card_hash
before={n['noteId']:n for n in json.loads((P/'backup-notas-antes.json').read_text())};after={n['noteId']:n for n in json.loads((P/'readback.json').read_text())};cs=json.loads((P/'backup-cards-antes.json').read_text());out=[]
def values(n):return [v['value'] for v in sorted(n['fields'].values(),key=lambda v:v['order'])]
def plain(s):return html.unescape(re.sub('<[^>]*>','',s))
db=sqlite3.connect(store_path(),timeout=10);db.execute('pragma busy_timeout=10000')
for c in cs:
 nid=c['note'];b=before[nid];a=after.get(nid)
 if not a:continue
 bf={k:v['value'] for k,v in b['fields'].items() if k!='NEBLI_Comentario'};af={k:v['value'] for k,v in a['fields'].items() if k!='NEBLI_Comentario'}
 if any(plain(bf[k])!=plain(af.get(k,'')) for k in bf):continue
 old=card_hash(values(b),c['ord']);new=card_hash(values(a),c['ord'])
 if old==new:continue
 n=db.execute('update explicacoes set hash=? where card_id=? and hash=?',(new,c['cardId'],old)).rowcount
 if n:
  if db.execute("select 1 from sqlite_master where name='explicacao_imagens'").fetchone():db.execute('update explicacao_imagens set hash=? where card_id=? and hash=?',(new,c['cardId'],old))
  out.append({'cid':c['cardId'],'antes':old,'depois':new})
db.commit();db.close();(P/'tabs-reancorados.json').write_text(json.dumps(out,ensure_ascii=False,indent=1));print(len(out),'Tabs reancorados; nenhuma geração')
