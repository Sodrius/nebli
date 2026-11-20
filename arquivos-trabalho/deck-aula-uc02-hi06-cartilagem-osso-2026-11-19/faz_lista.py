# Gera lista.json (versão 2) da aula UC02 Histologia 06 Tecido cartilaginoso e ósseo (159 lâminas, duas aulas).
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


def L(n, b, t, s, q="", fora="", sufixo=""):
    it(f"L{n}{sufixo}", "lamina", str(n), b, t, s, q, fora=fora)


blocos = [
    {"id": "B1", "laminas": [3, 16], "papel": "principio", "titulo": "Cartilagem: funções e características gerais"},
    {"id": "B2", "laminas": [17, 20], "papel": "principio", "titulo": "Pericôndrio"},
    {"id": "B3", "laminas": [21, 30], "papel": "principio", "titulo": "Condroblastos e condrócitos"},
    {"id": "B4", "laminas": [31, 42], "papel": "principio", "titulo": "Matriz cartilaginosa"},
    {"id": "B5", "laminas": [43, 46], "papel": "principio", "titulo": "Crescimento da cartilagem"},
    {"id": "B6", "laminas": [47, 60], "papel": "principio", "titulo": "Hialina, elástica e fibrocartilagem"},
    {"id": "B7", "laminas": [61, 63], "papel": "principio", "titulo": "Degeneração, regeneração e questões de cartilagem"},
    {"id": "B8", "laminas": [65, 74], "papel": "principio", "titulo": "Osso: definição, funções e matriz"},
    {"id": "B9", "laminas": [75, 105], "papel": "principio", "titulo": "Células do osso"},
    {"id": "B10", "laminas": [106, 111], "papel": "principio", "titulo": "Ossos, periósteo e endósteo"},
    {"id": "B11", "laminas": [112, 128], "papel": "principio", "titulo": "Tipos de tecido ósseo: compacto × esponjoso, primário × lamelar, Havers"},
    {"id": "B12", "laminas": [130, 136], "papel": "principio", "titulo": "Ossificação intramembranosa"},
    {"id": "B13", "laminas": [137, 152], "papel": "principio", "titulo": "Ossificação endocondral e crescimento"},
    {"id": "B14", "laminas": [153, 159], "papel": "principio", "titulo": "Remodelação, reparo de fratura, resumo e questões"},
]
SEM = {"1": "capa", "2": "bibliografia (referência declarada: Junqueira caps. 7 e 8)", "4": "esquema de histogênese em tripoblásticos sem texto próprio; a origem mesenquimal entra em L11",
       "5": "título (tecido cartilaginoso)", "6": "sumário", "7": "repete L9 (funções, acumulativa)", "8": "repete L9 (funções, acumulativa)", "10": "repete L12 (características, acumulativa)",
       "17": "título (cartilagem hialina)", "18": "repete L20 (pericôndrio, versão completa)", "22": "condroblasto com lipídios e glicogênio; a secreção de matriz entra em L21",
       "29": "figura com texto ilegível (OCR quebrado), sem conteúdo novo", "30": "repete L28", "33": "repete L32 e L34", "36": "figura do agregado, entra em L35",
       "44": "figura do crescimento intersticial, entra em L43", "45": "figura do crescimento aposicional, entra em L43", "47": "título (hialina)", "49": "título que abre L50–L59",
       "50": "repete L51 (elástica)", "53": "repete L55 e L57 (fibrocartilagem intermediária)", "60": "tabela-resumo dos tipos, repete L51, L57 e L59", "64": "intervalo",
       "65": "título (tecido ósseo)", "66": "sumário", "71": "repete L70", "78": "figura de osteoblastos, entra em L77", "82": "figura do esquema de células (osteoide), repete L69", "88": "figura de osteócito, entra em L86", "80": "repete L79", "84": "figura das junções, entra em L83",
       "92": "figura com texto ilegível (OCR quebrado), repete L69", "99": "figura de osteoclasto, entra em L96", "100": "repete L98 (região basolateral sem texto novo)",
       "103": "repete L75", "104": "repete L69", "111": "repete L107", "113": "repete L112", "115": "título que abre L116–L122", "119": "figura em inglês, repete L118",
       "121": "repete L122", "126": "figura dos tipos, repete L118", "127": "repete L122", "129": "intervalo", "135": "repete L134", "141": "figura, repete L140",
       "142": "figura, repete L140", "144": "figura da endocondral, repete L143", "145": "figura, repete L146", "147": "figura, repete L146", "150": "figura, repete L149",
       "152": "figura com texto ilegível (OCR quebrado)", "156": "figura do reparo, repete L154–L155", "157": "resumo dos pontos importantes, repete os blocos"}

