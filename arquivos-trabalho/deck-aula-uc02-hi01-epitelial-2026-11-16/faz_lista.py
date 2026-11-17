# Gera lista.json (versão 2) da aula UC02 Histologia 01 Tecido epitelial. Rodar uma vez, antes de congelar.
import json
from pathlib import Path

R = Path(__file__).parent
SEM = {}   # laminas_sem_conteudo
itens = []


def it(id, fonte, ref, bloco, tipo, saber, porque="", arquivo=None, fora="", paginas=None):
    d = {"id": id, "fonte": fonte, "ref": ref, "bloco": bloco, "tipo": tipo, "saber": saber, "porque": porque, "fora": fora}
    if arquivo:
        d["arquivo"] = arquivo
    if paginas:
        d["paginas"] = paginas
    itens.append(d)


def L(n, bloco, tipo, saber, porque="", suf=""):
    it(f"L{n}{suf}", "lamina", str(n), bloco, tipo, saber, porque)


blocos = [
    {"id": "B1", "laminas": [3, 5], "papel": "principio", "titulo": "Tecido: conceitos e histogênese"},
    {"id": "B2", "laminas": [6, 17], "papel": "principio", "titulo": "Origem embriológica, definição e funções do epitélio"},
    {"id": "B3", "laminas": [18, 29], "papel": "principio", "titulo": "Junções celulares e polaridade"},
    {"id": "B3x", "laminas": [30, 31], "papel": "exemplo", "titulo": "Patógenos que atacam a zônula de oclusão", "ilustra": "B3"},
    {"id": "B4", "laminas": [32, 46], "papel": "principio", "titulo": "Lâmina basal, membrana basal, avascularidade e domínios"},
    {"id": "B5", "laminas": [47, 60], "papel": "principio", "titulo": "Especializações da superfície livre"},
    {"id": "B6", "laminas": [61, 87], "papel": "principio", "titulo": "Epitélio de revestimento: classificação e função"},
    {"id": "B7", "laminas": [88, 88], "papel": "resumo", "titulo": "Questões V/F do revestimento"},
    {"id": "B8", "laminas": [89, 96], "papel": "principio", "titulo": "Glândulas: origem, exócrinas × endócrinas, modos de secreção"},
    {"id": "B9", "laminas": [97, 124], "papel": "principio", "titulo": "Glândulas exócrinas: forma, produto, mioepiteliais"},
    {"id": "B10", "laminas": [125, 133], "papel": "principio", "titulo": "Glândulas endócrinas: cordonal × folicular"},
    {"id": "B11", "laminas": [134, 138], "papel": "resumo", "titulo": "Questões V/F glandular e resumo"},
]

# ───────────── lâminas ─────────────
for n, m in {1: "capa", 2: "bibliografia (referência declarada em fontes.json: Junqueira cap. 4)", 3: "sumário da aula",
             6: "título de seção", 47: "título de seção; figura repete a L28 (células do epitélio respiratório)",
             33: "repete L32 (não confundir lâmina própria com lâmina basal: mesmo item)", 35: "repete L34 (lâmina basal ao ME)",
             42: "repete L36 (membrana basal no epitélio respiratório)", 54: "repete L52 (estereocílios das células pilosas)",
             57: "repete L56 (aparelho ciliar ao ME)", 78: "título de seção (tipo de epitélio relacionado à função): conteúdo nas L79–L85",
             89: "intervalo", 90: "título de seção", 97: "repete L98/L102 (glândula tubular reta e enovelada)",
             101: "repete L99–L100 (os três critérios de forma juntos)", 109: "repete L108 (outra micrografia de túbulo mucoso)",
             110: "repete L108 (outra micrografia de glândula mucosa)", 111: "repete L108 (outra micrografia de glândula mucosa)",
             115: "repete L114 (célula serosa: esquema e micrografia)", 120: "repete L118 (ácino misto)", 121: "repete L118 (ácino misto)",
             132: "repete L131 (folículos tireoidianos)", 82: "repete L81 (mesotélio: mesma definição, outra micrografia)", 135: "resumo: repete L8 e L18–L46 (filtração glomerular entra no card da L40)",
             136: "resumo: repete L48 e L61–L64", 137: "resumo: repete L79–L82 (endotélio, endocárdio, mesotélio)",
             138: "resumo: repete L91–L133 (glândulas)", 23: "repete L24–L27 (mesma figura das células do intestino, revelada aos poucos)",
             25: "repete L27 (mesma figura, terceira etapa)", 26: "repete L27 (mesma figura, quarta etapa)",
             19: "repete L18 (tabela das classes funcionais de junção)", 116: "repete L114; células centroacinares entram no item L117"}.items():
    SEM[str(n)] = m

L(4, "B1", "T4", "Os quatro tecidos básicos (epitelial, conjuntivo, muscular, nervoso) se definem pela célula, pela quantidade de matriz e pela função: o epitelial tem células justapostas, quase sem matriz, e reveste e secreta",
  "Classificação por estrutura, função e origem: célula justaposta com pouca matriz reveste; muita matriz sustenta; célula alongada contrátil move; prolongamento transmite impulso")
L(4, "B1", "T3", "Parênquima é a parte funcional do órgão (células que fazem a função típica) e estroma é a sustentação, quase sempre conjuntivo",
  "O epitélio forma o parênquima das glândulas, enquanto o conjuntivo forma o estroma que leva vasos e nervos até ele", suf="b")
L(5, "B1", "T4", "Na histogênese cada folheto dá vários tecidos: um folheto não origina um tipo só de tecido, e o epitélio vem dos três folhetos",
  "O folheto é uma origem de posição no embrião, não de tipo de tecido; por isso a P2 cobra 'um folheto dá só um tecido' como falso")
L(7, "B2", "T4", "Origem embriológica mista do epitélio: ectoderma (epiderme, córnea, mucosas oral e nasal, glândulas da pele e mamária), endoderma (revestimento digestório e respiratório, fígado, pâncreas), mesoderma (túbulos renais, revestimento reprodutor, endotélio, mesotélio)",
  "O epitélio se define pela forma de organização (folheto de células justapostas sobre lâmina basal), não pela origem, então cada folheto que forma uma superfície forma epitélio")
L(8, "B2", "T5", "Epitélio: tecido avascular que reveste superfícies externas, cavidades fechadas (inclusive o sistema vascular) e tubos que se abrem ao exterior, e forma o parênquima secretor das glândulas e seus ductos")
L(9, "B2", "T1", "Funções do epitélio: revestimento funcional de quase toda superfície (exceção: cartilagem articular) e proteção",
  "Como reveste tudo, tudo o que entra ou sai do corpo tem de atravessar um folheto epitelial; a cartilagem articular é a superfície livre sem epitélio")
L(10, "B2", "T1", "Tudo o que entra ou deixa o corpo deve atravessar um folheto epitelial, por isso o epitélio é a barreira seletiva do organismo",
  "Células unidas por junções e assentadas na lâmina basal formam uma barreira contínua: a passagem só ocorre através das células ou pelas junções controladas")
L(11, "B2", "T1", "O epitélio absorve, secreta e transporta, além de revestir e proteger",
  "A polaridade (domínio apical diferente do basolateral) permite pôr transportadores e enzimas de um lado e bombas do outro, gerando fluxo dirigido")
L(12, "B2", "T1", "No intestino, vilosidades (dobras do tecido) e microvilosidades (projeções da célula) multiplicam a superfície de absorção",
  "Absorção depende da área da membrana apical; dobrar o tecido e projetar a membrana aumenta a área sem aumentar o órgão")
L(13, "B2", "T1", "No epitélio respiratório, os cílios batem coordenados e empurram para fora dos pulmões o muco das células caliciformes com os detritos aderidos",
  "A caliciforme secreta o muco que prende partículas; o batimento ciliar dirigido (ATP) transporta essa camada em direção à faringe")
