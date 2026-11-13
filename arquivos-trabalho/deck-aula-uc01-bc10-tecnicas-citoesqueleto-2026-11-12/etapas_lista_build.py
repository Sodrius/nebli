import json
L={}
def l(ns,b,s,t):
    for n in ns: L[n]=(b,s,t)
# Técnicas
l([2],'B1','Há microscopias para amostra viva (luz, contraste de fase, polarizada, fluorescência, interferência, confocal) e as eletrônicas, que exigem amostra fixada (no vácuo)','T3')
l([3,4],'B1','O microscópio de luz (desde Leeuwenhoek, séc. XVII) usa luz visível e, em corte fixado, depende de coloração para dar contraste','T5')
l([5,6],'B1','Microscopia eletrônica de transmissão: elétrons atravessam um corte muito fino e formam a imagem do interior da célula numa tela','T3')
l([7],'B1','Microscopia eletrônica de varredura: elétrons varrem a superfície (coberta de metal) e geram imagem tridimensional da superfície','T3')
l([8],'B1','A microscopia eletrônica depende muito de fixação e de produção de contraste; criofratura parte a bicamada e mostra o interior da membrana','T5')
l([10],'B1','Microscopia confocal: laser focado num ponto e um orifício (pinhole) no detector deixam passar só a luz do plano de foco, gerando secção óptica nítida e reconstrução 3D','T1')
l([11],'B2','Sondas/traçadores usam a afinidade natural de uma molécula (anticorpo, toxina, lectina) marcada com algo fluorescente, colorido, radioativo ou eletrondenso para localizar o alvo','T1')
l([12],'B2','Microscópio de fluorescência: um filtro passa só a luz que excita o fluoróforo e outro só a luz emitida, de comprimento de onda maior','T1')
l([13],'B2e','Faloidina, toxina (heptapeptídeo) de Amanita phalloides, liga filamentos de actina e impede sua despolimerização; marcada com fluoróforo, cora a actina','T5')
l([14],'B2','Fluoróforos (rodaminas, Texas Red) perdem sinal por fotodegradação e quenching; usam-se agentes anti-fading','T5')
l([15],'B2e','GFP, proteína fluorescente da água-viva Aequorea victoria (238 aminoácidos, 27 kDa, cilindro com cromóforo interno), é gene repórter: fundida a uma proteína, mostra onde ela está na célula viva','T5')
l([16,17],'B2e','Versões modificadas da GFP (de 1995 em diante) dão outras cores, usadas em células e organismos transgênicos','T5')
l([18],'B2e','Imunofluorescência: anticorpo fluorescente revela a rede do citoesqueleto (exemplo)','T5')
l([19],'B2e','Na microscopia eletrônica, anticorpo marcado com partícula eletrondensa (ouro) aparece como pontos pretos que localizam a proteína','T5')
# Citoesqueleto geral
l([22],'B3','Funções do citoesqueleto: sustentação mecânica, movimentos, migração, divisão celular e posicionamento de organelas; é estrutura dinâmica','T4')
l([23],'B3','Três sistemas e diâmetros: filamento de actina 7 nm, filamento intermediário 10 nm, microtúbulo 25 nm','T4')
l([24],'B3','No epitélio: actina nas microvilosidades e na rede terminal (junção aderente), filamentos intermediários ligados a desmossomos e hemidesmossomos, microtúbulos no eixo da célula','T6')
# FI
l([25],'B4','Filamentos intermediários: 10 nm, dão resistência a estresse mecânico; resistentes a sal e detergente não iônico; formam rede ligada às junções; modulados por modificação química (fosforilação)','T1')
l([26],'B4','Montagem do filamento intermediário: monômero com α-hélice central → dímero em espiral (coiled-coil) → tetrâmero antiparalelo escalonado → 8 tetrâmeros torcidos em cabo; por ser antiparalelo, não tem polaridade','T2')
l([27],'B4','Sem filamentos intermediários, as células se rompem quando o epitélio é estirado: eles dão resistência mecânica','T1')
l([28],'B4','Tipos de filamento intermediário: laminas (todos os núcleos), vimentina (mesenquimais), desmina (músculo), GFAP (astrócitos e Schwann), periferina, queratinas I e II (epitélio), neurofilamentos (neurônios)','T4')
l([29],'B4e','Epidermólise bolhosa simples: queratina mutada deixa a camada basal frágil, e a pele forma bolhas ao menor atrito','T7')
l([30],'B4','Plectina (500 kDa) liga a trama de filamentos intermediários aos microtúbulos, à actina e às junções; sua mutação causa epidermólise com distrofia muscular e neurodegeneração','T1')
# MT
l([32],'B5','Microtúbulos: tubos ocos, relativamente rígidos, nascem do centrossomo, são dinâmicos, servem de via de transporte e ancoram organelas (rede na interfase, fuso na divisão, cílio)','T4')
l([33],'B5','Microtúbulo: 13 protofilamentos de heterodímeros α/β-tubulina na mesma orientação, o que dá polaridade (β na extremidade +, α na −)','T5')
l([34],'B5','A extremidade + cresce mais rápido; subunidades unidas por ligações não covalentes; o crescimento parte de um anel de tubulina preexistente','T1')
l([35,36],'B5','O anel de γ-tubulina (γ-TuRC) do centrossomo nucleia os microtúbulos: a extremidade − fica presa nele e a + cresce para a periferia','T2')
l([37,38],'B5','O centrossomo tem um par de centríolos (perpendiculares) numa matriz que nucleia os microtúbulos','T5')
l([39,40],'B5','Instabilidade dinâmica: tubulina-GTP entra mais rápido do que hidrolisa e forma a capa de GTP; se a hidrólise alcança a ponta, a tubulina-GDP despolimeriza (catástrofe); o microtúbulo cresce e encolhe o tempo todo','T1')
# Motoras e organização
l([41],'B6','A célula estabiliza seletivamente microtúbulos (proteína de capeamento na +) e usa motoras para se polarizar; no neurônio, transporte axonal anterógrado (+) e retrógrado (−)','T1')
l([42],'B6','Proteínas motoras: cabeças globulares com atividade ATPase que andam no trilho consumindo ATP e cauda que leva a carga; cinesina vai para a +, dineína para a −','T3')
l([43],'B6','Posicionamento de organelas: RE + cinesinas = rede estendida paralela aos microtúbulos até a periferia; Golgi + dineínas = posição central, perto do centrossomo','T1')
l([44,45],'B6','Na anáfase A, a despolimerização dos microtúbulos no cinetocoro puxa os cromossomos para os polos; na anáfase B, os microtúbulos interpolares deslizam e os polos se afastam','T2')
# Cílios
l([46,51],'B7','Cílios e flagelos têm axonema de microtúbulos estabilizados; batem com golpe de potência e de recuperação','T2')
l([47,48,49],'B7','Axonema 9+2: 9 duplas periféricas (microtúbulos A e B) com braços de dineína, nexina e raios radiais, em volta de um par central','T5')
l([50],'B7','A dineína ciliar faz duplas vizinhas deslizarem; ligadas pela nexina, elas não deslizam livres, e o deslizamento vira curvatura','T1')
l([52],'B7','Corpo basal (9 trincas, A-B-C, como o centríolo) é o centro organizador de cada cílio ou flagelo','T5')
# Actina
l([53],'B8','Filamentos de actina: polarizados e dinâmicos; fazem migração, fagocitose, transporte, divisão celular (anel contrátil) e contração muscular','T4')
l([54],'B8','Actina: monômero globular com ATP; filamento helicoidal de 7 nm, fino e flexível, com extremidades + e −; forma feixes e trama 3D','T5')
l([55],'B8','Actina-ATP entra no filamento e hidrolisa para actina-ADP, que se solta mais fácil; actina é ~5% da proteína de uma célula comum e ~20% da muscular','T1')
l([56],'B8','Microvilosidade: feixe paralelo de actina unido por vilina e fimbrina, preso à membrana por miosina I com calmodulina e ancorado na rede terminal','T6')
l([57,58],'B8','Na célula que migra, a actina forma córtex (rede), lamelipódio (rede ramificada em 70°) e filopódio (feixes paralelos)','T3')
l([59,61],'B8','Migração em três etapas: protrusão (actina polimeriza na + e empurra o lamelipódio), adesão (contatos focais com integrinas) e tração (miosina II contrai o córtex e puxa a parte de trás)','T2')
l([60],'B8','A polimerização de filamentos novos na borda anterior empurra a membrana para a frente','T1')
# Miosina e contração
l([62],'B9','Miosina II: com as cadeias leves fosforiladas (ativa), se associa espontaneamente, por ligações não covalentes, em filamento bipolar de 15–20 moléculas','T2')
l([63,64,65],'B9','Fibra muscular: miofibrilas em sarcômeros (disco Z a disco Z); banda A = miosina, banda I = só actina, zona H e linha M no centro','T6')
l([66],'B9','Na contração, os filamentos de actina deslizam sobre a miosina para o centro: o sarcômero encurta, os filamentos não','T1')
# Drogas
l([67],'B10','Taxol (paclitaxel) estabiliza os microtúbulos, trava o fuso e bloqueia a divisão: usado contra câncer','T1')
l([68],'B10','Colchicina (do Colchicum) impede a polimerização dos microtúbulos; faloidina estabiliza a actina','T3')
l([69],'B8','Treadmilling: o filamento ganha subunidades na + e perde na − na mesma velocidade, mantendo o comprimento','T1')
sem={'1':'capa da aula','9':'indicação do Atlas Interativo (ATIN), sem conteúdo','20':'título da seção Citoesqueleto','21':'quadro de vídeo de célula migrando entre hemácias; a migração está em L57–L61','31':'imagem de imunofluorescência da rede de filamentos; conteúdo em L25','70':'ilustrações de David Goodsell do citoplasma, sem conteúdo novo','71':'indicação do ATIN','72':'encerramento (atividade)'}
itens=[]
for n in range(1,73):
    if str(n) in sem: continue
    b,s,t=L[n]; itens.append(dict(id=f'L{n}',fonte='lamina',ref=str(n),bloco=b,saber=s,tipo=t,fora=''))
