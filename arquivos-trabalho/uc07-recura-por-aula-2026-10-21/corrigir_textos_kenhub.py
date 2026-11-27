"""Mantém textos Kenhub originais na Referência e cópias nas aulas UC07."""
from __future__ import annotations
import json, re, unicodedata
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from nebli.decks import Anki, escrita, em_tela
from nebli.preflight import chunks
from nebli.rotulos import canonical

ROOT=Path(__file__).resolve().parents[2]; RUN=Path(__file__).resolve().parent
REF="Referências::Referências Externas::Kenhub::Anatomia::12 Neuroanatomia"
RECEIPT=RUN/"correcao-textos-kenhub.json"; BACKUP=RUN/"backup-antes-correcao-textos.json"

def slug(s):
 s=''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c)).casefold()
 return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def refdeck(old):
 p=canonical(old).split('::'); tail=p[2:] if len(p)>2 and p[1]=='UC07' else p[-2:]
 return REF+'::'+'::'.join(tail)
def main():
 if RECEIPT.exists(): print(RECEIPT.read_text()); return
 A=Anki(); manifest=json.loads((RUN/'manifesto.json').read_text()); by_src={x['source_nid']:x for x in manifest['notes']}
 old=json.loads((ROOT/'arquivos-trabalho/uc07-selecao-longo-prazo-2026-10-20/selecao.json').read_text())['notas']
 candidates=[x for x in old if x['selecionado'] and x['tipo']!='kenhub' and int(x['nid']) in by_src]
 ids=[int(x['nid']) for x in candidates]
 notes=[]
 for b in chunks(ids,500): notes.extend(A('notesInfo',notes=b))
 by_nid={n['noteId']:n for n in notes}
 if len(notes)!=156: raise SystemExit(f'GATE: textos Kenhub {len(notes)} != 156')
 if em_tela(A).intersection(ids): raise SystemExit('ADIADO SEM ESCRITA: texto Kenhub original está na tela')
 cards=[]
 for b in chunks([c for n in notes for c in n['cards']],500): cards.extend(A('cardsInfo',cards=b))
 by_note=defaultdict(list)
 for c in cards: by_note[c['note']].append(c)
 BACKUP.write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'notes':notes,'cards':cards},ensure_ascii=False,indent=1)+'\n')
 specs=[]
 for row in candidates:
  nid=int(row['nid']); n=by_nid[nid]; cs=by_note[nid]
  deck=canonical(cs[0]['deckName']); lesson=deck.split('::UC07::',1)[1]
  fields={k:v['value'] for k,v in n['fields'].items()}
  hidden=next((k for k in ('ID (hidden)','ankihub_id') if k in fields),None)
  if hidden: fields[hidden]=fields[hidden]+f'-uc07-aula-{slug(lesson)}'
  tags=[t for t in n['tags'] if not t.startswith('NEBLI::referencia-externa')]
  tags+=['NEBLI::uc07-recura-2026-10-21','NEBLI::uc07-copia-texto-kenhub',f'NEBLI::source::nid-{nid}']
  specs.append({'deckName':deck,'modelName':n['modelName'],'fields':fields,'tags':list(dict.fromkeys(tags)),'options':{'allowDuplicate':True}})
 with escrita(A,'corrigir separação dos textos Kenhub da UC07',sync=False):
  new=A('addNotes',notes=specs)
  if len(new)!=156 or any(x is None for x in new): raise RuntimeError('addNotes incompleto')
  ni=A('notesInfo',notes=new); newcards=[c for n in ni for c in n['cards']]
  # Copia suspensão e bandeira card a card (todos os modelos aqui têm um card).
  for oldnid,newnid in zip(ids,new):
   oc=by_note[oldnid][0]; nn=next(n for n in ni if n['noteId']==newnid); nc=nn['cards'][0]
   if oc['queue']==-1: A('suspend',cards=[nc])
   if oc['flags'] in (1,2,3,4,5): A('setSpecificValueOfCard',card=nc,keys=['flags'],newValues=[oc['flags']],warning_check=True)
  grouped=defaultdict(list)
  for nid in ids:
   grouped[refdeck(by_src[nid]['old_decks'][0])].extend(c['cardId'] for c in by_note[nid])
  for deck,cids in grouped.items(): A('changeDeck',cards=cids,deck=deck)
  oldcards=[c['cardId'] for c in cards]; A('suspend',cards=oldcards)
  A('addTags',notes=ids,tags='NEBLI::referencia-externa::kenhub NEBLI::referencia-externa::neuroanatomia')
  removable=sorted({t for n in notes for t in n['tags'] if t=='NEBLI::uc07' or t.startswith('NEBLI::2026-uc07') or t.startswith('NEBLI::cor::') or t.startswith('NEBLI::ordem::uc07')})
  if removable: A('removeTags',notes=ids,tags=' '.join(removable))
  rb_old=A('cardsInfo',cards=oldcards); rb_new=A('cardsInfo',cards=newcards)
  if any(not canonical(c['deckName']).startswith(REF+'::') or c['queue']!=-1 for c in rb_old): raise RuntimeError('original textual fora/suspensão')
  if any(not canonical(c['deckName']).startswith('NEBLI::UC07::') for c in rb_new): raise RuntimeError('cópia textual fora da UC07')
 result={'status':'conferido','originais_textuais_movidos':156,'copias_textuais_criadas':156,'new_nids':new,'sync':False}
 RECEIPT.write_text(json.dumps(result,ensure_ascii=False,indent=1)+'\n'); print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__': main()
