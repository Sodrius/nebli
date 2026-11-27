import json,zipfile,sqlite3,tempfile,hashlib
from pathlib import Path
P=Path(__file__).parent;r=json.loads((P/'pacote.json').read_text());out=Path(r['pacote']);raw=out.with_name(out.stem+' - exportação bruta com irmãos na reserva.apkg');assert not raw.exists();out.rename(raw);expected={c['cardId']for c in json.loads((P/'cards-finais.json').read_text())};changes=[]
with tempfile.TemporaryDirectory()as tmp,zipfile.ZipFile(raw)as source,zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6)as target:
 for entry in source.infolist():
  data=source.read(entry.filename)
  if entry.filename in ['collection.anki21','collection.anki2']:
   f=Path(tmp)/entry.filename;f.write_bytes(data);db=sqlite3.connect(f);ids={x[0]for x in db.execute('select id from cards')}
   if expected<=ids:
    extras=ids-expected
    if extras:
     db.executemany('delete from revlog where cid=?',[(i,)for i in extras]);db.executemany('delete from cards where id=?',[(i,)for i in extras]);db.execute('delete from notes where id not in (select nid from cards)');db.commit();assert {x[0]for x in db.execute('select id from cards')}==expected;assert db.execute('pragma integrity_check').fetchone()[0]=='ok';changes.append({'db':entry.filename,'irmaos_fora_do_curso_excluidos_so_do_pacote':sorted(extras)})
    db.close();data=f.read_bytes()
   else:db.close()
  target.writestr(entry.filename,data)
with zipfile.ZipFile(out)as z:assert z.testzip()is None
r.update({'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'bytes':out.stat().st_size,'cards':len(expected),'ids_iguais_ao_vivo':True,'exportacao_bruta_preservada':str(raw),'escopo_ajustado_apenas_no_pacote':changes,'colecao_viva_alterada':False});(P/'pacote.json').write_text(json.dumps(r,ensure_ascii=False,indent=1));print('Pacote pessoal íntegro:',len(expected),'cards distintos; coleção viva intocada')
