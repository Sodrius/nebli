# Gera lista.json (versão 2) da aula UC02 Histologia 02 Tecido conjuntivo: células e matriz.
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


def L(n, b, t, s, q="", suf="", fora=""):
    it(f"L{n}{suf}", "lamina", str(n), b, t, s, q, fora=fora)


blocos = [
    {"id": "B1", "laminas": [1, 8], "papel": "principio", "titulo": "Conceitos gerais: funções e características"},
    {"id": "B2", "laminas": [9, 37], "papel": "principio", "titulo": "Células residentes e transitórias"},
    {"id": "B3", "laminas": [38, 53], "papel": "principio", "titulo": "Matriz extracelular: fibras e substância fundamental"},
    {"id": "B4", "laminas": [54, 65], "papel": "principio", "titulo": "Classificação histológica"},
    {"id": "B5", "laminas": [66, 67], "papel": "resumo", "titulo": "Resumo e bibliografia"},
]
SEM = {"1": "capa", "2": "sumário da aula", "3": "figura dos quatro tecidos (tema da aula 01 de epitélio, sem conteúdo novo)",
       "6": "micrografia de pele sem texto; o contraste frouxo × denso entra na L60", "8": "repete L5 (características gerais)",
       "10": "repete L9 (mesma figura, fibroblasto destacado)", "27": "repete L11 (residentes × transitórias)",
       "38": "repete L5 (características gerais, matriz destacada)", "44": "repete L43 (síntese do colágeno, tripla hélice destacada)",
       "54": "sumário da aula", "56": "repete L55 (classificação, propriamente ditos destacados)",
       "58": "micrografia de vilosidade sem texto (link do Yale); o frouxo da lâmina própria entra no item L57 e na prova F9 p. 8",
       "65": "repete L63–L64 (denso não modelado × modelado)", "66": "resumo: repete L4–L64", "67": "bibliografia (referência declarada: Junqueira cap. 5)"}

L(4, "B1", "T4", "Funções do conjuntivo: manutenção da forma e suporte, proteção, reparo e inflamação, armazenamento de íons e fatores de crescimento, transporte (meio de troca entre sangue e células)",
  "A matriz abundante sustenta e liga os órgãos, guarda fatores e é o caminho por onde nutrientes e células de defesa chegam aos tecidos")
L(5, "B1", "T3", "Características do conjuntivo: vascularizado, com vários tipos de células e matriz extracelular abundante (fibras + substância fundamental), o oposto do epitélio",
  "As células ficam espalhadas na matriz que produzem, então o tecido é sobretudo matriz; os vasos que ele traz nutrem também o epitélio avascular")
L(7, "B1", "T6", "Conjuntivo frouxo logo abaixo de um epitélio de transição, com células espaçadas e fibras finas")
L(9, "B2", "T2", "A célula mesenquimal indiferenciada origina fibroblastos, adipócitos, condroblastos, osteoblastos, músculo liso e endotélio",
  "O conjuntivo vem do mesênquima; as células que ficam no local vêm dessa célula-tronco, as de defesa chegam da medula")
L(11, "B2", "T4", "Células residentes (fibroblastos, macrófagos, mastócitos, adipócitos, células-tronco adultas) × transitórias (leucócitos e plasmócitos, que vêm do sangue para a defesa)",
  "As residentes mantêm o tecido; as transitórias entram pela parede dos vasos quando há agressão")
L(12, "B2", "T5", "O fibroblasto é a célula mais comum do conjuntivo, sintetiza a matriz e modula sua atividade metabólica")
L(13, "B2", "T3", "Fibrócito é o fibroblasto quiescente: menor, núcleo pequeno, escuro e alongado, pouco RER; volta a fibroblasto quando estimulado (cicatrização)",
  "Com pouca síntese a célula reduz organelas e citoplasma; o estímulo de reparo reativa a síntese")
L(14, "B2", "T1", "Fibroblasto ativo: fusiforme, prolongamentos, núcleo oval com nucléolo; sintetiza proteoglicanos, glicoproteínas, precursores de colágeno e fatores de crescimento; o miofibroblasto contrai a ferida",
  "A intensa síntese proteica pede núcleo claro com nucléolo e RER abundante; o miofibroblasto tem actina e miosina para fechar a ferida")
L(15, "B2", "T1", "O fibroblasto ativo tem RER abundante (citoplasma basófilo) porque exporta colágeno e outras proteínas da matriz",
  "Proteína de exportação é feita em ribossomos presos ao RER; muito RNA cora pela hematoxilina")
L(16, "B2", "T6", "Ao ME, fibroblasto entre fibrilas de colágeno em corte transversal e longitudinal")
L(17, "B2", "T2", "Macrófagos derivam de monócitos, que vêm da célula-tronco hematopoiética da medula, cruzam a parede de vênulas e amadurecem no conjuntivo",
  "Por isso o macrófago não vem do mesênquima local: é a mesma célula do monócito em outro estágio")
L(18, "B2", "T1", "Macrófagos formam o sistema fagocitário mononuclear; podem ser fixos ou móveis e têm lisossomos, endossomos e vacúolos bem visíveis",
  "As organelas de digestão refletem a função de fagocitar e degradar o que entra no tecido")