L(14, "B2", "T3", "Transporte através do epitélio: transcelular (atravessa a célula, entrando por um domínio e saindo pelo outro) × paracelular (passa entre as células, controlado pela zônula de oclusão)",
  "A via paracelular só existe na medida em que a zônula de oclusão deixa; a transcelular depende de transportadores polarizados na membrana")
L(15, "B2", "T5", "O epitélio também percebe estímulos sensoriais: células neuroepiteliais especializadas (olfato, paladar, audição, visão)")
L(16, "B2", "T5", "Células neuroepiteliais: células de origem epitelial com função sensorial, como as do epitélio olfatório e as células pilosas da orelha interna")
L(17, "B2", "T1", "Células mioepiteliais dão ao epitélio a função de contração: abraçam a porção secretora e expulsam a secreção",
  "Têm actina e miosina como músculo, mas são epiteliais (queratina, lâmina basal), por isso aparecem dentro das glândulas")
L(18, "B3", "T4", "Classes funcionais de junção celular: de ancoragem (adesão), oclusivas (vedam o espaço entre células), comunicantes (passagem entre citoplasmas) e sinalizadoras",
  "Cada classe resolve um problema do epitélio: manter as células presas sob tração, impedir o vazamento pelo espaço intercelular e coordenar as células vizinhas")
L(20, "B3", "T4", "Junções de ancoragem por ligação e citoesqueleto: célula-célula com actina = junção aderente (zônula de adesão); célula-célula com filamento intermediário = desmossomo; célula-matriz com actina = adesão focal; célula-matriz com filamento intermediário = hemidesmossomo",
  "A proteína transmembrana define o parceiro (caderina liga a célula vizinha, integrina liga a matriz) e o filamento intracelular define a resistência (filamento intermediário aguenta mais tração)")
L(20, "B3", "T3", "Adesão célula-célula por caderinas é dependente de Ca2+; adesão célula-matriz por integrinas é independente de Ca2+",
  "A caderina só fica rígida e adesiva com Ca2+ ligado; tirar o Ca2+ do meio solta as células, por isso o cálcio é usado para dissociar epitélios", suf="b")
L(21, "B3", "T2", "Complexo unitivo: zônula de oclusão (mais apical) seguida da zônula de adesão, ambas em cinturão em volta do ápice; abaixo, desmossomos e junções comunicantes em placas",
  "Zônula significa cinturão contínuo e mácula significa placa; a oclusão fica no topo porque é ela que separa o domínio apical do basolateral")
L(22, "B3", "T3", "Desmossomo = placa de ancoragem com caderinas que prende filamentos intermediários (queratina) entre duas células; hemidesmossomo = metade disso, com integrinas que prendem a célula à lâmina basal",
  "A queratina é o filamento mais resistente à tração, então desmossomos espalham o esforço pelo epitélio inteiro (pele); o hemidesmossomo ancora a base")
L(24, "B3", "T1", "Polaridade da secreção no epitélio intestinal: a célula caliciforme libera muco pelo ápice para o lúmen, enquanto a célula enteroendócrina libera hormônio pela base, para o sangue",
  "O destino da secreção define o polo: grânulos se acumulam e se fundem no domínio voltado para onde o produto vai (lúmen = apical, capilar = basal)")
L(27, "B3", "T5", "No epitélio intestinal há quatro tipos de célula: absortiva, caliciforme, enteroendócrina e célula de Paneth")
L(28, "B3", "T4", "Células do epitélio respiratório: ciliada, caliciforme (muco), basal (célula-tronco), em escova e neuroendócrina (Kulchitsky), mais linfócitos intraepiteliais",
  "A célula basal repõe as outras; as caliciformes e ciliadas fazem juntas o transporte mucociliar")
L(29, "B3", "T1", "Zônula de oclusão: fileiras de claudinas e ocludinas fundem os folhetos externos das membranas vizinhas e vedam a via paracelular; proteínas ZO a prendem à actina",
  "Onde as membranas se fundem não há espaço por onde água e solutos passem entre as células; mais fileiras de fusão = epitélio mais impermeável")
L(30, "B3x", "T7", "A toxina do Clostridium perfringens ataca as claudinas da zônula de oclusão e abre a via paracelular: líquido entra no lúmen do intestino",
  "Sem a vedação das claudinas, água e íons passam livremente entre as células a favor do gradiente, causando diarreia")
L(31, "B3x", "T7", "O Helicobacter pylori se liga à zônula de oclusão e transloca CagA, que interage com ZO-1 e JAM, rearranja o citoesqueleto e rompe a barreira do estômago",
  "Desfazer a junção apical expõe o epitélio ao ácido e permite a passagem paracelular, lesando a barreira protetora")
L(32, "B4", "T3", "O conjuntivo sob o epitélio que reveste órgãos ocos chama-se lâmina própria; não confundir com lâmina basal, que é a camada de matriz produzida pelo epitélio",
  "Lâmina própria é tecido (células, vasos, fibras); lâmina basal é uma folha de moléculas de 20–100 nm só vista ao microscópio eletrônico")
L(34, "B4", "T4", "Lâmina basal: colágeno tipo IV, glicoproteínas laminina e entactina (nidogênio) e proteoglicano (perlecan); só visível ao ME; presa ao conjuntivo por fibrilas de ancoragem de colágeno tipo VII",
  "O colágeno IV forma rede (não fibra), a laminina liga a rede às integrinas da célula e o colágeno VII amarra a lâmina às fibras do conjuntivo")
L(36, "B4", "T3", "Membrana basal (vista ao microscópio de luz, cora pelo PAS) = lâmina basal + lâmina reticular de fibras reticulares, ou duas lâminas basais fundidas",
  "A lâmina basal sozinha é fina demais para o microscópio de luz; somada às fibras reticulares (ou duplicada) fica espessa o bastante e rica em glicoproteínas que o PAS cora")
L(37, "B4", "T5", "Hemidesmossomos prendem a base da célula epitelial à lâmina basal, que por sua vez se prende à lâmina reticular por fibrilas de ancoragem")
L(38, "B4", "T6", "No túbulo renal corado por PAS, a membrana basal aparece como uma linha magenta contornando o epitélio de cada túbulo")
L(39, "B4", "T1", "PAS × HE nas glândulas intestinais do cólon: o PAS cora em magenta a membrana basal e o muco das células caliciformes, que no HE ficam pálidos",
  "O PAS cora glicoproteínas e carboidratos; o muco e a membrana basal são ricos neles, mas não têm afinidade pela hematoxilina nem pela eosina")
L(40, "B4", "T4", "Funções da lâmina basal: estrutural (adesão ao conjuntivo), controle do fluxo de macromoléculas (filtro, como no glomérulo), suporte para migração celular, metabolismo e comunicação (prende fatores de crescimento, orienta polaridade)",
  "É uma malha de carga e poros definidos: deixa passar pequenas moléculas e retém proteínas; e suas moléculas são lidas por receptores da célula")
L(41, "B4", "T4", "Camadas da junção epitélio-conjuntivo: lâmina lúcida e lâmina densa (lâmina basal), lâmina fibrorreticular; hemidesmossomos com integrina e colágeno XVII ligam a célula à laminina; fibrilas de ancoragem de colágeno VII prendem às fibras reticulares",
  "Cada camada é presa à seguinte por uma molécula específica, formando uma corrente célula → lâmina basal → conjuntivo")
L(43, "B4", "T1", "O epitélio tem matriz extracelular escassa ou inexistente entre as células",
  "As células se mantêm unidas por junções, não por matriz; por isso o epitélio é quase só célula, ao contrário do conjuntivo")
L(44, "B4", "T1", "O epitélio é avascular: os nutrientes chegam por difusão a partir dos capilares do conjuntivo, através da lâmina basal",
  "Capilares não atravessam a lâmina basal; por isso a espessura do epitélio é limitada pela distância de difusão e a camada basal é a mais nutrida")
