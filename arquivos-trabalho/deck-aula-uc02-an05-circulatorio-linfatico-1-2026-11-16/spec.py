# Especificação — Generalidades sobre os sistemas circulatório e linfático I (UC02 P3, Anatomia; Profa. Katiúcia Paiva; 64 lâminas em duas partes).
# Linha de Davi para anatomia da UC02 (F-20261115-CLAUDE-04 e -06): IO do Kenhub de toda estrutura da aula › AnKing ligado › cloze do slide;
# Kenhub em IO sempre antes de IO ou cloze do slide; figura com um destaque para identificar, várias setas para relação; sem figura repetida.
# Organizador com no máximo 3 lacunas por card (MODELOS-AUTORAL C4, 16/11). Ordem = lâminas. Frente em português, verso em inglês.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, acervo, ORG, finalizar, _call

PIPELINE_VERSAO = 20
_MC = "figura de largura fixa pequena, crédito de imagem e link de vídeo retirados do verso; fica uma linha curta com o que a aula diz"
_MCAT = (1555801443821, 1555802687389, 1555796233474)
REESCRITA_MOTIVOS = {f"ak{n}": {"Extra": _MC} for n in _MCAT}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-an05-20261116a"
SHORT = "u2an05"
LESSON = "2026-uc02-anatomia-05-circulatorio-linfatico-1"
DECK = "NEBLI::UC02::P3::Anatomia::17 Sistemas circulatório e linfático I"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (com Parte E e C4 de 16/11) + GUIA-4 + pipeline v20, 16/11/2026 (F-20261115-CLAUDE-04 e -06, F-20261116-CLAUDE-01 e -02)"
_FIGS = ["tunicas", "microcirculacao", "bomba-muscular", "perfurantes", "mediastino", "faces", "pericardio-seroso", "camadas", "externa", "ventriculo", "valva-mecanismo",
         "valvas-superior", "esqueleto", "circulacao-linfatica", "troncos", "capilares", "pectineos", "faces-pulmonares"]
MEDIA = {f"nebli-uc02-an05-{n}.png": f"img/nebli-uc02-an05-{n}.png" for n in _FIGS}
BUSCA = ("Três caminhos (16/11): Kenhub da Referência Externa por nome de cada estrutura do coração, dos vasos e do sistema linfático (busca/kenhub-inventario.txt); "
         "palavra-chave em AnKing e Referências Externas (busca/anking.txt: arteries/veins, tunica, elastic/muscular arteries, capillaries, precapillary sphincter, venous valves, "
         "pulmonary/systemic circulation, mediastinum, pericardium, endocardium/myocardium/epicardium, chambers, papillary muscles, valves, systole, fibrous skeleton, coronary, "
         "lymph, thoracic duct, lymphoid organs, tonsils); significado em todos os acervos (busca/semantica.jsonl). ")
L = LESSON
def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    c = acervo(nid, cod, bloco, alvo, slide, motivo, lesson=L, run_id=RUN_ID, **kw)
    if not c.get("itens"): c["itens"] = list(kw.get("itens", []))  # acervo() devolve sh() sem os itens quando a nota já tem cópia NEBLI viva
    return c
GER, VAS, POS, PER, CAM, VAL, LIN, DUC, ORL = ("A-visao-geral", "B-vasos-sanguineos", "C-coracao-posicao-e-faces", "D-pericardio-e-parede", "E-camaras", "F-valvas",
                                               "G-linfatico-capilares-e-vasos", "H-troncos-e-ductos", "I-orgaos-linfoides")
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: IMG(f"nebli-uc02-an05-{n}.png")
SEM = "busquei em AnKing, MCAT, AnatoKing, Dope, BlueLink e Kenhub (busca/anking.txt e semantica.jsonl); "
CLI = SEM + "o AnKing só tem a fisiologia e a clínica (resistência, sopros, cardiopatias, linfomas); "


_CORN = {"V": "verde", "A": "azul", "R": "rosa"}
def KH(key, nid, cod, bloco, alvo, slide, motivo, itens):
    """IO do Kenhub; se a nota já tem cópia NEBLI viva em outra aula, entra por associação, sem duplicar."""
    vivas = _call("findNotes", query=f'"tag:NEBLI::source::nid-{nid}" -"tag:NEBLI::retirado::*" -"tag:NEBLI::run::{RUN_ID}"')
    if vivas:
        return sh(vivas[0], _CORN[cod[0]], bloco, alvo, slide, motivo + "; a nota já é de outra aula e entra aqui por associação", itens=list(itens))
    return kh("kh-" + key, nid, cod, bloco, alvo, slide, motivo, itens=list(itens))
def _m(pares, cod, slide, itens, motivo, bloco):
    return [kh("kh-" + k, nid, cod, bloco, alvo, slide, motivo, itens=list(itens)) for k, nid, alvo in pares]


EXCLUIDOS = [
 (1368292090487, "AnKing sons de ausculta (sopros, cliques) e demais cards de valvopatia: semiologia e patologia cardíaca, fora da aula; as bulhas e focos são só uma figura da lâmina 43"),
 (1470841609507, "AnKing resistência vascular sistêmica e pulmonar, débito, série e paralelo: fisiologia cardiovascular, de outra aula"),
 (1471990007665, "AnKing Eisenmenger, canal arterial, coarctação da aorta: cardiopatias congênitas, fora da aula"),
 (1521503693800, "AnKing varizes e insuficiência venosa crônica: clínica; a aula só descreve as válvulas e a bomba muscular"),
 (1472311744141, "AnKing derivados embrionários do seio venoso: embriologia cardíaca, de outra aula"),
 (1480564217692, "AnKing leucemias, linfomas, seleção de linfócitos T e demais cards de órgãos linfoides: imunologia e patologia, de outra aula (Imunologia); aqui só a anatomia dos órgãos"),
 (1472321256473, "AnKing 'the middle layer of the pericardium is the parietal layer of serous pericardium': lacuna de cinco palavras; as lâminas do pericárdio entram pelo organizador da lâmina 30"),
 (1472321259575, "AnKing 'the inner layer of the pericardium is the visceral layer of serous pericardium (epicardium)': lacuna de seis palavras; entra pelo organizador da lâmina 30"),
 (1482115579210, "AnKing quilomícrons chegam ao sangue pelo ducto torácico: LowYield de absorção de lipídios (digestório, UC08), com figura de largura fixa; o ducto torácico entra pelos cards da lâmina 60"),
 (1555796495985, "MCAT veias pulmonares (alternativas na dica), MCAT tricúspide 1555796223998 (repete o AnKing e o IO do Kenhub), AnKing cavidade pericárdica 1472321262004 (raiz na frente) e AnKing capacitância das veias 1470850165637 (verso vazio, repete o cloze da lâmina 20): retirados pelo revisor único, 16/11"),
 (1471806052273, "AnKing 'the outer layer of the arterial wall is the adventitia' (figura de largura fixa no verso) e 'capillaries are thin-walled vessels' 1470839391407 (mesma resposta do card dos capilares como local de troca): ficam o organizador das túnicas e o AnKing 1470839388021"),
 (1470839348573, "AnKing 'the smallest branches of arteries are known as arterioles': raiz visível e verso vazio, repete o organizador dos tipos de artéria (revisor único, segunda passada)"),
 (1555795757256, "MCAT trajeto completo do sangue (lacuna de dez etapas) e definições de sístole e diástole com lacuna de frase: fora do formato de lacuna curta; o conteúdo entra pelos organizadores das valvas"),
 (1560040745566, "MCAT quilomícrons no sistema linfático: absorção de lipídios, da Fisiologia do digestório (UC08); a função de transporte entra pelo cloze da lâmina 46"),
 (1792571969146, "Kenhub cúspides das valvas aórtica e pulmonar, músculos papilares de cada ventrículo, ramos das coronárias e linfonodos por região: anatomia regional detalhada, da aula 06 e das UCs seguintes"),
]
FORA_DO_RECORTE = []
ESTRUTURAS_FORA = {
 "Aorta abdominal": "citada só numa alternativa de questão sobre os ramos da aorta, que é da Anatomia 06",
 "Aorta descendente": "citada só numa alternativa de questão sobre os ramos da aorta, que é da Anatomia 06",
 "Bulbo": "o texto diz 'bulbo do olho'; o bulbo do Kenhub é o do tronco encefálico",
 "Central": "palavra comum no texto (sistema nervoso central, núcleo central), não a estrutura do Kenhub",
 "Clavícula": "citada como região de uma cadeia de linfonodos; o osso é da Anatomia 02",
 "Córnea": "exemplo de tecido avascular sem vasos linfáticos; a estrutura é de outra UC",
 "Córtex": "palavra em rótulo de figura do linfonodo, sem estrutura a identificar nesta aula",
 "Dente": "exemplo de tecido sem vasos linfáticos; a estrutura é de outra aula",
 "Epiderme": "exemplo de tecido avascular sem vasos linfáticos; é da Histologia",
 "Esterno": "osso de referência para a posição do coração; é card da Anatomia 02",
 "Estômago": "órgão citado só como território drenado ou exemplo; é de outra aula",
 "Faringe": "citada no nome do anel linfático da faringe, cujas tonsilas têm IO; a faringe é de outra UC",
 "Fígado": "órgão citado só como território drenado ou exemplo; é de outra aula",
 "Intestino delgado": "órgão citado só como território drenado ou exemplo; é de outra aula",
 "Pâncreas": "órgão citado só como território drenado ou exemplo; é de outra aula",
 "Medula": "palavra dentro de 'medula óssea', que tem card",
 "Medula óssea": "o deck traz a medula óssea vermelha, que é a que a lâmina 62 cita como órgão linfoide primário",
 "Mucosa": "citada como local dos nódulos linfáticos; a mucosa é da Histologia",
 "Pelos": "palavra comum no texto (pelos músculos), não a estrutura",
 "Posição anatômica": "termo da Anatomia 01, usado numa frase da monitoria",
 "Região torácica": "expressão do esquema da bomba respiratória, não uma estrutura a identificar",
 "Tecido adiposo": "tecido citado só na composição da parede; é assunto da Histologia",
 "Tecido conjuntivo": "tecido citado só na composição da parede; é assunto da Histologia",
 "Tecido conjuntivo denso": "tecido citado só na composição da parede; é assunto da Histologia",
 "Tecido conjuntivo frouxo": "tecido citado só na composição da parede; é assunto da Histologia"
}