L(19, "B2", "T6", "Macrófagos que fagocitaram corante vital (azul tripan) aparecem com grânulos azuis perto de um ducto pancreático",
  "O corante injetado acumula-se nos fagossomos, revelando quais células fagocitam")
L(20, "B2", "T2", "Fagocitose pelo macrófago: receptor reconhece a bactéria, pseudópodes a englobam (fagossomo), que se funde a lisossomos e a degrada",
  "Engolfamento por pseudópodes forma o fagossomo; a fusão com lisossomos traz as enzimas que digerem")
L(21, "B2", "T1", "Macrófagos podem fundir-se em células gigantes multinucleadas (de corpo estranho) ou agrupar-se como células epitelioides",
  "Partículas grandes demais para um macrófago só são cercadas por células fundidas")
L(22, "B2", "T1", "Mastócitos participam da resposta imune e inflamatória e mostram metacromasia (grânulos mudam a cor do corante básico)",
  "Os grânulos têm GAGs sulfatados muito ácidos (heparina) que mudam a cor do azul de toluidina para púrpura")
L(23, "B2", "T1", "Grânulos do mastócito guardam histamina, heparina e leucotrienos e são liberados na reação de hipersensibilidade imediata",
  "IgE presa ao mastócito liga o antígeno na reexposição e dispara a degranulação em minutos")
L(24, "B2", "T4", "Mediadores do mastócito: histamina (vasodilatação e permeabilidade), heparina (anticoagulante), fator de atração dos eosinófilos (ECF) e leucotrienos; sinalizam para leucócitos",
  "Cada mediador muda uma etapa da inflamação: vaso mais permeável, sinal para eosinófilos, contração lenta do músculo liso")
L(25, "B2", "T5", "Adipócitos: citoplasma tomado por lipídio, núcleo achatado na periferia, vascularização abundante")
L(26, "B2", "T3", "Tecido adiposo unilocular (amarelo) × multilocular (marrom)", fora="outra aula: tecido adiposo, aula 03 da histologia, que trata dos dois tipos")
L(28, "B2", "T3", "No conjuntivo inflamado, infiltrado de plasmócitos indica inflamação crônica e de neutrófilos, inflamação aguda; eosinófilos também podem invadir",
  "As células que chegam mudam com o tempo: neutrófilos nas primeiras horas, linfócitos e plasmócitos quando a agressão persiste")
L(29, "B2", "T1", "Plasmócito: sintetiza imunoglobulinas (anticorpos), com RER e Golgi muito desenvolvidos (citoplasma basófilo)",
  "Anticorpo é glicoproteína de exportação: feito no RER e glicosilado no Golgi")
L(30, "B2", "T5", "O núcleo do plasmócito é excêntrico, com cromatina em roda de carroça (grumos alternados com áreas claras)")
L(31, "B2", "T4", "A célula-tronco hematopoiética origina leucócitos, plasmócitos (via linfócito B), mastócitos e o monócito que vira macrófago, osteoclasto, micróglia e célula de Langerhans",
  "Por isso as células de defesa do conjuntivo têm origem diferente do fibroblasto")
L(32, "B2", "T4", "Leucócitos granulócitos: neutrófilo, eosinófilo e basófilo, na defesa contra microrganismos",
  "Os grânulos específicos de cada um definem a função e a cor ao HE")
L(33, "B2", "T6", "Neutrófilos (núcleo lobulado) e eosinófilos (grânulos rosa) no conjuntivo")
L(34, "B2", "T4", "Leucócitos agranulócitos: linfócito e monócito", "Sem grânulos específicos, o núcleo é o que os distingue (redondo × em rim)")
L(35, "B2", "T6", "Linfócitos: núcleo redondo e escuro com pouco citoplasma")
L(36, "B2", "T4", "Linfócitos B (resposta humoral, originam plasmócitos), T (resposta celular, matam células infectadas) e NK (resposta inata, matam células malignas sem estímulo prévio)",
  "Cada tipo usa um mecanismo: anticorpo, contato com a célula infectada, morte sem sensibilização prévia")
L(37, "B2", "T5", "Nódulos linfáticos temporários (agregados de linfócitos, plasmócitos e macrófagos) aparecem no conjuntivo das paredes digestiva, urogenital e respiratória")
L(39, "B3", "T4", "Matriz extracelular: fibras colágenas (colágeno I), reticulares (colágeno III) e elásticas (elastina), mais substância fundamental (proteoglicanos, glicoproteínas, íons); sistema colágeno × sistema elástico",
  "As fibras dão resistência ou elasticidade; a substância fundamental preenche, hidrata e liga as células à matriz")
L(40, "B3", "T5", "Colágeno: proteína mais abundante dos mamíferos (25–30% do peso seco), sintetizada pelos fibroblastos; ~20 genes → ~25 cadeias → milhares de arranjos")
L(41, "B3", "T4", "Tipos de colágeno: fibrilares (I, II, III, V, XI), associados a fibrilas (IX, XII, XIV), formador de rede (IV), de ancoragem (VII) e transmembrana (XIII, XVII…)",
  "A forma de agregação define a função: fibrilas resistem à tração, rede filtra na lâmina basal, ancoragem prende a lâmina ao conjuntivo")
