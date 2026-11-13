import json
L={}
def l(ns,b,s,t,fora=''):
    for n in ns: L[n]=(b,s,t,fora)
l([4,5,6,7,8],'B1','Três sinais extracelulares: mitógenos (divisão), fatores de crescimento (massa: mais síntese, menos degradação) e fatores de sobrevivência (suprimem a apoptose); PDGF faz mais de um','T3')
l([9],'B1','Neurônios precisam de fator de sobrevivência das células-alvo para evitar apoptose: a morte ajusta o número de neurônios ao de alvos','T6')
l([10],'B1','O sistema de controle do ciclo pode parar o ciclo em pontos de verificação (DNA danificado, meio desfavorável, cromossomo mal ligado)','T4')
l([11],'B1','Homeostase = equilíbrio entre divisão e morte celular; perda de células demais (AIDS, Alzheimer, Parkinson, infarto) ou acúmulo (câncer, lúpus, infecções virais) é doença','T3')
l([12],'B1','A morte celular esculpe órgãos no desenvolvimento, controla o número de células e elimina células anormais','T1')
l([14],'B2','Morte pode vir de lesão aguda ou de um programa de suicídio codificado (genes descobertos em C. elegans); antes dividida em necrose (passiva) e morte celular programada','T1')
l([15],'B2','RCD (morte celular regulada) segue a ativação de vias específicas por estresse ou por vias fisiológicas; PCD (programada) é o tipo de RCD em cenários fisiológicos; antes PCD era sinônimo de apoptose','T3')
l([16],'B2','Morte acidental (lesões químicas, físicas, mecânicas) é não programada; a regulada vem de estresse ou de estímulo específico do desenvolvimento e da homeostase','T3')
l([17],'B2','A morte regulada elimina células mutantes (ex.: mutações de p53 deixam a célula escapar e proliferar)','T1')
l([18],'B2e','Apoptose esculpe os dedos nas patas de um camundongo em desenvolvimento (PCD)','T6')
l([19,20],'B2e','Exemplos de morte programada no desenvolvimento e no adulto (tubo neural, neurônios, dedos, intestino, mitocôndria)','T6')
l([21],'B2','Apoptose é um tipo de morte celular regulada (roda de modalidades de RCD)','T1')
l([22],'B3','Necrose: independente de expressão gênica e de ATP; apoptose: dependente de ATP e de fatores citoplasmáticos já existentes','T3')
l([23],'B3','Necrose extravasa conteúdo para o meio extracelular; apoptose não (exceto a tardia, sem fagocitose)','T3')
l([24],'B4','Corantes de DNA: Hoechst entra em todas as células; iodeto de propídio só em célula com membrana rompida (morta)','T3')
l([25,26],'B4','Hoechst mostra a cromatina condensada e fragmentada da apoptose','T6')
l([27],'B4','Hoechst + iodeto de propídio distinguem apoptose inicial (PI negativo) de tardia (PI positivo)','T6')
l([28,63,72,83],'B2','Tipos de morte celular programada: tipo 1 apoptose, tipo 2 autofagia, tipo 3 morte não lisossomal (necrose regulada)','T4')
l([29],'B5','Apoptose é o suicídio programado mais comum e mais estudado','T1')
l([30,31],'B5','Apoptose: célula encolhe e condensa, citoesqueleto colapsa, envelope nuclear se desfaz, cromatina condensa e fragmenta (endonucleases cortam o DNA em escada)','T4')
l([32],'B5','A célula apoptótica se fragmenta em corpos apoptóticos','T6')
l([33],'B5','A célula apoptótica é fagocitada antes de extravasar (in vivo)','T1')
l([34],'B5','Na apoptose a fosfatidilserina vai para a face externa: flipase inativada e scramblase ativada','T2')
l([35,36],'B5','Fagocitose rápida dos corpos apoptóticos (morte elegante) inibe citocinas pró-inflamatórias e evita inflamação','T1')
l([37],'B4','Anexina V liga fosfatidilserina exposta: anexina−/PI− viva, anexina+/PI− apoptótica inicial, anexina−/PI+ necrótica, anexina+/PI+ apoptótica tardia','T4')
l([38],'B5','Apoptose mata de forma rápida e limpa (ME: necrose explode, apoptose condensa)','T6')
l([39,40,41,88],'B6','Apoptose é mediada por cascata proteolítica de caspases: pró-caspases inativas ativadas por clivagem; caspases ativadoras clivam executoras; em certo ponto é irreversível; caspases clivam laminas','T2')
l([42],'B6','Caspases iniciadoras (2, 8, 9, 10) e executoras (3, 6, 7); executoras clivam DNAses, citoesqueleto e organelas','T3')
l([43],'B6','Duas vias da apoptose (extrínseca e intrínseca); outras caspases atuam em inflamação','T3')
l([44],'B7','Via extrínseca: ligante de Fas (linfócito matador) liga o receptor de morte; o domínio de morte recruta FADD e pró-caspase 8 no DISC (complexo de sinalização indutor da morte)','T2')
l([45,60],'B7','Inibição da via extrínseca: receptores armadilha e FLIP (parecido com pró-caspase, sem domínio proteolítico)','T1')
l([46],'B8','Via intrínseca depende da mitocôndria: citocromo c liberado liga Apaf1 (pelo domínio CARD) e forma o apoptossomo, que ativa a caspase 9','T2')
l([47],'B8','A via intrínseca é ativada por sinais internos (quebra de DNA, falta de oxigênio ou nutrientes)','T1')
l([48],'B9','Família Bcl2 (B-cell lymphoma 2), conservada, com domínios BH: antiapoptóticas (Bcl-2, Bcl-xL), pró-apoptóticas BH123 (Bax, Bak) e BH3-only','T4')
l([49,50],'B9','Bax e Bak ativas se agregam na membrana externa da mitocôndria e liberam citocromo c; Bax vem do citosol após o estímulo; também agem na membrana nuclear e no RE (cálcio)','T2')
l([51],'B9','Na via intrínseca inativa a Bcl2 antiapoptótica segura as BH123; o estímulo ativa BH3-only, que inibem a Bcl2 e liberam Bax/Bak','T2')
l([52,53,54],'B10','Interação entre as vias: a caspase 8 da via extrínseca cliva Bid em tBid, que ativa a via intrínseca na mitocôndria','T2')
l([55],'B11','Fatores de sobrevivência das células-alvo mantêm os neurônios vivos (morte combina número de neurônios e alvos)','T6')
l([56,62],'B11','Fatores de sobrevivência inibem a apoptose: aumentam Bcl2, inativam BH3-only (Bad, via Akt) ou inativam anti-IAPs','T4')
l([57],'B11','IAPs (proteínas inibidoras da apoptose) bloqueiam caspases; anti-IAPs (Smac/Diablo, Omi) saem da mitocôndria e as neutralizam','T2')
l([58],'B11','Bcl2, IAPs e anti-IAPs juntos determinam a sensibilidade à apoptose (IAPs dominam em moscas, Bcl2 em mamíferos)','T1')
l([59],'B11','A razão Bax/Bcl-2 (pró/anti) indica a tendência à apoptose','T5')
l([61],'B12','p53 para o ciclo após dano ao DNA e, se irreparável, leva à apoptose; p53 mutado em metade dos cânceres','T2')
l([64],'B13','Autofagia: processo regulado de renovação do conteúdo celular por degradação lisossômica dos próprios componentes (autofagossomo)','T2')
l([65],'B13','Genes Atg controlam a autofagia; Atg8 = LC3, marcador do autofagossomo','T5')
l([66,70],'B13','Autofagia funciona como sobrevivência em células famintas, mas também é vista em células morrendo','T1')
l([67],'B13','Vacúolos autofágicos vistos à microscopia eletrônica (autofagossomo e autolisossomo)','T6')
l([68],'B13','Tabela de estudos sobre o papel dos genes Atg na morte','T1',fora='não dado na aula: tabela de artigos (modelos, genes e referências), sem conteúdo a lembrar além de L69')
l([69],'B13','Estresse (falta de fator de crescimento ou nutriente) dispara autofagia citoprotetora e reversível; passado o ponto sem retorno, apoptose ou morte tipo 2','T2')
l([71],'B13','Autose: morte dependente de autofagia que depende da Na+/K+-ATPase','T1')
l([73,76],'B14','Necrose, antes vista como passiva, hoje é postulada também como regulada (necroptose); os papéis de autofagia e necrose ainda são estudados','T1')
l([74],'B14','Necrose: a célula incha, a membrana colapsa e ela é lisada, liberando fluido; apoptose e necrose podem ocorrer na mesma célula','T3')
l([75],'B14','Necroptose: RIP1 e RIP3 formam o necrossomo e ativam MLKL, que permeabiliza a membrana','T2')
l([77],'B14','Necroptose geralmente ocorre na ausência de caspase 8','T1')
l([78],'B14','Necrose elimina células infectadas de barreiras (mucosa intestinal) e induz inflamação local, em vez da apoptose altruística','T1')
l([79],'B14','Vários patógenos expressam inibidores de caspases; a necrose regulada é a armadilha que promove inflamação','T1')
l([80],'B14','Necrose patológica: citocinas, NO e ROS; isquemia (falta de oxigênio, glicose e fatores tróficos) em células não proliferativas (neurônios, cardiomiócitos)','T7')
l([81],'B14','Processos fisiológicos dependem de necrose: renovação do intestino, maturação folicular, morte de linfócitos T','T1')
l([82],'B14','Vias da necrose: excitotoxinas, citocinas, isquemia e estresse oxidativo levam a perda de ATP, ROS, cálcio e proteases até a permeabilização da membrana','T2')
l([84],'B15','Diante de estresse a célula pode proliferar, diferenciar-se, entrar em senescência ou morrer (morte mitótica, apoptose, necrose)','T1')
l([85],'B15','Outras formas: piroptose (caspase 1, inflamação), ferroptose (ferro e ROS) e eferocitose (sinais para fagocitose)','T4')
l([86],'B15','Glossário de modalidades de morte (NCCD 2018): senescência não é forma de RCD; anoikis é apoptose por perda de ancoragem','T1')
l([87],'B15','Esquema de RCD: perturbação homeostática leve × grave, ponto sem retorno, alvo farmacológico','T1',fora='não dado na aula: esquema de modulação farmacológica (NCCD), sem item a lembrar além de L86')
l([90],'B1','Conceitos essenciais: número de células por programas intracelulares e sinais extracelulares; apoptose por caspases; sinal contínuo para sobreviver; proteínas inibidoras de crescimento; câncer desobedece os controles','T1')
sem={'1':'capa','2':'título','3':'bibliografia','13':'citação (título de artigo)','89':'ilustração final (Dona Morte)'}
itens=[]
for n in range(1,91):
    if str(n) in sem: continue
    b,s,t,fora=L[n]; itens.append(dict(id=f'L{n}',fonte='lamina',ref=str(n),bloco=b,saber=s,tipo=t,fora=fora))
