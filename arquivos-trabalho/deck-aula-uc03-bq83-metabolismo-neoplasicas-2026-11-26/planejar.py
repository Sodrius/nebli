# Planejamento (lista v3) da UC03 · BQ 83 Metabolismo das células neoplásicas. Gera lista.json.
import json
from pathlib import Path

RUN = Path(__file__).parent
I = []


def it(id, fonte, ref, bloco, tipo, saber, porque="", arquivo=None, paginas=None, elementos=None, fora="", nao_lista=""):
    d = {"id": id, "fonte": fonte, "ref": ref, "bloco": bloco, "tipo": tipo, "saber": saber, "porque": porque, "fora": fora}
    if arquivo:
        d["arquivo"] = arquivo
    if paginas:
        d["paginas"] = paginas
    if elementos:
        d["elementos"] = elementos
    if nao_lista:
        d["nao_lista"] = nao_lista
    I.append(d)


L = lambda n, *a, **k: it(f"L{n}", "lamina", str(n), *a, **k)
T = lambda id, pags, *a, **k: it(id, "transcricao", f"transcrição p. {pags[0]}", *a, arquivo="F61", paginas=pags, **k)

# ---------------- B1 Warburg: o que é (L1-L4)
L(1, "B1", "T5", "Capa: Aspectos metabólicos das células neoplásicas (Deborah Schechtman)", fora="capa: título e autora, sem conteúdo")
L(2, "B1", "T1", "Efeito Warburg: a célula tumoral faz glicólise até lactato (fermentação) mesmo com oxigênio, ou seja, glicólise aeróbica",
  "a célula que prolifera precisa de biomassa e de ATP suficiente, não máximo; por isso desvia o piruvato a lactato mesmo com O2 disponível")
L(3, "B1", "T3", "Abundância de nutrientes com sinal de crescimento leva ao metabolismo proliferativo (glicose vira biomassa e lactato); sem sinal, a célula quiescente oxida a glicose a CO2 para ATP",
  "em organismo multicelular a célula só capta nutrientes além do necessário quando recebe sinal de fator de crescimento; o mesmo padrão do unicelular com nutriente abundante (biomassa + etanol)")
L(4, "B1", "T6", "Figura do efeito Warburg: tecido diferenciado com O2 oxida o piruvato na mitocôndria e sem O2 faz lactato; tecido proliferativo ou tumor, com ou sem O2, manda ~85% do piruvato a lactato e ~5% à oxidação",
  "o tumor desacopla a decisão piruvato → lactato da disponibilidade de O2, ao contrário do tecido diferenciado (efeito Pasteur)")
T("T4a", [4], "B1", "T1", "A glicólise aeróbica também ocorre em células-tronco embrionárias e em qualquer célula que prolifere muito, não só no tumor",
  "o que decide o metabolismo é a demanda de biomassa da proliferação, não a malignidade em si")
T("T4b", [4], "B1", "T1", "O lactato secretado pelo tumor acidifica o microambiente, o que contribui para imunossupressão local",
  "a glicólise aeróbica exporta lactato e H+; o meio ácido inibe células efetoras e favorece células supressoras")
T("T8", [8], "B1", "T3", "Músculo em exercício intenso faz lactato porque o O2 não chega a tempo (anaeróbia); o tumor faz lactato mesmo com O2",
  "a semelhança é a glicólise rápida até lactato; a diferença é a causa: falta de O2 no músculo × escolha metabólica do tumor proliferativo")

# ---------------- B2 hipóxia não explica (L5)
L(5, "B2", "T3", "A hipóxia foi proposta como causa do efeito Warburg, mas células leucêmicas e tumores de pulmão já fazem glicólise aeróbica com O2 sobrando; a hipóxia é evento tardio",
  "a mudança metabólica precede a falta de vasos; a hipóxia só aparece quando o tumor cresce além da vascularização e então reforça o quadro via HIF-1",
  paginas=None)
T("T10", [10], "B2", "T1", "A hipóxia aparece mais tarde, quando o tumor cresce além dos vasos, e contribui para a progressão, mas não inicia o efeito Warburg",
  "o tumor que começa a crescer ainda tem oxigênio; só a massa grande cria regiões hipóxicas")

# ---------------- B3 proliferar exige biomassa; sinalização (L6-L8)
L(6, "B3", "T4", "Durante a proliferação a célula precisa adquirir glicose, aminoácidos, lipídios e nucleotídeos, lidar com radicais livres dos processos anabólicos, acumular biomassa e replicar o DNA",
  "dividir em duas exige duplicar proteínas, membranas e DNA, e as vias anabólicas geram radicais livres que precisam ser neutralizados",
  elementos=["glicose", "aminoácidos", "lipídios", "nucleotídeos"])
L(7, "B3", "T1", "As vias de sinalização da proliferação regulam também as vias que incorporam nutrientes em biomassa, e as mutações tumorais favorecem a produção de biomassa, não de ATP",
  "a célula precisa de ATP suficiente, não máximo (contraintuitivo); o gargalo da divisão é a biomassa (carbono e NADPH)")
