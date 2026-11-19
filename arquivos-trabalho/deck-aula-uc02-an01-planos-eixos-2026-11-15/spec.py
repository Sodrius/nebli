# Especificação — Introdução à anatomia: planos e eixos anatômicos (UC02 P1, Anatomia; Profa. Katiúcia Paiva; 63 lâminas).
# Linha de Davi para anatomia da UC02 (F-20261115-CLAUDE-04): IO do Kenhub de toda estrutura da aula › AnKing diretamente ligado ›
# cloze do slide por último; sem figura repetida; figura do slide como organizadora; figura com várias setas no verso de vez em quando.
# Ordem = lâminas. Frente em português, verso em inglês.
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, acervo, ORG, finalizar, _call

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {
 "kh-txt-coronal": {"Text": "destaque acrescentado (negrito no universo, sublinhado no que o plano separa), que o cloze do Kenhub não tinha", "Extra": "verso passado para o inglês, padrão dos decks de anatomia"},
 "kh-txt-interno": {"Text": "destaque acrescentado e critério trocado para 'mais perto do centro', como na lâmina 41 e no Moore", "Extra": "verso era metatexto ('termo do glossário da aula'); agora traz o exemplo da lâmina 41"},
 "kh-txt-externo": {"Text": "destaque acrescentado e critério trocado para 'mais longe do centro', como na lâmina 41 e no Moore", "Extra": "verso era metatexto; agora traz a pele como camada mais externa, da lâmina 41"},
 "kh-txt-forame-veia-cava": {"Text": "destaque acrescentado, contexto do diafragma posto na frente e lacuna passada do nome do forame (quatro palavras, já cobrado pelo IO) para o centro tendíneo, a relação que o cloze ensina; o nível T8 do Kenhub fica", "Extra": "verso em inglês com o porquê e a figura da lâmina 58"},
 "kh-txt-cav-abdominal": {"Text": "destaque acrescentado (negrito e sublinhado fora da lacuna)", "Extra": "verso passado para o inglês"},
 "ak1486952361607": {"Extra": "crédito de imagem (OpenStax) retirado do fim do Extra, pela regra de crédito fora do card; a figura do timo fica; linha curta acrescentada porque o verso só tinha a figura"},
 "sh-1790972065186": {"Text": "alteração herdada da corrida que instalou a cópia viva (UC08 Anatomia 01, não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o texto traduzido naquela aula", "Extra": "alteração herdada da corrida que instalou a cópia viva (UC08 Anatomia 01, não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o texto traduzido naquela aula"},
 "sh-1790972065036": {"Text": "alteração herdada da corrida que instalou a cópia viva (UC08 Anatomia 01, não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o texto traduzido naquela aula", "Extra": "alteração herdada da corrida que instalou a cópia viva (UC08 Anatomia 01, não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o texto traduzido naquela aula"},
 "sh-1790972065310": {"Text": "alteração herdada da corrida que instalou a cópia viva (UC08 Anatomia 01, não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o texto traduzido naquela aula", "Extra": "alteração herdada da corrida que instalou a cópia viva (UC08 Anatomia 01, não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o texto traduzido naquela aula"},
}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-an01-20261115a"
SHORT = "u2an01"
LESSON = "2026-uc02-anatomia-01-planos-eixos"
DECK = "NEBLI::UC02::P1::Anatomia::07 Introdução à anatomia: planos e eixos"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 15/11/2026 (F-20261115-CLAUDE-04)"
_FIGS = ["biotipo-altura", "biotipo-composicao", "principios", "estratimeria", "delimitacao", "planos-seccao", "cortes", "eixos",
         "camadas-perna", "medio", "lateralidade", "partes-corpo", "cavidades", "intermediarias", "serie-lateral-medial", "encefalo", "pelve-sexo", "diafragma"]
MEDIA = {f"nebli-uc02-an01-{n}.png": f"img/nebli-uc02-an01-{n}.png" for n in _FIGS}
BUSCA = ("Três caminhos (15/11): Kenhub da Referência Externa pelas unidades do tema (termos direcionais e planos, regiões do corpo, "
         "cavidades do corpo) e por nome (diafragma, mediastino, abertura superior da pelve); palavra-chave em AnKing e Referências "
         "Externas (busca/anking.txt: sagittal, coronal, transverse plane, anatomical position, supine, Trendelenburg, ipsilateral, "
         "proximal/distal, rostral, diaphragm hiatus, mediastinum, pleural, pericardial, body cavities, variation, eponym, pelvic inlet); "
         "significado em todos os acervos (busca/semantica.jsonl). O AnKing não tem terminologia básica; o Kenhub cobre as identificações. ")
L = LESSON
K = lambda nid, cod, bloco, alvo, slide, motivo, **kw: acervo(nid, cod, bloco, alvo, slide, motivo, lesson=L, run_id=RUN_ID, **kw)
FOR, TER, POS, CON, PRI, PLA, DIR, REL, REG, CAV = ("A-formas-de-estudo", "B-terminologia", "C-posicao-anatomica", "D-conceitos-variacao",
    "E-construcao-corporea", "F-planos-e-cortes", "G-direcoes-e-eixos", "H-relacao-e-lateralidade", "I-regioes", "J-cavidades")
_CORN = {"V": "verde", "A": "azul", "R": "rosa"}
def KH(key, nid, cod, bloco, alvo, slide, motivo, itens):
    """IO do Kenhub; se a nota já tem cópia NEBLI viva em outra aula, entra por associação, sem duplicar."""
    vivas = _call("findNotes", query=f'"tag:NEBLI::source::nid-{nid}" -"tag:NEBLI::retirado::*" -"tag:NEBLI::run::{RUN_ID}"')
    if vivas:
        return sh(vivas[0], _CORN[cod[0]], bloco, alvo, slide, motivo + "; a nota já é de outra aula e entra aqui por associação", itens=list(itens))
    return kh("kh-" + key, nid, cod, bloco, alvo, slide, motivo, itens=list(itens))
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: IMG(f"nebli-uc02-an01-{n}.png")
SEM = "busquei em AnKing, MCAT, AnatoKing, Dope, BlueLink e Kenhub (busca/anking.txt e semantica.jsonl); "


def io(key, nome_en, cor, bloco, pagina, motivo, itens, lines=(), rects=(), clip=None, title_size=30, mask_rects=(), remarks=""):
    motivo = {"verde": "V-pilar", "azul": "A-aula", "rosa": "R-detalhe"}[cor] + ": " + motivo
    d = dict(key=key, kind="slideio", page=pagina, half="full", name=nome_en, remarks=remarks, aponta="estrutura",
             flags={1: {"verde": 3, "azul": 4, "rosa": 5}[cor]}, bloco=bloco, alvo=nome_en, evid=f"Slide {pagina}", motivo=motivo,
             title_size=title_size, itens=list(itens))
    if lines: d["lines"] = list(lines)
    if rects: d["rects"] = list(rects)
    if mask_rects: d["mask_rects"] = list(mask_rects)
    if clip: d["clip"] = clip
    return d


_P18 = (60, 75, 700, 472)   # lâmina 18 sem a barra de título e sem o crédito
_P58 = (30, 80, 715, 535)   # lâmina 58 sem a barra de título
_DIAF = [(498, 86, 556, 102), (322, 286, 374, 314), (462, 279, 510, 307), (622, 310, 674, 340)]  # rótulos desenhados na figura

