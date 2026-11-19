# Gera lista.json (versão 2) da aula UC02 Histologia 04 Células do sangue (98 lâminas) + aula extra Noções de Hematopoese (F41, 59 lâminas).
import json
from pathlib import Path

R = Path(__file__).parent
itens = []


def it(id, fonte, ref, bloco, tipo, saber, porque="", arquivo=None, fora="", paginas=None):
    d = {"id": id, "fonte": fonte, "ref": ref, "bloco": bloco, "tipo": tipo, "saber": saber, "porque": porque, "fora": fora}
    if arquivo:
        d["arquivo"] = arquivo
    if paginas:
        d["paginas"] = paginas
    itens.append(d)


def L(n, b, t, s, q="", fora=""):
    it(f"L{n}", "lamina", str(n), b, t, s, q, fora=fora)


def H(n, b, t, s, q="", fora=""):
    it(f"F41p{n}", "apostila", f"Noções de Hematopoese, lâmina {n}", b, t, s, q, arquivo="F41", paginas=[n], fora=fora)


blocos = [
    {"id": "B1", "laminas": [4, 11], "papel": "principio", "titulo": "Sangue: definição, funções, hematócrito e plasma"},
    {"id": "B2", "laminas": [12, 19], "papel": "principio", "titulo": "Coagulação e soro × plasma"},
    {"id": "B3", "laminas": [20, 24], "papel": "principio", "titulo": "Esfregaço, coloração e contagens"},
    {"id": "B4", "laminas": [25, 36], "papel": "principio", "titulo": "Hemácias"},
    {"id": "B5", "laminas": [37, 41], "papel": "principio", "titulo": "Leucócitos: classificação"},
    {"id": "B6", "laminas": [42, 53], "papel": "principio", "titulo": "Neutrófilos"},
    {"id": "B7", "laminas": [54, 60], "papel": "principio", "titulo": "Eosinófilos"},
    {"id": "B8", "laminas": [61, 69], "papel": "principio", "titulo": "Basófilos"},
    {"id": "B9", "laminas": [70, 78], "papel": "principio", "titulo": "Linfócitos"},
    {"id": "B10", "laminas": [79, 83], "papel": "principio", "titulo": "Monócitos"},
    {"id": "B11", "laminas": [84, 90], "papel": "principio", "titulo": "Plaquetas"},
    {"id": "B12", "laminas": [91, 98], "papel": "resumo", "titulo": "Medula óssea, leucocitose e questões"},
    {"id": "B13", "laminas": [99, 120], "papel": "principio", "titulo": "Hematopoese: conceito, sítios e medula (F41 p. 1–25)"},
    {"id": "B14", "laminas": [121, 140], "papel": "principio", "titulo": "Hematopoese: regulação, fatores de crescimento e de transcrição (F41 p. 26–47)"},
    {"id": "B15", "laminas": [141, 160], "papel": "principio", "titulo": "Hematopoese: maturação das linhagens (F41 p. 48–59)"},
]
SEM = {"1": "capa", "2": "capa (figura)", "3": "bibliografia (referência declarada: Junqueira caps. 12 e 13)", "4": "definição de tecido, sem conteúdo do sangue",
       "7": "repete L5 e L8 (composição)", "9": "repete L8 (hemácias são 99% das células)", "14": "cascata de coagulação em inglês, além da histologia (bioquímica e fisiologia; o essencial entra em L12–L13)",
       "15": "título (plasma × soro)", "17": "figura de tubos, repete L16", "18": "figura sem texto", "19": "repete L14",
       "20": "título (células)", "22": "repete L21", "25": "título (hemácias)", "27": "lâmina vazia", "30": "repete L28–L29",
       "36": "tabela de produtos e funções; cada linha entra no bloco de cada célula", "37": "repete L38", "39": "esquema que repete L38 e L40",
       "43": "repete L42", "44": "repete L42 (bastonete entra no item L42)", "45": "repete L42 e L46", "47": "repete L48", "50": "repete L51",
       "52": "figura sem texto", "53": "repete L36", "54": "lâmina vazia", "55": "título (eosinófilos)", "57": "repete L56 (texto de neutrófilo copiado)",
       "59": "figura sem texto", "60": "repete L36", "61": "repete L24", "62": "repete L24 (basófilos menos numerosos)", "65": "figura sem texto",
       "66": "lâmina vazia", "67": "figura sem texto", "69": "repete L36", "70": "lâmina vazia", "72": "repete L24", "74": "repete L73 com citoplasma (entra no item L73)",
       "76": "repete L75", "78": "repete L36", "81": "repete L36", "83": "repete L24", "85": "figura sem texto", "88": "repete L87 (coagulação)",
       "89": "figura do coágulo, entra no item L87", "90": "repete L36", "93": "resumo: repete L10–L24", "94": "resumo em figura", "96": "lâmina vazia", "97": "lâmina vazia", "98": "lâmina vazia"}

L(5, "B1", "T1", "Sangue é tecido conjuntivo que circula num compartimento fechado, movido pelas contrações do coração; é 7 a 8% do peso corporal",
  "Células suspensas numa matriz líquida, o plasma, fazem dele um conjuntivo especializado")
L(6, "B1", "T4", "Funções do sangue: transporte de O2, nutrientes, CO2 e resíduos; hormônios; células e agentes de defesa; homeostase (tampão, coagulação, temperatura)",
  "Por circular por todo o corpo, o sangue liga órgãos distantes e redistribui calor e solutos")
