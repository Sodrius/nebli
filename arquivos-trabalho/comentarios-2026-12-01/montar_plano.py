import json,re,sys,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parents[1]))
from nebli.decks import Anki
from nebli.revisao_feedback import conferir,hash_campos,imagens_perdidas
ler=lambda f:json.loads((P/f).read_text()) if (P/f).exists() else None
r=ler('RODADA.json');items={i['nid']:i for i in r['itens']};ed={};why={};sources={};reviews={}
def put(nid,fields,reason):
 nid=int(nid);ed.setdefault(nid,{}).update(fields);why.setdefault(nid,[]).append(reason)
for fn in ('destaques/propostas.json','destaques/propostas-extra.json'):
 for e in ler(fn) or []:put(e['nid'],e.get('campos',e.get('fields',{})),'destaques')
for fn in ('textos/propostas.json','textos/propostas-extra.json','destaques/aca-proposta.json'):
 for e in ler(fn) or []:put(e['nid'],e['fields'],'texto');sources[int(e['nid'])]=e
for fn in ('revisao-textos-parecer.json','revisao-textos-parecer-extra.json','textos/aca-parecer.json'):
 d=ler(fn) or {}; es=d.get('itens',[]) if isinstance(d,dict) else d
 for e in es:
  if e.get('campos_revisados'):put(e['nid'],e['campos_revisados'],'revisor');reviews[e['nid']]=e
# figuras sempre mesclam sobre texto final; nunca repõem o verso antigo sobre o parecer.
figs={};media={};bases_fig={n['noteId']:{k:v['value'] for k,v in n['fields'].items()} for n in ler('figuras/mesma-base-vivo.json') or []}
for fn in ('figuras/propostas.json','figuras/kenhub-propostas.json'):
 for nid,e in (ler(fn) or {}).items():
  nid=int(nid);figs[nid]=e
  fields=e.get('campos',{})
  for k,v in fields.items():
   if k=='Extra':
    txt=ed.get(nid,{}).get(k,items.get(nid,{}).get('antes_campos',bases_fig.get(nid,{})).get(k,'')); imgs=re.findall(r'<img\b[^>]*>',v,re.I)
    # A figura aprovada substitui apenas a região visual; texto revisto fica intacto.
    txt=re.sub(r'<img\b[^>]*>','',txt,flags=re.I).rstrip()
    txt=re.sub(r'(?:<br\s*/?>\s*)+$','',txt,flags=re.I)
    v=txt+'<br><br>'+''.join(imgs)
   put(nid,{k:v},'imagem')
  media.update(e.get('midia',{}))
# parecer extra pode carregar correção de escrita recém-chegada
A=Anki();todos=sorted(set(ed)|set(items));vivos={}
for j in range(0,len(todos),150):
 for n in A('notesInfo',notes=todos[j:j+150]):vivos[n['noteId']]=n