# ── cartilagem: funções e características
L(3, "B1", "T4", "Formas especializadas de conjuntivo: adiposo, cartilaginoso, ósseo e hematopoético", "São conjuntivos porque têm células espalhadas em matriz que elas produzem")
L(9, "B1", "T4", "Funções da cartilagem: suporte de tecidos moles e forma, revestimento das superfícies articulares (deslizamento e absorção de choque), formação e crescimento dos ossos longos", "A matriz firme e hidratada aguenta pressão e é lisa")
L(11, "B1", "T1", "A cartilagem tem origem mesenquimal (mesodérmica)", "Como todo conjuntivo, nasce do mesênquima")
L(12, "B1", "T1", "Cartilagem: conjuntivo especializado de células e abundante matriz extracelular, geralmente avascular", "A matriz é o elemento funcional, as células são poucas")
L(13, "B1", "T2", "Sem vasos, a cartilagem é nutrida por difusão a partir dos capilares do pericôndrio ou do líquido sinovial nas articulares; não tem vasos linfáticos nem nervos; às vezes vasos só a atravessam", "Nutrientes chegam por difusão pela água da matriz, o que limita a espessura")
L(14, "B1", "T2", "Consistência rígida pela matriz, 95% do volume e elemento funcional do tecido", "A rigidez vem das ligações entre GAG, colágeno e água")
L(15, "B1", "T1", "Em geral envolta por pericôndrio, exceto a fibrocartilagem e as cartilagens articulares", "As articulares são nutridas pelo líquido sinovial")
L(16, "B1", "T4", "Tipos de cartilagem: hialina, elástica e fibrosa (fibrocartilagem)", "O tipo de fibra na matriz define cada uma")
# ── pericôndrio
L(19, "B2", "T3", "Pericôndrio tem duas camadas: fibrosa externa e condrogênica interna", "A camada interna tem células que viram condroblastos")
L(20, "B2", "T2", "Pericôndrio: conjuntivo denso com vasos sanguíneos e linfáticos (nutre, oxigena e remove metabólitos), colágeno I e fibras elásticas por fora, condroblastos por dentro; envolve as hialinas exceto as articulares", "Os vasos que faltam na cartilagem ficam no pericôndrio")
# ── células
L(21, "B3", "T3", "Condroblastos e condrócitos diferem pelo grau de maturidade; ambos secretam matriz", "O condroblasto ainda está ativo na periferia, o condrócito ficou preso na matriz")
L(23, "B3", "T6", "O condrócito ocupa uma cavidade da matriz, a lacuna", "A matriz secretada em volta deixa a célula numa cavidade")
L(24, "B3", "T1", "Condrócitos são mais arredondados e ficam nas camadas mais profundas; na periferia as células são alongadas", "Ao amadurecer a célula se afasta da superfície e se arredonda")
L(25, "B3", "T2", "Condrócitos têm reentrâncias e saliências na superfície", "Aumentam a área de troca com a matriz, importante para quem vive longe dos vasos")
L(26, "B3", "T2", "Condrócitos têm metabolismo anaeróbio; nutrição por difusão limita o tamanho da cartilagem", "Sem capilares, a tensão de oxigênio é baixa e a glicose vira lactato")
L(27, "B3", "T2", "Grupos isógenos: condrócitos originados de um único condroblasto", "As filhas da mitose ficam presas juntas pela matriz")
L(28, "B3", "T1", "Condrócitos secretam colágeno (principalmente tipo II), proteoglicanos e glicoproteínas como a condronectina", "São as células que mantêm a matriz")
# ── matriz
L(31, "B4", "T4", "Matriz hialina: colágeno tipo II, proteoglicanos, glicoproteínas multiadesivas (condronectina), ácido hialurônico, GAGs (condroitina, queratana); consistência firme por ligações eletrostáticas", "A função depende da estrutura da matriz")
L(32, "B4", "T1", "Fibras de colágeno tipo II resistem à tensão", "Fibrilas de colágeno II aguentam a tração enquanto os proteoglicanos aguentam a compressão")
L(34, "B4", "T1", "Proteoglicano = eixo proteico com cadeias de GAG não ramificadas", "Os GAG são os pelos de uma escova presa ao cerne")
L(35, "B4", "T2", "Proteoglicanos se ligam ao ácido hialurônico formando agregados de proteoglicanos, ligados às fibras de colágeno II", "O agregado enorme dá rigidez e prende água")
L(37, "B4", "T2", "GAGs ácidos prendem muita água de solvatação: absorção de choque, consistência firme, difusão de metabólitos", "Cargas negativas atraem água, que funciona como mola")
L(38, "B4", "T1", "Composição: água intercelular 60–80%, colágeno 15%, proteoglicanos 9%, glicoproteínas 5%, células 3–5%", "Quase tudo é água presa à matriz, e por isso ela amortece e deixa nutrientes difundirem")
L(39, "B4", "T2", "Condronectina liga condrócitos, colágeno II e GAGs, responde a sinais mecânicos, elétricos e químicos e direciona a síntese dos condrócitos", "Liga a célula ao arcabouço e informa a célula")
L(40, "B4", "T3", "Matriz não uniforme: capsular, territorial e interterritorial ao redor dos grupos isógenos; células se separam produzindo matriz, com metaloproteinases", "Perto da célula há mais proteoglicano, mais longe mais colágeno")
L(41, "B4", "T2", "Matriz capsular: faixa estreita em volta dos condrócitos, rica em proteoglicanos e colágeno VI, muito basófila", "Os GAG sulfatados ácidos dão a basofilia")
L(42, "B4", "T1", "A lacuna pode ter um ou mais condrócitos (grupo isógeno)", "Depois da mitose as filhas ficam na mesma lacuna")
# ── crescimento
L(43, "B5", "T3", "Crescimento intersticial: mitose dos condrócitos dentro da massa; aposicional: células do pericôndrio acrescentam cartilagem na superfície", "Um cresce de dentro, o outro por fora")
L(46, "B5", "T2", "As novas células produzem matriz, então a cartilagem cresce mais que o número de células; o intersticial ocorre no início, o aposicional predomina depois", "A matriz rígida impede a divisão interna")
# ── tipos
L(48, "B6", "T2", "Hialina forma moldes no feto substituídos por osso (ossificação endocondral); o crescimento em comprimento depende do crescimento intersticial dela", "O esqueleto começa como cartilagem hialina")
L(51, "B6", "T3", "Elástica: avascular, com pericôndrio, com fibras elásticas; mais flexível; na orelha, epiglote e laringe", "A elastina deixa dobrar e voltar")
L(52, "B6", "T1", "Fibrocartilagem resiste à deformação sob estresse", "Muito colágeno I aguenta tração e compressão")
L(54, "B6", "T6", "Tendão (conjuntivo denso modelado, fibrócitos alongados) × fibrocartilagem do disco (condrócitos arredondados em lacunas)", "Núcleo redondo em lacuna é condrócito, núcleo alongado é fibrócito")
L(55, "B6", "T1", "Fibrocartilagem: intermediária entre conjuntivo denso e hialina, sem pericôndrio, sempre associada a conjuntivo denso", "Ela se mistura ao conjuntivo denso vizinho")
L(56, "B6", "T1", "Na fibrocartilagem os condrócitos formam fileiras", "Ficam entre feixes paralelos de colágeno")
L(57, "B6", "T1", "Matriz da fibrocartilagem: colágeno tipo I (de conjuntivo denso) e tipo II, proporção variável", "Por ser intermediária, herda o colágeno I do conjuntivo denso e o II da hialina")
L(58, "B6", "T2", "Matriz da fibrocartilagem acidófila pelo colágeno; substância fundamental escassa, só perto das lacunas", "Muito colágeno, proteína básica que pega eosina, e pouco GAG ácido que daria basofilia")
L(59, "B6", "T4", "Fibrocartilagem nos discos intervertebrais, inserção de tendões e ligamentos e sínfise púbica", "Lugares de tração e compressão")
# ── degeneração
L(61, "B7", "T2", "Degeneração da hialina: calcificação da matriz com morte das células, no envelhecimento", "Cristais na matriz bloqueiam a difusão e as células morrem")
L(62, "B7", "T2", "Cartilagem regenera mal e de forma incompleta no adulto; em lesões extensas o pericôndrio forma cicatriz de conjuntivo denso", "Sem vasos e com poucas células, o reparo depende do pericôndrio")
L(63, "B7", "T3", "Falsas da lâmina: cartilagem tem pouca matriz; sempre tem pericôndrio; grupos isógenos vêm de fibroblastos; colágeno segura a água; tendão é fibrocartilagem; elástica só intersticial; fibrocartilagem forma ossos", "Cada falsa inverte um conceito do bloco", sufixo="")
# ── osso
L(67, "B8", "T2", "Osso: conjuntivo especializado cuja matriz mineralizada o torna rígido; muito vascularizado e metabolicamente ativo", "A mineralização é o que distingue o osso")
L(68, "B8", "T4", "Funções do osso: sustentação e proteção; reservatório de cálcio e fosfato que regula a calcemia", "O mineral pode ser liberado ao sangue")
L(69, "B8", "T6", "Esquema: osteoblastos sobre a matriz neoformada (osteoide), osteócitos na matriz, osteoclasto reabsorvendo", "Cada célula ocupa um lugar diferente na superfície ou dentro do osso")
L(70, "B8", "T3", "Matriz óssea: inorgânica 50–60% e orgânica 40–50%", "A parte mineral dá dureza, a orgânica flexibilidade")
L(72, "B8", "T2", "Parte inorgânica: hidroxiapatita de cálcio e fosfato com capa de hidratação que facilita troca de íons com o líquido intersticial", "A água em volta do cristal permite trocar cálcio rapidamente")
L(73, "B8", "T4", "Parte orgânica: colágeno tipo I (90%) e proteínas não colagenosas (proteoglicanos, glicoproteínas da mineralização, proteínas dependentes de vitamina K, fatores de crescimento como BMP)", "As glicoproteínas ajudam a mineralizar")
L(74, "B8", "T2", "Hidroxiapatita + colágeno dão dureza e resistência: sem mineral o osso fica flexível, sem colágeno fica quebradiço", "Cada componente responde por uma propriedade")
# ── células
L(75, "B9", "T4", "Células do osso: osteoblastos, osteócitos, osteoclastos, células de revestimento ósseo e osteoprogenitoras", "Cada uma tem papel e origem próprios")
L(76, "B9", "T1", "Osteoblasto deriva de célula osteoprogenitora (das células-tronco mesenquimais) e secreta a matriz", "Linhagem mesenquimal, como o fibroblasto")
L(77, "B9", "T6", "Osteoblastos ficam na superfície óssea lado a lado, numa camada", "Lembram um epitélio simples sobre a matriz")
L(79, "B9", "T2", "Osteoblasto tem citoplasma muito basófilo por RER e ribossomos abundantes", "Sintetiza muita proteína (colágeno I)")
L(81, "B9", "T2", "Osteoblastos sintetizam a parte orgânica; fosfatase alcalina e osteocalcina no sangue marcam atividade osteoblástica", "Fosfatase alcalina e osteocalcina são feitas pelo osteoblasto, então sobem quando ele trabalha")
L(83, "B9", "T2", "Osteoblastos iniciam a mineralização e se comunicam por junções comunicantes", "Concentram fosfato de cálcio na matriz")
L(85, "B9", "T2", "Osteoblasto aprisionado na matriz reduz atividade e vira osteócito", "A matriz que ele secretou o envolve")
L(86, "B9", "T6", "Osteócito ocupa lacuna na matriz óssea", "Cada lacuna tem um osteócito")
L(87, "B9", "T2", "Prolongamentos dos osteócitos correm em canalículos e se ligam por junções comunicantes; transporte limitado a cerca de 100 µm", "A matriz calcificada não deixa difundir, então a nutrição vai pelos canalículos")
L(89, "B9", "T1", "Osteócito tem pouca atividade sintética", "Pouco RER e cromatina condensada")
L(90, "B9", "T2", "Osteócitos mantêm a matriz óssea; sua morte é seguida de reabsorção", "Sem a célula a matriz é removida")
L(91, "B9", "T2", "Osteócito faz mecanotransdução: responde às forças aplicadas ao osso e sinaliza; estados quiescente, formador e de reabsorção", "Sente a carga e orienta a remodelação")
L(93, "B9", "T1", "Osteoclastos: multinucleados, ramificados, gigantes, móveis; reabsorvem osso", "Grande área de contato para dissolver matriz")
L(94, "B9", "T2", "Osteoclastos vêm da fusão de progenitores hematopoéticos da linhagem monócito-macrófago (até 30 núcleos); citocinas e inflamação estimulam a reabsorção", "Por isso são parentes dos macrófagos")
L(95, "B9", "T2", "RANKL de células estromais e osteoblastos liga o RANK dos precursores e ativa os osteoclastos", "O osteoblasto controla o osteoclasto")
L(96, "B9", "T1", "Osteoclasto é grande e polarizado, numa concavidade rasa da matriz, a lacuna de Howship", "Ele escava a lacuna onde trabalha")
L(97, "B9", "T2", "Zona clara (de vedação): anel com actina que delimita o compartimento de reabsorção", "Sela o espaço para o ácido não escapar")
L(98, "B9", "T2", "Borda franzida: região em contato com o osso, aumenta a superfície de secreção", "Mais membrana para bombear ácido e enzimas")
L(101, "B9", "T2", "Osteoclasto secreta ácido e colagenases; após a reabsorção entra em apoptose", "O ácido dissolve o mineral e a colagenase digere o colágeno")
L(102, "B9", "T2", "Osso tratado com ácido clorídrico perde o mineral e o colágeno fica intacto; é preciso colagenase para a parte orgânica", "Ácido e enzima atacam partes diferentes")
L(105, "B9", "T3", "Osteoprogenitoras (mesenquimais) originam osteoblastos; células de revestimento são osteoblastos que ficaram na superfície quando a deposição parou", "Reserva para crescimento e reparo")
# ── ossos, periósteo, endósteo
L(106, "B10", "T4", "Ossos são órgãos (tecido ósseo + outros conjuntivos, vasos e nervos); longos, curtos, planos e irregulares", "Tecido ósseo é o componente, osso é o órgão")
L(107, "B10", "T6", "Esquema da diáfise: periósteo (camadas fibrosa e celular), lamelas circunferenciais, endósteo, fibras perfurantes", "Mostra onde fica cada membrana")
L(108, "B10", "T3", "Periósteo reveste por fora e endósteo por dentro; ambos têm células progenitoras", "As membranas fornecem osteoblastos")
L(109, "B10", "T2", "Periósteo: camada superficial de colágeno e fibroblastos com vasos que entram pelos canais de Volkmann; camada interna com osteoprogenitoras; fibras de Sharpey prendem o periósteo ao osso", "Fixação firme para tendões e ligamentos")
L(110, "B10", "T2", "Endósteo: camada fina de células osteogênicas que reveste esponjoso, canal medular, Havers e Volkmann; periósteo e endósteo nutrem e fornecem osteoblastos", "Base do crescimento e do reparo")
# ── tipos de tecido ósseo
L(112, "B11", "T3", "Macroscopicamente: osso compacto (denso) e esponjoso (trabecular)", "Mesma histologia, arranjo diferente")
L(114, "B11", "T2", "No osso longo: medula óssea nas cavidades; vermelha (hematógena) no recém-nascido, amarela por infiltração de gordura", "A medula ocupa o esponjoso e o canal medular")
L(116, "B11", "T2", "Osso primário (não lamelar) aparece primeiro no embrião e no reparo, é temporário e substituído; no adulto só em alvéolos dentários, suturas e inserções de tendão", "É o osso feito às pressas, depositado antes de haver organização mecânica, e por isso é trocado")
L(117, "B11", "T3", "Primário: fibras colágenas aleatórias, menos mineral, mais osteócitos por matriz", "Fibras desorganizadas dão menos resistência")
L(118, "B11", "T6", "Imagem comparando osso primário (osteócitos irregulares) e lamelar (osteócitos em lamelas)", "A distribuição dos osteócitos denuncia o arranjo das fibras")
L(120, "B11", "T1", "Osso lamelar: fibras colágenas em lamelas de 3 a 7 µm", "As fibras se alternam entre lamelas, dando resistência")
L(122, "B11", "T4", "Lamelas paralelas (circunferenciais externo e interno, intersticiais) ou concêntricas (sistemas de Havers, ósteons)", "Paralelas acompanham as superfícies do osso, concêntricas envolvem os vasos do canal de Havers")
L(123, "B11", "T6", "Sistema de Havers (ósteon): lamelas concêntricas em volta do canal de Havers com vasos e nervos", "Unidade do osso compacto")
L(124, "B11", "T1", "Substância cimentante: matriz mineralizada com pouco colágeno entre grupos de lamelas", "Por ter pouco colágeno, a linha de cimento marca o limite de cada ósteon depositado")
L(125, "B11", "T6", "Ósteon em corte transversal com canal central, lamelas e lacunas", "Reconhecer o ósteon na lâmina")
L(128, "B11", "T2", "Tecido ósseo é dinâmico, constantemente remodelado", "Ósteons velhos são reabsorvidos e viram lamelas intersticiais")
# ── intramembranosa
L(130, "B12", "T3", "Histogênese: ossificação intramembranosa e endocondral", "Uma dentro de membrana conjuntiva, outra sobre molde de cartilagem")
L(131, "B12", "T4", "A intramembranosa forma o teto do crânio; a endocondral substitui a cartilagem do crânio embrionário e forma ossos dos membros, vértebras e costelas", "Ossos chatos do crânio vêm de membrana, ossos que precisam crescer em comprimento vêm de molde")
L(132, "B12", "T1", "Intramembranosa forma frontal, parietal, partes do occipital, temporal e maxilares; contribui para ossos curtos e espessura dos longos", "Esses ossos se formam dentro de membrana conjuntiva, sem passar por cartilagem")
L(133, "B12", "T2", "Na intramembranosa, agregados de células mesenquimais em conjuntivo bem vascularizado se diferenciam direto em osteoblastos produtores de osteoide, sem cartilagem antes", "As células do mesênquima já viram osteoblastos, então não há molde de cartilagem")
L(134, "B12", "T1", "Centro de ossificação primária: local da membrana onde a ossificação começa", "Dali a ossificação cresce radialmente")
L(136, "B12", "T6", "Figura da ossificação intramembranosa (osteoblastos em traves de osso primário dentro do mesênquima)", "Reconhecer traves sem cartilagem")
# ── endocondral
L(137, "B13", "T2", "Endocondral: molde de cartilagem hialina modificado e invadido por osteoblastos e capilares; forma ossos curtos e longos", "A cartilagem só serve de apoio")
L(138, "B13", "T6", "Figura da sequência endocondral (molde, colar ósseo, centros primário e secundário)", "Ver a ordem dos eventos")
L(139, "B13", "T2", "Processo 1: condrócitos hipertrofiam, matriz reduz a tabiques, mineraliza e os condrócitos morrem por apoptose", "Matriz calcificada não deixa nutriente chegar")
L(140, "B13", "T2", "Processo 2: capilares e células osteogênicas invadem as cavidades; osteoblastos depositam osso sobre os tabiques de cartilagem calcificada (espícula mista)", "Osso não vem da transformação da cartilagem")
L(143, "B13", "T1", "Centro primário de ossificação na diáfise", "É o primeiro centro, no meio da diáfise, de onde a ossificação se alastra para as pontas")
L(146, "B13", "T2", "Cartilagem articular persiste por toda a vida e não forma osso; disco epifisário responde pelo crescimento longitudinal e some por volta dos 20 anos, parando o crescimento", "Enquanto há disco há crescimento em comprimento")
L(148, "B13", "T6", "Picrosirius-hematoxilina: colágeno II da cartilagem em roxo, colágeno I do osso novo em vermelho", "A cor diferencia cartilagem calcificada e osso")
L(149, "B13", "T4", "Crescimento em comprimento pelo disco epifisário, com as zonas de repouso, proliferação (seriada), hipertrófica, calcificada e ossificação", "Cada zona é uma etapa da endocondral")
L(151, "B13", "T2", "Crescimento em largura da diáfise por aposição no periósteo com reabsorção interna que alarga o canal medular", "Ossificação intramembranosa periosteal")
# ── remodelação e reparo
L(153, "B14", "T2", "Tecido ósseo é plástico e remodela a estrutura interna conforme as forças", "Formação e reabsorção acopladas")
L(154, "B14", "T4", "Reparo de fratura: hemorragia, neutrófilos e macrófagos limpam, fibroblastos e capilares formam tecido de granulação, conjuntivo e cartilagem formam o calo mole", "Primeiro forma-se um molde mole de granulação, conjuntivo e cartilagem, que depois ossifica")
L(155, "B14", "T4", "Osteoprogenitoras do periósteo e endósteo viram osteoblastos, o calo vira calo ósseo (osso primário), a cartilagem é substituída como na endocondral e depois o calo é remodelado em lamelar", "Como o calo ósseo é remodelado em lamelar, o osso consolida sem cicatriz")
L(158, "B14", "T3", "Falsas da lâmina: osso não é epitélio; não é cartilagem mineralizada; é metabolicamente ativo; matriz madura mantém parte orgânica", "Cada falsa inverte um conceito")
L(159, "B14", "T3", "Falsas da lâmina: osteócito não é o produtor principal; osteoblastos não vêm de osteócitos; remodelação usa osteoblastos e osteoclastos; intramembranosa não usa cartilagem; células mesenquimais viram osteoblastos na intramembranosa; disco epifisário dá crescimento longitudinal", "Cada falsa inverte um conceito")