L(8, "B1", "T1", "Hematócrito: fração do volume ocupada pelas hemácias depois de centrifugar sangue com anticoagulante (homens 39–50%, mulheres 35–45%); leucócitos e plaquetas formam a camada fina acima",
  "As hemácias são as mais densas e numerosas, então sedimentam no fundo e definem o hematócrito")
L(10, "B1", "T4", "Plasma: 90% água, 7% proteínas, 1% sais, 2% compostos orgânicos; mantém pH e osmolaridade", "A composição do plasma reflete a do líquido extracelular")
L(11, "B1", "T4", "Proteínas do plasma: albumina (pressão osmótica), globulinas (gamaglobulinas = anticorpos), lipoproteínas, protrombina e fibrinogênio (coagulação)",
  "Cada classe tem uma função: a albumina segura água no vaso, o fibrinogênio vira fibrina")
L(12, "B2", "T2", "Coagulação: a protrombina vira trombina, que converte fibrinogênio em fibrina; a rede de fibrina prende hemácias e plaquetas", "A cascata termina num polímero insolúvel que fecha o vaso")
L(13, "B2", "T1", "Monômeros de fibrina polimerizam formando a rede do coágulo", "O fibrinogênio solúvel vira polímero insolúvel")
L(16, "B2", "T3", "Soro é o plasma sem os fatores de coagulação (fibrinogênio e protrombina), obtido do sangue que coagulou sem anticoagulante",
  "No tubo sem anticoagulante o fibrinogênio é gasto no coágulo, então o líquido que sobra não tem fibrinogênio")
L(21, "B3", "T1", "Células do sangue são examinadas em esfregaço: uma gota espalhada numa lâmina, com as células separadas", "Espalhar a gota deixa as células em camada única")
L(23, "B3", "T1", "Corantes de Romanowsky (Leishman, Wright, Giemsa): eosina cora estruturas acidófilas de rosa, azul de metileno as basófilas de azul e os azures as azurófilas de púrpura",
  "Cada estrutura toma o corante de carga oposta à sua")
L(24, "B3", "T4", "Contagens: hemácias 4–5,4 milhões/µL (mulher) e 4,6–6 (homem); leucócitos 3,5–10,5 mil; neutrófilos 50–70%, linfócitos ~25%, monócitos ~8%, eosinófilos 1–4%, basófilos <1%; plaquetas 150–450 mil",
  "A ordem de abundância dos leucócitos ajuda a reconhecer o esfregaço e a ler o hemograma")
L(26, "B4", "T1", "Hemácias são anucleadas e sem organelas: só membrana, citoesqueleto, hemoglobina e enzimas glicolíticas", "Sem mitocôndrias, a energia vem da glicólise anaeróbia")
L(28, "B4", "T1", "Hemácia em disco bicôncavo, ~7,5 µm, usada como régua histológica", "A forma bicôncava aumenta a superfície em relação ao volume e facilita as trocas")
L(29, "B4", "T1", "A forma é mantida por proteínas do citoesqueleto ligadas à membrana (espectrina, anquirina, actina, banda 3); defeito delas causa esferocitose e eliptocitose hereditárias",
  "Sem a rede de espectrina a membrana perde a forma bicôncava e a hemácia vira esfera frágil")
L(31, "B4", "T1", "Hemoglobina transporta O2 (oxi-hemoglobina) e CO2 (carbamino-hemoglobina); a riqueza em hemoglobina, proteína básica, torna a hemácia acidófila",
  "Uma proteína básica toma eosina")
L(32, "B4", "T2", "Hemácias vivem ~120 dias e são digeridas pelos macrófagos, sobretudo no baço; anemia = menos hemácias ou hemoglobina (hemorragia, produção insuficiente, destruição acelerada)",
  "Sem núcleo a célula não renova enzimas, envelhece e é retirada")
L(33, "B4", "T2", "Maturação eritroide: proeritroblasto → eritroblasto basófilo → policromático → ortocromático (núcleo picnótico) → reticulócito → hemácia; mitoses só nos primeiros estágios",
  "O citoplasma vai de basófilo (RNA) a acidófilo (hemoglobina) enquanto o núcleo encolhe e sai")
L(34, "B4", "T1", "Hemácia consome glicose; a hemoglobina glicada (HbA1c) reflete a glicemia dos últimos meses", "A glicose liga-se à hemoglobina durante toda a vida da hemácia")
L(35, "B4", "T5", "Sistemas de grupos sanguíneos ABO e Rh", "", fora="outra aula: grupos sanguíneos são da imunologia (UC03); a lâmina só cita o título")
L(38, "B5", "T3", "Leucócitos defendem contra infecções e são atraídos por quimiotaxia; granulócitos (grânulos específicos, núcleo irregular) × agranulócitos (sem grânulos específicos, núcleo regular)",
  "A presença de grânulos específicos separa as duas classes")
L(40, "B5", "T4", "Granulócitos: neutrófilo, eosinófilo, basófilo; agranulócitos: monócito, linfócito; 6.000–10.000/µL; alguns linfócitos vivem anos",
  "O tipo de grânulo dá o nome a cada granulócito")
