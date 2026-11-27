"""Única fase de escrita: conferir conteúdo vivo, proteger a tela, aplicar e reler."""
import base64,hashlib,json,re,sqlite3,shutil,time
from pathlib import Path
from collections import defaultdict
from nebli.decks import Anki,escrita,em_tela,SYNC_PENDENTE
from nebli.explicacoes import card_hash,store_path,problema_estilo,STYLE,style_version
C=Path(__file__).parent.resolve();A=Anki();P=json.loads((C/'propostas.json').read_text());R=json.loads((C/'RODADA.json').read_text());items={i['nid']:i for i in R['itens']};M=Path((C/'media-path.txt').read_text());B=C/'backup';B.mkdir(exist_ok=True)
def save(name,data):(C/name).write_text(json.dumps(data,ensure_ascii=False,indent=1))
assert not json.loads((C/'render-conferencia.json').read_text())['falhas'],'Prévia falhou'
if (C/'aplicacao.json').exists():
    prior=json.loads((C/'aplicacao.json').read_text())
    completed=set(prior['aplicados'])
else:completed=set()
ids=[int(n)for n in P if int(n)not in completed]
live=A('notesInfo',notes=ids);save('backup/notas-'+str(len(completed))+'.json',live)
cards=A('cardsInfo',cards=[c for n in live for c in n['cards']]);save('backup/cards-'+str(len(completed))+'.json',cards)
if not(B/'collection.anki2').exists():
    with sqlite3.connect('file:'+str(M.parent/'collection.anki2')+'?mode=ro',uri=True)as source,sqlite3.connect(B/'collection.anki2')as target:source.backup(target,pages=1024,sleep=.05)
conflicts=[]
for n in live:
    p=P[str(n['noteId'])]
    for k in ('Text','Extra','Nome PT','Imagem','MascaraP','MascaraR'):
        if n['fields'].get(k,{}).get('value','')!=p['antes'].get(k,''):conflicts.append({'nid':n['noteId'],'field':k})
    if n['noteId']in items and n['fields'].get('NEBLI_Comentario',{}).get('value','')!=p['antes'].get('NEBLI_Comentario',''):conflicts.append({'nid':n['noteId'],'field':'NEBLI_Comentario'})
save('conflitos-aplicacao.json',conflicts)
assert not conflicts,'Edição concorrente: não sobrescrever; reavaliar antes de aplicar'
protected=em_tela(A);expected={};taggroups=defaultdict(list);actions=[]
positive={1792175044587,1792753605841,1792753624591,1792588686961,1792787231967}
with escrita(A,'rodada08/11:campos preparados,comentários e comandos',sync=False):
    protected|=em_tela(A)
    for n in live:
        nid=n['noteId']
        if nid in protected:continue
        fields=dict(P[str(nid)]['fields']);it=items.get(nid)
        if it and it.get('fala'):
            marker='VISTO'if nid in positive and not any(t.startswith('comando:')for t in it['tipos'])else'CORRIGIDO'
            fields['NEBLI_Comentario']=n['fields']['NEBLI_Comentario']['value']+'<br>'+marker+', 08, 11, 26.'
        if fields:actions.append({'action':'updateNoteFields','params':{'note':{'id':nid,'fields':fields}}})
        expected[nid]=fields
        commands=tuple(sorted(t for t in n['tags']if t.startswith('NEBLI::comando::')and t in P[str(nid)]['antes_tags']))
        if commands:taggroups[commands].append(nid)
    # Copy only referenced new media; refuse a different preexisting file.
    names={x for fields in expected.values()for v in fields.values()for x in re.findall('<img[^>]+src="([^"]+)"',v)}
    for name in names:
        source=C/'img'/name
        if not source.is_file():continue
        dest=M/name
        if dest.exists():assert hashlib.sha256(source.read_bytes()).digest()==hashlib.sha256(dest.read_bytes()).digest(),name
        else:shutil.copyfile(source,dest)
    for tags,nids in taggroups.items():actions.append({'action':'removeTags','params':{'notes':nids,'tags':' '.join(tags)}})
    if actions:
        result=A('multi',actions=actions);save('multi-recibo-'+str(len(completed))+'.json',result)
        assert all(x is None or (isinstance(x,dict)and not x.get('error'))for x in result),result
    read=A('notesInfo',notes=list(expected));save('readback-'+str(len(completed))+'.json',read)
    for n in read:
        assert all(n['fields'][k]['value']==v for k,v in expected[n['noteId']].items()),n['noteId']
    completed.update(expected)
    save('aplicacao.json',{'aplicados':sorted(completed),'protegidos':sorted(protected.intersection(map(int,P))),'conflitos':conflicts,'acoes_agendamento':0,'exclusoes':0})
save('campos-esperados.json',{str(n):p['fields']for n,p in ((int(k),v)for k,v in P.items())if n in completed})
# Only install staged Tabs when their exact content fields match the applied plan.
appliednotes=A('notesInfo',notes=sorted(completed));allcards=A('cardsInfo',cards=[c for n in appliednotes for c in n['cards']]);tabrows=[];missing=[]
with sqlite3.connect(C/'tabs-preparados.sqlite')as stage:
    for c in allcards:
        n=c['note'];p=P[str(n)]
        for k in ('Text','Extra','Nome PT','Imagem','MascaraP','MascaraR'):
            assert c['fields'].get(k,{}).get('value','')==p['fields'].get(k,p['antes'].get(k,'')),(n,k)
        row=stage.execute('select * from explicacoes where card_id=?',(c['cardId'],)).fetchone()
        stagedfields=[]
        for key,f in sorted(c['fields'].items(),key=lambda kv:kv[1]['order']):
            stagedfields.append(p['antes'].get(key,'')if key=='NEBLI_Comentario'else f['value'])
        if (not row or row[3]!='ok' or row[2]!=card_hash(stagedfields,c['ord'])
                or (row[6]==style_version(STYLE.read_text())and problema_estilo(row[4]))):
            missing.append(c['cardId']);continue
        # Completion markers are bookkeeping. The validated scientific fields above
        # are identical to the staged generation; hash the final complete live note.
        fields=[f['value']for f in sorted(c['fields'].values(),key=lambda f:f['order'])]
        row=list(row);row[2]=card_hash(fields,c['ord']);tabrows.append(row)
assert not missing,('Tabs ainda não prontos',missing)
with sqlite3.connect(store_path())as db:
    db.backup(sqlite3.connect(B/'tabs-antes.sqlite'))
    db.executemany('insert or replace into explicacoes values(?,?,?,?,?,?,?,?,?)',tabrows)
save('tabs-instalados.json',{'cards':len(tabrows),'cids':[r[0]for r in tabrows]})
for it in R['itens']:
    if it['nid']in completed:
        it['corrigido']=True;it['similares']['corrigidos']=[n for n in it['similares']['nids']if n in completed]
if not em_tela(A):A('sync');SYNC_PENDENTE.unlink(missing_ok=True);R['sync']=True
else:SYNC_PENDENTE.write_text('Rodada de comentários08/11 aplicada; sincronizar quando ocioso.');R['sync']=False
save('RODADA.json',R)
print(json.dumps({'aplicados':len(completed),'protegidos':sorted(protected.intersection(map(int,P))),'tabs':len(tabrows),'sync':R['sync']},ensure_ascii=False))
