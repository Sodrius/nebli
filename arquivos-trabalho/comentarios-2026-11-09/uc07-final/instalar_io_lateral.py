import sys,json,shutil,hashlib,re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from nebli.decks import Anki,escrita,SYNC_PENDENTE
from nebli.rotulos import canonical
P=Path(__file__).parent;D=json.loads((P/'proposta-io-lateral.json').read_text());assert (P/'parecer-io-lateral.json').exists();assert all(not r['overflow']and not r['missing']for r in json.loads((P/'render-io-lateral.json').read_text()));A=Anki();M=Path((P.parent/'media-path.txt').read_text().strip());existing=A('findNotes',query='"ID (hidden):nebli-uc07-correcao-20261110-funiculo-lateral-medular"');assert len(existing)<=1,existing
if existing:print('Já instalado',existing);raise SystemExit
names=A('deckNames');deck=next(canonical(n)for n in names if '03 Medula, plexos'in n and canonical(n).endswith('::01 Medula espinal'));tags=D['tags']+['NEBLI::fonte::Machado','NEBLI::estrutura::funiculo-lateral-medular','NEBLI::cor::2026-uc07-anatomia-03-medula-tronco-nervos-cerebelo::verde']
with escrita(A,'UC07:IO funículo lateral medular;lacuna básica confirmada e revisada',sync=False):
 for val in D['fields'].values():
  for name in re.findall('src="([^"]+)"',val):
   src=P.parent/'img'/name;dest=M/name
   if dest.exists():assert hashlib.sha256(src.read_bytes()).digest()==hashlib.sha256(dest.read_bytes()).digest(),name
   else:shutil.copyfile(src,dest)
 nid=A('addNote',note={'deckName':deck,'modelName':D['modelName'],'fields':D['fields'],'tags':tags,'options':{'allowDuplicate':False}});assert nid
 n=A('notesInfo',notes=[nid])[0];assert all(n['fields'][k]['value']==v for k,v in D['fields'].items()),nid
 cs=A('cardsInfo',cards=n['cards']);assert len(cs)==1
 for c in cs:A('setSpecificValueOfCard',card=c['cardId'],keys=['flags'],newValues=[3],warning_check=True)
 receipt={'nid':nid,'cards':n['cards'],'deck':deck,'exclusoes':0,'alteracoes_em_cards_anteriores':0,'readback':True,'fonte':D['fields']['Fonte']};(P/'io-lateral-instalado.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=1));print(receipt)
SYNC_PENDENTE.write_text('UC07:IO lateral incluído;aguardarfimda rodada e sincronizarocioso.')