L(45, "B4", "T5", "Exceção rara à avascularidade do epitélio: a estria vascular da orelha interna, epitélio com capilares entre as células")
L(46, "B4", "T4", "Domínios da célula epitelial: apical (superfície livre, voltada ao lúmen), lateral (faces de contato com as vizinhas, com as junções) e basal (sobre a lâmina basal)",
  "Cada domínio tem composição de membrana diferente e a zônula de oclusão impede que as proteínas de um domínio migrem para o outro")
L(48, "B5", "T4", "Especializações da superfície livre: microvilos, estereocílios e cílios (e o flagelo, só no espermatozoide)",
  "Microvilos e estereocílios aumentam a área (absorção), cílios movem o que está sobre o epitélio")
L(49, "B5", "T1", "O microvilo é sustentado por um feixe de filamentos de actina com ligações cruzadas (vilina, fimbrina) ancorado na trama terminal do ápice da célula",
  "A actina em feixe paralelo dá rigidez à projeção sem motor de batimento, por isso o microvilo é imóvel")
L(50, "B5", "T1", "Borda em escova (borda estriada): centenas de microvilos com glicocálice espesso, vistos ao microscópio de luz em células de absorção intensa (intestino delgado, túbulo proximal)",
  "Cada microvilo multiplica a membrana apical onde ficam transportadores e enzimas; somados, formam uma faixa visível")
L(51, "B5", "T3", "Vilo × microvilo: o vilo é uma dobra do tecido (epitélio + lâmina própria, várias células); o microvilo é uma projeção da membrana de uma célula só",
  "São duas escalas de aumento de área: a mucosa se dobra em vilosidades e cada célula da vilosidade se projeta em microvilos")
L(52, "B5", "T3", "Estereocílios: microvilos incomumente longos, ramificados e imóveis (movimento só passivo), restritos ao epidídimo/ducto deferente e às células pilosas da orelha interna",
  "Apesar do nome, têm eixo de actina como o microvilo e não axonema; aumentam a área para absorção (epidídimo) ou funcionam como sensor mecânico (orelha)")
L(53, "B5", "T6", "Corte do ducto do epidídimo: epitélio pseudoestratificado com estereocílios longos voltados para o lúmen")
L(55, "B5", "T5", "Cílios: prolongamentos longos e móveis presentes na superfície de algumas células epiteliais (ex.: traqueia, tuba uterina)")
L(56, "B5", "T4", "Cílio: envolvido pela membrana, contém o axonema (nove pares periféricos de microtúbulos + dois centrais, 9 + 2) e se ancora no corpúsculo basal",
  "Os braços de dineína deslizam um par sobre o outro e o axonema se dobra; o corpúsculo basal (estrutura de centríolo) organiza o crescimento do cílio")
L(58, "B5", "T3", "No corte transversal, o microvilo mostra um núcleo de filamentos de actina e o cílio mostra o padrão 9 + 2 de microtúbulos",
  "O citoesqueleto interno explica a função: actina sustenta (microvilo imóvel), microtúbulos com dineína batem (cílio)")
L(59, "B5", "T1", "Cílios móveis gastam ATP para bater (dineína) e, coordenados, movem o muco sobre o epitélio",
  "Dineína é uma ATPase motora; sem ATP o cílio para e o muco se acumula")
L(60, "B5", "T3", "Cílio primário (monocílio): em geral um por célula, imóvel por não ter o par central nem dineína (9 + 0); funciona como quimiossensor, osmossensor e mecanossensor",
  "Sem motor, o cílio vira antena: a dobra pelo fluxo ou a ligação de moléculas abre canais na sua membrana")
L(61, "B6", "T3", "O epitélio se divide em revestimento e glandular, divisão arbitrária e didática",
  "Há epitélios de revestimento que secretam (estômago) e células glandulares dentro do revestimento (caliciformes), então a fronteira não é absoluta")
L(62, "B6", "T5", "Epitélio de revestimento pode ser secretor: no estômago todas as células de revestimento secretam, e na traqueia há células glandulares (caliciformes) entre as de revestimento")
L(63, "B6", "T4", "O epitélio de revestimento se classifica pelo número de camadas (simples, estratificado, pseudoestratificado) e pela forma das células da camada superficial (pavimentosa, cúbica, colunar)",
  "A camada superficial é a que define a função (troca, absorção, proteção), por isso dá o nome; as camadas de baixo têm outras formas")
L(64, "B6", "T2", "Nome do epitélio = nº de camadas + forma da camada superficial + especialização apical, ex.: simples colunar ciliado; colunar = cilíndrico = prismático",
  "Cada termo responde a uma pergunta da lâmina: quantas camadas, que forma tem a última, o que há no ápice")
L(65, "B6", "T1", "A forma do núcleo acompanha a forma da célula (achatado no pavimentoso, esférico no cúbico, elíptico no colunar) e é o que se olha na lâmina para classificar",
  "Ao microscópio de luz os limites das células quase não se veem, mas o núcleo sim; ele se molda ao espaço da célula")
L(66, "B6", "T6", "Epitélio simples colunar: uma camada de células mais altas que largas, núcleos alongados e elípticos alinhados")
L(67, "B6", "T6", "Epitélio simples colunar ciliado: uma camada de células colunares com cílios no ápice (ex.: tuba uterina)")
L(68, "B6", "T6", "Epitélio simples pavimentoso: uma camada de células achatadas, mais largas que altas, com núcleo achatado")
L(69, "B6", "T6", "Epitélio simples cúbico: uma camada de células de altura e largura parecidas, com núcleo arredondado e central")
L(70, "B6", "T6", "Epitélio estratificado: várias camadas; a forma das células muda da base (cúbicas) para a superfície")
L(71, "B6", "T1", "No estratificado pavimentoso, as células basais cúbicas se dividem e migram para a superfície, achatando-se, e as superficiais descamam",
  "A renovação vem da camada basal, a mais próxima dos capilares; as células se achatam e morrem à medida que se afastam da nutrição")
L(72, "B6", "T3", "Estratificado pavimentoso queratinizado (superfície seca, epiderme): as células superficiais morrem cheias de queratina e sem núcleo; não queratinizado (superfície úmida): as superficiais mantêm núcleo",
  "A camada de queratina morta impede a perda de água em superfície exposta ao ar; superfícies úmidas não precisam dela")
L(73, "B6", "T4", "Tipos de epitélio estratificado: pavimentoso não queratinizado, pavimentoso queratinizado, cúbico e cilíndrico (colunar)",
  "O nome vem sempre da camada superficial; cúbico e colunar estratificados são raros (ductos de glândulas, conjuntiva)")
L(74, "B6", "T3", "Epitélio pseudoestratificado: uma camada só, mas núcleos em alturas diferentes; todas as células tocam a lâmina basal e nem todas chegam à superfície",
  "Células basais curtas e colunares altas lado a lado põem os núcleos em níveis diferentes, imitando camadas; o critério é o contato de todas com a lâmina basal")
L(75, "B6", "T5", "O pseudoestratificado colunar ciliado reveste a traqueia e a árvore brônquica; o pseudoestratificado com estereocílios, o ducto deferente e o epidídimo")
L(76, "B6", "T1", "Epitélio de transição (urotélio): cálices renais, ureteres, bexiga e uretra; função de barreira e distensibilidade",
  "As células superficiais em guarda-chuva (abóbada) se achatam quando o órgão enche, e o epitélio parece ter menos camadas, sem rasgar")
L(77, "B6", "T5", "O urotélio (epitélio de transição) hoje é considerado pseudoestratificado, porque todas as células tocariam a lâmina basal")
L(79, "B6", "T1", "Epitélio simples pavimentoso reveste o sistema vascular (endotélio), as cavidades corporais (mesotélio), a cápsula de Bowman e os espaços respiratórios do pulmão",
  "Uma camada fina de células achatadas é a menor distância possível para difusão e filtração, por isso aparece onde há troca")
