import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki
P=Path(__file__).parent;A=Anki()
def save(n,x):(P/n).write_text(json.dumps(x,ensure_ascii=False,indent=1))
if '--reconcile' in sys.argv:
 d=json.loads((P/'propostas.json').read_text());ids=list(map(int,d));out=[]
 for i in range(0,len(ids),300):out+=A('notesInfo',notes=ids[i:i+300])
 save('vivo-final.json',out);from nebli.rodada_comentarios import pendencias
 save('pendencias-final.json',pendencias(A));print(len(out));raise SystemExit
if '--originais' in sys.argv:
 pairs=json.loads((P/'pares-anking.json').read_text());ids=sorted({s for _,s,_ in pairs if s});out=[]
 for i in range(0,len(ids),300):out+=A('notesInfo',notes=ids[i:i+300])
 save('anking-originais.json',out);print(len(out));raise SystemExit
if '--pending' in sys.argv:
 pending=json.loads((P/'pendencias-final.json').read_text());r=json.loads((P/'RODADA.json').read_text());seen={i['nid']for i in r['itens']};ids=[int(k)for k in pending if int(k)not in seen]
 save('novas-notas.json',A('notesInfo',notes=ids));print(len(ids));raise SystemExit
if '--download' in sys.argv:
 import urllib.request
 url=sys.argv[sys.argv.index('--download')+1];out=P/'img'/sys.argv[-1]
 urllib.request.urlretrieve(url,out);print(out);raise SystemExit
if '--refs' in sys.argv:
 from nebli.nomes_anatomicos import nome_minimo
 old=json.loads((P.parent/'comentarios-2026-11-09/inventario-notas.json').read_text())
 ids=[n['noteId']for n in old if n['modelName']=='NEBLI Kenhub Referência v1'and nome_minimo(n['fields']['Nome PT']['value'])!=n['fields']['Nome PT']['value']]
 save('referencias-atuais.json',A('notesInfo',notes=ids));save('css-ref.json',A('modelStyling',modelName='NEBLI Kenhub Referência v1'));print(len(ids));raise SystemExit
if '--extra' in sys.argv:
 queries={'pedis':'"tinea pedis"','steroid':'"glucocorticoid receptor"','liver':'"Impressão" "fígado"','crispr':'tracrRNA','hbv':'"hepatitis B" "age"'}
 out={}
 for k,q in queries.items():
  ids=A('findNotes',query=q);out[k]=A('notesInfo',notes=ids) if ids else []
 save('acervo-extra.json',out);print({k:len(v)for k,v in out.items()});raise SystemExit
r=json.loads((P/'RODADA.json').read_text());ids={i['nid'] for i in r['itens']}
for q in ['deck:NEBLI*','deck:*UC07*','tag:NEBLI::comando::*','NEBLI_Comentario:_*']:
 ids.update(A('findNotes',query=q))
ns=[]
for i in range(0,len(ids),400):ns+=A('notesInfo',notes=sorted(ids)[i:i+400])
save('notas.json',ns);cs=[];cids=[c for n in ns for c in n['cards']]
for i in range(0,len(cids),400):
 cs +=[{k:v for k,v in c.items() if k not in ('question','answer','fields')} for c in A('cardsInfo',cards=cids[i:i+400])]
save('cards.json',cs)
models={n['modelName']for n in ns if n['noteId']in {i['nid']for i in r['itens']}}
save('css.json',{m:A('modelStyling',modelName=m)['css']for m in models});save('templates.json',{m:A('modelTemplates',modelName=m)for m in models})
from nebli.exemplares import liked_cards
save('likes.json',liked_cards());print(len(ns),'notas',len(cs),'cards')