L(42, "B3", "T6", "Ao ME, fibrilas de colágeno com estriação transversal (bandas a cada 64 nm)")
L(43, "B3", "T2", "Síntese do colágeno I: cadeias alfa no RER (preprocolágeno → procolágeno), hidroxilação de prolina e lisina, glicosilação, tripla hélice, Golgi, exocitose; fora da célula a procolágeno peptidase forma tropocolágeno, que polimeriza em fibrilas reforçadas pela lisil oxidase",
  "O procolágeno ainda com os peptídios de registro é solúvel e não polimeriza dentro da célula; só ao cortá-los, fora, as moléculas se juntam em fibrilas")
L(45, "B3", "T1", "Fibras reticulares: colágeno III com muitos glicídios, argirófilas (coram em preto pela prata), formam o arcabouço de baço, linfonodo e medula óssea",
  "Os açúcares abundantes ligam prata e PAS; finas e frouxas, formam rede flexível que sustenta células soltas")
L(46, "B3", "T6", "Fibras reticulares em rede negra pela impregnação por prata")
L(47, "B3", "T1", "Fibras elásticas: elastina hidrofóbica, não glicosilada, revestida por microfibrilas de glicoproteína (fibrilina); dão resiliência e elasticidade",
  "Ligações cruzadas (desmosina) entre moléculas de elastina deixam a rede esticar e voltar como borracha")
L(48, "B3", "T1", "Substância fundamental: preenche espaços, barreira à penetração de partículas; mistura aniônica (GAGs, proteoglicanos) e glicoproteínas multiadesivas, incolor e transparente; íon mais comum Na+, muito hidrófila",
  "Cargas negativas atraem Na+, que traz água; o gel viscoso dificulta a passagem de microrganismos")
L(49, "B3", "T3", "Proteoglicano (eixo proteico com GAGs lineares, forma de escova, mais carboidrato) × glicoproteína (proteína com cadeias ramificadas de açúcar, mais proteína)",
  "A proporção de açúcar define o papel: proteoglicano hidrata e preenche, glicoproteína adere")
L(50, "B3", "T2", "Agregado de proteoglicanos: GAGs (queratan e condroitinsulfato) presos a um eixo proteico, que se liga ao ácido hialurônico por proteína de ligação",
  "Muitos proteoglicanos presos a uma só molécula de ácido hialurônico formam um agregado enorme que retém muita água")
L(51, "B3", "T1", "A matriz é hidrófila: GAGs negativos atraem Na+, que leva água de solvatação",
  "A água presa dá volume e resistência à compressão ao tecido")
L(52, "B3", "T5", "Fibronectina e laminina são glicoproteínas multiadesivas da matriz, com sítios para células, colágeno e heparan")
L(53, "B3", "T1", "Ancoragem célula–matriz: a integrina liga fibronectina (fora) e, por proteínas adaptadoras, o citoesqueleto de actina (dentro)",
  "Essa ponte transmite força e sinais nos dois sentidos, orientando a célula na matriz")
L(55, "B4", "T4", "Classificação: propriamente ditos (frouxo; denso modelado e não modelado) × especializados (elástico, reticular, mucoso, embrionário/mesenquimal, adiposo uni e multilocular); cartilagem, osso e sangue à parte",
  "O nome reflete o componente que predomina ou a organização das fibras")
L(57, "B4", "T1", "Frouxo: todos os elementos sem predomínio, fibroblastos e macrófagos, suporta pressão e atrito pequenos; preenche espaços, sustenta epitélios, envolve vasos; sob a epiderme e nas glândulas",
  "Com fibras finas e muitas células é flexível e bem vascularizado, mas pouco resistente à tração")
L(59, "B4", "T1", "Denso: menos células, predomínio de fibras colágenas, menos flexível e mais resistente à tensão; modelado ou não modelado",
  "Mais colágeno e menos células dão resistência mecânica à custa de flexibilidade")
L(60, "B4", "T6", "Na pele, o frouxo logo abaixo da epiderme (mais células, fibras finas) contrasta com o denso mais fundo (feixes grossos, poucas células)")
L(61, "B4", "T1", "Denso modelado: feixes colágenos paralelos, resistentes à tração numa só direção; tendões e ligamentos",
  "O fibroblasto deposita as fibras alinhadas com a força que o tecido sofre")
L(62, "B4", "T1", "Denso não modelado: feixes em arranjo aleatório, resistentes à tração em várias direções; derme, bainhas de nervos, cápsulas de baço, ovário, rim e linfonodo",
  "Feixes em todas as direções formam uma trama que aguenta força vinda de qualquer lado")
L(63, "B4", "T6", "Micrografia do denso não modelado: feixes ondulados em várias direções, núcleos dispersos")
L(64, "B4", "T6", "Micrografia do denso modelado: feixes paralelos com núcleos de fibroblastos enfileirados entre eles")