L(8, "B3", "T2", "Fator de crescimento ativa o receptor tirosina quinase → PI3K forma PIP3 → PDK1 ativa AKT → AKT leva GLUT1 à membrana e ativa a hexoquinase; PTEN desfaz o PIP3",
  "receptor de fator de crescimento mutado (oncogene) mantém a via ligada, então a célula tumoral capta glicose sem depender do sinal externo",
  elementos=["receptor tirosina quinase", "PI3K", "AKT", "GLUT1"])
T("T16", [16], "B3", "T1", "HER2 hiperativo e outros receptores tirosina quinase mutados mantêm a via PDK1/AKT ativa e aumentam a quantidade de GLUT1 na superfície",
  "a mutação torna o receptor ativo sem ligante, então a captação de glicose deixa de depender de fator de crescimento")

# ---------------- B4 alta proliferação, glicose e glutamina, PET, vantagem, caquexia (L9-L11)
L(9, "B4", "T4", "Na célula proliferativa: GLUT1 aumenta, a glicose alimenta a via das pentoses (ribose, NADPH), a síntese de serina e o lactato exportado por MCT; a glutamina repõe o ciclo de Krebs (anaplerose) e dá aspartato e citrato para nucleotídeos e ácidos graxos",
  "cada intermediário desviado da glicólise e do ciclo de Krebs vira um bloco de biomassa; a glutamina repõe o que sai do ciclo",
  elementos=["via das pentoses", "serina", "lactato", "glutamina"])
T("T18a", [18], "B4", "T5", "A célula tumoral se caracteriza por secretar lactato, captar muita glicose e captar muita glutamina",
  "")
T("T18b", [18], "B4", "T1", "A glutamina entra no ciclo de Krebs como α-cetoglutarato, gera intermediários e aspartato para nucleotídeos; parte do acetil-CoA ainda forma citrato para ácidos graxos",
  "preferir glicólise não é parar o ciclo de Krebs: ele continua, alimentado pela glutamina, para fornecer precursores")
T("T18c", [18], "B4", "T1", "Células imunes que proliferam também captam muita glicose, por isso a captação aumentada não é 100% específica de tumor maligno",
  "qualquer célula em proliferação faz glicólise aeróbica; inflamação também acende no exame de captação de glicose")
L(10, "B4", "T1", "PET com 18F-FDG detecta o tumor pela alta captação de glicose; rim e bexiga aparecem pela excreção, e a captação cai após tratamento eficaz",
  "o FDG entra pelo GLUT e é fosforilado pela hexoquinase, mas não segue na glicólise, então fica preso na célula que capta mais glicose")
L(11, "B4", "T3", "Vantagem da glicólise aeróbica: rende só 2 ATP por glicose contra ~36 na fosforilação oxidativa, mas é rápida e deixa carbono para biomassa",
  "a célula proliferativa precisa mais de precursores e NADPH do que de ATP; oxidar tudo a CO2 desperdiçaria o carbono")
T("CAQ1", [2, 6], "B4", "T1", "O tumor rouba glicose do organismo; para mantê-la o corpo faz gliconeogênese a partir de aminoácidos do músculo, o que degrada o músculo: caquexia",
  "a demanda de glicose do tumor ativa gliconeogênese sistêmica, que consome aminoácidos da proteína muscular")

# ---------------- B5 ATP, adenilato quinase, AMPK (L12-L14)
L(12, "B5", "T1", "Na célula tumoral o ATP fica alto, mas não excessivo; quando cai, a adenilato quinase faz 2 ADP → ATP + AMP",
  "a adenilato quinase repõe ATP sem fosforilação oxidativa, mas gera AMP, o sinal que a célula tumoral precisa evitar")
L(13, "B5", "T1", "AMP alto ativa a AMPK (quinase dependente de AMP, não a PKA do AMP cíclico), que é fosforilada por LKB1, um supressor tumoral; a AMPK inibe mTOR, induz autofagia e inibe o efeito Warburg",
  "AMPK é o sensor de energia baixa: desliga o anabolismo (crescimento) e liga o catabolismo; por isso o tumor mantém ATP alto e AMP baixo",
  elementos=["mTOR", "autofagia", "efeito Warburg"])
T("T24", [24], "B5", "T4", "Alvos da AMPK: inibe vias anabólicas (síntese de ácidos graxos pela ACC1, de esteróis pela HMG-CoA redutase, mTORC1) e ativa catabólicas (oxidação de ácidos graxos, captação de glicose, autofagia)",
  "com AMP alto a célula precisa gerar ATP e poupar o que gasta; a AMPK fosforila enzimas-chave de cada lado",
  elementos=["ACC (síntese de ácidos graxos)", "HMG-CoA redutase", "mTORC1", "autofagia"])
L(14, "B5", "T1", "A metformina ativa a AMPK, que inibe PI3K/Akt/mTOR, e tem efeito antitumoral (reposicionamento de droga)",
  "ativar AMPK reproduz o sinal de falta de energia que freia o crescimento; exercício da aula pergunta por que metformina foi testada contra câncer")

# ---------------- B6 destino da glicose; conta do palmitato; NADPH; citrato (L15-L22)
L(15, "B6", "T4", "Nem toda glicose vira ATP: acetil-CoA vai para ácidos graxos, intermediários glicolíticos para aminoácidos não essenciais e ribose para nucleotídeos",
  "a biomassa da nova célula é feita desses precursores, que saem da glicólise antes do piruvato ser oxidado",
  elementos=["acetil-CoA → ácidos graxos", "intermediários glicolíticos → aminoácidos não essenciais", "ribose → nucleotídeos"])
