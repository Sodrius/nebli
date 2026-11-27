import sys,json,re,hashlib,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from nebli.decks import Anki,escrita,em_tela,SYNC_PENDENTE
P=Path(__file__).parent;A=Anki();D=json.loads((P/'propostas-duas-setas.json').read_text());M=Path((P.parent/'media-path.txt').read_text().strip());ids=list(map(int,D));ns={n['noteId']:n for n in A('notesInfo',notes=ids)};(P/'duas-setas-antes.json').write_text(json.dumps(list(ns.values()),ensure_ascii=False,indent=1));protected=em_tela(A);done=[];retired=[]
with escrita(A,'UC07:olfatório nos filamentos;retirar IO cardíaco sem alvo confiável',sync=False):
 nid=1792572870680;p=D[str(nid)];screen=em_tela(A)
 if nid not in screen:
  current=A('notesInfo',notes=[nid])[0];assert all(current['fields'][k]['value']==p['antes'].get(k,'')for k in p['fields']if k in ['Imagem','MascaraP','MascaraR']),nid
  for v in p['fields'].values():
   for name in re.findall('src="([^"]+)"',v):
    src=P.parent/'img'/name;dest=M/name
    if dest.exists():assert hashlib.sha256(src.read_bytes()).digest()==hashlib.sha256(dest.read_bytes()).digest()
    else:shutil.copyfile(src,dest)
  A('updateNoteFields',note={'id':nid,'fields':p['fields']});r=A('notesInfo',notes=[nid])[0];assert all(r['fields'][k]['value']==v for k,v in p['fields'].items());done.append(nid)
 # The old arrow identifies the parent vagal trunk; the replacement found is too
 # low-resolution for an honest IO. Preserve it in history rather than study it.
 nid=1792343136348
 if nid not in em_tela(A):
  dest='Referências::Referências Externas::Reserva histórica UC07 antes da refação 2026-11-05::Correção 2026-11-10 — alvo não demonstrado';A('createDeck',deck=dest);cids=ns[nid]['cards'];A('suspend',cards=cids);A('changeDeck',cards=cids,deck=dest);A('addTags',notes=[nid],tags='NEBLI::retirado::alvo-nao-demonstrado-20261110');retired=cids
r={'notas_corrigidas':done,'cards_retirados_sem_exclusao':retired,'motivo_retirada':'Figura aponta tronco vagal, não ramo cardíaco superior. Alternativa Netter de baixa resolução rejeitada; informação e histórico permanecem na reserva.','protegidos':sorted(protected),'exclusoes':0};(P/'duas-setas-aplicacao.json').write_text(json.dumps(r,ensure_ascii=False,indent=1));print(r);SYNC_PENDENTE.write_text('CorreçãoUC07concluindo;sincronizarocioso.')
