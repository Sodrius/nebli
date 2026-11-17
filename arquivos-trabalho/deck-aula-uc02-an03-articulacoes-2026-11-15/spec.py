# Especificação — Generalidades das articulações (UC02 P2, Anatomia; Profa. Katiúcia Paiva; 51 lâminas + material de movimentos).
# Linha de Davi para anatomia da UC02 (F-20261115-CLAUDE-04 e -06): IO do Kenhub de toda estrutura da aula › AnKing ligado › cloze do slide;
# Kenhub em IO sempre antes de IO ou cloze do slide; figura com um destaque para identificar, várias setas para relação; sem figura repetida.
# Organizador com no máximo 3 lacunas por card (MODELOS-AUTORAL C4, 16/11). Ordem = lâminas. Frente em português, verso em inglês.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, acervo, ORG, finalizar, _call

PIPELINE_VERSAO = 20
_KT = "destaque acrescentado (negrito no contexto e sublinhado no termo que discrimina); o texto do Kenhub fica"
_KE = "verso em inglês com o que a aula acrescenta sobre a estrutura"
REESCRITA_MOTIVOS = {
 "kh-txt-cartilagem": {"Text": _KT, "Extra": _KE}, "kh-txt-liquido": {"Text": _KT, "Extra": _KE}, "kh-txt-membrana": {"Text": _KT, "Extra": _KE},
 "kh-txt-bursa": {"Text": "destaque acrescentado e 'periarticular' trocado por 'em volta da articulação', mais simples; o resto do Kenhub fica", "Extra": _KE},
 "kh-txt-extensao": {"Text": _KT, "Extra": "verso em inglês com o movimento oposto"},
}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-an03-20261116a"
SHORT = "u2an03"
LESSON = "2026-uc02-anatomia-03-articulacoes"
DECK = "NEBLI::UC02::P2::Anatomia::10 Generalidades das articulações"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (com Parte E e C4 de 16/11) + GUIA-4 + pipeline v20, 16/11/2026 (F-20261115-CLAUDE-04 e -06, F-20261116-CLAUDE-01 e -02)"
_FIGS = ["fibrosas", "escamosa", "esquindilese", "fontanelas", "sindesmose", "gonfose", "sincondrose", "sinfise", "vertebra", "avascular", "tipos-icones",
         "sinovial-partes", "cart-avascular", "ligamentos", "discos", "meniscos", "labio", "trocoidea", "radioulnar", "polegar", "esferoidea"]
MEDIA = {f"nebli-uc02-an03-{n}.png": f"img/nebli-uc02-an03-{n}.png" for n in _FIGS}
BUSCA = ("Três caminhos (16/11): Kenhub da Referência Externa pelas unidades do tema (tipos de articulações sinoviais, principais articulações, "
         "movimentos do corpo) e por nome de cada estrutura (busca/kenhub-inventario.txt); palavra-chave em AnKing e Referências Externas "
         "(busca/anking.txt: synovial joint, joint capsule, fibrous joint, symphysis, suture, meniscus, cruciate ligament, labrum, bursa, hinge joint, "
         "abduction, supination, rotation, Hilton, articular cartilage, intervertebral disc); significado em todos os acervos (busca/semantica.jsonl). ")
L = LESSON
K = lambda nid, cod, bloco, alvo, slide, motivo, **kw: acervo(nid, cod, bloco, alvo, slide, motivo, lesson=L, run_id=RUN_ID, **kw)
MOV, CLA, FIB, CAR, VAS, SIN, TIP = ("A-movimentos", "B-classificacao", "C-fibrosas", "D-cartilagineas", "E-vasos-e-nervos", "F-sinovial-e-acessorios",
                                     "G-tipos-de-sinoviais")
_CORN = {"V": "verde", "A": "azul", "R": "rosa"}
def KH(key, nid, cod, bloco, alvo, slide, motivo, itens):
    """IO do Kenhub; se a nota já tem cópia NEBLI viva em outra aula, entra por associação, sem duplicar."""
    vivas = _call("findNotes", query=f'"tag:NEBLI::source::nid-{nid}" -"tag:NEBLI::retirado::*" -"tag:NEBLI::run::{RUN_ID}"')
    if vivas:
        return sh(vivas[0], _CORN[cod[0]], bloco, alvo, slide, motivo + "; a nota já é de outra aula e entra aqui por associação", itens=list(itens))
    return kh("kh-" + key, nid, cod, bloco, alvo, slide, motivo, itens=list(itens))
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: IMG(f"nebli-uc02-an03-{n}.png")
SEM = "busquei em AnKing, MCAT, AnatoKing, Dope, BlueLink e Kenhub (busca/anking.txt e semantica.jsonl); "
CLI = SEM + "o AnKing só tem a clínica (artrites, lesões de menisco e de ligamento, bursite); "


def _mov(pares, cod, itens, motivo):
    return [kh("kh-mv-" + k, nid, cod, MOV, alvo, 2, motivo, itens=list(itens)) for k, nid, alvo in pares]


def _art(pares, cod, slide, itens, motivo, bloco=TIP):
    return [kh("kh-" + k, nid, cod, bloco, alvo, slide, motivo, itens=list(itens)) for k, nid, alvo in pares]


EXCLUIDOS = [
 (1496078911270, "AnKing ligamentos cruzados (origem e inserção) e 1496079030878: anatomia regional do joelho, de outra aula; aqui o cruzado entra só como exemplo de ligamento intracapsular, pelo IO do Kenhub"),
 (1496079737499, "AnKing teste de McMurray, tríade infeliz e demais cards de menisco: lesão e exame físico, clínica fora da aula"),
 (1496182886253, "AnKing bursite pré-patelar e demais cards de bursa: clínica; a aula só define bursa e bursite, que ficam no cloze do Kenhub"),
 (1488247856555, "AnKing osteoartrite, artrite reumatoide, gota e artrite séptica (líquido sinovial, pannus, eburnação): patologia, fora da aula"),
 (1483844868850, "AnKing notocorda e núcleo pulposo, hérnias de disco por nível: embriologia e clínica da coluna, fora da aula"),
 (1559532113559, "MCAT 'movable joints are strengthened by ligaments and contain a synovial capsule': a lacuna 'synovial capsule' mistura cápsula e membrana sinovial, que a aula separa; o conteúdo entra pelos cards da cápsula"),
 (1559532147455, "MCAT 'synovial fluid lubricates the joints': as três lacunas saem pelo contexto e o card repete o do AnKing (a sinóvia secreta o líquido) e o cloze do Kenhub (revisor único, 16/11)"),
 (1544202436089, "AnKing 'ligament: sprain; muscle or tendon: strain': define entorse, mas é marcado Only_Step_2 e o gate de seleção barra; fica o cloze da lâmina 51"),
 (1559531463321, "MCAT 'cartilage is a connective tissue that connects bones': definição genérica de cartilagem, de outra aula (Histologia)"),
 (1792517965065, "Kenhub protração, retração e rotações superior e inferior da escápula (1792517965066 a 068): o material de movimentos da aula só traz elevação e depressão da escápula"),
 (1792603707121, "Kenhub lâmina (placa) epifisial: já é card da aula 02 (Generalidades dos ossos); aqui a sincondrose da lâmina epifisial fica no organizador de exemplos"),
 (1792540112066, "Kenhub bursas do joelho e do cotovelo (pré-patelar, infrapatelares, suprapatelar, olecraniana): anatomia regional; a bursa de exemplo da lâmina 41 é a subacromial"),
 (1792517965049, "Kenhub coxim adiposo da unidade de articulações sinoviais: a aula não trata de coxins adiposos"),
]
FORA_DO_RECORTE = []
ESTRUTURAS_FORA = {
 "Capilar": "citado só na nutrição da membrana sinovial; o capilar é card da Anatomia 05",
 "Cápsula": "palavra dentro de 'cápsula articular', que tem card",
 "Central": "palavra comum no texto (direção ou adjetivo), não a estrutura do Kenhub",
 "Radial": "palavra comum no texto (direção ou adjetivo), não a estrutura do Kenhub",
 "Ulnar": "palavra comum no texto (direção ou adjetivo), não a estrutura do Kenhub",
 "Coluna vertebral": "osso citado só como peça de uma articulação de exemplo; é card da Anatomia 02",
 "Costelas": "osso citado só como peça de uma articulação de exemplo; é card da Anatomia 02",
 "Crânio": "osso citado só como peça de uma articulação de exemplo; é card da Anatomia 02",
 "Escápula": "osso citado só como peça de uma articulação de exemplo; é card da Anatomia 02",
 "Fíbula": "osso citado só como peça de uma articulação de exemplo; é card da Anatomia 02",
 "Mandíbula": "osso citado só como peça de uma articulação de exemplo; é card da Anatomia 02",
 "Ossos do carpo": "osso citado só como peça de uma articulação de exemplo; é card da Anatomia 02",
 "Rádio": "osso citado só como peça de uma articulação de exemplo; é card da Anatomia 02",
 "Tálus": "osso citado só como peça de uma articulação de exemplo; é card da Anatomia 02",
 "Tíbia": "osso citado só como peça de uma articulação de exemplo; é card da Anatomia 02",
 "Úmero": "osso citado só como peça de uma articulação de exemplo; é card da Anatomia 02",
 "Vértebras cervicais": "osso citado só como peça de uma articulação de exemplo; é card da Anatomia 02",
 "Vértebras torácicas": "osso citado só como peça de uma articulação de exemplo; é card da Anatomia 02",
 "Hálux": "dedo citado só num exemplo de articulação; é de outra aula",
 "Polegar": "dedo citado no movimento de oposição e na articulação selar, que têm card; o polegar em si é de outra aula",
 "Medula": "palavra dentro de 'medula óssea', citada de passagem",
 "Medula óssea": "citada de passagem na nutrição do osso; é card da Anatomia 02",
 "Membro inferior": "região citada só para situar um movimento; é termo da Anatomia 01",
 "Membro superior": "região citada só para situar um movimento; é termo da Anatomia 01",
 "Palma da mão": "região citada só para situar um movimento; é termo da Anatomia 01",
 "Plano mediano": "região citada só para situar um movimento; é termo da Anatomia 01",
 "Plano sagital": "plano dos movimentos de flexão e extensão; o plano é card da Anatomia 01 e aqui entra no card dos planos de cada movimento",
 "Ossificação endocondral": "citada no roteiro prático ao falar da sincondrose; a ossificação é card da Anatomia 02",
 "Ossificação intramembranosa": "aparece no gabarito da prova em item de ossos; é da Anatomia 02",
 "Tecido conjuntivo": "tecido citado só na composição da cápsula e dos ligamentos; é assunto da Histologia",
 "Tecido conjuntivo denso": "tecido citado só na composição da cápsula e dos ligamentos; é assunto da Histologia"
}