T("T28", [28], "B6", "T5", "Cerca de 90% da glicose e 60% da glutamina que a célula tumoral capta saem como lactato ou alanina", "")
L(16, "B6", "T5", "Pergunta da aula: quantos ATP e NADPH a síntese de um palmitato exige", fora="pergunta de transição; resposta e mecanismo em L17 e L18")
L(17, "B6", "T2", "Na síntese de ácido graxo, a acetil-CoA carboxilase gasta ATP para formar malonil-CoA, que doa unidades de 2 carbonos; as duas reduções de cada volta usam NADPH",
  "o ATP só entra na carboxilação (7 por palmitato); o NADPH entra duas vezes por volta, por isso a demanda redutora supera a de ATP")
L(18, "B6", "T5", "Um palmitato (16 C) exige 7 ATP, 8 acetil-CoA e 14 NADPH; uma glicose oxidada daria 5× o ATP necessário, mas são precisas ~7 glicoses na via das pentoses para o NADPH",
  "")
L(19, "B6", "T1", "Excesso de ATP inibiria alostericamente a glicólise (hexoquinase, PFK-1, piruvato quinase) e a piruvato desidrogenase, parando a produção de acetil-CoA e de biomassa",
  "ATP alto é sinal de energia sobrando: as enzimas reguladoras desaceleram a via; produzir 36 ATP por glicose travaria as vias que fornecem precursores")
T("T32", [32], "B6", "T5", "A piruvato desidrogenase é inibida por ATP, NADH e acetil-CoA e ativada por AMP e NAD+", "")
L(20, "B6", "T4", "Além da via das pentoses, o NADPH vem da glutamina (glutaminase → glutamato → α-cetoglutarato pela glutamato desidrogenase) e da enzima málica (malato → piruvato)",
  "a síntese de lipídios consome muito NADPH e a via das pentoses sozinha não basta; a glutamina fornece também oxaloacetato",
  elementos=["via das pentoses (G6PD)", "enzima málica", "glutamato desidrogenase"])
T("T34a", [34], "B6", "T1", "A glutamina fornece oxaloacetato (anaplerose) para que o citrato continue sendo formado enquanto sai da mitocôndria para a síntese de lipídios",
  "o citrato exportado leva o oxaloacetato junto; sem repor o ciclo pararia")
T("T33", [33, 34], "B6", "T1", "Inibir a lactato desidrogenase impede a excreção do excesso de carbono como lactato e reduz o NADPH disponível para síntese de lipídios",
  "a LDH regenera NAD+ e escoa carbono; com ela bloqueada o fluxo glicolítico e o ciclo malato → piruvato emperram")
L(21, "B6", "T2", "ATP/ADP e NADH/NAD+ altos inibem a isocitrato desidrogenase; o citrato acumula, sai para o citosol e a ATP-citrato liase o quebra em acetil-CoA + oxaloacetato para lipídios; inibir a citrato liase inibe o tumor",
  "energia e poder redutor altos param o ciclo no isocitrato, transformando o citrato em transportador de acetil-CoA para o citosol")
L(22, "B6", "T1", "As vias precisam ficar equilibradas para gerar biomassa: PI3K/AKT acelera glicólise, PKM2 de baixa atividade represa intermediários para biossíntese, MYC liga a glutaminólise e AMPK/LKB1 precisa ficar inibida",
  "o tumor ajusta cada ponto de controle para desviar carbono e NADPH sem perder ATP suficiente",
  elementos=["PI3K/AKT", "PKM2", "MYC", "AMPK"])

# ---------------- B7 nucleotídeos e heterogeneidade (L23-L24)
L(23, "B7", "T4", "Para nucleotídeos a célula capta aminoácidos: pirimidinas usam glutamina, aspartato e HCO3- (CAD, DHODH mitocondrial); purinas usam ribose-5-fosfato (PRPP), glicina, glutamina, aspartato e N10-formil-THF",
  "o anel das bases é montado com nitrogênio e carbono de aminoácidos; mTORC1 liga essas vias quando há sinal de crescimento",
  elementos=["glutamina", "aspartato", "glicina"])
L(24, "B7", "T1", "O tumor é heterogêneo: células hipóxicas exportam lactato e células mais oxigenadas ou do estroma captam esse lactato, voltam a piruvato pela LDH e o oxidam",
  "o lactato é combustível reaproveitado; a heterogeneidade de O2 cria uma divisão metabólica dentro do tumor")
T("T42", [42], "B7", "T5", "Células-tronco tumorais (iniciadoras) seriam as poucas capazes de iniciar tumor e metástase",
  fora="outra aula: heterogeneidade clonal e células-tronco tumorais pertencem à UC03 Patologia 75/82")

# ---------------- B8 progressão, estroma, hipóxia, ROS (L25-L28)
L(25, "B8", "T4", "Na progressão, a interação com o estroma e a hipóxia trazem: VEGF e angiogênese (dano, baixa de O2 e lactato), autofagia que aumenta aminoácidos, matriz que ativa captação de aminoácidos e modula a de glicose, TGFβ que induz transição epitélio-mesenquimal e HIF-1",
  "a proliferação ultrapassa a vascularização; a falta de O2 e os sinais do estroma reprogramam metabolismo e migração",
  elementos=["VEGF/angiogênese", "autofagia", "matriz extracelular", "TGFβ/transição epitélio-mesenquimal", "HIF-1"])
