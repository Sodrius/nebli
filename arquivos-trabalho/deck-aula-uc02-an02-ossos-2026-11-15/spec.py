# Especificação — Generalidades sobre osteologia (UC02 P2, Anatomia; Profa. Katiúcia Paiva; 55 lâminas + material preparatório de 27 páginas).
# Linha de Davi para anatomia da UC02 (F-20261115-CLAUDE-04 e -06): IO do Kenhub de toda estrutura da aula › AnKing ligado › cloze do slide;
# Kenhub em IO sempre antes de IO ou cloze do slide; figura com um destaque para identificar, várias setas para relação; sem figura repetida.
# Ordem = lâminas. Frente em português, verso em inglês.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, acervo, ORG, finalizar, _call

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {
 "ak1497378973098": {"Text": "negrito e sublinhado retirados de dentro das lacunas (destaque é de contexto, fora do cloze); o texto e os índices do AnKing ficam"},
 "ak1497378575778": {"Text": "negrito e sublinhado retirados de dentro das lacunas (destaque é de contexto, fora do cloze); o texto e os índices do AnKing ficam; a lacuna 'base of the skull' virou 'skull base' para caber em três palavras"},
 "ak1559497788132": {"Extra": "figura de largura fixa pequena trocada por largura responsiva ou retirada onde repetia a de outro card; crédito de imagem fora do card"},
 "ak1559497480992": {"Extra": "figura de largura fixa pequena trocada por largura responsiva ou retirada onde repetia a de outro card; crédito de imagem fora do card"},
 "ak1559497625436": {"Extra": "figura de largura fixa pequena trocada por largura responsiva ou retirada onde repetia a de outro card; crédito de imagem fora do card; linha curta no lugar da figura repetida"},
 "ak1559529270761": {"Extra": "figura de largura fixa pequena trocada por largura responsiva ou retirada onde repetia a de outro card; crédito de imagem fora do card"},
 "ak1559530027775": {"Extra": "figura de largura fixa pequena trocada por largura responsiva; crédito de imagem fora do card; linha curta acrescentada porque o verso só tinha a figura"},
 "ak1559497268203": {"Extra": "figura de largura fixa pequena trocada por largura responsiva ou retirada onde repetia a de outro card; crédito de imagem fora do card"},
 "ak1497379370911": {"Extra": "crédito de imagem retirado do fim do Extra; a figura fica"},
 "kh-txt-sharpey": {"Text": "o cloze do Kenhub trazia a resposta em inglês numa frente em português; reescrito em português com a lacuna curta (perfurantes) e o epônimo ao lado, com destaque",
                    "Extra": "verso em inglês com o que as fibras fazem"},
 "kh-txt-206": {"Text": "destaque acrescentado e lacuna reduzida ao número", "Extra": "verso em inglês com a divisão axial e apendicular"},
 "kh-txt-cintura": {"Text": "nome trocado para cíngulo do membro superior (escapular), o da aula; destaque acrescentado", "Extra": "verso em inglês com os dois ossos do cíngulo"},
}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-an02-20261115a"
SHORT = "u2an02"
LESSON = "2026-uc02-anatomia-02-ossos"
DECK = "NEBLI::UC02::P2::Anatomia::08 Generalidades dos ossos"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (com Parte E) + GUIA-4 + pipeline v20, 15/11/2026 (F-20261115-CLAUDE-04 e -06)"
_FIGS = ["ossif-intramembranosa", "ossif-endocondral", "craniofacial", "feto", "osteon", "superficies", "aposicional", "idade-ossea",
         "sesamoides", "sutural", "nutricio", "cingulos"]
MEDIA = {f"nebli-uc02-an02-{n}.png": f"img/nebli-uc02-an02-{n}.png" for n in _FIGS}
BUSCA = ("Três caminhos (15/11): Kenhub da Referência Externa pelas unidades do tema (sistema esquelético, histologia do osso, ossos do crânio, "
         "da mão e do pé) e por nome de cada osso e estrutura; palavra-chave em AnKing e Referências Externas (busca/anking.txt: endochondral, "
         "membranous ossification, periosteum, osteon, epiphyseal plate, bone marrow, sesamoid, trabecular, nutrient artery, long bones, axial "
         "skeleton, wormian, paranasal sinuses, tuberosity/trochanter/condyle, carpal bones, neurocranium); significado em todos os acervos "
         "(busca/semantica.jsonl). ")
L = LESSON
K = lambda nid, cod, bloco, alvo, slide, motivo, **kw: acervo(nid, cod, bloco, alvo, slide, motivo, lesson=L, run_id=RUN_ID, **kw)
FUN, DES, ARQ, TIP, VAS, ACI, ESQ = ("A-esqueleto-e-funcoes", "B-desenvolvimento-e-ossificacao", "C-arquitetura-e-superficies", "D-tipos-de-ossos",
                                     "E-vascularizacao", "F-acidentes-osseos", "G-organizacao-do-esqueleto")
_CORN = {"V": "verde", "A": "azul", "R": "rosa"}
def KH(key, nid, cod, bloco, alvo, slide, motivo, itens):
    """IO do Kenhub; se a nota já tem cópia NEBLI viva em outra aula, entra por associação, sem duplicar."""
    vivas = _call("findNotes", query=f'"tag:NEBLI::source::nid-{nid}" -"tag:NEBLI::retirado::*" -"tag:NEBLI::run::{RUN_ID}"')
    if vivas:
        return sh(vivas[0], _CORN[cod[0]], bloco, alvo, slide, motivo + "; a nota já é de outra aula e entra aqui por associação", itens=list(itens))
    return kh("kh-" + key, nid, cod, bloco, alvo, slide, motivo, itens=list(itens))
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: IMG(f"nebli-uc02-an02-{n}.png")
SEM = "busquei em AnKing, MCAT, Histology, AnatoKing, Dope, BlueLink e Kenhub (busca/anking.txt e semantica.jsonl); "
_P28 = (40, 27, 720, 514)   # lâmina 28 sem os créditos de site no alto e embaixo
_EPI = [(70, 116, 128, 140), (70, 440, 128, 464)]  # 'Epiphysis' impresso na figura: coberto para não entregar a resposta


def io(key, nome_en, cor, bloco, pagina, motivo, itens, lines=(), clip=None, title_size=30, remarks="", mask_rects=()):
    motivo = {"verde": "V-pilar", "azul": "A-aula", "rosa": "R-detalhe"}[cor] + ": " + motivo
    d = dict(key=key, kind="slideio", page=pagina, half="full", name=nome_en, remarks=remarks, aponta="estrutura",
             flags={1: {"verde": 3, "azul": 4, "rosa": 5}[cor]}, bloco=bloco, alvo=nome_en, evid=f"Slide {pagina}", motivo=motivo,
             title_size=title_size, itens=list(itens), lines=list(lines))
    if clip: d["clip"] = clip
    if mask_rects: d["mask_rects"] = list(mask_rects)
    return d


def _ossos(pares, cod, slide, itens, motivo):
    return [kh("kh-" + k, nid, cod, ESQ, alvo, slide, motivo, itens=list(itens)) for k, nid, alvo in pares]