L(80, "B6", "T5", "Endotélio: epitélio simples pavimentoso que reveste os vasos sanguíneos e linfáticos (e o coração, como endocárdio)")
L(81, "B6", "T5", "Mesotélio: epitélio simples pavimentoso (às vezes cúbico) das serosas, que reveste as paredes e o conteúdo das cavidades fechadas (peritoneal, pericárdica, pleural)")
L(83, "B6", "T1", "Epitélio simples cúbico: pequenos ductos de glândulas exócrinas, superfície do ovário, túbulos renais e folículos tireoidianos; função de absorção, condução, barreira e secreção",
  "Célula cúbica tem volume de citoplasma para organelas de transporte e secreção, mas ainda é uma camada só, permitindo troca")
L(84, "B6", "T1", "Epitélio simples colunar: intestino delgado e cólon, estômago e glândulas gástricas, vesícula biliar; absorção e secreção",
  "A célula alta tem mais citoplasma e membrana apical para transportadores, enzimas e grânulos de secreção")
L(85, "B6", "T1", "Epitélio estratificado pavimentoso: epiderme, cavidade oral, esôfago e vagina; função de barreira e proteção contra atrito",
  "Várias camadas que se renovam pela base permitem perder as superficiais ao atrito sem expor o conjuntivo")
L(86, "B6", "T6", "Micrografia de epitélio estratificado pavimentoso não queratinizado: camadas de células, as superficiais achatadas e ainda com núcleo")
L(87, "B6", "T6", "Micrografia da pele: epitélio estratificado pavimentoso queratinizado, com espessa camada superficial de queratina (Q) acima do epitélio vivo (Ep)")
L(88, "B7", "T4", "V/F da aula: tecido não é só grupo de células iguais; há 4 tecidos básicos; um folheto dá vários tecidos; o epitélio vem dos três folhetos; revestimento pode ter células secretoras; epitélio tem pouca matriz e é avascular; microvilos aumentam absorção; camadas do estratificado têm formas diferentes",
  "Cada afirmativa falsa da aula testa uma característica definidora: matriz escassa, avascularidade, origem mista e camadas com formas diferentes")
L(91, "B8", "T3", "Glândula é estrutura de células epiteliais secretoras: unicelular (célula caliciforme) ou pluricelular (agregados, as glândulas propriamente ditas)",
  "A caliciforme é uma célula secretora isolada no revestimento; as pluricelulares nascem da invaginação do epitélio no conjuntivo")
L(92, "B8", "T4", "Modos de secreção exócrina: merócrina (exocitose, sem perda de célula), apócrina (com parte do citoplasma apical) e holócrina (a célula inteira); endócrina secreta no capilar e parácrina na vizinha",
  "O que sai junto com o produto define o modo: só o conteúdo do grânulo, o ápice da célula ou a célula cheia de secreção, que morre")
L(93, "B8", "T3", "Na glândula mamária, as proteínas saem por secreção merócrina (exocitose) e os lipídios por secreção apócrina (com um pouco de citoplasma apical)",
  "A gotícula de lipídio não tem membrana de grânulo para se fundir, então sai envolta pela membrana apical, levando citoplasma")
L(94, "B8", "T3", "Glândula exócrina lança a secreção por ducto numa superfície ou cavidade; glândula endócrina não tem ducto e lança a secreção no sangue",
  "A diferença vem do desenvolvimento: a exócrina mantém a ligação com o epitélio de origem e a endócrina a perde")
L(95, "B8", "T2", "Desenvolvimento da glândula exócrina: o epitélio de revestimento prolifera e invade o conjuntivo, e a conexão com a superfície é mantida como ducto",
  "A porção secretora fica na ponta da invaginação e o cordão que a liga à superfície vira o ducto excretor")
L(96, "B8", "T2", "Desenvolvimento da glândula endócrina: a conexão com o epitélio é obliterada e reabsorvida; as células formam cordões ou folículos entre capilares (tecido epitelioide)",
  "Sem ducto, a secreção só tem o sangue como saída, então as células se organizam em volta de capilares")
L(98, "B9", "T4", "A glândula exócrina tem duas porções: porção secretora (células que produzem) e ductos excretores (que conduzem a secreção)",
  "É na porção secretora que está o tipo celular (seroso, mucoso); o ducto conduz e às vezes modifica a secreção")
L(99, "B9", "T4", "Classificação das exócrinas pelo ducto: simples (ducto não ramificado) × composta (ducto ramificado); e pela porção secretora: ramificada ou não ramificada",
  "Ramificar o ducto ou a porção secretora multiplica as unidades secretoras ligadas a uma só abertura")
L(100, "B9", "T4", "Classificação pela forma da porção secretora: tubulosa (tubo), acinosa ou alveolar (arredondada) e tubuloacinosa (as duas)",
  "A forma da unidade secretora é o que se vê no corte: tubos longos ou ácinos redondos")
L(102, "B9", "T4", "Exemplos de glândula exócrina pela forma: tubulosa simples = intestinal; tubulosa simples ramificada = gástrica e uterina; tubulosa composta = duodeno (Brunner); tubulosa simples enovelada = sudorípara; acinosa simples = uretra; acinosa composta = pâncreas; tubuloacinosa composta = salivares e mamária",
  "Cada exemplo combina os dois critérios (ducto simples ou composto × forma da porção secretora), e a lâmina pede reconhecer o padrão")
L(103, "B9", "T6", "Cripta do cólon: glândula tubulosa simples, um tubo reto que se abre na superfície")
L(104, "B9", "T6", "Pâncreas exócrino: glândula acinosa composta, ácinos serosos com ductos (D) e ácinos (E) ao corte")
L(105, "B9", "T4", "Classificação pela natureza do produto: mucosa (secreção densa de glicoproteínas), serosa (secreção fluida de proteínas), mista (as duas); outras: lipídica (sebácea) e a mamária (proteína, lipídio e carboidrato)",
  "O tipo de molécula secretada define a aparência da célula: muco hidrofílico deixa o citoplasma pálido, proteína enzimática deixa a base basófila e o ápice eosinófilo")
L(106, "B9", "T3", "Túbulo mucoso tem lúmen dilatado; ácino seroso tem lúmen reduzido",
  "O muco é volumoso e viscoso e precisa de lúmen largo; a secreção serosa é fluida e sai por um lúmen estreito")
L(107, "B9", "T1", "Célula mucosa: larga, piramidal, núcleo achatado contra a base com cromatina condensada e citoplasma pouco corado",
  "O citoplasma está cheio de grânulos de muco, glicoproteína hidrofílica que não se cora no HE, e empurra o núcleo para a base")
L(108, "B9", "T6", "Glândula mucosa da parede do esôfago: túbulos mucosos pálidos com lúmen amplo, ligados a um ducto excretor")
L(112, "B9", "T5", "Ácino seroso: porção secretora arredondada, de células piramidais, com lúmen estreito que continua no ducto excretor")
L(113, "B9", "T1", "Na célula serosa a base se cora pela hematoxilina (RNA do retículo endoplasmático granuloso) e o ápice pela eosina (grânulos de secreção)",
  "A síntese de proteína ocorre no RER basal (basofilia pelo RNA); os grânulos prontos acumulam-se no ápice, de onde saem (polaridade)")
L(114, "B9", "T1", "Célula serosa: poliédrica ou piramidal, núcleo arredondado e basal, cromatina frouxa e nucléolo evidente; grânulos com enzimas digestivas = grânulos de zimogênio",
  "Cromatina frouxa e nucléolo grande indicam transcrição intensa para produzir proteína de exportação; a enzima fica guardada inativa no grânulo")
L(117, "B9", "T5", "Pâncreas ao corte: ácinos serosos com células centroacinares (início do ducto, dentro do ácino) e ductos intercalares")
L(118, "B9", "T1", "Glândula mista: ácino mucoso com meia-lua serosa (crescente de células serosas sobre o túbulo mucoso)",
  "As células serosas ficam na extremidade, e sua secreção chega ao lúmen por canalículos entre as células mucosas")