T("T44a", [44], "B8", "T1", "Autofagia: a célula destrói organelas e componentes próprios para obter aminoácidos e manter a produção de biomassa",
  "proteína de organela digerida vira aminoácido livre quando faltam nutrientes")
T("T44b", [44], "B8", "T1", "Na transição epitélio-mesenquimal a célula epitelial organizada adquire traços mesenquimais e passa a migrar, o que permite a metástase",
  "perde adesão e polaridade e ganha motilidade", fora="outra aula: transição epitélio-mesenquimal mora no deck UC03 Patologia 82 Angiogênese e metástases (associada)")
L(26, "B8", "T1", "Glicólise alta e biomassa elevam NADH/NAD+ e os radicais livres: elétrons escapam da cadeia respiratória para o O2 formando superóxido, e as NADPH oxidases (NOX) passam 1 elétron do NADPH ao O2; tioredoxina e glutationa protegem",
  "o O2 precisa de 4 elétrons para virar água; elétron que chega sozinho gera superóxido")
L(27, "B8", "T4", "Mecanismos de adaptação do tumor: ativar antioxidantes, aumentar a plasticidade de movimento e resistir à apoptose em ambiente hostil (hipóxia, ácido, citocinas), o que leva à resistência a drogas; fatores de transcrição como NF-κB, HIF-1α, Nrf2",
  "o ambiente de ROS, hipóxia e acidez seleciona células que sobrevivem e migram",
  elementos=["antioxidantes", "plasticidade de movimento", "resistência à apoptose"])
L(28, "B8", "T2", "A glutationa (GSH, γ-glutamil-cisteinil-glicina) reduz H2O2 e peróxidos pela glutationa peroxidase virando GSSG; a glutationa redutase regenera GSH usando NADPH da G6PD (via das pentoses)",
  "sem NADPH a GSH não é regenerada e o radical hidroxila danifica lipídios, proteínas e DNA; por isso o tumor precisa da via das pentoses também como antioxidante")
it("F60p24", "lamina", "lâmina 2024 p. 24", "B8", "T1", "No microambiente tumoral hipóxia, ROS, células do estroma, rigidez da matriz e acidez induzem plasticidade de motilidade",
   "o tumor perde moléculas de adesão e a matriz muda de rigidez, permitindo à célula migrar", arquivo="F60", paginas=[24])
T("T48", [47, 48], "B8", "T1", "A célula migra quando há perda de moléculas de adesão e a matriz extracelular muda de rigidez",
  "a rigidez e a trama da matriz determinam se a célula consegue passear entre as fibras")
it("F60p27", "lamina", "lâmina 2024 p. 27", "B8", "T3", "Matriz de trama larga favorece motilidade ameboide (menos integrina e adesão focal, mais Rho/ROCK); trama fechada favorece motilidade mesenquimal (mais adesão focal e secreção de MMPs)",
   "a célula ou se espreme pela malha larga ou abre caminho digerindo a malha fechada", arquivo="F60", paginas=[27])
T("T52", [51, 52], "B8", "T1", "A rigidez da matriz decide o estilo de migração da célula tumoral (ameboide × mesenquimal)",
  "a matriz muda e a célula adapta a forma de se mover", fora="repete o conteúdo de F60p27, mesma lâmina comentada na transcrição")

# ---------------- B9 HIF-1 (L29-L34)
L(29, "B9", "T5", "Nobel 2019 (Kaelin, Ratcliffe, Semenza): como as células sentem o oxigênio", fora="fato histórico; o mecanismo de sensor de O2 está em L30")
L(30, "B9", "T2", "Na normóxia a prolil hidroxilase (PHD, usa O2) hidroxila o HIF-1α, a VHL o ubiquitina e o proteassoma o degrada; na hipóxia o HIF-1α escapa, vai ao núcleo, junta-se ao HIF-1β e ativa genes de glicólise, angiogênese, eritropoiese e vasomotricidade",
  "a hidroxilação depende de O2: sem O2 não há marca para degradação, então o fator se acumula",
  elementos=["glicólise", "angiogênese", "eritropoiese"])
L(31, "B9", "T3", "HIF-1α é controlado de forma dependente de O2 (pós-traducional, PHD/VHL e FIH) e independente de O2 (transcricional: infecção bacteriana via TLR/NF-κB e antígeno via TCR/PI3K/mTOR)",
  "a célula imune ativada aumenta o mRNA de HIF1A mesmo com O2, para entrar em glicólise")
L(32, "B9", "T1", "HIF-1α no câncer e na infecção: aumenta GLUT1, enzimas glicolíticas e PDK1 (que inibe a PDH e o ciclo de Krebs) e libera VEGF que recruta células mieloides e induz angiogênese",
  "a PDK1 fosforila e desliga a piruvato desidrogenase, então o piruvato vira lactato em vez de acetil-CoA")
L(33, "B9", "T4", "HIF-1α reduz o ROS mitocondrial na hipóxia induzindo LDHA, PDK1 (inibe PDH), BNIP3 (autofagia de mitocôndrias), COX4-2 e miR-210",
  "com pouco O2 a cadeia respiratória vaza elétrons; desviar piruvato ao lactato e remover mitocôndrias diminui o ROS",
  elementos=["LDHA", "PDK1", "BNIP3"])
