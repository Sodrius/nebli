"""Atualiza somente hash de Tab cujo conteúdo didático não mudou."""
import json,sqlite3
from pathlib import Path
from nebli.decks import Anki
from nebli.explicacoes import card_hash
P=Path(__file__).resolve().parent
back=json.loads((P/'backup-antes-lote.json').read_text())
back.update(json.loads((P/'backup-antes-restantes.json').read_text()))
A=Anki()
db=sqlite3.connect('/Users/davisousa/Library/Application Support/Anki2/addons21/nebli_explicacoes/user_files/explicacoes.sqlite')
updated=[]; skipped=[]
for nid_s,old_n in back.items():
 nid=int(nid_s)
 n=A('notesInfo',notes=[nid])[0]
 fields=sorted(n['fields'].items(),key=lambda x:x[1]['order'])
 old=old_n['fields'];new={f:v['value'] for f,v in fields}
 if not all(old.get(f)==new.get(f) for f in new if f not in ('NEBLI_Comentario','NEBLI_Resposta')):
  continue
 for card in A('cardsInfo',cards=A('findCards',query=f'nid:{nid}')):
  cid=card['cardId'];row=db.execute('select hash,status from explicacoes where card_id=?',(cid,)).fetchone()
  if not row or row[1]!='ok':skipped.append((cid,'sem Tab válido'));continue
  old_hash=card_hash([old[f] for f,_ in fields],card['ord'])
  new_hash=card_hash([new[f] for f,_ in fields],card['ord'])
  if row[0]!=old_hash:skipped.append((cid,'hash prévio divergente'));continue
  db.execute('update explicacoes set hash=? where card_id=?',(new_hash,cid));updated.append(cid)
db.commit();print('hash de conteúdo preservado',len(updated),updated);print('não migrados',skipped)