EXCLUIDOS = [
 (1488153952378, "AnKing acondroplasia e ossificação endocondral: doença, fora da aula"),
 (1497379898641, "AnKing estrogênio fecha a lâmina epifisial: fisiologia endócrina, que a aula não deu"),
 (1497379005837, "AnKing 'in membranous ossification woven bone is formed directly': as lacunas woven e lamellar são osso primário × secundário, outro assunto: Histologia 07 (revisor único, 15/11); a via membranosa fica pelo card do AnKing dos ossos membranosos e pelo cloze da lâmina 12"),
 (1497378692922, "AnKing osso trançado substituído por lamelar na ossificação endocondral: outro assunto: Histologia 07"),
 (1701438445515, "Histology (e demais cards longos do deck Histology sobre osso: 1701438504608, 1701438763495, 1701436826356, 1701437614432): textos de parágrafo com muitas lacunas, fora do padrão de card curto; o conteúdo entra por Kenhub, AnKing, MCAT e cloze do slide"),
 (1559530942001, "MCAT 'canaliculi link the lacunae': usa a mesma figura do card dos canais de Havers e o verso original erra (osteoblastos viram lacunas); o canalículo entra pelo IO do Kenhub e pelo card do ósteon"),
 (1559497721879, "MCAT 'periosteum is a thin membrane that covers many bones': definição genérica, coberta com mais conteúdo pelo IO do Kenhub e pelos cards das lâminas do periósteo"),
 (1474503465279, "AnKing seios paranasais (rinossinusite, drenagem, epistaxe): clínica e anatomia do nariz, fora da aula"),
 (1496078911270, "AnKing ligamentos cruzados nos côndilos e demais cards com côndilo, epicôndilo e trocânter: anatomia regional e lesões, fora da aula de generalidades"),
 (1792517964962, "segunda nota Kenhub de 'Osso esponjoso' (1792603707151) e de 'Tecido ósseo compacto' (1792603707020): duplicam as da unidade de sistema esquelético já puxadas"),
 (1792603707137, "Kenhub lamelas circunferenciais, intersticiais, endósteo osteonal e medular, linha de cimentação, lacuna de Howship, zonas da cartilagem epifisial: detalhe de histologia, outro assunto: Histologia 07"),
]
FORA_DO_RECORTE = []
ESTRUTURAS_FORA = {
 "Lacuna": "a lacuna do Kenhub local é a do condrócito, na cartilagem; a do osteócito, que a aula dá, está no cloze das células do tecido ósseo",
 "Canal central": "o canal central do ósteon (de Havers) já tem card por outra nota do Kenhub (kh-canal-central); a nota achada pelo gate é outra de mesmo nome",
 "1.ª costela": "citada só na contagem das costelas do material preparatório; o deck traz as costelas em conjunto",
 "Adipócito": "citado só como célula da medula amarela, que tem card; a célula é da Histologia",
 "Cavidade nasal": "aparece só como rótulo na figura do crânio do material preparatório; os ossos que a formam (vômer, etmoide, conchas nasais inferiores) têm card",
 "Septo nasal": "aparece só como rótulo na figura do crânio do material preparatório; os ossos que a formam (vômer, etmoide, conchas nasais inferiores) têm card",
 "Cavidade timpânica": "rótulo da figura de anatomia da orelha do material preparatório, que a aula usa só para mostrar os ossículos; é de outra UC",
 "Cóclea": "rótulo da figura de anatomia da orelha do material preparatório, que a aula usa só para mostrar os ossículos; é de outra UC",
 "Lóbulo auricular": "rótulo da figura de anatomia da orelha do material preparatório, que a aula usa só para mostrar os ossículos; é de outra UC",
 "Músculo temporal": "rótulo da figura de anatomia da orelha do material preparatório, que a aula usa só para mostrar os ossículos; é de outra UC",
 "Nasofaringe": "rótulo da figura de anatomia da orelha do material preparatório, que a aula usa só para mostrar os ossículos; é de outra UC",
 "Nervo coclear": "rótulo da figura de anatomia da orelha do material preparatório, que a aula usa só para mostrar os ossículos; é de outra UC",
 "Nervo vestibular": "rótulo da figura de anatomia da orelha do material preparatório, que a aula usa só para mostrar os ossículos; é de outra UC",
 "Tuba auditiva": "rótulo da figura de anatomia da orelha do material preparatório, que a aula usa só para mostrar os ossículos; é de outra UC",
 "Orelha": "citada como local dos ossículos, que têm card; a orelha é de outra UC",
 "Central": "palavra comum no texto, não a estrutura do Kenhub",
 "Concha nasal média": "parte do osso etmoide; a aula conta só as conchas nasais inferiores, que são ossos próprios",
 "Concha nasal superior": "parte do osso etmoide; a aula conta só as conchas nasais inferiores, que são ossos próprios",
 "Dedos da mão": "região ou termo citado só para situar os ossos; é da Anatomia 01",
 "Membro inferior": "região ou termo citado só para situar os ossos; é da Anatomia 01",
 "Membro superior": "região ou termo citado só para situar os ossos; é da Anatomia 01",
 "Plano mediano": "região ou termo citado só para situar os ossos; é da Anatomia 01",
 "Polegar": "dedo citado no número de falanges, que tem card; o polegar em si é de outra aula",
 "Hálux": "dedo citado no número de falanges, que tem card; o hálux em si é de outra aula",
 "Encéfalo": "citado só como conteúdo do neurocrânio; é da UC07",
 "Eritrócito": "citado só na função hematopoiética; a célula é da Histologia",
 "Fibroblasto": "aparece só numa alternativa de questão; a célula é da Histologia",
 "Medula": "palavra dentro de 'medula óssea', que tem card",
 "Mucosa": "citada só como revestimento dos seios paranasais; é da Histologia",
 "Tecido adiposo": "tecido citado só na lista do osso como órgão; é assunto da Histologia",
 "Tecido conjuntivo": "tecido citado só na lista do osso como órgão; é assunto da Histologia",
 "Tecido conjuntivo denso": "tecido citado só na lista do osso como órgão; é assunto da Histologia",
 "Tecido nervoso": "tecido citado só na lista do osso como órgão; é assunto da Histologia"
}