L(34, "B9", "T1", "HIF-1α nas células imunes do tumor: em MDSC aumenta arginase, NO e PD-L1 (supressão de T), em macrófagos induz VEGF e MMP9, e reduz Treg por degradar Foxp3",
  "a hipóxia e o lactato do tumor reprogramam as células imunes para um perfil que suprime a resposta antitumoral")
T("T64", [64], "B9", "T1", "O lactato e a hipóxia do tumor inibem células T citotóxicas e ativam células supressoras",
  "a célula imune precisa sobreviver no mesmo ambiente ácido e pobre em O2 que o tumor cria")
it("F60p34", "lamina", "lâmina 2024 p. 34", "B9", "T1", "Lactato/H+ exportado por MCT bloqueia células dendríticas, NK e T CD8, ativa MDSC; succinato e fumarato do tumor polarizam macrófagos M2; consumo de arginina e glutamina tira nutriente do linfócito",
   "o tumor compete pelos mesmos nutrientes e libera metabólitos que desligam a resposta imune", arquivo="F60", paginas=[34])
L(35, "B10", "T5", "Artigos sugeridos (Vander Heiden 2009 e revisões de HIF e microambiente)", fora="lista de leitura sugerida, sem conteúdo próprio")
T("T66", [66], "B10", "T2", "Mensagem final: no começo o tumor faz fermentação com O2 para ter biomassa e ATP; ao crescer fica heterogêneo, regiões hipóxicas ativam HIF-1 e angiogênese, e o microambiente é modulado para o sistema imune não reconhecer",
  "a reprogramação metabólica evolui com o tamanho do tumor: primeiro escolha (Warburg), depois imposição (hipóxia)")

# ---------------- exercícios da apostila (F62)
EX = lambda n, pag, bloco, tipo, saber, porque="", **k: it(f"EX{n}", "exercicio", f"apostila de exercícios de bioquímica q.{n}, p. {pag}", bloco, tipo, saber, porque, arquivo="F62", paginas=[pag], **k)
EX(1, 12, "B1", "T1", "Q1: efeito Warburg é glicólise até lactato na presença de O2, por isso chamado glicólise aeróbica", "o nome junta glicólise (via anaeróbia) com aeróbica (O2 presente)")
EX(2, 12, "B4", "T3", "Q2: vantagem da fermentação: rapidez, intermediários para biomassa e evitar excesso de ATP que inibiria as vias", "biomassa e NADPH limitam a divisão, não o ATP")
EX(3, 12, "B1", "T1", "Q3: células-tronco embrionárias, células imunes ativadas e outras de proliferação rápida também fazem glicólise aeróbica", "toda célula proliferativa precisa de biomassa")
EX(4, 12, "B1", "T3", "Q4: semelhança com exercício de alta intensidade: glicólise rápida com produção de lactato", "o músculo faz por falta de O2; o tumor, com O2")
EX(5, 12, "B4", "T1", "Q5: tumores mais agressivos consomem mais glicose porque proliferam mais e dependem mais da glicólise", "quanto maior a demanda de biomassa, maior a taxa glicolítica (Lehninger)")
EX(6, 12, "B1", "T1", "Q6: na fermentação a lactato desidrogenase reoxida o NADH a NAD+, permitindo que a glicólise continue", "a gliceraldeído-3-fosfato desidrogenase precisa de NAD+")
EX(7, 12, "B5", "T1", "Q7: metformina ativa AMPK, que freia mTOR e o anabolismo tumoral", "AMPK é o freio de energia baixa sobre o crescimento")
EX(8, 12, "B9", "T1", "Q8: HIF é bom alvo porque comanda glicólise, angiogênese e sobrevivência das células tumorais hipóxicas", "bloquear HIF corta a adaptação à hipóxia")
EX(9, 12, "B4", "T1", "Q9: células tumorais consomem muita glutamina para repor o ciclo de Krebs, formar nucleotídeos (nitrogênio, aspartato) e gerar NADPH", "a glutamina é fonte de carbono e nitrogênio para biomassa")
EX(10, 13, "B6", "T1", "Q10: excesso de ATP inibe glicólise e PDH e para a biomassa; falta de ATP gera AMP e ativa AMPK, que freia o crescimento", "a célula tumoral mantém o ATP numa faixa intermediária")
EX(11, 13, "B6", "T4", "Q11: alvos metabólicos possíveis: GLUT1/hexoquinase, LDH, citrato liase, glutaminase, ativação de AMPK, HIF; nem todo tumor tem o mesmo metabolismo (heterogeneidade) e células normais proliferativas sofrem efeito colateral",
   "o metabolismo tumoral é compartilhado por células normais que proliferam", elementos=["hexoquinase", "lactato desidrogenase", "citrato liase", "glutaminase"])

# ---------------- provas
it("P17", "prova", "P4 2017 4.1, p. 14", "B10", "T5", "P4 2017 4.1: a marca do câncer 'desregulação de sinais metabólicos' é exemplificada pelo efeito Warburg e pelo HIF1A", arquivo="F55", paginas=[14])
it("P19", "prova", "P4 2019 2.9, p. 7", "B10", "T4", "P4 2019 2.9: alterações metabólicas da neoplasia avançada: glicólise aeróbica com lactato, captação de glicose e glutamina, via das pentoses e NADPH, hipóxia com HIF-1",
   "a resposta reconstrói a aula inteira na ordem do mecanismo", arquivo="F57", paginas=[7], elementos=["glicólise aeróbica", "glutamina", "via das pentoses", "HIF-1"])