L(41, "B5", "T3", "Inflamação aguda é marcada por neutrófilos; a crônica por linfócitos", "Os neutrófilos chegam primeiro; os linfócitos sustentam a resposta prolongada")
L(42, "B6", "T1", "Neutrófilos são os leucócitos mais numerosos; núcleo com 2 a 5 lóbulos; o jovem tem núcleo em bastonete; na mulher, o corpúsculo de Barr (X inativo) aparece como baqueta",
  "Os lóbulos aumentam com a idade da célula; o X inativo condensado forma o apêndice")
L(46, "B6", "T4", "Três tipos de grânulo no neutrófilo: específicos (menores, numerosos, enzimas e peptídeos antimicrobianos), azurófilos (maiores, lisossomos) e terciários (fosfatases, metaloproteinases); NADPH oxidase gera radicais",
  "Os lisossomos digerem o que foi fagocitado e a NADPH oxidase mata com espécies reativas de oxigênio")
L(48, "B6", "T2", "Neutrófilos são móveis: deixam a circulação e migram para o conjuntivo atraídos por interleucinas e TNF", "Citocinas do tecido lesado chamam e ativam a migração")
L(49, "B6", "T1", "Diapedese é a saída ativa dos leucócitos entre as células endoteliais; homing é o endereçamento a um tecido", "Movimentos ameboides passam a célula pela parede da vênula")
L(51, "B6", "T1", "Neutrófilos são fagócitos ativos que reconhecem bactérias por receptores de superfície", "Primeira linha de defesa contra bactérias e fungos")
L(56, "B7", "T1", "Eosinófilo: núcleo bilobulado e grânulos grandes ovoides acidófilos (corados pela eosina); específicos com enzimas próprias e azurófilos lisossomos",
  "A proteína básica principal do grânulo é rica em arginina e toma eosina")
L(58, "B7", "T1", "Eosinófilos atuam em alergias, parasitoses por helmintos e inflamação crônica; modulam mediadores inflamatórios; aumentam em alergia e parasitose",
  "Os grânulos liberam proteínas tóxicas ao parasita e fagocitam complexos antígeno-anticorpo")
L(63, "B8", "T1", "Basófilo: núcleo volumoso, retorcido, bilobado; grânulos grandes basófilos que encobrem o núcleo; menos de 1% dos leucócitos",
  "Grânulos de heparina sulfatada tomam corante básico e escondem o núcleo")
L(64, "B8", "T1", "Basófilos, como mastócitos, têm receptores de IgE e liberam histamina nas reações alérgicas; basofilia em hipersensibilidade, viroses e inflamação crônica",
  "A ligação do antígeno à IgE da superfície dispara a liberação dos grânulos")
L(68, "B8", "T3", "A função do basófilo é próxima à do mastócito: ativado por IgE, libera agentes vasoativos (hipersensibilidade, anafilaxia); são células de origens diferentes",
  "Mesma função, precursores diferentes na medula")
L(71, "B9", "T1", "Linfócitos são as principais células funcionais do sistema imune", "Reconhecem moléculas estranhas e respondem por anticorpos ou por citotoxicidade")
L(73, "B9", "T1", "Linfócito: núcleo esférico (às vezes com chanfradura) ocupando quase toda a célula, citoplasma escasso de discreta basofilia; o pequeno tem o tamanho de uma hemácia; vive de dias a anos",
  "Cromatina condensada e pouco citoplasma deixam um anel azul fino em volta do núcleo escuro")
L(75, "B9", "T4", "Três tipos de linfócito: T, B e NK, distintos pelas moléculas de superfície; T citotóxico, helper e outros", "Na lâmina são iguais; só os marcadores os separam")
L(77, "B9", "T4", "B produz imunoglobulinas (10–15%); CD4 ajuda B e ativa macrófagos (50–60%); CD8 faz lise celular (20–25%); NK faz lise sem estímulo prévio (~10%)",
  "Cada subtipo tem uma tarefa na resposta imune")
L(79, "B10", "T1", "Monócito: núcleo ovoide, em rim ou U, excêntrico, cromatina frouxa e clara; citoplasma basófilo abundante com grânulos azurófilos finos",
  "Cromatina frouxa por não ser célula terminal")
L(80, "B10", "T2", "Monócitos são precursores do sistema fagocitário mononuclear: circulam brevemente e, no tecido, viram macrófagos, apresentadores de antígeno e fagócitos mais eficientes que os neutrófilos",
  "O monócito não é célula terminal: termina a diferenciação no tecido")
L(82, "B10", "T1", "Monócitos são os maiores leucócitos no esfregaço", "15 a 22 µm, cabem mais de duas hemácias")
L(84, "B11", "T1", "Plaquetas (trombócitos) são fragmentos citoplasmáticos anucleados, limitados por membrana, derivados dos megacariócitos", "Um megacariócito poliploide fragmenta o citoplasma dentro do sinusoide")
L(86, "B11", "T1", "Plaquetas vivem 10–12 dias; microtúbulos e microfilamentos regulam a forma", "Feixe marginal de microtúbulos mantém o disco; actina e miosina retraem o coágulo")
L(87, "B11", "T2", "Plaquetas vigiam os vasos, formam o tampão (agregação primária) e o coágulo e ajudam a reparar o tecido lesado", "Aderem ao colágeno exposto e liberam ADP, que recruta mais plaquetas")
L(91, "B12", "T1", "Medula óssea vermelha nas cavidades dos ossos longos jovens e do osso esponjoso; a medula inativa é rica em adipócitos (amarela)", "Com a idade a medula vermelha é substituída por gordura")
L(92, "B12", "T3", "Leucocitose = aumento do número de leucócitos; leucopenia = diminuição", "Os nomes descrevem o desvio da contagem que o hemograma mostra")
L(95, "B12", "T3", "Questões V/F: soro e plasma diferem (F); diapedese é saída ativa por movimento ameboide (V); reticulócitos em grandes quantidades (F); albumina não é da coagulação (F); hemácia bicôncava e flexível (F a afirmativa que nega flexibilidade); linfócito não é granulócito (F); granulócitos não são intercambiáveis (F); quimiotaxia (V); grânulos explicam a coloração (V); monócitos são os maiores (V); plaquetas não são liberadas só sob necessidade (F)",
  "As falsas trocam soro por plasma, contam reticulócitos demais e dão à albumina um papel de coagulação")

