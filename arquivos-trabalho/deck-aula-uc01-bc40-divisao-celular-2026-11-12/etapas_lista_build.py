import json
# slides.pdf = Cella 1–73 (lâminas 1–73) + Ortis 1–78 (lâminas 74–151: Ortis n = lâmina 73+n). Ortis 79–147 (morte) → aula 41.
L={}
def l(ns,b,s,t,fora=''):
    for n in ns: L[n]=(b,s,t,fora)
O=lambda *ns: [73+n for n in ns]
# ── Cella
l([2,4],'B1','Crescimento celular = aumento da massa da célula; divisão (proliferação) celular = aumento do número de células','T3')
l([3],'B1','Na fase S cada cromossomo é duplicado em duas cromátides irmãs; na mitose elas se separam e a citocinese divide o citoplasma','T2')
l([5,6],'B1','Células se dividem no embrião e, no adulto, para repor células, fechar ferimentos e em situações patológicas; na homeostase divisão e morte celular estão em equilíbrio','T1')
l([8],'B1','O ciclo embrionário inicial alterna só S e M (sem G1 e G2, as células não crescem); o ciclo somático tem G1, S, G2 e M','T3')
l([9,10],'B1','Fases do ciclo: G1, S (replicação do DNA), G2 e M (mitose e citocinese); intérfase = G1+S+G2; G0 é a saída do ciclo a partir de G1','T4')
l([12,13],'B2','Modelos de estudo do ciclo (leveduras, Xenopus, células em cultura); mutantes cdc (cell-division cycle) de levedura param numa fase específica','T1')
l([14],'B2','Extrato de ovo de Xenopus com núcleo de espermatozoide faz ciclos mitóticos sem células (40–60 min)','T6')
l([15,16],'B2','BrdU, análogo da timidina, é incorporado ao DNA na fase S; detectado por anticorpo anti-BrdU marca as células que estavam replicando','T5')
l([17],'B2','Corantes de DNA (DAPI, Hoechst, iodeto de propídio) marcam a quantidade de DNA de cada célula','T1')
l([18,19],'B2','Citometria de fluxo com corante de DNA: pico de G1 (2n), S entre os picos, pico de G2/M (4n)','T6')
l([20],'B5','Ativação tudo-ou-nada garante que cada etapa se complete; a irreversibilidade garante o sentido único do ciclo','T1')
l([21,22],'B5','Checkpoints são vias de sinalização: G1/S (tamanho, fatores de crescimento/mitógenos, integridade do DNA, nutrientes), G2/M (replicação completa, danos no DNA, erros corrigidos) e do fuso (cromátides acopladas ao fuso)','T4')
l([23,30],'B3','Principais reguladores do ciclo: Cdks, ciclinas, CAKs (ativam Cdks), CKIs (inibem Cdks) e ligases de ubiquitina (APC/C e SCF)','T4')
l([24],'B3','Nobel de 2001 (Hartwell, Hunt e Nurse) pelos reguladores-chave do ciclo celular','T1',fora='não dado na aula: lâmina de curiosidade histórica, sem conteúdo a lembrar além dos reguladores (L23)')
l([25,26],'B4','Ativação da Cdk: precisa da ciclina e do fosfato ativador (CAK); um fosfato inibitório a desliga mesmo com ciclina; a fosfatase o remove','T2')
l([27],'B4','CKIs: família INK4 (p16, p15, p18, p19) inibe Cdk4/6; família Cip/Kip (p21, p27, p57) inibe complexos ciclina-Cdk formados','T3')
l([28],'B3','Ciclinas e Cdks de vertebrados: G1-Cdk = ciclina D + Cdk4/6; G1/S-Cdk = ciclina E + Cdk2; S-Cdk = ciclina A + Cdk2 (e Cdk1); M-Cdk = ciclina B + Cdk1','T4')
l([29,32],'B3','Os complexos ciclina-Cdk se sucedem como um timer: G1-Cdk, G1/S-Cdk, S-Cdk e M-Cdk acionam fases sucessivas','T2')
l([31],'B4','Sistema ubiquitina-proteassoma: a E3 ligase marca o substrato com ubiquitina (gasta ATP) e o proteassoma o degrada; DUBs removem ubiquitina','T2')
l([33],'B3','Os níveis de ciclina ativam as Cdks; a ciclina G1 não oscila como as outras, só é fosforilada e degradada quando a célula entra em G0, e seu acúmulo acompanha o crescimento','T1')
l([34,35],'B6','Em G1 inicial M-Cdk e S-Cdk estão inativas, há muita CKI e genes de ciclina reprimidos; mitógenos e nutrientes ativam a G1-Cdk','T1')
l([36,37],'B6','G1-Cdk fosforila Rb, que solta E2F; E2F transcreve genes da fase S e reforça a própria liberação por feedback positivo','T2')
l([38,39],'B6','E2F induz ciclinas G1/S e S; os feedbacks positivos tornam a ativação da S-Cdk abrupta (tudo-ou-nada)','T2')
l([40],'B6','Passado o checkpoint G1/S a entrada em S é irreversível: G1/S-Cdk inibe a APC/C (ciclinas acumulam) e a SCF degrada CKIs, liberando as Cdks','T2')
l([41],'B7','Cartum de abertura da replicação','T1',fora='não dado na aula: lâmina ilustrativa (desenho), sem conteúdo próprio')
l([42],'B7','A replicação precisa ser fiel e ocorrer uma só vez por ciclo; erros levam a mutações e amplificações gênicas','T1')
l([43,44,45,46],'B7','O pré-RC só se liga às origens em G1, com as Cdks inativas (DNA licenciado); a S-Cdk dispara a replicação e a atividade alta de Cdk impede novo pré-RC: cada cromossomo duplica uma vez por ciclo','T2')
l([47],'B7','Falha na formação do pré-RC leva a cromossomos anormais (instabilidade genômica)','T6')
l([48,49],'B8','Na entrada em M a expressão de M-ciclina sobe ao longo de G2 e S','T1')
l([50,51,52],'B8','M-Cdk é mantida inativa por Wee1 (fosfato inibitório) até a Cdc25 removê-lo; a M-Cdk ativa ativa a Cdc25 e inibe Wee1 (feedback positivo)','T2')
l([53],'B8','A ativação da M-Cdk é abrupta (gatilho): a ciclina M sobe aos poucos, mas a atividade dispara de uma vez','T6')
l([54],'B8','Erros ou dano no DNA inibem a Cdc25 e ativam Wee1, mantendo a M-Cdk inativa (checkpoint G2/M)','T2')
l([55,56],'B8','M-Cdk ativa: inibe o pré-RC, fosforila poro e laminas (envelope se desmonta), condensa cromossomos, monta o fuso, rearranja actina e ativa a APC/C','T4')
l([57],'B9','Fuso mitótico: microtúbulos do cinetocoro, interpolares e astrais; coesinas mantêm as cromátides irmãs unidas até a anáfase','T6')
l([58],'B9','Motores do fuso: dineína nos polos, cinesina-5 afasta polos nos interpolares, cinesina-14 e cinesinas 4/10 nos cromossomos','T6')
l([59],'B9','Checkpoint metáfase-anáfase: a APC/C só age com cromossomos alinhados e cromátides acopladas ao fuso','T1')
l([60],'B9','APC/C ubiquitina a securina; a separase liberada cliva a coesina e as cromátides se separam (anáfase)','T2')
l([61],'B10','Prófase: cromossomos condensados, microtúbulos se polimerizam a partir dos centrossomos, lâmina nuclear se solubiliza e o envelope se desmonta','T4')
l([62],'B10','Prometáfase: envelope desfeito, cromossomos se ligam ao fuso pelo cinetocoro','T4')
l([63],'B10','Metáfase: cromossomos alinhados na placa metafásica (região equatorial)','T4')
l([64],'B10','Anáfase: separação das cromátides irmãs, microtúbulos do cinetocoro encurtam (A) e polos se afastam (B)','T4')
l([65],'B10','Telófase: envelope nuclear reaparece e a cromatina se descondensa','T4')
l([66],'B10','Citocinese por anel contrátil de actina e miosina II','T6')
l([67],'B10','Anáfase deficiente gera células filhas com número errado de cromossomos (aneuploidia)','T6')
l([68,69],'B11','p53, guardião do genoma: dano ao DNA (UV, radiação, falta de nucleotídeos, oncogenes, hipóxia) ativa p53 → parada do ciclo e reparo, ou, se irreparável, parada irreversível ou morte celular','T2')
l([70],'B11e','TP53 está mutado em grande parte dos tumores (ovário, esôfago, colorretal, cabeça e pescoço…)','T7')
l([71],'B11e','Reguladores mestres alterados em câncer: Ras, Myc, Rb e p53','T7')
l([72],'B11e','Alterações do ciclo em tumores: Rb, ciclinas D e E, p16, p27 e CDK4/6 alterados em grande parte dos tumores','T7',fora='não dado na aula: tabela de frequências por tumor, só ilustra L71 (Rb, ciclinas e CKIs); clínica fora do básico')
# ── Ortis (lâmina = 73 + n)
l(O(4,5),'B1','Toda célula vem de outra (Virchow); dividir exige duplicar o conteúdo, repartir e separar, e coordenar a maquinaria','T1')
l(O(6,7,8,9),'B10','Mitose em 5 fases ao microscópio (prófase, prometáfase, metáfase, anáfase, telófase) mais citocinese; cromátides irmãs duplicadas em S são segregadas para dois núcleos-filhos idênticos','T4')
l(O(10),'B1','Ciclo eucariótico em quatro fases: S = síntese, G = gap (intervalo)','T4')
l(O(11),'B1','Em célula de mamífero a mitose dura ~1 h e a intérfase ~23 h; o tempo do ciclo varia','T5')
l(O(12),'B1','Clivagem do embrião de sapo: o ovo divide sem crescer','T3')
l(O(13),'B1','Duração do ciclo: embrião de sapo 30 min, levedura 1,5–3 h, epitélio intestinal ~12 h, fibroblasto ~20 h, hepatócito ~1 ano','T5')
l(O(14,15),'B3','Citoplasma de célula em fase M injetado num ovócito o leva à fase M (fuso detectado); da intérfase não','T6')
l(O(16),'B3','O fator promotor da maturação (MPF = M-Cdk) é ativado ciclicamente e conservado na evolução: Cdk humana funciona em levedura','T1')
l(O(17,18),'B3','Progressão pelo ciclo depende de proteína-cinases dependentes de ciclinas (Cdks); complexo ciclina-Cdk','T1')
l(O(19,23,24,25),'B3','Acúmulo e destruição (ubiquitinação) das ciclinas regulam a atividade das Cdks','T2')
l(O(20,21,22),'B4','Regulação da Cdk: Wee1 põe fosfato inibitório, CAK fosfato ativador, Cdc25 remove o inibitório; retroalimentação positiva','T2')
l(O(26),'B3','Tabela ciclina-Cdk: G1-Cdk ciclina D + Cdk4/6; G1/S-Cdk ciclina E + Cdk2; S-Cdk ciclina A + Cdk2; M-Cdk ciclina B + Cdk1 (Cdc2)','T4')
l(O(27),'B5','Pontos de verificação: G1 (DNA danificado, meio desfavorável), S/G2 (DNA danificado ou não replicado), M (cromossomo mal ligado ao fuso); os freios mais conhecidos são as CKIs','T4')
l(O(28),'B4','p27 (CKI) se liga ao complexo G1/S-Cdk e o inativa','T1')
l(O(29),'B11','Dano no DNA estabiliza p53, que induz p21 (CKI); p21 inibe G1/S-Cdk e S-Cdk e trava o ciclo em G1; p53 mutado em metade dos cânceres','T2')
l(O(30,33),'B5','Três pontos de verificação: entrar em S (meio favorável?), entrar em mitose (DNA replicado e reparado?), separar cromossomos (todos ligados ao fuso?)','T4')
l(O(31,32),'B6','A ativação da G1/S-Cdk inicia a entrada no ciclo','T1')
l(O(34),'B6','Mitógenos liberam freios: ciclina D-Cdk4/6 e ciclina E-Cdk2 fosforilam Rb, que solta E2F','T2')
l(O(35,36),'B7','Em G1 o ORC na origem recruta Cdc6 e forma o complexo pré-replicativo (origens, telômero e centrômero no cromossomo)','T2')
l(O(37,38,39),'B7','S-Cdk aciona a replicação e fosforila Cdc6, que é degradado: a replicação ocorre só uma vez','T2')
l(O(40),'B7','Coesinas (anéis) mantêm as cromátides irmãs unidas','T3')
l(O(41),'B7','O centrossomo se duplica a partir de G1/S, sob G1/S-Cdk e S-Cdk','T1')
l(O(42,43),'B5','Ponto de verificação em G2: DNA todo replicado e danos reparados antes da mitose','T1')
l(O(44,45,46),'B8','A ativação da M-Cdk ocasiona todos os eventos iniciais da mitose','T1')
l(O(47,48,49,50),'B8','M-Cdk ativa a reunião de condensinas ao DNA; condensinas compactam cada cromátide','T3')
l(O(51,52,53),'B8','M-Cdk fosforila proteínas da membrana nuclear (laminas, poros); o envelope se rompe na prometáfase','T2')
l(O(54,55,56,57,58,59),'B9','Ponto de checagem em M: todos os cromossomos ligados ao fuso? Se sim, APC/C degrada securina, separase cliva coesina; se não, a anáfase espera','T2')
l(O(60,61),'B9','APC/C (complexo promotor da anáfase) adiciona ubiquitina à M-ciclina, inativando a M-Cdk','T2')
l(O(62),'B10','Com a queda da M-Cdk as proteínas da membrana nuclear são desfosforiladas e o envelope se remonta (telófase)','T2')
l(O(63,64),'B7','APC/C inibe Cdks no fim de M e início de G1, permitindo a montagem dos pré-RCs nas células filhas','T2')
l(O(65,66,67),'B12','Nem toda célula está sempre ciclando: células podem desmontar o sistema de controle e sair para G0 (ex.: neurônios); o ponto de restrição depende de fatores de crescimento','T1')
l(O(68),'B12','Células nervosas na tabela de duração do ciclo: não se dividem','T1')
l(O(69),'B12','Três sinais extracelulares: mitógenos (divisão), fatores de crescimento (crescimento: mais síntese e menos degradação de proteína) e fatores de sobrevivência (suprimem apoptose)','T3')
l(O(70,71),'B12','Mitógenos ativam vias que liberam freios de G1 para S; a fosforilação de Rb desencadeia os eventos de G1 e a progressão para S','T2')
l(O(72),'B12','Exemplos de mitógenos: PDGF, FGF, HGF','T5')
l(O(73,74),'B12','Fatores de crescimento estimulam a célula a crescer; crescimento de um órgão depende de crescimento e divisão celular','T1')
l(O(75),'B12','Alguns fatores (PDGF) atuam como mitógeno e fator de crescimento; também mantêm o tamanho após divisões e participam da diferenciação','T1')
l(O(76),'B12','Neurônios precisam de fator de sobrevivência das células-alvo para evitar apoptose: a morte ajusta o número de neurônios ao de alvos','T6')
l(O(77),'B2','Histograma de número de células por quantidade relativa de DNA: pico A = G1 (2n), pico B = G2/M (4n)','T6')
sem={'1':'capa (Cella)','7':'vídeo do embrião de Xenopus (link)','11':'título da seção (como se estuda)','73':'bibliografia (Cella)',
     str(73+1):'capa (Ortis)',str(73+2):'bibliografia (Ortis)',str(73+3):'sumário (Ortis)',str(73+78):'intervalo (Ortis)'}
