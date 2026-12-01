from pathlib import Path
from PIL import Image,ImageDraw
import json,re,shutil
P=Path('arquivos-trabalho/comentarios-2026-12-01/figuras');O=Path.home()/'NEBLI-privado/kenhub/comentarios-20261201/texto';O.mkdir(parents=True,exist_ok=True)
M=Path.home()/'Library/Application Support/Anki2/User 1/collection.media'; R={str(i['nid']):i for i in json.load(open(P.parent/'RODADA.json'))['itens']}; pro=json.load(open(P/'propostas.json'))
from nebli.decks import Anki
A=Anki(); ns=A('notesInfo',notes=[1794323273167,1792348880739,1795688940382]);
for n in ns:R[str(n['noteId'])]={'antes_campos':{k:v['value'] for k,v in n['fields'].items()}}
STYLE='display:block;width:100%;max-width:1000px;height:64vh;object-fit:contain;margin:16px auto'
def setimage(nid,src,box,ev,fonte,acao='trocar',logo=False):
 im=Image.open(src if isinstance(src,Path) else M/src).convert('RGB'); w,h=im.size
 if box: im=im.crop(tuple(round(x*y) for x,y in zip(box,[w,h,w,h])))
 if logo:
  seal=Image.open(M/'khatlas-3187-en.jpg').crop((1330,1330,1400,1400)).resize((50,50));im.paste(seal,(im.width-50,im.height-50))
 name=f'c0112-{nid}-focal-v2.jpg'; im.save(O/name,quality=96)
 old=R[str(nid)]['antes_campos']['Extra']; html=f'<img src="{name}" style="{STYLE}">'
 new=old+'<br><br>'+html if acao=='acrescentar' else re.sub(r'<img\b[^>]*>','',old)+'<br><br>'+html
 pro[str(nid)]={'acao':acao,'campos':{'Extra':new},'midia':{name:str(O/name)},'evidencia':ev,'fonte':fonte,'busca':'AnKing: busca.json e busca-extra.json; livros/atlas: fontes e recortes citados.','inspecao':'prancha-final-texto-*.jpg, aberta pelo agente','troca':True}
