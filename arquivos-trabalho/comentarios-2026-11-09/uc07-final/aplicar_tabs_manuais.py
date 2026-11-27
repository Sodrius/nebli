import sys,json,sqlite3,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from nebli.explicacoes import Anki,collect,open_store,store_path,card_hash,STYLE,style_version,problema_estilo
from nebli.rotulos import canonical
from nebli.nomes_anatomicos import nome_minimo
P=Path(__file__).parent;D=json.loads((P/'tabs-manuais.json').read_text());A=Anki();db=open_store();backup=P/'tabs-antes-manuais.sqlite'
if not backup.exists():
 with sqlite3.connect(backup)as out:db.backup(out)
written=[]
for c in collect(A,'deck:*UC07*'):
 if not canonical(c['deckName']).startswith('NEBLI::UC07::'):continue
 name=nome_minimo(c['fields'].get('Nome PT',{}).get('value',''))
 if name not in D:continue
 text=D[name];assert not problema_estilo(text),(name,problema_estilo(text))
 vals=[f['value']for f in sorted(c['fields'].values(),key=lambda f:f['order'])];digest=card_hash(vals,c['ord']);row=db.execute('select hash,status from explicacoes where card_id=?',(c['cardId'],)).fetchone()
 if row==(digest,'ok'):continue
 db.execute('insert or replace into explicacoes values (?,?,?,?,?,?,?,?,?)',(c['cardId'],c['note'],digest,'ok',text,None,style_version(STYLE.read_text()),'codex-orquestrador-revisao-20261110',time.strftime('%Y-%m-%d %H:%M:%S')));written.append({'cid':c['cardId'],'nid':c['note'],'nome':name,'hash':digest})
db.commit();(P/'tabs-manuais-aplicados.json').write_text(json.dumps(written,ensure_ascii=False,indent=1));print('Tabs escritos e estrutura validada:',len(written))
