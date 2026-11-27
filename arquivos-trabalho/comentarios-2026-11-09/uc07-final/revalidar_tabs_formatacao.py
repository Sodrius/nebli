"""Revalidar sem regenerar quando o conteúdo pedagógico permaneceu igual.
Só usa snapshots cujo hash integral corresponde exatamente ao Tab salvo.
Não aprova conteúdo científico alterado, imagem-base nova ou Tab marcado ruim.
"""
import sys,json,re,hashlib,html,sqlite3
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from nebli.explicacoes import Anki,collect,open_store,card_hash
from nebli.nomes_anatomicos import nome_minimo
P=Path(__file__).parent;ROOT=P.parents[2];M=Path((P.parent/'media-path.txt').read_text().strip());history={}
paths=[P/'notas.json',P.parent/'inventario-notas.json',ROOT/'arquivos-trabalho/comentarios-2026-11-10/backup/notas-0.json',ROOT/'arquivos-trabalho/comentarios-2026-11-10/notas.json']
for file in paths:
 if not file.exists():continue
 for n in json.loads(file.read_text()):
  if isinstance(n,dict)and'noteId'in n:history.setdefault(n['noteId'],[]).append(n)
meta={'NEBLI_Comentario','NEBLI_Resposta','Fonte','ID (hidden)'};cache={}
def normal(k,v,io):
 if k in meta or io and k in {'MascaraP','MascaraR','Pergunta','Sinonimos'}:return None
 def media(m):
  name=html.unescape(m[1]);f=M/name
  if name not in cache:cache[name]=hashlib.sha256(f.read_bytes()).hexdigest()if f.is_file()else name
  return ' [imagem:'+cache[name]+'] '
 v=re.sub(r'<img[^>]+src="([^"]+)"[^>]*>',media,v)
 v=re.sub(r'<br\s*/?>|</div>|</p>|</li>',' ',v,flags=re.I);v=html.unescape(re.sub('<[^>]+>','',v));v=re.sub(r'\s+',' ',v).strip()
 return nome_minimo(v)if k=='Nome PT'else v
A=Anki();db=open_store();backup=P/'tabs-antes-revalidar.sqlite'
if not backup.exists():
 with sqlite3.connect(backup)as target:db.backup(target)
rows=[];unmatched=[]
for c in collect(A,'deck:NEBLI*'):
 fs=c['fields'];ordered=[f['value']for f in sorted(fs.values(),key=lambda f:f['order'])];newhash=card_hash(ordered,c['ord']);saved=db.execute('select hash,status,texto from explicacoes where card_id=?',(c['cardId'],)).fetchone()
 if not saved or saved[0]==newhash or saved[1]!='ok' or not saved[2]:continue
 current={k:f['value']for k,f in fs.items()};io='Nome PT'in fs and'Imagem'in fs
 for old in history.get(c['note'],[]):
  before={k:f['value']for k,f in old['fields'].items()};vals=[f['value']for f in sorted(old['fields'].values(),key=lambda f:f['order'])]
  if card_hash(vals,c['ord'])!=saved[0]:continue
  keys=set(before)|set(current);changes=[k for k in keys if normal(k,before.get(k,''),io)!=normal(k,current.get(k,''),io)]
  if changes:continue
  db.execute('update explicacoes set hash=? where card_id=? and hash=? and status=?',(newhash,c['cardId'],saved[0],'ok'));rows.append({'cid':c['cardId'],'nid':c['note'],'hash_anterior':saved[0],'hash_atual':newhash,'texto_preservado_sha256':hashlib.sha256(saved[2].encode()).hexdigest(),'campos_alterados':[k for k in keys if before.get(k,'')!=current.get(k,'')],'criterio':'Mesmo conteúdo pedagógico; metadados/ênfase/tamanho ou sobreposiçãoIO com mesmo alvo e mesma imagem-base. Snapshot integral confere com hash antigo.'});break
 else:unmatched.append(c['cardId'])
db.commit();(P/'tabs-revalidados.json').write_text(json.dumps({'revalidados':rows,'ainda_precisam_geracao':unmatched},ensure_ascii=False,indent=1));print('Tabs preservados após comparação exata:',len(rows),'; ainda precisam geração:',len(unmatched))