itens=[]
for n in range(1,152):
    if str(n) in sem: continue
    b,s,t,fora=L[n]; itens.append(dict(id=f'L{n}',fonte='lamina',ref=str(n),bloco=b,saber=s,tipo=t,fora=fora))
def it(i,f,ref,arq,b,s,t,fora=''): itens.append(dict(id=i,fonte=f,ref=ref,arquivo=arq,bloco=b,saber=s,tipo=t,fora=fora))
# ── banco (P3 Biocel)
it('Q0294','prova','q-0294','banco','B1','Célula humana: 46 cromátides em G1 e 92 na metáfase (46 cromossomos com duas cromátides cada)','T5')
it('Q0295','prova','q-0295','banco','B2','Histograma de iodeto de propídio: A = G1, B = S, C = G2/M','T6')
it('Q0296','prova','q-0296','banco','B2','Doxorrubicina aumenta o pico sub-G1 = células mortas (apoptose, DNA fragmentado)','T6',fora='outra aula: 41 Morte celular (pico sub-G1 de apoptose); a citometria do ciclo está em Q0295')
it('Q0297','prova','q-0297','banco','B3','Cdk4/6 + ciclina D em G1, Cdk2 + ciclina E em G1/S, Cdk2 + ciclina A em S, Cdk1 + ciclina B em M','T4')
it('Q0298','prova','q-0298','banco','B2','Ki67 marca células em ciclo (todas as fases menos G0); Ki67 maior depois do tratamento = tratamento sem efeito antiproliferativo','T1')
it('Q0299','prova','q-0299','banco','B11e','Para explicar tumor que não responde: investigar MDM2, p16 (CDKN2A), ciclinas e p53','T7')
it('Q0300','prova','q-0300','banco','B11e','Venetoclax inibe BCL-2 e libera apoptose mitocondrial independente de p53','T7',fora='outra aula: 41 Morte celular (BCL-2 e via mitocondrial)')
it('Q0301','prova','q-0301','banco','B11e','HPV16/18: E7 inativa Rb (atividade cai), E2F livre (sobe) e p16 sobe; E6 degrada p53','T7')
it('Q0303','prova','q-0303','banco','B11e','p53 selvagem sem resposta: perda de p14ARF ou amplificação de MDM2 (MDM2 degrada p53; p14ARF sequestra MDM2)','T7')
it('Q0333','prova','q-0333','banco','B10','O anel contrátil da citocinese é de actina e miosina II, não de dineína','T6')
it('F14-1','prova','P1 composta 2021 Q26','F14','B10','Citocinese: anel contrátil de actina e miosina (afirmação com dineína é falsa); microtúbulos posicionam o anel','T6')
it('F58-1','prova','P3 Biocel (págs. 2–5)','F58','B2','Mesmas questões do banco: citometria, Ki67, HPV (q-0295 a q-0301)','T6')
# ── apostilas NEBLI
it('F2-1','apostila','Apostila Ortis §2.1','F2','B4','Três interruptores da Cdk: ciclina presente, fosforilação ativadora (CAK) ou inibitória (Wee1/Myt1, removida por Cdc25) e CKIs','T4')
it('F2-2','apostila','Apostila Ortis §2.2','F2','B11','Dano ativa ATM/ATR, que fosforila e estabiliza p53; p53 transcreve p21; reparável → ciclo retoma; irreparável → apoptose','T2')
it('F2-3','apostila','Apostila Ortis §2.4','F2','B9','APC/C não puxa cromossomo: é ubiquitina-ligase que destrói securina e ciclina B; quem separa é o fuso','T3')
it('F2-4','apostila','Apostila Ortis §3.1','F2','B6','Ponto de restrição em G1: antes dele a célula pode voltar a G0; depois completa o ciclo sem sinais externos','T1')
it('F2-5','apostila','Apostila Ortis §3.3','F2','B12','G0 = sistema de controle desmontado (neurônio, cardiomiócito adulto) × parada em checkpoint = maquinaria montada à espera','T3')
it('F3-1','apostila','Apostila Cella §1.1','F3','B1','Crescimento e divisão podem se desacoplar: hepatócito cresce sem dividir, embrião divide sem crescer','T3')
it('F3-2','apostila','Apostila Cella §1.3','F3','B2','Mutantes cdc de levedura (Hartwell): cdc28 = Cdk1; cdc25 para na entrada em mitose','T1')
it('F3-3','apostila','Apostila Cella §2.1','F3','B3','A ciclina ativa a Cdk e direciona seus substratos; a Cdk é a enzima, a ciclina o cofator','T3')
it('F3-4','apostila','Apostila Cella §2.3','F3','B4','SCF degrada CKIs (p27) e ciclina G1/S em G1/S e S; APC/C (Cdc20) degrada securina e ciclina B em M; APC/C-Cdh1 mantém G1 sem ciclina mitótica','T3')
it('F3-5','apostila','Apostila Cella §3.1','F3','B11e','Retinoblastoma e a hipótese dos dois eventos (Knudson): Rb é o protótipo do gene supressor de tumor','T7',fora='não dado na aula: Knudson e o retinoblastoma familiar não estão nas lâminas; Rb como freio de E2F está em L36')
it('F3-6','apostila','Apostila Cella §3.4','F3','B11','p53 normalmente é degradada via MDM2; ATM/ATR fosforilam p53, MDM2 solta, p53 sobe e transcreve p21 (parada), GADD45 (reparo) ou BAX/PUMA (apoptose); p53 não repara','T2')
it('F3-7','apostila','Apostila Cella §3.3','F3','B9','Taxol (estabiliza) e vinca (desestabiliza) microtúbulos: o SAC segura a célula em mitose','T7',fora='não dado na aula: quimioterápicos não estão nas lâminas da aula (farmacologia fica na UC19)')
# ── resumos
it('F57-1','resumo','Resumo veteranos P3 p28–29','F57','B5','Três pontos de verificação (G1: meio favorável; G2: replicação completa e reparo; M: cromossomos ligados ao fuso); sem meio favorável a célula vai para G0','T4')
it('F57-2','resumo','Resumo veteranos P3 p30','F57','B3','Ciclinas não têm atividade enzimática; a degradação da ciclina B pela APC/C promove a anáfase e tira a célula da mitose','T2')
it('F57-3','resumo','Resumo veteranos P3 p31','F57','B7','Cdc6 sobe em G1 e se liga ao ORC formando o pré-RC; S-Cdk fosforila Cdc6, que se dissocia e é degradado','T2')
it('F57-4','resumo','Resumo veteranos P3 p32','F57','B8','Coesinas circundam as duas cromátides irmãs; condensinas circundam cada cromátide individualmente','T3')
it('F57-5','resumo','Resumo veteranos P3 p32','F57','B8','Cada M-Cdk ativa fosforila mais Cdc25, que ativa mais M-Cdk','T2')
it('F57-6','resumo','Resumo veteranos P3 p33','F57','B11e','Proto-oncogene → oncogene por mutação, amplificação ou rearranjo (efeito dominante); supressores de tumor (p53) exigem perda das duas cópias','T7',fora='não dado na aula: oncogenes e two-hit não estão nas lâminas; o exemplo de Ras/Myc/Rb/p53 está em L71')
it('F45-1','resumo','Resumo manuscrito P2 p50–51','F45','B5','Checkpoints G1, G2 e M; principais reguladores: Cdks, ciclinas, CAKs, CKIs e ligases de ubiquitina (APC/C e SCF)','T4')
it('F45-2','resumo','Resumo manuscrito P2 p53','F45','B5','Regra do tudo-ou-nada (cada etapa completa) e da irreversibilidade (sentido único)','T1')
# ── livro
it('LV1','livro','Alberts Fund. cap. 18 Conceitos essenciais','F66','B3','O sistema de controle depende de cinases com subunidade reguladora (ciclina) e catalítica (Cdk), ativadas por ciclina e por fosforilação/desfosforilação','T2')
it('LV2','livro','Alberts Fund. cap. 18 Conceitos essenciais','F66','B7','A S-Cdk inicia a replicação e garante cópia única; pontos de verificação em G1, S e G2 impedem replicar DNA danificado','T1')
it('LV3','livro','Alberts Fund. cap. 18 Conceitos essenciais','F66','B9','Microtúbulos se ligam ao cinetocoro no centrômero de cada cromátide; a separação repentina das cromátides permite puxá-las aos polos','T2')
it('LV4','livro','Alberts Fund. cap. 18 Conceitos essenciais','F66','B10','Nas células animais a citocinese é feita por anel contrátil de actina e miosina no meio do fuso; o Golgi se fragmenta para dividir-se igualmente','T1')
d=dict(
 o_que_a_aula_ensina='O ciclo celular e seu controle: crescimento × proliferação, fases G1/S/G2/M e G0, como se estuda (BrdU, citometria, mutantes cdc), o motor ciclina-Cdk e sua regulação (CAK, Wee1, Cdc25, CKIs, ubiquitina com SCF e APC/C), checkpoints e tudo-ou-nada, ponto de restrição Rb/E2F com mitógenos, replicação única (pré-RC), entrada em M (M-Cdk, condensinas, envelope), metáfase-anáfase (SAC, APC/C, securina, separase, coesina), fases da mitose e citocinese, p53 e dano ao DNA, sinais extracelulares (mitógenos, fatores de crescimento e de sobrevivência).',
 onde_se_encaixa='Fecha a Biologia Celular da P3 depois do Núcleo interfásico (38), apoiada na Replicação (Biologia Molecular 21); a morte celular vai para a 41.',
 o_que_lembrar='Massa × número; 4 fases + G0; 2n/4n na citometria; 46 e 92 cromátides; D-Cdk4/6, E-Cdk2, A-Cdk2, B-Cdk1; CAK ativa, Wee1 inibe, Cdc25 libera; INK4 × Cip/Kip; SCF × APC/C; Rb segura E2F; pré-RC só em G1; coesina × condensina; securina-separase; actina-miosina na citocinese; p53 → p21; MDM2 e p14ARF; HPV E6/E7; mitógeno × fator de crescimento × sobrevivência.',
 clinica_e_tema=False, motivo_clinica='',
 blocos=[dict(id='B1',laminas=[2,10],papel='principio',titulo='Crescimento, proliferação e fases do ciclo'),
  dict(id='B2',laminas=[11,19],papel='principio',titulo='Como se estuda o ciclo'),
  dict(id='B3',laminas=[23,33],papel='principio',titulo='Motor ciclina-Cdk'),
  dict(id='B4',laminas=[25,31],papel='principio',titulo='Controle fino da Cdk e degradação'),
  dict(id='B5',laminas=[20,22],papel='principio',titulo='Tudo-ou-nada e checkpoints'),
  dict(id='B6',laminas=[34,40],papel='principio',titulo='G1 e ponto de restrição (Rb/E2F)'),
  dict(id='B7',laminas=[41,48],papel='principio',titulo='Fase S: replicar uma vez'),
  dict(id='B8',laminas=[49,56],papel='principio',titulo='Entrada em M (M-Cdk)'),
  dict(id='B9',laminas=[57,60],papel='principio',titulo='Metáfase-anáfase: SAC, APC/C, separase'),
  dict(id='B10',laminas=[61,67],papel='principio',titulo='Fases da mitose e citocinese'),
  dict(id='B11',laminas=[68,69],papel='principio',titulo='p53 e dano ao DNA'),
  dict(id='B11e',laminas=[70,72],papel='exemplo',titulo='Exemplo: ciclo e câncer (TP53, Rb, HPV, MDM2)',ilustra='B11'),
  dict(id='B12',laminas=[138,150],papel='principio',titulo='G0 e sinais extracelulares')],
 itens=itens, laminas_sem_conteudo=sem)
json.dump(d,open('lista.json','w'),ensure_ascii=False,indent=1)
print(len(itens), sum(1 for i in itens if i['fora']))