# aula extra de Hematopoese (F41)
H(3, "B13", "T1", "Hematopoese é a produção e o desenvolvimento das células do sangue, que são especializadas, de vida limitada e sem capacidade de diferenciação, a partir de progenitoras indiferenciadas da medula",
  "Células terminais de vida curta precisam ser repostas o tempo todo")
H(5, "B13", "T2", "Na medula a célula-tronco hematopoética prolifera e se diferencia nas linhagens, sob fatores (EPO, G-CSF, GM-CSF, M-CSF, TPO) e nutrientes (B12, ácido fólico, ferro)",
  "Fatores de crescimento decidem a linhagem; nutrientes permitem a síntese de DNA e hemoglobina")
H(7, "B13", "T4", "Sítios ao longo da vida: saco vitelino (embrião), fígado e baço (feto), medula óssea (a partir do fim da gestação); no adulto esterno, vértebras e ossos chatos",
  "O órgão hematopoético muda conforme o feto forma fígado e depois osso")
H(8, "B13", "T1", "Hematopoese fetal: o fígado é o principal sítio, produzindo hemácias, leucócitos e plaquetas; rim, timo e baço ajudam", "O fígado funciona como órgão hematopoético antes da medula se formar")
H(9, "B13", "T1", "Tecido hematopoético (~5% do peso) dentro das cavidades ósseas; a distribuição muda da infância para o adulto", "A medula vermelha recua para o esqueleto axial com a idade")
H(12, "B13", "T4", "Medula: células hematopoéticas + microambiente (endotélio, fibroblastos, adipócitos, células intersticiais, condrócitos, osteoblastos, osteoclastos)", "O estroma dá os sinais e o suporte para a proliferação")
H(14, "B13", "T3", "Nicho vascular: maturação e liberação das células; nicho osteoblástico (endosteal): quiescência das células-tronco",
  "Ancorada à matriz junto ao osso, a célula-tronco fica parada; perto do sinusoide amadurece e sai")
H(16, "B13", "T1", "Coleta de medula: manúbrio esternal, crista ilíaca posterossuperior e anterior; tíbia em crianças", "Locais de medula vermelha acessível à agulha")
H(21, "B13", "T1", "A hematopoese depende de microambiente: matriz do estroma, adesão por glicoproteínas e nichos específicos (eritroide, linfoide B)", "Sem adesão ao nicho a célula-tronco não se mantém")
H(25, "B13", "T5", "Transplante de células-tronco hematopoéticas como aplicação clínica", "", fora="clínica (transplante), fora do ciclo básico; a lâmina só cita")
H(28, "B14", "T2", "Fator de crescimento → receptor → segundo mensageiro → ativação gênica → proliferação, diferenciação, maturação e atividade funcional", "O fator age por receptor e sinalização intracelular")
H(29, "B14", "T4", "Fatores por alvo: IL-1 e TNF no estroma; SCF, FLT3-L nas células-tronco; IL-3, GM-CSF, IL-6, G-CSF, TPO nas multipotentes; G-CSF, M-CSF, IL-5, EPO e TPO nas comprometidas",
  "Os fatores precoces são multipotentes, os tardios específicos de linhagem")
H(32, "B14", "T1", "Eritropoetina: principal estímulo da série vermelha, age desde as progenitoras, 90% produzida no rim", "O rim sente a falta de oxigênio e manda fazer hemácias")
H(34, "B14", "T1", "Trombopoetina: principal estímulo da série megacariocítica, produção constitutiva (fígado); nível regulado pela captação por plaquetas e megacariócitos",
  "Mais plaquetas captam mais TPO, sobrando menos para estimular a medula")
H(36, "B14", "T1", "G-CSF: principal estímulo da série granulocítica (produção, liberação, ativação); feito por endotélio, fibroblastos, monócitos e macrófagos; induzido por IL-1β, TNF-α e LPS",
  "A infecção estimula a fábrica de neutrófilos")
H(38, "B14", "T1", "Fatores de transcrição ativam genes da linhagem escolhida e desligam os das outras, em todas as etapas", "Ligar uma linhagem é também desligar as alternativas")
H(40, "B14", "T2", "Hipóxia aumenta a produção renal de eritropoetina", "O rim responde à baixa oferta de O2")
H(46, "B14", "T2", "Na doença pulmonar, a oferta reduzida de O2 aumenta o número de hemácias (via EPO)", "Menos oxigênio → mais EPO → mais hemácias")
H(48, "B15", "T1", "Diferenciação: núcleo com cromatina de aberta a fechada e tamanho decrescente; citoplasma acumula o produto (hemoglobina nos eritrócitos, grânulos específicos nos granulócitos)",
  "A célula para de proliferar e passa a fabricar o produto final")
