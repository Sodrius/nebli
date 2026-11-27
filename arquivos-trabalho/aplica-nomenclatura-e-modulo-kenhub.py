"""Uma única escrita: nomes oficiais + Cabeça e pescoço 07 -> 08."""
import json,time
from collections import defaultdict
from pathlib import Path
from nebli.decks import Anki,escrita,em_tela

ROOT="Referências::Referências Externas::Kenhub"
OLD=ROOT+"::Anatomia::07 Cabeça e pescoço"; NEW=ROOT+"::Anatomia::08 Cabeça e pescoço"
UP=Path.home()/"NEBLI-privado/kenhub/referencia-externa/nomenclatura-oficial-updates.json"
A=Anki(); updates=json.loads(UP.read_text())
live=A('notesInfo',notes=A('findNotes',query='tag:NEBLI::referencia-externa::kenhub'))
by_id={n['fields'].get('ankihub_id',{}).get('value') or n['fields'].get('ID (hidden)',{}).get('value'):n for n in live}
missing=sorted(set(updates)-set(by_id))
if missing:raise SystemExit(f"G52 IDs oficiais ausentes ao vivo ({len(missing)}): {missing[:5]}")
cards=A('findCards',query=f'"deck:{OLD}"'); info=A('cardsInfo',cards=cards) if cards else []
groups=defaultdict(list)
for c in info:
 old=c['deckName']; new=NEW+old[len(OLD):]; groups[new].append(c['cardId'])
touched={by_id[s]['noteId'] for s in updates};touched.update(c['note'] for c in info)
if em_tela(A)&touched:raise SystemExit('adiado: nota alvo está em tela')
with escrita(A,'Kenhub: nomenclatura oficial + módulo Cabeça e pescoço 08',sync=False):
 for stable,spec in updates.items():A('updateNoteFields',note={'id':by_id[stable]['noteId'],'fields':spec})
 for deck,cids in sorted(groups.items()):
  A('createDeck',deck=deck);A('changeDeck',cards=cids,deck=deck)
 if OLD in A('deckNames'):
  remaining=A('findCards',query=f'"deck:{OLD}"')
  if remaining:raise RuntimeError(f"G53 recusou remover ramo antigo com {len(remaining)} cards")
  A('deleteDecks',decks=[OLD],cardsToo=True)
# readback
left=A('findCards',query=f'"deck:{OLD}"')
wrong=[]
for stable,spec in updates.items():
 n=A('notesInfo',notes=[by_id[stable]['noteId']])[0]
 if n['fields']['Text']['value']!=spec['Text']:wrong.append(stable)
receipt={'official_names_updated':len(updates),'head_neck_cards_moved':len(cards),'source_decks':len({c['deckName'] for c in info}),
         'destination_decks':len(groups),'old_cards_remaining':len(left),'wrong_fields':len(wrong),'sync':False}
official_cards=A('findCards',query=f'"deck:{NEW}"')
receipt['head_neck_cards_in_official_module']=len(official_cards)
if left or wrong:raise RuntimeError(receipt)
out=Path.home()/"NEBLI-privado/kenhub/referencia-externa/nomenclatura-modulo-receipt.json";out.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,ensure_ascii=False))