EXCLUIDOS = [
 (1792517964854, "Kenhub 'Central': termo não dado na aula"), (1792517964855, "Kenhub 'Periférico': termo não dado na aula"),
 (1792517964858, "Kenhub 'Ulnar': termo de membro superior, não dado na aula"), (1792517964859, "Kenhub 'Radial': termo de membro superior, não dado na aula"),
 (1792517964937, "Kenhub 'Articulação radiocarpal': é articulação, não região; outro assunto: Anatomia 03"),
 (1792517964953, "Kenhub 'Mediastino superior': a aula dá o mediastino inteiro; a subdivisão é outro assunto: tórax"),
 (1792517964954, "Kenhub 'Mediastino inferior': outro assunto: tórax"), (1792517964955, "Kenhub 'Mediastino anterior': outro assunto: tórax"),
 (1792517964956, "Kenhub 'Mediastino médio': outro assunto: tórax"), (1792517964957, "Kenhub 'Mediastino posterior': outro assunto: tórax"),
 (1792517964960, "Kenhub 'Cavidade peritoneal': a aula só cita o peritônio; já vive na UC08 Anatomia 13"),
 (1792571969286, "Kenhub 'Caixa torácica': a figura é a vista inferior do diafragma e não mostra a caixa; a caixa entra por cloze"),
 (1794755111073, "Kenhub 'Assoalho pélvico - um diagrama': prancha em inglês de músculos do períneo, outro assunto: pelve"),
 (1534792515708, "AnatoKing 'Plane' e demais termos básicos do AnatoKing (1534797985292, 1534799229555, 1534800473819, 1534791985186): o Kenhub cobre com figura melhor, e o AnatoKing é a última opção"),
 (1486831395587, "AnKing hérnia de hiato por deslizamento: clínica de esôfago, fora da aula"),
 (1474511953060, "AnKing inervação do diafragma pelo frênico: a aula só mostra as passagens do diafragma"),
 (1472321256473, "AnKing lâmina parietal do pericárdio seroso: detalhe do pericárdio, outro assunto: coração"),
 (1555789394055, "MCAT 'pleural cavity is a thin fluid-filled space': figura de 371 px de largura fixa, ilegível no celular; a cavidade pleural entra pelo IO do Kenhub e pelo organizador da cavidade torácica"),
 (1792517964935, "Kenhub 'Cotovelo': não aparece na lâmina 47 nem na monitoria (revisor único, 15/11)"),
 (1472321262004, "AnKing 'pericardial cavity lies between parietal and visceral layers': a frente entrega a resposta pelo radical, o verso é clínica (pericardite, tamponamento) e repete o IO do Kenhub e o organizador da cavidade torácica (revisor único, 15/11)"),
 (1496586390409, "AnKing tumores neurogênicos no mediastino posterior: clínica, fora da aula"),
]
FORA_DO_RECORTE = []
ESTRUTURAS_FORA = {
 "Caixa torácica": "a figura da nota do Kenhub é a vista inferior do diafragma e não mostra a caixa; a caixa entra pelo cloze de seus componentes e pelos IO de esterno, costelas e vértebras torácicas",
 "Aorta": "citada só como exemplo numa figura de corte; é card da Anatomia 05 e 06",
 "Axônio": "aparece só na prova P4 de anatomia, em questão de sistema nervoso, que não é assunto desta aula",
 "Neurônios": "aparece só na prova P4 de anatomia, em questão de sistema nervoso, que não é assunto desta aula",
 "Periférico": "aparece só na prova P4 de anatomia, em questão de sistema nervoso, que não é assunto desta aula",
 "Pelos": "aparece só na prova P4 de anatomia, em questão de sistema nervoso, que não é assunto desta aula",
 "Central": "aparece só na prova P4 de anatomia, em questão de sistema nervoso, que não é assunto desta aula",
 "Sistema nervoso central": "aparece só na prova P4 de anatomia, em questão de sistema nervoso, que não é assunto desta aula",
 "Sistema nervoso periférico": "aparece só na prova P4 de anatomia, em questão de sistema nervoso, que não é assunto desta aula",
 "Sistema nervoso simpático": "aparece só na prova P4 de anatomia, em questão de sistema nervoso, que não é assunto desta aula",
 "Substância cinzenta": "aparece só na prova P4 de anatomia, em questão de sistema nervoso, que não é assunto desta aula",
 "Cavidade nasal": "rótulo de figura de corte usada para mostrar os planos; a estrutura é de outra UC",
 "Cerebelo": "rótulo de figura de corte usada para mostrar os planos; a estrutura é de outra UC",
 "Língua": "rótulo de figura de corte usada para mostrar os planos; a estrutura é de outra UC",
 "Lobo frontal": "rótulo de figura de corte usada para mostrar os planos; a estrutura é de outra UC",
 "Lobo parietal": "rótulo de figura de corte usada para mostrar os planos; a estrutura é de outra UC",
 "Medula": "palavra dentro de 'medula espinal', que tem card",
 "Fíbula": "osso citado só como exemplo de lateral e medial; é card da Anatomia 02",
 "Tíbia": "osso citado só como exemplo de lateral e medial; é card da Anatomia 02",
 "Mamilo": "citado só como referência de uma linha de superfície; a estrutura é de outra UC",
 "Ossos do tarso": "citados só no exemplo do tornozelo; são card da Anatomia 02",
 "Óstio externo da uretra": "citado só num exemplo de termo de posição; é de outra UC",
 "Uretra": "citada só num exemplo de termo de posição; é de outra UC",
 "Tecido adiposo": "citado só na estratificação das camadas; é assunto da Histologia",
 "Tuba auditiva": "exemplo de epônimo (trompa de Eustáquio), que tem card; a estrutura é de outra UC"
}