# banco
it("Q0274", "prova", "q-0274", "B3", "T3", "Colágeno IV da lâmina basal forma rede, não fibras espessas como o tipo I (afirmativa E é a incorreta); fibroblasto é a célula mais comum; tipo I dá resistência à tensão; reticulares em órgãos hematopoiéticos",
   "O tipo de agregação do colágeno muda o que se vê ao microscópio: rede fina invisível × feixes grossos acidófilos", arquivo="banco")
it("Q0360", "prova", "q-0360", "B3", "T2", "GAGs ligam-se covalentemente a um eixo proteico formando proteoglicanos (V); colágeno é sintetizado pelo fibroblasto e termina a formação fora da célula (V); a matriz não é só colágeno e elastina (F)",
   "A fibrila só se forma fora da célula, depois que a procolágeno peptidase corta os peptídios de registro", arquivo="banco")
it("Q0366", "prova", "q-0366", "B3", "T6", "Fibras finas escuras e onduladas numa coloração especial identificam fibras elásticas (elastina)", arquivo="banco")

# resumo de veterano P2, aula 6 (p. 15-23)
F5 = {15: ("B2", "T2", "Resumo P2: conjuntivo vem do mesênquima (mesoderma); fibroblastos são as células mais comuns e sintetizam colágeno, elastina e substância fundamental", "A célula mesenquimal migra e diferencia-se no local"),
      16: ("B2", "T3", "Resumo P2: fibrócito (repouso) × fibroblasto (ativo); macrófagos vêm de monócitos e recebem nomes por tecido (Kupffer, Langerhans, osteoclasto); mastócitos com grânulos que encobrem o núcleo", "A atividade de síntese muda a morfologia"),
      17: ("B2", "T1", "Resumo P2: mastócito com receptores de IgE, histamina, heparina, ECF; plasmócitos vêm de linfócitos B e concentram-se onde bactérias penetram e nas inflamações; leucócitos entram por diapedese", "A IgE presa ao mastócito explica a resposta imediata"),
      18: ("B2", "T4", "Resumo P2: linfócitos B, T e NK; sinais da inflamação; adipócitos; residentes × transitórias; três tipos de fibra", "Cada célula transitória chega pelo sangue para uma função de defesa"),
      19: ("B3", "T2", "Resumo P2: síntese do colágeno I (RER, hidroxilação, glicosilação, tripla hélice, procolágeno, tropocolágeno, lisil oxidase); colagenases iniciam a degradação", "Cada etapa prepara a molécula para só polimerizar fora da célula"),
      20: ("B3", "T2", "Resumo P2: fibras reticulares (colágeno III, argirófilas); sistema elástico em três estágios: oxitalânicas, elaunínicas e elásticas", "A quantidade de elastina depositada sobre as microfibrilas define elasticidade × resistência à tração"),
      21: ("B3", "T1", "Resumo P2: substância fundamental; GAGs de ácido urônico e hexosamina em eixo proteico (escova); hidrofilia por grupos ácidos que ligam Na+; agregados com ácido hialurônico", "Cargas negativas e sulfato atraem cátions e água"),
      22: ("B4", "T1", "Resumo P2: glicoproteínas multiadesivas (fibronectina) e integrinas; frouxo × denso (não modelado na derme e cápsulas, modelado nos tendões)", "A orientação das fibras acompanha a direção da força")}
for p, (b, t, s, q) in F5.items():
    it(f"F5p{p}", "resumo", f"RESUMO_UC02_P2, p. {p}", b, t, s, q, arquivo="F5", paginas=[p])

# provas
it("F8p1", "prova", "P2 composta 108, p. 1", "B4", "T3", "P2: incorreta sobre o denso = 'matriz escassa' (o denso tem abundante matriz com colágeno, é pouco flexível e suporta tensão, encontrado na derme); lacunas: conjuntivo vascularizado, células sem junções, matriz de fibras e substância fundamental (água, proteoglicanos, glicoproteínas)",
   "Matriz abundante é a definição do conjuntivo; no denso ela é ainda mais rica em colágeno", arquivo="F8", paginas=[1])
it("F8p5", "prova", "P2 composta 108, p. 5", "B3", "T3", "P2: GAGs ligam-se covalentemente a eixo proteico (V); matriz não é só colágeno (F); plasmócitos derivam de linfócitos B (V)",
   "Proteoglicano = eixo proteico + GAGs; o plasmócito é o linfócito B diferenciado", arquivo="F8", paginas=[5])
it("F8p6", "prova", "P2 composta 108, p. 6", "B2", "T3", "P2: correta = plasmócitos participam da inflamação crônica; erradas: denso com apenas fibroblastos, macrófago secretando mediadores vasoativos (é o mastócito), mastócito com vesículas de anticorpos",
   "Cada célula tem seu papel: mastócito libera mediadores, plasmócito produz anticorpos", arquivo="F8", paginas=[6])
it("F9p1", "prova", "P2 histologia 2023, p. 1", "B1", "T3", "P2 2023: conjuntivo é vascularizado, com abundante matriz, suporta tensão, tem fibroblastos e macrófagos e participa da inflamação; incorreta = macrófagos com vesículas carregadas de anticorpos (isso é o plasmócito)",
   "Vascularização e matriz abundante separam o conjuntivo do epitélio", arquivo="F9", paginas=[1])
