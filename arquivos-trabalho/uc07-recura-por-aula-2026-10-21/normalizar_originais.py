"""Garante que todo original Kenhub do manifesto esteja na mesma árvore externa."""
from __future__ import annotations
import json
from collections import defaultdict
from pathlib import Path
from nebli.decks import Anki, escrita, em_tela
from nebli.preflight import chunks
from nebli.rotulos import canonical
ROOT=Path(__file__).resolve().parents[2]; RUN=Path(__file__).resolve().parent
NEURO="Referências::Referências Externas::Kenhub::Anatomia::12 Neuroanatomia"
OUT=RUN/"normalizacao-originais.json"
def main():
 if OUT.exists(): print(OUT.read_text()); return
 A=Anki(); rows=json.loads((RUN/'manifesto.json').read_text())['notes']; ids=[int(x['source_nid']) for x in rows]
 notes=[]
 for b in chunks(ids,500): notes.extend(A('notesInfo',notes=b))
 cards=[]
 for b in chunks([c for n in notes for c in n['cards']],500): cards.extend(A('cardsInfo',cards=b))
 if em_tela(A).intersection(ids): raise SystemExit('ADIADO SEM ESCRITA: original Kenhub está na tela')
 live_decks=sorted({canonical(d) for d in A('deckNames') if canonical(d).startswith(NEURO+'::')})
 def target(row):
  old=canonical(row['old_decks'][0]); tail=old.split('::UC07::',1)[1]
  exact=NEURO+'::'+tail
  if exact in live_decks: return exact
  matches=[d for d in live_decks if d.startswith(exact+' (') or exact.startswith(d+' (')]
  if len(matches)==1: return matches[0]
  return exact
 by_note={n['noteId']:n for n in notes}; card_by_note=defaultdict(list)
 for c in cards: card_by_note[c['note']].append(c)
 groups=defaultdict(list); moved_notes=[]
 for row in rows:
  nid=int(row['source_nid']); dest=target(row)
  if any(canonical(c['deckName'])!=dest for c in card_by_note[nid]):
   groups[dest].extend(c['cardId'] for c in card_by_note[nid]); moved_notes.append(nid)
 with escrita(A,'normalizar todos os originais Kenhub neuro na Referência Externa',sync=False):
  for deck,cids in groups.items(): A('changeDeck',cards=cids,deck=deck)
  allcards=[c['cardId'] for c in cards]; A('suspend',cards=allcards)
  A('addTags',notes=ids,tags='NEBLI::referencia-externa::kenhub NEBLI::referencia-externa::neuroanatomia')
  rb=A('cardsInfo',cards=allcards); susp=A('areSuspended',cards=allcards)
  bad=[c['cardId'] for c in rb if not canonical(c['deckName']).startswith(NEURO+'::')]
  if bad or not all(susp): raise RuntimeError({'fora':bad[:10],'nao_suspensos':sum(not x for x in susp)})
 result={'status':'conferido','originais':len(ids),'cards':len(cards),'notas_movidas_nesta_correcao':len(set(moved_notes)),'destinos':len({canonical(c['deckName']) for c in rb}),'sync':False}
 OUT.write_text(json.dumps(result,ensure_ascii=False,indent=1)+'\n'); print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__': main()