# ── simulado (F2) e resumo de aluno (F1), mapa mental (F6)
SIM = {1: ("B6", "Q1–Q3: cartilagem hialina e pericôndrio (condrócitos em matriz basófila)"), 2: ("B6", "Q4–Q5: hialina × elástica"), 3: ("B6", "Q6–Q7: elástica corada para fibras e fibrocartilagem"),
       4: ("B6", "Q8: fibrocartilagem com condrócitos em fileiras"), 5: ("B6", "Q9–Q10: fibrocartilagem sem pericôndrio e cartilagem com pericôndrio"), 6: ("B3", "Q11–Q12: grupos isógenos"),
       7: ("B5", "Q13–Q15: grupos isógenos e condrócitos em coluna"), 8: ("B11", "Q16–Q18: osso desgastado com lacunas, canalículos, lamelas e canal de Havers"),
       9: ("B9", "Q19–Q20: canalículos e osteócito em lacuna"), 10: ("B13", "Q21: placa epifisária"), 11: ("B11", "Q22: osso primário (não lamelar)"), 12: ("B11", "Q23–Q24: osso lamelar e primário")}
for p, (b, s) in SIM.items():
    it(f"F2p{p}", "exercicio", f"Simulado de cartilaginoso e ósseo, p. {p}", b, "T6", "Simulado: " + s, "Reconhecer o tecido pela forma e arranjo das células e pela cor da matriz", arquivo="F2", paginas=[p])