CARDS = [
 # ---------- A. Movimentos (objetivo da lâmina 2; material de movimentos)
 au("au-mv-planos", ORG("<b>Movimentos</b>, plano em que cada par ocorre:<br><br>- <u>flexão</u> e extensão: {{c1::sagital}}<br>- <u>abdução</u> e adução: {{c1::frontal}}<br>- <u>rotação</u>: {{c1::transverso}}"),
    "V-pilar", MOV, "plano de cada par de movimentos", 2, "material de movimentos: cada movimento ocorre num plano",
    extra="Each movement happens in a plane, around the axis perpendicular to that plane.", itens=["MV1", "PV2"],
    lacuna=SEM + "nenhum card liga os pares de movimento aos planos"),
 au("au-mv-eixos", ORG("<b>Movimentos</b>, par que ocorre em torno de cada eixo:<br><br>- eixo <u>látero-lateral</u>: {{c1::flexão}} e extensão<br>- eixo <u>ântero-posterior</u>: {{c1::abdução}} e adução<br>- eixo <u>longitudinal</u>: {{c1::rotação}}"),
    "V-pilar", MOV, "eixo de cada par de movimentos", 2, "material de movimentos e P3: eixo longitudinal e plano transverso dão a rotação",
    extra="The exam gives the axis and the plane and asks for the movement.", itens=["MV1", "PV2"],
    lacuna=SEM + "nenhum card liga os pares de movimento aos eixos"),
 au("au-flexao", "<b>Flexão</b> {{c1::diminui}} o <u>ângulo</u> entre dois segmentos do corpo, e a extensão o {{c1::aumenta}}.",
    "A-aula", MOV, "flexão diminui o ângulo", 2, "material de movimentos: definição de flexão e extensão",
    extra="At the ankle the pair is called dorsiflexion and plantar flexion.", itens=["MV2"], lacuna=SEM + "nenhum card define flexão e extensão pelo ângulo"),
 au("au-abducao", "<b>Abdução</b> {{c1::afasta}} o segmento da <u>linha mediana</u>, e a adução o {{c1::aproxima}}.",
    "A-aula", MOV, "abdução afasta da linha mediana", 2, "material de movimentos: definição de abdução e adução",
    extra="In the hand and foot the reference is the middle finger or the second toe.", itens=["MV3"], lacuna=SEM + "nenhum card define abdução e adução"),
 au("au-pe", "No <b>pé</b>, a planta se volta para <u>fora</u> na {{c1::eversão}} e para <u>dentro</u> na {{c1::inversão}}.",
    "A-aula", MOV, "eversão e inversão", 2, "material de movimentos: movimentos próprios do pé",
    extra="They correspond to abduction and adduction of the foot.", itens=["MV3"], lacuna=SEM + "o AnKing cita inversão só em lesões do tornozelo"),
 au("au-rotacao", "Na <b>rotação</b> {{c1::lateral}} (externa), a face <u>anterior</u> do membro se volta para fora, e na rotação {{c1::medial}} (interna), para dentro.",
    "A-aula", MOV, "rotação lateral e medial", 2, "material de movimentos: sentido de cada rotação",
    extra="Rotation happens around the longitudinal axis, in the transverse plane.", itens=["MV5", "PV2"], lacuna=SEM + "o AnKing cita rotação só em luxações e lesões"),
 au("au-supinacao", "No <b>antebraço</b>, a {{c1::supinação}} deixa a palma voltada para a <u>frente</u>, e a {{c1::pronação}} a deixa voltada para trás.",
    "V-pilar", MOV, "supinação e pronação", 2, "material de movimentos e lâmina 45",
    extra="In the anatomical position the forearm is supinated.<br>The radius rotates over the ulna.", itens=["MV5", "L45"],
    lacuna=SEM + "o AnKing cita pronação e supinação só em lesões de nervo"),
 au("au-circunducao", "<b>Circundução</b>: movimento circular que descreve um {{c1::cone}} e combina flexão, abdução, extensão e {{c1::adução}}.",
    "A-aula", MOV, "circundução", 2, "material de movimentos e Moore",
    extra="It is possible in biaxial joints and in ball-and-socket joints.", itens=["MV6", "MO3"], lacuna=SEM + "nenhum card define circundução"),
 au("au-oposicao", "No <b>polegar</b>, o movimento que aproxima a sua polpa da polpa dos <u>outros dedos</u> é a {{c1::oposição}}.",
    "A-aula", MOV, "oposição do polegar", 2, "material de movimentos: movimento próprio do polegar",
    extra="The return movement is called reposition.", itens=["MV8"], lacuna=SEM + "o AnKing cita oposição só em lesão do nervo mediano"),
 au("au-pelve", "Na <b>pelve</b>, a inclinação para a <u>frente</u> é a {{c1::anteversão}}, e a inclinação para trás é a {{c1::retroversão}}.",
    "R-detalhe", MOV, "anteversão e retroversão da pelve", 2, "material de movimentos: movimentos próprios da pelve",
    extra="Scapula and mandible also have their own movement names, such as elevation and depression.", itens=["MV7"],
    lacuna=SEM + "nenhum card dá os movimentos da pelve"),
 kh("kh-txt-extensao", 1792518705489, "A-aula", MOV, "extensão da perna", 2, "cloze do Kenhub: extensão no joelho", itens=["MV2"],
    fields_override={"Text": "Retificar o <b>joelho</b> corresponde à {{c1::extensão}} da <u>perna</u>.", "Extra": "Bending the knee is flexion of the leg."}),
 *_mov([("flexao-braco", 1792517965070, "flexão do braço"), ("extensao-braco", 1792517965069, "extensão do braço"), ("abducao-braco", 1792517965071, "abdução do braço"),
        ("aducao-braco", 1792517965072, "adução do braço"), ("rot-lateral-braco", 1792517965073, "rotação lateral do braço"),
        ("rot-medial-braco", 1792517965074, "rotação medial do braço"), ("circunducao-braco", 1792517965075, "circundução do braço")],
       "V-pilar", ["MV1", "MV2", "MV3", "MV5", "MV6"], "material de movimentos: os movimentos básicos, mostrados no ombro"),
 *_mov([("flexao-antebraco", 1792517965076, "flexão do antebraço"), ("extensao-antebraco", 1792517965077, "extensão do antebraço"),
        ("flexao-perna", 1792517965091, "flexão da perna")], "A-aula", ["MV2"], "material de movimentos: flexão e extensão em gínglimos"),
 *_mov([("supinacao", 1792517965078, "supinação do antebraço"), ("pronacao", 1792517965079, "pronação do antebraço")], "A-aula", ["MV5", "L45"],
       "material de movimentos e lâmina 45"),
 *_mov([("flexao-mao", 1792517965080, "flexão da mão"), ("extensao-punho", 1792517965081, "extensão do punho"), ("flexao-radial", 1792517965082, "flexão radial (abdução) da mão"),
        ("flexao-ulnar", 1792517965083, "flexão ulnar (adução) da mão")], "A-aula", ["MV2", "MV3", "L46"], "lâminas 46 e 47: os quatro movimentos do punho"),
 *_mov([("dorsiflexao", 1792517965093, "dorsiflexão do pé"), ("flexao-plantar", 1792517965092, "flexão plantar do pé")], "A-aula", ["MV2", "L43"],
       "material de movimentos e lâmina 43: flexão e extensão no tornozelo"),
 *_mov([("eversao", 1792517965094, "eversão do pé"), ("inversao", 1792517965095, "inversão do pé")], "A-aula", ["MV3"], "material de movimentos: movimentos do pé"),
 *_mov([("flexao-lateral-coluna", 1792517965060, "flexão (inclinação) lateral da coluna"), ("flexao-coluna", 1792517965062, "flexão da coluna"),
        ("extensao-coluna", 1792517965059, "extensão da coluna"), ("rotacao-coluna", 1792517965061, "rotação da coluna")], "A-aula", ["MV4", "MV2", "MV5"],
       "material de movimentos: movimentos do tronco"),
 *_mov([("flexao-lateral-pescoco", 1792517965058, "flexão lateral do pescoço"), ("flexao-pescoco", 1792517965056, "flexão do pescoço"),
        ("extensao-pescoco", 1792517965055, "extensão do pescoço"), ("rotacao-cabeca", 1792517965057, "rotação da cabeça")], "R-detalhe", ["MV4", "MV2", "MV5"],
       "material de movimentos: os mesmos movimentos na cabeça e no pescoço"),
 *_mov([("elevacao-escapula", 1792517965063, "elevação da escápula"), ("depressao-escapula", 1792517965064, "depressão da escápula"),
        ("elevacao-mandibula", 1792517965051, "elevação da mandíbula"), ("depressao-mandibula", 1792517965052, "abaixamento da mandíbula"),
        ("protrusao-mandibula", 1792517965053, "protrusão da mandíbula"), ("retrusao-mandibula", 1792517965054, "retrusão da mandíbula")], "A-aula", ["MV7"],
       "material de movimentos: movimentos próprios da escápula e da mandíbula"),
 *_mov([("flexao-coxa", 1792517965084, "flexão da coxa"), ("extensao-coxa", 1792517965085, "extensão da coxa"), ("abducao-coxa", 1792517965086, "abdução da coxa"),
        ("aducao-coxa", 1792517965087, "adução da coxa"), ("rot-lateral-coxa", 1792517965088, "rotação lateral da coxa"),
        ("rot-medial-coxa", 1792517965089, "rotação medial da coxa"), ("circunducao-coxa", 1792517965090, "circundução da coxa")], "R-detalhe",
       ["MV2", "MV3", "MV5", "MV6", "L50"], "lâmina 50: os movimentos da esferóidea do quadril"),
 # ---------- B. Classificação (lâminas 3–8)
 # ---------- estruturas citadas nas fontes e achadas pelo gate nebli.estruturas (F-20261116-CLAUDE-03)
 KH("articulacoes-esternocostais", 1792571968840, "A-aula", TIP, "articulações esternocostais", 21, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L21"]),
 KH("articulacoes-intercarpais", 1792540111491, "A-aula", TIP, "articulações intercarpais", 42, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L42"]),
 KH("articulacoes-tarsometatarsais", 1792540111883, "A-aula", TIP, "articulações tarsometatarsais", 0, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["MC1"]),
 KH("cartilagem-hialina", 1792603707021, "A-aula", CAR, "cartilagem hialina", 6, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L6"]),
 KH("fibrocartilagem", 1792603707120, "A-aula", CAR, "fibrocartilagem", 6, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L6"]),
 KH("periosteo", 1792603707102, "R-detalhe", SIN, "periósteo", 26, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L26"]),
 au("au-artrologia", "<b>Articulações</b>: o seu estudo é a {{c1::artrologia}}, e o estudo do <u>movimento</u> é a {{c1::cinesiologia}}.",
    "R-detalhe", CLA, "artrologia e cinesiologia", 3, "lâmina 3: os dois termos",
    extra="Arthro- means joint and kinesio- means movement.", itens=["L3"], lacuna=SEM + "nenhum card dá os dois termos"),
 au("au-mobilidade", "Entre dois <b>ossos</b> há sempre tecido {{c1::conjuntivo}}, e quanto maior a <u>mobilidade</u> da articulação, menor a sua {{c1::estabilidade}}.",
    "A-aula", CLA, "mobilidade × estabilidade", 4, "lâmina 4: os ossos nunca se tocam e a troca entre mobilidade e estabilidade",
    extra="The tissue between the bones is a solid mass or a lubricated cavity.", itens=["L4"], lacuna=CLI + "nenhum card dá essa regra geral"),
 au("au-360", "No <b>esqueleto</b>, os 206 ossos se unem por cerca de {{c1::360}} <u>articulações</u>.",
    "R-detalhe", CLA, "360 articulações", 5, "lâmina 5: o número", extra="More joints than bones, because one bone meets several others.", itens=["L5"],
    lacuna=SEM + "nenhum card dá o número de articulações"),
 au("au-estrutural", "Pela <b>estrutura</b>, a articulação pode ser {{c1::fibrosa}} (massa de tecido <u>denso não modelado</u>), cartilagínea ou {{c1::sinovial}} (<u>cavidade</u> envolta por cápsula).",
    "V-pilar", CLA, "classificação estrutural", 6, "lâmina 6: a classificação pela estrutura",
    extra="Cartilaginous joints are joined by hyaline cartilage or fibrocartilage, with little or no movement.", itens=["L6"],
    lacuna=CLI + "nenhum card dá a classificação estrutural"),
 au("au-funcional", ORG("<b>Articulações</b>, classificação pelo movimento:<br><br>- <u>imóvel</u>: {{c1::sinartrose}}<br>- <u>ligeiramente</u> móvel: {{c1::anfiartrose}}<br>- movimento <u>livre</u>: {{c1::diartrose}}"),
    "V-pilar", CLA, "classificação funcional", 7, "lâmina 7: a classificação pelo movimento",
    extra="Syn- means together, amphi- on both sides and dia- through.<br>A suture is a synarthrosis, a symphysis an amphiarthrosis and a synovial joint a diarthrosis.",
    itens=["L7"], lacuna=CLI + "nenhum card dá a classificação funcional"),
 au("au-mapa-fibrosas", ORG("<b>Articulações fibrosas</b>, tipos:<br><br>- entre ossos do <u>crânio</u>: {{c1::sutura}}<br>- fibras em <u>feixes</u>, como um ligamento: {{c1::sindesmose}}<br>- <u>dente</u> no alvéolo: {{c1::gonfose}}"),
    "V-pilar", CLA, "tipos de articulação fibrosa", 8, "lâmina 8 e q-0205: os tipos de fibrosa",
    extra="The interosseous membrane is a syndesmosis whose fibers form a sheet." + FIG("fibrosas"), itens=["L8", "Q0205", "L18"],
    lacuna=CLI + "nenhum card reúne os tipos de articulação fibrosa"),
 au("au-mapa-cartilagineas", "<b>Articulações cartilagíneas</b>: a primária, de cartilagem <u>hialina</u>, é a {{c1::sincondrose}}, e a secundária, com disco de <u>fibrocartilagem</u>, é a {{c1::sínfise}}.",
    "V-pilar", CLA, "sincondrose × sínfise", 8, "lâminas 8, 21 e 23: os dois tipos de cartilagínea",
    extra="Synchondroses are immovable and ossify with age.<br>Symphyses are strong, slightly movable and lie in the midline.", itens=["L8", "L21", "L23"],
    lacuna=CLI + "nenhum card opõe sincondrose e sínfise"),
 # ---------- C. Fibrosas (9–20)
 au("au-fibras-comprimento", "Nas <b>articulações fibrosas</b>, o grau de movimento depende do {{c1::comprimento}} das <u>fibras</u> que unem os ossos.",
    "A-aula", FIB, "movimento depende do comprimento das fibras", 9, "lâmina 9",
    extra="Short fibers, as in a suture, allow no movement.<br>Longer fibers, as in a syndesmosis, allow a little.", itens=["L9"],
    lacuna=SEM + "nenhum card dá o que regula o movimento da fibrosa"),
 au("au-sinostose", "Quando o tecido que une dois ossos <u>ossifica</u>, como nas <b>suturas</b> e nas sincondroses, a união passa a se chamar {{c1::sinostose}}.",
    "A-aula", FIB, "sinostose", 9, "lâminas 9 e 21 e roteiro teórico: sinostose em fibrosas e cartilagíneas",
    extra="It happens in fibrous joints, such as sutures, and in cartilaginous joints, such as the epiphyseal plate.", itens=["L9", "RT1", "L21"],
    lacuna=SEM + "nenhum card do AnKing define sinostose"),
 au("au-sutura-local", "<b>Suturas</b> existem apenas entre os ossos do {{c1::crânio}} e da <u>face</u>, unidos por tecido conjuntivo {{c1::denso não modelado}}.",
    "A-aula", FIB, "onde há suturas", 10, "lâmina 10", extra="A small extra bone inside a suture is a sutural bone.", itens=["L10"],
    lacuna=SEM + "nenhum card dá onde as suturas existem e o tecido que as forma"),
 au("au-suturas-forma-a", ORG("<b>Suturas</b>, tipos pela forma da união:<br><br>- união <u>retilínea</u>: {{c1::plana}}<br>- ossos em <u>bisel</u>, de grande curvatura: {{c1::escamosa}}"),
    "A-aula", FIB, "sutura plana e escamosa", 11, "lâminas 11 e 12: tipos de sutura pela forma",
    extra="Plane: internasal, intermaxillary and interpalatine sutures.<br>Squamous: the temporal bone overlaps the parietal bone." + FIG("escamosa"),
    itens=["L11", "L12"], lacuna=SEM + "nenhum card classifica as suturas pela forma"),
 au("au-suturas-forma-b", ORG("<b>Suturas</b>, tipos pela forma da união:<br><br>- margens <u>interdigitadas</u>: {{c1::serreada}}<br>- osso encaixado numa <u>fenda</u> de outro: {{c1::esquindilese}}"),
    "A-aula", FIB, "sutura serreada e esquindilese", 13, "lâminas 13 e 14: tipos de sutura pela forma",
    extra="Serrate: coronal, sagittal and lambdoid sutures.<br>Schindylesis: the vomer fits a cleft of the sphenoid bone." + FIG("esquindilese"),
    itens=["L13", "L14"], lacuna=SEM + "nenhum card classifica as suturas pela forma"),
 *_art([("sutura-coronal", 1792591018516, "sutura coronal"), ("sutura-sagital", 1792591018506, "sutura sagital"), ("sutura-lambdoide", 1792591018504, "sutura lambdóidea")],
       "A-aula", 13, ["L13"], "lâmina 13: as três suturas serreadas", bloco=FIB),
 kh("kh-sutura-escamosa", 1792591018505, "A-aula", FIB, "sutura escamosa", 12, "lâmina 12", itens=["L12"]),
 sh(1794792003314, "rosa", FIB, "vômer", 14, "lâmina 14: o osso da esquindilese; a nota já é da aula 02 (ossos) e entra aqui por associação", itens=["L14"]),
 au("au-fontanelas", "<b>Fontanelas</b> (fontículos) são áreas <u>fibrosas</u> largas no crânio do recém-nascido, que fecham por sinostose entre {{c1::8 e 18}} meses.",
    "A-aula", FIB, "fontanelas e idade de fechamento", 15, "lâmina 15",
    extra="They let the skull deform at birth and make room for brain growth." + FIG("fontanelas"), itens=["L15"],
    lacuna=SEM + "o AnKing cita fontanela só como sinal clínico (abaulada, deprimida)"),
 au("au-craniossinostose", "No <b>lactente</b>, o fechamento <u>prematuro</u> das fontanelas e das suturas chama-se {{c1::craniossinostose}}.",
    "R-detalhe", FIB, "craniossinostose", 15, "lâmina 15: o termo que a professora pôs na lâmina",
    extra="The skull cannot expand evenly, so its shape changes.", itens=["L15"], lacuna=SEM + "nenhum card define craniossinostose"),
 au("au-metopica", "<b>Sutura frontal</b>: fecha por volta dos {{c1::8}} anos, e quando persiste no adulto chama-se sutura {{c1::metópica}}.",
    "R-detalhe", FIB, "sutura frontal e metópica", 16, "lâmina 16: idades de fechamento",
    extra="Sutures go on closing through life, ending around the age of 80.", itens=["L16"], lacuna=SEM + "nenhum card dá a sutura metópica"),
 au("au-sindesmose", "<b>Sindesmose</b>: as fibras se dispõem em {{c1::feixes}}, como um ligamento; na membrana <u>interóssea</u>, elas se dispõem em {{c1::lâmina}}.",
    "A-aula", FIB, "feixes × lâmina", 18, "lâminas 18 e 20: disposição das fibras",
    extra="The distal tibiofibular joint is the classic syndesmosis.<br>Interosseous membranes join radius to ulna and tibia to fibula." + FIG("sindesmose"),
    itens=["L18", "L20"], lacuna=SEM + "nenhum card opõe sindesmose e membrana interóssea"),
 kh("kh-tibiofibular-distal", 1792540112040, "A-aula", FIB, "articulação tibiofibular distal (sindesmose)", 18, "lâmina 18: o exemplo de sindesmose", itens=["L18"]),
 kh("kh-membrana-antebraco", 1792540111585, "A-aula", FIB, "membrana interóssea do antebraço", 20, "lâmina 20", itens=["L20"]),
 kh("kh-membrana-perna", 1792540112025, "A-aula", FIB, "membrana interóssea da perna", 20, "lâmina 20", itens=["L20"]),
 au("au-gonfose", "<b>Gonfose</b> (sindesmose dentoalveolar): o dente fica preso ao alvéolo pelo ligamento {{c1::periodontal}}, sem movimento.",
    "A-aula", FIB, "gonfose e ligamento periodontal", 19, "lâmina 19",
    extra="Gomphos means peg.<br>Functionally it is a synarthrosis." + FIG("gonfose"), itens=["L19", "Q0205"],
    lacuna=SEM + "nenhum card dá a gonfose"),
 kh("kh-lig-periodontal", 1792601429501, "A-aula", FIB, "ligamento periodontal", 19, "lâmina 19", itens=["L19", "L27"]),
 # ---------- D. Cartilagíneas (21–25)
 au("au-sincondrose", "<b>Sincondrose</b>: articulação cartilagínea {{c1::primária}}, <u>imóvel</u>, que com o tempo {{c1::ossifica}}.",
    "A-aula", CAR, "sincondrose: primária e transitória", 21, "lâmina 21",
    extra="It is made of hyaline cartilage; its ossification leaves a synostosis, a kind of scar." + FIG("sincondrose"), itens=["L21", "RT1"],
    lacuna=SEM + "nenhum card caracteriza a sincondrose"),
 au("au-sincondrose-ex", ORG("<b>Sincondroses</b>, exemplos:<br><br>- <u>transitória</u>, entre epífise e diáfise: {{c1::lâmina epifisial}}<br>- costela com a sua <u>cartilagem</u>: {{c1::costocondral}}<br>- <u>primeira</u> costela com o manúbrio: {{c1::esternocostal}}"),
    "A-aula", CAR, "exemplos de sincondrose", 21, "lâmina 21: os três exemplos",
    extra="The other sternocostal joints are synovial.", itens=["L21"], lacuna=SEM + "nenhum card dá os exemplos de sincondrose"),
 kh("kh-costocondrais", 1792571968842, "A-aula", CAR, "articulações costocondrais", 21, "lâmina 21: exemplo de sincondrose", itens=["L21"]),
 au("au-sinfise", "<b>Sínfises</b> são articulações cartilagíneas secundárias, fortes e {{c1::ligeiramente móveis}}, e ficam todas na linha {{c1::mediana}}.",
    "A-aula", CAR, "sínfise: ligeiramente móvel e mediana", 23, "lâmina 23",
    extra="A fibrocartilage disc joins the bones, whose surfaces are covered by hyaline cartilage." + FIG("sinfise"), itens=["L23"],
    lacuna=SEM + "nenhum card caracteriza a sínfise"),
 *_art([("sinfise-pubica", 1792540111871, "sínfise púbica"), ("manubrioesternal", 1792517964872, "articulação (sínfise) manubrioesternal"),
        ("xifoesternal", 1792571968820, "articulação (sínfise) xifoesternal")], "A-aula", 23, ["L23"], "lâmina 23: as sínfises da linha mediana", bloco=CAR),
 *_art([("sinfise-intervertebral", 1792571968727, "sínfise intervertebral"), ("disco-intervertebral", 1792571968695, "disco intervertebral")], "A-aula", 24, ["L24"],
       "lâmina 24: os discos intervertebrais são sínfises", bloco=CAR),
 kh("kh-sacrococcigea", 1792571968714, "R-detalhe", CAR, "articulação (sínfise) sacrococcígea", 24, "lâmina 24", itens=["L24"]),
 au("au-corpo-vertebral", "No <b>corpo vertebral</b>, a face voltada para o disco é coberta por {{c1::cartilagem}}, e o interior é de osso {{c1::trabecular}} com medula.",
    "R-detalhe", CAR, "corte do corpo vertebral", 25, "lâmina 25: o corte histológico da sínfise intervertebral",
    extra="Cortical bone forms the outer shell.<br>The cartilage rim is the annular epiphysis." + FIG("vertebra"), itens=["L25"],
    lacuna=SEM + "nenhum card mostra o corte do corpo vertebral com o disco"),
 au("au-idade-funcional", "Com a <b>idade</b>, uma articulação cartilagínea que <u>ossifica</u> deixa de ser anfiartrose e passa a ser {{c1::sinartrose}}.",
    "A-aula", CAR, "a classe funcional muda com a idade", 21, "P3 de anos anteriores: classificação que muda antes e depois dos 25 anos",
    extra="The functional class describes movement, so it can change during life; the structural origin does not.", itens=["PV1"],
    lacuna=SEM + "nenhum card dá a mudança de classe funcional com a idade"),
 # ---------- E. Vasos e nervos (26–29)
 au("au-avasculares", "Articulações <b>fibrosas</b> e cartilagíneas são {{c1::avasculares}} e se nutrem por <u>difusão</u> a partir de estruturas vizinhas, sobretudo o {{c1::periósteo}}.",
    "A-aula", VAS, "fibrosas e cartilagíneas avasculares", 26, "lâmina 26", extra="The intervertebral disc is fed from the capillaries of the vertebral end plates." + FIG("avascular"),
    itens=["L26"], lacuna=SEM + "nenhum card dá a nutrição das articulações fibrosas e cartilagíneas"),
 au("au-excecoes", "Entre as articulações <b>fibrosas</b>, duas são <u>vascularizadas</u>: as {{c1::suturas}} e a {{c1::gonfose}} (ligamento periodontal).",
    "R-detalhe", VAS, "exceções vascularizadas", 27, "lâminas 27 e 28: as duas exceções",
    extra="The periodontal ligament receives branches of the dental and alveolar arteries.", itens=["L27", "L28"],
    lacuna=SEM + "nenhum card dá as exceções vascularizadas"),
 au("au-hilton", "<b>Lei de Hilton</b>: o nervo que supre uma articulação é o mesmo que supre os {{c1::músculos}} que a movem e a {{c1::pele}} sobre ela.",
    "A-aula", VAS, "lei de Hilton", 29, "lâmina 29", extra="John Hilton was a British surgeon of the nineteenth century.", itens=["L29"],
    lacuna="busquei 'Hilton' em todos os acervos (busca/anking.txt): só achados sem relação (mama, diafragma); nenhum card dá a lei"),
 au("au-propriocepcao", "<b>Nervos articulares</b> conduzem a {{c1::propriocepção}}, a percepção da <u>posição</u> e do movimento das partes do corpo.",
    "R-detalhe", VAS, "propriocepção", 29, "Moore, capítulo 1: inervação das articulações",
    extra="They also carry pain from the fibrous membrane and the ligaments.", itens=["MO2"], lacuna=SEM + "nenhum card liga os nervos articulares à propriocepção"),
 # ---------- F. Sinovial e elementos acessórios (30–41)
 kh("kh-capsula", 1792517965047, "V-pilar", SIN, "cápsula articular", 31, "lâmina 31 e roteiro prático", itens=["L31", "RP1"]),
 kh("kh-txt-cartilagem", 1792518705485, "V-pilar", SIN, "cartilagem articular cobre as extremidades", 31, "cloze do Kenhub: lâmina 35", itens=["L35"],
    fields_override={"Text": "Nas <b>articulações sinoviais</b>, a {{c1::cartilagem articular}} cobre as <u>extremidades ósseas</u>.",
                     "Extra": "It is hyaline cartilage, with no vessels and no nerves."}),
 kh("kh-txt-liquido", 1792518705486, "A-aula", SIN, "líquido sinovial na cavidade", 31, "cloze do Kenhub e Moore", itens=["MO1"],
    fields_override={"Text": "A <b>cavidade articular</b> das articulações sinoviais contém {{c1::líquido sinovial}}.",
                     "Extra": "The cavity is a potential space holding only a small volume of fluid."}),
 kh("kh-txt-membrana", 1792518705487, "V-pilar", SIN, "membrana sinovial", 31, "cloze do Kenhub: lâmina 31, q-0278 e monitoria", itens=["Q0278", "M2"],
    fields_override={"Text": "A camada <u>interna</u> da <b>cápsula articular</b> é a {{c1::membrana sinovial}}.",
                     "Extra": "It is richly vascular and makes the synovial fluid, which lubricates the joint."}),
 K(1488235653746, "A-step", SIN, "face articular de cartilagem hialina", 31, "AnKing: a cartilagem articular é hialina (lâmina 35)", itens=["L35"]),
 K(1488247849925, "A-step", SIN, "sinóvia secreta líquido rico em ácido hialurônico", 31, "AnKing: quem produz o líquido sinovial (q-0278 e monitoria)", itens=["Q0278", "M2"]),
 au("au-capsula", "Na <b>cápsula articular</b>, a camada <u>externa</u>, resistente e rica em fibras de dor, é a membrana {{c1::fibrosa}}.",
    "V-pilar", SIN, "membrana fibrosa da cápsula", 31, "lâmina 31, q-0278 e Moore: as duas camadas da cápsula",
    extra="The inner synovial membrane is relatively insensitive to pain." + FIG("sinovial-partes"), itens=["L31", "Q0278", "MO1"],
    lacuna="o cloze do Kenhub dá a membrana sinovial; falta a camada externa da cápsula"),
 *_art([("membrana-sinovial-joelho", 1792540112062, "membrana sinovial (joelho)"), ("cartilagem-articular-joelho", 1792540112060, "cartilagem articular (joelho)"),
        ("cavidade-sinovial-cotovelo", 1792540111600, "cavidade articular (cotovelo)")], "A-aula", 31, ["L31", "RP1"],
       "lâmina 31 e roteiro prático: identificar os elementos da articulação sinovial numa articulação real", bloco=SIN),
 au("au-vasc-sinovial", ORG("<b>Diartrose</b>, grau de vascularização:<br><br>- <u>alto</u>, por dois plexos: membrana {{c1::sinovial}}<br>- <u>moderado</u>: {{c1::cápsula}} e ligamentos<br>- <u>ausente</u>: {{c2::cartilagem}} articular"),
    "A-aula", SIN, "vascularização por estrutura", 32, "lâmina 32: a tabela",
    extra="The periarticular plexus is a net of arterial anastomoses around the joint.", itens=["L32"],
    lacuna=SEM + "nenhum card dá o grau de vascularização de cada parte"),
 au("au-cartilagem-difusao", "Sem vasos e sem {{c1::nervos}}, a <b>cartilagem articular</b> se nutre por <u>difusão</u> a partir do {{c1::líquido sinovial}}.",
    "V-pilar", SIN, "cartilagem articular: avascular, sem nervos", 35, "lâminas 32 e 35 e q-0278",
    extra="That is why damaged articular cartilage heals poorly and does not hurt by itself." + FIG("cart-avascular"), itens=["L32", "L35", "Q0278"],
    lacuna="o AnKing dá o tipo de cartilagem; falta a nutrição por difusão e a falta de inervação"),
 au("au-ligamentos", "<b>Ligamentos</b> unem {{c1::osso a osso}} e <u>limitam</u> a amplitude do movimento, e os tendões unem {{c1::músculo a osso}}.",
    "A-aula", SIN, "ligamento × tendão", 37, "lâmina 37 e P3 (alavanca anatômica)",
    extra="Ligaments are not contractile.<br>In the anatomical lever, movement happens at the joint and muscles pull on bone through tendons.", itens=["L37", "PV3"],
    lacuna=SEM + "nenhum card do acervo opõe ligamento e tendão nesta aula"),
 kh("kh-ligamentos-reforco", 1792517965048, "A-aula", SIN, "ligamentos de reforço", 37, "lâmina 37", itens=["L37", "RP1"]),
 kh("kh-tendao", 1792517965050, "R-detalhe", SIN, "tendão", 37, "lâmina 37 e P3: o tendão, que a aula opõe ao ligamento", itens=["PV3"]),
 au("au-intra-extra", "No <b>joelho</b>, os ligamentos cruzados são {{c1::intracapsulares}}, e o colateral <u>medial</u> é {{c1::extracapsular}}.",
    "A-aula", SIN, "ligamentos intra e extracapsulares", 37, "lâmina 37: os dois exemplos",
    extra="Intracapsular ligaments lie inside the fibrous capsule." + FIG("ligamentos"), itens=["L37"],
    lacuna="o AnKing dá origem e inserção dos cruzados; falta a posição em relação à cápsula"),
 *_art([("cruzado-anterior", 1792540112043, "ligamento cruzado anterior"), ("colateral-tibial", 1792540112047, "ligamento colateral tibial (medial)")], "A-aula", 37,
       ["L37", "RP1"], "lâmina 37 e roteiro prático: os exemplos de ligamento intra e extracapsular", bloco=SIN),
 kh("kh-cruzado-posterior", 1792540112052, "R-detalhe", SIN, "ligamento cruzado posterior", 37, "lâmina 37: o outro cruzado", itens=["L37"]),
 au("au-entorse", "Quando a torção de uma articulação <u>estira ou rompe</u> os <b>ligamentos</b>, sem luxação dos ossos, a lesão é uma {{c1::entorse}}.",
    "R-detalhe", SIN, "entorse", 51, "lâminas 37 e 51: a única clínica que a aula define",
    extra="It can also injure nearby vessels, muscles, tendons or nerves.", itens=["L51", "L37"],
    lacuna="a busca por significado achou o AnKing 1544202436089 (sprain × strain), mas ele é marcado Only_Step_2 e o gate o barra; os demais tratam de entorses específicas do tornozelo"),
 au("au-disco", "<b>Disco articular</b>: placa de {{c1::fibrocartilagem}} que divide a cavidade articular em {{c1::duas}}, como na temporomandibular e na <u>esternoclavicular</u>.",
    "A-aula", SIN, "disco articular", 38, "lâmina 38 e q-0206",
    extra="Discs improve the fit between the bones and absorb shock." + FIG("discos"), itens=["L38", "Q0206", "M1"],
    lacuna=SEM + "nenhum card define disco articular"),
 kh("kh-disco-articular", 1792517965046, "A-aula", SIN, "disco articular", 38, "lâmina 38", itens=["L38", "RP1"]),
 kh("kh-disco-atm", 1792601429159, "R-detalhe", SIN, "disco articular da temporomandibular", 38, "lâmina 38: o exemplo", itens=["L38"]),
 au("au-menisco", "<b>Meniscos</b> são discos {{c1::incompletos}}, em forma de <u>meia-lua</u>, encontrados na articulação do {{c1::joelho}}.",
    "A-aula", SIN, "meniscos", 39, "lâmina 39, monitoria e q-0206",
    extra="They do not cross the whole articular surface.<br>Like discs, they improve the fit and absorb shock." + FIG("meniscos"), itens=["L39", "M1", "Q0206"],
    lacuna="o AnKing só tem as lesões de menisco; falta a definição"),
 *_art([("menisco-medial", 1792540112053, "menisco medial"), ("menisco-lateral", 1792540112054, "menisco lateral")], "A-aula", 39, ["L39", "RP1"],
       "lâmina 39 e roteiro prático", bloco=SIN),
 au("au-labio", "<b>Lábio articular</b>: anel de fibrocartilagem na <u>margem</u> da cavidade, que aumenta a área de contato; existe no ombro (lábio {{c1::glenoidal}}) e no quadril (lábio {{c1::acetabular}}).",
    "A-aula", SIN, "lábio articular", 40, "lâmina 40", extra="It deepens the socket of the two ball-and-socket joints." + FIG("labio"), itens=["L40"],
    lacuna=SEM + "nenhum card define lábio articular"),
 kh("kh-labio-acetabular", 1792540111998, "A-aula", SIN, "lábio do acetábulo", 40, "lâmina 40 e roteiro prático", itens=["L40", "RP1"]),
 kh("kh-txt-bursa", 1792518705488, "A-aula", SIN, "bursa", 41, "cloze do Kenhub: lâmina 41", itens=["L41"],
    fields_override={"Text": "Uma {{c1::bursa}} é uma bolsa com líquido que reduz o <u>atrito</u> em volta da <b>articulação</b>.",
                     "Extra": "Its wall is like a joint capsule, with fibrous and synovial layers.<br>Its inflammation is bursitis."}),
 kh("kh-bursa-subacromial", 1792540111556, "A-aula", SIN, "bolsas subdeltóidea e subacromial", 41, "lâmina 41: as bolsas do ombro da figura", itens=["L41"]),
 # ---------- G. Tipos de articulações sinoviais (30, 42–50)
 au("au-eixos-a", ORG("<b>Articulações sinoviais</b>, tipos pelo número de eixos:<br><br>- <u>não axial</u>, só deslizamento: {{c1::plana}}<br>- <u>uniaxiais</u>: {{c2::gínglimo}} e {{c2::trocóidea}}"),
    "V-pilar", TIP, "tipos não axial e uniaxiais", 30, "lâminas 8 e 30: classificação pelo número de eixos",
    extra="A hinge moves like a door and a pivot rotates inside a ring." + FIG("tipos-icones"), itens=["L8", "L30"],
    lacuna="o AnKing cita os tipos só em lesões; nenhum card classifica as sinoviais pelos eixos"),
 au("au-eixos-b", ORG("<b>Articulações sinoviais</b>, tipos pelo número de eixos:<br><br>- <u>biaxiais</u>: {{c1::elipsóidea}} e {{c1::selar}}<br>- <u>triaxial</u>: {{c2::esferóidea}}"),
    "V-pilar", TIP, "tipos biaxiais e triaxial", 30, "lâminas 8 e 30: classificação pelo número de eixos",
    extra="Joints also differ in the shape of the fit and in range of motion.", itens=["L8", "L30"],
    lacuna="o AnKing cita os tipos só em lesões; nenhum card classifica as sinoviais pelos eixos"),
 *_art([("tipo-plana", 1792517965040, "articulação plana"), ("tipo-ginglimo", 1792517965042, "gínglimo (dobradiça)"), ("tipo-trocoidea", 1792517965044, "articulação trocóidea"),
        ("tipo-elipsoidea", 1792517965041, "articulação elipsóidea"), ("tipo-selar", 1792517965045, "articulação selar"),
        ("tipo-esferoidea", 1792517965043, "articulação esferóidea")], "V-pilar", 30, ["L30", "L8", "RP2"], "lâminas 30 e 42 a 50: reconhecer cada tipo pela forma"),
 au("au-plana", "<b>Articulação plana</b>: faces planas e pequenas, que só fazem {{c1::deslizamento}}, e por isso é <u>não axial</u>; exemplo: as {{c1::intercarpais}}.",
    "A-aula", TIP, "plana: deslizamento", 42, "lâmina 42 e material complementar",
    extra="Also the acromioclavicular, zygapophysial, sacroiliac, proximal tibiofibular and tarsal joints.", itens=["L42", "MC1"],
    lacuna=SEM + "nenhum card caracteriza a articulação plana"),
 au("au-ginglimo", "<b>Gínglimo</b> (dobradiça): faz só flexão e extensão, em torno do eixo {{c1::látero-lateral}}, no plano {{c1::sagital}}.",
    "A-aula", TIP, "gínglimo: eixo e plano", 43, "lâmina 43",
    extra="A convex surface fits a concave one, as in the ankle (talocrural joint).<br>The capsule is loose in front and behind, with strong collateral ligaments.",
    itens=["L43", "MV1", "MO3"], lacuna=SEM + "nenhum card caracteriza o gínglimo"),
 au("au-trocoidea", "<b>Trocóidea</b>: um pivô gira dentro de um anel de osso e {{c1::ligamento}}, fazendo só {{c1::rotação}} em torno do eixo <u>longitudinal</u>.",
    "A-aula", TIP, "trocóidea: pivô em anel", 44, "lâmina 44",
    extra="In the median atlantoaxial joint the dens of the axis turns inside the ring of the atlas." + FIG("trocoidea"), itens=["L44"],
    lacuna=SEM + "nenhum card caracteriza a trocóidea"),
 kh("kh-atlantoaxial", 1792571968688, "A-aula", TIP, "articulação atlantoaxial mediana", 44, "lâmina 44: o exemplo de trocóidea", itens=["L44", "RP2"]),
 kh("kh-dente-axis", 1792571968679, "R-detalhe", TIP, "dente do áxis", 44, "lâmina 44: o pivô da atlantoaxial", itens=["L44"]),
 au("au-radioulnares", "<b>Radioulnares</b> proximal e distal: são articulações do tipo {{c1::trocóidea}}, e juntas giram o {{c1::rádio}} sobre a ulna.",
    "A-aula", TIP, "radioulnares são trocóideas", 45, "lâmina 45 e roteiro prático",
    extra="This rotation is the pronation and supination of the forearm." + FIG("radioulnar"), itens=["L45", "RP2"],
    lacuna=SEM + "nenhum card dá o tipo das radioulnares"),
 au("au-elipsoidea", "<b>Elipsóidea</b>: projeção <u>oval</u> convexa numa depressão oval, {{c1::biaxial}}: faz flexão e extensão e também {{c1::abdução e adução}}.",
    "A-aula", TIP, "elipsóidea: biaxial", 46, "lâmina 46",
    extra="The radiocarpal (wrist) joint is the example.<br>Metacarpophalangeal and atlanto-occipital joints are also ellipsoid.", itens=["L46", "MC4"],
    lacuna=SEM + "nenhum card caracteriza a elipsóidea"),
 au("au-selar", "<b>Articulação selar</b>: o exemplo é a carpometacarpal do {{c1::polegar}}, entre o {{c1::trapézio}} e o primeiro metacarpal.",
    "A-aula", TIP, "selar: carpometacarpal do polegar", 48, "lâmina 48",
    extra="Each surface is saddle-shaped and fits the other; it is biaxial.", itens=["L48"], lacuna=SEM + "nenhum card dá a articulação selar"),
 au("au-polegar-planos", "No <b>polegar</b>, os planos se invertem: a flexão e a extensão ocorrem no plano {{c1::frontal}}, e a abdução e a adução, no plano {{c1::sagital}}.",
    "A-aula", TIP, "planos invertidos no polegar", 49, "lâmina 49",
    extra="The thumb is rotated 90 degrees in relation to the other fingers." + FIG("polegar"), itens=["L49"],
    lacuna=SEM + "nenhum card dá a inversão dos planos no polegar"),
 au("au-esferoidea", "<b>Esferóidea</b> (cabeça esférica numa cavidade em <u>taça</u>): é a única {{c1::triaxial}} e existe no ombro e no {{c1::quadril}}.",
    "A-aula", TIP, "esferóidea: triaxial", 50, "lâmina 50",
    extra="Flexion and extension, abduction and adduction, and rotation, each around its own axis." + FIG("esferoidea"), itens=["L50", "RP2"],
    lacuna=SEM + "nenhum card caracteriza a esferóidea"),
 au("au-exemplos-tipos", ORG("<b>Articulações sinoviais</b>, tipo de cada exemplo:<br><br>- cotovelo, joelho e <u>interfalângicas</u>: {{c1::gínglimo}}<br>- <u>metacarpofalângicas</u> e atlanto-occipital: {{c1::elipsóidea}}<br>- acromioclavicular e <u>sacroilíaca</u>: {{c1::plana}}"),
    "A-aula", TIP, "outros exemplos por tipo", 43, "material complementar: os outros exemplos de cada tipo",
    extra="The temporomandibular joint is also listed as a hinge in the class material.", itens=["MC1", "MC2", "MC4"],
    lacuna=SEM + "nenhum card liga essas articulações ao tipo"),
 au("au-costovertebrais", "<b>Costovertebrais</b>: as das costelas 1 a 7 são {{c1::trocóideas}} (alavanca de bomba), e as das costelas 8 a 10 são {{c1::planas}} (alça de balde).",
    "R-detalhe", TIP, "costovertebrais por nível", 44, "material complementar",
    extra="Pump handle raises the sternum; bucket handle widens the chest.", itens=["MC3"], lacuna=SEM + "nenhum card dá o tipo das costovertebrais"),
 *_art([("art-ombro", 1792517965030, "articulação do ombro (glenoumeral)"), ("art-quadril", 1792517965035, "articulação do quadril")], "A-aula", 50, ["L50", "RP2"],
       "lâmina 50 e roteiro prático: as duas esferóideas"),
 *_art([("art-tornozelo", 1792517965037, "articulação do tornozelo (talocrural)")], "A-aula", 43, ["L43", "RP2"], "lâmina 43: o exemplo de gínglimo"),
 *_art([("art-cotovelo", 1792517965031, "articulação do cotovelo"), ("art-joelho", 1792517965036, "articulação do joelho"),
        ("art-interfalangicas-mao", 1792540111492, "articulações interfalângicas da mão")], "A-aula", 43, ["MC2", "RP2"], "material complementar: outros gínglimos"),
 kh("kh-art-interfalangicas-pe", 1792517965039, "R-detalhe", TIP, "articulações interfalângicas do pé", 43, "material complementar: gínglimos", itens=["MC2"]),
 *_art([("art-radiocarpal", 1792517965032, "articulação radiocarpal")], "A-aula", 46, ["L46", "RP2"], "lâmina 46: o exemplo de elipsóidea"),
 *_art([("art-metacarpofalangicas", 1792517965034, "articulações metacarpofalângicas"), ("art-atlanto-occipital", 1792571968689, "articulação atlanto-occipital")],
       "A-aula", 46, ["MC4", "RP2"], "material complementar: outras elipsóideas"),
 kh("kh-art-carpometacarpais", 1792517965033, "A-aula", TIP, "articulações carpometacarpais", 48, "lâminas 46 e 48: a do polegar é selar e as dos dedos 2 a 5, elipsóideas", itens=["L46", "L48"]),
 *_art([("art-temporomandibular", 1792517965026, "articulação temporomandibular"), ("art-esternoclavicular", 1792517965028, "articulação esternoclavicular")],
       "A-aula", 38, ["L38", "MC1", "MC2"], "lâmina 38: as duas articulações com disco articular", bloco=SIN),
 *_art([("art-acromioclavicular", 1792517965029, "articulação acromioclavicular"), ("art-sacroiliaca", 1792517964913, "articulação sacroilíaca"),
        ("art-zigapofisaria", 1792517965027, "articulação zigoapofisária (interapofisária)"), ("art-subtalar", 1792517965038, "articulação talocalcânea (subtalar)")],
       "A-aula", 42, ["MC1", "L42"], "material complementar: outras articulações planas"),
 kh("kh-art-tibiofibular-proximal", 1792540111872, "R-detalhe", TIP, "articulação tibiofibular proximal", 42, "material complementar: plana", itens=["MC1"]),
 kh("kh-art-cabeca-costela", 1792571968843, "R-detalhe", TIP, "articulação da cabeça da costela (costovertebral)", 44, "material complementar", itens=["MC3"]),
 au("au-acessorios", ORG("<b>Acessórios da articulação sinovial</b>, função:<br><br>- une osso a osso e <u>limita</u> a amplitude: {{c1::ligamento}}<br>- <u>divide</u> a cavidade em duas: {{c1::disco}} articular<br>- aumenta a área de contato na <u>margem</u> da cavidade: {{c1::lábio}} articular"),
    "A-aula", SIN, "acessórios da sinovial pela função", 30, "lâminas 30 e 37 a 41: os acessórios lado a lado (falta apontada pelo revisor)",
    extra="Menisci are incomplete discs of the knee.<br>Bursae protect structures during movement.", itens=["L30"],
    lacuna=SEM + "nenhum card reúne os acessórios da sinovial pela função"),
 au("au-sindesmose-classe", ORG("<b>Sindesmoses</b>, classe funcional:<br><br>- <u>radioulnar</u>: {{c1::anfiartrose}}<br>- <u>tibiofibular</u> distal: {{c1::sinartrose}}"),
    "A-aula", FIB, "classe funcional das sindesmoses", 18, "lâmina 18: as caixas de cor (anfiartrose na radioulnar, sinartrose na tibiofibular), conferidas na lâmina; falta apontada pelo revisor",
    extra="Both are held by bundles of fibers, but the tibiofibular one is rigid and the radioulnar one gives a little.", itens=["L18"],
    lacuna=SEM + "nenhum card dá a classe funcional das sindesmoses"),
 au("au-espaco-potencial", "A <b>cavidade articular</b> é um {{c1::espaço potencial}}, com apenas um pequeno volume de <u>líquido sinovial</u>.",
    "R-detalhe", SIN, "cavidade articular: espaço potencial", 31, "Moore, capítulo 1 (falta apontada pelo revisor)",
    extra="The cartilage surfaces touch, separated only by a thin film of synovial fluid, so there is no open space inside the cavity.", itens=["MO1"],
    lacuna="o cloze do Kenhub dá o líquido sinovial; falta a cavidade como espaço potencial"),
]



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

_COR = _json.loads((HERE / "correcoes-revisor.json").read_text())  # frente e verso corrigidos pelo revisor único, com as decisões do executor
for _c in CARDS:
    if _c["key"] in _COR:
        _c["text"] = _COR[_c["key"]]["text"] or _c["text"]; _c["extra"] = _COR[_c["key"]]["extra"] or _c["extra"]
# F-20261116-CLAUDE-03: cloze de estrutura ou movimento localizável sem figura ganha a imagem do Kenhub (nota de referência, marca preservada)
_KHIMG = {"au-flexao": "khref-776b5ba919dd86a7e832-back.jpg", "au-abducao": "khref-7336dc3b1a611c57e12d-back.jpg", "au-pe": "khref-3edc53a3b949a0c23bd7-back.jpg", "au-rotacao": "khref-d043d569b55443c8480f-back.jpg", "au-supinacao": "khref-37de209514695be7beff-back.jpg", "au-circunducao": "khref-dcb431525fa63a243871-back.jpg", "au-sutura-local": "khref-2a3c3b7b1ad06161b505-back.jpg", "au-vasc-sinovial": "khref-112dca087492772271c8-back.jpg", "au-ligamentos": "khref-50256b8b70b9701d3e87-back.jpg", "au-ginglimo": "khref-d6c362a8ecfe5f6350e3-back.jpg", "au-elipsoidea": "khref-b1382d793fb6cad79198-back.jpg", "au-costovertebrais": "khref-ff392ddbe81bd01676ad-back.jpg", "au-acessorios": "khref-ae1f72aea297ab4bce7f-back.jpg"}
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
DUPLICACAO = {"au-idade-funcional": "ganho: aqui a sinartrose é o ponto de chegada de uma articulação que ossifica com a idade (questão da P3); no card da gonfose ela é a classe de uma articulação fibrosa"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "khref-76e1f8395bd48f436a72-back.jpg": "figura do Kenhub (nota de referência, marca preservada): placa epifisária em corte histológico, a sincondrose transitória do osso em crescimento",
 "khref-61c458a4e8f9d3aa1ed8-back.jpg": "figura do Kenhub (nota de referência, marca preservada): articulações intercarpais em destaque, com ampliação",
 "khref-03251ea84ad8ed19498a-back.jpg": "figura do Kenhub (nota de referência, marca preservada): esquema da articulação selar com os dois eixos de movimento",
 "khref-837379e95ffc0ad03875-back.jpg": "figura do Kenhub (nota de referência, marca preservada): disco articular da articulação temporomandibular em destaque",
 "khref-776b5ba919dd86a7e832-back.jpg": "figura do Kenhub (nota de referência, marca preservada): flexão do antebraço em destaque",
 "khref-7336dc3b1a611c57e12d-back.jpg": "figura do Kenhub (nota de referência, marca preservada): abdução do braço em destaque",
 "khref-3edc53a3b949a0c23bd7-back.jpg": "figura do Kenhub (nota de referência, marca preservada): eversão do pé em destaque",
 "khref-d043d569b55443c8480f-back.jpg": "figura do Kenhub (nota de referência, marca preservada): rotação lateral do braço em destaque",
 "khref-37de209514695be7beff-back.jpg": "figura do Kenhub (nota de referência, marca preservada): supinação do antebraço em destaque",
 "khref-dcb431525fa63a243871-back.jpg": "figura do Kenhub (nota de referência, marca preservada): circundução do braço em destaque",
 "khref-2a3c3b7b1ad06161b505-back.jpg": "figura do Kenhub (nota de referência, marca preservada): sutura coronal em destaque",
 "khref-112dca087492772271c8-back.jpg": "figura do Kenhub (nota de referência, marca preservada): membrana sinovial da articulação do joelho em destaque",
 "khref-50256b8b70b9701d3e87-back.jpg": "figura do Kenhub (nota de referência, marca preservada): ligamento colateral tibial do joelho em destaque",
 "khref-bf37a6a58f1c8baa5dd9-back.jpg": "figura do Kenhub (nota de referência, marca preservada): menisco medial em destaque",
 "khref-d6c362a8ecfe5f6350e3-back.jpg": "figura do Kenhub (nota de referência, marca preservada): articulação do cotovelo em destaque",
 "khref-b1382d793fb6cad79198-back.jpg": "figura do Kenhub (nota de referência, marca preservada): articulação radiocarpal em destaque",
 "khref-ff392ddbe81bd01676ad-back.jpg": "figura do Kenhub (nota de referência, marca preservada): articulação da cabeça da costela em destaque",
 "khref-ae1f72aea297ab4bce7f-back.jpg": "figura do Kenhub (nota de referência, marca preservada): disco articular em destaque",
 "nebli-uc02-an03-fibrosas.png": "lâmina 9: sutura (linha sutural com tecido fibroso) e sindesmose do antebraço com a membrana interóssea, em detalhe",
 "nebli-uc02-an03-escamosa.png": "lâmina 12: crânio em vista lateral com seta na sutura escamosa, entre temporal e parietal",
 "nebli-uc02-an03-esquindilese.png": "lâmina 14: base do crânio e corte sagital com setas no encaixe do vômer no esfenoide",
 "nebli-uc02-an03-fontanelas.png": "lâmina 15: crânio do recém-nascido de frente e de cima, com os fontículos anterior e posterior e as suturas",
 "nebli-uc02-an03-sindesmose.png": "lâmina 18: rádio e ulna, tíbia e fíbula, com a sindesmose distal circulada",
 "nebli-uc02-an03-gonfose.png": "lâmina 19: dente no alvéolo com o ligamento periodontal e o detalhe das fibras",
 "nebli-uc02-an03-sincondrose.png": "lâmina 21: lâmina epifisial do fêmur e articulações costocondrais e esternocostal da primeira costela",
 "nebli-uc02-an03-sinfise.png": "lâmina 23: sínfise púbica, manubrioesternal e xifoesternal, com o disco em detalhe",
 "nebli-uc02-an03-vertebra.png": "lâmina 25: corte histológico de dois corpos vertebrais e o disco, com osso cortical, trabecular, cartilagem e medula apontados",
 "nebli-uc02-an03-avascular.png": "lâmina 26: disco intervertebral nutrido pelos capilares das placas terminais das vértebras",
 "nebli-uc02-an03-tipos-icones.png": "lâmina 30: os seis tipos de articulação sinovial em ícones com setas de movimento",
 "nebli-uc02-an03-sinovial-partes.png": "lâmina 31: articulação sinovial em corte com cartilagem articular, cavidade, membrana fibrosa e membrana sinovial",
 "nebli-uc02-an03-cart-avascular.png": "lâmina 35: articulação sinovial em corte com vaso e nervo chegando à cápsula, e não à cartilagem",
 "nebli-uc02-an03-ligamentos.png": "lâmina 37: joelho de frente com os cruzados (intracapsulares) e o colateral medial (extracapsular) apontados",
 "nebli-uc02-an03-discos.png": "lâmina 38: disco articular da temporomandibular, com as duas cavidades, e da esternoclavicular",
 "nebli-uc02-an03-meniscos.png": "lâmina 39: meniscos medial e lateral vistos de cima e de frente no joelho",
 "nebli-uc02-an03-labio.png": "lâmina 40: lábio acetabular no quadril e lábio glenoidal no ombro",
 "nebli-uc02-an03-trocoidea.png": "lâmina 44: atlas e áxis com o dente, o ligamento transverso e o eixo de rotação",
 "nebli-uc02-an03-radioulnar.png": "lâmina 45: radioulnar proximal e distal e o antebraço em supinação e pronação",
 "nebli-uc02-an03-polegar.png": "lâmina 49: mão com os planos frontal e sagital dos movimentos do polegar",
 "nebli-uc02-an03-esferoidea.png": "lâmina 50: ombro e quadril com as setas dos movimentos em três eixos",
}
REVISAO = {}
ESCOPO = {"objetivo": "Como os ossos se unem e se movem: os movimentos com seus planos e eixos, a classificação das articulações pela estrutura e pelo movimento, os tipos de fibrosa e de cartilagínea, as partes e os elementos acessórios da articulação sinovial e os seis tipos de sinovial com seus exemplos.",
          "centrais": [("movimentos, planos e eixos", "au-mv-planos", "au-mv-eixos", "au-supinacao", "kh-mv-flexao-braco", "kh-mv-extensao-braco", "kh-mv-abducao-braco",
                        "kh-mv-aducao-braco", "kh-mv-rot-lateral-braco", "kh-mv-rot-medial-braco", "kh-mv-circunducao-braco"),
                       ("classificação estrutural e funcional", "au-estrutural", "au-funcional"),
                       ("tipos de fibrosa e de cartilagínea", "au-mapa-fibrosas", "au-mapa-cartilagineas"),
                       ("partes da articulação sinovial", "kh-capsula", "kh-txt-cartilagem", "kh-txt-membrana", "au-capsula", "au-cartilagem-difusao"),
                       ("tipos de sinovial pelos eixos", "au-eixos-a", "au-eixos-b", "kh-tipo-plana", "kh-tipo-ginglimo", "kh-tipo-trocoidea", "kh-tipo-elipsoidea",
                        "kh-tipo-selar", "kh-tipo-esferoidea")],
          "exemplos": ["entorse como única lesão que a aula define", "craniossinostose como nome do fechamento prematuro das fontanelas"],
          "outras_aulas": ["anatomia regional de cada articulação (ligamentos do joelho, do ombro, do quadril): aulas de membros", "lâmina epifisial como estrutura do osso: Anatomia 02",
                           "artrites e demais doenças articulares: fora"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