it("F9p5", "prova", "P2 histologia 2023, p. 5", "B3", "T2", "P2 2023: I e II corretas (proteoglicanos; colágeno termina fora da célula); lacunas: altamente vascularizado, fibroblasto, fibras colágenas e elásticas, glicoproteínas e íons sódio",
   "O colágeno só vira fibrila fora da célula", arquivo="F9", paginas=[5])
it("F9p7", "prova", "P2 histologia 2023, p. 7", "B4", "T6", "P2 2023: na pele, A = conjuntivo frouxo (sob a epiderme), B = denso não modelado (mais fundo)", arquivo="F9", paginas=[7])
it("F9p8", "prova", "P2 histologia 2023, p. 8", "B4", "T6", "P2 2023: o eixo da vilosidade é conjuntivo frouxo: mais células e menos matriz que o denso, células não justapostas como no epitélio, fibras proteicas", arquivo="F9", paginas=[8])
it("F9p9", "prova", "P2 histologia 2023, p. 9", "B3", "T6", "P2 2023: a figura de conjuntivo com fibras finas escuras mostra elastina (fibras elásticas)", arquivo="F9", paginas=[9])

# apostila de lâminas
it("F17p2", "apostila", "Apostila de lâminas UC2, p. 2", "B2", "T6", "Apostila: reconhecer fibroblasto e fibrócito no conjuntivo", arquivo="F17", paginas=[2])
it("F17p3", "apostila", "Apostila de lâminas UC2, p. 3", "B4", "T6", "Apostila: reconhecer macrófagos, célula gigante multinucleada, mastócito, denso não modelado, fibras colágenas, frouxo e denso modelado", arquivo="F17", paginas=[3])

# Liao p. 64-81
LI = {64: ("B1", "T5", "Liao: título da seção de conjuntivo", ""),
      65: ("B1", "T1", "Liao: conjuntivo engloba o propriamente dito, ósseo, sanguíneo e adiposo; funções de suporte, proteção, reparo, armazenamento e transporte; muito vascularizado, matriz abundante", "A matriz e os vasos definem o tecido"),
      66: ("B3", "T4", "Liao: matriz = fibras colágenas e reticulares (sistema colágeno), elásticas (sistema elastina) e substância fundamental (proteoglicanos e glicoproteínas)", "Dois sistemas de fibras e um gel"),
      67: ("B3", "T5", "Liao: colágeno principal componente, sintetizado por fibroblastos, cadeias em tripla hélice", ""),
      68: ("B3", "T1", "Liao: fibras reticulares finas em rede (colágeno III e glicídios), em órgãos hematopoiéticos, argirófilas", "Os açúcares associados ao colágeno III ligam os sais de prata e o PAS"),
      69: ("B3", "T1", "Liao: fibras elásticas de elastina hidrofóbica revestida por microfibrilas, elasticidade e resiliência", "A rede volta à forma depois de deformada"),
      70: ("B3", "T1", "Liao: substância fundamental aniônica, proteoglicanos em torno de ácido hialurônico, Na+ e água de solvatação", "As cargas negativas dos GAGs atraem Na+, que traz água de solvatação"),
      71: ("B2", "T4", "Liao: células vêm de células mesenquimais; residentes × transitórias", "Origem e permanência no tecido separam os dois grupos"),
      72: ("B2", "T1", "Liao: fibroblasto sintetiza a matriz, RER e Golgi desenvolvidos, núcleo eucromático; fibrócito quiescente com heterocromatina", "A síntese proteica define a morfologia"),
      73: ("B2", "T2", "Liao: macrófagos vêm de monócitos (célula-tronco hematopoiética), fagocitam com pseudópodes e podem fundir-se em células gigantes", "A fusão cerca partículas grandes"),
      74: ("B2", "T1", "Liao: mastócitos metacromáticos com grânulos de histamina, heparina e leucotrienos que sinalizam aos leucócitos", "Os grânulos disparam a resposta"),
      75: ("B2", "T5", "Liao: adipócitos com citoplasma reduzido pela gotícula de lipídio", ""),
      76: ("B2", "T3", "Liao: leucócitos e plasmócitos são transitórios; predomínio de plasmócitos indica inflamação crônica, de neutrófilos inflamação aguda", "O tipo de infiltrado data a inflamação"),
      77: ("B2", "T1", "Liao: plasmócitos vêm de linfócitos B, sintetizam imunoglobulinas, RER e Golgi evidentes, roda de carroça", "Síntese de anticorpo pede RER e Golgi"),
      78: ("B2", "T5", "Liao: leucócitos migram para o conjuntivo nas infecções; linfócitos como principais agentes", ""),
      79: ("B4", "T4", "Liao: classificação pelo componente predominante ou estrutura; especializados: elástico, mucoso, adiposo, reticular, embrionário; cartilagem, osso, sangue", "O nome segue o componente que predomina ou a organização das fibras"),
      80: ("B4", "T1", "Liao: frouxo com todos os elementos, resiste a pressão e pequenos atritos, mais células que o denso", "Poucas fibras, muita flexibilidade"),
      81: ("B4", "T1", "Liao: denso com menos células, predomínio de colágeno, modelado (paralelas, uma direção) × não modelado (várias direções)", "A orientação das fibras segue a força")}