L(119, "B9", "T5", "A glândula salivar submandibular é mista: tem ácinos serosos e túbulos mucosos (com meias-luas) na mesma lâmina")
L(122, "B9", "T4", "Salivares pelo produto: parótida serosa, sublingual mucosa, submandibular mista (seromucosa)",
  "A proporção de células serosas e mucosas de cada glândula define a saliva que ela produz (aquosa com enzima × viscosa)")
L(123, "B9", "T1", "Células mioepiteliais: filamentos de actina e miosina, unidas por junções comunicantes e desmossomos, situadas entre o polo basal das células secretoras (ou do ducto) e a lâmina basal",
  "Por ficarem dentro da lâmina basal e abraçar a porção secretora, ao contrair espremem o ácino; as junções comunicantes coordenam a contração")
L(124, "B9", "T5", "Exemplos de glândulas com células mioepiteliais: mamárias, sudoríparas e salivares (e lacrimais)")
L(125, "B10", "T2", "Glândula endócrina é tecido epitelioide: vem de células que tinham superfície livre, mas perdeu a ligação com a superfície durante o desenvolvimento",
  "Por isso é epitelial na origem (junções, lâmina basal) mas não reveste nada: virou massa de células em volta de capilares")
L(126, "B10", "T3", "Glândulas endócrinas: cordonal (cordões de células anastomosados entre capilares; adrenal, hipófise, paratireoide) × folicular (folículos cheios de secreção; tireoide); há também células endócrinas isoladas",
  "Na cordonal a secreção vai logo para o capilar e pouco fica guardado; na folicular o produto é armazenado no lúmen do folículo")
L(127, "B10", "T5", "As ilhotas de Langerhans são glândula endócrina do tipo cordonal, formada dentro do pâncreas exócrino")
L(128, "B10", "T5", "Ilhotas de Langerhans: micro-órgãos endócrinos de 100–200 µm, com centenas de células, envoltos por fina camada de conjuntivo que os separa do pâncreas exócrino")
L(129, "B10", "T6", "Adrenal (suprarrenal) ao corte: glândula endócrina cordonal, cordões de células entre capilares")
L(130, "B10", "T5", "Glândula endócrina folicular (vesicular): tireoide, com folículos de células foliculares e células parafoliculares entre eles")
L(131, "B10", "T6", "Tireoide ao corte: folículos (F) de epitélio simples cúbico cheios de coloide rosado")
L(133, "B10", "T3", "Alguns órgãos são exócrinos e endócrinos: no pâncreas, células diferentes (ácinos × ilhotas); no fígado, a mesma célula secreta bile por ductos e produtos no sangue",
  "A função dupla pode estar em populações separadas ou na mesma célula, polarizada para os dois destinos")
L(134, "B11", "T4", "V/F glandular: o glandular não é só endócrino; endócrinas têm organização epitelioide; glândulas se dividem em exócrinas e endócrinas; exócrinas secretam de modo merócrino, apócrino ou holócrino; exócrinas são serosas, mucosas ou mistas",
  "As afirmativas checam a definição pela via de saída da secreção e as três classificações das exócrinas")

# ───────────── banco ─────────────
it("Q0273", "prova", "q-0273", "B4", "T1", "Característica essencial do epitélio: avascular, nutrido por difusão a partir do conjuntivo, e apoiado sobre membrana basal (gabarito D)",
   "Sem vasos, o epitélio depende da difusão através da lâmina basal; macrófagos e fibras colágenas são do conjuntivo", arquivo="banco")
it("Q0365", "prova", "q-0365", "B6", "T6", "Mucosa respiratória: o traço A é epitélio pseudoestratificado colunar ciliado e as setas B são células caliciformes, glândulas unicelulares exócrinas (I a IV falsas, V e VI verdadeiras)",
   arquivo="banco")

# ───────────── Tecido Epitelial II (F17, 1 página) ─────────────
it("F17p1", "exercicio", "Tecido Epitelial II, p. 1", "B11", "T4", "V/F glandular da turma: o glandular não é só endócrino; endócrinas são epitelioides; dois grupos (exócrinas e endócrinas); três modos de secreção exócrina; serosas × mucosas",
   "O gabarito da turma (V V V V F) está desalinhado: a afirmativa a é falsa pelo slide e pelo Junqueira (há glândulas exócrinas); o card segue o livro", arquivo="F17", paginas=[1])

# ───────────── resumo de veterano P2 (F5), p. 7–14 ─────────────
F5 = {7: ("B1", "T4", "Resumo P2: tecidos = células + MEC; quatro tecidos por estrutura, função e origem; parênquima (células funcionais) × estroma (conjuntivo)", "A interação célula-matriz é específica de cada tecido; o epitélio quase não tem matriz"),
      8: ("B3", "T4", "Resumo P2: forma do núcleo indica forma da célula e número de camadas; lâmina própria; polos apical e basal; interdigitações e junções laterais (adesão, oclusão, gap), a oclusão mais apical", "As junções laterais mantêm as células justapostas e vedam o espaço entre elas"),
      9: ("B5", "T3", "Resumo P2: caderinas (célula-célula) dependem de Ca2+ e integrinas (célula-matriz) não; junções gap de conexinas passam AMPc e íons e faltam no músculo esquelético; microvilos de actina (borda estriada); estereocílios; cílios 9+2 com ATP; flagelo só no espermatozoide", "Cada especialização tem um citoesqueleto próprio que explica se é móvel e o que faz"),
      10: ("B6", "T4", "Resumo P2: simples pavimentoso (endotélio, mesotélio), simples cúbico (ovário, ductos), simples colunar (intestino, vesícula; ciliado na tuba), estratificado cúbico e colunar (ductos, conjuntiva do olho)", "A forma da célula superficial acompanha a função do local: troca, secreção, absorção"),
      11: ("B6", "T3", "Resumo P2: estratificado pavimentoso (cúbicas na base que se achatam; queratinizado na pele), transição (globoso relaxado, achatado distendido), pseudoestratificado (uma camada, núcleos em alturas diferentes); glândula unicelular = caliciforme", "A forma das camadas superficiais muda com atrito, ressecamento ou distensão"),
      12: ("B9", "T4", "Resumo P2: exócrinas por ducto (simples × composta), forma da porção secretora, modo (merócrino pâncreas, holócrino sebácea, apócrino mamária) e natureza (mucosa, serosa, mista); endócrinas cordonais (pouca reserva) × foliculares (grande reserva)", "O resumo põe a parótida como mista; pelo slide e pelo Junqueira a parótida é serosa e a submandibular é mista (o card segue o slide)"),
      13: ("B4", "T1", "Resumo P2: ácino seroso (lúmen pequeno, núcleo basal, RNA basal) × túbulo mucoso (lúmen dilatado, cromatina condensada); papilas aumentam a interface epitélio-conjuntivo em locais de atrito; inervação rica (córnea); renovação; polaridade", "As papilas multiplicam a área de contato onde o epitélio sofre força mecânica e precisa de ancoragem e nutrição"),
      14: ("B9", "T1", "Resumo P2: células transportadoras de íons com junções oclusivas (túbulo proximal, vesícula, salivares); pinocitose no endotélio e no mesotélio; células serosas com grânulos de zimogênio; célula caliciforme com muco que hidrata e vira gel", "As junções oclusivas impedem que o íon bombeado volte pelo espaço entre as células")}
for p, (b, t, s, q) in F5.items():
    it(f"F5p{p}", "resumo", f"RESUMO_UC02_P2, p. {p}", b, t, s, q, arquivo="F5", paginas=[p])

# ───────────── provas ─────────────
it("F8p2a", "prova", "P2 composta turma 108, p. 2 (V/F epitelial)", "B7", "T4", "P2: células epiteliais não têm matriz abundante (F); epitélios não são vascularizados (F); microvilos aumentam a absorção (V); epitélio reveste e forma glândulas (V); camadas do estratificado têm morfologias diferentes (F)",
   "Avascularidade e matriz escassa são as características definidoras mais cobradas", arquivo="F8", paginas=[2])