it("F2p13", "exercicio", "Simulado, gabarito p. 13–15", "B6", "T6", "Gabarito do simulado: hialina com matriz basófila, elástica com matriz rosada nas fibras, fibrocartilagem com condrócitos enfileirados sem pericôndrio, pericôndrio com camadas, grupo isógeno, ósteon, canalículo, lamela, osteócito, placa epifisária, primário × lamelar", "Os critérios de identificação de cada lâmina", arquivo="F2", paginas=[13, 14, 15])
RA = {1: ("B6", "Resumo: cartilagem hialina em traqueia e septo; articular nutrida só pelo líquido sinovial; funções"), 2: ("B6", "Resumo: elástica (orelha, epiglote, tuba) e fibrocartilagem (disco, menisco, sínfise), sem pericôndrio"),
      3: ("B4", "Resumo: componentes da matriz e papel de cada um, ácido hialurônico como eixo"), 4: ("B4", "Resumo: matriz capsular, territorial e interterritorial; pericôndrio de duas camadas; crescimento intersticial × aposicional"),
      5: ("B7", "Resumo: questões teóricas de funções e características"), 6: ("B2", "Resumo: questões sobre pericôndrio e células"), 7: ("B6", "Resumo: questões de hialina, elástica e fibrocartilagem"),
      8: ("B6", "Resumo: exercício de identificação das cartilagens"), 9: ("B7", "Resumo: gabarito das teóricas (condroblasto não é célula-tronco; camada condrogênica é interna)"), 10: ("B6", "Resumo: gabarito das práticas e esquema de grupo isógeno, matrizes e pericôndrio")}
