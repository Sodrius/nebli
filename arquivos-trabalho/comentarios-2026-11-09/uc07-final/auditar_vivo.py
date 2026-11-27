import sys,json,re,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from nebli.decks import Anki
from nebli.rotulos import canonical
from nebli.nomes_anatomicos import nome_minimo
A=Anki();P=Path(__file__).parent
allcards=A('cardsInfo',cards=A('findCards',query='deck:*UC07*'));cards=[c for c in allcards if canonical(c['deckName']).startswith('NEBLI::UC07::')];notes={n['noteId']:n for n in A('notesInfo',notes=sorted({c['note']for c in cards}))};r={'cards_fisicos_distintos':len({c['cardId']for c in cards}),'notas':len(notes),'por_subdeck':dict(collections.Counter(canonical(c['deckName'])for c in cards)),'modelos':dict(collections.Counter(c['modelName']for c in cards)),'nomes_a_revisar':[],'irmaos_sem_lacuna':[],'duplicatas_mesma_imagem_nome':[],'exclusoes_nesta_auditoria':0};groups=collections.defaultdict(list)
for c in cards:
 f={k:v['value']for k,v in notes[c['note']]['fields'].items()};t=f.get('Text','')
 if t and c['ord']not in {int(i)-1 for i in re.findall(r'\{\{c(\d+)::',t)}:r['irmaos_sem_lacuna'].append({'cid':c['cardId'],'nid':c['note'],'ord':c['ord']})
 if 'Nome PT'in f:
  name=f['Nome PT']
  if nome_minimo(name)!=name:r['nomes_a_revisar'].append({'nid':c['note'],'antes':name,'minimo':nome_minimo(name)})
  img=f.get('Imagem','')
  if img:groups[(img,name)].append(c['cardId'])
r['duplicatas_mesma_imagem_nome']=[{'imagem':i,'nome':n,'cards':cs}for(i,n),cs in groups.items()if len(cs)>1]
(P/'auditoria-viva.json').write_text(json.dumps(r,ensure_ascii=False,indent=1));(P/'cards-finais.json').write_text(json.dumps(cards,ensure_ascii=False,indent=1));(P/'notas-finais.json').write_text(json.dumps(list(notes.values()),ensure_ascii=False,indent=1));print(json.dumps({k:v for k,v in r.items()if k not in['por_subdeck','modelos']},ensure_ascii=False))