it("F8p2b", "prova", "P2 composta turma 108, p. 2 (histogênese)", "B8", "T2", "P2 histogênese: A com ducto = exócrina; B em cordões = endócrina cordonal (ex. ilhota pancreática); C em folículo = endócrina folicular; só a exócrina é classificada como serosa ou mucosa",
   "O que decide é a conexão com a superfície (ducto) e a forma de armazenar a secreção (cordão × folículo)", arquivo="F8", paginas=[2])
it("F8p3a", "prova", "P2 composta turma 108, p. 3 (A ácinos × B folículos)", "B10", "T6", "P2: A (ácinos serosos, exócrino) × B (folículos tireoidianos, endócrino folicular); ambos glandulares; A não é endócrino folicular",
   arquivo="F8", paginas=[3])
it("F8p3b", "prova", "P2 composta turma 108, p. 3 (afirmativa correta)", "B4", "T3", "P2: correta = epitélios se classificam pela forma da camada superficial; errado: membrana basal 'camada celular basal + lâmina basal' (é lâmina basal + lâmina reticular), desmossomo como barreira à difusão (é a zônula de oclusão), fibras do conjuntivo entre células epiteliais",
   "Desmossomo prende (adesão) mas não veda; quem impede a difusão é a zônula de oclusão", arquivo="F8", paginas=[3])
it("F8p4a", "prova", "P2 composta turma 108, p. 4 (lâmina queratinizada)", "B6", "T6", "P2: a lâmina mostra epitélio estratificado pavimentoso queratinizado (pele), de proteção, não de absorção, e não é do intestino nem glandular",
   arquivo="F8", paginas=[4])
it("F8p4b", "prova", "P2 composta turma 108, p. 4 (mucosa respiratória)", "B6", "T6", "P2: traço A = pseudoestratificado colunar ciliado; setas B = caliciformes, de secreção exócrina",
   arquivo="F8", paginas=[4])
it("F9p4", "prova", "P2 histologia 2023, p. 4", "B4", "T3", "P2 2023: correta = epitélios são classificados pela forma da camada superficial; V/F da turma (matriz escassa, avascular, microvilos, reveste e forma glândulas, camadas diferentes)",
   "Os distratores trocam a função das junções e a composição da membrana basal", arquivo="F9", paginas=[4])
it("F9p9", "prova", "P2 histologia 2023, p. 9", "B6", "T6", "P2 2023: mucosa respiratória (pseudoestratificado colunar ciliado com caliciformes exócrinas)", arquivo="F9", paginas=[9])
it("F9p10", "prova", "P2 histologia 2023, p. 10", "B10", "T6", "P2 2023: A ácinos serosos, B glândula endócrina folicular; A e B são epitélios glandulares", arquivo="F9", paginas=[10])
it("F12p2", "prova", "P3 composta turma 108, p. 2 (junções do músculo cardíaco)", "B3", "T3", "P3: zônulas de adesão e desmossomos dão adesão; junções comunicantes transferem o impulso; zônula de oclusão dá impermeabilidade",
   "Cada junção tem uma função: prender (adesão, desmossomo), vedar (oclusão), comunicar citoplasmas (gap)", arquivo="F12", paginas=[2])

# ───────────── Laminário / Apostila de lâminas (F18), p. 1–2 ─────────────
it("F18p1", "apostila", "Apostila de lâminas UC2, p. 1", "B6", "T6", "Apostila de lâminas: reconhecer simples pavimentoso (núcleo achatado), simples cúbico (núcleo arredondado), simples colunar (núcleo alongado) e estratificado pavimentoso não queratinizado",
   arquivo="F18", paginas=[1])
it("F18p2a", "apostila", "Apostila de lâminas UC2, p. 2 (revestimento)", "B6", "T6", "Apostila de lâminas: reconhecer estratificado pavimentoso queratinizado, transição (urotélio), pseudoestratificado e a célula caliciforme",
   arquivo="F18", paginas=[2])
it("F18p2b", "apostila", "Apostila de lâminas UC2, p. 2 (glândulas)", "B9", "T6", "Apostila de lâminas: reconhecer ácino seroso, glândula mucosa, glândula endócrina cordonal e folicular",
   arquivo="F18", paginas=[2])

# ───────────── Liao (F19), p. 48–63 ─────────────
LIAO = {49: ("B2", "T4", "Liao: origem embriológica mista do epitélio (ecto, endo e mesoderma)", "Cada epitélio tem a origem do folheto que forma aquela superfície"),
        50: ("B2", "T5", "Liao: epitélio avascular que reveste superfícies e cavidades, forma o parênquima das glândulas, atua como receptor sensorial e está sempre sobre a lâmina basal", ""),
        51: ("B2", "T3", "Liao: funções (revestimento, exceto cartilagem articular; proteção; absorção, secreção e transporte por via transcelular ou paracelular)", "As duas vias diferem por atravessar a célula ou o espaço entre elas"),
        52: ("B2", "T1", "Liao: percepção sensorial por células modificadas (células pilosas) e contração por células mioepiteliais", "Células epiteliais especializadas transformam estímulo em sinal ou contraem para expulsar secreção"),
        53: ("B3", "T4", "Liao: junções de ancoramento (actina ou filamento intermediário: desmossomo, hemidesmossomo), ocludentes (vedam, perto do ápice) e comunicantes", "Ancoragem prende, oclusão veda, comunicante conecta"),
        54: ("B4", "T4", "Liao: domínios apical (delimitado pelas junções ocludentes), lateral (complexo unitivo no alto, junções comunicantes abaixo) e basal; avascular", "A zônula de oclusão é a fronteira entre o domínio apical e o lateral"),
        55: ("B4", "T4", "Liao: membrana basal = lâmina basal (colágeno IV, glicoproteínas, proteoglicanos) + fibras reticulares (colágeno III) e de ancoragem (colágeno VII); funções estrutural, filtro, migração, comunicação", "Cada tipo de colágeno tem um papel: IV forma rede, III forma as fibras reticulares, VII amarra"),
        56: ("B5", "T3", "Liao: microvilos (actina, absorção), estereocílios (longos e inertes), cílios (axonema no corpúsculo basal, gastam ATP)", "A estrutura interna explica quem se move"),
        57: ("B6", "T4", "Liao: classificação por camadas, forma da camada superior e especialização da superfície livre (queratinizado, ciliado, borda em escova, estereociliado)", "Três critérios compõem o nome do epitélio"),
        58: ("B6", "T1", "Liao: urotélio distende sem rasgar e todas as células tocam a membrana basal; endotélio simples pavimentoso fino favorece trocas", "A forma serve à função: distensão no urotélio, difusão no endotélio"),
        59: ("B8", "T3", "Liao: secreção exócrina (pelo ápice para a luz), endócrina (pela base para um capilar), parácrina (para células vizinhas)", "O polo de saída corresponde ao destino da secreção"),
        60: ("B8", "T2", "Liao: glândulas nascem de invaginação do epitélio no conjuntivo sem perder a lâmina basal; exócrinas mantêm ducto, endócrinas se desprendem e ficam junto de capilares (epitelioides)", "Perder a ligação com a superfície obriga a secreção a ir para o sangue"),
        61: ("B9", "T4", "Liao: exócrinas = porção secretora + ducto; classificadas pelo ducto (simples × composto), pela ramificação da porção secretora e pela forma (tubulosa reta ou enovelada, acinosa, tubuloacinosa)", "Cada critério descreve uma parte da glândula"),
        62: ("B9", "T1", "Liao: mucosa (núcleo achatado e condensado na base, citoplasma pouco corado) × serosa (RER desenvolvido, cromatina frouxa, base basófila); mista; lipídica", "A síntese intensa de proteína deixa a base cheia de RNA (basófila); o muco não cora"),
        63: ("B10", "T3", "Liao: endócrina cordonal (cordões em volta de capilares; ilhotas, paratireoide) × folicular (folículos com coloide; tireoide)", "O armazenamento extracelular só existe no folículo")}