for p, (b, s) in RA.items():
    it(f"F1p{p}", "resumo", f"Aula 5 - Tecido Cartilaginoso (monitoria 2025), p. {p}", b, "T3" if p not in (8, 10) else "T6", s, "Confirma o conteúdo das lâminas e as pegadinhas de prova", arquivo="F1", paginas=[p])
it("F6p1", "resumo", "Mapa mental de tecido ósseo", "B8", "T4", "Mapa mental: funções (incluindo alavanca e hematopoese), parte orgânica (flexibilidade e tração; osteocalcina, osteonectina) e inorgânica (rigidez e compressão), periósteo e as duas ossificações", "Parte orgânica resiste à tração, mineral à compressão", arquivo="F6", paginas=[1])

# ── prova P3 (histologia, p. 4–7)
P3 = [(4, "B11", "T6", "P3: identificar canal de Havers e lacuna de osteócito na imagem"),
      (4, "B9", "T3", "P3: V/F de células: osteoblastos sintetizam a orgânica; osteócitos vêm de osteoblastos e têm metabolismo menor; osteoclasto não sintetiza matriz; osteoclasto não vem de osteoprogenitora"),
      (4, "B10", "T3", "P3: periósteo é osteogênico e vascularizado; endósteo também reveste os canais de Havers; envolvem ossos compactos e esponjosos"),
      (5, "B11", "T3", "P3: primário com fibras irregulares e secundário lamelar; primário no adulto nos alvéolos e no calo ósseo"),
      (5, "B13", "T6", "P3: imagem de ossificação endocondral com tabiques de cartilagem calcificada; zonas do disco epifisário: repouso, seriada, hipertrófica e calcificada"),
      (6, "B2", "T3", "P3: pericôndrio tem camada condrogênica interna que origina condroblastos; é vascularizado; não recobre todas as cartilagens"),
      (6, "B6", "T3", "P3: V/F de hialina: colágeno não é o que hidrata; não tem vasos nem nervos; água tem função estrutural e de difusão; forma o esqueleto temporário; articular sem pericôndrio"),
      (6, "B5", "T3", "P3: crescimento intersticial forma grupos isógenos; aposicional vem do pericôndrio; lesão extensa vira cicatriz conjuntiva"),
      (7, "B6", "T6", "P3: imagem de fibrocartilagem com condrócito × tendão com fibroblasto (núcleo alongado); pericôndrio, hialina e condrócito em outra imagem")]