CARDS = [
 # ---------- A. O que é anatomia e as formas de estudá-la (lâminas 3–12)
 # ---------- estruturas citadas nas lâminas e achadas pelo gate nebli.estruturas (F-20261116-CLAUDE-03)
 KH("coracao", 1792603706975, "R-detalhe", CAV, "coração", 48, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L48"]),
 KH("pericardio", 1792571968909, "R-detalhe", CAV, "pericárdio", 48, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L48"]),
 KH("esofago", 1792540111332, "R-detalhe", CAV, "esôfago", 48, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L48"]),
 KH("traqueia", 1792540111322, "R-detalhe", CAV, "traqueia", 48, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L48"]),
 KH("estomago", 1792540111333, "R-detalhe", CAV, "estômago", 48, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L48"]),
 KH("figado", 1792540111350, "R-detalhe", CAV, "fígado", 48, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L48"]),
 KH("vesicula-biliar", 1792540111351, "R-detalhe", CAV, "vesícula biliar", 48, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L48"]),
 KH("pancreas", 1792540111352, "R-detalhe", CAV, "pâncreas", 48, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L48"]),
 KH("intestino-delgado", 1792540111334, "R-detalhe", CAV, "intestino delgado", 48, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L48"]),
 KH("intestino-grosso", 1792540111338, "R-detalhe", CAV, "intestino grosso", 48, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L48"]),
 KH("bexiga", 1792540111356, "R-detalhe", CAV, "bexiga", 48, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L48"]),
 KH("peritonio", 1792601428886, "R-detalhe", CAV, "peritônio", 48, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L48"]),
 KH("encefalo", 1792540111289, "A-aula", CAV, "encéfalo", 27, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L27"]),
 KH("medula-espinal", 1792540111294, "A-aula", CAV, "medula espinal", 27, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L27"]),
 KH("cranio", 1792517964965, "A-aula", CAV, "crânio", 27, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L27"]),
 KH("coluna-vertebral", 1792517964964, "A-aula", CAV, "coluna vertebral", 27, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L27"]),
 KH("esterno", 1792517964871, "A-aula", CAV, "esterno", 53, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L53"]),
 KH("costelas", 1792517964963, "A-aula", CAV, "costelas", 53, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L53"]),
 KH("vertebras-toracicas", 1792517964969, "A-aula", CAV, "vértebras torácicas", 53, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L53"]),
 KH("musculo-piriforme", 1792540111887, "R-detalhe", TER, "músculo piriforme", 5, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L5"]),
 KH("musculo-latissimo-do-dorso", 1792517964907, "R-detalhe", TER, "músculo latíssimo do dorso", 5, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L5"]),
 KH("musculo-temporal", 1792591018399, "R-detalhe", TER, "músculo temporal", 5, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L5"]),
 KH("musculo-adutor-magno", 1792517965023, "R-detalhe", TER, "músculo adutor magno", 5, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L5"]),
 KH("musculo-fibular-terceiro", 1792540112070, "R-detalhe", TER, "músculo fibular terceiro", 5, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L5"]),
 KH("ligamento-inguinal", 1792517964884, "R-detalhe", REG, "ligamento inguinal", 59, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L59"]),
 KH("sistema-cardiovascular", 1792517965096, "R-detalhe", FOR, "sistema cardiovascular", 5, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L5"]),
 KH("coccix", 1792517964972, "R-detalhe", DIR, "cóccix", 29, "estrutura citada nas lâminas da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L29"]),
 KH("rim", 1792540111353, "R-detalhe", CAV, "rim", 60, "estrutura escrita na lâmina 60, apontada pelo revisor na terceira passada (F-20261116-CLAUDE-03)", ["L60"]),
 KH("baco", 1792540111409, "R-detalhe", CAV, "baço", 60, "estrutura escrita na lâmina 60, apontada pelo revisor na terceira passada (F-20261116-CLAUDE-03)", ["L60"]),
 KH("glandula-adrenal", 1792540111364, "R-detalhe", CAV, "glândula adrenal (suprarrenal)", 60, "estrutura escrita na lâmina 60, apontada pelo revisor na terceira passada (F-20261116-CLAUDE-03)", ["L60"]),
 KH("pleura-parietal", 1792571968950, "R-detalhe", CAV, "pleura parietal", 55, "estrutura escrita na lâmina 55, apontada pelo revisor na terceira passada (F-20261116-CLAUDE-03)", ["L55"]),
 KH("nervo-espinal", 1792602484558, "R-detalhe", CAV, "nervo espinal", 50, "estrutura escrita na lâmina 50, apontada pelo revisor na terceira passada (F-20261116-CLAUDE-03)", ["L50"]),
 KH("dura-mater", 1792602484561, "R-detalhe", CAV, "dura-máter (meninge)", 49, "estrutura escrita na lâmina 49, apontada pelo revisor na terceira passada (F-20261116-CLAUDE-03)", ["L49"]),
 KH("gastrocnemio", 1792540111900, "R-detalhe", REL, "músculo gastrocnêmio", 39, "estrutura escrita na lâmina 39, apontada pelo revisor na terceira passada (F-20261116-CLAUDE-03)", ["L39"]),
 KH("soleo", 1792540111901, "R-detalhe", REL, "músculo sóleo", 39, "estrutura escrita na lâmina 39, apontada pelo revisor na terceira passada (F-20261116-CLAUDE-03)", ["L39"]),
 KH("tibial-posterior", 1792540111902, "R-detalhe", REL, "músculo tibial posterior", 39, "estrutura escrita na lâmina 39, apontada pelo revisor na terceira passada (F-20261116-CLAUDE-03)", ["L39"]),
 KH("vasto-lateral", 1792540111896, "R-detalhe", REL, "músculo vasto lateral", 40, "estrutura escrita na lâmina 40, apontada pelo revisor na terceira passada (F-20261116-CLAUDE-03)", ["L40"]),
 KH("vasto-medial", 1792540111897, "R-detalhe", REL, "músculo vasto medial", 40, "estrutura escrita na lâmina 40, apontada pelo revisor na terceira passada (F-20261116-CLAUDE-03)", ["L40"]),
 KH("ossos-cuneiformes", 1792540111880, "R-detalhe", REL, "ossos cuneiformes", 40, "estrutura escrita na lâmina 40, apontada pelo revisor na terceira passada (F-20261116-CLAUDE-03)", ["L40"]),
 KH("pelve", 1792540111870, "R-detalhe", CAV, "pelve óssea", 62, "estrutura escrita na lâmina 62, apontada pelo revisor na terceira passada (F-20261116-CLAUDE-03)", ["L62"]),
 au("au-anatomia-etimologia", "<b>Anatomia</b> vem do grego <i>ana</i> (de alto a baixo) e <i>tome</i> ({{c1::corte}}), e desde o século 17 seu estudo se baseia na {{c1::dissecação}} de cadáveres.",
    "R-detalhe", FOR, "etimologia de anatomia e dissecação", 3, "abre a aula: a anatomia nasce do corte",
    extra="Dissection: <i>dis</i> (apart) + <i>sectio</i> (cut).<br>Histology, cell biology and embryology are its microscopic and developmental branches.",
    itens=["L3", "L4"], lacuna=SEM + "nenhum card traz a origem do termo anatomia nem a dissecação como método"),
 au("au-formas-1", ORG("<b>Anatomia</b>, formas de estudo:<br><br>- referências <u>palpadas na pele</u>: {{c1::de superfície}}<br>- uma <u>região</u> do corpo: {{c1::topográfica}}<br>- órgãos de <u>mesma função</u>: {{c2::sistêmica}}<br>- <u>cortes</u> do corpo: {{c2::seccional}}"),
    "A-aula", FOR, "formas de estudo: superfície, topográfica, sistêmica, seccional", 5, "lâminas 5 a 9 e q-0201: definição de cada forma de estudo",
    extra="Topographic = regional. Systemic = descriptive.<br>Dividing the abdomen into quadrants is surface anatomy.",
    itens=["L5", "L6", "L7", "L8", "L9", "Q0201"], lacuna=SEM + "não há card com as formas de estudo da anatomia"),
 au("au-sistemas-agrupados", ORG("<b>Anatomia sistêmica</b>, sistemas que se agrupam:<br><br>- aparelho <b>locomotor</b>: esquelético, {{c1::articular}} e {{c1::muscular}}<br>- sistema <b>circulatório</b>: cardiovascular e {{c2::linfático}}"),
    "A-aula", FOR, "aparelho locomotor e sistema circulatório", 9, "lâmina 9: o que a UC02 estuda como generalidades",
    extra="These are the systems the rest of this anatomy course covers.", itens=["L9"],
    lacuna=SEM + "nenhum card agrupa os sistemas em aparelho locomotor e sistema circulatório"),
 au("au-formas-2", ORG("<b>Anatomia</b>: formas de estudo ligadas à prática médica:<br><br>- <u>imagem e endoscopia</u> no vivo: {{c1::radiográfica}}<br>- alterações estruturais causadas por <u>doença</u>: {{c1::patológica}}<br>- <u>exame físico</u> do paciente: {{c2::clínica}}"),
    "A-aula", FOR, "formas de estudo: radiográfica, patológica, clínica", 10, "lâminas 10 a 12 e q-0201: a troca entre clínica e patológica é a pegadinha da prova",
    extra="Clinical (applied) anatomy joins surface and topographic anatomy at the bedside.<br>Changes caused by disease belong to pathological anatomy.",
    itens=["L5", "L10", "L11", "L12", "Q0201"], lacuna=SEM + "não há card com as formas de estudo da anatomia"),
 au("au-exame-fisico", ORG("<b>Técnicas do exame físico</b>:<br><br>- sentir pelo <u>toque</u> o que está sob a pele: {{c1::palpação}}<br>- <u>ouvir</u> os sons do corpo com um instrumento: {{c1::ausculta}}<br>- <u>bater de leve</u> e ouvir o eco: {{c2::percussão}}"),
    "A-aula", FOR, "palpação, ausculta e percussão", 11, "lâmina 11: as três técnicas com que a anatomia clínica examina",
    extra="The stethoscope is the instrument of auscultation.", itens=["L11"],
    lacuna=SEM + "os cards de ausculta e percussão do AnKing são de achados de doença, não da definição das técnicas"),
 # ---------- B. Terminologia anatômica (13–16)
 au("au-termo-descritivo", ORG("<b>Nomes anatômicos</b> descrevem a estrutura, e cada nome indica um <u>critério</u>:<br><br>- músculo <i>piriforme</i>: {{c1::formato}}<br>- músculo <i>latíssimo do dorso</i>: {{c1::tamanho}}<br>- músculo <i>temporal</i>: {{c2::localização}}<br>- músculo <i>adutor magno</i>: {{c2::função}}"),
    "A-aula", TER, "critérios dos nomes anatômicos", 14, "lâmina 14: a terminologia é descritiva",
    extra="Piriform = pear-shaped. Latissimus = widest. Adductor names the movement.<br>Terms are in Latin (Terminologia Anatomica) and translated into each language.",
    itens=["L13", "L14"], lacuna=SEM + "nenhum card ensina os critérios de formação dos nomes anatômicos"),
 au("au-eponimo", "Termos com <b>nome de pessoa</b>, como <i>trompa de Eustáquio</i>, são {{c1::epônimos}} e foram retirados da Terminologia Anatômica, que usa {{c1::tuba auditiva}}.",
    "A-aula", TER, "epônimos fora da terminologia anatômica", 15, "lâmina 15: terminologia anatômica × clínica",
    extra="Eponyms say nothing about shape or place. The angle of Louis became the sternal angle.<br>The list fell from about 20,000 to 5,000 terms.",
    itens=["L15"], lacuna=SEM + "a busca por eponym só traz cards clínicos"),
 au("au-abreviacao", "Nas <b>abreviações anatômicas</b>, o plural se escreve {{c1::dobrando a letra}}: <i>m.</i> é músculo e <i>mm.</i> é músculos.",
    "R-detalhe", TER, "abreviações no singular e no plural", 16, "lâmina 16: regra das abreviações",
    extra="a./aa. arteries, v./vv. veins, n./nn. nerves, r./rr. branches, lig./ligg. ligaments.", itens=["L16"],
    lacuna=SEM + "nenhum acervo traz a regra das abreviações anatômicas"),
 # ---------- C. Posição anatômica e decúbitos (17–18)
 kh("kh-posicao-anatomica", 1792517964837, "V-pilar", POS, "posição anatômica", 17, "lâmina 17: a referência de toda descrição", itens=["L17"]),
 au("au-posicao", "Na <b>posição anatômica</b>, o corpo está em pé, com as <u>palmas</u> voltadas para {{c1::a frente}} e os <u>pés</u> {{c1::paralelos}}.",
    "V-pilar", POS, "critérios da posição anatômica", 17, "lâmina 17 e roteiro: descrever a posição anatômica",
    extra="So the thumbs point laterally and the forearms are supinated.<br>Every description assumes this position, even when the patient is lying down.",
    itens=["L17", "MO5"], lacuna=SEM + "o Kenhub só identifica a figura; nenhum card cobra os critérios da posição"),
 au("au-polegar", "Como as <u>palmas ficam para a frente</u> na posição anatômica, o <b>polegar</b> é {{c1::lateral}} aos outros dedos e o <b>dedo mínimo</b> é {{c1::medial}}.",
    "A-aula", POS, "polegar lateral, mínimo medial", 17, "consequência da posição anatômica que o Moore usa para definir medial e lateral",
    extra="Medial = closer to the median plane.<br>The reference can be the midline of the body or of the limb itself.",
    itens=["MO3", "M2"], lacuna=SEM + "nenhum card liga a posição anatômica ao lado do polegar"),
 io("io-decubito-dorsal", "Supine position (dorsal decubitus)", "azul", POS, 18, "lâmina 18: decúbito dorsal na figura da aula", ["L18"],
    lines=["Decúbito dorsal (Posição Supina)"], clip=_P18, remarks="Lying on the <b>back</b>, face up"),
 io("io-decubito-ventral", "Prone position (ventral decubitus)", "azul", POS, 18, "lâmina 18: decúbito ventral na figura da aula", ["L18"],
    lines=["Decúbito ventral (Posição Prona)"], clip=_P18, remarks="Lying <b>face down</b>, on the abdomen"),
 io("io-decubito-lateral-direito", "Right lateral decubitus", "rosa", POS, 18, "lâmina 18: decúbito lateral direito (falta apontada pelo revisor)", ["L18"],
    lines=["Decúbito lateral direito"], clip=_P18, remarks="Lying on the <b>right side</b> of the body"),
 io("io-decubito-lateral-esquerdo", "Left lateral decubitus", "rosa", POS, 18, "lâmina 18: decúbito lateral esquerdo (falta apontada pelo revisor)", ["L18"],
    lines=["Decúbito lateral esquerdo"], clip=_P18, remarks="Lying on the <b>left side</b> of the body"),
 io("io-fowler", "Fowler position", "rosa", POS, 18, "lâmina 18: posição de Fowler", ["L18"], lines=["Posição de Fowler"], clip=_P18, remarks="Half sitting, with the <b>trunk raised</b>"),
 io("io-trendelenburg", "Trendelenburg position", "rosa", POS, 18, "lâmina 18: posição de Trendelenburg", ["L18"],
    lines=["Posição de Trendelemburg"], clip=_P18, remarks="Supine with the <b>head lower</b> than the legs"),
 # ---------- D. Normal, variação, anomalia; fatores e biotipos (19–26)
 au("au-normal", "Em anatomia, <b>normal</b> é o que aparece na {{c1::maioria}} das pessoas, um <u>critério</u> puramente {{c1::estatístico}}.",
    "A-aula", CON, "conceito de normal", 19, "lâmina 19 e roteiro: definir normal",
    extra="Five fingers on each hand is normal in this sense.", itens=["L19"], lacuna=SEM + "nenhum card define normal em anatomia"),
 au("au-conceitos", ORG("<b>Fora do padrão</b> anatômico, pelo efeito na função:<br><br>- <u>sem prejuízo</u> funcional: {{c1::variação}}<br>- prejuízo da função, <u>compatível com a vida</u>: {{c1::anomalia}}<br>- prejuízo <u>incompatível com a vida</u>: {{c2::monstruosidade}}"),
    "V-pilar", CON, "variação × anomalia × monstruosidade", 20, "lâminas 19 e 20 e roteiro: os três conceitos pelo critério que os separa",
    extra="The fibularis tertius muscle is a variation.<br>Anencephaly is a monstrosity.", itens=["L19", "L20"],
    lacuna=SEM + "a busca por anatomical variation só traz cards clínicos; a classificação é da aula"),
 au("au-fatores", ORG("<b>Fatores de variação anatômica</b>:<br><br>- <u>ossos</u> mudam ao longo da vida: {{c1::idade}}<br>- ângulos da <u>pelve</u>: {{c1::sexo}}<br>- <u>cor da pele</u>: {{c2::etnia}}<br>- adaptação à <u>altitude</u>: {{c2::evolução}}<br>- <u>constituição</u> corporal: {{c3::biotipo}}"),
    "A-aula", CON, "cinco fatores de variação", 21, "lâminas 21 a 24 e roteiro: parâmetros de variação, com os exemplos da monitoria",
    extra="The female pelvis has a wider subpubic angle and a rounder inlet.", itens=["L21", "L22", "L24", "M1"],
    lacuna=SEM + "nenhum card lista os fatores de variação anatômica"),
 au("au-veias-variam", "<u>De pessoa para pessoa</u>, as estruturas que <b>mais variam</b> são as {{c1::veias}} e as que <b>menos variam</b> são os {{c1::nervos}}.",
    "R-detalhe", CON, "o que mais e o que menos varia", 21, "monitoria (Moore): alcance da variação",
    extra="Individual variation must be kept in mind in the physical exam and in procedures.", itens=["M4"],
    lacuna=SEM + "nenhum card compara a variação de veias e nervos"),
 au("au-biotipo-altura", ORG("<b>Biotipo pela altura</b>:<br><br>- <u>baixo</u>, pescoço e membros curtos, tórax largo: {{c1::brevilíneo}}<br>- características <u>intermediárias</u>: {{c2::normolíneo}}<br>- <u>alto</u>, magro, pescoço e membros longos: {{c1::longilíneo}}"),
    "A-aula", CON, "brevilíneo, normolíneo, longilíneo", 25, "lâmina 25: biotipo em relação à altura",
    extra="The short type has a deep chest and the tall type a flat chest." + FIG("biotipo-altura"), itens=["L25"],
    lacuna=SEM + "nenhum acervo tem os biotipos"),
 au("au-biotipo-composicao", ORG("<b>Biotipo pela composição corporal</b>:<br><br>- ossatura pequena, <u>dificuldade de ganhar músculo</u>: {{c1::ectomorfo}}<br>- ossatura grande, <u>musculoso</u>, cintura estreita: {{c1::mesomorfo}}<br>- <u>engorda com facilidade</u>, cintura larga: {{c2::endomorfo}}"),
    "R-detalhe", CON, "ectomorfo, mesomorfo, endomorfo", 26, "lâmina 26: biotipo pela composição corporal",
    extra="The ectomorph has a fast metabolism." + FIG("biotipo-composicao"), itens=["L26"], lacuna=SEM + "nenhum acervo tem os somatotipos"),
 # ---------- E. Princípios de construção corpórea (27–28)
 au("au-principios", ORG("<b>Construção do corpo</b>, princípios:<br><br>- <u>metades</u> direita e esquerda: {{c1::antimeria}}<br>- <u>segmentos</u> sucessivos no sentido crânio-caudal: {{c1::metameria}}<br>- <u>tubo</u> dorsal neural e tubo ventral visceral: {{c2::paquimeria}}<br>- <u>camadas</u> da superfície à profundidade: {{c2::estratimeria}}"),
    "V-pilar", PRI, "antimeria, metameria, paquimeria, estratimeria", 27, "lâminas 27 e 28 e roteiro: os quatro princípios",
    extra="Antimeres are similar, not symmetric: the organs do not match exactly.<br>Antimery and metamery are clearest in the embryo." + FIG("principios"),
    itens=["L27", "L28", "M3", "M5", "R1"], lacuna=SEM + "a busca por metamer não retorna nada; os princípios são da escola anatômica brasileira"),
 au("au-estratos", "<b>Estratimeria</b> de um membro, <u>da superfície ao centro</u>: pele, {{c1::tela subcutânea}}, {{c1::fáscia muscular}}, músculo e osso.",
    "A-aula", PRI, "ordem das camadas", 28, "lâmina 28: os estratos na figura do corte da perna",
    extra="The subcutaneous tissue carries fat, vessels and nerves." + FIG("estratimeria"), itens=["L28"],
    lacuna=SEM + "nenhum card cobra a sequência das camadas de um membro"),
 # ---------- F. Planos de delimitação, de secção e cortes (29–35)
 au("au-delimitacao", "<b>Planos de delimitação</b> são os {{c1::seis}} planos <u>tangentes ao corpo</u>: superior e inferior, anterior e posterior, e os dois {{c1::laterais}}.",
    "A-aula", PLA, "seis planos de delimitação", 29, "lâmina 29 e roteiro: quais são os planos de delimitação",
    extra="Superior = cranial, inferior = caudal, anterior = ventral, posterior = dorsal." + FIG("delimitacao"), itens=["L29"],
    lacuna=SEM + "os acervos só têm planos de secção"),
 au("au-intermediarias", "Uma posição <b>entre duas direções</b> recebe nome composto: mais perto dos <u>pés</u> e do <u>plano mediano</u> é {{c1::inferomedial}}.",
    "R-detalhe", PLA, "posições intermediárias", 30, "lâmina 30: termos compostos nos pontos de injeção do joelho",
    extra="Superolateral = closer to the head and farther from the median plane." + FIG("intermediarias"), itens=["L30"],
    lacuna=SEM + "nenhum card ensina a formação dos termos compostos"),
 au("au-planos", ORG("<b>Planos de secção</b>, pelo que separam:<br><br>- metades <u>direita e esquerda</u>: {{c1::mediano}}<br>- partes <u>anterior e posterior</u>: {{c1::frontal}}<br>- partes <u>superior e inferior</u>: {{c2::transverso}}"),
    "V-pilar", PLA, "planos mediano, frontal e transverso", 31, "lâminas 31 a 33 e P2 2023: o que cada plano divide",
    extra="Frontal = coronal. Sagittal planes run parallel to the median plane." + IMG("khatlas-1252-en.jpg"),
    itens=["L31", "L32", "L33", "Q0262", "Q0200"], lacuna=SEM + "o Kenhub identifica cada plano na figura, mas nenhum card reúne os planos pelo que dividem"),
 kh("kh-plano-mediano", 1792517964840, "V-pilar", PLA, "plano mediano", 32, "lâmina 32 e P2 2023", itens=["L32", "Q0200"]),
 kh("kh-plano-sagital", 1792517964838, "V-pilar", PLA, "plano sagital", 32, "lâmina 32 e P2 2023", itens=["L32", "Q0200"]),
 au("au-sagital", "Planos <u>verticais</u> <b>paralelos ao plano mediano</b> são planos {{c1::sagitais}}, e o que passa <u>perto dele</u> é o {{c1::paramediano}}.",
    "A-aula", PLA, "sagital × paramediano", 32, "lâmina 32 e Moore: sagital, paramediano e linha mediana",
    extra="The median line is where the median plane meets the body surface, not a synonym of it." + FIG("planos-seccao"),
    itens=["L32", "MO1"], lacuna=SEM + "nenhum card separa sagital, paramediano e linha mediana"),
 kh("kh-txt-coronal", 1792518705475, "V-pilar", PLA, "plano coronal divide em anterior e posterior", 33, "cloze do Kenhub em português sobre o plano coronal", itens=["L33", "Q0262"],
    fields_override={"Text": "O <b>plano</b> {{c1::coronal}} divide o corpo em partes <u>anterior e posterior</u>.", "Extra": "Also called the frontal plane."}),
 kh("kh-plano-transverso", 1792517964839, "V-pilar", PLA, "plano transverso", 33, "lâmina 33 e P2 2023", nome="Plano transverso", itens=["L33", "Q0200"]),
 au("au-axial", "Em <u>radiologia</u>, o plano <b>transverso</b> costuma ser chamado de plano {{c1::axial}}.",
    "R-detalhe", PLA, "transverso = axial", 33, "Moore: nome que aparece em tomografia e ressonância",
    extra="Short for transaxial.", itens=["MO2"], lacuna=SEM + "nenhum card dá o sinônimo radiológico"),
 au("au-cortes", ORG("<b>Cortes anatômicos</b>, pela relação com o <u>eixo maior</u> da parte:<br><br>- <u>paralelo</u> ao eixo: {{c1::longitudinal}}<br>- <u>perpendicular</u> ao eixo: {{c1::transverso}}<br>- <u>fora</u> de qualquer plano anatômico: {{c2::oblíquo}}"),
    "A-aula", PLA, "cortes longitudinal, transverso e oblíquo", 34, "lâmina 34 e roteiro: os três cortes",
    extra="The axis is that of the body or of the part being cut." + FIG("cortes"), itens=["L34"],
    lacuna=SEM + "nenhum card define os cortes pelo eixo"),
 au("au-mao-pe", "<b>Plano mediano da mão</b>: passa pelo {{c1::terceiro}} <u>dedo</u>, e o do <b>pé</b> passa pelo {{c1::segundo}}.",
    "R-detalhe", PLA, "plano mediano da mão e do pé", 35, "lâmina 35: regiões das mãos e pés",
    extra="The long axis of the foot is horizontal, so a transverse section of the foot lies in the frontal plane." + FIG("maos-pes"),
    itens=["L35"], lacuna=SEM + "nenhum card traz o plano mediano da mão e do pé"),
 # ---------- G. Direções e eixos (36–37)
 kh("kh-superior", 1792517964843, "A-aula", DIR, "superior", 36, "lâmina 36: direções", itens=["L36"]),
 kh("kh-inferior", 1792517964844, "A-aula", DIR, "inferior", 36, "lâmina 36: direções", itens=["L36"]),
 kh("kh-anterior", 1792517964841, "A-aula", DIR, "anterior", 36, "lâmina 36: direções", itens=["L36"]),
 kh("kh-posterior", 1792517964842, "A-aula", DIR, "posterior", 36, "lâmina 36: direções", itens=["L36"]),
 kh("kh-medial", 1792517964845, "V-pilar", DIR, "medial", 36, "lâmina 36: direções; termo usado em toda a anatomia", itens=["L36", "L38"]),
 kh("kh-lateral", 1792517964846, "V-pilar", DIR, "lateral", 36, "lâmina 36: direções; termo usado em toda a anatomia", itens=["L36"]),
 kh("kh-direito", 1792517964848, "R-detalhe", DIR, "lado direito", 36, "lâmina 29: lateral direita é o lado direito do corpo, não o do observador", itens=["L29"]),
 kh("kh-esquerdo", 1792517964847, "R-detalhe", DIR, "lado esquerdo", 36, "lâmina 29: lateral esquerda é o lado esquerdo do corpo", itens=["L29"]),
 kh("kh-cranial", 1792517964849, "A-aula", DIR, "cranial", 36, "lâmina 36: cranial, em direção à cabeça", itens=["L36"]),
 kh("kh-caudal", 1792517964850, "A-aula", DIR, "caudal", 36, "lâmina 36: caudal; o Kenhub chama de 'Inferior', a aula e o Moore de caudal", nome="Caudal", itens=["L36", "L46"]),
 kh("kh-rostral", 1792517964851, "A-aula", DIR, "rostral", 36, "lâminas 36 e 46: rostral no encéfalo", itens=["L36", "L46"]),
 au("au-caudal-rostral", "<b>Caudal</b> significa <u>em direção</u> aos pés ou ao {{c1::cóccix}}, e <b>rostral</b> significa em direção ao {{c1::rosto}}.",
    "A-aula", DIR, "caudal e rostral", 36, "lâminas 36 e 46 e q-0199: rostral não é par de plantar",
    extra="Rostral is used mostly for the brain: the frontal lobe is rostral to the cerebellum." + FIG("encefalo"),
    itens=["L36", "Q0199"], lacuna=SEM + "a busca por rostral caudal só traz núcleos do tronco; nenhum card define os termos"),
 kh("kh-proximal", 1792517964852, "V-pilar", DIR, "proximal", 36, "lâminas 36 e 43", itens=["L36", "L43"]),
 kh("kh-distal", 1792517964853, "V-pilar", DIR, "distal", 36, "lâminas 36 e 43", itens=["L36", "L43"]),
 au("au-proximal", "Num <u>membro</u>, <b>proximal</b> é o que está mais perto da {{c1::raiz}} dele, em direção ao tronco.",
    "A-aula", DIR, "proximal pela raiz do membro", 43, "lâmina 43 e monitoria: o critério de proximal e distal",
    extra="Distal = farther from the root.<br>The middle phalanx lies between the proximal and the distal one.", itens=["L43", "M2"],
    lacuna=SEM + "a busca por proximal distal traz néfron e fármaco; nenhum card dá o critério"),
 kh("kh-palmar", 1792517964860, "A-aula", DIR, "palmar", 36, "lâmina 36: face palmar da mão", itens=["L36"]),
 kh("kh-plantar", 1792517964861, "A-aula", DIR, "plantar", 36, "lâmina 36: face plantar do pé", itens=["L36"]),
 au("au-palmar-plantar", "Na <u>mão</u>, a face oposta à <b>palmar</b> é a {{c1::dorsal}}, e no <u>pé</u> a face que toca o solo é a {{c1::plantar}}.",
    "A-aula", DIR, "palmar/dorsal e plantar/dorsal", 36, "lâmina 36 e q-0199 (P3 da turma 108): pares de opostos",
    extra="Dorsum: the upper side of the foot, tongue and nose, and the back of the hand.<br>Superior points to the vertex, the highest point of the skull.",
    itens=["L36", "Q0199", "MO4"], lacuna=SEM + "nenhum card cobra os pares de faces da mão e do pé"),
 au("au-eixos", ORG("<b>Eixos anatômicos</b>, pela <u>dimensão</u> que medem:<br><br>- altura: {{c1::longitudinal}}<br>- profundidade: {{c1::ântero-posterior}}<br>- largura: {{c2::látero-lateral}}"),
    "V-pilar", DIR, "três eixos", 37, "lâmina 37 e P2 2023: eixos longitudinal, sagital e transversal",
    extra="Longitudinal = vertical. Anteroposterior = sagittal. Laterolateral = transverse." + FIG("eixos"),
    itens=["L37", "Q0262", "Q0200"], lacuna=SEM + "o Kenhub identifica cada eixo na figura, mas nenhum card os reúne pela dimensão"),
 kh("kh-eixo-longitudinal", 1792517964862, "V-pilar", DIR, "eixo longitudinal", 37, "lâmina 37 e P2 2023", nome="Eixo longitudinal", itens=["L37", "Q0200"]),
 kh("kh-eixo-sagital", 1792517964863, "V-pilar", DIR, "eixo ântero-posterior (sagital)", 37, "lâmina 37 e P2 2023", nome="Eixo ântero-posterior", itens=["L37", "Q0200"]),
 kh("kh-eixo-transversal", 1792517964864, "V-pilar", DIR, "eixo látero-lateral (transversal)", 37, "lâmina 37 e P2 2023", nome="Eixo látero-lateral", itens=["L37", "Q0200"]),
 # ---------- H. Termos de relação e de lateralidade (38–46)
 au("au-intermedio-medio", ORG("<b>Estrutura do meio</b>: o nome que ela recebe depende do <u>critério</u>:<br><br>- camadas a partir da <u>pele</u>: {{c1::intermédio}}<br>- distância ao <u>plano mediano</u>: {{c1::intermédio}}<br>- eixo <u>ântero-posterior</u>: {{c2::médio}}<br>- eixo <u>longitudinal</u>: {{c2::médio}}"),
    "V-pilar", REL, "intermédio × médio", 38, "lâminas 38 a 42, roteiro e P2 2023: qual termo usar em cada par",
    extra="Intermediate also serves internal and external.<br>Middle also serves proximal and distal in the limbs.", itens=["L38", "L39", "L42", "R3"],
    lacuna=SEM + "o AnatoKing só tem 'Middle [medius]' solto; nenhum card separa intermédio de médio"),
 kh("kh-superficial", 1792517964856, "A-aula", REL, "superficial", 39, "lâmina 39: camadas em relação à pele", itens=["L39"]),
 kh("kh-profundo", 1792517964857, "A-aula", REL, "profundo", 39, "lâmina 39: camadas em relação à pele", itens=["L39"]),
 au("au-camadas-perna", "No compartimento posterior da perna, entre o gastrocnêmio (<u>superficial</u>) e o tibial posterior (<u>profundo</u>), o músculo <b>sóleo</b> é a camada {{c1::intermédia}}.",
    "A-aula", REL, "exemplo de intermédio em camadas", 39, "lâmina 39: o exemplo da aula",
    extra="Superficial and deep are measured from the skin, whatever the plane." + FIG("camadas-perna"), itens=["L39"],
    lacuna=SEM + "nenhum card usa o termo intermédio em camadas"),
 au("au-serie", "<b>Vastos</b> do quadríceps e <b>cuneiformes</b> do tarso recebem o mesmo <u>trio de nomes</u>: lateral, {{c1::intermédio}} e medial.",
    "R-detalhe", REL, "lateral, intermédio, medial em série", 40, "lâmina 40: estruturas nomeadas pela distância ao plano mediano",
    extra="Named by their distance from the median plane." + FIG("serie-lateral-medial"), itens=["L40"],
    lacuna=SEM + "os cards de vasto e cuneiforme dos acervos são de identificação, não do critério do nome"),
 kh("kh-txt-interno", 1792518705476, "A-aula", REL, "interno em relação a uma cavidade", 41, "cloze do Kenhub em português: interno", itens=["L41"],
    fields_override={"Text": "Em relação a uma <b>cavidade</b> ou órgão, {{c1::interno}} indica o que está <u>mais perto do centro</u>.", "Extra": "Independent of direction: the internal urethral orifice is the upper one."}),
 kh("kh-txt-externo", 1792518705477, "A-aula", REL, "externo em relação a uma cavidade", 41, "cloze do Kenhub em português: externo", itens=["L41"],
    fields_override={"Text": "Em relação a uma <b>cavidade</b> ou órgão, {{c1::externo}} indica o que está <u>mais longe do centro</u>.", "Extra": "For the body as a whole, the skin is the most external layer."}),
 au("au-medio-torax", "No tórax, entre a veia cava inferior (<u>anterior</u>) e a aorta (<u>posterior</u>), o <b>esôfago</b> ocupa a posição {{c1::média}}.",
    "A-aula", REL, "exemplo de médio no eixo ântero-posterior", 42, "lâmina 42: o exemplo da aula",
    extra="Middle is the term for the anteroposterior and longitudinal axes." + FIG("medio"), itens=["L42"],
    lacuna=SEM + "nenhum card usa o termo médio como posição"),
 au("au-lateralidade", ORG("<b>Lateralidade</b>, em relação à linha mediana:<br><br>- <u>com par</u> do outro lado (rins): {{c1::bilateral}}<br>- <u>sem par</u> (baço): {{c1::unilateral}}<br>- do <u>mesmo lado</u> de outra estrutura: {{c2::ipsilateral}}<br>- do <u>lado oposto</u>: {{c2::contralateral}}"),
    "V-pilar", REL, "bilateral, unilateral, ipsilateral, contralateral", 44, "lâmina 44, roteiro e P2 2023 (figura de relações)",
    extra="The spleen is contralateral to the right kidney." + FIG("lateralidade"), itens=["L44", "P23-4", "Q0199"],
    lacuna=SEM + "os cards com ipsilateral e contralateral do AnKing são de síndromes neurológicas; nenhum define os termos"),
 # ---------- I. Regiões e partes do corpo (47)
 au("au-partes", "<b>Tronco</b>: reúne <u>quatro das oito</u> partes do corpo, que são tórax, {{c1::dorso}}, abdome e {{c1::pelve}}.",
    "A-aula", REG, "oito partes do corpo", 47, "lâmina 47 e roteiro: as 8 partes e as 3 regiões",
    extra="The other four are head, neck, upper limb and lower limb." + IMG("khatlas-2960-en.jpg"), itens=["L47"],
    lacuna=SEM + "o Kenhub identifica cada parte, mas nenhum card as reúne"),
 kh("kh-cabeca", 1792517964925, "A-aula", REG, "cabeça", 47, "lâmina 47: partes do corpo", itens=["L47"]),
 kh("kh-pescoco", 1792517964926, "A-aula", REG, "pescoço", 47, "lâmina 47: partes do corpo", itens=["L47"]),
 kh("kh-tronco", 1792517964927, "A-aula", REG, "tronco", 47, "lâmina 47: regiões", itens=["L47"]),
 kh("kh-torax", 1792517964928, "A-aula", REG, "tórax", 47, "lâmina 47: partes do corpo", nome="Tórax", itens=["L47"]),
 kh("kh-dorso", 1792517964931, "A-aula", REG, "dorso", 47, "lâmina 47: partes do corpo", itens=["L47"]),
 kh("kh-abdome", 1792517964929, "A-aula", REG, "abdome", 47, "lâmina 47: partes do corpo", itens=["L47"]),
 kh("kh-pelve", 1792517964930, "A-aula", REG, "pelve", 47, "lâmina 47: partes do corpo", nome="Pelve", itens=["L47"]),
 kh("kh-membro-superior", 1792517964932, "A-aula", REG, "membro superior", 47, "lâmina 47: partes do corpo", itens=["L47"]),
 kh("kh-ombro", 1792517964933, "R-detalhe", REG, "ombro", 47, "segmentos do membro superior (monitoria)", itens=["L47"]),
 kh("kh-braco", 1792517964934, "R-detalhe", REG, "braço", 47, "segmentos do membro superior (monitoria)", itens=["L47"]),
 kh("kh-antebraco", 1792517964936, "R-detalhe", REG, "antebraço", 47, "segmentos do membro superior (monitoria)", itens=["L47"]),
 kh("kh-mao", 1792517964938, "R-detalhe", REG, "mão", 47, "segmentos do membro superior (monitoria)", itens=["L47"]),
 kh("kh-membro-inferior", 1792517964939, "A-aula", REG, "membro inferior", 47, "lâmina 47: partes do corpo", itens=["L47"]),
 au("au-regioes-mi", ORG("<b>Regiões do membro inferior</b>, pelo <u>nome anatômico</u>:<br><br>- coxa: região {{c1::femoral}}<br>- joelho: região {{c1::genicular}}<br>- perna: região {{c2::crural}}<br>- tornozelo: região {{c2::talocrural}}"),
    "A-aula", REG, "regiões femoral, genicular, crural e talocrural", 47, "lâmina 47: as regiões numeradas do membro inferior",
    extra="Each has an anterior and a posterior region. The posterior genicular region is the popliteal one.<br>The gluteal region lies above the posterior thigh.",
    itens=["L47"], lacuna=SEM + "o Kenhub usa coxa, joelho, perna e tornozelo; nenhum card dá o nome anatômico da região"),
 kh("kh-quadril", 1792517964941, "R-detalhe", REG, "quadril", 47, "segmentos do membro inferior (monitoria)", itens=["L47"]),
 kh("kh-glutea", 1792517964917, "A-aula", REG, "região glútea", 47, "lâmina 47: região 1 da vista posterior", itens=["L47"]),
 kh("kh-coxa", 1792517964940, "A-aula", REG, "coxa (região femoral)", 47, "lâmina 47: regiões 2 e 3", itens=["L47"]),
 kh("kh-joelho", 1792517964942, "A-aula", REG, "joelho (região genicular)", 47, "lâmina 47: regiões 4 e 5", itens=["L47"]),
 kh("kh-perna", 1792517964943, "A-aula", REG, "perna (região crural)", 47, "lâmina 47: regiões 6 e 7", itens=["L47"]),
 kh("kh-tornozelo", 1792517964944, "A-aula", REG, "tornozelo (região talocrural)", 47, "lâmina 47: regiões 8 e 9", itens=["L47"]),
 kh("kh-pe", 1792517964945, "A-aula", REG, "pé", 47, "lâmina 47: região 10", itens=["L47"]),
 # ---------- J. Cavidades do corpo (48–63)
 au("au-cav-funcao", "<b>Cavidades do corpo</b>: protegem, separam e {{c1::sustentam}} os <u>órgãos internos</u>, e são <u>delimitadas</u> por ossos, {{c1::músculos}} e ligamentos.",
    "R-detalhe", CAV, "função e limites das cavidades", 48, "lâmina 48: para que servem as cavidades",
    extra="Two cavities follow from pachymery: dorsal (neural) and ventral (visceral)." + FIG("cavidades"), itens=["L48", "R1"],
    lacuna=SEM + "nenhum card dá a função geral das cavidades do corpo"),
 kh("kh-cav-dorsal", 1792517964947, "V-pilar", CAV, "cavidade dorsal", 49, "lâminas 49 e 50 e P2 2023", nome="Cavidade dorsal", itens=["L49", "L50"]),
 kh("kh-cav-craniana", 1792517964948, "A-aula", CAV, "cavidade craniana", 50, "lâmina 50", itens=["L50"]),
 kh("kh-canal-vertebral", 1792517964949, "A-aula", CAV, "canal vertebral", 50, "lâmina 50", itens=["L50"]),
 au("au-dorsal-conteudo", "<b>Cavidade dorsal</b>: a <u>cavidade craniana</u> aloja o {{c1::encéfalo}} e o <u>canal vertebral</u> aloja a {{c1::medula espinal}}.",
    "A-aula", CAV, "conteúdo da cavidade dorsal", 50, "lâmina 50 e P2 2023",
    extra="Both are bounded by bone and lined by the meninges, with cerebrospinal fluid.", itens=["L50", "P23-1"],
    lacuna=SEM + "o Kenhub só identifica as cavidades; nenhum card dá o conteúdo das duas juntas"),
 kh("kh-cav-ventral", 1792517964946, "V-pilar", CAV, "cavidade ventral", 51, "lâmina 51 e P2 2023", nome="Cavidade ventral", itens=["L51"]),
 au("au-dorsal-ventral", "<b>Cavidade ventral</b>: é <u>descontínua</u> porque o músculo {{c1::diafragma}} a divide em torácica e {{c1::abdominopélvica}}, enquanto a dorsal é contínua.",
    "V-pilar", CAV, "dorsal contínua × ventral descontínua", 51, "lâminas 49 e 51, roteiro e P2 2023 (a alternativa incorreta troca as duas)",
    extra="The dorsal cavity shares meninges and cerebrospinal fluid along its whole length.", itens=["L49", "L51", "P23-1", "R1"],
    lacuna=SEM + "nenhum card cobra a continuidade das cavidades"),
 kh("kh-diafragma", 1792571968948, "V-pilar", CAV, "músculo diafragma", 51, "lâminas 51 e 58: o músculo que separa as cavidades", itens=["L51", "L58", "R1"]),
 kh("kh-cav-toracica", 1792517964950, "A-aula", CAV, "cavidade torácica", 53, "lâmina 53", itens=["L53"]),
 au("au-toracica", ORG("<b>Cavidade torácica</b>, o que cada parte contém:<br><br>- <u>pulmões</u>: cavidades {{c1::pleurais}}<br>- <u>coração</u>: cavidade {{c1::do pericárdio}}<br>- grandes vasos, esôfago, traqueia e <u>timo</u>: {{c2::mediastino}}"),
    "V-pilar", CAV, "subdivisões da cavidade torácica", 53, "lâminas 53 a 57, roteiro e P2 2023",
    extra="The pericardial cavity lies inside the mediastinum." + IMG("khatlas-1989-en.jpg"), itens=["L53", "L55", "L56", "L57", "P23-2"],
    lacuna=SEM + "o AnatoKing só lista conteúdo do tórax numa figura; nenhum card reúne as partes da cavidade torácica"),
 au("au-caixa", "<b>Caixa torácica</b>: <u>esterno</u>, {{c1::costelas}} e vértebras torácicas, fechada <u>embaixo</u> pelo músculo {{c1::diafragma}}.",
    "A-aula", CAV, "componentes da caixa torácica", 54, "lâmina 54 e roteiro: o que compõe a caixa torácica",
    extra="The thoracic muscles complete the wall.", itens=["L54"], lacuna=SEM + "a nota Kenhub 'Caixa torácica' tem figura que não mostra a caixa; nenhum outro card a define"),
 kh("kh-cav-pleural", 1792517964958, "A-aula", CAV, "cavidade pleural", 55, "lâmina 55", itens=["L55"]),
 kh("kh-mediastino", 1792603706965, "A-aula", CAV, "mediastino", 56, "lâmina 56", itens=["L56"]),
 K(1486952361607, "A-step", CAV, "timo no mediastino", 56, "a lâmina 56 lista o timo no mediastino; o AnKing diz em que parte", itens=["L56"]),
 kh("kh-cav-pericardio", 1792517964959, "A-aula", CAV, "cavidade do pericárdio", 57, "lâmina 57", nome="Cavidade do pericárdio", itens=["L57"]),
 io("io-centro-tendineo", "Central tendon of the diaphragm", "azul", CAV, 58, "lâmina 58: centro tendíneo na figura da aula", ["L58"],
    rects=[_DIAF[3]], mask_rects=_DIAF[:3], clip=_P58, title_size=30, remarks="Tendinous center pierced by the <b>inferior vena cava</b>"),
 io("io-forame-veia-cava", "Caval opening (vena caval foramen)", "azul", CAV, 58, "lâmina 58: forame da veia cava na figura da aula", ["L58"],
    rects=[_DIAF[1]], mask_rects=[_DIAF[0], _DIAF[2], _DIAF[3]], clip=_P58, title_size=30, remarks="Lets the <b>inferior vena cava</b> cross the diaphragm at T8"),
 kh("kh-txt-forame-veia-cava", 1792571969381, "A-aula", CAV, "forame da veia cava no centro tendíneo", 58, "cloze do Kenhub em português (F-20261115-CLAUDE-06: Kenhub antes de cloze do slide)", itens=["L58"],
    fields_override={"Text": "No <b>diafragma</b>, o forame da veia cava se abre, em <u>T8</u>, no {{c1::centro tendíneo}}.", "Extra": "It lies in the tendinous part, so the contracting muscle does not squeeze the vein." + FIG("diafragma")}),
 K(1474511925850, "A-step", CAV, "veia cava inferior atravessa o diafragma em T8", 58, "nível da passagem que a lâmina 58 mostra", itens=["L58"]),
 io("io-hiato-esofagico", "Esophageal hiatus", "azul", CAV, 58, "lâmina 58: hiato esofágico na figura da aula", ["L58"],
    rects=[_DIAF[2]], mask_rects=[_DIAF[0], _DIAF[1], _DIAF[3]], clip=_P58, title_size=30, remarks="Lets the <b>esophagus</b> and vagus nerves pass at T10"),
 K(1474511934874, "A-step", CAV, "esôfago e vagos atravessam o diafragma em T10", 58, "nível da passagem que a lâmina 58 mostra", itens=["L58"]),
 kh("kh-hiato-aortico", 1792571969275, "A-aula", CAV, "hiato aórtico", 58, "lâmina 58: hiato aórtico", itens=["L58"]),
 K(1474511944771, "A-step", CAV, "aorta, ducto torácico e ázigo atravessam o diafragma em T12", 58, "nível da passagem que a lâmina 58 mostra", itens=["L58"]),
 kh("kh-cav-abdominopelvica", 1792517964951, "A-aula", CAV, "cavidade abdominopélvica", 59, "lâmina 59", itens=["L59"]),
 kh("kh-txt-cav-abdominal", 1792518705480, "A-aula", CAV, "conteúdo da cavidade abdominal", 60, "cloze do Kenhub em português: cavidade abdominal", itens=["L60"],
    fields_override={"Text": "A {{c1::cavidade abdominal}} contém a maior parte do <b>sistema digestório</b>, os <u>rins</u> e as suprarrenais.", "Extra": "It is the upper part of the abdominopelvic cavity."}),
 au("au-abd-limites", "<b>Cavidade abdominal</b>: é fechada na frente e dos lados pela musculatura abdominal <u>ântero-lateral</u> e <u>atrás</u> pela musculatura {{c1::profunda posterior}}.",
    "A-aula", CAV, "limites musculares da cavidade abdominal", 61, "lâmina 61 e P2 2023 (alternativa incorreta: 'musculatura apenas anteriormente')",
    extra="The diaphragm is the roof, and the lumbar spine lies behind.", itens=["L59", "L61", "P23-2"],
    lacuna=SEM + "nenhum card dá os limites da cavidade abdominal"),
 kh("kh-cav-pelvica", 1792517964952, "A-aula", CAV, "cavidade pélvica", 60, "lâminas 60 e 62", itens=["L60", "L62"]),
 au("au-pelvica-conteudo", "<b>Cavidade pélvica</b>: contém a {{c1::bexiga urinária}}, parte do <u>intestino grosso</u> e os órgãos {{c1::reprodutores}} <u>internos</u>.",
    "A-aula", CAV, "conteúdo da cavidade pélvica", 60, "lâmina 60: abdominal × pélvica",
    extra="The abdominal cavity holds the kidneys, adrenals, stomach, spleen, liver, gallbladder, pancreas and most of the intestine.", itens=["L60"],
    lacuna=SEM + "o cloze do Kenhub cobre a cavidade abdominal; falta o conteúdo da pélvica"),
 au("au-pelve-limite", "<b>Cavidade pélvica</b>: é fechada <u>inferiormente</u> pelo assoalho pélvico, o {{c1::períneo}}.",
    "A-aula", CAV, "limite inferior da cavidade pélvica", 62, "lâmina 62 e P2 2023",
    extra="The bony pelvis forms its walls.", itens=["L62", "P23-2"], lacuna=SEM + "nenhum card dá o limite inferior da cavidade pélvica"),
 au("au-abdominopelvica", "<b>Cavidade abdominopélvica</b>: o <u>limite virtual</u> entre a parte abdominal e a pélvica é dado pela {{c1::pelve óssea}}.",
    "V-pilar", CAV, "limite entre cavidade abdominal e pélvica", 63, "lâmina 63, roteiro e P2 2023 (pelve verdadeira)",
    extra="At the pelvic inlet. The true pelvis lies below it.<br>The two parts are continuous, with no wall between them.",
    itens=["L59", "L63", "P23-3", "R2"], lacuna=SEM + "o Kenhub identifica a abertura superior da pelve; nenhum card diz que ela separa as duas cavidades"),
 kh("kh-abertura-superior-pelve", 1792601428811, "A-aula", CAV, "abertura superior da pelve", 63, "lâmina 63: o limite entre as cavidades", itens=["L63", "P23-3"]),
 # ---------- faltas de completude apontadas pelo revisor único (15/11)
 au("au-subdisciplinas", "<b>Anatomia macroscópica</b>: liga-se a ramos <u>microscópicos</u> e do desenvolvimento, que são a {{c1::histologia}}, a biologia celular e a {{c1::embriologia}}.",
    "R-detalhe", FOR, "subdisciplinas da anatomia", 4, "lâmina 4: subdisciplinas",
    extra="Evolutionary biology is the fourth link shown on the slide.", itens=["L4"], lacuna=SEM + "nenhum card liga a anatomia às suas subdisciplinas"),
 au("au-pelve-sexo", ORG("<b>Pelve</b>, variação por sexo:<br><br>- ângulo subpúbico <u>80–85°</u>, abertura superior circular: {{c1::feminina}}<br>- ângulo subpúbico <u>50–60°</u>, abertura superior em coração: {{c1::masculina}}"),
    "A-aula", CON, "pelve feminina × masculina", 22, "lâmina 22: sexo como fator de variação, com a figura das duas pelves",
    extra="The wider, rounder female pelvis suits childbirth." + FIG("pelve-sexo"), itens=["L22", "M1"],
    lacuna=SEM + "os acervos não têm a comparação das pelves no nível desta lâmina"),
 au("au-corte-pe", "Como o <u>eixo longitudinal do pé</u> é horizontal, o corte <b>transverso</b> do pé fica no plano {{c1::frontal}} (coronal).",
    "A-aula", PLA, "corte transverso do pé no plano frontal", 35, "lâmina 35 e Moore: a relação central da lâmina",
    extra="A transverse cut is always perpendicular to the long axis of the part.<br>Across the foot, it separates a front part from a back part.", itens=["L35"],
    lacuna=SEM + "nenhum card traz o plano do corte transverso do pé"),
 au("au-planos-cortes", "No encéfalo, os planos <u>mediano</u> e <u>frontal</u> dão cortes {{c1::longitudinais}}, e o plano <b>transverso</b> dá o corte transverso.",
    "A-aula", REL, "plano × corte", 46, "lâminas 34 e 46: que corte cada plano produz",
    extra="The median and frontal planes are vertical, parallel to the long axis, so both give longitudinal cuts." + FIG("encefalo"), itens=["L46", "L34"],
    lacuna=SEM + "nenhum card liga os planos aos cortes"),
 au("au-diafragma-niveis", ORG("<b>Passagens do diafragma</b>, por nível:<br><br>- forame da <u>veia cava</u>: {{c1::T8}}<br>- hiato <u>esofágico</u>, com os vagos: {{c1::T10}}<br>- hiato <u>aórtico</u>, com ducto torácico e ázigo: {{c2::T12}}"),
    "A-aula", CAV, "níveis das passagens do diafragma", 58, "lâmina 58 e pedido de Davi no comentário da nota 1790972065310: organizador de quem atravessa o diafragma",
    extra="I (IVC) ate (8) ten (10) eggs (esophagus) at (aorta) twelve (12)." + FIG("diafragma"), itens=["L58"],
    lacuna="os três cards do AnKing (T8, T10, T12) entram associados; falta o organizador que os reúne, pedido por Davi no comentário da cópia viva"),
]

import json as _json
_COR = _json.loads((HERE / "correcoes-revisor.json").read_text())  # frente e verso corrigidos pelo revisor único (15/11), com as decisões do executor
for _c in CARDS:
    if _c["key"] in _COR:
        _c["text"], _c["extra"] = _COR[_c["key"]]["text"], _COR[_c["key"]]["extra"]
def _dividir(cards, chave, n, ordem=None):
    """Organizador com mais de 3 lacunas vira duas notas com o mesmo título (MODELOS-AUTORAL C4, 16/11): as n primeiras linhas e o resto."""
    i = next(k for k, c in enumerate(cards) if c["key"] == chave)
    c = cards[i]; m = _re.match(r'(<div data-nebli-organizacao="true">)(.*?<br><br>)(.*)(</div>)$', c["text"], _re.S); assert m, chave
    linhas = m.group(3).split("<br>")
    if ordem: linhas = [linhas[k] for k in ordem]
    novos = []
    for suf, ls in zip("ab", (linhas[:n], linhas[n:])):
        d = dict(c); d["key"] = f"{chave}-{suf}"; d["itens"] = list(c["itens"]); d["espelhos"] = list(c.get("espelhos", []))
        idx = {}; corpo = "<br>".join(ls)
        corpo = _re.sub(r"\{\{c(\d+)::", lambda x: "{{c%d::" % idx.setdefault(x.group(1), len(idx) + 1), corpo)
        d["text"] = m.group(1) + m.group(2) + corpo + m.group(4)
        if suf == "b": d["extra"] = _re.sub(r"(<br>)*<img[^>]+>", "", c["extra"])
        novos.append(d)
    cards[i:i + 1] = novos
for _k, _n, _o in (("au-formas-1", 2, None), ("au-termo-descritivo", 2, None), ("au-fatores", 3, None), ("au-principios", 2, None), ("au-planos", 2, None),
                   ("au-intermedio-medio", 3, [0, 1, 3, 2, 4]), ("au-lateralidade", 2, None), ("au-regioes-mi", 2, None)):
    _dividir(CARDS, _k, _n, _o)
_COR2 = _json.loads((HERE / "correcoes-divisao.json").read_text())  # ajustes do revisor nas metades dos organizadores divididos
for _c in CARDS:
    if _c["key"] in _COR2:
        _c["text"], _c["extra"] = _COR2[_c["key"]]["text"], _COR2[_c["key"]]["extra"]
_IO = [c for c in CARDS if c["kind"] == "slideio"]  # IO da lâmina já traz cor e motivo; entra depois do finalizar
CARDS[:] = [c for c in CARDS if c["kind"] != "slideio"]
# F-20261116-CLAUDE-03: cloze de estrutura localizável sem figura ganha a imagem do Kenhub (nota de referência, marca preservada)
_KHIMG = {"au-posicao": "khref-7bb53d9b470d36ac79b9-back.jpg", "au-axial": "khref-3d1c28e985ec57c0414d-back.jpg", "au-dorsal-conteudo": "khref-1000c5dbe7b95df30ef4-back.jpg", "au-pelvica-conteudo": "khref-cf8a05f95e17e8fb0887-back.jpg", "au-eponimo": "khref-dc13a974435431f523ae-back.jpg", "au-termo-descritivo-a": "khref-792fd34e36d993ee8a27-back.jpg", "au-termo-descritivo-b": "khref-02da5160b0da6f25a251-back.jpg", "au-polegar": "khref-d8e8b27509a9185b2d6f-back.jpg", "au-proximal": "khref-da68b4cd6bda16421f02-back.jpg", "au-palmar-plantar": "khref-37a694797a5443be55b6-back.jpg", "au-caudal-rostral": "khref-a183e93b34d9760f3ad3-back.jpg", "au-abdominopelvica": "khref-c78ac582eb1786019046-back.jpg", "au-cav-funcao": "khref-ventral-body-cavity-5297cce3-back.jpg", "au-regioes-mi-b": "khref-b4ddb71042210a3abb0f-back.jpg"}
for _c in CARDS:
    if _c["key"] in _KHIMG and "<img" not in (_c.get("extra") or ""):
        _c["extra"] = (_c.get("extra") or "") + IMG(_KHIMG[_c["key"]])
finalizar(CARDS, HERE, BUSCA)
CARDS.extend(_IO)
for _c in CARDS:
    if _c["kind"] == "autoral" and not _c.get("busca"):
        _c["busca"] = BUSCA + _c["lacuna"]
for _c in CARDS:
    if _c["kind"] == "compartilhado" and not _c.get("itens"):
        _c["itens"] = ["L58"]  # níveis T8, T10 e T12 das passagens do diafragma (cópias vivas da UC08 Anatomia 01)

VERSO = {"ak1486952361607": "Where T cells mature. It shrinks after puberty"}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "khref-ventral-body-cavity-5297cce3-back.jpg": "figura do Kenhub (nota de referência, marca preservada): corpo de perfil com a cavidade ventral em verde e a dorsal em lilás",
 "khref-7bb53d9b470d36ac79b9-back.jpg": "figura do Kenhub (nota de referência, marca preservada): posição anatômica em destaque",
 "khref-3d1c28e985ec57c0414d-back.jpg": "figura do Kenhub (nota de referência, marca preservada): plano transversal em destaque",
 "khref-0c0b55f8dc651cb94d92-back.jpg": "figura do Kenhub (nota de referência, marca preservada): caixa torácica em destaque",
 "khref-1000c5dbe7b95df30ef4-back.jpg": "figura do Kenhub (nota de referência, marca preservada): medula espinal em destaque",
 "khref-cf8a05f95e17e8fb0887-back.jpg": "figura do Kenhub (nota de referência, marca preservada): bexiga em destaque",
 "khref-dc13a974435431f523ae-back.jpg": "figura do Kenhub (nota de referência, marca preservada): tuba auditiva em destaque",
 "khref-792fd34e36d993ee8a27-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo piriforme em destaque",
 "khref-02da5160b0da6f25a251-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo temporal em destaque",
 "khref-d8e8b27509a9185b2d6f-back.jpg": "figura do Kenhub (nota de referência, marca preservada): polegar em destaque",
 "khref-a5ca5df3366a9f00dbf1-back.jpg": "figura do Kenhub (nota de referência, marca preservada): plano mediano em destaque",
 "khref-da68b4cd6bda16421f02-back.jpg": "figura do Kenhub (nota de referência, marca preservada): proximal em destaque",
 "khref-37a694797a5443be55b6-back.jpg": "figura do Kenhub (nota de referência, marca preservada): palma da mão em destaque",
 "khref-a183e93b34d9760f3ad3-back.jpg": "figura do Kenhub (nota de referência, marca preservada): rostral em destaque",
 "khref-c78ac582eb1786019046-back.jpg": "figura do Kenhub (nota de referência, marca preservada): abertura superior da pelve em destaque",
 "khref-da5467a8ea4f8fe16819-back.jpg": "figura do Kenhub (nota de referência, marca preservada): cavidade torácica em destaque",
 "khref-b4ddb71042210a3abb0f-back.jpg": "figura do Kenhub (nota de referência, marca preservada): perna em destaque",
 "nebli-uc02-an01-biotipo-altura.png": "três silhuetas da lâmina 25 com os nomes brevilíneo, mediolíneo e longilíneo embaixo; mostra a proporção tronco/membros",
 "nebli-uc02-an01-biotipo-composicao.png": "três pares de silhuetas da lâmina 26 com ectomorfo, mesomorfo e endomorfo; mostra a composição corporal",
 "nebli-uc02-an01-principios.png": "lâmina 27: antímeros, metâmeros e paquímeros desenhados sobre o corpo, com o nome de cada princípio",
 "nebli-uc02-an01-estratimeria.png": "lâmina 28: corte da perna com pele, tela subcutânea, fáscia muscular, músculo e osso apontados",
 "nebli-uc02-an01-delimitacao.png": "lâmina 29: caixas vermelhas tangentes ao corpo mostrando os seis planos de delimitação",
 "nebli-uc02-an01-planos-seccao.png": "lâmina 31: os quatro planos de secção numerados sobre o corpo, com a linha mediana",
 "nebli-uc02-an01-cortes.png": "lâmina 34: osso e cilindro cortados no sentido longitudinal, transverso e oblíquo",
 "nebli-uc02-an01-eixos.png": "lâmina 37: os três eixos como setas sobre o corpo, com o nome e a dimensão de cada um",
 "nebli-uc02-an01-camadas-perna.png": "lâmina 39: corte da perna com gastrocnêmio superficial, sóleo intermédio e tibial posterior profundo",
 "nebli-uc02-an01-medio.png": "lâmina 42: corte do tórax (cava, esôfago, aorta) e corte mediano da cabeça (cavidades craniana, nasal, oral)",
 "nebli-uc02-an01-lateralidade.png": "lâmina 44: vísceras com os rótulos bilateral, unilateral, ipsilateral e contralateral",
 "nebli-uc02-an01-partes-corpo.png": "lâmina 47: corpo colorido pelas oito partes, com a legenda de cores",
 "nebli-uc02-an01-cavidades.png": "lâmina 48: perfil do corpo com cavidades dorsal e ventral e suas subdivisões",
 "nebli-uc02-an01-intermediarias.png": "lâmina 30: joelho com os pontos superolateral, inferolateral e inferomedial",
 "nebli-uc02-an01-serie-lateral-medial.png": "lâmina 40: vastos do quadríceps e cuneiformes do tarso com lateral, intermédio e medial",
 "nebli-uc02-an01-encefalo.png": "lâmina 46: encéfalo em três planos de corte com os exemplos de cranial, caudal e rostral",
 "khatlas-1252-en.jpg": "figura de atlas do Kenhub com planos, eixos e termos direcionais apontados de uma vez (várias setas), sem marca d'água",
 "nebli-uc02-an01-pelve-sexo.png": "lâmina 22: pelve feminina e masculina lado a lado, com ângulo subpúbico e forma da abertura superior; sem o rodapé de crédito",
 "nebli-uc02-an01-diafragma.png": "lâmina 58: caixa torácica e diafragma em vista inferior com centro tendíneo, forame da veia cava e hiatos esofágico e aórtico",
 "khatlas-2960-en.jpg": "figura de atlas do Kenhub com as regiões e partes do corpo apontadas de uma vez (várias setas): relação entre as partes",
 "khatlas-1989-en.jpg": "figura de atlas do Kenhub com as cavidades do corpo rotuladas de uma vez",
}
REVISAO = {}
ESCOPO = {"objetivo": "A linguagem da anatomia: posição anatômica, planos, eixos, direções, termos de relação e lateralidade, conceitos de variação, princípios de construção e cavidades do corpo.",
          "centrais": [("posição anatômica", "kh-posicao-anatomica", "au-posicao"),
                       ("variação, anomalia e monstruosidade", "au-conceitos"), ("princípios de construção do corpo", "au-principios-a", "au-principios-b"),
                       ("planos de secção", "au-planos-a", "au-planos-b", "kh-plano-mediano", "kh-plano-sagital", "kh-txt-coronal", "kh-plano-transverso"),
                       ("eixos", "au-eixos", "kh-eixo-longitudinal", "kh-eixo-sagital", "kh-eixo-transversal"),
                       ("medial e lateral, proximal e distal", "kh-medial", "kh-lateral", "kh-proximal", "kh-distal"),
                       ("intermédio × médio", "au-intermedio-medio-a", "au-intermedio-medio-b"), ("lateralidade", "au-lateralidade-a", "au-lateralidade-b"),
                       ("cavidade dorsal × ventral e suas divisões", "kh-cav-dorsal", "kh-cav-ventral", "au-dorsal-ventral", "kh-diafragma", "au-toracica", "au-abdominopelvica")],
          "exemplos": ["músculos e ossos usados como exemplo de termo (sóleo, vastos, cuneiformes)"],
          "outras_aulas": ["termos de movimento: Anatomia 03 Articulações", "subdivisões do mediastino: tórax"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
