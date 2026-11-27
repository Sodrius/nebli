"""Aplica somente os ajustes editoriais explicitamente registrados."""
from pathlib import Path
import json
import re
from nebli import explicacoes as e

P=Path(__file__).resolve().parent
def main():
    notes=json.loads((P/'revisao-manual.json').read_text())
    db=e.open_store(P/'rascunhos.sqlite')
    for cid,note in notes.items():
        row=db.execute('select texto from explicacoes where card_id=?',(int(cid),)).fetchone()
        if not row or not row[0]: continue
        body=row[0]
        refs=e.ler_fontes(db,int(cid),body)
        if note.get('retirar'): body=body.replace(note['retirar'],'')
        for old,new in note.get('substituicoes',{}).items(): body=body.replace(old,new)
        if note.get('ultimo'):
            blocks=re.split(r'\n\s*\n',body.strip())
            blocks[-1]=note['ultimo']
            body='\n\n'.join(blocks)
        if note.get('fonte_adicional'):
            ref=note['fonte_adicional']
            refs=list(dict.fromkeys(refs+[(ref['titulo'],ref['url'])]))
        db.execute('update explicacoes set texto=? where card_id=?',(body,int(cid)))
        e.gravar_fontes(db,int(cid),body,refs)
    corrections=json.loads((P/'referencias-corrigidas.json').read_text())
    for cid,body in db.execute("select card_id,texto from explicacoes where status='ok'").fetchall():
        refs=[]
        for title,url in e.ler_fontes(db,cid,body):
            if fix:=corrections.get(url): title,url=fix['titulo'],fix['url']
            if url.startswith('https://en.wikipedia.org/') and cid==1795688938760: continue
            refs.append((title,url))
        e.gravar_fontes(db,cid,body,list(dict.fromkeys(refs)))
    db.commit(); db.close()
    print(len(notes),'pares lidos; ajustes registrados aplicados.')

if __name__=='__main__':main()