H(50, "B15", "T4", "Maturação mieloide: mieloblasto → promielócito → mielócito → metamielócito → bastonete → segmentado (neutrófilo, eosinófilo, basófilo)",
  "Os grânulos específicos aparecem no promielócito/mielócito e o núcleo vai se dobrando")
H(51, "B15", "T1", "Desvio à esquerda: formas jovens da série granulocítica no sangue (infecções, uso de fator de crescimento)",
  "A demanda acelera a saída antes de a maturação terminar")
H(52, "B15", "T4", "Maturação eritroide: proeritroblasto → eritroblasto basófilo → policromatófilo → ortocromático → reticulócito → eritrócito", "O citoplasma passa de basófilo a acidófilo enquanto a hemoglobina se acumula")
H(54, "B15", "T1", "A hemácia perde o núcleo: menor consumo de O2, mais hemoglobina, melhor relação superfície/volume, menor tamanho e maior deformabilidade", "Sem núcleo sobra espaço para hemoglobina e a célula fica flexível")
H(55, "B15", "T2", "Maturação megacariocítica: replicação nuclear endomitótica, diferenciação citoplasmática e produção de plaquetas", "Sem citocinese o megacariócito vira célula gigante poliploide")
H(57, "B15", "T2", "Megacariócito forma membranas invaginadas (de demarcação) e pró-plaquetas que se fragmentam no sinusoide", "As membranas de demarcação delimitam cada futura plaqueta")
H(59, "B15", "T5", "Conclusão: hematopoese altamente regulada", "")

# provas e listas
it("F4p3", "prova", "P1 composta 2023, p. 3", "B13", "T3", "P1 2023: falsa: o nicho osteoblástico é onde há maturação e liberação (é o vascular); excesso de fator de crescimento ou infecção lança granulócitos imaturos (desvio à esquerda); V/F de células do sangue: monócitos são os maiores leucócitos, reticulócitos não estão em grande quantidade, hemácias não ocupam a maior parte da medula, o nome neutrófilo não vem de neutralizar, megacariócito e fatores; identificar elementos figurados",
   "A prova cobra os nichos, o desvio à esquerda e erros comuns sobre as células", arquivo="F4", paginas=[3])
F3 = {3: ("B1", "T1", "Resumo P1: sangue como conjuntivo; hematócrito com camadas; diapedese ativa; transporte e equilíbrios", "Camadas do hematócrito por densidade"),
      4: ("B4", "T1", "Resumo P1: protrombina → trombina → fibrina; esfregaço e corantes; soro sem fatores; hemácia acidófila pela hemoglobina básica", "A hemoglobina básica toma eosina"),
      5: ("B5", "T3", "Resumo P1: anemias; ABO e Rh; leucócitos, granulócitos × agranulócitos, azurófilos = lisossomos", "Todos os leucócitos têm grânulos azurófilos"),
      6: ("B7", "T1", "Resumo P1: grânulos do neutrófilo; homing; eosinófilo com MBP, peroxidase e proteína catiônica, ativado por IgG e IgA", "As proteínas do grânulo atacam o parasita"),
      7: ("B9", "T1", "Resumo P1: linfócitos B, T, NK; monócito em ferradura vira macrófago; plaquetas de megacariócitos, ~10 dias, hialômero e granulômero", "O monócito termina de se diferenciar no tecido"),
      11: ("B13", "T4", "Resumo P1: hematopoese primitiva (saco vitelino), fetal (fígado) e definitiva (medula)", "O sítio muda com o desenvolvimento"),
      12: ("B14", "T3", "Resumo P1: parênquima e estroma da medula; nicho vascular × endosteal; EPO e G-CSF", "Nichos com funções opostas: um guarda a célula-tronco, o outro libera"),
      13: ("B15", "T2", "Resumo P1: maturação mieloide, eritroide e megacariocítica; sangue periférico × medula", "Cada linhagem tem estágios próprios")}
for p, (b, t, s, q) in F3.items():
    it(f"F3p{p}", "resumo", f"RESUMO_UC02_P1, p. {p}", b, t, s, q, arquivo="F3", paginas=[p])
MO = {1: ("B1", "T4", "Monitoria: sangue é conjuntivo especializado; funções (transporte, coágulo, termorregulação, ácido-base, osmótico)", "Circula por todo o corpo, então liga órgãos e equilibra o meio"),
      2: ("B4", "T1", "Monitoria: plasma 55% do sangue; soro sem fatores; hemácia anucleada, bicôncava, flexível, 120 dias, baço", "Sem organelas a hemácia vive pouco"),
      3: ("B5", "T4", "Monitoria: leucócitos são 1–2% do sangue; granulócitos × agranulócitos", "A presença de grânulos específicos separa as duas classes"),
      4: ("B6", "T1", "Monitoria: neutrófilo 49–67%, 2–5 lóbulos, fagócito ativo, grânulos com colagenases e fosfolipases, azurófilos lisossomos", "Os grânulos carregam as armas de matar e digerir bactérias"),
      5: ("B7", "T1", "Monitoria: eosinófilo bilobulado, 1–5%; diz que não é fagócito e que os grânulos têm histamina (o Junqueira: fagocita complexos antígeno-anticorpo; histamina é do basófilo e do mastócito)",
          "O card segue o Junqueira; a divergência vai ao relato"),
      6: ("B8", "T1", "Monitoria: basófilo raro (0–0,3%), grânulos basófilos que dificultam ver o núcleo, ativado por anticorpos, libera histamina, parecido com mastócito", "Os grânulos de histamina explicam o papel na alergia"),
      7: ("B9", "T1", "Monitoria: linfócito 25–28%, núcleo esférico, T (celular), B (vira plasmócito, humoral), NK (inata)", "Cada tipo responde de um modo: anticorpo, célula ou sem preparo prévio"),
      8: ("B10", "T1", "Monitoria: monócito com núcleo em feijão, ~20 h no sangue, vira macrófago mais eficiente que o neutrófilo, ~9%", "Não é célula terminal: amadurece no tecido como macrófago"),
      9: ("B11", "T1", "Monitoria: plaquetas de megacariócitos poliploides (duplicam o DNA sem dividir), microtúbulos e microfilamentos, coágulo e reparo", "A poliploidia dá citoplasma para muitas plaquetas")}