for p, (b, t, s, q) in LIAO.items():
    it(f"F19p{p}", "apostila", f"Liao - Histologia, p. {p}", b, t, s, q, arquivo="F19", paginas=[p])

# ───────────── simulado de epitélio (F32), p. 1–21 ─────────────
SV = {1: "Simulado Q1: epitélio simples pavimentoso (camada única, célula e núcleo achatados)",
      2: "Simulado Q2–Q3: estratificado pavimentoso queratinizado (superficiais anucleadas achatadas) e simples colunar com borda em escova",
      3: "Simulado Q4–Q5: epitélio de transição (células guarda-chuva) e simples pavimentoso",
      4: "Simulado Q6–Q7: estratificado cúbico (duas camadas, núcleos redondos) e pseudoestratificado colunar ciliado",
      5: "Simulado Q8–Q10: estratificado pavimentoso não queratinizado; vilo × microvilo; simples cúbico (ducto)",
      6: "Simulado Q11–Q13: pseudoestratificado colunar ciliado com célula caliciforme (pálida, ovalada, núcleo basal) e estratificado não queratinizado",
      7: "Simulado Q14–Q15: pseudoestratificado ciliado e simples cúbico (superfície do ovário)",
      8: "Simulado Q16–Q17: endotélio (simples pavimentoso do vaso) e simples cúbico",
      9: "Simulado Q18–Q19: pseudoestratificado e simples colunar com caliciformes",
      10: "Simulado Q20–Q21: estratificado pavimentoso queratinizado e não queratinizado",
      11: "Simulado Q22–Q23: estratificado cúbico e de transição",
      12: "Simulado Q24–Q25: transição e simples cúbico",
      13: "Simulado Q26: simples colunar com borda em escova", 14: "Simulado Q27: epitélio de transição",
      15: "Simulado Q28–Q29: simples pavimentoso e transição",
      16: "Gabarito Q30 e etapas: lâmina basal + lâmina reticular = membrana basal; simples pavimentoso = camada única de núcleos achatados; queratinizado = superficiais anucleadas",
      17: "Gabarito: colunar = altura maior que largura e camada única com inserção visível no conjuntivo; borda em escova = fina borda apical; transição = células guarda-chuva; estratificado cúbico = duas camadas de núcleos redondos; vilo é do tecido, microvilo da célula",
      18: "Gabarito: pseudoestratificado = núcleos em níveis distintos, impossível numerar as linhas, cílios; caliciforme = pálida, ovalada, núcleo basal",
      19: "Gabarito: endotélio é o simples pavimentoso do vaso; simples colunar ciliado tem uma camada com cílios",
      20: "Gabarito: no estratificado, o nome vem da última camada (pavimentosa) e o número de camadas do epitélio todo; não queratinizado mantém núcleo na superfície",
      21: "Gabarito: transição e simples pavimentoso; lâmina basal com a reticular compõe a membrana basal"}
for p, s in SV.items():
    it(f"F32p{p}", "exercicio", f"Simulado de tecido epitelial, p. {p}", "B6", "T6" if p < 16 else "T3", s,
       "" if p < 16 else "A classificação na lâmina segue etapas: contar camadas pelos núcleos, ver a forma da última camada e o que há no ápice", arquivo="F32", paginas=[p])

SG = {1: "Simulado glandular: glândula serosa (basofilia)", 2: "Simulado glandular: glândula mucosa (palidez) e mista",
      3: "Simulado glandular: serosa e mista (porção central pálida e periferia basófila: meia-lua)", 4: "Simulado glandular: mucosa e serosa",
      5: "Simulado glandular: mista", 6: "Simulado glandular: mucosa", 7: "Simulado glandular: mista", 8: "Simulado glandular: serosa",
      9: "Simulado glandular: serosa", 10: "Simulado glandular: serosa", 11: "Simulado glandular: ducto excretor (epitélio cúbico em volta de lúmen; vaso teria endotélio pavimentoso)",
      12: "Simulado glandular: ducto (epitélio simples cúbico, lúmen) × vaso (endotélio)", 13: "Simulado glandular: folicular (epitélio simples cúbico, coloide central)",
      14: "Simulado glandular: folicular e cordonal (células aglomeradas sem lúmen, em cordões)", 15: "Simulado glandular: folicular e cordonal",
      16: "Simulado glandular: cordonal (ilhota de Langerhans)", 17: "Simulado glandular: cordonal (ilhota)", 18: "Simulado glandular: cordonal (ilhota)",
      19: "Simulado glandular: cordonal"}
for p, s in SG.items():
    b = "B10" if p >= 13 else "B9"
    it(f"F35p{p}", "exercicio", f"Simulado de tecido epitelial glandular, p. {p}", b, "T6", s, arquivo="F35", paginas=[p])

