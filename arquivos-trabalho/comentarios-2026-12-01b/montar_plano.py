import json,re,sys
from pathlib import Path
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parents[1]))
from nebli.decks import Anki
from nebli.revisao_feedback import conferir,hash_campos,imagens_perdidas,comandos_cumpridos,destaques_html
load=lambda f:json.loads((P/f).read_text()) if (P/f).exists() else None
r=load('RODADA.json');items={i['nid']:i for i in r['itens']};ed={};src={};reviews={};figs={};media={};pend={1792328922845:'Limites das intumescências variam entre livros; falta confirmar convenção da aula.',1795859796240:'Pedido 3 de 3 exige reagrupar quatro irmãos estudados sem esvaziar índices; proposta atual não o atende.'}
def put(nid,fields):ed.setdefault(int(nid),{}).update(fields)
for fn in ('destaques/propostas.json','destaques/propostas-extra.json'):
 for e in load(fn) or []:put(e['nid'],e.get('fields',e.get('campos',{})))
for e in load('textos/propostas.json') or []:
 if e['nid'] not in pend:put(e['nid'],e['fields']);src[e['nid']]=e
for e in (load('textos/revisao.json') or {}).get('itens',[]):
 if e['nid'] not in pend:put(e['nid'],e.get('correcoes',{}));reviews[e['nid']]=e
for e in (load('textos/io-revisao.json') or {}).get('itens',[]):
 if e.get('veredito')!='pendente':put(e['nid'],e.get('campos_finais',e.get('fields',e.get('correcoes',{}))));reviews[e['nid']]=e
for fn in ('figuras/propostas.json','figuras/io-propostas.json'):
 d=load(fn) or {}
 for k,e in (d.items() if isinstance(d,dict) else [(x['nid'],x) for x in d]):
  nid=int(k);figs[nid]=e;fields=e.get('campos',e.get('fields',{}))
  for name,value in fields.items():
   if name=='Extra':
    old=ed.get(nid,{}).get('Extra',items[nid]['antes_campos'].get('Extra',''));txt=re.sub(r'<img\b[^>]*>','',old,flags=re.I);txt=re.sub(r'(?:<br\s*/?>\s*)+$','',txt,flags=re.I);value=txt+'<br><br>'+''.join(re.findall(r'<img\b[^>]*>',value,re.I))
   put(nid,{name:value})
  media.update(e.get('midia',{}))
A=Anki();ids=sorted(set(ed)|set(items));vivos={}
for j in range(0,len(ids),150):
 for n in A('notesInfo',notes=ids[j:j+150]):vivos[n['noteId']]=n
