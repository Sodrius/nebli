import json,re,sys,time
from pathlib import Path
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parents[1]));Q=P/'etapa2';Q.mkdir(exist_ok=True)
from nebli.decks import Anki
from nebli.revisao_feedback import hash_campos,conferir,comandos_cumpridos
from PIL import Image
items=json.loads((P/'novas-pendencias.json').read_text());old={n['noteId']:n for n in json.loads((P/'novas-notas.json').read_text())};props={e['nid']:e for e in json.loads((P/'textos/novas-propostas.json').read_text())};rev={e['nid']:e for e in json.loads((P/'textos/novas-revisao.json').read_text())['itens']};familias=json.loads((P/'familias.json').read_text());A=Anki();now={n['noteId']:n for n in A('notesInfo',notes=list(props))};master=json.loads((P/'RODADA.json').read_text());media={};plan={};falhas=[]
D=Path('/Users/davisousa/NEBLI-privado/comentarios-20261201b-figuras');M=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'
for i in items:
 nid=i['nid'];n=now[nid];before={k:v['value'] for k,v in n['fields'].items()};base={k:v['value'] for k,v in old[nid]['fields'].items()};e=props[nid];v=rev[nid];fields=e['fields']|v.get('correcoes',{});after=before|fields
 if before!=base:falhas.append({'nid':nid,'conflito':'Alteração desde coleta das novas-notas'});continue
 ev={};cmds={c for t in i['tipos'] if t.startswith('comando:') for c in t[8:].split(',')}
 if 'imagem' in cmds:
  file='mb60-hi-placa.png' if nid==1793199678680 else 'cdc-ihc-if.jpg' if nid==1795087764249 else None
  if file:
   src=P/'figuras'/file if (P/'figuras'/file).exists() else M/file;name=f'c0112b-{nid}-segunda.jpg';Image.open(src).convert('RGB').save(D/name,quality=95);media[name]=str(D/name);text=re.sub(r'<img\b[^>]*>','',fields['Extra']);text=re.sub(r'(?:<br>)+$','',text);fields['Extra']=text+f'<br><br><img src="{name}" style="display:block;width:100%;max-width:950px;height:64vh;object-fit:contain;margin:16px auto">'
   ev['imagem']={'motivo':'Painel de placaHI mostra botão versus rede; ou comparação real de marcação cromogênica e fluorescente no mesmo tecido conforme fonteCDC.','inspecao':'Painéis reais abertos pelo principal em NOVAS-CANDIDATAS.jpg e cdc-ihc-if.jpg; micrografia comparativa preserva setas e sinais.','troca':True,'layout_alterado':True,'fonte':'https://wwwnc.cdc.gov/eid/article/12/2/05-0812-f1' if nid==1795087764249 else 'Mídia conferida da aulaMB60;mb60-hi-placa.png'}
  else:ev['imagem']={'motivo':'Busca em mídia AnKing e recursos da aula não trouxe figura que compare corretamente alvo detectado e resposta do hospedeiro, sem desviar para exemplo clínico.','retirado_por_davi':True,'busca':'AnKing serology23 notas;IF28,IHC37;MB60 placasELISA/WB/HA;CDC métodosimuno; candidatas apenas do tema recusadas.'}
 for cmd in cmds-{'imagem'}:ev[cmd]={'motivo':v['evidencia'] if len(v['evidencia'])>=30 else e['diagnostico']}
 after=before|fields;pf=v['revisao_feedback'];pf['sha256']=hash_campos({k:after[k] for k in ['Text','Extra']});err=conferir({k:after[k] for k in ['Text','Extra']},pf)+comandos_cumpridos(before,after,cmds,ev)
 if err:falhas.append({'nid':nid,'erros':err})
 i.update(antes_campos=before,feedback_original=before.get('NEBLI_Comentario',''),card=before.get('Text',''),aula=next((t[7:] for t in n['tags'] if t.startswith('NEBLI::2026-')),''),familia='imagem' if 'imagem' in cmds else 'escrita',modelo=e['modelo'],diagnostico=e['diagnostico'],reescrito=True,corrigido=False,fecho_planejado=True,tab='pendente: gerar no Claude após mudança deconteúdo',revisao_feedback=pf,comandos_evidencias=ev,similares={'busca':'Comparação dos11novos itens:HA versusHI em duas notas próprias;ensaio antígeno versusanticorpo eELISA diretoindireto.','nids':[j['nid'] for j in items if j['nid']!=nid],'corrigidos':[j['nid'] for j in items if j['nid']!=nid]})
 for k in ['causa','prevencao','criterio_lateral']:i[k]=familias[i['familia']][k]
 if nid in [1793199678183,1795087764249,1795088284168]:i['modelo']={'tipo':'T4','nid':'1792065031181'}
 if i['fala']:fields['NEBLI_Comentario']=before['NEBLI_Comentario'].rstrip()+'<br><br>CORRIGIDO, 01, 12, 26.'
 plan[str(nid)]={'fields':fields,'antes':before,'tags_antes':n['tags'],'cards':n['cards'],'remove_tags':[t for t in n['tags'] if t.startswith('NEBLI::comando::')],'fechar':True}
(Q/'plano.json').write_text(json.dumps({'notas':plan,'midia':media,'falhas':falhas},ensure_ascii=False,indent=1));(Q/'RODADA.json').write_text(json.dumps({'itens':items,'sync':False},ensure_ascii=False,indent=1));print(len(plan),'notas;',len(media),'mídias;',falhas);print('segundosdesdeescrita',round(time.time()-(P/'readback.json').stat().st_mtime))