for p, (b, t, s, q) in MO.items():
    it(f"F25p{p}", "monitoria", f"Monitoria Sangue, p. {p}", b, t, s, q, arquivo="F25", paginas=[p])
it("F28p1", "exercicio", "Questões orientadoras de células do sangue, p. 1–2", "B1", "T3", "Orientadoras: plasma × soro; albumina mantém a pressão oncótica; hemácia degradada por macrófagos (heme → bilirrubina, ferro reaproveitado); monócito vira macrófago; plaquetas de megacariócitos formam tampão; adipócitos reduzem a atividade da medula",
   "O destino da hemoglobina: heme vira bilirrubina e o ferro é reciclado", arquivo="F28", paginas=[1, 2])
it("F27p3", "exercicio", "Questões de Histologia I, questões 14–21 (p. 1 e 3–4)", "B14", "T3", "Questões 14–21: B12 na maturação eritroide; primitiva × definitiva; localização ao longo da vida; nicho osteoblástico (quiescência, adesão) × vascular (liberação); EPO e sua regulação; G-CSF; formas imaturas no sangue na alta demanda (a resposta 19 inverte o papel do HIF: o card segue o mecanismo correto)",
   "A demanda acelera a saída antes de a maturação terminar", arquivo="F27", paginas=[1, 3, 4])
SI = {1: "Simulado 1–4: linfócito, basófilo, eosinófilo e monócito com critérios de identificação", 9: "Gabarito 1–6: linfócito (núcleo esférico denso, tamanho de hemácia), basófilo (grânulos que escondem o núcleo), eosinófilo (grânulos rosa grandes, bilobulado), monócito (núcleo em rim, célula grande), neutrófilo (2–5 lóbulos, grânulos pequenos)",
      10: "Gabarito 7–13: plaquetas (pequenas, sem núcleo), linfócito com chanfradura × monócito (cabem 2,5 hemácias no monócito)", 11: "Gabarito 11–14: monócito × linfócito, neutrófilo", 12: "Gabarito 14–19: linfócito grande, eosinófilo, monócito, basófilo"}
for p, s in SI.items():
    it(f"F29p{p}", "exercicio", f"Simulado de células do tecido sanguíneo, p. {p}", "B5", "T6", s, "Tamanho relativo à hemácia, forma do núcleo e grânulos identificam cada leucócito", arquivo="F29", paginas=[p])
it("F17p1", "apostila", "Laminário UC2, p. 1", "B5", "T6", "Laminário: hemácias, neutrófilo, eosinófilo, basófilo, linfócito, monócito e plaqueta", arquivo="F17", paginas=[1])
LI = {7: ("B4", "T1", "Liao: hemácias anucleadas, sem organelas, glicólise, bicôncavas pelo citoesqueleto", ""), 8: ("B4", "T1", "Liao: flexíveis, formadas na medula, ~120 dias", ""),
      9: ("B5", "T1", "Liao: leucócitos e quimiotaxia; granulócitos × agranulócitos", ""), 10: ("B6", "T1", "Liao: neutrófilos com núcleo lobulado e cromatina condensada, primeira linha de defesa", ""),
      12: ("B9", "T3", "Liao: monócito com eucromatina (não terminal) × linfócito com heterocromatina", "Cromatina frouxa = célula ainda ativa"), 13: ("B6", "T1", "Liao: corpúsculo de Barr no neutrófilo de XX; bastonete precede o segmentado", ""),
      14: ("B6", "T2", "Liao: diapedese por gradiente de citocinas e abertura entre células endoteliais", ""), 17: ("B9", "T1", "Liao: linfócitos T, B e NK", ""),
      18: ("B10", "T1", "Liao: monócito em U, eucromatina, precursor do macrófago", ""), 19: ("B11", "T1", "Liao: megacariócito até 32n, plaquetas com grânulos e fibrina", ""),
      36: ("B13", "T1", "Liao: hematopoese a partir de uma célula-tronco hematopoética", ""), 37: ("B13", "T4", "Liao: embrionária (saco vitelino), fetal (fígado), adulta (medula), adipócitos ocupando a medula com a idade", ""),
      38: ("B13", "T3", "Liao: nicho endosteal (quiescência, G0) × vascular (diferenciação)", ""), 40: ("B14", "T1", "Liao: fatores de crescimento e de transcrição; EPO", ""),
      42: ("B15", "T4", "Liao: diferenciação mieloide até segmentados", ""), 43: ("B14", "T1", "Liao: G-CSF e sua regulação", ""), 44: ("B15", "T4", "Liao: diferenciação eritroide", ""),
      11: ("B7", "T1", "Liao: eosinófilo com grânulos acidófilos e núcleo bilobulado; basófilo com grânulos basófilos que ocultam o núcleo", "A cor dos grânulos separa os dois"), 15: ("B7", "T1", "Liao: eosinófilos atraídos pela histamina, rompem membranas de parasitas e fagocitam complexos antígeno-anticorpo", "Não são especializados em fagocitose de micróbios"), 16: ("B8", "T1", "Liao: basófilos raros, grânulos que obscurecem o núcleo, ativados por IgE", ""), 39: ("B13", "T2", "Liao: célula-tronco pluripotente → progenitoras multipotentes → precursoras comprometidas → maduras", "A potencialidade diminui a cada etapa"), 45: ("B14", "T2", "Liao: na hipóxia o HIF-1α é estável e ativa o gene da EPO; com oxigênio normal é ubiquitinado e degradado; a EPO age pelo receptor JAK-2", "O sensor de oxigênio liga a EPO quando falta O2"),
      46: ("B15", "T2", "Liao: megacariócitos endomitóticos no nicho vascular emitem prolongamentos que se fragmentam em plaquetas", "")}