(P/'pre-aplicacao-vivo.json').write_text(json.dumps(list(vivos.values()),ensure_ascii=False,indent=1))
notes={};falhas=[];dps=load('destaques/propostas.json') or []
for nid,n in vivos.items():
 before={k:v['value'] for k,v in n['fields'].items()};fields=ed.get(nid,{})
 base=items[nid]['antes_campos'] if nid in items else next((e['antes_campos'] for e in dps if e['nid']==nid),{})
 conflict=[k for k in fields if k in base and before.get(k)!=base[k]]
 if conflict:falhas.append({'nid':nid,'conflito':conflict});continue
 after=before|fields;mud={k:v for k,v in fields.items() if before.get(k)!=v};ev={};fig=figs.get(nid)
 if fig:
  motivo=fig.get('motivo') or fig.get('evidencia','');motivo=motivo if isinstance(motivo,str) else motivo.get('descricao',str(motivo))
  ev['imagem']={'motivo':motivo,'inspecao':fig.get('inspecao',''),'troca':bool(fig.get('troca') or fig.get('acao')=='trocar'),'layout_alterado':fig.get('layout_alterado',False),'retirado_por_davi':fig.get('retirado_por_davi',False),'busca':fig.get('busca',fig.get('fonte',''))}
 remove=[];close=False
 if nid in items:
  i=items[nid];cmds={c for t in i['tipos'] if t.startswith('comando:') for c in t[8:].split(',')};missing=[];ok=set()
  if nid in pend:missing.append(pend[nid])
  for c in cmds:
   if c=='imagem':
    if fig and (ev['imagem']['retirado_por_davi'] or ev['imagem']['inspecao']):ok.add(c)
    else:missing.append('Figura final não inspecionada/preparada.')
   elif c=='escrita':
    if nid in reviews and (before.get('Text')!=after.get('Text') or fig and fig.get('escrita_atendida')):
     ev[c]={'motivo':reviews[nid].get('evidencia','Frente refeita pelo mecanismo específico, com alternativas confrontadas.'),'io_kenhub':bool(fig and fig.get('escrita_atendida'))};ok.add(c)
    elif fig and fig.get('escrita_atendida'):
     ev[c]={'motivo':str(fig.get('motivo','Troca para Kenhub com nome específico e cloze parcial contextualizado.')),'io_kenhub':True};ok.add(c)
    else:missing.append('Escrita ainda sem mudança revista.')
   elif c=='comentario':
    if nid in reviews and before.get('Extra')!=after.get('Extra'):ev[c]={'motivo':reviews[nid]['evidencia']};ok.add(c)
    else:missing.append('Verso sem mudança revista.')
   elif c=='destaques':
    if destaques_html(before)!=destaques_html(after):ev[c]={'motivo':'Pista que discrimina sublinhada e resposta em negrito; inventário do deck conferido no alcance declarado.'};ok.add(c)
    else:missing.append('Destaques do card ainda iguais à abertura.')
  plain=lambda s:re.sub('<[^>]*>','',s or '')
  i['reescrito']=plain(before.get('Text'))!=plain(after.get('Text'))
  if nid in src:i['modelo']=src[nid]['modelo'];i['diagnostico']=src[nid]['diagnostico']
  if nid in reviews and i['reescrito']:
   pf=reviews[nid]['revisao_feedback'].copy();cmp={k:after[k] for k in ('Text','Extra') if k in after};pf['sha256']=hash_campos(cmp);i['revisao_feedback']=pf
   errs=conferir(cmp,pf)
   if errs:falhas.append({'nid':nid,'parecer':errs})
  if not missing and not mud and not ok:missing.append('Nenhuma correção preparada para o pedido.')
  i['comandos_evidencias']=ev;i['tab']='pendente: reancorar ou regerar no Claude após mudança de conteúdo' if i['reescrito'] else 'preservado: sem mudança de conteúdo'
  close=not missing
  if close:
   errs=comandos_cumpridos(before,after,cmds,ev)
   if errs:falhas.append({'nid':nid,'comandos':errs})
  i['corrigido']='pendente: '+'; '.join(missing) if missing else False;i['fecho_planejado']=close
  # Dimensões atendidas podem sair sem apagar o comentário específico ainda pendente.
  remove=[t for t in n['tags'] if t.startswith('NEBLI::comando::') and set(t.split('::')[2].split(',')).issubset(ok)]
  if close and i['fala'] and 'NEBLI_Comentario' in before:mud['NEBLI_Comentario']=before['NEBLI_Comentario'].rstrip()+'<br><br>CORRIGIDO, 01, 12, 26.'
 err=imagens_perdidas(before,after,ev)
 if err:falhas.append({'nid':nid,'imagens':err})
 if mud or remove or close:notes[str(nid)]={'fields':mud,'antes':before,'tags_antes':n['tags'],'cards':n['cards'],'remove_tags':remove,'fechar':close}
# Registrar inventário com os verdadeiros limites/exemplares locais ausentes.
r['decks_destaques']=load('destaques/decks-avaliados.json') or r.get('decks_destaques',{})
(P/'RODADA.json').write_text(json.dumps(r,ensure_ascii=False,indent=1));(P/'plano.json').write_text(json.dumps({'notas':notes,'midia':media,'falhas':falhas},ensure_ascii=False,indent=1))
print(len(notes),'notas;',sum(x['fechar'] for x in notes.values()),'fecháveis;',len(media),'mídias;',len(falhas),'falhas');print(json.dumps(falhas[:12],ensure_ascii=False));print('Pendentes:',[(i['nid'],i['corrigido']) for i in r['itens'] if i['corrigido']])