CARDS = [
 # ---------- A. Visão geral (3–5)
 au("au-funcoes", ORG("<b>Sistema circulatório</b>, funções:<br><br>- leva aos tecidos: nutrição e {{c1::oxigenação}}<br>- retira dos tecidos: {{c1::resíduos}} do metabolismo<br>- carrega células do sistema {{c1::imunológico}}"),
    "A-aula", GER, "funções do sistema circulatório", 3, "lâmina 3 e roteiro teórico", extra="It also carries hormones and helps regulate body temperature.", itens=["L3"],
    lacuna=SEM + "nenhum card reúne as funções do sistema circulatório"),
 au("au-componentes", "<b>Órgãos hematopoiéticos</b>, segundo a aula: medula óssea, {{c1::baço}} e {{c1::fígado}}.",
    "R-detalhe", GER, "órgãos hematopoiéticos", 4, "lâmina 4 e roteiro teórico", extra="Cardiovascular system: heart and blood vessels.<br>Lymphatic system: lymphatic vessels and lymphoid organs.", itens=["L4"],
    lacuna=SEM + "nenhum card lista os órgãos hematopoiéticos como a aula"),
 au("au-fechado", "<b>Sistema cardiovascular</b>: é um circuito {{c1::fechado}}, em que o sangue sai do coração pelas artérias, passa pelos {{c1::capilares}} e volta pelas veias.",
    "A-aula", GER, "sistema fechado", 5, "lâmina 5", extra="The lymphatic system runs in parallel and returns tissue fluid to the veins.", itens=["L5", "L7"],
    lacuna=SEM + "nenhum card dá o circuito fechado"),
 # ---------- B. Vasos sanguíneos (6–20)
 K(1555801443821, "A-aula", VAS, "artérias levam sangue para fora do coração", 6, "MCAT: definição de artéria (lâmina 6)", origin="MCAT", itens=["L6"]),
 K(1555802687389, "A-aula", VAS, "veias levam sangue para o coração", 6, "MCAT: definição de veia (lâmina 6)", origin="MCAT", itens=["L6"]),
 au("au-pulmonar-inverso", "Na <b>circulação pulmonar</b>, a artéria leva sangue {{c1::desoxigenado}}, e a veia leva sangue {{c1::oxigenado}}, ao contrário da circulação sistêmica.",
    "V-pilar", VAS, "sangue nas artérias e veias pulmonares", 6, "lâmina 6", extra="Artery and vein are defined by the direction of flow, not by the oxygen content.", itens=["L6"],
    lacuna="o MCAT dá a veia pulmonar; falta o par artéria e veia na circulação pulmonar"),
 au("au-sequencia", "<b>Vasos sanguíneos</b>, na ordem do fluxo: artéria, {{c1::arteríola}}, capilar, {{c1::vênula}} e veia.",
    "A-aula", VAS, "sequência dos vasos", 7, "lâmina 7", extra="Arteries branch (irrigation); veins merge as tributaries (venous drainage).", itens=["L7"],
    lacuna=SEM + "nenhum card dá a sequência dos vasos"),
 au("au-tunicas", ORG("<b>Parede do vaso</b>, três túnicas:<br><br>- <u>interna</u>, com o endotélio: {{c1::íntima}}<br>- com o <u>músculo liso</u>: {{c1::média}}<br>- <u>externa</u>: {{c1::adventícia}}"),
    "V-pilar", VAS, "túnicas íntima, média e adventícia", 8, "lâmina 8 e P4 (verdadeiro ou falso com túnicas trocadas)",
    extra="The capillary has only endothelium and a basement membrane." + FIG("tunicas"), itens=["L8", "PV3"], lacuna="o AnKing cita túnicas só em doenças; nenhum card dá as três túnicas"),
 *_m([("tunica-intima", 1792603707394, "túnica íntima da artéria"), ("tunica-media", 1792603707395, "túnica média da artéria"), ("tunica-adventicia", 1792624062436, "túnica adventícia")],
     "A-aula", 8, ["L8"], "lâmina 8: reconhecer cada túnica", VAS),
 au("au-arterias-tipos", ORG("<b>Artérias</b>, tipos pela função:<br><br>- de <u>condução</u>, amortecem a pressão: {{c1::elásticas}}<br>- <u>distribuidoras</u>, de porte médio: {{c1::musculares}}<br>- de <u>resistência</u>, microscópicas: {{c1::arteríolas}}"),
    "V-pilar", VAS, "artérias elásticas, musculares e arteríolas", 10, "lâmina 10 e roteiro teórico",
    extra="Elastic arteries: aorta, its main branches and the pulmonary trunk.<br>Muscular arteries regulate flow by vasoconstriction and vasodilation.", itens=["L10"],
    lacuna="o AnKing diz que a arteríola tem a maior resistência; falta a classificação da lâmina"),
 K(1470839351508, "A-step", VAS, "arteríolas: maior resistência", 10, "AnKing: as arteríolas são os vasos de resistência (lâmina 10)", itens=["L10"]),
 *_m([("arteria-elastica", 1792603707415, "artéria elástica"), ("arteria-muscular", 1792603707414, "artéria muscular"), ("arteriola", 1792603707418, "arteríola"),
      ("capilar", 1792603707260, "capilar"), ("venula", 1792603707416, "vênula")], "A-aula", 10, ["L10", "L7"], "lâminas 7 e 10: reconhecer cada tipo de vaso", VAS),
 au("au-capilares", ORG("<b>Capilares sanguíneos</b>, tipos:<br><br>- parede <u>sem poros</u>: {{c1::contínuo}}<br>- endotélio com <u>poros</u>: {{c1::fenestrado}}<br>- membrana basal <u>incompleta</u> e grandes fendas: {{c1::sinusoide}}"),
    "A-aula", VAS, "capilares contínuo, fenestrado e sinusoide", 11, "lâmina 11", extra="Permeability rises from continuous to sinusoidal capillaries.", itens=["L11"],
    lacuna="o AnKing cita os tipos em rim e fígado; falta a classificação"),
 K(1470839388021, "A-step", VAS, "capilares: local de troca", 11, "AnKing: os capilares são os vasos de troca (lâmina 11), achado pela busca por significado", itens=["L11"]),
 au("au-capilares-troca", "<b>Capilares</b> são os vasos de {{c1::troca}} entre o sangue e o líquido intersticial, e faltam nos epitélios, na córnea, na lente e na {{c1::cartilagem}}.",
    "A-aula", VAS, "capilares: vasos de troca", 11, "lâmina 11", extra="They lie close to almost every cell of the body.", itens=["L11"], lacuna=SEM + "nenhum card dá a função e as ausências dos capilares"),
 kh("kh-capilar-sinusoide", 1792603707386, "R-detalhe", VAS, "capilar sinusoide", 11, "lâmina 11", itens=["L11"]),
 au("au-microcirculacao", "Na <b>microcirculação</b>, o sangue passa da arteríola à {{c1::metarteríola}}, dela aos capilares e deles à vênula <u>pós-capilar</u>.",
    "A-aula", VAS, "metarteríola", 13, "lâmina 13", extra="One metarteriole feeds a capillary bed of 10 to 100 capillaries.", itens=["L13", "L14"],
    lacuna="o AnKing dá o esfíncter pré-capilar; falta a sequência da microcirculação"),
 au("au-vasomotricidade", "<b>Vasomotricidade</b>: os esfíncteres {{c1::pré-capilares}} contraem e relaxam e, assim, regulam o fluxo de sangue no {{c1::leito capilar}}.",
    "V-pilar", VAS, "vasomotricidade", 14, "lâmina 14 e roteiro teórico", extra="When they contract, blood bypasses the bed through the thoroughfare channel." + FIG("microcirculacao"), itens=["L14"],
    lacuna="o AnKing nomeia o esfíncter; falta a vasomotricidade"),
 au("au-anastomoses", "<b>Anastomoses arteriovenosas</b>: desviam o sangue do leito capilar e regulam a {{c1::temperatura}} corporal, nas extremidades e mucosas.",
    "R-detalhe", VAS, "anastomoses arteriovenosas", 15, "lâmina 15", extra="They prevent heat loss.", itens=["L15"], lacuna=SEM + "nenhum card dá a função das anastomoses arteriovenosas"),
 au("au-veias-tipos", ORG("<b>Veias</b>, tipos:<br><br>- drenam os <u>capilares</u> e formam plexos: {{c1::vênulas}}<br>- têm <u>válvulas</u> e acompanham artérias: veias {{c1::médias}}<br>- devolvem o sangue ao <u>coração</u>: {{c1::grandes}} veias"),
    "A-aula", VAS, "vênulas, veias médias e grandes veias", 16, "lâmina 16 e roteiro teórico", extra="A venous sinus has no muscle in its wall.", itens=["L16"],
    lacuna=SEM + "nenhum card classifica as veias"),
 kh("kh-valvula-veia", 1792603707399, "A-aula", VAS, "válvula da veia", 16, "lâmina 16", itens=["L16"]),
 au("au-bomba-muscular", "<b>Bomba muscular esquelética</b>: a contração do {{c1::tríceps sural}} comprime as veias médias da perna e empurra o sangue para cima, e as {{c1::válvulas}} impedem o refluxo.",
    "V-pilar", VAS, "bomba muscular esquelética", 17, "lâmina 17, roteiro teórico e P4", extra="It is called the second heart.<br>Venous return, like lymph flow, is helped by muscle contraction." + FIG("bomba-muscular"),
    itens=["L17", "PV3"], lacuna="o AnKing cita válvulas em varizes; falta a bomba muscular"),
 au("au-perfurantes", "<b>Veias perfurantes</b> atravessam a {{c1::fáscia}} muscular e levam o sangue das veias superficiais para as veias {{c1::profundas}}.",
    "A-aula", VAS, "veias perfurantes", 18, "lâmina 18 e roteiro teórico", extra="They are also called communicating veins." + FIG("perfurantes"), itens=["L18"],
    lacuna=SEM + "nenhum card define veias perfurantes"),
 au("au-acompanhantes", "<b>Veias acompanhantes</b>: nos membros, seguem a {{c1::artéria}} e levam o mesmo nome, em geral em número de {{c1::duas}} ou mais.",
    "A-aula", VAS, "veias acompanhantes", 19, "lâmina 19 e roteiro teórico", extra="The pulse of the artery helps push venous blood: the arteriovenous pump.", itens=["L19"],
    lacuna=SEM + "nenhum card define veias acompanhantes"),
 au("au-volume", "Em repouso, as <b>veias</b> guardam cerca de {{c1::64%}} do sangue, e as artérias cerca de 13%.",
    "R-detalhe", VAS, "distribuição do sangue", 20, "lâmina 20", extra="That is why veins are called capacitance vessels.", itens=["L20"], lacuna="o AnKing diz que as veias têm a maior capacitância; falta o número da lâmina"),
 # ---------- C. Coração: funções, posição e faces (21–25)
 au("au-lados", "<b>Coração</b>: o lado {{c1::direito}} bombeia para a circulação <u>pulmonar</u> (pequena), e o lado {{c1::esquerdo}} bombeia para a circulação <u>sistêmica</u> (grande).",
    "V-pilar", POS, "lado direito e lado esquerdo", 21, "lâmina 21 e roteiro teórico", extra="The right side receives deoxygenated blood from the body; the left side receives oxygenated blood from the lungs.", itens=["L21"],
    lacuna="o AnKing dá o trajeto por etapas; falta o par lado direito e lado esquerdo"),
 au("au-localizacao", "<b>Coração</b>: fica no mediastino {{c1::médio}}, com {{c1::um terço}} à direita da linha mediana e o restante à esquerda.",
    "V-pilar", POS, "localização do coração", 22, "lâminas 22 e 23 e roteiro teórico", extra="It weighs 250 to 350 g and rests on the diaphragm, behind the sternum." + FIG("mediastino"), itens=["L22", "L23", "M3"],
    lacuna=SEM + "nenhum card dá a posição do coração no mediastino"),
 *_m([("mediastino-medio", 1792517964956, "mediastino médio")], "A-aula", 23, ["L23"], "lâmina 23", POS),
 au("au-base-apice", "<b>Coração</b>: a base é {{c1::superior}}, onde chegam e saem os grandes vasos, e o ápice é inferior, formado pelo ventrículo {{c1::esquerdo}}.",
    "A-aula", POS, "base e ápice", 24, "lâmina 24 e monitoria", extra="The base lies behind the sternum at the level of the third costal cartilage.", itens=["L24", "M1"],
    lacuna=SEM + "nenhum card dá a base e o ápice do coração"),
 *_m([("apice", 1792571969098, "ápice do coração"), ("base", 1792571969106, "base do coração")], "A-aula", 24, ["L24", "RP3"], "lâmina 24 e roteiro prático", POS),
 au("au-faces-a", ORG("<b>Coração</b>, câmara de cada face:<br><br>- <u>esternocostal</u> (anterior): ventrículo {{c1::direito}}<br>- <u>diafragmática</u> (inferior): os {{c1::dois}} ventrículos"),
    "V-pilar", POS, "faces esternocostal e diafragmática", 25, "lâmina 25 e q-0356 (caiu na P4)", extra="The diaphragmatic surface rests on the central tendon and corresponds to the inferior border." + FIG("faces"),
    itens=["L25", "Q0356"], lacuna=SEM + "nenhum card dá a câmara de cada face do coração"),
 au("au-faces-b", ORG("<b>Coração</b>, câmara de cada face:<br><br>- pulmonar <u>direita</u>: {{c1::átrio}} direito<br>- pulmonar <u>esquerda</u>: {{c1::ventrículo}} esquerdo"),
    "V-pilar", POS, "faces pulmonares", 25, "lâmina 25 e q-0356 (caiu na P4)", extra="The left pulmonary surface is the left border, not the inferior one, which was the trap in the exam.", itens=["L25", "Q0356"],
    lacuna=SEM + "nenhum card dá a câmara de cada face do coração"),
 # ---------- D. Pericárdio e camadas da parede (26–32)
 au("au-pericardio", "<b>Pericárdio</b>: membrana {{c1::fibrosserosa}} que envolve o coração e o início dos grandes vasos, mantém a sua posição no mediastino e dá liberdade de {{c1::movimento}}.",
    "A-aula", PER, "pericárdio", 26, "lâmina 26 e roteiro teórico", extra="It has a fibrous part and a serous part.", itens=["L26"], lacuna="o AnKing dá as camadas; falta a definição e a função"),
 kh("kh-pericardio", 1792571968909, "A-aula", PER, "pericárdio", 26, "lâmina 26 e roteiro prático", itens=["L26", "RP3"]),
 au("au-pericardio-fibroso", "<b>Pericárdio fibroso</b>: camada superficial, resistente e {{c1::inelástica}}, contínua com a adventícia dos grandes vasos e com o centro tendíneo do {{c1::diafragma}}.",
    "A-aula", PER, "pericárdio fibroso", 27, "lâmina 27, roteiro prático e Moore", extra="The pericardiacophrenic ligament joins it to the diaphragm, and sternopericardial ligaments join it to the sternum.",
    itens=["L27", "MO2"], lacuna="o AnKing dá as lâminas do seroso; falta o pericárdio fibroso"),
 au("au-pericardio-seroso", ORG("<b>Pericárdio seroso</b>, lâminas:<br><br>- <u>externa</u>, fundida ao pericárdio fibroso: {{c1::parietal}}<br>- <u>interna</u>, sobre o coração: {{c1::visceral}}<br>- outro nome da lâmina interna: {{c2::epicárdio}}"),
    "V-pilar", PER, "lâminas do pericárdio seroso", 30, "lâmina 30 e roteiro teórico", extra="The pericardial cavity, with pericardial fluid, lies between the two layers." + FIG("pericardio-seroso"), itens=["L30"],
    lacuna="o AnKing tem um card por lâmina; falta o quadro com o epicárdio"),
 K(1472321253969, "A-step", PER, "camada mais externa do pericárdio: pericárdio fibroso", 27, "AnKing: o pericárdio fibroso (lâmina 27), achado pela busca por significado", itens=["L27"]),
 sh(1794772769106, "azul", PER, "cavidade pericárdica", 30, "lâmina 30; a nota já é da aula 01 (cavidades) e entra aqui por associação", itens=["L30"]),
 sh(1794772768606, "azul", POS, "mediastino", 23, "lâmina 23; a nota já é da aula 01 (cavidades) e entra aqui por associação", itens=["L23"]),
 au("au-tamponamento", "No <b>tamponamento cardíaco</b>, o líquido se acumula na cavidade {{c1::pericárdica}} e comprime o coração, porque o pericárdio fibroso não se distende.",
    "R-detalhe", PER, "tamponamento cardíaco", 30, "monitoria: o exemplo clínico do pericárdio", extra="The heart cannot fill properly during diastole.", itens=["M2"],
    lacuna="o AnKing tem a clínica completa do tamponamento; aqui só a consequência anatômica"),
 au("au-camadas", ORG("<b>Parede do coração</b>, camadas:<br><br>- <u>interna</u>, endotélio e conjuntivo: {{c1::endocárdio}}<br>- <u>média</u>, músculo cardíaco: {{c1::miocárdio}}<br>- <u>externa</u>, mesotélio e tecido adiposo: {{c1::epicárdio}}"),
    "V-pilar", CAM, "endocárdio, miocárdio e epicárdio", 31, "lâmina 31 e roteiro teórico", extra="The myocardium makes up about 95% of the wall.<br>The endocardium also lines the valves." + FIG("camadas"), itens=["L31"],
    lacuna="o AnKing cita as camadas em doenças; falta o quadro das três camadas"),
 kh("kh-endocardio", 1792603707420, "A-aula", CAM, "endocárdio", 31, "lâmina 31", itens=["L31"]),
 # ---------- E. Anatomia externa e câmaras (33–36)
 au("au-sulcos", "<b>Sulco coronário</b>: separa os {{c1::átrios}} dos ventrículos, e os sulcos interventriculares anterior e posterior marcam o {{c1::septo}} entre os ventrículos.",
    "A-aula", CAM, "sulcos do coração", 33, "lâmina 33 e roteiro prático", extra="The coronary arteries run in these grooves." + FIG("externa"), itens=["L33", "RP2"],
    lacuna=SEM + "nenhum card dá os sulcos do coração"),
 *_m([("sulco-coronario", 1792571969114, "sulco coronário"), ("coronaria-direita", 1792571969102, "artéria coronária direita"), ("coronaria-esquerda", 1792571969171, "artéria coronária esquerda"),
      ("ostio-seio-coronario", 1792571969123, "óstio do seio coronário")], "A-aula", 33, ["L33", "RP2", "Q0358"], "lâmina 33 e roteiro prático (mesas 4 e 5)", CAM),
 au("au-coronarias", "As artérias <b>coronárias</b> são os primeiros ramos da {{c1::aorta}}, e o sangue venoso do coração volta pelo seio coronário, que se abre no átrio {{c1::direito}}.",
    "V-pilar", CAM, "coronárias e seio coronário", 41, "q-0358 (caiu na P4) e lâmina 41", extra="Their openings lie above the right and left cusps of the aortic valve.", itens=["Q0358", "L41"],
    lacuna="o AnKing dá a origem embrionária do seio coronário; falta de onde saem as coronárias e onde o seio se abre"),
 *_m([("aorta-ascendente", 1792571968966, "aorta ascendente"), ("arco-aortico", 1792571968946, "arco da aorta"), ("tronco-pulmonar", 1792571969029, "tronco pulmonar"),
      ("veia-cava-superior", 1792571968958, "veia cava superior"), ("veia-cava-inferior", 1792571968914, "veia cava inferior"), ("veias-pulmonares", 1792571969030, "veias pulmonares")],
     "A-aula", 33, ["L33", "RP3"], "lâmina 33 e roteiro prático (mesas 7 e 9): os vasos da base", CAM),
 *_m([("tronco-braquiocefalico", 1792571968969, "tronco braquiocefálico"), ("carotida-comum-esquerda", 1792571968960, "artéria carótida comum esquerda"),
      ("subclavia-esquerda", 1792571968929, "artéria subclávia esquerda"), ("pulmonar-direita", 1792571969031, "artéria pulmonar direita")], "R-detalhe", 33, ["RP3"],
     "roteiro prático (mesa 9): ramos do arco da aorta e do tronco pulmonar", CAM),
 au("au-camaras", "<b>Câmaras do coração</b>: os átrios são as câmaras {{c1::receptoras}}, superiores, e os ventrículos são as câmaras de {{c1::bombeamento}}, inferiores.",
    "A-aula", CAM, "átrios e ventrículos", 34, "lâmina 34 e roteiro teórico", extra="The heart is a double pump, pulmonary and systemic, divided by the interatrial and interventricular septa.", itens=["L34"],
    lacuna="o AnKing dá o trajeto do sangue; falta o papel de cada tipo de câmara"),
 *_m([("atrio-direito", 1792571969095, "átrio direito"), ("atrio-esquerdo", 1792571969113, "átrio esquerdo"), ("ventriculo-direito", 1792517965104, "ventrículo direito"),
      ("ventriculo-esquerdo", 1792517965099, "ventrículo esquerdo"), ("septo-interventricular", 1792571969138, "septo interventricular"), ("septo-interatrial", 1792571969122, "septo interatrial")],
     "V-pilar", 34, ["L34", "RP1"], "lâmina 34 e roteiro prático (mesas 1 a 3)", CAM),
 au("au-pectineos", "Nos <b>átrios</b>, a parede posterior é lisa, e a parede anterior do átrio direito e as aurículas têm músculos {{c1::pectíneos}}.",
    "A-aula", CAM, "músculos pectíneos", 35, "lâmina 35 e roteiro prático", extra="The auricles increase the storage capacity of the atria." + FIG("pectineos"), itens=["L35", "M3", "RP1"],
    lacuna=SEM + "nenhum card dá os músculos pectíneos"),
 kh("kh-auricula-esquerda", 1792571969094, "A-aula", CAM, "aurícula (apêndice atrial) esquerda", 35, "lâmina 35", itens=["L35"]),
 au("au-ventriculo", ORG("<b>Ventrículos</b>, estruturas da parede:<br><br>- cristas de <u>miocárdio</u> na parede: {{c1::trabéculas cárneas}}<br>- cones de miocárdio que <u>puxam</u> as cordas: músculos {{c1::papilares}}<br>- fios de tecido <u>conjuntivo</u> presos às valvas: {{c1::cordas tendíneas}}"),
    "V-pilar", CAM, "trabéculas, papilares e cordas", 36, "lâmina 36 e roteiro prático (mesa 2)", extra="Papillary muscles and trabeculae are myocardium; chordae tendineae are connective tissue." + FIG("ventriculo"),
    itens=["L36", "RP1"], lacuna=SEM + "nenhum card dá as estruturas da parede ventricular"),
 *_m([("musculos-papilares", 1792571969158, "músculos papilares"), ("cordas-tendineas", 1792571969139, "cordas tendíneas da valva tricúspide")], "A-aula", 36, ["L36", "RP1"],
     "lâmina 36 e roteiro prático (mesa 2)", CAM),
 # ---------- F. Valvas e esqueleto fibroso (37–44)
 au("au-valvas-funcao", "<b>Valvas semilunares</b> impedem que o sangue volte das {{c1::artérias}} para a câmara que o bombeou, e as <b>atrioventriculares</b> impedem que volte para os {{c1::átrios}}.",
    "V-pilar", VAL, "função das valvas", 37, "lâmina 37 e roteiro teórico", extra="Tricuspid and mitral are atrioventricular; aortic and pulmonary are semilunar.", itens=["L37", "RT1"],
    lacuna="o MCAT localiza cada valva; falta a função de cada grupo"),
 au("au-valva-mecanismo", "Quando o <b>ventrículo</b> contrai, os músculos papilares também contraem e puxam as {{c1::cordas tendíneas}}, o que impede a {{c1::eversão}} da valva para o átrio.",
    "A-aula", VAL, "mecanismo da valva atrioventricular", 38, "lâmina 38 e monitoria", extra="The valve opens when atrial pressure exceeds ventricular pressure, with relaxed papillary muscles." + FIG("valva-mecanismo"),
    itens=["L38"], lacuna=SEM + "nenhum card dá o mecanismo de fechamento da valva atrioventricular"),
 K(1555796233474, "A-aula", VAL, "mitral: entre átrio e ventrículo esquerdos", 40, "MCAT: posição da mitral (lâmina 40)", origin="MCAT", itens=["L40", "RT1"]),
 K(1470839322331, "A-step", VAL, "do átrio direito ao ventrículo direito pela tricúspide", 40, "AnKing: o trajeto pela tricúspide (lâmina 40)", itens=["L40"]),
 K(1470839294833, "A-step", VAL, "do ventrículo esquerdo à aorta pela valva aórtica", 41, "AnKing: o trajeto pela valva aórtica (lâmina 41)", itens=["L41", "RT1"]),
 au("au-cuspides", "<b>Valva atrioventricular direita</b>: tem {{c1::três}} válvulas (anterior, posterior e septal), e a esquerda, mitral, tem {{c1::duas}}.",
    "A-aula", VAL, "número de válvulas das atrioventriculares", 40, "lâmina 40", extra="Hence tricuspid and bicuspid.<br>Semilunar valves have three cusps and no chordae tendineae.", itens=["L40", "M1"],
    lacuna=SEM + "nenhum card dá o número de válvulas de cada valva atrioventricular"),
 *_m([("valva-tricuspide", 1792571969132, "valva tricúspide"), ("valva-mitral", 1792571969141, "valva mitral"), ("valva-aortica", 1792571969140, "valva aórtica"),
      ("valva-pulmonar", 1792571969133, "valva pulmonar")], "V-pilar", 40, ["L40", "L41", "RP1", "RP2"], "lâminas 40 e 41 e roteiro prático", VAL),
 au("au-sistole", ORG("<b>Valvas</b>, estado em cada fase:<br><br>- <u>sístole</u> ventricular, abertas: {{c1::semilunares}}<br>- <u>diástole</u>, abertas: {{c1::atrioventriculares}}"),
    "V-pilar", VAL, "valvas na sístole e na diástole", 42, "lâmina 42, roteiro teórico e q-0357 (caiu na P4)",
    extra="When the ventricles contract, the pulmonary and aortic valves open and blood goes to the lungs and to the aorta." + FIG("valvas-superior"), itens=["L42", "Q0357"],
    lacuna="o MCAT define sístole e diástole com lacuna de frase; falta o estado das valvas"),
 au("au-esqueleto", "<b>Esqueleto fibroso do coração</b>: tecido conjuntivo denso que {{c1::fixa}} as valvas e evita a {{c1::dilatação}} excessiva dos óstios.",
    "A-aula", VAL, "esqueleto fibroso", 44, "lâmina 44, roteiro teórico e Moore", extra="Its four fibrous rings also insulate the atria electrically from the ventricles." + FIG("esqueleto"), itens=["L44", "MO3"],
    lacuna=SEM + "nenhum card dá o esqueleto fibroso do coração"),
 *_m([("anel-tricuspide", 1792571969156, "anel fibroso da valva tricúspide"), ("anel-mitral", 1792571969157, "anel fibroso da valva mitral")], "R-detalhe", 44, ["L44", "MO3"],
     "lâmina 44: os anéis do esqueleto fibroso", VAL),
 # ---------- G. Linfático: funções, capilares, vasos (46–52)
 au("au-linfa-funcoes", ORG("<b>Sistema linfático</b>, funções:<br><br>- drena o excesso de líquido {{c1::intersticial}}<br>- transporta {{c1::lipídios}} e vitaminas lipossolúveis absorvidos<br>- participa da {{c1::defesa}} (resposta imune)"),
    "A-aula", LIN, "funções do sistema linfático", 46, "lâmina 46 e roteiro teórico", extra="About 3 liters of fluid a day return to the blood through lymph; without it there is edema.", itens=["L46", "RC1"],
    lacuna="o AnKing tem um card para o retorno de líquido; falta o quadro das três funções"),
 K(1471466870844, "A-step", LIN, "excesso de líquido filtrado volta pela linfa", 46, "AnKing: a drenagem do líquido intersticial (lâmina 46)", itens=["L46", "RC1"]),
 au("au-circulacao-linfatica", "<b>Circulação linfática</b>, na ordem: capilares linfáticos, vasos linfáticos, {{c1::linfonodos}}, troncos linfáticos, {{c1::ductos}} coletores e rede venosa.",
    "V-pilar", LIN, "sequência da circulação linfática", 48, "lâmina 48 e P4 (caiu em prova)", extra="Interstitial fluid becomes lymph when it enters the lymphatic capillaries." + FIG("circulacao-linfatica"),
    itens=["L48", "PV1"], lacuna=SEM + "nenhum card dá a sequência da circulação linfática"),
 au("au-capilar-linfatico", "<b>Capilares linfáticos</b>: começam em fundo {{c1::cego}}, não têm membrana {{c1::basal}} e suas células endoteliais se sobrepõem como miniválvulas.",
    "A-aula", LIN, "capilares linfáticos", 49, "lâmina 49 e roteiro teórico", extra="That makes them more permeable than blood capillaries, even to proteins and cells.", itens=["L49"],
    lacuna="o AnKing cita os lactíferos; falta a estrutura do capilar linfático"),
 au("au-vasos-linfaticos", "<b>Vasos linfáticos</b> coletores têm {{c1::válvulas}} numerosas e membrana basal <u>descontínua</u>.",
    "A-aula", LIN, "vasos linfáticos", 50, "lâmina 50", extra="The valves give the vessel a beaded look.", itens=["L50"], lacuna=SEM + "nenhum card dá a estrutura do vaso linfático"),
 kh("kh-vaso-linfatico", 1792624062515, "A-aula", LIN, "vaso linfático", 50, "lâmina 50", itens=["L50"]),
 au("au-transporte-linfa", ORG("<b>Linfa</b>, o que a faz andar:<br><br>- contração do músculo {{c1::liso}} do vaso<br>- bomba muscular {{c1::esquelética}}<br>- bomba {{c1::respiratória}}, pela pressão entre tórax e abdome"),
    "A-aula", LIN, "transporte da linfa", 51, "lâmina 51 e roteiro teórico", extra="There is no central pump like the heart.", itens=["L51"], lacuna=SEM + "nenhum card dá os mecanismos de transporte da linfa"),
 au("au-sem-linfaticos", "Não têm <b>vasos linfáticos</b> os tecidos avasculares, o sistema nervoso {{c1::central}}, a medula óssea, os ossos e os {{c1::dentes}}.",
    "A-aula", LIN, "tecidos sem vasos linfáticos", 52, "lâmina 52 e P4 (verdadeiro ou falso)", extra="Avascular tissues: cartilage, epidermis and cornea.", itens=["L52", "PV2"],
    lacuna=SEM + "nenhum card lista os tecidos sem vasos linfáticos"),
 # ---------- H. Troncos, cisterna e ductos (56–61)
 au("au-troncos-a", ORG("<b>Troncos linfáticos</b>, região drenada:<br><br>- <u>cabeça</u> e pescoço: {{c1::jugulares}}<br>- <u>membros superiores</u>: {{c1::subclávios}}<br>- parede torácica, <u>pulmões</u> e coração: {{c1::broncomediastinais}}"),
    "A-aula", DUC, "troncos jugulares, subclávios e broncomediastinais", 56, "lâmina 56 e roteiro teórico", extra="There is one of each on the right and on the left." + FIG("troncos"), itens=["L56"],
    lacuna=SEM + "nenhum card dá os troncos linfáticos"),
 au("au-troncos-b", ORG("<b>Troncos linfáticos</b>, região drenada:<br><br>- estômago, intestinos, <u>fígado</u> e baço: {{c1::intestinal}}<br>- <u>membros inferiores</u>, parede abdominal e pelve: {{c1::lombares}}"),
    "A-aula", DUC, "troncos intestinal e lombares", 56, "lâmina 56", extra="These are the trunks that empty into the cisterna chyli.", itens=["L56", "L58"], lacuna=SEM + "nenhum card dá os troncos linfáticos"),
 *_m([("tronco-broncomediastinal", 1792571969092, "tronco broncomediastinal"), ("tronco-intestinal", 1792591018348, "tronco intestinal"), ("tronco-lombar", 1792591018349, "tronco lombar direito")],
     "R-detalhe", 56, ["L56"], "lâmina 56", DUC),
 au("au-cisterna", "<b>Cisterna do quilo</b>: dilatação na base do ducto {{c1::torácico}}, que recebe os troncos lombares e o tronco {{c1::intestinal}}.",
    "A-aula", DUC, "cisterna do quilo", 58, "lâmina 58, roteiro teórico e Moore", extra="It lies in the abdomen, at about the level of L2.", itens=["L58", "MO1"], lacuna="o AnKing cita o ducto torácico nos quilomícrons; falta a cisterna do quilo"),
 kh("kh-cisterna-quilo", 1792540111402, "A-aula", DUC, "cisterna do quilo", 58, "lâmina 58", itens=["L58"]),
 au("au-ducto-toracico", "<b>Ducto torácico</b>: é o maior vaso linfático e desemboca no ângulo venoso {{c1::esquerdo}}, entre as veias subclávia e {{c1::jugular interna}}.",
    "V-pilar", DUC, "ducto torácico e ângulo venoso", 61, "lâminas 60 e 61, roteiro teórico e Moore", extra="It is 38 to 45 cm long.<br>The right lymphatic duct empties into the right venous angle." + FIG("ductos"),
    itens=["L60", "MO1"], lacuna="o AnKing diz que os quilomícrons chegam ao sangue pelo ducto torácico; falta onde ele desemboca"),
 K(1486945301523, "A-step", DUC, "ducto linfático direito: lado direito acima do diafragma", 60, "AnKing: o território do ducto linfático direito (gabarito dos exercícios e lâmina 60), achado pela busca por significado", itens=["EX1", "L60"]),
 *_m([("ducto-toracico", 1792540111403, "ducto torácico"), ("ducto-linfatico-direito", 1792540111408, "ducto linfático direito")], "A-aula", 60, ["L60", "L61"], "lâminas 60 e 61", DUC),
 # ---------- I. Órgãos linfoides (62–64)
 au("au-primarios", "<b>Órgãos linfoides primários</b>: a medula óssea {{c1::vermelha}}, onde nascem os linfócitos, e o {{c1::timo}}, onde parte deles amadurece.",
    "V-pilar", ORL, "órgãos linfoides primários", 62, "lâmina 62 e roteiro teórico", extra="B cells are made in the marrow and T cells mature in the thymus.<br>The thymus is a bilobed organ in the mediastinum, not in the abdomen.", itens=["L62", "PV2"],
    lacuna="o AnKing trata da seleção de linfócitos; falta a lista dos órgãos primários"),
 au("au-secundarios", "<b>Órgãos linfoides secundários</b>: é neles que ocorre a {{c1::resposta imune}}, e o maior deles é o {{c1::baço}}.",
    "A-aula", ORL, "órgãos linfoides secundários", 63, "lâmina 63 e roteiro teórico", extra="Lymph nodes (about 600) filter lymph; the spleen removes antigens and old blood cells from blood.", itens=["L63"],
    lacuna="o MCAT diz que linfonodos e baço removem bactérias; falta o conceito de órgão secundário"),
 K(1486945128758, "A-step", ORL, "timo: órgão linfoide primário da maturação dos linfócitos T", 62, "AnKing: o timo (lâmina 62), achado pela busca por significado", itens=["L62"]),
 K(1486945131833, "A-step", ORL, "órgãos linfoides secundários: onde as células reagem ao antígeno", 63, "AnKing: o papel dos órgãos secundários (lâmina 63), achado pela busca por significado", itens=["L63"]),
 K(1486831445995, "A-step", ORL, "placas de Peyer: tecido linfoide sem cápsula", 64, "AnKing: os nódulos agregados do íleo (lâmina 64), achado pela busca por significado", itens=["L64"]),
 au("au-nodulo-linfonodo", "<b>Nódulo linfático</b> não é sinônimo de linfonodo: é tecido linfoide sem cápsula nas {{c1::mucosas}} (MALT), agregado no íleo e no {{c1::apêndice}}.",
    "A-aula", ORL, "nódulo linfático × linfonodo", 64, "lâmina 64 e P4 (verdadeiro ou falso)", extra="The pharyngeal lymphatic ring has the pharyngeal, palatine, tubal and lingual tonsils.", itens=["L64", "PV2"],
    lacuna="o AnKing dá as placas de Peyer; falta a diferença entre nódulo e linfonodo, que caiu em prova"),
 *_m([("timo", 1792540111363, "timo"), ("baco", 1792540111409, "baço")], "A-aula", 62, ["L62", "L63"], "lâminas 62 e 63", ORL),
 *_m([("linfonodos-cervicais", 1792540111401, "linfonodos cervicais"), ("linfonodos-axilares", 1792540111399, "linfonodos axilares"),
      ("linfonodos-cubitais", 1792540111404, "linfonodos cubitais (epitrocleares)"), ("linfonodos-inguinais", 1792540111410, "linfonodos inguinais superficiais")], "A-aula", 63, ["L63"],
     "lâmina 63: as cadeias de linfonodos", ORL),
 *_m([("tonsila-palatina", 1792540111316, "tonsila palatina"), ("tonsila-faringea", 1792540111317, "tonsila faríngea"), ("placas-peyer", 1792540111407, "placas de Peyer (nódulos agregados do íleo)")],
     "A-aula", 64, ["L64"], "lâmina 64", ORL),
 # ---------- estruturas citadas nas lâminas e achadas pelo gate nebli.estruturas (F-20261116-CLAUDE-03)
 KH("aorta", 1792500994223, "A-aula", CAM, "aorta", 33, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L33"]),
 KH("arco-venoso-dorsal-do-pe", 1792540111936, "R-detalhe", VAS, "arco venoso dorsal do pé", 16, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L16"]),
 KH("circulacao-pulmonar", 1792517965098, "A-aula", POS, "circulação pulmonar", 21, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L21"]),
 KH("circulacao-sistemica", 1792517965097, "A-aula", POS, "circulação sistêmica", 21, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L21"]),
 KH("coracao", 1792603706975, "A-aula", POS, "coração", 22, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L22"]),
 KH("diafragma", 1792571968948, "A-aula", PER, "diafragma", 27, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L27"]),
 KH("endotelio", 1792603707408, "A-aula", VAS, "endotélio", 8, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L8"]),
 KH("glomerulo", 1792624062457, "R-detalhe", VAS, "glomérulo", 12, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L12"]),
 KH("lamelas-elasticas", 1792603707410, "R-detalhe", VAS, "lamelas elásticas", 10, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L10"]),
 KH("linfocito", 1792501054124, "R-detalhe", LIN, "linfócito", 46, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L46"]),
 KH("mediastino-anterior", 1792517964955, "A-aula", POS, "mediastino anterior", 23, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L23"]),
 KH("mediastino-inferior", 1792517964954, "A-aula", POS, "mediastino inferior", 23, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L23"]),
 KH("mediastino-posterior", 1792517964957, "A-aula", POS, "mediastino posterior", 23, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L23"]),
 KH("mediastino-superior", 1792517964953, "A-aula", POS, "mediastino superior", 23, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L23"]),
 KH("medula-ossea-vermelha", 1792603707388, "A-aula", ORL, "medula óssea vermelha", 62, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L62"]),
 KH("membrana-basal", 1792603707027, "R-detalhe", VAS, "membrana basal", 8, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L8"]),
 KH("mesotelio", 1792624062587, "R-detalhe", CAM, "mesotélio", 31, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L31"]),
 KH("musculo-cardiaco", 1792603707024, "A-aula", CAM, "músculo cardíaco", 31, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L31"]),
 KH("musculo-liso", 1792603707025, "A-aula", VAS, "músculo liso", 8, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L8"]),
 KH("sistema-cardiovascular", 1792517965096, "A-aula", GER, "sistema cardiovascular", 4, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L4"]),
 KH("veias-braquiocefalicas", 1792540111511, "A-aula", CAM, "veias braquiocefálicas", 33, "estrutura citada nas lâminas, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L33"]),
 au("au-sistemas", ORG("<b>Componentes dos sistemas</b>:<br><br>- sistema <u>cardiovascular</u>: vasos sanguíneos e {{c1::coração}}<br>- sistema <u>linfático</u>: vasos linfáticos e {{c1::órgãos linfoides}}"),
    "A-aula", GER, "componentes dos sistemas cardiovascular e linfático", 4, "lâmina 4 e roteiro teórico (falta apontada pelo revisor)",
    extra="The lymphatic system runs in parallel with the cardiovascular one and returns tissue fluid to the veins.", itens=["L4"], lacuna=SEM + "nenhum card dá os componentes dos dois sistemas"),
 au("au-comunicacoes-tipos", ORG("<b>Comunicações arteriovenosas</b>, além do leito capilar:<br><br>- <u>desvia</u> o sangue do leito capilar: {{c1::anastomose}} arteriovenosa<br>- <u>filtra</u> o sangue no rim: {{c1::glomérulo}}<br>- <u>liga</u> uma rede capilar venosa a outra: circulação {{c1::porta}}"),
    "A-aula", VAS, "tipos de comunicação arteriovenosa", 12, "lâmina 12 e roteiro teórico (falta apontada pelo revisor)", extra="The capillary bed itself is the commonest arteriovenous communication.", itens=["L12"],
    lacuna=SEM + "nenhum card reúne os tipos de comunicação arteriovenosa"),
 au("au-tonsilas", ORG("<b>Anel linfático da faringe</b>, além da faríngea e das palatinas:<br><br>- junto ao óstio da <u>tuba auditiva</u>: tonsila {{c1::tubária}}<br>- na raiz da <u>língua</u>: tonsila {{c1::lingual}}"),
    "R-detalhe", ORL, "tonsilas tubária e lingual", 64, "lâmina 64 (falta apontada pelo revisor)", extra="The tonsils and the lymphoid tissue between them form a ring around the entrance of the pharynx.", itens=["L64"],
    lacuna=SEM + "nenhum card dá as tonsilas do anel linfático da faringe"),
 au("au-pericardicofrenico", "<b>Pericárdio fibroso</b>: prende-se ao centro tendíneo do diafragma pelo ligamento {{c1::pericardicofrênico}}.",
    "A-aula", PER, "ligamento pericardicofrênico", 27, "lâmina 27 e roteiro prático, mesa 6 (falta apontada pelo revisor)", extra="The sternopericardial ligaments fix it to the sternum.", itens=["L27", "MO2"],
    lacuna=SEM + "nenhum card dá o ligamento pericardicofrênico"),
 au("au-pulmonar-superior", "<b>Valvas do coração</b>: vista de cima, a mais superior e anterior é a valva {{c1::pulmonar}}.",
    "R-detalhe", VAL, "valva pulmonar: a mais superior", 42, "monitoria e figura da lâmina 42 (falta apontada pelo revisor)", extra="The aortic valve lies just behind it, between the two atrioventricular valves.", itens=["M1"],
    lacuna=SEM + "nenhum card dá a posição relativa das valvas"),
]

_ASS = "alteração feita pela aula de origem da cópia NEBLI viva (outra corrida); esta corrida só associa a nota e não mexe no texto"
for _c in CARDS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS[_c["key"]] = {"Text": _ASS, "Extra": _ASS}
_OV = {1555801443821: "In the pulmonary circulation, arteries carry deoxygenated blood.", 1555802687389: "In the pulmonary circulation, veins carry oxygenated blood.",
       1555796495985: "They return blood from the lungs to the left atrium.", 1555796223998: "It has three cusps: anterior, posterior and septal.",
       1555796233474: "It has two cusps, hence bicuspid."}
for _c in CARDS:
    if _c.get("src") in _OV:
        _c["fields_override"] = {"Extra": _OV[_c["src"]]}


def _sem_destaque_na_lacuna(nid, troca=()):
    """Texto do AnKing com negrito/sublinhado tirados de dentro das lacunas (regra C1); o resto fica igual."""
    from nebli.spec_lib import _call
    t = _call("notesInfo", notes=[nid])[0]["fields"]["Text"]["value"]
    t = _re.sub(r"\{\{c(\d+)::(.*?)\}\}", lambda m: "{{c%s::%s}}" % (m.group(1), _re.sub(r"</?(b|u|i|strong|em)>", "", m.group(2))), t, flags=_re.S)
    for a, b in troca:
        assert a in t, (nid, a); t = t.replace(a, b)
    return t
_T = "negrito e sublinhado retirados de dentro das lacunas (destaque é de contexto, fora do cloze); o texto e os índices da fonte ficam"
for _c in CARDS:
    if _c["kind"] == "text":
        _c.setdefault("fields_override", {})["Text"] = _sem_destaque_na_lacuna(_c["src"])
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).setdefault("Text", _T)
        REESCRITA_MOTIVOS[_c["key"]].setdefault("Extra", "crédito de imagem retirado do fim do Extra; o resto do verso da fonte fica")

_CORF = HERE / "correcoes-revisor.json"
_COR = _json.loads(_CORF.read_text()) if _CORF.exists() else {}  # frente e verso corrigidos pelo revisor único, com as decisões do executor
for _c in CARDS:
    if _c["key"] in _COR:
        _c["text"] = _COR[_c["key"]]["text"] or _c["text"]; _c["extra"] = _COR[_c["key"]]["extra"] or _c["extra"]
# F-20261116-CLAUDE-03: cloze de estrutura localizável sem figura ganha a imagem do Kenhub da estrutura (nota de referência, marca preservada)
_KHIMG = {"au-sistemas": "khref-4783a923b981794938c8-back.jpg", "au-pulmonar-inverso": "khref-8fac37a279ac8ff36326-back.jpg", "au-arterias-tipos": "khref-75b91d5a996b100cec4e-back.jpg", "au-capilares-troca": "khref-570ba8dcac43de0abd9b-back.jpg", "au-comunicacoes-tipos": "khref-676c4ea8a8afb8e065d3-back.jpg", "au-microcirculacao": "khref-4d1ed97e7a847412ee40-back.jpg", "au-veias-tipos": "khref-5685afdb0bf9f2653121-back.jpg", "au-acompanhantes": "khref-a994371858d38e7baa06-back.jpg", "au-base-apice": "khref-8c1e64527e5e9860d48d-back.jpg", "au-pericardio": "khref-cc411cfedd008197dfa0-back.jpg", "au-tamponamento": "khref-da8919b84502c1631bf2-back.jpg", "au-camaras": "khref-54666c56bf535d0737bd-back.jpg", "au-valvas-funcao": "khref-59023cbd5a4dfdb03eb2-back.jpg", "au-cuspides": "khref-d196ec171d9fcb5d79d1-back.jpg", "au-pulmonar-superior": "khref-be034b1f3cb4b30c6e2e-back.jpg", "au-coronarias": "khref-cb6ef6ae15a12c46e446-back.jpg", "au-esqueleto": "khref-661c36db4e73131511df-back.jpg", "au-vasos-linfaticos": "khref-e7562922ddc51205b693-back.jpg", "au-troncos-b": "khref-a5d3e4ece16fc56c3ab7-back.jpg", "au-cisterna": "khref-dfec2219b23522d5807e-back.jpg", "au-ducto-toracico": "khref-21ac43c1c0ff2806c210-back.jpg", "au-primarios": "khref-8b2bbcccbbe81e993635-back.jpg", "au-secundarios": "khref-e34230208fbfd002b84f-back.jpg", "au-nodulo-linfonodo": "khref-8062057466559679dec8-back.jpg", "au-pericardicofrenico": "khref-5fa33ee2e5a391c52949-back.jpg"}
for _c in CARDS:
    if _c["key"] in _KHIMG and "<img" not in (_c.get("extra") or ""):
        _c["extra"] = (_c.get("extra") or "") + IMG(_KHIMG[_c["key"]])
finalizar(CARDS, HERE, BUSCA)
for _c in CARDS:
    if _c["kind"] == "autoral" and not _c.get("busca"):
        _c["busca"] = BUSCA + _c["lacuna"]

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"au-sistole": "ganho: aqui a valva semilunar é a resposta para a fase do ciclo em que se abre (questão da P4); no card de função ela responde pelo refluxo que impede"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "khref-5fa33ee2e5a391c52949-back.jpg": "figura do Kenhub (nota de referência, marca preservada): diafragma em destaque",
 "khref-8b2bbcccbbe81e993635-back.jpg": "figura do Kenhub (nota de referência, marca preservada): medula óssea vermelha em destaque",
 "khref-4783a923b981794938c8-back.jpg": "figura do Kenhub (nota de referência, marca preservada): sistema cardiovascular em destaque",
 "khref-2c2593d11b185628346e-back.jpg": "figura do Kenhub (nota de referência, marca preservada): circulação sistêmica em destaque",
 "khref-8fac37a279ac8ff36326-back.jpg": "figura do Kenhub (nota de referência, marca preservada): circulação pulmonar em destaque",
 "khref-5685afdb0bf9f2653121-back.jpg": "figura do Kenhub (nota de referência, marca preservada): vênula em destaque",
 "khref-75b91d5a996b100cec4e-back.jpg": "figura do Kenhub (nota de referência, marca preservada): artéria elástica em destaque",
 "khref-570ba8dcac43de0abd9b-back.jpg": "figura do Kenhub (nota de referência, marca preservada): capilar em destaque",
 "khref-312443cbccef9bd1184b-back.jpg": "figura do Kenhub (nota de referência, marca preservada): veia porta hepática em destaque",
 "khref-676c4ea8a8afb8e065d3-back.jpg": "figura do Kenhub (nota de referência, marca preservada): glomérulo em destaque",
 "khref-4d1ed97e7a847412ee40-back.jpg": "figura do Kenhub (nota de referência, marca preservada): arteríola em destaque",
 "khref-fc15fe5efd07c6dd8049-back.jpg": "figura do Kenhub (nota de referência, marca preservada): válvula da veia em destaque",
 "khref-a994371858d38e7baa06-back.jpg": "figura do Kenhub (nota de referência, marca preservada): veias braquiais em destaque",
 "khref-8c1e64527e5e9860d48d-back.jpg": "figura do Kenhub (nota de referência, marca preservada): ápice do coração em destaque",
 "khref-cc411cfedd008197dfa0-back.jpg": "figura do Kenhub (nota de referência, marca preservada): pericárdio em destaque",
 "khref-da8919b84502c1631bf2-back.jpg": "figura do Kenhub (nota de referência, marca preservada): cavidade pericárdica em destaque",
 "khref-54666c56bf535d0737bd-back.jpg": "figura do Kenhub (nota de referência, marca preservada): átrio direito em destaque",
 "khref-59023cbd5a4dfdb03eb2-back.jpg": "figura do Kenhub (nota de referência, marca preservada): valva aórtica em destaque",
 "khref-d196ec171d9fcb5d79d1-back.jpg": "figura do Kenhub (nota de referência, marca preservada): valva tricúspide em destaque",
 "khref-be034b1f3cb4b30c6e2e-back.jpg": "figura do Kenhub (nota de referência, marca preservada): valva pulmonar em destaque",
 "khref-cb6ef6ae15a12c46e446-back.jpg": "figura do Kenhub (nota de referência, marca preservada): artéria coronária esquerda em destaque",
 "khref-661c36db4e73131511df-back.jpg": "figura do Kenhub (nota de referência, marca preservada): anel fibroso da valva tricúspide em destaque",
 "khref-e7562922ddc51205b693-back.jpg": "figura do Kenhub (nota de referência, marca preservada): vaso linfático em destaque",
 "khref-a5d3e4ece16fc56c3ab7-back.jpg": "figura do Kenhub (nota de referência, marca preservada): tronco intestinal em destaque",
 "khref-dfec2219b23522d5807e-back.jpg": "figura do Kenhub (nota de referência, marca preservada): cisterna do quilo em destaque",
 "khref-21ac43c1c0ff2806c210-back.jpg": "figura do Kenhub (nota de referência, marca preservada): ducto torácico em destaque",
 "khref-36cec2b2103a73ca08f7-back.jpg": "figura do Kenhub (nota de referência, marca preservada): timo em destaque",
 "khref-e34230208fbfd002b84f-back.jpg": "figura do Kenhub (nota de referência, marca preservada): baço em destaque",
 "khref-8062057466559679dec8-back.jpg": "figura do Kenhub (nota de referência, marca preservada): placas de Peyer em destaque",
 "khref-65faf389ae4e08f955f2-back.jpg": "figura do Kenhub (nota de referência, marca preservada): tonsila palatina em destaque",
 "nebli-uc02-an05-tunicas.png": "lâmina 8: artéria, veia e capilar em corte, com as túnicas íntima, média e adventícia e as válvulas",
 "nebli-uc02-an05-microcirculacao.png": "lâmina 14: leito capilar com os esfíncteres pré-capilares relaxados e contraídos",
 "nebli-uc02-an05-bomba-muscular.png": "lâmina 17: veias da perna entre músculos relaxados e contraídos, com as válvulas abertas e fechadas",
 "nebli-uc02-an05-perfurantes.png": "lâmina 18: veias superficial, perfurante e profunda atravessando a fáscia",
 "nebli-uc02-an05-mediastino.png": "lâmina 23: tórax em vista lateral com o mediastino superior e o inferior (anterior, médio e posterior)",
 "nebli-uc02-an05-faces.png": "lâmina 25: coração no tórax com as faces esternocostal, diafragmática e pulmonares e as câmaras de cada uma",
 "nebli-uc02-an05-faces-pulmonares.png": "lâmina 25: só o coração com as faces pulmonares direita e esquerda e as câmaras de cada uma",
 "nebli-uc02-an05-pericardio-seroso.png": "lâmina 30: corte com pericárdio fibroso, seroso parietal, cavidade pericárdica e seroso visceral (epicárdio)",
 "nebli-uc02-an05-camadas.png": "lâmina 32: bloco da parede do coração com pericárdio parietal, epicárdio, miocárdio e endocárdio",
 "nebli-uc02-an05-externa.png": "lâmina 33: coração em vista anterior e posterior com câmaras, grandes vasos e sulcos em siglas",
 "nebli-uc02-an05-ventriculo.png": "lâmina 36: ventrículo aberto com trabéculas cárneas, músculos papilares e cordas tendíneas numerados",
 "nebli-uc02-an05-valva-mecanismo.png": "lâmina 38: valva atrioventricular aberta e fechada, com os papilares relaxados e contraídos",
 "nebli-uc02-an05-valvas-superior.png": "lâmina 42: as quatro valvas vistas de cima na sístole ventricular e na diástole",
 "nebli-uc02-an05-esqueleto.png": "lâmina 44: esqueleto fibroso em vista superior com os anéis das quatro valvas",
 "nebli-uc02-an05-circulacao-linfatica.png": "lâmina 48: esquema do capilar sanguíneo à rede venosa, com as oito etapas da circulação linfática",
 "nebli-uc02-an05-troncos.png": "lâmina 56: corpo com os troncos jugular, subclávio, lombar e intestinal, o ducto torácico e a cisterna do quilo",
 "nebli-uc02-an05-capilares.png": "lâmina 11: capilares contínuo, fenestrado e sinusoide em corte, com a membrana basal e os poros",
 "nebli-uc02-an05-pectineos.png": "lâmina 35: átrio direito aberto com os músculos pectíneos e as aurículas",
}
REVISAO = {}
ESCOPO = {"objetivo": "A anatomia geral do sistema circulatório: os vasos sanguíneos e o retorno venoso, o coração (posição, faces, pericárdio, parede, câmaras, valvas) e o sistema linfático (capilares, vasos, troncos, ductos e órgãos linfoides).",
          "centrais": [("artéria × veia e túnicas", "au-pulmonar-inverso", "au-tunicas", "au-arterias-tipos"),
                       ("microcirculação e retorno venoso", "au-vasomotricidade", "au-bomba-muscular"),
                       ("posição e faces do coração", "au-lados", "au-localizacao", "au-faces-a", "au-faces-b"),
                       ("pericárdio e parede", "au-pericardio-seroso", "au-camadas"),
                       ("câmaras e coronárias", "kh-atrio-direito", "kh-atrio-esquerdo", "kh-ventriculo-direito", "kh-ventriculo-esquerdo", "kh-septo-interventricular", "kh-septo-interatrial", "au-ventriculo", "au-coronarias"),
                       ("valvas", "au-valvas-funcao", "kh-valva-tricuspide", "kh-valva-mitral", "kh-valva-aortica", "kh-valva-pulmonar", "au-sistole"),
                       ("sistema linfático", "au-circulacao-linfatica", "au-ducto-toracico", "au-primarios")],
          "exemplos": ["tamponamento cardíaco como consequência do pericárdio fibroso inelástico"],
          "outras_aulas": ["grandes vasos e drenagem por região: Anatomia 06", "histologia dos vasos e do coração: Histologia", "ciclo cardíaco, pressão e resistência: Fisiologia", "imunologia dos órgãos linfoides: Imunologia"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