def it(i,f,ref,arq,b,s,t,fora=''): itens.append(dict(id=i,fonte=f,ref=ref,arquivo=arq,bloco=b,saber=s,tipo=t,fora=fora))
it('Q0296','prova','q-0296','banco','B4','Doxorrubicina (dano ao DNA) aumenta o pico sub-G1 na citometria = células apoptóticas com DNA fragmentado','T6')
it('Q0300','prova','q-0300','banco','B9e','Venetoclax inibe BCL-2 e libera apoptose mitocondrial independente de p53; útil em leucemia com p53 mutada','T7')
it('F57-1','prova','P3 Biocel (pág. 2)','F57','B4','Questão do pico sub-G1 após doxorrubicina (= q-0296)','T6')
it('F62-1','exercicio','Questões V/F (pág. 147)','F62','B6','Verdadeiro: a apoptose é mediada por proteases intracelulares especiais, uma das quais cliva laminas nucleares','T1')
it('F62-2','exercicio','Questões V/F (pág. 147)','F62','B11','Verdadeiro: neurônios em desenvolvimento competem por quantidades limitadas de fatores de sobrevivência','T1')
it('F62-3','apostila','Conceitos essenciais 17 (pág. 146) e lâmina 90','F62','B1','Proteínas extracelulares inibidoras também controlam o tamanho da célula e do tecido, opostas aos sinais de crescimento, divisão e sobrevivência','T1')
it('F1-1','apostila','Apostila §1.1','F1','B1','Sem fator de sobrevivência a célula animal morre por padrão, mesmo com nutrientes: controle de qualidade contra células fora do lugar','T1')
it('F1-2','apostila','Apostila §1.2','F1','B3','Necrose libera DAMPs (HMGB1, ATP, DNA mitocondrial) que ativam macrófagos e causam inflamação; apoptose silencia o tecido','T3')
it('F1-3','apostila','Apostila §1.3','F1','B3','A necrose por isquemia vem da falta de ATP: bombas param, sódio e água entram, a célula incha; apoptose precisa de ATP','T2')
it('F1-4','apostila','Apostila §2.1','F1','B4','Flipase precisa de ATP, então célula necrótica também expõe fosfatidilserina; o iodeto de propídio separa as duas','T1')
it('F1-5','apostila','Apostila §2.3','F1','B7','Linfócitos T citotóxicos e NK usam FasL contra células infectadas ou transformadas; tumores escapam com receptores armadilha','T1')
it('F1-6','apostila','Apostila §2.4','F1','B8','Citocromo c é carregador de elétrons da cadeia respiratória dentro da mitocôndria e sinal de morte no citosol','T3')
it('F1-7','apostila','Apostila §2.5','F1','B9e','Linfoma folicular B: translocação t(14;18) superexpressa Bcl-2; venetoclax ocupa a Bcl-2 e reabilita a apoptose','T7')
it('F1-8','apostila','Apostila §2.5','F1','B10','Hepatócitos dependem da amplificação mitocondrial (tBid) para a via extrínseca matar; linfócitos não','T1',fora='não dado na aula: tipos celulares I e II não estão nas lâminas; o tBid está em L53')
it('F1-9','apostila','Apostila §3.1','F1','B13','Autofagia: fagóforo envolve organela, fecha em autofagossomo de membrana dupla, funde com lisossomo; mTOR inibido em jejum libera a autofagia','T2')
it('F1-10','apostila','Apostila §3.2','F1','B14','Vírus (citomegalovírus) bloqueiam a caspase 8; a célula responde com necroptose','T7')
it('F1-11','apostila','Apostila §3.3','F1','B15','Piroptose: inflamassoma ativa caspase 1, que amadurece IL-1β e cliva gasdermina D, que abre poros','T2')
it('F1-12','apostila','Apostila §3.4','F1','B15','Ferroptose: ferro livre causa peroxidação lipídica quando a GPX4 falha','T1')
it('F44-1','resumo','Resumo manuscrito P2 p54–55','F44','B6','Caspases são proteases cisteína-aspartato sintetizadas como pró-caspases; ativam DNAses e clivam laminas','T1')
it('F56-1','resumo','Resumo veteranos P3 p33–34','F56','B2','Três tipos de morte: programada (sem dano às vizinhas), autofagia (reciclagem) e necrose (acidental, afeta vizinhas)','T3')
it('LV1','livro','Alberts Fund. cap. 18','F65','B5','No desenvolvimento do sistema nervoso mais da metade dos neurônios morre logo após se formar; a apoptose mantém o fígado em tamanho constante','T1')
it('LV2','livro','Alberts Fund. cap. 18','F65','B6','A cascata de caspases é tudo-ou-nada e irreversível: uma caspase ativa cliva várias pró-caspases','T2')
it('LV3','livro','Alberts Fund. cap. 18','F65','B9','O equilíbrio entre membros pró e antiapoptóticos da família Bcl2 decide se a célula vive; Bad se liga à Bcl2 e a bloqueia','T1')
d=dict(
 o_que_a_aula_ensina='Morte celular regulada: sinais de sobrevivência e homeostase, morte acidental × regulada × programada, necrose × apoptose (ATP, extravasamento, inflamação), detecção (Hoechst, iodeto de propídio, anexina V), morfologia da apoptose e fosfatidilserina, cascata de caspases, vias extrínseca (Fas, FADD, DISC, FLIP) e intrínseca (citocromo c, Apaf1, apoptossomo, caspase 9), família Bcl2, tBid, IAPs e anti-IAPs, autofagia (Atg, LC3, autose), necrose regulada (necroptose RIP1/RIP3/MLKL) e outras formas (piroptose, ferroptose).',
 onde_se_encaixa='Fecha a Biologia Celular da P3, depois da Divisão celular (40), cujos sinais extracelulares e checkpoints a aula retoma.',
 o_que_lembrar='Morte por padrão sem sobrevivência; RCD × PCD; necrose sem ATP, incha e inflama; apoptose encolhe, fosfatidilserina, fagocitose sem inflamação; anexina V e PI; caspases iniciadoras e executoras; Fas-FADD-caspase 8; citocromo c-Apaf1-caspase 9; Bax/Bak × Bcl-2 e BH3-only; tBid; IAPs e Smac; LC3; necroptose sem caspase 8; piroptose caspase 1.',
 clinica_e_tema=False, motivo_clinica='',
 blocos=[dict(id='B1',laminas=[4,12],papel='principio',titulo='Sinais de sobrevivência e homeostase'),
  dict(id='B2',laminas=[14,28],papel='principio',titulo='Tipos de morte celular'),
  dict(id='B2e',laminas=[18,20],papel='exemplo',titulo='Exemplos de morte programada',ilustra='B2'),
  dict(id='B3',laminas=[22,23],papel='principio',titulo='Necrose × apoptose'),
  dict(id='B4',laminas=[24,37],papel='principio',titulo='Como detectar a morte'),
  dict(id='B5',laminas=[29,38],papel='principio',titulo='Morfologia da apoptose'),
  dict(id='B6',laminas=[39,43],papel='principio',titulo='Cascata de caspases'),
  dict(id='B7',laminas=[44,45],papel='principio',titulo='Via extrínseca'),
  dict(id='B8',laminas=[46,47],papel='principio',titulo='Via intrínseca'),
  dict(id='B9',laminas=[48,51],papel='principio',titulo='Família Bcl2'),
  dict(id='B9e',laminas=[48,51],papel='exemplo',titulo='Exemplo: Bcl-2 no linfoma e venetoclax',ilustra='B9'),
  dict(id='B10',laminas=[52,54],papel='principio',titulo='Interação entre as vias'),
  dict(id='B11',laminas=[55,62],papel='principio',titulo='Reguladores: sobrevivência, IAPs'),
  dict(id='B12',laminas=[61,61],papel='principio',titulo='p53 e apoptose'),
  dict(id='B13',laminas=[63,71],papel='principio',titulo='Autofagia'),
  dict(id='B14',laminas=[72,82],papel='principio',titulo='Necrose regulada'),
  dict(id='B15',laminas=[83,87],papel='principio',titulo='Outras formas de morte')],
 itens=itens, laminas_sem_conteudo=sem)
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens), sum(1 for i in itens if i['fora']))