# Ajustes dos primeiros recortes depois da inspeção.
setimage(1791000310976,'28f38c4892f40525fdb651ffa8badb2d.png',(0,0,1,.46),'Painel de glicose inclui Na+/K+-ATPase basolateral e SGLT1 apical, sem cortar o transportador nem incluir linhas de frutose/galactose.','AnKing1482115445612 Extra')
setimage(1791052036733,'khazul-661ae56a0252-back-r.jpg',None,'A figura Kenhub mostra a camada circular engrossada em verde ao redor do canal anal; a seta e caixa nomeiam o esfíncter interno sem a poluição de vasos da figura anterior.','Kenhub, vista posterior do canal anal')
setimage(1791625430082,'nebli-cd40-macrofago-abbas-20261026.jpeg',(0,0,1,.59),'Amplia CD40L/CD40 na interação T–macrófago e preserva os quadros completos das consequências; a tabela inferior redundante sai.','Abbas painelA')
setimage(1795688932384,'nebli-uc08-fi08-p03f.png',(0,0,1,.64),'O painel da lâmina preserva todo o circuito curto sensorial–interneurônio–motor na parede e o contrasta com o longo, sem os parágrafos de doença e listas laterais.','Lâmina Fisio08')
# Novas figuras identificadas no acervo.
setimage(1790979869860,'ghrelin-hunger.jpg',(.40,.15,1,.95),'O quadro focal do Pixorize liga ghrelin ao estômago roncando e à fome; a legenda explicita o sinal, sem adicionar clínica de Prader–Willi.','Pixorize da coleção, ghrelin-hunger.jpg')
setimage(1792659587226,'coment2011b-v1-langman-mesoderma-visceral.png',None,'Corte de embrião mostra as lâminas parietal e visceral do mesoderma lateral separadas pela cavidade celômica, que origina o revestimento seroso.','Langman, painel de mesoderma lateral')
setimage(1792695019915,'mb58-ha-na-slide134-20261103.png',None,'Diagrama real da aula mostra HA no vírion e neuraminidase cortando receptor de ácido siálico na liberação, contrapondo ligação e saída.','Aula Multiplicação viral lâmina134')
setimage(1793301694595,P/'abbas45.png',(.51,.07,.90,.285),'Painel superior da figura2-18 mostra IFN liberado pela infectada e indução de enzimas que bloqueiam replicação nas vizinhas. Excluído o painel inferior porque nele a tradução imprime erroneamente DNA sob RNase.','Abbas fig2-18, página44 impressa; apenas painel parácrino superior')
setimage(1793784428840,'a80f3b267d2602619a54f6b55ec55750.webp',(.495,.055,.735,.93),'Coluna tipoIII da tabela AnKing reúne deposição de imunocomplexos, complemento/neutrófilos e exemplos glomerulares/articulares; recorte exclui os outros tipos de hipersensibilidade.','AnKing1487207162179 Extra')
setimage(1794500224732,'fi12-fases.png',(0,.43,1,1),'Retira cabeçalho grande de secreção pancreática e amplia as três fases com seus10%,10% e80% na própria figura docente.','Aula Fisiologia12')
setimage(1794500225484,'fi12-acinar.png',(.03,.23,.92,1),'Recorte da célula acinar concentra vesículas secretoras e a chave H+-ATPase, retirando o topo CCK/ACh que não é o alvo da lacuna.','Aula Fisiologia12, célula acinar')
setimage(1794790684864,P/'lingua1391.png',(.35,.17,.79,.32),'Novo recorte da figura8.91 mantém a ponta da língua e os rótulos corda do tímpano(VII)/lingual(V3), agora extraído diretamente da página em vez de ampliar o JPG antigo.','Moore fig8.91, dois terços anteriores')
setimage(1794790684914,P/'lingua1391.png',(.25,.005,.79,.21),'Recorte posterior da figura8.91 concentra glossofaríngeoIX, laringeo internoX e palatoglosso, para conferir a distribuição do terço posterior sem misturar motricidade global.','Moore fig8.91, terço posterior')
setimage(1794791913690,P/'moore828.png',(.04,.675,.97,.90),'PainelB mostra fibras pré-ganglionares simpáticas terminando no gânglio pré-vertebral e parassimpáticas atravessando até o gânglio intrínseco, o contraste de comprimentos cobrado.','Moore fig5.88B')
setimage(1795688931881,P/'moore828.png',(.04,.675,.97,.90),'PainelB mostra o plexo periarterial conduzindo ambas fibras para a parede intestinal, com gânglio simpático fora e intrínseco dentro da parede.','Moore fig5.88B')
setimage(1795859796780,P/'moore828.png',(.04,.015,.96,.67),'PainelA identifica celíaco, aorticorrenais, mesentérico superior e mesentérico inferior no eixo aórtico, cobrindo os quatro gânglios que o atlas609 não mostrava todos.','Moore fig5.88A')
setimage(1795859796240,P/'moore828.png',(.04,.015,.96,.90),'A figura completa sem legenda reúne gânglios simpáticos externos, saída vagal e sacral e gânglio intrínseco no intestino, os três componentes do organizador.','Moore fig5.88A–B')
setimage(1795859798230,'c2711-1795688941252-jejuno-ileo-ampliado.png',None,'Esquema real da aula rotula tronco vagal posterior e gânglio mesentérico superior no trajeto para jejuno/íleo, os dois lados cobrados.','Aula AN14, figura original de inervação do jejuno/íleo')
# Fonte já adequada, ajuste real da escala para o zoom60%.
for nid,ev in {1792347662168:'Corte coronal atual identifica caudado e putâmen; passa a ocupar altura explícita64vh, mantendo o critério anatômico.',1792439189978:'O corno temporal destacado em verde permanece; altura64vh amplia a curvatura inferior sem trocar a relação anatômica.',1795185243304:'Diagrama PD-1/PD-L1 permanece como metade imune da comparação; altura64vh torna rótulos legíveis.',1795205209976:'O dominó do Sketchy é o mnemônico específico da herança dominante; figura passa a altura64vh.',1795688939381:'Ramos gástricos ao longo da curvatura menor continuam visíveis; altura64vh evita miniatura do corpo inteiro.',1795688941252:'Esquema da aula conecta vagal posterior e intestino; altura64vh amplia os rótulos.',1795688941510:'A figura marca flexura esquerda com seta ciano; altura64vh amplia o limite sem acrescentar figura genérica.',1792348880739:'O fórnice verde abaixo do corpo caloso aparece na vista medial; altura64vh amplia esse arco.'}.items():
 old=R[str(nid)]['antes_campos']['Extra'];new=re.sub(r'<img\b[^>]*>',lambda m:re.sub(r'\sstyle="[^"]*"','',m.group())[:-1]+f' style="{STYLE}">',old)
 pro[str(nid)]={'acao':'ampliar','campos':{'Extra':new},'midia':{},'evidencia':ev,'busca':'Inspeção da figura atual e busca por alvo na coleção (busca.json), atlas e livros locais; fonte atual já mostra a estrutura.','inspecao':'figura atual aberta em restantes0/1/2 ou adicionais.jpg','troca':False}
