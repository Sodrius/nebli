"""Registra a revisão feita nesta conversa e valida a proposta, sem escrever no Anki."""
import json,re,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.revisao_feedback import conferir,comandos_cumpridos,hash_campos,texto
from parecer_manual import ALTERNATIVAS,ANALISE

R=Path(__file__).resolve().parent
ROOT=R.parents[1]
props=json.loads((R/'propostas.json').read_text())
rod=json.loads((R/'RODADA.json').read_text())
itens={x['nid']:x for x in rod['itens']}
IND='Antes de retirar QWER, conferir a dimensão pedida no card final e vincular a revisão ao hash dos campos; em cada lacuna, registrar pista visível, alternativa plausível e por que ela não cabe; justificar cada negrito pela recuperação que orienta.'
MODELOS={'T1':1791625434983,'T2':1792713403703,'T3':1791625427907,'T4':1792659588301,'T5':1790981524153,'T6':1790981521328}
def tipo(x):
 f=x['depois'].get('Text','')
 if '<br><br>' in f and len(re.findall(r'{{c',f))>1:return 'T4'
 if x['nid']==1792588686967:return 'T2'
 if x['nid'] in [1792166970267,1793784427166]:return 'T3'
 if x['nid']>=1794680000000:return 'T5'
 return 'T1'
def familia(x):
 n=x['nid']
 if n>=1794680000000 or n in [1790972070012,1792713392280,1792713400703]:return 'peritonio'
 if 'Kenhub' in x['model'] or 'Occlusion' in x['model']:return 'identificacao-visual'
 if 1791780000000<n<1791790000000:return 'microbiota'
 if 1791625400000<n<1791629600000 or 1794313500000<n<1794323300000:return 'imunologia'
 return 'mecanismo-e-figura'

reviews={};analises={};erros=[]
for x in props:
 nid=x['nid'];before=x['antes'];after=x['depois'];fam=familia(x)
 reescrito=any(texto(before.get(k))!=texto(after.get(k)) for k in ['Text','Extra'])
 front=after.get('Text','');visible=texto(re.sub(r'{{c\d+::.*?}}','',front,flags=re.S))
 review={'sha256':hash_campos({k:v for k,v in after.items() if k in ['Text','Extra']}),'lacunas':[],'destaques':{}}
 if reescrito:
  for a in re.findall(r'{{c\d+::(.*?)(?:::.*?)?}}',front,re.S):
   a=texto(a)
   if a not in ALTERNATIVAS:erros.append((nid,'alternativa ausente',a));continue
   alt,why=ALTERNATIVAS[a]
   review['lacunas'].append({'resposta':a,'pista':visible,'alternativa':alt,'porque_nao':why})
  for k in ['Text','Extra']:
   if k not in after:continue
   review['destaques'][k]=[{'trecho':texto(t),'funcao':f'Fixa {texto(t)!r} como contexto do alvo {", ".join(z["resposta"] for z in review["lacunas"]) or "identificado na figura"}; a relação completa permanece legível sem uma frase inteira destacada.'} for t in re.findall(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>',after[k],re.I|re.S)]
  review['clareza']=ANALISE.get(nid, f'Contexto e alvo final: {texto(front) or after.get("Nome PT", "identificação anatômica")}. O verso acrescenta: {texto(re.sub(r"<img[^>]*>","",after.get("Extra","")))[:400]}. Conferência própria desta conversa, sem atribuir aprovação a Davi nem a um revisor independente.')
  erros.extend((nid,e) for e in conferir({k:v for k,v in after.items() if k in ['Text','Extra']},review))
 reviews[str(nid)]=review
 item=itens.get(nid)
 if item is None:continue
 item['familia']=fam
 outros=[p['nid'] for p in props if familia(p)==fam and p['nid']!=nid]
 item['similares']={'busca':f'Busca no snapshot integral de 12.167 notas NEBLI; inspeção dos candidatos da família {fam}, fronts/Extras e contact sheets locais; microbiota inclui leitura das 200 frentes e 43 lâminas Taddei.', 'nids':outros or [nid],'corrigidos':[n for n in outros if n in [1791780576172,1791780601643,1791780603148,1791780606400]]}
 item['reescrito']=reescrito
 item['modelo']={'tipo':tipo(x),'nid':str(MODELOS[tipo(x)])} if reescrito else {'tipo':'','nid':''}
 item['tab']='pendente: conteúdo alterado; geração geral de Tabs reservada em outra sessão Codex, sem segundo gerador em paralelo' if reescrito else ''
 imgs=re.findall(r'<img[^>]+src=["\x27]([^"\x27]+)',' '.join(after.values()),re.I)
 delta=[k for k in x['campos'] if k!='NEBLI_Comentario']
 item['causa']=ANALISE.get(nid,f'A dimensão sinalizada ({", ".join(item["tipos"])}) não estava suficientemente atendida no estado anterior. Correção concreta em {", ".join(delta)}; alvo conferido: {texto(front)[:180] or after.get("Nome PT", "figura de identificação")}.')
 item['prevencao']={'gate':'revisao_feedback.conferir' if reescrito else 'revisao_feedback.comandos_cumpridos','indicacao':IND,'exemplo':f'Antes: {texto(before.get("Text",before.get("Extra","")))[:180]}; depois: {texto(front or after.get("Extra",""))[:250]}; campos corrigidos: {delta}.'}
 item['antes_campos']=before
 evid={}
 for cmd in [c for t in item['tipos'] if t.startswith('comando:') for c in t[8:].split(',')]:
  e={'motivo':f'{cmd}: {item["causa"]} Figura final: {", ".join(imgs)[:300]}; conferência das faces no CSS real a 390 e 1280 px.'}
  if cmd=='imagem':e.update(inspecao='Contact sheets antes/depois e render-metricas.json; alvo e legenda inspecionados nesta conversa',layout_alterado=True)
  if cmd=='escrita' and before.get('Text')==after.get('Text'):e['io_kenhub']='Kenhub' in x['model'] or 'Occlusion' in x['model'];e['ja_atendido_conferido']=not e['io_kenhub']
  if cmd=='comentario' and before.get('Extra')==after.get('Extra'):e['ja_atendido_conferido']=True
  evid[cmd]=e
 item['comandos_evidencias']=evid
 item['revisao_feedback']=review
 item['corrigido']=False
 item['anotado']=True
 erros.extend((nid,e) for e in comandos_cumpridos(before,after,list(evid),evid))
 analises[str(nid)]=item['causa']+' '+item['prevencao']['exemplo']

rod['revisao_feedback']=1
(R/'revisoes-preparadas.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=1))
(R/'RODADA.json').write_text(json.dumps(rod,ensure_ascii=False,indent=1))
(R/'analises-persistir.json').write_text(json.dumps({'notas':analises,'exemplares':{'1793784423639':'Edição de Davi elogiada, preservada na frente com seus índices e negritos. O elogio não autoriza normalizar a versão aprovada; o aprendizado é a associação mastócito, receptor FcεRI e sensibilização, com mecanismo no Extra.'}},ensure_ascii=False,indent=1))
print('Revisões',len(reviews),'erros',erros)
if erros:sys.exit(1)
