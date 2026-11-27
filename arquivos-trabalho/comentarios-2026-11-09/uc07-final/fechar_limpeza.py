import sys,json,re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from nebli.decks import Anki,escrita,em_tela,SYNC_PENDENTE
from nebli.rotulos import canonical
P=Path(__file__).parent;A=Anki();r=json.loads((P/'auditoria-viva.json').read_text());ids=[x['cid']for x in r['irmaos_sem_lacuna']];ids+=[1792340060458];cs=A('cardsInfo',cards=ids);N={n['noteId']:n for n in A('notesInfo',notes=sorted({c['note']for c in cs}|{1792697322029}))};(P/'limpeza-antes.json').write_text(json.dumps({'cards':cs,'notas':list(N.values())},ensure_ascii=False,indent=1));moved=[];protected=[];dest='Referências::Referências Externas::Reserva histórica UC07 antes da refação 2026-11-05::Correção 2026-11-10 — redundantes preservados'
with escrita(A,'UC07:fechar irmãos sem lacuna e uma identificação duplicada',sync=False):
 A('createDeck',deck=dest)
 for c in cs:
  nid=c['note']
  if nid in em_tela(A):protected.append(c['cardId']);continue
  if not canonical(c['deckName']).startswith('NEBLI::UC07::'):continue
  live=A('notesInfo',notes=[nid])[0];text=live['fields'].get('Text',{}).get('value','');indices={int(i)-1 for i in re.findall(r'\{\{c(\d+)::',text)}
  if c['cardId']!=1792340060458 and(not text or c['ord']in indices):continue
  if c['cardId']==1792340060458:
   assert live['fields']['Nome PT']['value']=='Lâmina cribriforme do osso etmoide';keep=A('notesInfo',notes=[1792697322029])[0];assert keep['fields']['Nome PT']['value']=='Lâmina cribriforme do etmoide';tags=[t for t in live['tags']if t.startswith(('NEBLI::2026-uc07-anatomia-','NEBLI::compartilhado::'))]
   if tags:A('addTags',notes=[1792697322029],tags=' '.join(tags))
   A('addTags',notes=[nid],tags='NEBLI::retirado::duplicacao-20261110 NEBLI::canonico::nid-1792697322029')
  A('suspend',cards=[c['cardId']]);A('changeDeck',cards=[c['cardId']],deck=dest);moved.append(c['cardId'])
 read=A('cardsInfo',cards=moved);assert all(c['queue']==-1 and not canonical(c['deckName']).startswith('NEBLI::UC07::')for c in read)
result={'cards_preservados_na_reserva':moved,'protegidos':protected,'exclusoes':0,'readback':True};(P/'limpeza-aplicacao.json').write_text(json.dumps(result,ensure_ascii=False,indent=1));print(result);SYNC_PENDENTE.write_text('UC07ajustado;syncociosoapósTabs.')