# ───────────── Junqueira cap. 4 (F39), pdf p. 86–107 ─────────────
J = {86: ("B1", "T4", "Junqueira: tecidos = células + MEC em interação; quatro tecidos pela tabela 4.1 (epitelial: poliédricas justapostas, pouca MEC); parênquima × estroma; funções do epitélio (revestimento, secreção, absorção, percepção, contração)", "Células e matriz formam continuidade física; o epitélio é a exceção quase sem matriz"),
     87: ("B4", "T4", "Junqueira: forma poliédrica por compressão; núcleo acompanha a forma da célula; lâmina própria; polos; lâmina basal de 20–100 nm (lâmina densa e lúcidas), colágeno IV, laminina, entactina, perlecan, colágeno VII; lâminas fundidas nos alvéolos e glomérulos; lâmina basal também em músculo, adiposo e Schwann", "Onde dois epitélios se encostam (alvéolo, glomérulo), as lâminas basais se fundem e ficam mais espessas"),
     88: ("B4", "T4", "Junqueira: funções da lâmina basal (adesão, filtrar moléculas, polaridade, regular proliferação e diferenciação por fatores de crescimento, caminho para migração e reinervação); membrana basal = faixa PAS-positiva vista ao microscópio de luz; caderinas perdem a adesão sem Ca2+; interdigitações", "A lâmina basal prende fatores de crescimento e é lida por receptores, então controla o comportamento da célula"),
     89: ("B3", "T1", "Junqueira: junções de adesão, impermeáveis e de comunicação; zônula de oclusão é a mais apical e a permeabilidade cai com o número de fusões (túbulo proximal permeável × bexiga impermeável); zônula de adesão com actina na trama terminal; complexo unitivo; desmossomo (mácula de adesão) com placa e queratina, nunca forma zônula", "Mais pontos de fusão das membranas = menos passagem paracelular; por isso a bexiga, que não pode reabsorver urina, tem oclusão mais estanque"),
     90: ("B3", "T3", "Junqueira: hemidesmossomo com integrinas prende a célula à laminina e ao colágeno IV; junção comunicante de conexinas (conexon de seis) com poro de 1,5 nm e membranas a 2 nm; existe em quase todos os tecidos, exceto músculo esquelético", "O conexon de uma célula se alinha ao da vizinha e forma um canal hidrofílico contínuo"),
     91: ("B3", "T1", "Junqueira: junção comunicante passa moléculas até ~1.500 Da (AMPc, GMPc, íons, alguns hormônios) e faz as células trabalharem coordenadas (contração cardíaca); microvilo de ~1 µm com feixe de actina", "Passar segundos mensageiros e íons diretamente sincroniza as células vizinhas"),
     92: ("B5", "T4", "Junqueira: borda em escova = microvilos + glicocálice espesso; estereocílios = microvilos longos e ramificados imóveis (epidídimo, ducto deferente); cílios de 5–10 µm, 9 + 2, inseridos em corpúsculos basais análogos aos centríolos", "Estereocílio não é cílio: não tem axonema, só actina"),
     93: ("B6", "T1", "Junqueira: cílios em vaivém com ATP (~250 por célula da traqueia); flagelo só no espermatozoide; epitélios simples pavimentoso (endotélio, mesotélio), cúbico (ovário, ductos), prismático (intestino, vesícula; ciliado na tuba, que leva o gameta)", "O batimento coordenado gera corrente numa direção ao longo do epitélio"),
     95: ("B6", "T1", "Junqueira: estratificados cúbico e prismático raros (ductos, conjuntiva); estratificado pavimentoso: basais cúbicas migram e achatam, superficiais descamam; não queratinizado em superfícies úmidas, queratinizado na pele com células mortas cheias de queratina que impedem a perda de água; transição com células em abóbada", "A queratina forma uma barreira à perda de água em superfície seca"),
     96: ("B6", "T4", "Junqueira tabela 4.2: exemplos e funções de cada epitélio (endotélio e mesotélio com pinocitose; cúbico na tireoide; colunar no intestino; pseudoestratificado na traqueia; queratinizado na epiderme; não queratinizado na boca, esôfago, vagina e canal anal; transição na bexiga); neuroepitélios", "A função principal de cada epitélio decorre do número de camadas e da forma"),
     97: ("B8", "T4", "Junqueira: glândulas secretam proteína (pâncreas), lipídio (adrenal, sebácea) ou carboidrato com proteína (salivares); a mamária os três; grânulos de secreção; caliciforme como glândula unicelular; exócrina mantém ducto, endócrina não; cordonais (adrenal, paratireoide, hipófise anterior) × foliculares (tireoide)", "O desenvolvimento (manter ou não o ducto) explica a via de secreção"),
     99: ("B9", "T4", "Junqueira: pâncreas exócrino e endócrino; células mioepiteliais (actina, miosina) em mamárias, sudoríparas, salivares; merócrina (pâncreas), holócrina (sebácea), apócrina (mamária); cápsula, septos e lóbulos; ácino seroso × túbulo mucoso; submandibular mista; papilas", "Cada modo de secreção difere no que a célula perde ao liberar o produto"),
     100: ("B4", "T1", "Junqueira: polaridade (RER basal, Golgi supranuclear, grânulos apicais; receptores de hormônio basolaterais; enzimas digestivas na membrana apical), mantida pelas junções estreitas; nutrientes difundem do conjuntivo pela lâmina basal", "As junções estreitas impedem a mistura das proteínas de membrana dos domínios apical e basolateral"),
     101: ("B6", "T1", "Junqueira: epitélio ricamente inervado (córnea); renovação por mitose na camada basal (intestino trocado a cada semana; fígado e pâncreas lentos); metaplasia (brônquio de tabagista vira estratificado pavimentoso); controle glandular hormonal (pâncreas) ou nervoso (salivares); células transportadoras de íons com Na+/K+-ATPase basolateral, base pregueada com mitocôndrias", "A célula-tronco fica na camada basal, perto da lâmina basal e da nutrição; o epitélio troca de tipo quando a agressão muda"),
     102: ("B9", "T2", "Junqueira: junções estreitas impedem o refluxo do que foi transportado; transporte apical→basal (intestino, túbulo proximal, vesícula) ou basal→apical (plexo corioide, corpo ciliar); pinocitose em endotélio e mesotélio; célula serosa: RER basal → Golgi → grânulos de condensação → grânulos de zimogênio apicais", "A proteína segue a polaridade da célula da base (síntese) para o ápice (armazenamento e exocitose)"),
     103: ("B9", "T1", "Junqueira: exocitose com fusão da membrana do grânulo; célula caliciforme: grânulos de muco no ápice, núcleo e RER na base, Golgi grande; o muco se hidrata e vira gel lubrificante; células mucosas em esôfago, estômago, salivares, vias respiratória e genital", "A glicoproteína muito hidrofílica incha ao sair e forma o gel"),
     104: ("B10", "T5", "Junqueira: sistema neuroendócrino difuso (APUD): células endócrinas isoladas entre as de revestimento, com hormônios polipeptídicos ou aminas", ""),
     105: ("B9", "T1", "Junqueira: células mioepiteliais fusiformes ou estreladas abraçam as unidades secretoras como um polvo, entre a lâmina basal e as células, com actina, miosina e queratina (prova da origem epitelial)", "A contração comprime a unidade secretora e empurra a secreção para o ducto")}
for p, (b, t, s, q) in J.items():
    it(f"F39p{p}", "livro", f"Junqueira cap. 4, p. {p}", b, t, s, q, arquivo="F39", paginas=[p])
it("F39p106", "livro", "Junqueira cap. 4, p. 106", "B9", "T5", "Junqueira: células secretoras de esteroides (REL abundante, mitocôndrias de cristas tubulares, gotículas de lipídio) e tumores epiteliais (carcinoma, adenocarcinoma)",
   arquivo="F39", paginas=[106], fora="não dado na aula: esteroidogênica é tema de adrenal/gônadas; carcinoma fica para a aula de metástase (Interação epitélio-conjuntivo)")
it("F39p105b", "livro", "Junqueira cap. 4, p. 105 (apudomas)", "B10", "T7", "Junqueira: apudomas, tumores de células do sistema neuroendócrino difuso",
   arquivo="F39", paginas=[105], fora="clínica que a aula não deu (MEMORY §2: UC02 ciclo básico, clínica só se a aula cobra)")

lista = {
    "versao": 2,
    "o_que_a_aula_ensina": "O que é o tecido epitelial e como a forma explica a função: um folheto de células poliédricas justapostas, unidas por junções, polarizadas, com matriz escassa, avascular e apoiado na lâmina basal sobre o conjuntivo; as especializações apicais (microvilo, estereocílio, cílio); a classificação do revestimento por camadas e forma da camada superficial ligada à função de cada local; e o epitélio glandular (desenvolvimento, exócrinas × endócrinas, forma, produto e modo de secreção, cordonal × folicular), reconhecendo tudo na lâmina.",
    "onde_se_encaixa": "Primeira aula de histologia da UC02 (P1), base de todos os tecidos e órgãos seguintes: conjuntivo, interação epitélio-conjuntivo (metástase), vasos (endotélio), linfático e, adiante, todos os sistemas (UC08 digestório, respiratório, renal).",
    "o_que_lembrar": "As características definidoras (justaposição por junções, polaridade, lâmina basal, avascularidade, matriz escassa) com o porquê; a função de cada junção; microvilo × estereocílio × cílio pelo citoesqueleto; como classificar e reconhecer cada epitélio de revestimento e onde ele está; e como reconhecer e classificar glândulas (serosa, mucosa, mista; cordonal, folicular).",
    "clinica_e_tema": False, "motivo_clinica": "",
    "blocos": blocos, "itens": itens, "laminas_sem_conteudo": SEM,
    "paginas_sem_conteudo": {
        "F9": {"5": "outra aula: tecido adiposo e conjuntivo", "6": "outra aula: metástase (Interação epitélio-conjuntivo)",
               "7": "outra aula: tecido conjuntivo frouxo e denso", "8": "outra aula: tecido conjuntivo frouxo"},
        "F39": {"94": "figuras 4.12–4.13 (tipos de epitélio), as mesmas das L65–L77", "98": "figuras 4.21–4.22 (formação e tipos de glândula), as mesmas das L95–L102",
                "107": "figura da célula esteroidogênica e bibliografia: fora da aula"},
        "F19": {"48": "título de seção (Tecido Epitelial)"},
    },
    "trechos": {"F5": "7-14", "F8": "2-4", "F9": "4-10", "F12": "2-2", "F18": "1-2", "F19": "48-63", "F32": "1-21", "F35": "1-19", "F39": "86-107"},
}
(R / "lista.json").write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "itens;", len(SEM), "lâminas sem conteúdo")