CARDS = [
 # ---------- A. Esqueleto e funções (lâminas 3–8)
 # ---------- estruturas citadas nas fontes e achadas pelo gate nebli.estruturas (F-20261116-CLAUDE-03)
 KH("seios-paranasais", 1792540111311, "A-aula", TIP, "seios paranasais", 37, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L37"]),
 KH("concha-nasal", 1792540111309, "R-detalhe", ESQ, "concha nasal", 14, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L14"]),
 KH("medula-ossea", 1792603707166, "A-aula", FUN, "medula óssea", 6, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L6"]),
 KH("pericondrio", 1792603707129, "R-detalhe", DES, "pericôndrio", 0, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["Q0191"]),
 KH("cartilagem-hialina", 1792603707021, "A-aula", DES, "cartilagem hialina", 13, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L13"]),
 KH("meato-acustico-interno", 1792591018571, "A-aula", ACI, "meato acústico interno", 50, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L50"]),
 KH("meato-acustico-externo", 1792591018602, "R-detalhe", ACI, "meato acústico externo", 50, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L50"]),
 au("au-sistema-esqueletico", "<b>Sistema esquelético</b>: é formado por ossos e {{c1::cartilagem}}, e o tecido ósseo responde por cerca de {{c1::18%}} do <u>peso corporal</u>.",
    "A-aula", FUN, "composição do sistema esquelético", 4, "lâminas 3 e 4 e roteiro: o que compõe o sistema esquelético",
    extra="Osteology is the study of bones.<br>Cartilage gives resilience where the skeleton needs flexibility, as in joints.",
    itens=["L3", "L4"], lacuna=SEM + "nenhum card dá a composição do sistema esquelético"),
 au("au-funcoes", ORG("<b>Ossos</b>, funções mecânicas:<br><br>- arcabouço dos <u>tecidos moles</u>: {{c1::suporte}}<br>- <u>cavidades</u> em volta dos órgãos: {{c1::proteção}}<br>- <u>alavanca</u> tracionada pelos músculos: {{c2::locomoção}}"),
    "V-pilar", FUN, "funções mecânicas dos ossos", 5, "lâmina 5 e roteiro: funções dos ossos",
    extra="Muscles attach to bones and pull on them, which produces movement.<br>Bones also make blood cells and store calcium.",
    itens=["L5"], lacuna=SEM + "nenhum card reúne as funções mecânicas do osso"),
 K(1559497788132, "A-aula", FUN, "medula vermelha produz as células do sangue", 6, "MCAT: a hematopoese da lâmina 6", origin="MCAT", itens=["L6"]),
 kh("kh-medula-vermelha", 1792603707388, "A-aula", FUN, "medula óssea vermelha", 6, "lâmina 6: onde ocorre a hematopoese", itens=["L6", "M2"]),
 kh("kh-medula-amarela", 1792603707387, "R-detalhe", FUN, "medula óssea amarela", 6, "monitoria: a medula que substitui a vermelha", itens=["M2"]),
 au("au-medula-adulto", "No adulto, a <b>medula óssea vermelha</b> fica nas <u>epífises</u> dos ossos longos e em ossos como esterno, costelas, vértebras e {{c1::quadril}}, e o restante vira medula {{c1::amarela}}.",
    "A-aula", FUN, "onde fica a medula vermelha no adulto", 6, "monitoria: distribuição da medula no adulto",
    extra="Yellow marrow is mostly fat, a store of triglycerides.<br>At birth all marrow is red.", itens=["M2", "L6"],
    lacuna=SEM + "o card do Histology sobre a mudança da medula é um parágrafo longo; nenhum card curto dá a distribuição no adulto"),
 au("au-calcio", "<b>Cálcio</b>: o osso guarda cerca de {{c1::99%}} do total do corpo e o libera <u>conforme a necessidade</u>, junto com o {{c1::fósforo}}.",
    "A-aula", FUN, "reserva mineral", 5, "material complementar: função metabólica do osso",
    extra="This mineral store makes bone a metabolic organ, not only a frame.", itens=["C2"],
    lacuna=SEM + "nenhum card dá a fração do cálcio guardada no osso"),
 au("au-axial-apendicular-numeros", "Dos 206 ossos do adulto, {{c1::80}} são do esqueleto <b>axial</b> e {{c1::126}} do <b>apendicular</b>.",
    "V-pilar", FUN, "80 axiais e 126 apendiculares", 8, "lâminas 8 e 54 e roteiro: divisão do esqueleto",
    extra="Children have more bones, which fuse with age.<br>Sesamoid, accessory and sutural bones can raise the count.", itens=["L8", "L54", "R2"],
    lacuna=SEM + "o MCAT lista o esqueleto axial, mas nenhum card dá os dois números"),
 # ---------- B. Desenvolvimento e ossificação (9–17)
 au("au-origem", "<b>Esqueleto</b>, origem embrionária: o mesoderma <u>paraxial</u> (somitos) forma a maior parte dos ossos {{c1::axiais}}, e o mesoderma <u>lateral</u> forma os ossos dos {{c1::membros}}.",
    "A-aula", DES, "origem embrionária dos ossos", 9, "lâminas 9 e 14 e roteiro: origens embrionárias",
    extra="In the skull, the face and the frontal region come from the neural crest." + FIG("craniofacial"), itens=["L9", "L14"],
    lacuna=SEM + "nenhum card liga mesoderma paraxial e lateral aos ossos axiais e dos membros"),
 kh("kh-ossif-intramembranosa", 1792603707169, "A-aula", DES, "ossificação intramembranosa", 12, "lâmina 12", itens=["L12"]),
 K(1497378973098, "V-hy", DES, "ossos de ossificação membranosa: calvária, clavícula e face", 12, "AnKing: quais ossos se formam por via membranosa (lâminas 12 e 14, roteiro)", itens=["L12", "L14", "R1", "PV1"]),
 au("au-intramembranosa", "Na <b>ossificação intramembranosa</b>, células {{c1::mesenquimais}} viram osteoblastos <u>diretamente</u>, sem molde de cartilagem, e secretam o {{c1::osteoide}} que calcifica.",
    "A-aula", DES, "sequência da ossificação intramembranosa", 12, "lâmina 12: as etapas da figura",
    extra="Trapped osteoblasts become osteocytes, trabeculae appear and the periosteum forms around them." + FIG("ossif-intramembranosa"), itens=["L12", "C1"],
    lacuna="o AnKing diz que o osso se forma direto; falta a sequência da lâmina (mesênquima, osteoblasto, osteoide)"),
 kh("kh-ossif-endocondral", 1792603707119, "A-aula", DES, "ossificação endocondral", 13, "lâmina 13", itens=["L13"]),
 K(1497378575778, "V-hy", DES, "ossos de ossificação endocondral", 13, "AnKing: quais ossos se formam por via endocondral (lâmina 13, roteiro e q-0203)", itens=["L13", "R1", "Q0203"]),
 K(1497378642558, "A-step", DES, "endocondral: molde de cartilagem hialina", 13, "AnKing: o molde da via endocondral", itens=["L13"]),
 au("au-endocondral-centros", "Na <b>ossificação endocondral</b>, o centro <u>primário</u> surge na {{c1::diáfise}} e os centros <u>secundários</u> surgem nas {{c1::epífises}}.",
    "V-pilar", DES, "centros de ossificação primário e secundários", 13, "lâmina 13 e Moore: onde surge cada centro",
    extra="A periosteal bone collar forms first around the shaft.<br>Between them the epiphyseal plate keeps the bone growing in length." + FIG("ossif-endocondral"),
    itens=["L13", "MO1"], lacuna="o AnKing dá o molde de cartilagem; falta onde surge cada centro de ossificação"),
 kh("kh-placa-epifisaria", 1792603707121, "A-aula", DES, "lâmina (placa) epifisial", 13, "lâminas 13 e 29", itens=["L13", "L29"]),
 au("au-sinostose", "A fusão óssea entre diáfise e epífise, que fecha a <b>lâmina epifisial</b>, é uma {{c1::sinostose}} e deixa a {{c1::linha epifisial}}.",
    "A-aula", DES, "sinostose e linha epifisial", 13, "roteiro (o que significa sinostose) e Moore",
    extra="Once the plate is replaced by bone, growth in length stops.", itens=["R3", "MO1", "R2"],
    lacuna=SEM + "nenhum card define sinostose"),
 au("au-feto", "No <b>feto de 12 semanas</b>, a calvária já mostra ossificação {{c1::intramembranosa}}, e os ossos longos têm a diáfise calcificada com as <u>extremidades</u> ainda de {{c1::cartilagem}}.",
    "R-detalhe", DES, "esqueleto fetal de 12 semanas", 15, "lâmina 15: a figura do feto corado",
    extra="That is why elbow, wrist, knee and ankle look translucent." + FIG("feto"), itens=["L15"],
    lacuna=SEM + "nenhum card usa o esqueleto fetal para mostrar as duas ossificações"),
 au("au-orgao", "<b>Osso como órgão</b>: além do tecido ósseo, reúne cartilagem, tecido adiposo, nervos, vasos e tecido {{c1::hematopoiético}}.",
    "A-aula", DES, "o osso é um órgão", 16, "lâmina 16: tecidos que compõem o osso",
    extra="That is why bone hurts, bleeds and heals.", itens=["L16"], lacuna=SEM + "nenhum card trata o osso como órgão"),
 kh("kh-osteoblasto", 1792603707147, "A-aula", DES, "osteoblasto", 16, "material complementar: células do tecido ósseo", itens=["C1"]),
 K(1497379370911, "V-hy", DES, "osteoblastos vêm de células mesenquimais do periósteo", 16, "AnKing: origem do osteoblasto (liga com a lâmina osteogênica do periósteo)", itens=["C1", "L24"]),
 kh("kh-osteoide", 1792603707148, "R-detalhe", DES, "osteoide", 16, "material complementar: matriz orgânica não mineralizada", itens=["C1"]),
 kh("kh-osteocito", 1792603707141, "A-aula", DES, "osteócito", 16, "material complementar e lâmina 20", itens=["C1", "L20"]),
 kh("kh-osteoclasto", 1792603707139, "A-aula", DES, "osteoclasto", 16, "material complementar: célula que reabsorve", itens=["C1"]),
 au("au-celulas", ORG("<b>Células do tecido ósseo</b>:<br><br>- <u>secreta</u> a matriz orgânica: {{c1::osteoblasto}}<br>- <u>mantém</u> a matriz, preso em lacunas: {{c1::osteócito}}<br>- <u>reabsorve</u> a matriz: {{c2::osteoclasto}}"),
    "A-aula", DES, "três células do tecido ósseo", 16, "material complementar: o que cada célula faz",
    extra="Formation and resorption in balance are bone remodeling.<br>Osteocytes are about 95% of bone cells.", itens=["C1"],
    lacuna="os IO do Kenhub identificam cada célula; falta o card que as compara pela função"),
 au("au-massa-ossea", ORG("<b>Massa óssea</b> fora do normal:<br><br>- <u>reduzida</u>, grau leve: {{c1::osteopenia}}<br>- <u>reduzida</u>, com osso frágil: {{c1::osteoporose}}<br>- <u>aumentada</u>, osso denso demais: {{c2::osteopetrose}}"),
    "R-detalhe", DES, "osteopenia, osteoporose e osteopetrose", 17, "lâmina 17: grau de mineralização",
    extra="Bone mass follows the balance of remodeling, which changes with age, hormones and glucocorticoids.", itens=["L17"],
    lacuna="os cards do AnKing sobre osteoporose e osteopetrose são de doença e tratamento; a lâmina só pede o sentido de cada termo"),
 # ---------- C. Arquitetura e superfícies (19–25)
 kh("kh-osso-compacto", 1792517964961, "V-pilar", ARQ, "osso cortical (compacto)", 19, "lâmina 19", itens=["L19"]),
 K(1559497480992, "A-aula", ARQ, "osso compacto = cortical", 19, "MCAT: sinônimos e papel do osso compacto", origin="MCAT", itens=["L19"]),
 kh("kh-osteon", 1792603707143, "A-aula", ARQ, "ósteon", 20, "lâmina 20", itens=["L20"]),
 K(1559529270761, "A-aula", ARQ, "ósteon é a unidade do osso compacto", 20, "MCAT: o que é o ósteon", origin="MCAT", itens=["L20"]),
 kh("kh-lamelas-concentricas", 1792603707138, "A-aula", ARQ, "lamelas concêntricas", 20, "lâmina 20", itens=["L20"]),
 kh("kh-canal-central", 1792603707140, "A-aula", ARQ, "canal central (de Havers)", 20, "lâmina 20", itens=["L20"]),
 K(1559530027775, "A-aula", ARQ, "canais de Havers levam vasos e nervos", 20, "MCAT: o que passa no canal central", origin="MCAT", itens=["L20"]),
 kh("kh-canaliculo", 1792603707136, "R-detalhe", ARQ, "canalículo ósseo", 20, "lâmina 20", itens=["L20"]),
 kh("kh-canal-volkmann", 1792603707146, "A-aula", ARQ, "canal perfurante (de Volkmann)", 20, "lâmina 20", itens=["L20"]),
 au("au-osteon", "<b>Ósteon</b>: lamelas {{c1::concêntricas}} em volta do canal central, e os canais centrais vizinhos se ligam por canais {{c1::perfurantes}} (de Volkmann).",
    "A-aula", ARQ, "organização do ósteon", 20, "lâmina 20: a relação entre as partes do ósteon",
    extra="Osteocytes sit in lacunae between the lamellae and reach each other through canaliculi." + FIG("osteon"), itens=["L20"],
    lacuna="Kenhub e MCAT nomeiam cada parte; falta o card que monta o ósteon inteiro, com a figura da lâmina"),
 kh("kh-txt-sharpey", 1792603707437, "R-detalhe", ARQ, "fibras perfurantes (de Sharpey)", 20, "cloze do Kenhub sobre as fibras que prendem o periósteo", itens=["PV2"],
    fields_override={"Text": "Os feixes de colágeno que ancoram o <b>periósteo</b> ao <u>osso</u> são as fibras {{c1::perfurantes}} (de Sharpey).", "Extra": "Tendons and ligaments insert into the periosteum and, through these fibers, into the bone."}),
 kh("kh-osso-esponjoso", 1792517964962, "V-pilar", ARQ, "osso esponjoso (trabecular)", 21, "lâmina 21", itens=["L21"]),
 K(1559497625436, "A-aula", ARQ, "osso esponjoso = trabecular", 21, "MCAT: sinônimos e localização do osso esponjoso", origin="MCAT", itens=["L21"]),
 kh("kh-trabecula", 1792603707144, "R-detalhe", ARQ, "trabécula óssea", 21, "lâmina 21", itens=["L21"]),
 au("au-cortical-esponjoso", "<b>Osso cortical</b> forma a superfície, e o osso {{c1::esponjoso}} fica no <u>interior</u>, em trabéculas preenchidas por {{c1::medula}}.",
    "V-pilar", ARQ, "cortical por fora, esponjoso por dentro", 21, "lâminas 19 e 21, roteiro e P3 (pouco trabecular na diáfise)",
    extra="The shaft of a long bone has little or no trabecular bone.<br>Under the microscope both are the same tissue.", itens=["L19", "L21", "PV3"],
    lacuna="o MCAT define cada um separado; falta a relação espacial entre os dois e o ponto da prova sobre a diáfise"),
 au("au-superficies", ORG("<b>Superfícies do osso</b>:<br><br>- <u>externa</u>, sobre o osso cortical: {{c1::periósteo}}<br>- <u>interna</u>, sobre o osso esponjoso: {{c1::endósteo}}<br>- nas <u>articulações</u>, hialina e avascular: {{c2::cartilagem articular}}"),
    "V-pilar", ARQ, "três superfícies ósseas", 22, "lâminas 22 a 24, roteiro e q-0191",
    extra="Periosteum and endosteum are both osteogenic.<br>The endosteum is discontinuous and also lines the Haversian canals." + FIG("superficies"),
    itens=["L22", "L23", "Q0191"], lacuna="o Kenhub identifica periósteo e endósteo; falta o card que reúne as três superfícies"),
 kh("kh-endosteo", 1792603707145, "A-aula", ARQ, "endósteo", 23, "lâmina 23", itens=["L23"]),
 kh("kh-periosteo", 1792603707102, "V-pilar", ARQ, "periósteo", 24, "lâmina 24 e q-0191", itens=["L24", "Q0191"]),
 kh("kh-periosteo-fibrosa", 1792603707159, "A-aula", ARQ, "lâmina fibrosa do periósteo", 24, "lâmina 24", itens=["L24"]),
 kh("kh-periosteo-osteogenica", 1792603707160, "A-aula", ARQ, "lâmina osteogênica do periósteo", 24, "lâmina 24", itens=["L24"]),
 au("au-periosteo-funcoes", ORG("<b>Periósteo</b>, funções:<br><br>- crescimento em <u>espessura</u>: {{c1::aposicional}}<br>- fixação de {{c2::tendões}} e ligamentos<br>- reparo de {{c2::fraturas}}"),
    "V-pilar", ARQ, "funções do periósteo", 24, "lâmina 24, roteiro, q-0191 e P3 (tendões se fixam ao periósteo)",
    extra="It also brings vessels and nerves to the bone, which is why it is so sensitive.", itens=["L24", "PV2", "Q0191"],
    lacuna="o AnKing só dá a origem do osteoblasto no periósteo; faltam as funções da lâmina"),
 au("au-aposicional", "No <b>crescimento aposicional</b>, osteoblastos do periósteo depositam osso <u>por fora</u> enquanto {{c1::osteoclastos}} reabsorvem <u>por dentro</u>, alargando a {{c1::cavidade medular}}.",
    "A-aula", ARQ, "mecanismo do crescimento aposicional", 25, "lâmina 25: como o osso engrossa",
    extra="So the bone gets thicker without getting much heavier." + FIG("aposicional"), itens=["L25"],
    lacuna=SEM + "nenhum card explica o crescimento em espessura"),
 # ---------- D. Tipos de ossos (27–42)
 au("au-morfologia", ORG("<b>Ossos</b>, tipos pela morfologia:<br><br>- <u>comprimento</u> maior que a largura: {{c1::longo}}<br>- as três medidas <u>parecidas</u>: {{c1::curto}}<br>- <u>fino</u>, duas lâminas corticais: {{c2::plano}}<br>- forma <u>complexa</u>: {{c2::irregular}}<br>- <u>cavidade com ar</u>: {{c3::pneumático}}"),
    "V-pilar", TIP, "classificação pela morfologia", 27, "lâminas 27 a 37, roteiro e q-0203",
    extra="Short bones are mostly spongy bone. Flat bones protect.", itens=["L27", "L30", "L31", "L34", "L37", "Q0203", "MO2"],
    lacuna=SEM + "nenhum card classifica os ossos pela forma"),
 kh("kh-cavidade-medular", 1792603707149, "A-aula", TIP, "cavidade (canal) medular", 28, "lâmina 28", itens=["L28"]),
 au("au-osso-longo-partes", "Um <b>osso longo</b> típico tem duas epífises, duas {{c1::metáfises}} e uma {{c1::diáfise}}, onde fica o <u>canal medular</u>.",
    "V-pilar", TIP, "partes do osso longo", 28, "lâmina 28 e monitoria: partes do osso longo",
    extra="The clavicle is a long bone without a medullary cavity." + IMG("khatlas-3469-en.jpg"), itens=["L28", "M1"],
    lacuna="os IO identificam cada parte; falta o card que as conta e as põe em relação, com a figura de várias setas"),
 au("au-idade-ossea", "Na radiografia de quem ainda cresce, a <b>lâmina epifisial</b> aparece como uma faixa {{c1::escura}} entre epífise e metáfise, porque ainda é de {{c1::cartilagem}}.",
    "R-detalhe", TIP, "idade óssea na radiografia", 29, "lâmina 29: mão em crescimento × adulta",
    extra="When it closes, only the epiphyseal line remains.<br>Comparing the hand with standards gives the bone age." + FIG("idade-ossea"), itens=["L29"],
    lacuna=SEM + "nenhum card mostra a lâmina epifisial na radiografia"),
 kh("kh-diploe", 1792591018520, "A-aula", TIP, "díploe", 32, "lâmina 32", itens=["L32"]),
 au("au-sesamoide", "<b>Ossos sesamoides</b> se desenvolvem dentro de {{c1::tendões}} e os protegem do <u>atrito</u>, e o maior deles é a {{c1::patela}}.",
    "A-aula", TIP, "ossos sesamoides", 35, "lâminas 35 e 36, roteiro e Moore",
    extra="They also change the angle of the tendon, improving its leverage.<br>Their number varies in hands and feet." + FIG("sesamoides"), itens=["L35", "L36", "MO2"],
    lacuna="a busca por sesamoid só traz cards clínicos"),
 au("au-pneumaticos", "<b>Ossos pneumáticos</b> do crânio, com seios paranasais: frontal, maxila, {{c1::etmoide}} e {{c1::esfenoide}}.",
    "A-aula", TIP, "ossos pneumáticos", 37, "lâminas 37 a 39 e roteiro",
    extra="The air cavities are lined by mucosa.<br>The temporal bone is also pneumatic." + FIG("seios"), itens=["L37", "L39"],
    lacuna="os cards de seios paranasais do AnKing são de sinusite e drenagem; falta a lista dos ossos pneumáticos"),
 kh("kh-seio-frontal", 1792591018572, "R-detalhe", TIP, "seio frontal", 37, "lâmina 37", itens=["L37"]),
 kh("kh-seio-maxilar", 1792601429279, "R-detalhe", TIP, "seio maxilar", 37, "lâminas 37 e 38", itens=["L37", "L38"]),
 kh("kh-celulas-etmoidais", 1792591018585, "R-detalhe", TIP, "células etmoidais", 37, "lâmina 37", itens=["L37"]),
 kh("kh-seio-esfenoidal", 1792591018578, "R-detalhe", TIP, "seio esfenoidal", 37, "lâmina 37", itens=["L37"]),
 au("au-localizacao", ORG("<b>Ossos fora do padrão</b>, pela origem:<br><br>- dentro de um <u>tendão</u>: {{c1::sesamoide}}<br>- <u>tecido mole</u> que ossificou: {{c1::heterotópico}}<br>- centro de ossificação extra que <u>não se fundiu</u>: {{c2::acessório}}<br>- dentro de uma <u>sutura</u> do crânio: {{c2::sutural}}"),
    "A-aula", TIP, "classificação pela localização", 40, "lâminas 35 e 40 a 42 e roteiro",
    extra="Accessory = supernumerary. Sutural = Wormian.<br>These bones can raise the total above 206." + FIG("sutural"), itens=["L35", "L40", "L41", "L42", "R2"],
    lacuna=SEM + "nenhum card classifica os ossos pela localização"),
 # ---------- E. Vascularização e inervação (44–47)
 au("au-nutricia", "A <b>artéria nutrícia</b> entra no osso longo pelo {{c1::forame nutrício}}, na {{c1::diáfise}}.",
    "V-pilar", VAS, "forame nutrício na diáfise", 44, "lâmina 44 e P3 da turma 108 (canal nutrício leva o feixe para a diáfise)",
    extra="It supplies the marrow and the inner part of the compact bone." + FIG("nutricio"), itens=["L44", "PV4"],
    lacuna="a busca por nutrient artery não traz card de osso"),
 au("au-vasos", ORG("<b>Osso longo</b>, vasos e nervos por região:<br><br>- <u>diáfise</u>, pelo forame nutrício: {{c1::nutrícios}}<br>- <u>extremidades</u>: {{c1::epifisiais}} e metafisiais<br>- <u>superfície</u> externa: {{c2::periosteais}}"),
    "A-aula", VAS, "grupos de vasos e nervos do osso", 47, "lâmina 47: os quatro feixes",
    extra="Artery, vein and nerve travel together in each group." + FIG("vascularizacao"), itens=["L47"],
    lacuna=SEM + "nenhum card reúne os grupos de vasos do osso longo"),
 kh("kh-vasos-periosteais", 1792603707154, "R-detalhe", VAS, "artéria e veia periosteais", 47, "lâmina 47", itens=["L47"]),
 # ---------- F. Acidentes ósseos (49–52)
 au("au-acidentes-def", "<b>Acidentes ósseos</b> surgem onde o osso responde a forças e onde se fixam os {{c1::tendões}}, que ligam <u>músculo a osso</u>, e os {{c1::ligamentos}}, que ligam <u>osso a osso</u>.",
    "A-aula", ACI, "o que são acidentes ósseos", 49, "lâmina 49 e roteiro: ancoragem dos sistemas muscular e articular",
    extra="They are more marked in adults, because they respond to load." + FIG("tendao-ligamento"), itens=["L49"],
    lacuna=SEM + "nenhum card define acidente ósseo"),
 au("au-orificios", ORG("<b>Acidentes ósseos</b>, orifícios:<br><br>- <u>abertura</u> que atravessa o osso: {{c1::forame}}<br>- <u>fenda</u> estreita entre ossos: {{c1::fissura}}<br>- orifício em forma de <u>tubo</u>: {{c2::meato}}"),
    "A-aula", ACI, "forame, fissura e meato", 50, "lâmina 50 e roteiro: depressões e orifícios",
    extra="All of them let vessels, nerves or ligaments pass.", itens=["L50"], lacuna=SEM + "nenhum card define os orifícios ósseos"),
 au("au-depressoes", ORG("<b>Acidentes ósseos</b>, depressões:<br><br>- depressão <u>rasa</u>: {{c1::fossa}}<br>- <u>canaleta</u> para vaso ou tendão: {{c1::sulco}}<br>- <u>entalhe</u> na margem do osso: {{c2::incisura}}"),
    "A-aula", ACI, "fossa, sulco e incisura", 50, "lâmina 50 e roteiro: depressões e orifícios",
    extra="A groove follows the path of the structure that lies in it.", itens=["L50"], lacuna=SEM + "nenhum card define as depressões ósseas"),
 au("au-processos-articulares", ORG("<b>Acidentes ósseos</b>, saliências que articulam:<br><br>- arredondado, <u>em pares</u>: {{c1::côndilo}}<br>- grande e redonda, <u>sobre um colo</u>: {{c1::cabeça}}<br>- articular, redondo e <u>pequeno</u>: {{c2::capítulo}}<br>- face <u>plana e lisa</u>: {{c2::fóvea}}"),
    "A-aula", ACI, "processos que formam articulações", 51, "lâmina 51 e roteiro",
    extra="Articular surfaces are smooth because cartilage covers them.", itens=["L51"], lacuna=SEM + "os cards com côndilo do AnKing são de ligamentos e fraturas; nenhum define os processos"),
 au("au-processos-fixacao", ORG("<b>Acidentes ósseos</b>, saliências de fixação:<br><br>- logo <u>acima do côndilo</u>: {{c1::epicôndilo}}<br>- projeção <u>muito grande</u>: {{c1::trocânter}}<br>- superfície <u>rugosa</u>: {{c2::tuberosidade}}<br>- <u>pequeno</u> e arredondado: {{c2::tubérculo}}"),
    "A-aula", ACI, "epicôndilo, trocânter, tuberosidade e tubérculo", 52, "lâmina 52 e roteiro",
    extra="Rough surfaces mark where tendons and ligaments pull on the bone.", itens=["L52"], lacuna=SEM + "nenhum card define os processos de fixação"),
 au("au-processos-lineares", ORG("<b>Acidentes ósseos</b>, saliências alongadas ou pontudas:<br><br>- elevação alongada e <u>proeminente</u>: {{c1::crista}}<br>- elevação linear <u>pouco saliente</u>: {{c1::linha}}<br>- em forma de <u>espinho</u>: {{c2::espinha}}<br>- em forma de <u>roda</u> ou roldana: {{c2::tróclea}}"),
    "A-aula", ACI, "crista, linha, espinha e tróclea", 52, "lâmina 52 e roteiro",
    extra="Trochlea means pulley: it guides a tendon or another bone.", itens=["L52"], lacuna=SEM + "nenhum card define esses acidentes"),
 # ---------- G. Organização do esqueleto (54–55 e material preparatório)
 K(1559497268203, "A-aula", ESQ, "componentes do esqueleto axial", 54, "MCAT: o que compõe o esqueleto axial", origin="MCAT", itens=["L54"]),
 # ---------- classificações e estruturas que faltavam (F-20261116-CLAUDE-05 e terceira passada do revisor)
 au("au-acidentes-grupos", ORG("<b>Acidentes ósseos</b>, dois grupos:<br><br>- dão <u>passagem</u> a vasos, nervos e tendões: {{c1::depressões}} e orifícios<br>- formam <u>articulações</u> ou pontos de fixação: {{c1::processos}}"),
    "A-aula", ACI, "os dois grupos de acidentes ósseos", 50, "lâminas 50 a 52 (falta apontada pelo revisor)", extra="Fissure, foramen, fossa, groove, meatus and notch belong to the first group<br>Processes either articulate (condyle, head, capitulum, fovea) or anchor tendons and ligaments", itens=["L50", "L51"], lacuna=SEM + "nenhum card dá esta lista da aula de ossos"),
 au("au-hormonios-osso", ORG("<b>Tecido ósseo</b>, hormônios:<br><br>- célula que <u>secreta</u> a matriz libera lipocalina-2 e: {{c1::osteocalcina}}<br>- célula <u>presa na matriz</u> libera esclerostina e: {{c1::FGF23}}"),
    "R-detalhe", FUN, "função endócrina do osso", 16, "lâmina 16 (secreção de hormônios) e material complementar, páginas 4 a 8 (falta apontada pelo revisor)", extra="FGF23 (fibroblast growth factor 23) controls phosphate balance and osteocalcin acts on energy metabolism<br>Sclerostin and lipocalin-2 link bone to glucose metabolism", itens=["L16"], lacuna=SEM + "nenhum card dá esta lista da aula de ossos"),
 au("au-orbita", "<b>Órbita</b>: é formada por sete ossos, que são frontal, esfenoide, etmoide, lacrimal, maxila, {{c1::zigomático}} e {{c1::palatino}}.",
    "R-detalhe", ESQ, "os sete ossos da órbita", 55, "material preparatório, página 19 (falta apontada pelo revisor)", extra="Each of them also has its own identification card in this deck<br>The palatine contributes only a small process at the back of the floor", itens=["P6", "P7"], lacuna=SEM + "nenhum card dá esta lista da aula de ossos"),
 KH("processo-estiloide-temporal", 1792591018502, "R-detalhe", ACI, "processo estiloide do temporal", 52, "acidente ósseo nomeado no material preparatório (terceira passada do revisor)", ["L52"]),
 KH("processo-mastoide", 1792591018503, "R-detalhe", ACI, "processo mastoide do temporal", 52, "acidente ósseo nomeado no material preparatório (terceira passada do revisor)", ["L52"]),
 KH("fossa-mandibular", 1792591018546, "R-detalhe", ACI, "fossa mandibular do temporal", 50, "acidente ósseo nomeado no material preparatório (terceira passada do revisor)", ["L50"]),
 KH("processo-pterigoideo", 1792591018512, "R-detalhe", ACI, "processo pterigóideo do esfenoide", 52, "acidente ósseo nomeado no material preparatório (terceira passada do revisor)", ["L52"]),
 KH("espinha-nasal-anterior", 1792591018487, "R-detalhe", ACI, "espinha nasal anterior da maxila", 52, "acidente ósseo nomeado no material preparatório (terceira passada do revisor)", ["L52"]),
 KH("protuberancia-occipital-externa", 1792517964900, "A-aula", ACI, "protuberância occipital externa", 52, "lâmina 52: exemplo de protuberância (terceira passada do revisor)", ["L52"]),
 KH("processo-espinhoso", 1792571968662, "A-aula", ACI, "processo espinhoso da vértebra", 52, "lâmina 52: exemplo de processo (terceira passada do revisor)", ["L52"]),
 au("au-apendicular", "<b>Esqueleto apendicular</b>: reúne os ossos dos <u>membros</u> e os dois {{c1::cíngulos}}, que os prendem ao esqueleto axial.",
    "V-pilar", ESQ, "componentes do esqueleto apendicular", 54, "lâmina 54 e roteiro",
    extra="Upper limb: 64 bones. Lower limb: 62 bones.", itens=["L54", "P1", "P3", "Q0202"], lacuna="o MCAT cobre o axial; falta o apendicular com os cíngulos"),
 au("au-cingulos", ORG("<b>Cíngulos</b>, ossos de cada um:<br><br>- <u>escapular</u>: {{c1::clavícula}} e {{c1::escápula}}<br>- <u>pélvico</u>: os dois {{c2::ossos do quadril}}"),
    "V-pilar", ESQ, "ossos dos cíngulos", 55, "lâmina 55, q-0202 e monitoria",
    extra="The pelvic girdle is not the bony pelvis, which also includes the sacrum and coccyx.<br>The clavicle is the only bony link between upper limb and trunk." + FIG("cingulos"),
    itens=["L55", "Q0202", "M3"], lacuna="o Kenhub identifica cada osso; falta o card que diz quais formam cada cíngulo"),
 *_ossos([("cranio", 1792517964965, "crânio"), ("coluna-vertebral", 1792517964964, "coluna vertebral"), ("vertebras-cervicais", 1792517964968, "vértebras cervicais"),
          ("vertebras-toracicas", 1792517964969, "vértebras torácicas"), ("vertebras-lombares", 1792517964970, "vértebras lombares"), ("sacro", 1792517964971, "sacro"),
          ("coccix", 1792517964972, "cóccix"), ("costelas", 1792517964963, "costelas"), ("esterno", 1792517964871, "esterno")],
         "A-aula", 54, ["L54", "P9"], "material preparatório: ossos do esqueleto axial"),
 au("au-coluna", ORG("<b>Coluna vertebral</b>, vértebras por região:<br><br>- <u>cervicais</u>: {{c1::7}}<br>- <u>torácicas</u>: {{c1::12}}<br>- <u>lombares</u>: {{c1::5}}"),
    "A-aula", ESQ, "número de vértebras por região", 54, "material preparatório: coluna, costelas e esterno",
    extra="The sacrum is 5 fused vertebrae and the coccyx about 4: 33 vertebrae in 26 bones.<br>There are 12 pairs of ribs, one for each thoracic vertebra.", itens=["P9"],
    lacuna=SEM + "nenhum card dá o número de vértebras por região em português"),
 *_ossos([("neurocranio", 1792517964966, "neurocrânio"), ("frontal", 1792591018387, "osso frontal"), ("parietal", 1792591018391, "osso parietal"),
          ("temporal", 1792591018385, "osso temporal"), ("occipital", 1792591018392, "osso occipital"), ("esfenoide", 1792591018394, "osso esfenoide"),
          ("etmoide", 1792591018393, "osso etmoide")], "A-aula", 54, ["P6"], "material preparatório: ossos do neurocrânio"),
 au("au-cranio-numeros", "<b>Neurocrânio</b>: tem {{c1::8}} ossos e aloja o <u>encéfalo</u>, e o <b>viscerocrânio</b> tem {{c1::14}} ossos e forma a <u>face</u>.",
    "A-aula", ESQ, "8 ossos do neurocrânio e 14 da face", 54, "material preparatório: neurocrânio e viscerocrânio",
    extra="Paired in the neurocranium: temporal and parietal bones.<br>Unpaired in the face: mandible and vomer.", itens=["P6", "P7"],
    lacuna=SEM + "nenhum card dá a contagem dos ossos do crânio"),
 *_ossos([("viscerocranio", 1792517964967, "viscerocrânio"), ("mandibula", 1792591018390, "mandíbula"), ("maxila", 1792591018388, "maxila"),
          ("zigomatico", 1792591018386, "osso zigomático"), ("palatino", 1792591018397, "osso palatino"), ("nasal", 1792591018389, "osso nasal"),
          ("concha-nasal-inferior", 1792591018396, "concha nasal inferior"), ("lacrimal", 1792591018398, "osso lacrimal"), ("vomer", 1792591018395, "vômer")],
         "A-aula", 54, ["P7"], "material preparatório: ossos do viscerocrânio"),
 *_ossos([("martelo", 1792601429359, "martelo"), ("bigorna", 1792601429360, "bigorna"), ("estribo", 1792601429362, "estribo"), ("hioide", 1792601429469, "osso hioide")],
         "R-detalhe", 54, ["P8"], "material preparatório: ossículos da orelha e hioide"),
 au("au-hioide", "Entre os <b>ossos do corpo</b>, o único que <u>não se articula</u> com nenhum outro é o {{c1::hioide}}.",
    "A-aula", ESQ, "hioide não se articula com outro osso", 54, "material preparatório",
    extra="It hangs in the neck from muscles and ligaments.<br>The ear ossicles are the malleus, incus and stapes.", itens=["P8"],
    lacuna=SEM + "nenhum card traz essa particularidade do hioide"),
 *_ossos([("clavicula", 1792517964869, "clavícula"), ("escapula", 1792517964973, "escápula"), ("umero", 1792517964974, "úmero"), ("radio", 1792517964975, "rádio"),
          ("ulna", 1792517964976, "ulna"), ("ossos-do-carpo", 1792517964977, "ossos do carpo")], "A-aula", 55, ["P1"], "material preparatório: ossos do membro superior"),
 au("au-radio-tibia", "Na posição anatômica, o <b>rádio</b> é o osso {{c1::lateral}} do antebraço, e a <b>tíbia</b> é o osso {{c1::medial}} da perna.",
    "A-aula", ESQ, "rádio lateral, tíbia medial", 55, "material preparatório: 'o rádio é sempre lateral', 'a tíbia é sempre medial'",
    extra="So the ulna is medial and the fibula lateral.<br>The thumb is the lateral digit of the hand and the hallux the medial one of the foot.", itens=["P1", "P3", "P5"],
    lacuna=SEM + "nenhum card dá a posição relativa dos ossos do antebraço e da perna"),
 au("au-carpo", ORG("<b>Ossos do carpo</b>, de lateral para medial:<br><br>- fileira <u>proximal</u>: escafoide, {{c1::semilunar}}, piramidal e {{c1::pisiforme}}<br>- fileira <u>distal</u>: trapézio, {{c2::trapezoide}}, capitato e {{c2::hamato}}"),
    "A-aula", ESQ, "duas fileiras do carpo", 55, "material preparatório: ossos do carpo",
    extra="Eight short bones in two rows of four." + IMG("khatlas-301-en.jpg"), itens=["P2"],
    lacuna="os IO do Kenhub identificam cada osso; falta o card que os ordena nas duas fileiras, com a figura de várias setas"),
 *_ossos([("escafoide", 1792540111481, "osso escafoide"), ("semilunar", 1792540111482, "osso semilunar"), ("piramidal", 1792540111483, "osso piramidal"),
          ("pisiforme", 1792540111484, "osso pisiforme"), ("trapezio", 1792540111485, "osso trapézio"), ("trapezoide", 1792540111486, "osso trapezoide"),
          ("capitato", 1792540111487, "osso capitato"), ("hamato", 1792540111488, "osso hamato")], "R-detalhe", 55, ["P2"], "material preparatório: ossos do carpo"),
 *_ossos([("metacarpais", 1792540111480, "ossos metacarpais"), ("falanges-mao", 1792517964979, "falanges da mão")], "A-aula", 55, ["P1"], "material preparatório: mão"),
 au("au-falanges", "<b>Polegar</b> e hálux têm só {{c1::duas}} falanges, e os outros dedos têm <u>três</u>.",
    "R-detalhe", ESQ, "número de falanges", 55, "material preparatório: 14 falanges em cada mão e pé",
    extra="Proximal and distal only, with no middle phalanx: 14 phalanges per hand or foot.", itens=["P5", "P1", "P3"],
    lacuna=SEM + "nenhum card dá o número de falanges"),
 *_ossos([("osso-do-quadril", 1792540111864, "osso do quadril"), ("femur", 1792517964980, "fêmur"), ("patela", 1792517964895, "patela"), ("tibia", 1792517964982, "tíbia"),
          ("fibula", 1792517964981, "fíbula"), ("ossos-do-tarso", 1792540111879, "ossos do tarso")], "A-aula", 55, ["P3"], "material preparatório: ossos do membro inferior"),
 au("au-tarso", "<b>Ossos do tarso</b>, sete ao todo: tálus, {{c1::calcâneo}}, navicular, {{c1::cuboide}} e os três <u>cuneiformes</u>.",
    "A-aula", ESQ, "sete ossos do tarso", 55, "material preparatório: ossos do tarso",
    extra="Cuneiforms: medial, intermediate and lateral. The calcaneus is the heel bone." + IMG("khatlas-807-en.jpg"), itens=["P4"],
    lacuna="os IO do Kenhub identificam cada osso; falta o card que os reúne, com a figura de várias setas"),
 *_ossos([("talus", 1792540111873, "tálus"), ("calcaneo", 1792517964924, "calcâneo"), ("navicular", 1792540111875, "osso navicular"), ("cuboide", 1792540111874, "osso cuboide"),
          ("cuneiforme-medial", 1792540111876, "cuneiforme medial"), ("cuneiforme-intermedio", 1792540111877, "cuneiforme intermédio"),
          ("cuneiforme-lateral", 1792540111878, "cuneiforme lateral")], "R-detalhe", 55, ["P4"], "material preparatório: ossos do tarso"),
 *_ossos([("metatarsais", 1792517964978, "ossos metatarsais"), ("falanges-pe", 1792540111881, "falanges do pé")], "A-aula", 55, ["P3"], "material preparatório: pé"),
 # ---------- faltas de completude apontadas pelo revisor único (15/11)
 au("au-crista-neural", "<b>Viscerocrânio</b> e osso <b>frontal</b> derivam da {{c1::crista neural}}, e o <u>parietal</u> e o <u>occipital</u>, do {{c1::mesoderma}}.",
    "A-aula", DES, "origem embrionária dos ossos do crânio", 14, "lâmina 14: crista neural × mesoderma no crânio",
    extra="The calvaria ossifies by the intramembranous route and the skull base by the endochondral route." + FIG("craniofacial"), itens=["L14"],
    lacuna="os cards do AnKing dão a via de ossificação da calvária e da base do crânio; falta a origem embrionária da lâmina 14"),
 au("au-clavicula", "<b>Clavícula</b>: osso do esqueleto apendicular que ossifica em grande parte por via {{c1::intramembranosa}}, ao contrário dos demais ossos <u>longos</u>.",
    "A-aula", DES, "clavícula: exceção intramembranosa", 12, "gabarito comentado da P3 (item 5) confrontado com o AnKing e o Moore",
    extra="It shows that intramembranous ossification is not restricted to the skull.<br>Its ends still grow by cartilage.", itens=["PV1", "L12"],
    lacuna="o AnKing lista a clavícula entre os ossos membranosos; falta o card que a marca como exceção no esqueleto apendicular, que é o ponto da prova"),
 kh("kh-pelve", 1792540111870, "A-aula", ESQ, "pelve óssea", 55, "lâmina 55: cíngulo pélvico não é o mesmo que pelve óssea (falta apontada pelo revisor)", itens=["L55"]),
]

_OV = {  # versos do MCAT: figura de largura fixa pequena passa a responsiva, e a mesma figura não se repete em vários cards (F-20261115-CLAUDE-04)
 1559497788132: "In contrast to yellow bone marrow (found in long bones of adults), which primarily contains adipose tissue.",
 1559497480992: "It forms the dense outer shell of every bone.",
 1559497625436: "Its trabeculae are filled with marrow.",
 1559529270761: 'Concentric bone layers called <b>lamellae</b> surround a long hollow passageway, the <u>Haversian canal</u>.<br><br><img src="92194ac4b5883395bb96fdf53f59e5e0.jpg" style="width:100%;max-width:850px;height:auto">',
 1559530027775: 'They run along the long axis of the bone, one in the center of each osteon.<br><br><img src="865c3041e2a7f65c493fbd7464ebf60e.jpg" %s>',
 1559497268203: "Hyoid bone is found in the anterior neck and is used for swallowing",
}
_COR = _json.loads((HERE / "correcoes-revisor.json").read_text())  # frente e verso corrigidos pelo revisor único, com as decisões do executor
for _c in CARDS:
    if _c["key"] in _COR:
        _c["text"], _c["extra"] = _COR[_c["key"]]["text"], _COR[_c["key"]]["extra"]
def _dividir(cards, chave, n):
    """Organizador com mais de 3 lacunas vira duas notas com o mesmo título (MODELOS-AUTORAL C4, 16/11): as n primeiras linhas e o resto."""
    i = next(k for k, c in enumerate(cards) if c["key"] == chave)
    c = cards[i]; m = _re.match(r'(<div data-nebli-organizacao="true">)(.*?<br><br>)(.*)(</div>)$', c["text"], _re.S); assert m, chave
    linhas = m.group(3).split("<br>"); partes = [linhas[:n], linhas[n:]]; novos = []
    for suf, ls in zip("ab", partes):
        d = dict(c); d["key"] = f"{chave}-{suf}"; d["itens"] = list(c["itens"]); d["espelhos"] = list(c.get("espelhos", []))
        d["text"] = m.group(1) + m.group(2) + _re.sub(r"\{\{c\d+::", "{{c1::", "<br>".join(ls)) + m.group(4)
        if suf == "b": d["extra"] = _re.sub(r"(<br>)*<img[^>]+>", "", c["extra"])
        novos.append(d)
    cards[i:i + 1] = novos
for _k, _n in (("au-morfologia", 2), ("au-localizacao", 2), ("au-processos-articulares", 2), ("au-processos-fixacao", 2),
               ("au-processos-lineares", 2), ("au-carpo", 1), ("au-coluna", 3)):
    _dividir(CARDS, _k, _n)
_COR2 = _json.loads((HERE / "correcoes-divisao.json").read_text())  # ajustes do revisor nas metades dos organizadores divididos
for _c in CARDS:
    if _c["key"] in _COR2:
        _c["text"], _c["extra"] = _COR2[_c["key"]]["text"], _COR2[_c["key"]]["extra"]
for _c in CARDS:
    if _c.get("src") in _OV:
        _c["fields_override"] = {"Extra": _OV[_c["src"]].replace("%s", 'style="width:100%;max-width:850px;height:auto"')}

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
        _c.setdefault("fields_override", {})["Text"] = _sem_destaque_na_lacuna(_c["src"], (("base of the skull", "skull base"),) if _c["src"] == 1497378575778 else ())
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).setdefault("Text", _T)
    if _c.get("src") == 1559497268203:
        _c["fields_override"]["Text"] = "The {{c1::axial skeleton::... skeleton}} includes the <b>skull</b>, {{c2::vertebral column}}, ribcage and {{c2::hyoid bone}}."
        REESCRITA_MOTIVOS[_c["key"]]["Text"] = "a lacuna única de dez palavras (skull, vertebral column, ribcage, and hyoid bone) foi dividida: dois itens visíveis e dois em lacuna curta, para caber na regra de 1 a 3 palavras; o conteúdo do MCAT fica inteiro"

_IO = [c for c in CARDS if c["kind"] == "slideio"]  # IO da lâmina já traz cor e motivo; entra depois do finalizar
CARDS[:] = [c for c in CARDS if c["kind"] != "slideio"]
# F-20261116-CLAUDE-03: cloze de estrutura localizável sem figura ganha a imagem do Kenhub (nota de referência, marca preservada)
_KHIMG = {"au-clavicula": "khref-1e9549708913dd443e6b-back.jpg", "au-hioide": "khref-148667843a25014397c9-back.jpg", "au-radio-tibia": "khref-8930e40c2f6726c6e892-back.jpg", "au-falanges": "khref-89b2ae518419bdccf1c7-back.jpg", "au-coluna-a": "khref-be967fa6d18b5150a301-back.jpg", "au-cranio-numeros": "khref-17d68ae61ff9641e57f0-back.jpg", "au-orificios": "khref-74d91e307b1938f0dd0b-back.jpg", "au-depressoes": "khref-fossa-olecrani-7f3d92ce-back.jpg", "au-processos-articulares-b": "khref-c23efbea1dcd3b4a-back.jpg", "au-processos-fixacao-b": "khref-fe6b2d9ac5cf5003f99c-back.jpg", "au-processos-lineares-a": "khref-2e8d8ced7429dbd243a6-back.jpg", "au-processos-lineares-b": "khref-a37e868f1dcc595a-back.jpg", "au-tipos-exemplos-b": "khref-95f76cf309786ed9-back.jpg", "au-localizacao-a": "khref-6d933228a0411722e0d8-back.jpg", "au-sinostose": "khref-76e1f8395bd48f436a72-back.jpg", "au-coluna-b": "khref-225b42a721bea6dfd708-back.jpg"}
for _c in CARDS:
    if _c["key"] in _KHIMG and "<img" not in (_c.get("extra") or ""):
        _c["extra"] = (_c.get("extra") or "") + IMG(_KHIMG[_c["key"]])
finalizar(CARDS, HERE, BUSCA)
CARDS.extend(_IO)
for _c in CARDS:
    if _c["kind"] == "autoral" and not _c.get("busca"):
        _c["busca"] = BUSCA + _c["lacuna"]

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "khref-lamina-orbitalis-os--136b2acc-back.jpg": "figura do Kenhub (nota de referência, marca preservada): crânio em vista anterior com a órbita e a lâmina orbital do etmoide em destaque",
 "khref-4fa076ae063447f76d33-back.jpg": "figura do Kenhub (nota de referência, marca preservada): crânio em corte sagital com o seio esfenoidal em destaque e o seio frontal visível",
 "khatlas-3719-en.jpg": "atlas do Kenhub (marca preservada), aberto em 17/11: quadro dos tipos de osso com três exemplos cada (longos, curtos, planos, irregulares, sesamoides), em inglês; põe o calcâneo entre os curtos, e o verso do card avisa que a aula o lista como irregular",
 "khref-7155e150bfc244af93ef-back.jpg": "figura do Kenhub (nota de referência, marca preservada): medula óssea em destaque",
 "khref-1e9549708913dd443e6b-back.jpg": "figura do Kenhub (nota de referência, marca preservada): clavícula em destaque",
 "khref-fb87164f93ed4c4da7df-back.jpg": "figura do Kenhub (nota de referência, marca preservada): osso esponjoso em destaque",
 "khref-560ce0ca69b413ffeef8-back.jpg": "figura do Kenhub (nota de referência, marca preservada): periósteo em destaque",
 "khref-38876321c7107289f7ae-back.jpg": "figura do Kenhub (nota de referência, marca preservada): seios paranasais em destaque",
 "khref-148667843a25014397c9-back.jpg": "figura do Kenhub (nota de referência, marca preservada): osso hioide em destaque",
 "khref-8930e40c2f6726c6e892-back.jpg": "figura do Kenhub (nota de referência, marca preservada): rádio em destaque",
 "khref-89b2ae518419bdccf1c7-back.jpg": "figura do Kenhub (nota de referência, marca preservada): falanges da mão em destaque",
 "khref-be967fa6d18b5150a301-back.jpg": "figura do Kenhub (nota de referência, marca preservada): coluna vertebral em destaque",
 "khref-17d68ae61ff9641e57f0-back.jpg": "figura do Kenhub (nota de referência, marca preservada): neurocrânio em destaque",
 "khref-63cf0af782054e0fe59b-back.jpg": "figura do Kenhub (nota de referência, marca preservada): osteócito em destaque",
 "khref-74d91e307b1938f0dd0b-back.jpg": "figura do Kenhub (nota de referência, marca preservada): forame magno em destaque",
 "khref-fossa-olecrani-7f3d92ce-back.jpg": "figura do Kenhub (nota de referência, marca preservada): fossa do olécrano em destaque",
 "khref-8cd72e2b41ce6bac9cb3-back.jpg": "figura do Kenhub (nota de referência, marca preservada): côndilo medial do fêmur em destaque",
 "khref-c23efbea1dcd3b4a-back.jpg": "figura do Kenhub (nota de referência, marca preservada): capítulo do úmero em destaque",
 "khref-fe6b2d9ac5cf5003f99c-back.jpg": "figura do Kenhub (nota de referência, marca preservada): tuberosidade da tíbia em destaque",
 "khref-2e8d8ced7429dbd243a6-back.jpg": "figura do Kenhub (nota de referência, marca preservada): crista ilíaca em destaque",
 "khref-a37e868f1dcc595a-back.jpg": "figura do Kenhub (nota de referência, marca preservada): espinha da escápula em destaque",
 "khref-95f76cf309786ed9-back.jpg": "figura do Kenhub (nota de referência, marca preservada): escápula em destaque",
 "khref-6d933228a0411722e0d8-back.jpg": "figura do Kenhub (nota de referência, marca preservada): patela em destaque",
 "khref-76e1f8395bd48f436a72-back.jpg": "figura do Kenhub (nota de referência, marca preservada): placa epifisária em destaque",
 "khref-225b42a721bea6dfd708-back.jpg": "figura do Kenhub (nota de referência, marca preservada): sacro em destaque",
 "khref-c368beb34033ae44157e-back.jpg": "figura do Kenhub (nota de referência, marca preservada): trocanter maior do fêmur em destaque",
 "nebli-uc02-an02-ossif-intramembranosa.png": "lâmina 12: quatro etapas da ossificação intramembranosa, com legendas numeradas",
 "nebli-uc02-an02-ossif-endocondral.png": "lâmina 13: seis etapas da ossificação endocondral, do molde de cartilagem ao osso com linha epifisial",
 "nebli-uc02-an02-craniofacial.png": "lâmina 14: crânio colorido pela origem (crista neural × mesoderma) e pelo tipo de ossificação, com legenda",
 "nebli-uc02-an02-feto.png": "lâmina 15: feto de 12 semanas corado, calvária em ossificação intramembranosa e ossos longos calcificados",
 "nebli-uc02-an02-osteon.png": "lâmina 20: bloco de osso compacto com ósteon, lamelas, canal central, canais perfurantes e fibras perfurantes",
 "nebli-uc02-an02-superficies.png": "lâmina 22: corte longitudinal da extremidade de um osso com periósteo, endósteo e cartilagem articular",
 "nebli-uc02-an02-aposicional.png": "lâmina 25: quatro cortes do osso da criança ao adulto, com depósito por fora e reabsorção por dentro",
 "nebli-uc02-an02-idade-ossea.png": "lâmina 29: radiografia da mão em crescimento, com as lâminas epifisiais apontadas, ao lado da mão adulta",
 "nebli-uc02-an02-sesamoides.png": "lâmina 36: patela no tendão do quadríceps e sesamoides do hálux",
 "nebli-uc02-an02-sutural.png": "lâmina 42: vista posterior do crânio com um osso sutural dentro da sutura",
 "nebli-uc02-an02-nutricio.png": "lâmina 44: osso longo em corte com forame nutrício e artéria nutrícia entrando na diáfise",
 "nebli-uc02-an02-cingulos.png": "lâmina 55: esqueleto com os cíngulos escapular e pélvico destacados",
 "khatlas-3469-en.jpg": "figura de atlas do Kenhub com as partes do osso longo (fêmur) apontadas de uma vez, sem marca d'água",
 "khatlas-301-en.jpg": "figura de atlas do Kenhub com os ossos do punho e da mão rotulados, sem marca d'água",
 "khatlas-807-en.jpg": "figura de atlas do Kenhub com os ossos do pé rotulados, sem marca d'água",
}
REVISAO = {}
ESCOPO = {"objetivo": "O osso como órgão e o esqueleto como sistema: funções, ossificação, arquitetura e superfícies, tipos de ossos, vascularização, acidentes ósseos e a organização do esqueleto, com o nome e a localização de cada osso.",
          "centrais": [("funções e números do esqueleto", "au-funcoes", "kh-txt-206", "au-axial-apendicular-numeros"),
                       ("ossificação", "au-endocondral-centros"),
                       ("cortical × esponjoso", "kh-osso-compacto", "kh-osso-esponjoso", "au-cortical-esponjoso"),
                       ("superfícies e periósteo", "au-superficies", "kh-periosteo", "au-periosteo-funcoes"),
                       ("tipos de ossos e osso longo", "au-morfologia-a", "au-morfologia-b", "au-osso-longo-partes"),
                       ("vascularização", "au-nutricia"), ("esqueleto apendicular e cíngulos", "au-apendicular", "au-cingulos")],
          "exemplos": ["osteopenia, osteoporose e osteopetrose como sentido do grau de mineralização"],
          "outras_aulas": ["histologia fina do tecido ósseo e zonas da cartilagem epifisial: Histologia 07", "hormônios do osso (material complementar): fora"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
