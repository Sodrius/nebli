import json,re,html,hashlib
from pathlib import Path
from nebli.lint_cards import CLOZE,plain
from nebli.gates import modelos_por_tipo
P=Path(__file__).parent
r=json.loads((P/'RODADA.json').read_text()); its={x['nid']:x for x in r['itens']}; props=json.loads((P/'textos/propostas.json').read_text()); tipos=modelos_por_tipo(Path('flashcards/projeto/MODELOS-AUTORAL.md').read_text())
cor={
1793301694595:{'Extra':'Type I interferons activate proteins that stop translation and degrade RNA<br>This limits replication before adaptive immunity develops<br><br>'},
1793986738340:{'Extra':'<b>PGI₂</b> raises cAMP, inhibiting platelets and dilating vessels<br><b>PGE₂</b> mediates pain and fever; platelet effects vary by receptor<br><br>'},
1795859799569:{'Extra':'Pelvic plexuses supply rectal smooth muscle<br>The external anal sphincter uses the pudendal nerve<br><br>'},
1795185234278:{'Text':'A <u>germline mutation</u> in {{c2::<b>p53</b>}} predisposes patients to {{c1::<b>Li-Fraumeni</b>}} syndrome','Extra':'Inherited TP53 dysfunction weakens DNA-damage responses throughout the body<br>TP53 encodes p53, the tumor suppressor<br>This predisposes to early sarcomas, breast cancer, leukemias and adrenal tumors<br><br>'}
}
notes={
1791630907168:'Verso passa a explicar invasão e base eritematosa da candidíase oral, sem alegar que a placa não sai ao raspar. Preserva o alvo morfológico pseudohyphae da frente; não avalia a figura.',
1792083501161:'O contexto esplênico e a resposta rápida a polissacarídeos sem ajuda T diferenciam a população da célula folicular. O verso explica ligação cruzada de receptores em vez de repetir o nome.',
1792330092785:'A direção periferia→SNC distingue aferente de eferente. O verso compara estímulo convertido em impulso com comando motor, sem misturar as duas direções.',
1792347662168:'O verso explica a identidade funcional de caudado e putâmen por saídas inibitórias e a separação aparente pela cápsula interna. Não transfere a função ao pálido.',
1792350086885:'A ligação carótida interna→cerebral posterior determina a comunicante posterior; comunicante anterior une as cerebrais anteriores. Colateral é possível, sem prometer compensação sempre suficiente.',
1792447781790:'S2–S4 e nervos esplâncnicos pélvicos mantêm a mesma relação que Davi já estudava; o verso explica percurso e posição dos gânglios. A solicitação explícita de setas depende da figura.',
1792713392031:'O texto explica a origem pós-natal do ligamento venoso pelo fechamento do ducto venoso e a função fetal de desvio dos sinusoides. Extensão pedida por Davi justifica duas linhas neste IO.',
1792753633641:'Troca absoluto falso de vacina que nunca atinge SNC por redução de neurovirulência; verso situa a tradução viral no tecido nervoso e a reversão rara, sem negar o risco real.',
1792753635966:'A diferenciação dos queratinócitos é a condição para fase produtiva suprabasal do HPV. Basal é reservatório do genoma, não a camada onde se montam principalmente os vírions.',
1793199677933:'Lista de efeito citopático aprovada por Davi é preservada nos dois índices; verso distingue morfologia, fusão e morte. Não trocar o Modelo por um organizador inventado para cumprir limite mecânico.',
1793301694595:'O verso proposto acrescentava PKR/OAS sem expansão. Correção mantém os dois mecanismos concretos, interromper tradução e degradar RNA, sem introduzir siglas isoladas.',
1793984247575:'A matriz libera FGF-2 e o endotélio prolifera/migra: mecanismo visível liga lesão à angiogênese. Verso identifica o reservatório em heparam sulfato e o benefício do suprimento vascular.',
1793986738340:'A diferença pedida é PGI2 contra PGE2, não simplesmente outra linha da agregação. Correção curta inclui inibição de plaquetas e vasodilatação para PGI2, dor/febre para PGE2 e dependência do receptor.',
1794323273817:'Verso responde diretamente por que patógeno invasor induz resposta efetora: invasão/dano ativam coestimulação e citocinas. Evita dizer que toda exposição luminal a qualquer micróbio sempre inflama.',
1794420125627:'Duas lacunas de uma palavra, mutation e organization, cumprem o pedido. Critérios distinguem origem na alteração genética celular de origem na relação célula–estroma; o título delimita duas teorias, não duas verdades exclusivas.',
1794491892634:'Lacuna agora cobra septic shock, conforme pedido, com infecção desregulada e falência circulatória como pista. Tira ranking epidemiológico sem fonte e preserva explicação do mecanismo distributivo.',
1794500223206:'Davi aprovou o texto e pediu só localizar pâncreas. A proposta inclui pancreatic ducts e mantém paracellular. O parentesco lexical de between cells é limitação conhecida, mas não justifica desfazer o formato explicitamente elogiado.',
1794688546189:'Frente situa reflexão peritoneal junto ao duodeno/ceco e cobra o nome das pequenas bolsas; verso explica relevância por encarceramento de alça em hérnia interna.',
1794688986933:'As duas conexões do colo transverso usam destinos distintos: parede posterior e estômago. O verso separa ligamento do omento e mesocolo, sem trocar a direção das duas pregas.',
1794790684864:'Preserva vai-e-volta editado por Davi, distinguindo sensação geral trigeminal e gustação facial nos dois terços anteriores. Verso explicita V3/corda do tímpano e exceção das papilas circunvaladas por IX.',
1794790684914:'A antiga frente atribuía motricidade ao terço posterior como eixo único. A proposta separa sensação/gosto posterior pelo IX de musculatura lingual pelo XII, com exceção palatoglosso/X no verso.',
1794791911225:'Verso explica contração das extremidades intrafusais para manter o centro sensitivo tenso durante encurtamento; contrapõe alfa extrafusal. Assim sensitive deixa de ser mero adjetivo sem mecanismo.',
1794791911427:'Novo cloze Ia cobra tipo aferente além do neurônio alfa, como Davi pediu. Monossinapse excitadora na mesma musculatura exclui Ib e gama.',
1794791913690:'Relaciona comprimento pré-ganglionar à posição do gânglio, mantendo simpático/perto da medula e parassimpático/perto do órgão. Relação espacial explica short/long sem acrescentar fato independente.',
1795185231278:'Rb perdido libera E2F apesar da falta do sinal ciclina D–CDK4/6; verso define mitógeno como sinal de crescimento. Distingue sinal extracelular do estímulo intracelular já dispensado.',
1795185234278:'A sigla SBLA não era expandida. Retirada do alias no cloze conserva o nome Li-Fraumeni e os índices; verso identifica TP53→p53 e a predisposição multitecidual sem reduzir tudo a um tumor.',
1795688940382:'Via nociceptiva gástrica segue aferentes espinais com nervos simpáticos. Verso distingue controle reflexo vagal de convergência espinal na dor referida, sem recomendar simpatectomia.',
1795688941510:'A flexura esquerda situa a mudança entre territórios embrionários e as duas origens parassimpáticas; verso dá tronco encefálico e S2–S4 em vez de repetir apenas os nervos.',
1795688943633:'Mais lacunas acrescentam nome dos hipogástricos e segmentos S2–S4 na mesma relação do plexo. Mantém os índices antigos, sem esvaziar histórico, e não atribui sinapse no nervo.',
1795859796240:'Visão geral conserva as três camadas de controle, simpática, parassimpática e intrínseca. As duas funções entéricas são contrapostas sem inventar quarto sistema autônomo.',
1795859798230:'Verso compara lugar da sinapse: simpático antes do intestino, vagal na parede. O organizador por órgão é preservado como resposta do trajeto da aula, sem afirmar que toda fibra vagal passa só por um tronco.',
1795859799569:'A cadeia do reto converge no plexo hipogástrico inferior. O verso inicial levava o conjunto a 50 palavras; corte mantém musculatura lisa versus esfíncter externo pudendo, sem apagar a exceção útil.',
1795859800080:'Intramurais cobra nome anatômico útil em vez de expressão longa dentro da parede. A frente não apresenta essa tradução; o verso explica a localização e o contraste com os gânglios simpáticos.',
1794828454272:'Duas frentes e versos separados por card1/card2 atendem à divisão pedida sem nota nova nem remoção de índices. Simpático explica difusão por divergência, parassimpático explica efeito local por baixa divergência; cada lado precisa render independente.'}
alt={
'pseudohyphae':('conidia','Raspado de candidíase oral mostra forma filamentosa de levedura no tecido; conídios são propágulos, não essa forma invasora.'),
'marginal zone':('follicular','Resposta rápida a polissacarídeos sanguíneos sem ajuda T caracteriza a população da zona marginal, não a resposta folicular dependente de T.'),
'aferentes':('eferentes','O trajeto é da periferia ao sistema nervoso central; eferentes conduzem comandos no sentido oposto.'),
'putâmen':('globo pálido','Estriado dorsal reúne caudado e putâmen; o pálido participa de outro núcleo e não compartilha essa classificação.'),
'comunicante posterior':('comunicante anterior','Conexão entre carótida interna e cerebral posterior é posterior; a comunicante anterior une as cerebrais anteriores.'),
'S2–S4':('T1–L2','As fibras descritas são parassimpáticas sacrais pelos esplâncnicos pélvicos; T1–L2 pertence à saída simpática toracolombar.'),
'pelvic splanchnic':('hypogastric','Os segmentos sacrais levam parassimpático pelos esplâncnicos pélvicos; nervos hipogástricos conduzem principalmente a via simpática pélvica.'),
'neurovirulence':('infectivity','A vacina ainda replica no intestino, portanto a redução relevante é a capacidade de lesar tecido nervoso, não a perda de toda infectividade.'),
'suprabasal':('basal','A fase com capsídeo e montagem depende da diferenciação queratinocitária; células basais mantêm o genoma viral.'),
'shape':('tropism','O conjunto é de efeitos citopáticos na célula infectada; tropismo é preferência de células/tecidos e não mudança morfológica citopática.'),
'adhesion':('adsorption','Adesão descreve ligação célula–substrato alterada pelo efeito citopático; adsorção é a ligação inicial do vírus ao receptor.'),
'lysis':('latency','Efeito citopático de destruição celular não equivale à persistência latente sem produção viral ativa.'),
'membrane fusion':('binary fission','Sincícios resultam de fusão de membranas celulares, não de divisão binária, que separa células.'),
'inclusion bodies':('capsid symmetry','Inclusões são acúmulos celulares associados à infecção; simetria do capsídeo é arquitetura do vírion, não esse efeito celular.'),
'apoptosis':('senescence','A lista de efeito citopático inclui morte programada; senescência é interrupção duradoura do ciclo sem ser esse mecanismo de morte.'),
'antiviral state':('immunologic memory','Interferon tipo I prepara rapidamente células vizinhas para limitar tradução/replicação; memória requer resposta adaptativa específica.'),
'angiogenesis':('fibrosis','A ação descrita é proliferação e migração endotelial para vasos novos; fibrose designa deposição de matriz/cicatriz.'),
'TXA 2':('PGI₂','A linha é pró-agregante liberada por plaquetas; PGI2 é mediador endotelial antiagregante.'),
'platelets':('endothelial cells','A linha de liberação de TXA2 na agregação identifica plaquetas; endotélio íntegro fornece os sinais antiagregantes contrastados.'),
'PGI 2':('TXA₂','A linha antiagregante endotelial pede prostaciclina, enquanto TXA2 favorece agregação e é o par plaquetário oposto.'),
'NO':('thrombin','NO é o sinal endotelial antiagregante citado ao lado da prostaciclina; trombina favorece a ativação de plaquetas.'),
'endothelial':('platelet','A linha antiagregante associa PGI2/NO ao endotélio íntegro, não à produção pró-agregante plaquetária de TXA2.'),
'oral tolerance':('anergy','O nome pede o fenômeno sistêmico específico após ingestão de proteína; anergia é só um mecanismo celular possível, não o fenômeno inteiro.'),
'mutation':('selection','O nome formal da teoria é somatic mutation; seleção descreve vantagem de clones, não substitui o nome da teoria genética.'),
'organization':('mutation','O segundo modelo inicia pela relação célula–estroma e campo tecidual; mutation nomeia a primeira explicação celular genética.'),
'septic shock':('cardiogenic shock','A pista exige infecção com resposta desregulada e vasodilatação/extravasamento, não falência primária de contratilidade.'),
'paracellular':('transcellular','Sódio segue entre células/junções pela diferença elétrica; transcelular exigiria atravessar membranas celulares. Preservação da escrita explicitamente elogiada por Davi.'),
'recessos':('mesos','Pequenas bolsas cegas delimitadas por reflexão peritoneal são recessos; mesos suspendem órgãos e conduzem pedículos.'),
'mesocolo transverso':('ligamento gastrocólico','A linha liga colo transverso à parede posterior; ligamento gastrocólico o liga à curvatura maior do estômago.'),
'ligamento gastrocólico':('mesocolo transverso','A linha liga colo transverso ao estômago; mesocolo transverso parte para a parede posterior.'),
'Sensibilidade':('Motricidade','Trigêmeo na língua anterior conduz sensibilidade geral, sem controlar a musculatura lingual.'),
'erased':('neighbor','Não usado'),
'Gustação':('Motricidade','Facial pela corda do tímpano conduz gosto da língua anterior, não movimento dos músculos da língua.'),
'facial (VII)':('glossofaríngeo (IX)','O território é dois terços anteriores, cuja gustação vai pela corda do tímpano/VII; IX corresponde ao terço posterior e às circunvaladas.'),
'sensibilidade/gustação':('motricidade','O IX no terço posterior conduz modalidades sensitivas, inclusive gosto; motricidade da língua pertence ao XII salvo palatoglosso.'),
'glossofaríngeo (IX)':('facial (VII)','O território sensitivo/gustativo é o terço posterior; VII conduz principalmente gosto dos dois terços anteriores.'),
'motricidade':('gustação','XII é o nervo motor dos músculos linguais; não conduz a via gustativa descrita pelo IX.'),
'hipoglosso (XII)':('vago (X)','XII move a maioria da musculatura da língua; X é a exceção palatoglosso e não o nervo motor lingual geral.'),
'Gamma':('Alpha','Neurônios gama ajustam fibras intrafusais e sensibilidade do fuso; alfa ativa fibras extrafusais que produzem força.'),
'sensitive':('shorter','A ação gama mantém o centro sensitivo tenso e responsivo ao alongamento; encurtar o músculo inteiro é a ação extrafusal alfa.'),
'Ia':('Ib','Aferente primário do fuso excita diretamente alfa no reflexo miotático; Ib nasce no órgão tendinoso de Golgi.'),
'alpha':('gamma','O comando excita fibras extrafusais e contrai o músculo; gama ajusta sensibilidade do fuso, não a principal força muscular.'),
'Sympathetic':('Parasympathetic','Gânglios próximos à medula e pré-ganglionar curto identificam simpático; parassimpático tem gânglios próximos ao órgão.'),
'short':('long','A linha simpática situa o gânglio perto da medula, portanto o trajeto pré-ganglionar é curto, preservando a relação do Modelo.'),
'Parasympathetic':('Sympathetic','Gânglios próximos ao órgão e pré-ganglionar longo identificam parassimpático, ao contrário da cadeia simpática.'),
'long':('short','O gânglio da linha parassimpática está próximo ao órgão, exigindo trajeto pré-ganglionar longo desde o SNC.'),
'mitogen':('mutagen','O sinal normal mencionado ativa ciclina D e promove entrada no ciclo; mutágeno altera DNA e não nomeia o estímulo proliferativo.'),
'p53':('Rb','A síndrome Li-Fraumeni decorre de alteração germinativa TP53; Rb relaciona-se a retinoblastoma, não a essa síndrome.'),
'Li-Fraumeni':('Lynch','A pista é mutação germinativa p53; Lynch decorre de reparo de pareamento defeituoso e não de TP53.'),
'simpático':('parassimpático','Aferentes nociceptivos gástricos acompanham vias espinais simpáticas; vagais sustentam predominantemente reflexos viscerais.'),
'flexura esquerda':('flexura direita','A transição entre intestino médio e posterior muda suprimento vagal para pélvico perto da flexura esquerda, não da direita.'),
'hipogástrico inferior':('hipogástrico superior','O plexo da frase recebe nervos hipogástricos e parassimpático pélvico; o superior é a etapa proximal antes dessa convergência.'),
'simpáticas':('parassimpáticas','Fibras trazidas pelos nervos hipogástricos são a via simpática; parassimpáticas chegam pelos esplâncnicos pélvicos.'),
'hipogástricos':('esplâncnicos pélvicos','A frase reserva a via pelos nervos hipogástricos ao simpático; esplâncnicos pélvicos já são a entrada parassimpática sacral.'),
'esplâncnicos pélvicos':('hipogástricos','A entrada parassimpática sacral usa esplâncnicos pélvicos; hipogástricos trazem a via simpática do plexo superior.'),
'pré-vertebrais':('intramurais','A sequência da linha simpática esplâncnica sinapsa em gânglios pré-vertebrais; intramurais são a etapa parassimpática no órgão.'),
'vago':('frênico','A linha pede via parassimpática craniana do tubo digestório; frênico é somático ao diafragma e não a substitui.'),
'mioentérico':('submucoso','A função da linha é motilidade, regulada pelo plexo mioentérico; submucoso relaciona-se a secreção e fluxo local.'),
'submucoso':('mioentérico','O papel secreção/fluxo local distingue plexo submucoso; mioentérico organiza principalmente motilidade.'),
'mesentérico superior':('mesentérico inferior','Jejuno e íleo são intestino médio, associado ao território mesentérico superior; inferior atende intestino posterior.'),
'posterior':('anterior','O organizador pede a principal continuação vagal via ramo celíaco do tronco posterior; anterior fornece principalmente ramos gástricos/hepáticos.'),
'hipogástrico superior':('celíaco','O trajeto simpático retal desce pelo hipogástrico superior e nervos hipogástricos; celíaco pertence ao abdome superior.'),
'intramurais':('pré-vertebrais','Fibras vagais atravessam o plexo celíaco sem sinapse e fazem-na nos gânglios da parede intestinal, não nos pré-vertebrais simpáticos.'),
'diffuse':('local','Divergência simpática para muitos neurônios pós-ganglionares espalha a resposta, diferente do recrutamento orgânico mais delimitado parassimpático.'),
'local':('diffuse','Baixa divergência e gânglios junto ao órgão delimitam a resposta parassimpática; difusão sistêmica corresponde ao outro card.'),
}
# Alias do nome anatômico mantido como Davi editou.
alt['trigêmeo (V)']=('facial (VII)','A linha pede sensibilidade geral da língua anterior pelo lingual/V3; facial conduz principalmente gustação via corda do tímpano.')
res=[]
for e in props:
 nid=e['nid']; f=its[nid]['antes_campos']|e['fields']; corrections=cor.get(nid,{}).copy(); f.update(corrections)
 # Resposta em negrito nas frentes antigas tocadas, sem mudar seu conteúdo ou índices.
 t=f.get('Text','')
 def bold(m):
  value=m.group(2)
  if '<b>' in value or '<strong>' in value:return m.group(0)
  return m.group(0).replace(value,'<b>'+value+'</b>',1)
 if t:
  tt=CLOZE.sub(bold,t)
  if tt!=t: corrections['Text']=tt;f['Text']=tt;t=tt
 # Preserve mídia do campo original em toda correção de verso.
 for k in ['Extra','Imagem Verso']:
  old=re.findall(r'<img\b[^>]*>',its[nid]['antes_campos'].get(k,''),re.I)
  if k in corrections:
   for img in old:
    if img not in corrections[k]: corrections[k]+=img
   f[k]=corrections[k]
 lac=[]
 visible=CLOZE.sub('[...]',t)
 segments=[plain(x).strip() for x in re.split(r'\[\.\.\.\]',visible)]
 pista=max(segments,key=len,default='')
 for m in CLOZE.finditer(t):
  ans=m.group(2); target=plain(ans).strip(); alternate,reason=alt[target]
  lac.append({'resposta':ans,'pista':pista,'alternativa':alternate,'porque_nao':reason})
 dest={}
 for field in ['Text','Extra']:
  dest[field]=[]
  for m in re.finditer(r'<(?:b|strong)\b[^>]*>(.*?)</(?:b|strong)>',f.get(field,''),re.S|re.I):
   value=plain(m.group(1))
   inside=any(c.start()<=m.start()<c.end() for c in CLOZE.finditer(f.get(field,'')))
   dest[field].append({'trecho':value,'funcao':('Nome ou atributo cobrado nesta lacuna, separando a resposta '+value+' da alternativa confrontada no parecer.' if inside else 'Marca '+value+' como o objeto ou critério específico da relação analisada neste card; a função é conferida junto ao contraste descrito: '+notes[nid])})
 mod=e['modelo']; assert mod['nid'] in tipos[mod['tipo']]
 feedback={'lacunas':lac,'destaques':dest,'clareza':notes[nid]}
 res.append({'nid':nid,'veredito':'corrigir' if corrections else 'aprovado','evidencia':notes[nid],'correcoes':corrections,'modelo_validado':mod,'campos_revisados':{k:f[k] for k in ['Text','Extra','Imagem Verso'] if k in f},'revisao_feedback':feedback,'limite':'Imagens não inspecionadas nesta revisão de texto; principal confere mídia e versão final mesclada.'})
out={'estado':'concluido','revisor':'/root/destaques como revisor independente dos textos; não escreveu as propostas de textos','modelo':'modelo herdado da sessão, sem CLI fallback','execucao':'comentarios-2026-12-01/revisao_independente.py','aprendizado_lido_sha':hashlib.sha256(Path('flashcards/projeto/APRENDIZADO-REVISOR.md').read_bytes()).hexdigest(),'itens':res}
(P/'revisao-textos-parecer.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
print(len(res),'revisados',sum(x['veredito']=='corrigir' for x in res),'com ajustes')