for i, (p, b, t, s) in enumerate(P3):
    it(f"F16p{p}{'abcdefghi'[i]}", "prova", f"P3 composta online turma 108, p. {p}", b, t, s, "Prova antiga da UC02 cobra exatamente este ponto", arquivo="F16", paginas=[p])

# ── laminário, Liao, Junqueira
it("F21p4", "apostila", "Laminário UC2, p. 4", "B6", "T6", "Laminário: hialina, camadas do pericôndrio, condrócito e condroblasto, elástica, fibrosa", "Estruturas que o laminário pede para reconhecer", arquivo="F21", paginas=[4])
it("F21p6", "apostila", "Laminário UC2, p. 6", "B11", "T6", "Laminário: características gerais, estruturas do osso secundário, osso primário, zonas da ossificação", "Estruturas que o laminário pede para reconhecer", arquivo="F21", paginas=[6])
it("F21p7", "apostila", "Laminário UC2, p. 7", "B12", "T6", "Laminário: ossificação intramembranosa e endocondral, osteócito, osteoblasto, osteoclasto", "Estruturas que o laminário pede para reconhecer", arquivo="F21", paginas=[7])
LI = {93: ("B1", "Liao: cartilagens amortecem, deslizam, sustentam e fazem crescer o osso; colágeno resiste à tensão e água dos proteoglicanos amortece"), 94: ("B6", "Liao: três tipos e o que cada um confere"),
      95: ("B5", "Liao: crescimento intersticial gera grupos isógenos"), 96: ("B5", "Liao: crescimento aposicional pelo pericôndrio"), 97: ("B6", "Liao: hialina com matriz vítrea, condrócitos em lacunas e grupos isógenos"),
      98: ("B2", "Liao: pericôndrio nutre; ausente nas articulares e no disco epifisário"), 99: ("B6", "Liao: elástica com fibras elásticas e pericôndrio"), 100: ("B6", "Liao: fibrocartilagem, núcleos redondos × fibrócitos fusiformes"),
      101: ("B4", "Liao: matriz capsular, territorial e interterritorial"), 103: ("B8", "Liao: osso com hidroxiapatita, vascularizado e inervado"), 108: ("B9", "Liao: osteoblastos cuboides em camada sobre o osteoide"),
      109: ("B9", "Liao: osteócitos em lacunas com prolongamentos e junções comunicantes"), 110: ("B10", "Liao: periósteo com fibras de Sharpey, endósteo"), 111: ("B11", "Liao: osso imaturo × maduro"),
      112: ("B11", "Liao: sistemas circunferenciais, intermediário e de Havers; canais de Volkmann"), 113: ("B11", "Liao: esponjoso sem ósteons, trabéculas com medula"), 114: ("B12", "Liao: intramembranosa a partir de mesênquima que vira osteoblasto e forma osso trabecular"),
      115: ("B13", "Liao: endocondral com centros primário e secundários"), 116: ("B13", "Liao: zonas de repouso, proliferação e hipertrófica"), 117: ("B13", "Liao: zona calcificada e de ossificação"),
      118: ("B14", "Liao: remodelamento por osteoclastos e osteoblastos endosteais"), 119: ("B14", "Liao: reparo com calo mole, calo ósseo e remodelação")}