# Os livros/atlas não forneceram substituta fiel para estas relações específicas.
sem={1793199677933:('cytopathic','O AnKing só tinha outras manifestações isoladas; a micrografia HSV mostra arredondamento/lise, não o conjunto de seis alterações. Mantido sem figura genérica.'),1793986756527:('embolism','Busca systemic embolism/tromboembolismo sistêmico: AnKing sem diagrama específico; Robbins p147 descreve origem80%cardíaca mas não traz figura causal nesse trecho.'),1794322623244:('fistula','AnKing rectovaginal oferece clínica/diagnóstico; a figura atual da cloaca mostra septação normal, mas não foram achados painéis fidedignos das três comunicações na biblioteca local.'),1795223740914:('editing','Busca immunoediting/immunodeficient tumor e Robbins trecho imunoedição. Gráfico atual é incidência primária de sarcoma, não transplante/rejeição. Sem figura certa do ensaio de rejeição no material acessível.'),1794323273167:('dendritic tight junction','AnKing e figuras da imunidade de mucosas/Abbas foram examinados: a imagem atual é transporte deIgA, não dendrito formando tight junction. Nenhuma substituta local adequada localizada.'),1795688940382:('gastric visceral afferent sympathetic T6 T9','AnKing e Moore fig1.41/5.88 mostram aferentes gerais, mas não o trajeto gástricoT6–T9 específico sem mistura. Sem figura fiel ao alvo encontrada.')}
for nid,(q,mot) in sem.items():
 pro[str(nid)]={'acao':'sem_figura','campos':{},'midia':{},'evidencia':mot,'onde_procurou':f'AnKing/coleção: {q}; buscas persistidas em busca.json e busca-extra.json. Livros: Abbas/Robbins/Moore e figuras locais da aula conforme descrição.','retirado_por_davi':True,'motivo':mot,'remover_imagem_errada_recomendado':nid in [1794323273167,1795223740914]}
# Mover os arquivos Kenhub gerados no primeiro rascunho para o privado.
for v in pro.values():
 for name,src in list(v.get('midia',{}).items()):
  src=Path(src)
  if src.parent==P/'img' or src.parent==P.resolve()/'img':
   dst=O/name;shutil.copy2(src,dst);v['midia'][name]=str(dst)
# A mesma figura não pode ser repetida entre cards: aviso para composição final de anteparo.
pro['1795688931881']['duplicidade_potencial']='Moore5.88B também foi proposto1794791913690; escolher recorte alternativo ou uma figura só no conjunto ao mesclar.'
pro['1795859798230']['duplicidade_potencial']='Figura já usada1795688941252 no deck; principal deve preferir um destino ou outro.'
json.dump(pro,open(P/'propostas.json','w'),ensure_ascii=False,indent=2)
# Pranchas apenas de figuras realmente novas (a lista inclui a dimensão na legenda).
arr=[(nid,next(iter(v['midia'].values()))) for nid,v in pro.items() if v.get('midia')]
for off in range(0,len(arr),6):
 s=Image.new('RGB',(1200,1500),'#ddd');d=ImageDraw.Draw(s)
 for j,(nid,src) in enumerate(arr[off:off+6]):
  im=Image.open(src);im.thumbnail((590,460));x=j%2*600;y=j//2*500;s.paste(im,(x+(590-im.width)//2,y+30));d.text((x+4,y+4),nid,fill='black')
 s.save(P/f'prancha-final-texto-{off//6}.jpg')
print('propostas',len(pro))