it("P24", "prova", "P4 2024 2.2, p. 7-8", "B4", "T4", "P4 2024 2.2: emagrecimento no tumor: efeito Warburg com gliconeogênese, citocinas (TNF-α, IL-6, IL-1) que degradam músculo e geram resistência à insulina, hormônios que aumentam lipólise e proteólise, e menor ingestão",
   "o tumor consome glicose de forma ineficiente e induz inflamação que mantém o catabolismo", arquivo="F58", paginas=[7, 8], elementos=["efeito Warburg", "TNF-α", "resistência à insulina", "proteólise"])
it("P25", "prova", "P4 2025 2.5, p. 12", "B4", "T4", "P4 2025 2.5: caquexia tumoral: principais = efeito Warburg (gliconeogênese e consumo de glicose) e TNF-α; secundários = proteólise muscular ubiquitina-proteassoma e resistência periférica à insulina",
   "critério de correção pede os dois principais e ao menos um secundário", arquivo="F59", paginas=[12], elementos=["efeito Warburg", "TNF-α", "ubiquitina-proteassoma", "resistência à insulina"])
it("ALB1", "exercicio", "Alberts exercícios 2-90 e passagem, p. 47", "B1", "T1", "Alberts 2-90: evidência do efeito Warburg é a liberação aumentada de lactato (não mais CO2 nem mais oxidação do piruvato); tumores aumentam a glicólise até 200×",
   "a glicose vira lactato em vez de ser oxidada a CO2", arquivo="F71", paginas=[47])
it("ALB2", "exercicio", "Alberts exercícios 2-91 a 2-93, p. 48", "B4", "T1", "Alberts 2-91 a 2-93: piruvato quinase é alvo glicolítico; a vantagem é gerar intermediários para macromoléculas; marca-se glicose com 18F para o PET",
   "a dependência de glicólise e a captação de glicose são as fragilidades exploráveis", arquivo="F71", paginas=[48])

# ---------------- apostila guia BM (F14), resumos veteranos
it("AP1", "apostila", "apostila guia BM p. 62", "B4", "T1", "O carbono da glicose entra no ciclo de Krebs pela piruvato desidrogenase (acetil-CoA, predominante no tumor) ou pela piruvato carboxilase (oxaloacetato)",
   "o tumor sólido manda mais carbono de glicose ao ciclo que a célula normal, para tirar precursores", arquivo="F14", paginas=[62])
it("AP2", "apostila", "apostila guia BM p. 62", "B4", "T1", "O efeito Warburg não é disfunção mitocondrial: a maioria dos tumores precisa de mitocôndria intacta para proliferar",
   "o ciclo de Krebs continua fornecendo precursores; a hipótese antiga de mitocôndria defeituosa vale só para poucos tumores", arquivo="F14", paginas=[62])
it("AP3", "apostila", "apostila guia BM p. 62", "B9", "T1", "Na hipóxia o ROS mitocondrial aumenta e inibe as prolil hidroxilases, estabilizando o HIF-1α; a via das pentoses aumenta o NADPH antioxidante",
   "ROS e falta de O2 desligam a enzima que marcaria o HIF-1α para degradação", arquivo="F14", paginas=[62])
it("AP4", "apostila", "apostila guia BM p. 62", "B5", "T1", "O mTOR mede aminoácidos e coordena síntese proteica, de ribossomos e autofagia; muitos tumores têm mTOR ativado de forma aberrante para suporte anabólico",
   "o mTOR é o lado oposto da AMPK: sinal de abundância que liga o crescimento", arquivo="F14", paginas=[62])
it("AP5", "apostila", "apostila guia BM p. 63", "B9", "T1", "Células imunes competem com o tumor pelos mesmos metabólitos; a IDO do tumor depleta triptofano e inibe linfócitos, e a quinurenina via AhR favorece Th17",
   "sem nutriente o linfócito não ativa a resposta citotóxica", arquivo="F14", paginas=[63])
it("VET1", "resumo", "flashcards de veterano BM", "B6", "T1", "Oncometabólito: IDH1/2 mutada produz 2-hidroxiglutarato, que inibe enzimas dependentes de α-cetoglutarato (TET) e causa hipermetilação do DNA",
   "um metabólito anormal muda a epigenética e bloqueia a diferenciação", arquivo="F25")
it("VET2", "resumo", "apostila guia imunologia p. 24", "B4", "T5", "O TNF-α foi chamado de caquexina por induzir a perda de peso crônica (anorexia, catabolismo de músculo e gordura)",
   "", arquivo="F19", paginas=[24])
it("VET3", "resumo", "apostila guia patologia p. 17", "B4", "T1", "A via ubiquitina-proteassoma responde pela proteólise acelerada do músculo na caquexia do câncer",
   "proteínas marcadas com ubiquitina são degradadas no proteassoma, liberando aminoácidos para gliconeogênese", arquivo="F28", paginas=[17])