def it(i,f,ref,arq,b,s,t,fora=''): itens.append(dict(id=i,fonte=f,ref=ref,arquivo=arq,bloco=b,saber=s,tipo=t,fora=fora))
it('Q0332','prova','q-0332','banco','B7','Cílios e flagelos: axonema de microtúbulos estabilizados curvado por dineína (não actina/miosina); quem aumenta a superfície de absorção é a microvilosidade','T3')
it('F13-1','prova','P1 2024 Biocel Q5 (p36)','F13','B7','Mesma questão de cílios e flagelos: gabarito = axonema de microtúbulos + dineínas; corpo basal ancora o cílio','T3')
it('F13-2','prova','P1 2024 Biocel Q6 afirmativa 1 (p38)','F13','B9','Falso: o anel contrátil da citocinese é de actina e miosina II, não dineína','T1')
it('F13-3','prova','P1 2024 Biocel Q6 afirmativa 2','F13','B5','Verdadeiro: instabilidade dinâmica vem da capa de GTP e da hidrólise que a segue','T1')
it('F13-4','prova','P1 2024 Biocel Q6 afirmativa 3','F13','B8','Falso: a actina usa ATP (não GTP) na polimerização','T3')
it('F13-5','prova','P1 2024 Biocel Q6 afirmativa 4','F13','B6','Falso: dineína leva carga para a extremidade −, não +','T3')
it('F13-6','prova','P1 2024 Biocel Q6 afirmativa 5','F13','B6','Verdadeiro: drogas que desestabilizam microtúbulos desorganizam a célula porque organelas se prendem a eles por cinesinas e dineínas','T1')
it('F13-7','prova','P1 2024 Biocel Q6 afirmativa 6','F13','B9','Verdadeiro: actina e miosina formam arranjos contráteis (migração, contração muscular)','T1')
it('F13-8','prova','P1 2024 Biocel Q6 afirmativa 7','F13','B4','Falso: filamentos intermediários não são estáticos; também são remodelados (fosforilação, laminas na mitose)','T1')
it('F13-9','prova','P1 2024 Biocel Q6 afirmativa 8','F13','B6','Falso: cada motora é específica do seu trilho (miosina–actina; cinesina e dineína–microtúbulo); não há motora em filamento intermediário','T3')
it('F13-10','prova','P1 2024 Biocel Q6 afirmativa 9','F13','B4','Falso: proteínas adaptadoras como a plectina conectam filamentos de tipos diferentes numa trama 3D','T1')
it('F13-11','prova','P1 2024 Biocel Q6 afirmativa 10','F13','B5','Os monômeros dos três filamentos se unem por ligações não covalentes','T5')
it('F12-1','prova','P1 composta 2021 respostas 26–34 (p13–15)','F12','B6','Mesma Q6 de 2021 com o gabarito: só instabilidade dinâmica, ancoragem de organelas e actina contrátil são verdadeiras','T1')
it('F9-1','prova','P1 2021 resposta 26 (p2)','F9','B9','Mesma afirmativa da citocinese (anel actina + miosina II)','T1')
it('F58-1','prova','Caderno P3 Q18','F58','B9','A citocinese usa anel contrátil de actina e miosina II (afirmativa com dineína é falsa)','T1')
it('F10-1','prova','Caderno P1 Q28','F10','B7','Mesma questão de cílios e flagelos (banco q-0332)','T3')
it('F8-1','resumo','Resumo veteranos P1 p38–39','F8','B4','Lâmina nuclear de filamentos intermediários (laminas) se desfaz e se refaz na divisão; queratina interage com desmossomo','T1')
it('F8-2','resumo','Resumo veteranos P1 p40–41','F8','B5','Nucleação no centrossomo é necessária porque a concentração de tubulina livre é baixa para iniciar sozinha','T1')
it('F8-3','resumo','Resumo veteranos P1 p41','F8','B10','Colchicina impede a adição de tubulina e o microtúbulo some; taxol bloqueia o encurtamento: ambos impedem a divisão','T3')
it('F8-4','resumo','Resumo veteranos P1 p44','F8','B8','Timosina e profilina seguram monômeros de actina; forminas e Arp nucleiam','T1',fora='não dado na aula: timosina, profilina e forminas não aparecem nas lâminas; o Arp2/3 (rede em 70°) está em L58')
it('F8-5','resumo','Resumo veteranos P1 p42–43','F8','B6','Movimento saltatório de organelas e cílios varrendo o muco respiratório','T5',fora='não dado na aula: movimento saltatório e o exemplo do trato respiratório não aparecem nas lâminas')
it('F8-6','resumo','Resumo veteranos P1 p46–47','F8','B9','Família Rho controla a actina; Ca2+ dispara a contração muscular via retículo sarcoplasmático','T1',fora='não dado na aula: Rho e o controle da contração pelo Ca2+ não estão nas lâminas')
it('F8-7','resumo','Resumo veteranos P1 p45–46','F8','B9','Miosina I (uma cabeça, transporte em membrana) × miosina II (dímero, filamento bipolar, contração)','T3')
it('F1-1','apostila','Apostila Etapa 1 §1.1 e Etapa 3 Q1 (p3–4)','F1','B4','Filamento intermediário não tem polaridade (tetrâmero antiparalelo), por isso nenhuma motora anda sobre ele; não usa ATP/GTP para montar','T1')
it('F1-2','apostila','Apostila Etapa 1 §2.2 (p9–10)','F1','B5','Catástrofe (perda da capa de GTP → despolimerização rápida) e resgate (nova tubulina-GTP refaz a capa); o fuso precisa disso para capturar cinetocoros','T1')
it('F1-3','apostila','Apostila Etapa 1 §3.1 (p14–15)','F1','B8','G-actina (monômero) × F-actina (filamento); a actina-ATP recém-entrada forma uma capa na +','T3')
it('F1-4','apostila','Apostila Etapa 1 §3.2 (p15–16)','F1','B8','Arp2/3 nucleia ramos a 70° (lamelipódio) e forminas fazem feixes paralelos (filopódio); fagocitose usa polimerização de actina em taça','T3')
it('F1-5','apostila','Apostila Etapa 1 §3.3 (p17)','F1','B9','Ciclo da miosina II: ATP solta a cabeça, hidrólise arma a cabeça, ligação com saída de Pi dá o golpe de força, ADP sai','T2')
it('F1-6','apostila','Apostila Etapa 1 §3.3 (p18)','F1','B9','Só a miosina II (filamento bipolar) contrai o anel da citocinese; miosina I não','T3')
it('F1-7','apostila','Apostila Etapa 1 §1.2 (p6)','F1','B4','Neurofilamentos determinam o calibre do axônio; desmina ancora sarcômeros','T5')
it('F1-8','apostila','Apostila Etapa 1 §1.2–1.3 e Etapa 2 Q16, Q26–30','F1','B4','Laminopatias/progéria, discinesia ciliar primária, colchicina na gota, taxol no câncer de mama, queratinas 5/14','T7',fora='não dado na aula: doenças e indicações clínicas da apostila (progéria, discinesia ciliar, gota) não estão nas lâminas; a lâmina nuclear é da aula 38 Núcleo interfásico')
it('LV1','livro','Alberts Fund. cap. 1 Painel 1-1 (p. 29–31)','F63','B1','Resolução: microscópio óptico ~0,2 µm (limite do comprimento de onda da luz); eletrônico de transmissão ~2 nm; varredura 3–20 nm','T5')
it('LV2','livro','Alberts Fund. cap. 17 Questões 17-12/17-13','F63','B6','Vesícula grande difundiria lentíssimo num axônio longo: o transporte por motoras é que torna o tráfego possível','T1')
it('LV3','livro','Alberts Fund. cap. 17 Questão 17-11B','F63','B9','Sem actina a célula forma fuso e separa cromossomos, mas não faz citocinese','T1')
it('LV4','livro','Alberts Fund. cap. 17 Questão 17-17','F63','B10','Taxol e colchicina têm ações opostas, mas ambos matam células em divisão porque o fuso depende da dinâmica (montar e desmontar)','T1')
it('LV5','livro','Alberts Fund. cap. 17 Questão 17-23 e Conceitos essenciais','F63','B9','Na contração do músculo esquelético o sarcômero encurta e os discos Z se aproximam; actina e miosina não encurtam','T1')
it('LV6','livro','Alberts Fund. cap. 17 Questão 17-21','F63','B8','Citocalasina para a locomoção; colchicina tira a direção; antivimentina não muda nada','T1',fora='não dado na aula: citocalasina e o experimento de locomoção de fibroblastos não estão nas lâminas')
d=dict(
 o_que_a_aula_ensina='A aula tem duas partes. Primeiro, as ferramentas da biologia celular: tipos de microscopia (luz, eletrônica de transmissão e varredura, confocal, fluorescência) e as sondas que localizam moléculas (anticorpos, toxinas como a faloidina, lectinas, GFP). Depois, o citoesqueleto: filamentos intermediários (cabos de resistência mecânica, sem polaridade, famílias por tecido, plectina), microtúbulos (polares, nucleados no centrossomo, instabilidade dinâmica, cinesinas e dineínas posicionando organelas e separando cromossomos, cílios e flagelos) e actina (polar, dinâmica, microvilosidade, migração, miosina II e contração), mais drogas que agem neles.',
 onde_se_encaixa='Segunda aula de Biologia Celular da UC01, depois da membrana plasmática: base para compartimentos e tráfego de vesículas (motoras), núcleo (lâmina nuclear) e divisão celular (fuso, anel contrátil).',
 o_que_lembrar='O que cada microscopia mostra e exige; como uma sonda/GFP localiza proteína; diâmetro, subunidade e função dos três filamentos; por que FI não tem polaridade nem motora; polaridade e instabilidade dinâmica do microtúbulo (GTP) × actina (ATP); direção de cinesina e dineína e o posicionamento de RE e Golgi; axonema 9+2 e dineína ciliar; migração em três etapas; miosina II bipolar e sarcômero; taxol, colchicina, faloidina.',
 clinica_e_tema=False, motivo_clinica='',
 blocos=[
  dict(id='B1',laminas=[2,10],papel='principio',titulo='Microscopia'),
  dict(id='B2',laminas=[11,14],papel='principio',titulo='Sondas, traçadores e fluorescência'),
  dict(id='B2e',laminas=[13,19],papel='exemplo',titulo='Exemplos: faloidina, GFP, imunofluorescência e imunoouro',ilustra='B2'),
  dict(id='B3',laminas=[22,24],papel='principio',titulo='Citoesqueleto: funções e constituintes'),
  dict(id='B4',laminas=[25,30],papel='principio',titulo='Filamentos intermediários'),
  dict(id='B4e',laminas=[29,29],papel='exemplo',titulo='Exemplo: epidermólise bolhosa simples',ilustra='B4'),
  dict(id='B5',laminas=[32,40],papel='principio',titulo='Microtúbulos: estrutura, nucleação e instabilidade dinâmica'),
  dict(id='B6',laminas=[41,45],papel='principio',titulo='Microtúbulos como organizadores: motoras, organelas e fuso'),
  dict(id='B7',laminas=[46,52],papel='principio',titulo='Cílios e flagelos'),
  dict(id='B8',laminas=[53,61],papel='principio',titulo='Filamentos de actina e migração'),
  dict(id='B9',laminas=[62,66],papel='principio',titulo='Miosinas e contração muscular'),
  dict(id='B10',laminas=[67,69],papel='principio',titulo='Drogas do citoesqueleto e treadmilling')],
 itens=itens, laminas_sem_conteudo=sem)
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens))
