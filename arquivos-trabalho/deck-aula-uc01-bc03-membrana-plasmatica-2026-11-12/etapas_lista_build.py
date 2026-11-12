import json
L={}  # lamina -> (bloco, saber, tipo)
def l(ns,b,s,t):
    for n in ns: L[n]=(b,s,t)
l([4,25,28],'B1','Toda membrana celular (plasmática e das organelas) tem a mesma estrutura geral: bicamada lipídica de ~5 nm com proteínas inseridas','T5')
l([5],'B1','Delimitação: a membrana plasmática separa o líquido intracelular do extracelular e mantém composições diferentes nos dois lados','T1')
l([6,108],'B1','Na+ é o principal cátion do líquido extracelular e K+ o do intracelular; a membrana mantém essa assimetria iônica','T5')
l([8,9],'B1','Compartimentalização: membranas internas criam microambientes (organelas) com composição e funções próprias','T1')
l([10,11,134],'B9','A compartimentalização da membrana do enterócito direciona a glicose do lúmen ao sangue: entra no ápice por simporte Na+-glicose e sai pela base por difusão facilitada (GLUT), com a bomba Na+/K+ basolateral','T2')
l([13,14,104],'B1','Gradiente iônico como energia: bombas criam gradiente de H+ através da membrana e a ATP sintase usa o refluxo de H+ para fazer ATP (como água represada na usina)','T1')
l([15,149],'B10','Potencial de membrana: poucos íons cruzando a membrana criam desbalanço de cargas entre os dois lados, com o volume de cada lado ainda neutro','T1')
l([18,103],'B8','Funções das proteínas de membrana: transportadoras, âncoras, receptoras e enzimas (mais canais, marcadores de identidade e adesão)','T4')
l([19],'B1e','Exemplo de receptor de membrana: o LPS bacteriano liga CD14/TLR4 do macrófago e dispara transcrição de genes inflamatórios','T1')
l([20,70],'B7e','Exemplo de lipídeo de membrana na sinalização: a fosfolipase C cliva PIP2 da face citosólica em IP3 (libera Ca2+ do RE) e DAG (fica na membrana e ativa PKC)','T1')
l([21,69],'B7e','Fosfoinositídeos fosforilados na face citosólica servem de sítio de ancoragem para proteínas sinalizadoras intracelulares','T1')
l([22],'B1e','A membrana ancora e liga células por junções: de ancoramento, ocludentes, comunicantes e sinalizadoras','T4')
l([27],'B2','Componentes da membrana: colesterol e fosfolipídeos formam a bicamada; carboidratos ligados a lipídeos formam glicolipídeos e a proteínas, glicoproteínas','T4')
l([29,61],'B2','A razão proteína:lipídeo e a composição lipídica variam com a função da membrana: a mielina (isolante) é pobre em proteína, a membrana mitocondrial interna (cadeia respiratória) é rica','T3')
l([31,46,47],'B4','Lipídeos anfipáticos se reúnem espontaneamente em bicamada em meio aquoso, com as cabeças voltadas para a água e as caudas protegidas no centro','T1')
l([32],'B3','Lipídeo de membrana é anfipático: cabeça polar hidrofílica e uma ou duas caudas hidrocarbonadas hidrofóbicas','T5')
l([33],'B3','Há três classes de lipídeos de membrana, todos anfipáticos: fosfolipídeos, esteróis (colesterol) e glicolipídeos','T4')
l([34],'B3','Fosfoglicerídeo: glicerol ligado a dois ácidos graxos e a um fosfato com álcool; fosfoesfingolipídeos derivam da esfingosina','T2')
l([35],'B3','A fosfatidilcolina (cabeça de colina) é o fosfolipídeo mais comum das membranas','T5')
l([36],'B3','Cauda saturada não tem ligação dupla (máximo de H) e fica reta; cauda insaturada tem dupla cis que cria uma dobra','T3')
l([38],'B3','Colesterol é um esterol: hidroxila como pequena cabeça polar, anel esteroide rígido e plano e cauda hidrocarbonada','T5')
l([39,57,58],'B5','O colesterol se encaixa entre os fosfolipídeos com a OH junto às cabeças; o anel rígido enrijece a região próxima às cabeças, reduz a permeabilidade e impede que as caudas cristalizem','T1')
l([40,62,63,66],'B7','Assimetria: a face externa da membrana plasmática concentra fosfatidilcolina, esfingomielina e glicolipídeos; a face citosólica, fosfatidiletanolamina, fosfatidilserina e fosfatidilinositol','T4')
l([43],'B3','Glicolipídeos (galactocerebrosídeo, gangliosídeos com ácido siálico) derivam da esfingosina e ficam na camada externa','T5')
l([44,74,75],'B7','Glicolipídeos estão só na face não citosólica: recebem o açúcar no lúmen do Golgi e não há flipase que os devolva','T1')
l([45],'B4','Moléculas hidrofóbicas obrigam a água a se organizar ao redor delas (custo energético), por isso se agrupam e reduzem o contato com a água','T1')
l([48],'B4','O formato decide o agregado: lipídeo de uma cauda (cone, detergente) forma micela; fosfolipídeo de duas caudas (cilindro) forma bicamada','T3')
l([49],'B4','Borda de bicamada exposta à água é desfavorável, por isso a bicamada se fecha em compartimento selado e se autossela quando perfurada','T1')
l([50],'B5','Na bicamada, fosfolipídeos fazem difusão lateral, rotação e flexão rápidas; o flip-flop entre monocamadas é raro sem proteína','T3')
l([51],'B5','Modelo do mosaico fluido: fluido pelo movimento das moléculas no plano, mosaico pelos componentes diferentes lado a lado','T5')
l([52],'B5','A fluidez da membrana é regulada porque permite difusão e interação de proteínas, fusão de membranas e divisão igual entre células-filhas','T1')
l([53],'B5','O aquecimento converte a bicamada de gel em cristal líquido (mais fluida); o frio reduz a fluidez','T1')
l([54,55],'B5','Caudas mais curtas e com insaturações cis empacotam menos, por isso aumentam a fluidez (e baixam o ponto de fusão)','T1')
l([56],'B5','Bactérias em temperatura mais baixa aumentam a razão insaturado/saturado das caudas para manter a fluidez constante','T1')
l([59,60,101],'B6','Balsas lipídicas: domínios transitórios ricos em colesterol e esfingolipídeos que concentram proteínas ancoradas por GPI e caveolina','T5')
l([64,65],'B7','Fosfolipídeos novos são inseridos na face citosólica da membrana do RE e flipases transferem parte deles para a outra monocamada','T2')
l([67,68],'B7','O fosfatidilinositol fica na face citosólica e é fosforilado por quinases (PI3K) em fosfoinositídeos de sinalização','T1')
l([71],'B7e','Na apoptose a flipase é inativada e a scramblase ativada, e a fosfatidilserina, antes só citosólica, aparece na face externa','T1')
l([72],'B7e','A fosfatidilserina exposta marca a célula apoptótica para ser fagocitada sem inflamação','T1')
l([76],'B7','Na transferência por vesículas a membrana mantém a orientação: a face citosólica continua voltada para o citosol e a luminal para o exterior','T1')
l([77],'B8','A bicamada dá a estrutura e a barreira; as proteínas (~50% da massa) fazem a maioria das funções específicas de cada membrana','T5')
l([78,86,87,88,91],'B8','Modos de associação das proteínas à bicamada: transmembrana, α-hélice anfipática numa monocamada, ancorada por lipídeo e periférica ligada a outra proteína','T4')
l([79],'B8','Proteína integral só sai da membrana com detergente; periférica sai com extração branda (sal, pH) que preserva a bicamada','T3')
l([80,81,83],'B8','O segmento transmembrana é α-hélice de ~20 aminoácidos hidrofóbicos: as pontes de H do esqueleto peptídico se fazem dentro da hélice, longe dos lipídeos','T1')
l([82],'B8','Em proteínas de múltipla passagem, hélices anfipáticas se agrupam com a face polar para dentro, formando o poro de canais e transportadores','T1')
l([84,85],'B8','Barril β forma poros grandes e rígidos (porinas) e se restringe às membranas externas de bactérias, mitocôndrias e cloroplastos','T3')
l([89],'B8','Ancoragem por lipídeo ligado covalentemente endereça uma proteína feita no citosol à face citosólica da membrana','T1')
l([90],'B8','Proteína ancorada por glicosilfosfatidilinositol (GPI) fica inteira na face externa da membrana plasmática','T5')
l([92],'B8e','O gangliosídeo GM1 da superfície é o receptor da toxina colérica: exemplo de glicolipídeo exposto na face externa','T7')
l([93],'B8b','A glicosilação ocorre no lúmen do RE e do Golgi, por isso os açúcares das glicoproteínas ficam sempre na face externa (topologia)','T1')
l([94],'B8b','Glicocálice: camada de carboidratos de glicoproteínas, glicolipídeos e proteoglicanos, toda na face não citosólica','T5')
l([95],'B8b','O glicocálice protege a célula de danos químicos e mecânicos e a lubrifica; inclui moléculas secretadas e adsorvidas, sem limite nítido com a MEC','T1')
l([96],'B8b','A diversidade e ramificação dos oligossacarídeos de superfície os tornam ricos em informação para reconhecimento célula-célula e endereçamento','T1')
l([97],'B8e','Os antígenos ABO são oligossacarídeos da superfície da hemácia que diferem pelo açúcar terminal (A: N-acetilgalactosamina; B: galactose)','T5')
l([98],'B8e','Lectinas endoteliais (selectinas) reconhecem carboidratos dos leucócitos e medeiam adesão transitória (rolamento) até a migração ao tecido','T1')
l([99],'B8c','Proteínas de membrana difundem no plano: na fusão de célula humana com de camundongo, as proteínas marcadas se misturam em ~40 min','T6')
l([100],'B8c','Junções ocludentes restringem proteínas aos domínios apical e basolateral do epitélio; o espermatozoide tem três domínios de membrana','T1')
l([102],'B8c','Quatro modos de restringir a mobilidade lateral: ligação ao córtex (citoesqueleto), à matriz extracelular, a proteínas de outra célula e barreiras de difusão','T4')
l([106,107],'B9','A bicamada sem proteínas deixa passar gases e pequenas moléculas apolares, pouco as pequenas polares sem carga e quase nada íons e moléculas polares grandes (glicose)','T4')
l([109],'B9','Tipos de transporte: passivo (difusão simples, facilitada, osmose), ativo (primário e secundário) e vesicular (endocitose, exocitose, transcitose)','T4')
l([110,111],'B9','Difusão é o movimento espontâneo a favor do gradiente; para íons, a força é o gradiente eletroquímico (concentração e potencial de membrana)','T1')
l([113],'B9','A difusão simples pela bicamada aumenta com a lipossolubilidade (coeficiente de partição óleo-água) e diminui com o tamanho da molécula','T1')
l([114,118,119,122],'B9','A difusão facilitada é passiva e usa proteínas de canal (poro) ou proteínas transportadoras','T4')
l([115],'B9','Proteína formadora de canal sem comporta fica sempre aberta (poro); com comporta abre por estímulo ou oscila entre aberto e fechado','T3')
l([116,147],'B9','Comportas de canais iônicos abrem por mudança de voltagem, ligação de ligante ou estímulo mecânico','T4')
l([117],'B9','O canal seleciona pelo diâmetro, formato e carga do poro, sem ligar o soluto','T1')
l([120],'B9','O transportador liga o soluto num sítio e muda de conformação para soltá-lo do outro lado; o canal não liga o soluto','T3')
l([123],'B9','A difusão simples cresce linearmente com a concentração; a facilitada satura num Vmax quando os transportadores estão ocupados','T6')
l([125,126,131],'B9','Transporte ativo vai contra o gradiente eletroquímico e é dirigido de três modos: bomba movida por ATP (primário), transportador acoplado (secundário) e bomba movida por luz','T4')
l([127],'B9','No transporte ativo primário o soluto liga a bomba, a hidrólise de ATP muda a conformação e o soluto é liberado contra o gradiente','T2')
l([128],'B9','Transportadores movem um soluto (uniporte), dois no mesmo sentido (simporte) ou em sentidos opostos (antiporte)','T4')
l([129,130,148],'B9','A Na+/K+-ATPase expulsa 3 Na+ e coloca 2 K+ por ATP, gerando o gradiente eletroquímico da célula','T5')
l([132,133],'B9','No transporte ativo secundário o carregador não usa ATP: a energia vem do gradiente de Na+ criado pela bomba Na+/K+','T1')
l([137,138],'B9','Endocitose: pinocitose (líquido em vesículas pequenas), fagocitose (partículas grandes por pseudópodos) e mediada por receptor (vesículas revestidas por clatrina)','T4')
l([139],'B9','Na fagocitose, pseudópodos englobam a partícula num fagossomo que se funde ao lisossomo (fagolisossomo) para digeri-la','T2')
l([140],'B9','Na endocitose mediada por receptor, o LDL liga seu receptor em fosseta revestida por clatrina; no endossomo o receptor recicla e o LDL vai ao lisossomo, liberando colesterol','T2')
l([142],'B9','Exocitose: a vesícula ancora na membrana e se funde, liberando o conteúdo; é constitutiva (contínua) ou regulada (depende de sinal)','T3')
l([144],'B9','Transcitose: a vesícula endocitada de um lado atravessa a célula e é exocitada do outro (ex.: endotélio)','T1')
l([150,151],'B10','O canal de Na+ dependente de voltagem passa de fechado a aberto e depois inativado, o que gera o potencial de ação e o impede de voltar para trás','T2')
l([152],'B10','Na sinapse química, canais iônicos controlados por neurotransmissor convertem o sinal químico em elétrico','T1')
sem={'1':'capa','2':'bibliografia','3':'sumário da aula','7':'repete o índice de funções (L5) acrescentando a compartimentalização (L8)','12':'repete o índice de funções; o gradiente iônico está em L13–L15','16':'repete o índice de funções; antígenos e receptores estão em L18–L22','17':'figura de célula repetindo a compartimentalização (L8)','23':'repete o índice de funções inteiro','24':'título da seção Composição','26':'quadro de revisão de monômeros (açúcares, ácidos graxos, aminoácidos), sem relação de membrana','30':'repete o mapa de composição (L27)','37':'repete as três classes de lipídeos (L33)','41':'repete as três classes de lipídeos (L33)','42':'repete o mapa de composição (L27)','73':'repete o mapa de composição (L27)','105':'título da seção Transporte','112':'repete o quadro de tipos de transporte (L109, L111)','121':'repete o quadro de tipos de transporte (L109)','124':'repete o quadro de tipos de transporte (L109)','135':'repete o quadro de tipos de transporte (L109)','136':'ícones de endocitose e exocitose que abrem a seção vesicular (L137, L142)','141':'repete o quadro do transporte vesicular (L137, L142)','143':'repete o quadro do transporte vesicular; a transcitose está em L144','146':'título da seção Propriedades elétricas'}
itens=[]
for n in range(1,153):
    if str(n) in sem: continue
    if n==145:
        itens.append(dict(id='L145',fonte='lamina',ref='145',bloco='B9',saber='Tráfego vesicular entre RE, Golgi, endossomos, lisossomo e membrana plasmática é imprescindível para vários processos',tipo='T2',fora='outra aula: o tráfego vesicular entre RE, Golgi e lisossomo é o tema de Compartimentos intracelulares II e III (aulas 16 e 18); aqui só a lâmina-resumo'))
        continue
    b,s,t=L[n]; itens.append(dict(id=f'L{n}',fonte='lamina',ref=str(n),bloco=b,saber=s,tipo=t,fora=''))