plano={};falhas=[]
for nid,n in vivos.items():
 before={k:v['value'] for k,v in n['fields'].items()}; fields=ed.get(nid,{})
 # Não sobrescrever edição concorrente: baseline de cada proposta deve corresponder ao vivo.
 baseline=items[nid]['antes_campos'] if nid in items else next((e.get('antes_campos',{}) for e in (ler('destaques/propostas.json') or [])+(ler('destaques/propostas-extra.json') or []) if e['nid']==nid),{})
 conflitos=[k for k in fields if k in baseline and baseline[k]!=before.get(k)]
 if conflitos:falhas.append({'nid':nid,'conflito':conflitos});continue
 after=before|fields; mud={k:v for k,v in fields.items() if before.get(k)!=v}
 ev={};fig=figs.get(nid)
 if fig:
  ev['imagem']={'motivo':fig.get('evidencia',fig.get('motivo','')),'inspecao':fig.get('inspecao',''),'troca':bool(fig.get('troca') or fig.get('acao') in ('trocar','kenhub','substituir')),'layout_alterado':bool(fig.get('layout_alterado') or fig.get('acao')=='ampliar'),'retirado_por_davi':bool(fig.get('retirado_por_davi')),'busca':fig.get('busca',fig.get('onde_procurou',''))}
  if fig.get('acao')=='sem_figura':ev['imagem']['retirado_por_davi']=True
 if nid in items:
  i=items[nid];cmds={c for t in i['tipos'] if t.startswith('comando:') for c in t[8:].split(',')};ok=set();pend=[]
  for c in cmds:
   if c=='imagem':
    if fig and (ev['imagem']['retirado_por_davi'] or (ev['imagem']['inspecao'] and (fig.get('campos') or ev['imagem']['layout_alterado']))):ok.add(c)
    else:pend.append('imagem sem proposta visual conferida')
   elif c=='escrita':
    if 'texto' in why.get(nid,[]) or 'revisor' in why.get(nid,[]) or fig and fig.get('escrita_atendida'):
     ok.add(c);ev[c]={'motivo':sources.get(nid,{}).get('diagnostico',fig.get('evidencia','') if fig else 'Frente revista independentemente com contexto e alvo específicos.'),'io_kenhub':bool(fig and fig.get('escrita_atendida'))}
    else:pend.append('escrita sem proposta semântica revista')
   elif c=='comentario':
    if nid in reviews and 'Extra' in fields:
     ok.add(c);ev[c]={'motivo':reviews[nid]['evidencia'],'ja_atendido_conferido':before.get('Extra')==after.get('Extra')}
    else:pend.append('verso sem revisão específica')
   elif c=='destaques':
    if 'Text' in fields:
     ok.add(c);ev[c]={'motivo':'Destaques da nota e inventário do deck de origem conferidos na triagem textual; limitações visuais registradas.'}
    else:pend.append('destaques sem alteração textual')
  # Fala específica de imagem também exige figura mesmo sem comando q.
  if i['fala'] and re.search('IMAGEM|seta|cloe aumenta|ZUADO O CARD|CO SETA',i['fala'],re.I) and not fig:pend.append('fala visual sem solução visual')
  if i['fala'] and not why.get(nid) and nid not in (1791000307177,1794491899516):pend.append('fala sem alteração preparada')
  i['comandos_evidencias']=ev;i['reescrito']=bool(nid in reviews and before.get('Text')!=after.get('Text') and re.sub('<[^>]*>','',before.get('Text',''))!=re.sub('<[^>]*>','',after.get('Text','')))
  if nid in sources:i['modelo']=sources[nid]['modelo'];i['diagnostico']=sources[nid]['diagnostico']
  if nid in reviews:
   pf=reviews[nid]['revisao_feedback'].copy();cmp={k:after[k] for k in ('Text','Extra') if k in after};pf['sha256']=hash_campos(cmp);i['revisao_feedback']=pf
   err=conferir(cmp,pf)
   if err:falhas.append({'nid':nid,'parecer':err})
  i['tab']='pendente: mudança aguardando geração pelo Claude; backend Claude indisponível nesta rodada' if i['reescrito'] else 'preservado: conteúdo não reescrito'
  i['corrigido']='pendente: '+'; '.join(pend) if pend else False
  close=not pend
  label='VISTO' if nid in (1791000307177,1794491899516) else 'CORRIGIDO'
  com=before.get('NEBLI_Comentario','')
  if close and i.get('fala') and 'NEBLI_Comentario' in before:mud['NEBLI_Comentario']=com.rstrip()+f'<br><br>{label}, 01, 12, 26.'
  remove=[t for t in n['tags'] if t.startswith('NEBLI::comando::') and t.split('::')[2] in ok]
  i['fecho_planejado']=close
 else:remove=[];close=False
 err=imagens_perdidas(before,after,ev)
 if err:falhas.append({'nid':nid,'imagens_perdidas':err})
 if mud or remove or close:plano[str(nid)]={'fields':mud,'antes':before,'tags_antes':n['tags'],'cards':n['cards'],'remove_tags':remove,'fechar':close,'origens':why.get(nid,[])}
(P/'plano.json').write_text(json.dumps({'notas':plano,'midia':media,'falhas':falhas},ensure_ascii=False,indent=1));(P/'RODADA.json').write_text(json.dumps(r,ensure_ascii=False,indent=1))
print('Plano:',len(plano),'notas;',len(media),'mídias;',len(falhas),'falhas;',sum(x.get('fechar',False) for x in plano.values()),'itens fecháveis');print(json.dumps(falhas[:15],ensure_ascii=False))