for p, (b, t, s, q) in LI.items():
    it(f"F18p{p}", "apostila", f"Liao - Histologia, p. {p}", b, t, s, q or "Mesmo conteúdo da lâmina, explicado pela função da célula", arquivo="F18", paginas=[p])
J = {238: ("B1", "T1", "Junqueira: volume de sangue ~7% do peso; hematócrito 35–49% mulher, 40–54% homem; camada de leucócitos", "Densidades diferentes separam as camadas"),
     239: ("B1", "T1", "Junqueira: albumina do fígado mantém a pressão osmótica, falta dela causa edema; gamaglobulinas são anticorpos; coloração dos esfregaços; reticulócitos 0,5–2,5%", "A albumina segura água no vaso"),
     240: ("B4", "T1", "Junqueira: hemácia 7,5 µm, bicôncava, flexível, acidófila; espectrina e anquirina; 90% da glicose vai a lactato; reticulócito com RNA; hemoglobina A1, A2 e F; anemias", "Sem núcleo a hemácia não renova proteínas"),
     241: ("B5", "T1", "Junqueira: 120 dias e baço; anemia falciforme; leucócitos granulócitos × agranulócitos, azurófilos = lisossomos", ""),
     243: ("B6", "T1", "Junqueira: neutrófilo 10–14 µm, 2–5 lóbulos, bastonete, cromatina sexual em raquete; grânulos específicos e azurófilos", ""),
     244: ("B6", "T1", "Junqueira: bastonetes aumentam com produção aumentada; neutrofilia em infecção bacteriana; neutrófilo é célula terminal, pouca síntese", ""),
     245: ("B7", "T1", "Junqueira: eosinófilo bilobulado, grânulos com internum de proteína básica principal (acidofilia), proteína catiônica, peroxidase", "A proteína básica rica em arginina é a acidofilia do grânulo"),
     246: ("B7", "T2", "Junqueira: fagocitose pelo neutrófilo com pseudópodes, fagossomo, NADPH oxidase e pus; eosinófilo fagocita complexos antígeno-anticorpo e atua em parasitoses; corticoides baixam eosinófilos; basófilo com núcleo em S, grânulos metacromáticos de heparina e histamina, receptor de IgE", ""),
     248: ("B9", "T1", "Junqueira: linfócito pequeno 6–8 µm, núcleo esférico escuro, anel delgado de citoplasma azul; vida de dias a anos", ""),
     249: ("B10", "T1", "Junqueira: linfócitos recirculam; monócito 15–22 µm, maior leucócito, núcleo em rim mais claro, citoplasma basófilo com azurófilos finos", ""),
     251: ("B11", "T1", "Junqueira: monócito → macrófago no tecido; plaquetas 2–4 µm de megacariócitos poliploides, ~10 dias; hialômero azul-claro e cromômero púrpura; grânulos alfa, delta e lambda", ""),
     252: ("B11", "T2", "Junqueira: hemostasia: agregação primária no colágeno, secundária pelo ADP, coagulação com fibrina, retração pela actina-miosina e remoção pela plasmina", "ADP liberado pelas plaquetas recruta outras"),
     254: ("B13", "T4", "Junqueira: hemocitopoese mesoblástica (saco vitelino, dia 19), hepática (pico 3–4 meses) e medular (desde a clavícula no 2º mês); órgãos linfoides primários e secundários", ""),
     255: ("B13", "T2", "Junqueira: célula-tronco pluripotente → linhagens linfoide e mieloide → progenitoras multipotentes → precursoras (blastos, primeira morfologia própria)", "A morfologia distinta só aparece no blasto"),
     256: ("B14", "T1", "Junqueira: fatores multipotentes precoces e específicos tardios; potencial e autorrenovação diminuem ao longo da hemocitopoese", ""),
     258: ("B14", "T4", "Junqueira tab. 13.2: G-CSF, GM-CSF, M-CSF, IL-3, EPO (células intersticiais do córtex renal), TPO; medula vermelha × amarela", ""),
     259: ("B13", "T1", "Junqueira: medula vermelha só no esterno, vértebras, costelas e díploe no adulto; amarela pode voltar a vermelha; estroma de células reticulares e fibras III, sinusoides; adipócitos ~50%; nichos", "A amarela guarda células-tronco e volta a produzir sob demanda"),
     260: ("B15", "T2", "Junqueira: ilhas eritroblásticas com macrófago central; proeritroblasto, eritroblastos e expulsão do núcleo; transferrina leva ferro", "O macrófago central fagocita o núcleo expelido"),
     261: ("B15", "T1", "Junqueira: reticulócito com RNA (azul de cresil), ~1 dia no sangue; EPO de células intersticiais renais, estimulada por baixa tensão de O2; grânulos azurófilos e específicos feitos em dois estágios", ""),
     263: ("B15", "T1", "Junqueira: mieloblasto → promielócito (primeiros específicos) → mielócito → metamielócito → bastonete; ~11 dias", ""),
     265: ("B15", "T1", "Junqueira: compartimentos dos neutrófilos (medular, reserva, circulante, marginação); infecção lança formas jovens", "Infecção encurta a reserva e solta formas jovens"),
     267: ("B15", "T1", "Junqueira: monócito vem da célula mieloide; promonócito; ~8 h no sangue; megacarioblasto poliploide (até 30×DNA)", ""),
     268: ("B15", "T1", "Junqueira: megacariócito 35–100 µm junto aos sinusoides; membranas de demarcação formam a membrana das plaquetas; TPO do fígado é o principal regulador", "")}