for p, (b, t, s, q) in LI.items():
    if p == 64:
        continue
    it(f"F18p{p}", "apostila", f"Liao - Histologia, p. {p}", b, t, s, q, arquivo="F18", paginas=[p])

# monitoria de conjuntivo (F21, 13 p.)
MO = {1: ("B3", "T4", "Monitoria: funções do conjuntivo; matriz rica em colágeno (25–30% do peso seco) e a tabela dos tipos de colágeno (fibrilares I, II, III, V, XI; associados IX, XII, XIV; rede IV; ancoragem VII)", "A tabela agrupa os colágenos pela forma que tomam"),
      2: ("B3", "T1", "Monitoria: fibras elásticas (mais microfibrilas, mais flexíveis segundo a monitoria), substância fundamental com Na+ e ácido hialurônico, fibras reticulares argirófilas", "A monitoria afirma que mais microfibrilas aumentam a elasticidade; pelo Junqueira a elasticidade vem da elastina (as oxitalânicas, só microfibrilas, não são elásticas): o card segue o livro"),
      3: ("B2", "T1", "Monitoria: células vêm da célula mesenquimal; fibroblasto (RER, Golgi, eucromatina) e fibrócito reversível; mastócito metacromático; macrófago da linhagem hematopoiética, célula gigante", "Atividade de síntese e origem explicam a morfologia"),
      4: ("B4", "T1", "Monitoria: transitórias (neutrófilo, eosinófilo, linfócito, plasmócito com roda de carroça); inflamação aguda neutrofílica × crônica plasmocítica; frouxo × denso modelado × não modelado com exemplos", "O infiltrado indica a fase da inflamação"),
      5: ("B4", "T4", "Monitoria: especializados (elástico, reticular, mucoso, embrionário, adiposo) e cartilagem, osso e sangue", "A classificação separa os propriamente ditos dos de propriedades especiais"),
      6: ("B3", "T3", "Monitoria Q1–Q4: substância fundamental formada por moléculas diferentes (não semelhantes); funções verdadeiras; reticulares de colágeno III (não I); GAGs negativos atraem água", "As falsas trocam o tipo de colágeno ou a carga dos GAGs"),
      7: ("B4", "T3", "Monitoria Q5–Q7: frouxo com mais células e matriz pouco corada; denso não modelado resiste em várias direções", "A orientação das fibras define a resistência"),
      8: ("B2", "T4", "Monitoria Q8–Q10 e gabarito: residentes, transitórias, macrófago vem do monócito, mastócito na resposta imediata", "Origem e função de cada célula"),
      9: ("B3", "T6", "Monitoria prática: caracterizar as fibras (elásticas no mesentério, alvéolo e aorta; colágenas acidófilas; reticulares em prata)", ""),
      10: ("B2", "T6", "Monitoria prática: reconhecer fibroblasto, mastócito e macrófago com partículas fagocitadas", ""),
      11: ("B2", "T6", "Monitoria prática: reconhecer neutrófilos, eosinófilos, linfócitos e plasmócitos", ""),
      12: ("B4", "T6", "Monitoria prática: reconhecer denso modelado, frouxo e denso não modelado", ""),
      13: ("B4", "T6", "Gabarito da monitoria prática: fibras, células residentes e transitórias, tipos de conjuntivo e o queratinizado da pele", "")}
for p, (b, t, s, q) in MO.items():
    it(f"F21p{p}", "monitoria", f"Monitoria Conjuntivo, p. {p}", b, t, s, q, arquivo="F21", paginas=[p])

# simulado de conjuntivo (F33, 18 p.)
SI = {1: "Simulado Q1–Q2: frouxo (muitas células, fibras dispersas) e denso modelado (fibras na mesma direção, núcleos enfileirados)",
      2: "Simulado Q3: denso não modelado (fibras e núcleos dispersos)", 3: "Simulado Q4–Q5: frouxo e denso não modelado lado a lado",
      4: "Simulado Q6–Q8: denso não modelado, frouxo (1) × denso (2), denso modelado", 5: "Simulado Q9–Q10: denso modelado; frouxo sob o epitélio × denso não modelado",
      6: "Simulado Q11: fibroblasto (núcleo alongado discoide em matriz eosinofílica)", 7: "Simulado Q12: fibroblasto", 8: "Simulado Q13–Q14: fibroblasto; fibras reticulares só visíveis pela prata",
      9: "Simulado Q15–Q16: denso não modelado; fibras elásticas finas e eosinofílicas", 10: "Simulado Q17: denso modelado", 11: "Simulado Q18–Q21: fibroblasto, fibras colágenas grossas, frouxo, denso não modelado",
      12: "Simulado Q22–Q23: denso modelado; fibras elásticas", 13: "Simulado Q24–Q26: fibroblasto e célula gigante multinucleada (citoplasma grande, vários núcleos na periferia)",
      14: "Gabarito Q1–Q3: critérios de frouxo, denso modelado e não modelado", 15: "Gabarito Q4–Q9: frouxo × denso não modelado; denso modelado",
      16: "Gabarito Q10–Q16: fibroblasto, reticulares pela prata, denso não modelado", 17: "Gabarito Q17–Q23: fibras elásticas finas eosinofílicas, colágenas grossas",
      18: "Gabarito Q24–Q26: fibroblasto e célula gigante multinucleada"}