for p, (b, s) in LI.items():
    it(f"F22p{p}", "apostila", f"Liao - Histologia, p. {p}", b, "T2", s, "Mesmo conteúdo da lâmina, explicado pela função", arquivo="F22", paginas=[p])
J = {146: ("B1", "T2", "Junqueira: consistência firme por ligações eletrostáticas entre GAG sulfatados e colágeno e água de solvatação; sem vasos, linfáticos e nervos; três tipos pelo tipo de fibra"),
     147: ("B4", "T2", "Junqueira: proteoglicano em escova, agregados com ácido hialurônico; matriz capsular basófila pelos GAG sulfatados; pericôndrio de colágeno I com camada profunda que vira condroblasto"),
     148: ("B3", "T2", "Junqueira: grupos isógenos de até 8 células; condrócitos anaeróbios, nutrição por difusão e bombeamento por compressão; histogênese do centro para a periferia"),
     149: ("B6", "T3", "Junqueira: calcificação degenerativa; regeneração pelo pericôndrio ou cicatriz; intersticial no início e aposicional depois; elástica na orelha, tuba, epiglote; fibrocartilagem acidófila sem pericôndrio"),
     150: ("B6", "T2", "Junqueira: disco intervertebral com anel fibroso de fibrocartilagem e núcleo pulposo rico em ácido hialurônico; hérnia de disco"),
     152: ("B8", "T2", "Junqueira: funções do osso; sem difusão na matriz calcificada, osteócitos nutridos por canalículos; descalcificação para estudo"),
     153: ("B9", "T2", "Junqueira: osteócitos e osteoblastos (osteonectina e osteocalcina, osteoide); osteoclastos móveis multinucleados na lacuna de Howship"),
     154: ("B9", "T2", "Junqueira: zona clara de actina, prolongamentos vilosos, ácido e colagenase; calcitonina e paratormônio; hidroxiapatita e capa de hidratação"),
     155: ("B8", "T2", "Junqueira: sem cálcio o osso fica flexível como tendão, sem colágeno fica quebradiço; periósteo com fibras de Sharpey"),
     156: ("B11", "T2", "Junqueira: endósteo; compacto × esponjoso; díploe; medula vermelha e amarela; primário com fibras sem orientação, menos mineral, mais osteócitos"),
     157: ("B11", "T2", "Junqueira: lamelas de 3–7 µm, sistemas de Havers com 4 a 20 lamelas, canais de Volkmann sem lamelas concêntricas, cimento"),
     158: ("B11", "T2", "Junqueira: sistemas circunferenciais e intersticiais (restos de ósteons); remodelação"),
     159: ("B12", "T2", "Junqueira: intramembranosa com blastema, fontanelas; endocondral com hipertrofia, apoptose, colar ósseo pericondral e broto vascular; cartilagem calcificada basófila e osso acidófilo"),
     160: ("B13", "T6", "Junqueira figura 8.13: formação do osso longo a partir do molde de cartilagem"),
     161: ("B13", "T2", "Junqueira: centros secundários nas epífises; cartilagem articular e disco epifisário; parada do crescimento aos ~20 anos"),
     162: ("B13", "T4", "Junqueira: cinco zonas do disco epifisário; espículas ósseas; crescimento em espessura do osso longo"),
     163: ("B14", "T6", "Junqueira figuras 8.18–8.20: osteoide entre osteoblastos e matriz mineralizada; esquema do reparo da fratura"),
     164: ("B14", "T2", "Junqueira: consolidação com calo ósseo de osso primário remodelado, sem cicatriz; cálcio e paratormônio; raquitismo"),
     165: ("B14", "T2", "Junqueira: osteomalacia, hormônio do crescimento e disco epifisário, osteoporose como desequilíbrio da remodelação")}