# ---------------- livro (Lehninger F75; Alberts F76)
it("LV585", "livro", "Lehninger p. 585", "B6", "T1", "A glicólise é regulada para manter o ATP constante (hexoquinase, PFK-1, piruvato quinase); Warburg (1928) viu glicólise muito maior nos tumores mesmo com O2",
   "efeito Pasteur: sem O2 a glicólise acelera porque rende 15× menos ATP; o tumor acelera mesmo com O2", arquivo="F75", paginas=[585])
it("LV586", "livro", "Lehninger p. 586", "B4", "T1", "Tumores captam e degradam glicose ~10× mais rápido, superexpressando GLUT1 e GLUT3 (independentes de insulina) e enzimas glicolíticas; HIF-1 induz essas enzimas e o VEGF; p53 mutada reduz a cadeia respiratória; quanto mais agressivo, mais glicólise",
   "com 2 ATP por glicose o tumor precisa importar muito mais glicose e tolerar o ácido láctico que exporta", arquivo="F75", paginas=[586])
it("LV587", "livro", "Lehninger p. 587", "B4", "T1", "FDG é captado pelo GLUT e fosforilado pela hexoquinase, mas não é isomerizado pela fosfo-hexose isomerase e acumula como 6-fosfo-FDG; inibidores da hexoquinase (2-desoxiglicose) tiram ATP e pentoses do tumor",
   "bloquear o primeiro passo corta energia e ribose para nucleotídeos", arquivo="F75", paginas=[587])
it("LV588", "livro", "Lehninger p. 588", "B10", "T5", "Biografia de Warburg e captação de glicose no diabetes tipo 1", arquivo="F75", paginas=[588],
   fora="outra aula: biografia e diabetes tipo 1 (UC03 Grand Round diabetes); sem metabolismo tumoral")
it("AL1133", "livro", "Alberts cap. 20 p. 1133-1134", "B1", "T1", "Tumores importam glicose até 100× mais que células vizinhas, com metabolismo mais parecido com o de um embrião: pouco vai à fosforilação oxidativa, muito vira lactato e o resto vira proteínas, ácidos nucleicos e lipídios",
   "o tumor precisa de blocos de construção; a alta captação permite imagem de corpo inteiro", arquivo="F76", paginas=[1133, 1134])
it("AL1150", "livro", "Alberts cap. 20 p. 1150", "B3", "T1", "A ativação de PI3K/Akt/mTOR, precoce na progressão, explica a glicólise excessiva; perder PTEN (supressor que desfosforila PIP3) liga a via",
   "Akt e mTOR aumentam captação de glicose e acetil-CoA citosólico para lipídios", arquivo="F76", paginas=[1150])

blocos = [
    {"id": "B1", "laminas": [1, 4], "papel": "principio", "titulo": "O que é o efeito Warburg"},
    {"id": "B2", "laminas": [5, 5], "papel": "principio", "titulo": "Hipóxia não é a causa inicial"},
    {"id": "B3", "laminas": [6, 8], "papel": "principio", "titulo": "Proliferar exige biomassa; sinalização liga a captação de glicose"},
    {"id": "B4", "laminas": [9, 11], "papel": "principio", "titulo": "Glicose e glutamina na célula proliferativa; vantagem; caquexia"},
    {"id": "B5", "laminas": [12, 14], "papel": "principio", "titulo": "ATP alto, AMP baixo: adenilato quinase e AMPK"},
    {"id": "B6", "laminas": [15, 22], "papel": "principio", "titulo": "Destino do carbono: precursores, palmitato, NADPH e citrato"},
    {"id": "B7", "laminas": [23, 24], "papel": "principio", "titulo": "Nucleotídeos e heterogeneidade do lactato"},
    {"id": "B8", "laminas": [25, 28], "papel": "principio", "titulo": "Progressão: estroma, hipóxia, radicais livres e adaptação"},
    {"id": "B9", "laminas": [29, 34], "papel": "principio", "titulo": "HIF-1: sensor de oxigênio, metabolismo e células imunes"},
    {"id": "B10", "laminas": [35, 35], "papel": "resumo", "titulo": "Mensagem final e referências"},
]

# páginas sem item próprio: repetem o item da lâmina (transcrição: a página ímpar copia a lâmina; a par sem fala nova)
rep61 = {1: "L1", 3: "L2", 5: "L3", 7: "L4", 9: "L5", 11: "L6", 12: "L6", 13: "L7", 14: "L7", 15: "L8", 17: "L9", 19: "L10", 20: "L10",
         21: "L11", 22: "L11", 23: "L12", 25: "L14", 26: "L14", 27: "L15", 29: "L18", 30: "L18", 31: "L19", 35: "L21", 36: "L21",
         37: "L22", 38: "L22", 39: "L23", 40: "L23", 41: "L24", 43: "L25", 45: "L26", 46: "L26", 49: "L27", 50: "L27", 53: "L30",
         54: "L30", 55: "L30", 56: "L30", 57: "L31", 58: "L31", 59: "L32", 60: "L32", 61: "L33", 62: "L33", 63: "L34", 65: "T66"}
