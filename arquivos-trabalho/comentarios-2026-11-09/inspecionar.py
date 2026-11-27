import json,sys
sys.path.insert(0,str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from pathlib import Path
from nebli.decks import Anki
P=Path(__file__).parent;A=Anki()
def save(n,x):(P/n).write_text(json.dumps(x,ensure_ascii=False))
if '--busca' in sys.argv:
 queries=['puborectalis','swallowing','dysbiosis','slow wave','tinea pedis','glucocorticoid receptor','opsonization','cavitation','major basic protein','pancreatic bud','splenorenal','respiratory virus','newborn HBV','viremia','repressor','plaque assay','gastric stem','granulation','lines of Zahn'];found={}
 for q in queries:
  ids=A('findNotes',query='"'+q+'"');found[q]=A('notesInfo',notes=ids[:12])if ids else []
 save('busca-imagens-acervo.json',found);print({q:len(v)for q,v in found.items()});raise SystemExit
if '--etimo' in sys.argv:
 from nebli.rotulos import canonical
 names=A('deckNames');configs={}
 for target in ['NEBLI','NEBLI::Etimologia']:
  name=next((n for n in names if canonical(n)==target),None)
  if name:configs[target]=A('getDeckConfig',deck=name)
 save('etimologia-configs.json',configs)
 import sqlite3
 collection=Path.home()/'Library/Application Support/Anki2/User 1/collection.anki2'
 with sqlite3.connect('file:'+str(collection)+'?mode=ro',uri=True)as db:
  conf_raw=db.execute('select conf from col').fetchone()[0];conf=json.loads(conf_raw)if conf_raw else {};keys={k:v for k,v in conf.items()if k in ['curDeck','activeDecks','newSpread']}
  try:keys['config_table']={k:(v.decode()if isinstance(v,bytes)else v)for k,v in db.execute("select key,val from config where key in ('curDeck','activeDecks','newSpread')")}
  except sqlite3.OperationalError:pass
 save('etimologia-selecao.json',keys);save('decks-ids.json',A('deckNamesAndIds'))
 name=next(n for n in names if canonical(n)=='NEBLI::Etimologia');save('etimologia-stats.json',A('getDeckStats',decks=[name]));print('seleção',keys);print('estatísticas de etimologia lidas');raise SystemExit
if '--css' in sys.argv:
 models=['NEBLI Kenhub IO v1','NEBLI UC07 AnKing v1','NEBLI AnKing independente - v3','NEBLI Kenhub Referência v1'];save('css-vivo.json',{m:A('modelStyling',modelName=m)['css']for m in models});print('CSS vivo lido');raise SystemExit
if '--delta' in sys.argv:
 r=json.loads((P/'coleta-2/RODADA.json').read_text());save('comentarios-notas-atual.json',A('notesInfo',notes=[x['nid']for x in r['itens']]))
 print('comentários atuais coletados');raise SystemExit
ns=json.loads((P/'inventario-notas.json').read_text()); seen={n['noteId']for n in ns}; extra=A('findNotes',query='deck:*UC07*'); extra=[n for n in extra if n not in seen]
for i in range(0,len(extra),300): ns.extend(A('notesInfo',notes=extra[i:i+300]))
save('inventario-notas.json',ns)
ids=[c for n in ns for c in n['cards']];cs=[]
for i in range(0,len(ids),300):
 batch=A('cardsInfo',cards=ids[i:i+300]);cs.extend({k:v for k,v in c.items() if k not in ('question','answer','fields')}for c in batch)
save('inventario-cards.json',cs)
es=A('findNotes',query='deck:*Etimologia*');save('etimologia-notas.json',A('notesInfo',notes=es));save('etimologia-cards.json',A('cardsInfo',cards=A('findCards',query='deck:*Etimologia*')))
save('decks.json',A('deckNames'));save('modelos-io.json',A('modelTemplates',modelName='NEBLI Kenhub IO v1'))
print('cards',len(cs),'etimologia notas',len(es))

from nebli.rotulos import canonical
names=A('deckNames');configs={}
for target in ('NEBLI','NEBLI::Etimologia'):
 name=next((n for n in names if canonical(n)==target),None)
 if name:configs[target]=A('getDeckConfig',deck=name)
save('etimologia-configs.json',configs)
print('etimologia configurações lidas')