def it(i,f,ref,arq,b,s,t,fora=''): itens.append(dict(id=i,fonte=f,ref=ref,arquivo=arq,bloco=b,saber=s,tipo=t,fora=fora))
it('Q0005','prova','q-0005','banco','B8','Domínios transmembrana de proteínas da membrana plasmática são α-hélices, não folhas β; extrínsecas saem sem detergente; glicosilação só nas alças extracelulares; fixação depende do citoesqueleto','T1')
it('Q0006','prova','q-0006','banco','B9','Substância lipossolúvel (coeficiente de partição > 1) atravessa a bicamada por difusão simples, a favor do gradiente e sem proteína','T1')
it('Q0034','prova','q-0034','banco','B9','A permeabilidade por difusão simples é determinada pela lipossolubilidade (coeficiente de partição óleo-água)','T1')
it('F13-1','prova','P1 2024 Biocel Q1 (p29)','F13','B5','Insaturações e cadeias curtas aumentam a fluidez; cadeias longas e saturadas diminuem; o colesterol influencia a fluidez','T1')
it('F13-2','prova','P1 2024 Biocel Q2A (p30–31)','F13','B7','Verdadeiro/falso: transportador pode ser ativo ou passivo e canal é sempre passivo; integral × periférica; a bicamada é assimétrica (não simétrica); flip-flop depende de translocadoras; açúcares de superfície atuam em reconhecimento','T3')
it('F13-3','prova','P1 2024 Bioq Q1 (p1)','F13','B5','O colesterol aumenta o empacotamento e a rigidez da membrana','T1')
it('F13-4','prova','P1 2024 Bioq Q3 (p20)','F13','B9','O2 apolar atravessa a bicamada livremente; glicose e triacilgliceróis não; glicose precisa de transportador','T4')
it('F13-5','prova','P1 2024 Bioq Q4 (p20)','F13','B9','O transporte ativo secundário depende indiretamente de ATP porque usa o gradiente de Na+ gerado pela bomba Na+/K+','T1')
it('F13-6','prova','P1 2024 Bioq Q12 (p8) KAELTLRFYFDM','F13','B8','Predizer estrutura secundária (α-hélice ou folha β anfipática) a partir da sequência primária','T1',fora='outra aula: Bioquímica 08 Proteínas I (predição de estrutura secundária pela sequência primária); a hélice anfipática do poro está em L82')
it('F11-1','prova','P1 composta 2020 p5','F11','B8','Mesma questão do segmento KAELTLRFYFDM (α-hélice anfipática formando poro)','T1',fora='outra aula: Bioquímica 08 Proteínas I (predição de estrutura secundária pela sequência); a hélice anfipática de poro está em L82')
it('F10-1','prova','Caderno P1 Q12 (2026)','F10','B5','Bicamada com fosfolipídeos de cauda insaturada é mais fluida; o colesterol não se distribui igual em todas as membranas','T1')
it('F10-2','prova','Caderno P1 Q15','F10','B5','Ácidos graxos insaturados cis diminuem (não aumentam) o ponto de fusão das membranas','T1')
it('F10-3','prova','Caderno P1 Q26–27','F10','B8','Questões 26–27 do caderno: α-hélice transmembrana e difusão simples de lipossolúvel (mesmas do banco)','T1')
it('F14-1','prova','P1 composta Bioq Q5b–c (p2)','F14','B5','Membrana só de ácido palmítico (saturado) é mais rígida que a de palmítico + linoleico, cujas duplas cis atrapalham o empacotamento; o domínio transmembrana tem aminoácidos apolares em α-hélice','T1')
it('F14-2','prova','P1 composta Bioq Q3a (p3)','F14','B4','Micela tem uma camada com caudas para dentro; lipossomo tem bicamada fechada com núcleo aquoso; fosfolipídeo de duas caudas (DSPC) forma lipossomo','T3')
it('F14-3','prova','P1 composta Bioq Q4 (p8)','F14','B5','A membrana precisa ser fluida para suas proteínas funcionarem; bactérias no frio fazem mais ácidos graxos insaturados e no calor mais saturados','T1')
it('F15-1','prova','Respostas da P1 composta (p4–8, 17)','F15','B5','Gabarito: o empacotamento das caudas saturadas aumenta interações de van der Waals e a rigidez; DSPC prefere lipossomo; fluidez regulada pela temperatura','T1')
it('F12-1','prova','P1 composta 2021 resposta 2 (p16)','F12','B5','Modelo do mosaico fluido: fosfolipídeos e proteínas se movem no plano da bicamada','T5')
it('F4-1','resumo','Compilado UC01 2023 p4','F4','B4','Moléculas anfipáticas em água se organizam em micelas ou bicamadas','T3')
it('F8-1','resumo','Resumo veteranos P1 (aula 5, p8–11)','F8','B3','Esfingomielina: fosfolipídeo de esfingosina com fosfocolina, abundante na mielina; glicolipídeos derivam da esfingosina','T5')
it('F8-2','resumo','Resumo veteranos P1 (p11)','F8','B8','Segmentos transmembrana em α-hélice por pontes de H internas; só a ancoragem no citoesqueleto imobiliza a proteína; açúcares ficam no meio extracelular','T1')
it('F42-1','resumo','Resumo veteranos P2 p50','F42','B9','O LDL é endocitado por receptor em vesícula revestida, levando colesterol para dentro da célula','T2')
it('F60-1','apostila','Bibliografia Complementar I (gráfico)','F60','B5','Com colesterol a transição entre estado sólido e fluido com a temperatura fica gradual: o colesterol tampona a fluidez','T1')
it('LV1','livro','Alberts Fund. cap. 11 p. 367–368','F64','B4','Borda livre de bicamada é desfavorável: a bicamada se autossela e forma compartimentos fechados, base da célula','T1')
it('LV2','livro','Alberts Fund. cap. 11 p. 375','F64','B8','Detergente (uma cauda, forma de cone) forma micelas, rompe a bicamada e solubiliza proteínas integrais','T1')
it('LV3','livro','Alberts Fund. cap. 11 p. 369–370','F64','B5','Fluidez permite difusão de proteínas na sinalização, distribuição de lipídeos novos, fusão de membranas e partilha na divisão','T1')
it('LV4','livro','Alberts Fund. cap. 11 p. 377–379','F64','B8c','O córtex celular (rede de espectrina nas hemácias) sustenta a membrana e mantém a forma da célula','T1')
it('LV5','livro','Alberts Fund. cap. 11 p. 381','F64','B8b','Carboidratos de superfície absorvem água e lubrificam a célula; lectinas reconhecem oligossacarídeos específicos','T1')
it('LV6','livro','Alberts Fund. cap. 11 p. 372','F64','B8','Proteínas são ~50% da massa da membrana plasmática, mas há ~50 vezes mais moléculas de lipídeo que de proteína','T5')
d=dict(
 o_que_a_aula_ensina='A aula ensina como a membrana plasmática é construída e por que funciona: lipídeos anfipáticos formam espontaneamente uma bicamada fluida e assimétrica, cuja fluidez depende da composição (caudas, colesterol, temperatura); proteínas se associam a ela de modos diferentes e fazem as funções específicas; carboidratos na face externa formam o glicocálice; e, em panorama, como as substâncias atravessam a membrana.',
 onde_se_encaixa='Primeira aula de Biologia Celular da UC01: base para compartimentos intracelulares, citoesqueleto, sinalização e para a Fisiologia de membranas (transporte, potencial de repouso e de ação), que aprofunda o transporte e as propriedades elétricas.',
 o_que_lembrar='Por que a bicamada se forma e se fecha; o que aumenta ou diminui a fluidez e o papel tampão do colesterol; a assimetria (quem fica em cada face e por quê); integral × periférica, α-hélice × barril β, âncoras lipídicas e GPI; glicocálice e reconhecimento; o que atravessa a bicamada pura e os tipos de transporte.',
 clinica_e_tema=False, motivo_clinica='',
 blocos=[
  dict(id='B1',laminas=[4,23],papel='principio',titulo='Importância: delimitação, compartimentalização, gradiente iônico, ancoragem e sinalização'),
  dict(id='B1e',laminas=[19,22],papel='exemplo',titulo='Exemplos de receptor, sinalização e junções',ilustra='B1'),
  dict(id='B2',laminas=[24,30],papel='principio',titulo='Composição'),
  dict(id='B3',laminas=[31,44],papel='principio',titulo='Tipos de lipídeos anfipáticos'),
  dict(id='B4',laminas=[45,49],papel='principio',titulo='Formação espontânea da bicamada'),
  dict(id='B5',laminas=[50,58],papel='principio',titulo='Fluido bidimensional e fluidez'),
  dict(id='B6',laminas=[59,61],papel='principio',titulo='Domínios e balsas lipídicas'),
  dict(id='B7',laminas=[62,76],papel='principio',titulo='Assimetria da bicamada'),
  dict(id='B7e',laminas=[69,72],papel='exemplo',titulo='Exemplos: fosfoinositídeos na sinalização e fosfatidilserina na apoptose',ilustra='B7'),
  dict(id='B8',laminas=[77,92],papel='principio',titulo='Proteínas de membrana: modos de associação e estrutura'),
  dict(id='B8b',laminas=[93,96],papel='principio',titulo='Glicosilação e glicocálice'),
  dict(id='B8e',laminas=[92,98],papel='exemplo',titulo='Exemplos: cólera/GM1, ABO, selectinas',ilustra='B8b'),
  dict(id='B8c',laminas=[99,104],papel='principio',titulo='Mobilidade, domínios e função das proteínas'),
  dict(id='B9',laminas=[105,145],papel='principio',titulo='Transporte através de membranas (panorama)'),
  dict(id='B10',laminas=[146,152],papel='resumo',titulo='Propriedades elétricas (panorama, aprofundado na Fisiologia)')],
 itens=itens, laminas_sem_conteudo=sem)
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens))