for p, s in SI.items():
    it(f"F33p{p}", "exercicio", f"Simulado de tecido conjuntivo, p. {p}", "B4" if p not in (6, 7, 8, 13, 18) else "B2", "T6" if p < 14 else "T3", s,
       "" if p < 14 else "O gabarito escreve 'fibras cartilagíneas' no frouxo; são fibras colágenas (divergência registrada). Critério: número de células, direção das fibras e dos núcleos", arquivo="F33", paginas=[p])

# Junqueira cap. 5 (F38), p. 110-137
J = {110: ("B2", "T2", "Junqueira: conjuntivo mantém a forma; fibroblastos originam-se localmente da célula mesenquimal, mastócitos, macrófagos e plasmócitos vêm da medula", "Fibroblasto nasce no local; as células de defesa chegam pela medula e pelo sangue"),
     111: ("B2", "T2", "Junqueira fig. 5.1: linhagens das células do conjuntivo a partir da célula mesenquimal e da célula-tronco hematopoiética", "Duas linhagens: mesenquimal local e hematopoiética da medula óssea"),
     112: ("B2", "T3", "Junqueira: fibroblasto ativo (núcleo grande, nucléolo, citoplasma basófilo, RER e Golgi) × fibrócito", "Síntese ativa de matriz pede núcleo claro, nucléolo, RER e Golgi"),
     113: ("B2", "T1", "Junqueira: fibrócito pouco RER; fibroblastos raramente se dividem no adulto; na cicatrização fibrócitos voltam a fibroblastos e miofibroblastos contraem a ferida; macrófagos fagocitam corantes vitais", "O reparo reativa a síntese e a contração"),
     114: ("B2", "T2", "Junqueira: monócito → macrófago no tecido; sistema fagocitário mononuclear (Kupffer, micróglia, Langerhans, osteoclasto); células epitelioides e gigantes de corpo estranho", "A mesma célula em estágios diferentes"),
     115: ("B2", "T1", "Junqueira: macrófago ativado e apresentação de antígeno; mastócitos na derme e tratos digestivo e respiratório, histamina e heparina, metacromasia pelos GAGs ácidos", "Radicais ácidos mudam a cor do corante"),
     116: ("B2", "T2", "Junqueira: mastócito do conjuntivo (heparina) × da mucosa (condroitin sulfato); origem na medula; receptor para IgE; anafilaxia; plasmócitos com citoplasma basófilo", "IgE presa dispara a degranulação"),
     117: ("B2", "T1", "Junqueira: plasmócito com núcleo excêntrico em roda de carroça, abundante nas inflamações crônicas; vêm de linfócitos B; leucócitos entram por diapedese", "Anticorpo como produto de exportação"),
     118: ("B2", "T7", "Junqueira: inflamação (vermelhidão, edema, calor, dor, perda de função) por mediadores, quimiotaxia e diapedese", "Mediadores aumentam fluxo e permeabilidade"),
     119: ("B3", "T4", "Junqueira: leucócitos não voltam ao sangue, exceto linfócitos; dois sistemas de fibras (colágeno e elástico); colágeno 30% do peso seco; grupos de colágeno por estrutura", "A forma de agregação define o grupo"),
     120: ("B3", "T4", "Junqueira tab. 5.3: tipo I (tensão), II (pressão, cartilagem), III (órgãos expansíveis, argirófilo), IV (rede), VII (ancoragem); lisil oxidase e periodicidade de 64 nm", "Cada tipo serve a uma exigência mecânica"),
     121: ("B3", "T6", "Junqueira figs. 5.15–5.17: fibrilas estriadas; tropocolágeno em tripla hélice que se sobrepõe em fibrilas, fibras e feixes", ""),
     122: ("B3", "T2", "Junqueira: etapas da biossíntese (preprocolágeno, hidroxilação dependente de vitamina C, glicosilação, peptídios de registro mantêm o procolágeno solúvel); escorbuto e osteogênese imperfeita", "Sem hidroxiprolina a tripla hélice fica instável"),
     123: ("B3", "T2", "Junqueira fig. 5.19: compartimentos intra e extracelular da síntese do colágeno, procolágeno peptidase e lisil oxidase", "A polimerização só começa fora da célula"),
     124: ("B3", "T1", "Junqueira: renovação lenta pela colagenase; fibras de colágeno I birrefringentes, acidófilas (rosa na eosina, vermelhas no sirius red); reticulares finas, invisíveis no HE, pretas na prata", "O arranjo paralelo das moléculas dá birrefringência"),
     125: ("B3", "T1", "Junqueira: reticulares PAS-positivas e argirófilas pelo alto teor de açúcar (6–12% de hexoses × 1% no colágeno I); abundantes em músculo liso, endoneuro e órgãos hematopoéticos", "Mais açúcar ligado à fibra significa mais prata e mais PAS na coloração"),
     126: ("B3", "T6", "Junqueira figs. 5.22–5.23: rede de reticulares na adrenal pela prata; fibrilas reticulares finas × colágenas grossas ao ME", ""),
     127: ("B3", "T2", "Junqueira: reticulares em órgãos que mudam de volume; sistema elástico em três estágios a partir das microfibrilas de fibrilina (oxitalânicas)", "A fibrilina é o arcabouço onde a elastina se deposita"),
     128: ("B3", "T1", "Junqueira: elaunínicas e elásticas; oxitalânicas resistem à tração sem elasticidade; elastina com desmosina e isodesmosina; lâminas elásticas fenestradas; Marfan; substância fundamental lubrifica e é barreira", "Ligações cruzadas tornam a elastina extensível"),
     129: ("B3", "T1", "Junqueira: GAGs (ácido urônico + hexosamina), todos sulfatados exceto o ácido hialurônico; proteoglicanos em escova, 80–90% carboidrato, ligam Na+ e água de solvatação; ligam fatores de crescimento", "Grupos ácidos e sulfato atraem cátions e água"),
     130: ("B3", "T1", "Junqueira: síntese dos proteoglicanos no RER e Golgi; hialuronidase bacteriana facilita a invasão; glicoproteínas multiadesivas (fibronectina, laminina); integrinas ligam matriz e actina", "Destruir o ácido hialurônico reduz a viscosidade que barra bactérias"),
     131: ("B3", "T5", "Junqueira: estruturas da fibronectina e da laminina; fluido tissular semelhante ao plasma", ""),
     132: ("B3", "T6", "Junqueira figs. 5.32–5.34: laminina nas lâminas basais; integrina ligando matriz e actina", ""),
     134: ("B4", "T1", "Junqueira: frouxo (todos os elementos, fibroblastos e macrófagos, flexível) × denso (menos células, colágeno, resistente); não modelado (derme) × modelado (tendão, fibroblastos alinhados à força)", "O fibroblasto orienta as fibras pela força"),
     135: ("B4", "T5", "Junqueira: tendão com feixes primários e secundários e bainha com líquido semelhante ao sinovial", ""),
     136: ("B4", "T5", "Junqueira: tecido elástico (ligamentos amarelos) e reticular (células reticulares em órgãos linfoides e hematopoéticos)", ""),
     137: ("B4", "T5", "Junqueira: tecido mucoso gelatinoso, rico em ácido hialurônico (geleia de Wharton do cordão umbilical)", "")}