for p, (b, t, s) in J.items():
    it(f"F42p{p}", "livro", f"Junqueira caps. 7–8, pdf {p}", b, t, s, "Detalhe do livro que explica a forma ou a função vista na lâmina", arquivo="F42", paginas=[p])

lista = {
    "versao": 2,
    "revisao_feedback": 1,
    "o_que_a_aula_ensina": "Cartilagem como conjuntivo avascular: pericôndrio, condroblastos e condrócitos, matriz de colágeno II e proteoglicanos hidratados, crescimento intersticial e aposicional, hialina, elástica e fibrocartilagem, degeneração e regeneração. Osso: matriz mineral e orgânica, osteoblastos, osteócitos e osteoclastos, periósteo e endósteo, compacto × esponjoso, primário × lamelar e sistemas de Havers, ossificação intramembranosa e endocondral com o disco epifisário, remodelação e reparo de fratura.",
    "onde_se_encaixa": "Aulas 4 e 5 da P1 de Histologia da UC02; base para anatomia do esqueleto e articulações (janela C), fisiologia do cálcio e patologia óssea.",
    "o_que_lembrar": "Avascular, nutrida por difusão; pericôndrio de duas camadas, ausente na articular e na fibrocartilagem; condrócito em lacuna e grupo isógeno; colágeno II + proteoglicanos com água; elástica na orelha e epiglote, fibrocartilagem no disco; osteoblasto, osteócito, osteoclasto; hidroxiapatita + colágeno I; Havers e Volkmann; primário × lamelar; intramembranosa sem molde, endocondral com molde hialino; zonas do disco epifisário; calo ósseo.",
    "clinica_e_tema": False, "motivo_clinica": "",
    "blocos": blocos, "itens": itens, "laminas_sem_conteudo": SEM,
    "paginas_sem_conteudo": {},
    "trechos": {"F16": "4-7", "F21": "4,6,7", "F22": "93-101,103,108-119", "F42": "146-150,152-165"},
}
(R / "lista.json").write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "itens")