for p, (b, t, s, q) in J.items():
    it(f"F38p{p}", "livro", f"Junqueira caps. 12–13, pdf {p}", b, t, s, q or "Detalhe do livro que explica a morfologia ou a função vista na lâmina", arquivo="F38", paginas=[p])

HSEM = {str(p): m for p, m in {1: "capa da aula extra", 2: "objetivos da aula, sem conteúdo próprio", 4: "figura de sangue periférico, sem texto", 6: "repete H7 (primitiva × definitiva)", 10: "figura sem texto", 11: "figura sem texto",
        13: "figura de medula com adipócitos, entra no item H12", 15: "pergunta que abre H16", 17: "figura sem texto", 18: "figura sem texto", 19: "figura sem texto", 20: "título (biópsia)",
        22: "título (nicho osteoblástico), entra em H14", 23: "figura sem texto", 24: "título (terapia de células-tronco)", 26: "título (regulação)", 27: "mapa de fatores de transcrição em sigla, detalhe além da aula (a ideia entra em H38)",
        30: "repete H31–H35 (órgãos produtores dos fatores)", 31: "repete H32", 33: "repete H34", 35: "repete H36", 37: "figura de ações do G-CSF, entra em H36", 39: "figura sem texto",
        41: "figura de artigo sem texto", 42: "figura sem texto", 43: "figura sem texto", 44: "repete H46", 45: "repete H46", 47: "título que abre H48", 49: "repete H50", 53: "pergunta que abre H54", 56: "repete H55", 58: "figura sem texto"}.items()}

lista = {
    "versao": 2,
    "revisao_feedback": 1,
    "o_que_a_aula_ensina": "O sangue como conjuntivo especializado: plasma (composição, proteínas, soro × plasma, coagulação) e elementos figurados vistos no esfregaço (corantes de Romanowsky); hemácias (forma, hemoglobina, vida, maturação), os cinco leucócitos com morfologia, grânulos e função, e as plaquetas; e a hematopoese: sítios ao longo da vida, medula e nichos, fatores de crescimento (EPO, TPO, G-CSF) e a maturação das linhagens eritroide, mieloide e megacariocítica.",
    "onde_se_encaixa": "Aulas 1 e 3 da P1 de Biologia Celular/Histologia da UC02; base para imunologia (UC03), fisiologia do sangue e patologia (anemias, leucemias).",
    "o_que_lembrar": "Hematócrito e plasma; soro sem fibrinogênio; esfregaço e corantes; hemácia anucleada bicôncava e acidófila, 120 dias; reconhecer neutrófilo, eosinófilo, basófilo, linfócito, monócito e plaqueta; grânulos e funções; monócito vira macrófago; sítios da hematopoese; nicho vascular × osteoblástico; EPO, TPO, G-CSF; estágios de maturação; desvio à esquerda.",
    "clinica_e_tema": False, "motivo_clinica": "",
    "blocos": blocos, "itens": itens, "laminas_sem_conteudo": SEM,
    "paginas_sem_conteudo": {"F3": {"8": "outra aula: diferenciação celular", "9": "outra aula: diferenciação celular", "10": "outra aula: diferenciação celular"}, "F27": {"2": "outra aula: questões 1–13 de diferenciação celular"}, "F38": {str(p): "figura ou continuação de tabela sem texto novo" for p in (237, 242, 247, 250, 253, 257, 262, 264, 266, 269)}, "F41": HSEM, "F18": {"41": "diferenciação em geral (cromatina condensa com a maturação), repete F41p48"}, "F25": {}, "F29": {"2": "figura do simulado", "3": "figura do simulado", "4": "figura do simulado", "5": "figura do simulado", "6": "figura do simulado", "7": "figura do simulado", "8": "figura do simulado", "13": "continuação do gabarito (linfócito), coberta por p. 12"}},
    "trechos": {"F3": "3-13", "F4": "3", "F17": "1", "F18": "7-19,35-46", "F25": "1-9", "F27": "1-4", "F28": "1-2", "F29": "1-13", "F38": "237-270", "F41": "1-59"},
}
(R / "lista.json").write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "itens")
