import json,re
from pathlib import Path
from nebli.revisao_feedback import texto,hash_campos
B=Path('arquivos-trabalho/comentarios-2026-12-01')
a={i['nid']:i for i in json.loads((B/'RODADA.json').read_text())['itens']}
p=json.loads((B/'textos/propostas.json').read_text())
# Each tuple is one occurrence, in final-text order: visible cue, plausible alternative, exclusion.
L={
1792083501161:[('blood–white pulp border','follicular','A borda esplênica e a resposta rápida sem ajuda T separam zona marginal da resposta folicular com centro germinativo.')],
1792350086885:[('liga a carótida interna à cerebral posterior','comunicante anterior','A comunicante anterior liga as cerebrais anteriores entre si, não a carótida interna ao sistema posterior.')],
1792753633641:[('Sabin vaccine','transmissibility','A atenuação da vacina oral limita dano no sistema nervoso; ela ainda replica e pode ser transmitida no intestino.')],
1792753635966:[('As keratinocytes differentiate','basal','A manutenção do genoma ocorre basalmente; montagem de partículas acompanha diferenciação acima da camada basal.')],
1793984247575:[('build new vessels','fibroplasia','A construção de vasos por células endoteliais é angiogênese; fibroplasia produz matriz por fibroblastos.')],
1794420125627:[('DNA changes in one cell initiate cancer','organization','A primeira teoria começa em alteração genética celular, não no arranjo das interações do tecido.'),('Disrupted cell–stroma interactions initiate cancer','mutation','A segunda teoria põe o evento inicial no campo tecidual e suas interações, não numa mutação celular isolada.')],
1794491892634:[('dysregulated response to infection','cardiogenic shock','A causa infecciosa com vasodilatação e extravasamento caracteriza o mecanismo séptico, não falência primária da bomba cardíaca.')],
1794500223206:[('pulling Na⁺ between cells','transcellular','O enunciado especifica passagem entre as células, excluindo travessia pelos seus citoplasmas.')],
1794688546189:[('pequenas bolsas de fundo cego','mesos','Recessos são bolsas peritoneais; mesos são pregas de conexão que conduzem vasos e nervos.')],
1794688986933:[('À parede posterior','ligamento gastrocólico','A ligação do colo à parede posterior define seu mesocolo; o gastrocólico vai até o estômago.'),('À curvatura maior do estômago','mesocolo transverso','O mesocolo vai à parede posterior; esta linha pede a conexão do colo com a curvatura maior.')],
1794790684914:[('1/3 posterior','motricidade','A primeira linha cobre modalidades da mucosa posterior, enquanto a linha de músculos cobre ação motora.'),('1/3 posterior','facial (VII)','VII conduz gustação anterior; IX conduz sensibilidade geral e gustação do terço posterior.'),('Músculos','gustação','A linha especifica músculos, logo a modalidade é comando motor, não informação gustativa.'),('Músculos','glossofaríngeo (IX)','IX dá sensibilidade e gustação posterior; XII comanda a musculatura lingual, salvo a exceção declarada no verso.')],
1794791911427:[('spindle','Ib','A fibra do fuso neuromuscular é Ia; Ib vem do órgão tendinoso de Golgi, outro receptor e reflexo.'),('directly excites','gamma','O neurônio alfa contrai fibras extrafusais do músculo; gama ajusta fibras intrafusais do fuso.')],
1794791913690:[('ganglia near the spinal cord','Parasympathetic','O padrão simpático possui gânglios junto à medula; o parassimpático tem gânglios próximos ou dentro do órgão.'),('ganglia near the spinal cord','long','Do SNC ao gânglio próximo a distância é curta; o trecho longo restante é pós-ganglionar.'),('ganglia near the organ','Sympathetic','A proximidade do gânglio ao órgão é o padrão parassimpático, não a cadeia simpática paravertebral.'),('ganglia near the organ','short','A fibra pré-ganglionar vai do SNC até o órgão distante; por isso é longa neste sistema.')],
1795688940382:[('dor gástrica','parassimpático','A dor visceral gástrica alcança segmentos torácicos junto aos esplâncnicos simpáticos; o vago serve sobretudo reflexos.')],
1795688943633:[('O plexo','hipogástrico superior','A convergência de esplâncnicos pélvicos com nervos hipogástricos é o plexo inferior, não o superior.'),('dos nervos','parassimpáticas','A origem pelos nervos hipogástricos identifica a chegada simpática, contrastada com os esplâncnicos pélvicos.'),('dos nervos','esplâncnicos pélvicos','Os nervos que descem do plexo superior são hipogástricos; os esplâncnicos pélvicos trazem a outra modalidade.'),('parassimpáticas de','T1–L2','A origem sacral parassimpática é S2–S4; os níveis toracolombares pertencem ao simpático.'),('parassimpáticas','esplâncnicos sacrais','Os pélvicos são parassimpáticos sacrais; os esplâncnicos sacrais vêm do tronco simpático.')],
1795859796240:[('Simpático: esplâncnicos → gânglios','paravertebrais','As vísceras digestivas recebem simpático pelos gânglios pré-vertebrais; a cadeia paravertebral não é o destino descrito.'),('Parassimpático:','frênico','O suprimento parassimpático craniano digestivo vem do vago, não do frênico somatomotor.'),('depois,','esplâncnicos lombares','Depois do limite médio/posterior entram os esplâncnicos pélvicos parassimpáticos, não os lombares simpáticos.'),('Intrínseco:','submucoso','O rótulo motilidade exige o plexo entre camadas musculares; o submucoso regula a mucosa.'),('(secreção/fluxo)','mioentérico','O plexo submucoso regula secreção e fluxo local; o mioentérico é o eixo da motilidade.')],
1795859799569:[('Simpático: plexo','hipogástrico inferior','A linha descreve o plexo de origem dos nervos hipogástricos, que descem do superior ao inferior.'),('Parassimpático:','hipogástricos','Os esplâncnicos pélvicos saem de S2–S4 e são parassimpáticos; os hipogástricos trazem a rota simpática.'),('Convergência: plexo','hipogástrico superior','A mistura das duas vias para formar o plexo retal se dá no inferior, distal aos nervos hipogástricos.')],
1795859800080:[('do intestino','pré-vertebrais','O vago atravessa os gânglios pré-vertebrais sem sinapse; o neurônio pós-ganglionar está na parede intestinal.')]
}
for i in p:
 f=a[i['nid']]['antes_campos']|i['fields']
 if 'Text' not in i['fields']: continue
 cl=re.findall(r'\{\{c\d+::(.*?)(?:::.*?)?\}\}',f['Text'],re.S)
 vals=L[i['nid']]
 assert len(cl)==len(vals),(i['nid'],len(cl),len(vals))
 q={'autor':'autoavaliação pelo agente textos; não é revisor independente','sha256':hash_campos(f),'lacunas':[dict(resposta=texto(c),pista=v[0],alternativa=v[1],porque_nao=v[2]) for c,v in zip(cl,vals)],'destaques':{},'clareza':i['diagnostico']+' Contexto e relação foram conferidos na frente final, sem usar a imagem como prova factual.'}
 for k in ['Text','Extra']:
  marks=re.findall(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>',f.get(k,''),re.S|re.I)
  q['destaques'][k]=[{'trecho':texto(m),'funcao':('Nome da resposta que deve ser recuperada nesta relação: '+texto(m)) if '{{' in f[k] else ('Termo que organiza o contraste explicado no verso: '+texto(m))} for m in marks]
 i['autoavaliacao']=q
(B/'textos/propostas.json').write_text(json.dumps(p,ensure_ascii=False,indent=2))
print('Autoavaliação acrescentada a',len(L),'frentes; hash será invalidado se principal mesclar mudanças.')