rep60 = {1: "L1", 2: "L2", 3: "L4", 4: "L3", 5: "L5", 6: "L6", 7: "L7", 8: "L8", 9: "L9", 10: "L10", 11: "L11", 12: "L13", 13: "L14",
         14: "L15", 15: "L18", 16: "L19", 17: "L20", 18: "L21", 19: "L22", 20: "L23", 21: "L24", 22: "L25", 23: "L26", 25: "L27",
         26: "L28", 28: "L30", 29: "L30", 30: "L31", 31: "L32", 32: "L33", 33: "L34", 35: "T66"}

d = {
    "versao": 3, "revisao_feedback": 1,
    "o_que_a_aula_ensina": "Por que a célula tumoral (e toda célula que prolifera) prefere fermentar glicose a lactato mesmo com oxigênio: porque dividir exige biomassa e NADPH mais do que ATP, e como sinalização (PI3K/AKT), AMPK, glutamina, citrato e HIF-1 ajustam o metabolismo; e como a progressão (hipóxia, ROS, estroma) reforça esse quadro.",
    "onde_se_encaixa": "Fecha a sequência de carcinogênese da UC03 P4 (oncogenes e supressores, angiogênese e metástase, imunologia dos tumores) com a reprogramação metabólica, uma marca do câncer, e retoma glicólise, PDH, ciclo de Krebs, via das pentoses e síntese de ácidos graxos da UC01.",
    "o_que_lembrar": "Warburg = glicólise aeróbica para biomassa; ATP suficiente, não máximo (excesso inibe as vias, AMP liga AMPK/LKB1); conta do palmitato (7 ATP, 14 NADPH); glutamina repõe o ciclo e dá NADPH; citrato sai para lipídios; HIF-1 é estabilizado na hipóxia e liga glicólise, PDK1 e VEGF; caquexia por consumo de glicose e TNF-α.",
    "ordem_logica": "O deck vai do fenômeno (o que é o efeito Warburg e que não é causado pela hipóxia) ao porquê (proliferar exige biomassa; a sinalização PI3K/AKT liga a captação de glicose), depois ao como no detalhe metabólico (glicose e glutamina, ATP/AMP/AMPK, destino do carbono, conta do palmitato, NADPH, citrato, nucleotídeos), e só então à progressão (heterogeneidade, estroma, ROS, adaptação) e ao HIF-1, que reforça o quadro quando a hipóxia chega; caquexia entra junto do consumo de glicose porque é a consequência sistêmica cobrada nas provas.",
    "clinica_e_tema": False, "motivo_clinica": "",
    "blocos": blocos, "itens": I,
    "laminas_sem_conteudo": {},
    "paginas_sem_conteudo": {"F61": {str(k): f"repete {v} (cópia da lâmina ou fala sem conteúdo novo)" for k, v in rep61.items()},
                             "F60": {str(k): f"repete {v} (cópia da lâmina ou fala sem conteúdo novo)" for k, v in rep60.items()}},
    "trechos": {"F14": "62-63", "F19": "24", "F28": "17", "F55": "14", "F57": "7", "F58": "7-8", "F59": "12", "F62": "12-13",
                "F71": "47-48", "F75": "585-588", "F76": "1133-1134, 1150"},
}
NL = "cadeia causal de um mecanismo (cada elo é um passo do porquê), não lista de itens a decorar"
for i in I:
    if i["id"] in ("L4","T10","L12","L17","L18","L19","L21","T44a","F60p24","F60p34","T66","P17","LV585","LV586","AL1133","AL1150"):
        i["nao_lista"] = NL
    if i["id"] == "L34":
        i["elementos"] = ["MDSC", "macrófagos", "Treg"]
EN = {'L6': ['glucose', 'amino acids', 'lipids', 'nucleotides'], 'L8': ['receptor tyrosine kinase', 'PI3K', 'AKT', 'GLUT1'], 'L9': ['pentose phosphate pathway', 'serine', 'lactate', 'glutamine'], 'L13': ['mTOR', 'autophagy', 'Warburg effect'], 'T24': ['acetyl-CoA carboxylase', 'HMG-CoA reductase', 'mTORC1', 'autophagy'], 'L15': ['fatty acids', 'nonessential amino acids', 'nucleotides'], 'L20': ['pentose phosphate pathway', 'malic enzyme', 'glutamate dehydrogenase'], 'L22': ['PI3K/AKT', 'PKM2', 'MYC', 'AMPK'], 'L23': ['glutamine', 'aspartate', 'glycine'], 'L25': ['VEGF angiogenesis', 'autophagy', 'extracellular matrix', 'TGF-beta epithelial-mesenchymal transition', 'HIF-1'], 'L27': ['antioxidant', 'plasticity', 'apoptosis'], 'L30': ['glycolysis', 'angiogenesis', 'erythropoiesis'], 'L33': ['LDHA', 'PDK1', 'BNIP3'], 'L34': ['MDSC', 'macrophages', 'Treg'], 'EX11': ['hexokinase', 'lactate dehydrogenase', 'citrate lyase', 'glutaminase'], 'P19': ['aerobic glycolysis', 'glutamine', 'pentose phosphate pathway', 'HIF-1'], 'P24': ['Warburg effect', 'TNF-alpha', 'insulin resistance', 'proteolysis'], 'P25': ['Warburg effect', 'TNF-alpha', 'ubiquitin-proteasome', 'insulin resistance']}
for i in I:
    if i["id"] in EN:
        i["elementos"] = EN[i["id"]]
(RUN / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(len(I), "itens")