for p, (b, t, s, q) in J.items():
    it(f"F38p{p}", "livro", f"Junqueira cap. 5, p. {p}", b, t, s, q, arquivo="F38", paginas=[p])
it("F38p133", "livro", "Junqueira cap. 5, p. 133", "B3", "T1", "Junqueira: troca de fluido pelos capilares (pressão hidrostática × coloidosmótica) e edema",
   arquivo="F38", paginas=[133], fora="não dado na aula: troca de fluido e edema são da fisiologia e da patologia; a aula só cita transporte como função")

lista = {
    "versao": 2,
    "o_que_a_aula_ensina": "O tecido conjuntivo propriamente dito: um tecido vascularizado de células espalhadas numa matriz abundante que elas mesmas produzem; quem são as células residentes (fibroblasto, macrófago, mastócito, adipócito) e transitórias (leucócitos, plasmócito), de onde vêm e o que fazem; como é feita a matriz (colágenos, fibras reticulares e elásticas, substância fundamental hidrófila) e como a organização das fibras define frouxo, denso modelado e denso não modelado, reconhecidos na lâmina.",
    "onde_se_encaixa": "Segunda aula de histologia da UC02 (P1), depois do epitélio que ele sustenta e nutre; base para adiposo, cartilagem, osso, sangue, inflamação e reparo (UC03) e para o estroma de todos os órgãos.",
    "o_que_lembrar": "Matriz abundante e vascularização como definição; origem e função de cada célula; síntese do colágeno e por que só polimeriza fora; tipos de colágeno e de fibra; por que a substância fundamental é hidrófila; frouxo × denso e modelado × não modelado com a direção da força e os exemplos.",
    "clinica_e_tema": False, "motivo_clinica": "",
    "blocos": blocos, "itens": itens, "laminas_sem_conteudo": SEM,
    "paginas_sem_conteudo": {
        "F8": {"2": "outra aula: questões de epitélio (aula 01)", "3": "outra aula: questões de epitélio (aula 01)", "4": "outra aula: questões de epitélio (aula 01)"},
        "F9": {"2": "outra aula: histogênese glandular (aula 01)", "3": "outra aula: epitélio queratinizado (aula 01)", "4": "outra aula: questões de epitélio (aula 01)", "6": "outra aula: metástase (Interação epitélio-conjuntivo)"},
        "F5": {"23": "início da aula de tecido adiposo (outra aula); a linha do tendão entra no item p. 22"},
        "F17": {},
        "F18": {"64": "título de seção (Tecido Conjuntivo)"},
    },
    "trechos": {"F5": "15-23", "F8": "1-6", "F9": "1-9", "F17": "2-3", "F18": "64-81", "F21": "1-13", "F33": "1-18", "F38": "110-137"},
}
(R / "lista.json").write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "itens")
