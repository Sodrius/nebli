# Especificação — Generalidades sobre os músculos (UC02 P2, Anatomia; Profa. Katiúcia Paiva; 57 lâminas em duas partes).
# Linha de Davi para anatomia da UC02 (F-20261115-CLAUDE-04 e -06): IO do Kenhub de toda estrutura da aula › AnKing ligado › cloze do slide;
# Kenhub em IO sempre antes de IO ou cloze do slide; figura com um destaque para identificar, várias setas para relação; sem figura repetida.
# Organizador com no máximo 3 lacunas por card (MODELOS-AUTORAL C4, 16/11). Ordem = lâminas. Frente em português, verso em inglês.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, acervo, ORG, finalizar, _call

PIPELINE_VERSAO = 20
_MC = "figura de largura fixa pequena, crédito de imagem e link de vídeo retirados do verso; fica uma linha curta com o que a aula diz"
REESCRITA_MOTIVOS = {"ak1559489248211": {"Extra": _MC},
                     "ak1471461090359": {"Extra": "figura de largura fixa trocada por largura responsiva; o resto do verso do AnKing fica"}}
_ASS = "alteração feita pela aula de origem da cópia NEBLI viva (outra corrida); esta corrida só associa a nota à aula de músculos e não mexe no texto"
for _k in ("sh-1794562442813", "sh-1792341127832", "sh-1792329944339", "sh-1792240568342"):
    REESCRITA_MOTIVOS[_k] = {"Text": _ASS, "Extra": _ASS}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-an04-20261116a"
SHORT = "u2an04"
LESSON = "2026-uc02-anatomia-04-musculos"
DECK = "NEBLI::UC02::P2::Anatomia::13 Generalidades dos músculos"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (com Parte E e C4 de 16/11) + GUIA-4 + pipeline v20, 16/11/2026 (F-20261115-CLAUDE-04 e -06, F-20261116-CLAUDE-01 e -02)"
_FIGS = ["peristalse", "composicao", "fascia-camadas", "fascia-funcoes", "envoltorios", "compartimentos", "retinaculos", "tendao", "bainhas", "aponeuroses", "padroes",
         "peniforme", "ventres", "insercoes", "intrinseca", "biarticular", "alavanca-1", "alavanca-2", "alavanca-3", "unidade-motora", "contracoes",
         "hipertrofia", "funcional", "pares", "origem", "classes"]
MEDIA = {f"nebli-uc02-an04-{n}.png": f"img/nebli-uc02-an04-{n}.png" for n in _FIGS}
BUSCA = ("Três caminhos (16/11): Kenhub da Referência Externa por nome de cada músculo e estrutura da aula (busca/kenhub-inventario.txt); palavra-chave em AnKing e "
         "Referências Externas (busca/anking.txt: smooth/cardiac/skeletal muscle, peristalsis, sphincter, fascia, compartment syndrome, tendon, Golgi tendon organ, "
         "epimysium, aponeurosis, retinaculum, pennate, lever, motor unit, muscle tone, isometric, hypertrophy, atrophy, agonist/antagonist, stretch reflex, "
         "origin/insertion); significado em todos os acervos (busca/semantica.jsonl). ")
L = LESSON
K = lambda nid, cod, bloco, alvo, slide, motivo, **kw: acervo(nid, cod, bloco, alvo, slide, motivo, lesson=L, run_id=RUN_ID, **kw)
FUN, TIP, ESQ, CLA, ALA, CON, FNC = ("A-funcoes", "B-tipos-e-musculo-liso", "C-esqueletico-fascias-e-tendoes", "D-classificacao-anatomica", "E-alavancas",
                                     "F-contracao-tonus-e-volume", "G-classificacao-funcional")
_CORN = {"V": "verde", "A": "azul", "R": "rosa"}
def KH(key, nid, cod, bloco, alvo, slide, motivo, itens):
    """IO do Kenhub; se a nota já tem cópia NEBLI viva em outra aula, entra por associação, sem duplicar."""
    vivas = _call("findNotes", query=f'"tag:NEBLI::source::nid-{nid}" -"tag:NEBLI::retirado::*" -"tag:NEBLI::run::{RUN_ID}"')
    if vivas:
        return sh(vivas[0], _CORN[cod[0]], bloco, alvo, slide, motivo + "; a nota já é de outra aula e entra aqui por associação", itens=list(itens))
    return kh("kh-" + key, nid, cod, bloco, alvo, slide, motivo, itens=list(itens))
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: IMG(f"nebli-uc02-an04-{n}.png")
SEM = "busquei em AnKing, MCAT, AnatoKing, Dope, BlueLink e Kenhub (busca/anking.txt e semantica.jsonl); "
CLI = SEM + "o AnKing só tem a clínica e a fisiologia (lesões de nervo, reflexos, síndrome compartimental); "
NOM = lambda t: ORG("<b>Nomes de músculos</b>, " + t)


def _m(pares, cod, slide, itens, motivo, bloco=CLA):
    return [kh("kh-" + k, nid, cod, bloco, alvo, slide, motivo, itens=list(itens)) for k, nid, alvo in pares]


EXCLUIDOS = [
 (1515723358443, "AnKing síndrome compartimental de membro (pressão, cinco Ps, conduta) e demais cards de compartimento: clínica cirúrgica; a aula só cita a síndrome tibial anterior e a fasciotomia, que ficam num cloze rosa"),
 (1496352026512, "AnKing túnel do carpo, de Quervain e demais cards com retináculo: clínica e anatomia regional do punho, fora da aula"),
 (1480391549216, "AnKing e MCAT do reflexo de estiramento (fibras Ia, fuso muscular, clônus): fisiologia do reflexo, de outra aula; aqui o reflexo miotático é só exemplo de contração reflexa"),
 (1561041697405, "MCAT hipotonia ('floppy baby'), hiporreflexia e sinais de neurônio motor: semiologia neurológica, fora da aula"),
 (1590830715844, "MCAT 'atrophy is loss of skeletal muscle volume' e 'hypotonia is decrease in tone': lacuna de cinco palavras e texto em fonte branca; o conteúdo entra pelos clozes das lâminas 51 e 55"),
 (1559488983062, "MCAT 'skeletal muscle is under voluntary control', 'tendons attach bones to muscles' (1559498226377) e 'antagonistic muscle pairs' (1559489537746): respostas de sim ou não, trocáveis ou que saem pela própria frase, e repetem os organizadores da aula (revisor único, 16/11)"),
 (1556157808107, "MCAT 'peristalsis is the contraction and relaxation of muscles that propels food': lacuna de sete palavras; a peristalse entra pelo cloze da lâmina 7, com as duas camadas"),
 (1559494240141, "MCAT 'smooth muscle … does not have the striations' e 'skeletal muscle is striated': lacunas longas ou de sim e não; os critérios entram pelo organizador da lâmina 5"),
 (1559359993468, "MCAT esfíncter interno da uretra (liso, parassimpático): anatomia do trato urinário, de outra aula; o par esfíncter liso × esquelético entra pelos IO do ânus"),
 (1559399504875, "MCAT piloereção: lacuna de frase inteira; o eretor do pelo entra pelo IO do Kenhub"),
 (1482022061641, "AnKing contrações tônicas e fásicas do músculo liso gastrintestinal, VIP, motilina: fisiologia do digestório (UC08)"),
 (1792603707180, "Kenhub fibra muscular, miofibrila e sarcômero, e as camadas da bainha do tendão: a nota de três estruturas num card só fica fora; miofibrila e sarcômero entram pelas notas próprias do Kenhub, e a hierarquia pelo cloze da lâmina 16"),
 (1792601429471, "Kenhub ventres anterior e posterior do digástrico e demais músculos de cada região (oblíquo interno, flexor ulnar do carpo, vastos): anatomia regional; a aula usa um exemplo por critério"),
]
FORA_DO_RECORTE = []
ESTRUTURAS_FORA = {
 "Subserosa": "a aula dá a fáscia subserosa da parede do corpo; a subserosa do Kenhub é a camada da parede das vísceras, da Histologia",
 "Capilar": "citado só na vascularização do músculo; o capilar é card da Anatomia 05",
 "Cápsula": "palavra dentro de 'cápsula articular', que tem card",
 "Central": "palavra comum no texto (direção ou adjetivo), não a estrutura do Kenhub",
 "Radial": "palavra comum no texto (direção ou adjetivo), não a estrutura do Kenhub",
 "Ulnar": "palavra comum no texto (direção ou adjetivo), não a estrutura do Kenhub",
 "Pelos": "palavra comum no texto (pelos músculos), não a estrutura",
 "Crânio": "osso citado só como ponto de fixação ou exemplo; é card da Anatomia 02",
 "Escápula": "osso citado só como ponto de fixação ou exemplo; é card da Anatomia 02",
 "Tíbia": "osso citado só como ponto de fixação ou exemplo; é card da Anatomia 02",
 "Osso temporal": "o roteiro prático pede o músculo temporal, que tem card; o osso é da Anatomia 02",
 "Intestino delgado": "órgão citado só como exemplo de peristalse; é de outra UC",
 "Mitocôndria": "organela citada só na hipertrofia; é da Biologia Celular",
 "Mucosa": "citada só como local de músculo liso; é da Histologia",
 "Serosa": "citada só para situar a fáscia subserosa, que tem card; a serosa é da Histologia",
 "Ossificação intramembranosa": "aparece no gabarito da prova em item de ossos; é da Anatomia 02",
 "Tecido adiposo": "tecido citado só na composição das fáscias e dos tendões; é assunto da Histologia",
 "Tecido conjuntivo": "tecido citado só na composição das fáscias e dos tendões; é assunto da Histologia",
 "Tecido conjuntivo denso": "tecido citado só na composição das fáscias e dos tendões; é assunto da Histologia",
 "Tecido conjuntivo frouxo": "tecido citado só na composição das fáscias e dos tendões; é assunto da Histologia"
}

CARDS = [
 # ---------- A. Funções (lâminas 3–4)
 # ---------- estruturas citadas nas fontes e achadas pelo gate nebli.estruturas (F-20261116-CLAUDE-03)
 KH("articulacao-atlanto-occipital", 1792571968689, "A-aula", ALA, "articulação atlanto-occipital", 45, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L45"]),
 KH("capsula-articular", 1792517965047, "R-detalhe", ALA, "cápsula articular", 45, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["Q0209"]),
 KH("miofibrila", 1792603707181, "R-detalhe", CON, "miofibrila", 54, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L54"]),
 KH("sarcomero", 1792603707183, "R-detalhe", ESQ, "sarcômero", 16, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L16"]),
 KH("musculos-gluteos", 1792517965001, "A-aula", CLA, "músculos glúteos", 34, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["RP6"]),
 KH("periosteo", 1792603707102, "A-aula", ESQ, "periósteo", 14, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L14"]),
 KH("coracao", 1792603706975, "A-aula", TIP, "coração", 5, "estrutura citada nas fontes da aula, achada pelo gate de estruturas (F-20261116-CLAUDE-03)", ["L5"]),
 au("au-miologia", "<b>Músculos</b>: são cerca de {{c1::400}} no corpo e somam de 40 a {{c1::60%}} da <u>massa corporal</u>.",
    "R-detalhe", FUN, "número e massa dos músculos", 3, "lâmina 3", extra="Myology is the study of muscles.<br>Most muscles come in pairs.", itens=["L3"],
    lacuna=SEM + "nenhum card dá o número de músculos e a fração da massa corporal"),
 au("au-funcoes", ORG("<b>Músculos</b>, funções além do movimento:<br><br>- produção de <u>calor</u>: {{c1::termogênese}}<br>- peças ósseas unidas e em <u>posição</u>: {{c1::postura}}<br>- vísceras e tecidos <u>internos</u>: {{c1::proteção}}"),
    "A-aula", FUN, "funções dos músculos", 3, "lâminas 3 e 4 e roteiro teórico: funções dos músculos",
    extra="Muscles also move substances inside the body, such as blood and food.", itens=["L3", "L4"], lacuna=CLI + "nenhum card reúne as funções dos músculos"),
 au("au-passivos", "No <b>aparelho locomotor</b>, ossos e articulações são os elementos {{c1::passivos}}, e os músculos são os elementos {{c1::ativos}}.",
    "V-pilar", FUN, "elementos passivos e ativos", 4, "lâminas 4, 11 e 42: a ideia que a professora repete três vezes",
    extra="Bones are the levers, joints are the axes and muscles produce the force.", itens=["L4", "Q0209"], lacuna=CLI + "nenhum card dá os elementos passivos e ativos do aparelho locomotor"),
 au("au-puxam", "<b>Músculos</b> só {{c1::puxam}}, nunca empurram, e por isso desfazer um movimento exige um músculo {{c1::antagonista}}.",
    "A-aula", FUN, "músculo só puxa", 4, "Moore, capítulo 1: contração dos músculos",
    extra="That is why muscles are arranged in opposing pairs around joints.", itens=["MO1", "Q0210"], lacuna=SEM + "o MCAT define o par antagonista; falta o porquê (músculo só puxa)"),
 # ---------- B. Tipos de músculo e músculo liso (5–10)
 au("au-tipos", ORG("<b>Tipos de músculo</b>, pelos três critérios:<br><br>- estriado, <u>voluntário</u>, somático: {{c1::esquelético}}<br>- estriado, <u>involuntário</u>, visceral: {{c1::cardíaco}}<br>- <u>não estriado</u>, involuntário, visceral: {{c1::liso}}"),
    "V-pilar", TIP, "três tipos de músculo", 5, "lâmina 5: os três critérios cruzados",
    extra="The criteria are microscopic appearance, nervous control and location.", itens=["L5"], lacuna="o MCAT tem um card por atributo; falta o quadro que cruza os três critérios da lâmina"),
 *_m([("tecido-esqueletico", 1792603707023, "músculo esquelético (tecido)"), ("tecido-cardiaco", 1792603707024, "músculo cardíaco (tecido)"), ("tecido-liso", 1792603707025, "músculo liso (tecido)")],
     "V-pilar", 5, ["L5"], "lâmina 5: reconhecer os três tipos de músculo", bloco=TIP),
 K(1559489248211, "A-aula", TIP, "esquelético: fibra multinucleada", 5, "MCAT: a fibra esquelética é multinucleada (monitoria)", origin="MCAT", itens=["M1"]),
 au("au-liso-celula", "<b>Músculo liso</b>: as células são fusiformes, pequenas e têm {{c1::um}} núcleo <u>central</u>, e a contração é {{c1::lenta}} e fraca, rítmica ou tônica mantida.",
    "A-aula", TIP, "célula e contração do músculo liso", 6, "lâmina 6", extra="It is innervated by the sympathetic and parasympathetic systems.", itens=["L6"],
    lacuna="o MCAT diz que o liso não tem estrias; falta a célula e o tipo de contração"),
 au("au-liso-tipos", "<b>Músculo liso</b>, dois arranjos: nos órgãos ocos e nos <u>pequenos</u> vasos é o liso {{c1::visceral}}, e nas vias respiratórias, nos <u>grandes</u> vasos e no olho é o {{c1::multiunitário}}.",
    "R-detalhe", TIP, "liso visceral × multiunitário", 6, "lâmina 6: os dois arranjos",
    extra="Visceral (unitary) cells contract together as a sheet.<br>Multiunit cells contract more independently, for fine control.", itens=["L6"],
    lacuna=SEM + "nenhum card opõe liso visceral e multiunitário"),
 au("au-peristalse", "Na <b>peristalse</b>, a onda nasce da contração coordenada de duas camadas de músculo liso: a {{c1::longitudinal}} e a {{c1::circular}}.",
    "A-aula", TIP, "peristalse: duas camadas", 7, "lâmina 7 e roteiro teórico",
    extra="It moves the content along hollow organs: digestive tube, uterine tubes, ductus deferens and ureters." + FIG("peristalse"), itens=["L7"],
    lacuna="o MCAT define peristalse com lacuna de frase; falta o mecanismo das duas camadas"),
 au("au-esfincter", "<b>Esfíncter</b>: musculatura {{c1::circular}} que abre e fecha um orifício ou canal, em geral <u>involuntária</u>. Quando é voluntário, o esfíncter é de músculo {{c1::esquelético}}.",
    "A-aula", TIP, "esfíncter", 8, "lâmina 8", extra="Sphincters control the passage of food, fluids and feces.", itens=["L8"],
    lacuna="o AnKing e o MCAT tratam de esfíncteres específicos; falta a definição e a exceção voluntária"),
 kh("kh-esfincter-anal-interno", 1792591018220, "A-aula", TIP, "esfíncter anal interno (liso, involuntário)", 8, "lâmina 8: o esfíncter involuntário da figura", itens=["L8"]),
 kh("kh-esfincter-anal-externo", 1792571969291, "A-aula", TIP, "esfíncter externo do ânus (esquelético, voluntário)", 8, "lâmina 8: a exceção voluntária", itens=["L8"]),
 kh("kh-esfincter-pupila", 1792601429253, "A-aula", TIP, "músculo esfíncter da pupila", 9, "lâmina 9", itens=["L9"]),
 K(1481244513904, "A-step", TIP, "esfíncter da pupila: controle parassimpático", 9, "AnKing: o esfíncter da pupila é liso e autônomo (lâminas 6 e 9), achado pela busca por significado", itens=["L9", "L6"]),
 kh("kh-eretor-pelo", 1792540111378, "A-aula", TIP, "músculo eretor do pelo", 9, "lâmina 9", itens=["L9"]),
 au("au-vasos", "Nos <b>vasos sanguíneos</b>, o músculo liso da túnica {{c1::média}} estreita o vaso, o que se chama <u>vasoconstrição</u>.",
    "A-aula", TIP, "vasoconstrição pela túnica média", 10, "lâmina 10 e roteiro teórico",
    extra="Sphincters at the entrance of the capillary bed regulate local flow (vasomotion).", itens=["L10"], lacuna="o AnKing dá o esfíncter pré-capilar; falta a túnica que faz a vasoconstrição"),
 K(1471461090359, "A-step", TIP, "esfíncter pré-capilar", 10, "AnKing: o esfíncter do leito capilar (lâmina 10)", itens=["L10"]),
 # ---------- C. Esquelético: composição, fáscias, tendões (11–24)
 au("au-composicao", "<b>Músculo esquelético</b>, composição anatômica: fáscia, {{c1::ventre}} (porção <u>contrátil</u>) e {{c1::tendão}} (porção <u>não contrátil</u>).",
    "V-pilar", ESQ, "fáscia, ventre e tendão", 11, "lâmina 11 e roteiro teórico", extra="The belly is red and shortens; the tendon is white and transmits the pull." + FIG("composicao"),
    itens=["L11"], lacuna=SEM + "nenhum card dá a composição anatômica do músculo esquelético"),
 au("au-origem-insercao", "<b>Fixação do músculo</b>: a origem (inserção proximal) é o ponto {{c1::fixo}}, e a inserção distal é o ponto {{c1::móvel}}.",
    "V-pilar", ESQ, "ponto fixo e ponto móvel", 11, "lâmina 11, q-0208 e Moore", extra="Some muscles act both ways: in a push-up the hand is fixed and the trunk moves." + FIG("origem"),
    itens=["L11", "Q0208", "MO2"], lacuna=SEM + "nenhum card define origem e inserção pelo ponto fixo e móvel"),
 au("au-tendao-nao-fascia", "<b>Fixação no osso</b>: o músculo se prende pelo {{c1::tendão}}, que se ancora no {{c1::periósteo}}, e não pela <u>fáscia</u> muscular.",
    "V-pilar", ESQ, "músculo se fixa pelo tendão, no periósteo", 11, "q-0208, q-0209 e gabarito comentado da P3: a pegadinha da fáscia",
    extra="Ligaments join bone to bone; tendons join muscle to bone.", itens=["Q0208", "PV2", "Q0209"], lacuna="o MCAT diz que o tendão liga osso e músculo; falta o periósteo e a pegadinha da fáscia, que caiu em prova"),
 kh("kh-ventre", 1792603707178, "A-aula", ESQ, "ventre muscular", 11, "lâmina 11", itens=["L11"]),
 kh("kh-tendao", 1792603707092, "A-aula", ESQ, "tendão", 11, "lâminas 11 e 21", itens=["L11", "L21"]),
 au("au-fascia-profunda", "<b>Fáscia muscular</b> (profunda): tecido conjuntivo {{c1::denso}}, organizado e sem gordura, logo abaixo da tela {{c1::subcutânea}}.",
    "A-aula", ESQ, "fáscia muscular ou profunda", 12, "lâmina 12 e roteiro teórico", extra="It wraps, packs and isolates the deep structures of the body." + FIG("fascia-camadas"),
    itens=["L12"], lacuna=CLI + "nenhum card define a fáscia muscular"),
 kh("kh-fascia", 1792540111390, "A-aula", ESQ, "fáscia", 12, "lâmina 12", itens=["L12"]),
 kh("kh-fascia-profunda", 1792603707103, "R-detalhe", ESQ, "fáscia profunda do músculo esquelético", 14, "lâmina 14", itens=["L14"]),
 au("au-fascia-funcoes", "Ao limitar a expansão do <b>ventre muscular</b> nos membros, a fáscia muscular ajuda o {{c1::retorno venoso}}.",
    "A-aula", ESQ, "fáscia e retorno venoso", 14, "lâmina 14", extra="It also prevents friction between muscles, anchors facial muscles and blends with the periosteum." + FIG("fascia-funcoes"),
    itens=["L14"], lacuna=CLI + "nenhum card dá as funções da fáscia muscular"),
 au("au-envoltorios", ORG("<b>Músculo esquelético</b>, envoltórios de tecido conjuntivo:<br><br>- o <u>músculo</u> inteiro: {{c1::epimísio}}<br>- cada <u>fascículo</u>: {{c1::perimísio}}<br>- cada <u>fibra</u>: {{c1::endomísio}}"),
    "V-pilar", ESQ, "epimísio, perimísio e endomísio", 16, "lâmina 16 e P3 (verdadeiro ou falso que troca os envoltórios)",
    extra="Epi- over, peri- around, endo- inside.<br>They protect the vessels and nerves that run between the fibers." + FIG("envoltorios"), itens=["L16", "PV1"],
    lacuna="o AnKing só cita endomísio como antígeno na doença celíaca; nenhum card dá os três envoltórios"),
 *_m([("epimisio", 1792603707175, "epimísio"), ("perimisio", 1792603707176, "perimísio"), ("endomisio", 1792603707177, "endomísio")], "V-pilar", 16, ["L16", "PV1"],
     "lâmina 16 e P3: reconhecer cada envoltório", bloco=ESQ),
 au("au-hierarquia", "<b>Músculo esquelético</b>, do maior para o menor: músculo, {{c1::fascículo}}, fibra, miofibrila e {{c1::sarcômero}}.",
    "R-detalhe", ESQ, "hierarquia do músculo", 16, "lâmina 16", extra="All the fibers of a fascicle run parallel.", itens=["L16"], lacuna="o MCAT define sarcômero; falta a hierarquia da lâmina"),
 au("au-septos", "<b>Septos intermusculares</b> são espessamentos da {{c1::fáscia}} que separam os músculos em {{c1::compartimentos}} funcionais.",
    "A-aula", ESQ, "septos e compartimentos", 17, "lâmina 17", extra="The elastic sheath makes muscle pull more efficient during contraction." + FIG("compartimentos"), itens=["L17"],
    lacuna="o AnKing trata da síndrome compartimental; falta o que forma o compartimento"),
 au("au-compartimental", "Na <b>síndrome compartimental</b>, a pressão sobe num compartimento fechado por tecido <u>inextensível</u>, e o tratamento é abrir esse envoltório: a {{c1::fasciotomia}}.",
    "R-detalhe", ESQ, "fasciotomia", 17, "lâmina 17: o exemplo clínico da professora (síndrome tibial anterior)",
    extra="Rising pressure compresses vessels and nerves inside the compartment.", itens=["L17"], lacuna="o AnKing tem a clínica completa da síndrome; a aula só cobra o tratamento que decorre da anatomia"),
 au("au-retinaculos", "<b>Retináculos</b> são espessamentos {{c1::transversais}} da fáscia muscular que retêm os {{c1::tendões}} no lugar durante o movimento.",
    "A-aula", ESQ, "retináculos", 19, "lâmina 19, roteiros teórico e prático", extra="Examples: flexor retinaculum of the foot and extensor retinaculum of the hand." + FIG("retinaculos"),
    itens=["L19", "RP2"], lacuna="o AnKing cita retináculos só no túnel do carpo; falta a definição"),
 *_m([("retinaculo-flexores", 1792540111637, "retináculo dos flexores"), ("retinaculo-extensores", 1792540111659, "retináculo dos extensores da mão")], "A-aula", 19, ["L19", "RP2"],
     "lâmina 19 e roteiro prático (mesa 2)", bloco=ESQ),
 au("au-subserosa", "<b>Fáscia subserosa</b>: fica entre a parede musculoesquelética e a membrana que reveste a cavidade, com quantidade variável de tecido {{c1::adiposo}}.",
    "R-detalhe", ESQ, "fáscia subserosa", 20, "lâmina 20", extra="It is called endothoracic, endoabdominal or endopelvic fascia, according to the cavity.", itens=["L20"],
    lacuna=SEM + "nenhum card dá a fáscia subserosa"),
 au("au-tendao", "<b>Tendões</b> são feitos de tecido conjuntivo denso {{c1::modelado}}, têm comprimento <u>invariável</u> e pouco suprimento {{c1::vascular}}, o que lhes dá a cor branca.",
    "A-aula", ESQ, "propriedades do tendão", 21, "lâmina 21", extra="The tendon meets the muscle at the myotendinous junction and the bone at the osteotendinous junction." + FIG("tendao"),
    itens=["L21"], lacuna="o AnKing dá o colágeno tipo I do tendão; faltam as propriedades da lâmina"),
 K(1480391575478, "R-detalhe", ESQ, "órgão tendinoso de Golgi mede a tensão", 21, "AnKing: o receptor do tendão citado na lâmina 21", itens=["L21"]),
 au("au-bainha", "<b>Bainha sinovial tendínea</b>: bolsa {{c1::tubular}} que envolve o tendão nos túneis <u>fibro-ósseos</u> de articulações de grande {{c1::movimentação}}.",
    "A-aula", ESQ, "bainha sinovial tendínea", 22, "lâmina 22 e roteiro teórico", extra="It works like a lubricated sleeve that lets the tendon slide." + FIG("bainhas"), itens=["L22"],
    lacuna="o AnKing cita a tenossinovite; falta a definição da bainha"),
 au("au-aponeurose", "<b>Aponeuroses</b> são tendões em forma de {{c1::lâmina}}, que distribuem a <u>força</u> da contração e inserem o músculo em osso ou em outro músculo.",
    "A-aula", ESQ, "aponeurose: tendão laminar", 23, "lâmina 23, roteiros teórico e prático",
    extra="Examples: abdominal, thoracolumbar, epicranial, palmar and plantar aponeuroses." + FIG("aponeuroses"), itens=["L23", "RT1", "RP2"],
    lacuna="o AnKing cita aponeuroses em hérnias e hemorragias; falta a definição"),
 kh("kh-aponeurose-epicraniana", 1792602484592, "A-aula", ESQ, "aponeurose epicraniana", 23, "lâmina 23 e roteiro prático (mesa 3)", itens=["L23", "RP2"]),
 kh("kh-fascia-toracolombar", 1792571968802, "R-detalhe", ESQ, "fáscia (aponeurose) toracolombar", 23, "lâmina 23", itens=["L23"]),
 au("au-mimica", "<b>Músculos da mímica</b>: produzem as expressões faciais porque se inserem na {{c1::pele}}, e não só em <u>ossos</u>.",
    "A-aula", ESQ, "músculos da mímica se inserem na pele", 24, "lâminas 4 e 24", extra="Muscles can also attach to cartilage, ligaments, fascia, mucosa and organs.", itens=["L24", "L4"],
    lacuna=SEM + "nenhum card dá a inserção cutânea dos músculos da mímica"),
 # ---------- D. Classificação anatômica (26–39)
 au("au-padroes", ORG("<b>Músculos</b>, padrão dos fascículos em relação ao tendão:<br><br>- ventre que se <u>afila</u> nas duas pontas: {{c1::fusiforme}}<br>- arranjo <u>concêntrico</u> em volta de um orifício: {{c1::circular}}<br>- área ampla que <u>converge</u> num tendão: {{c1::triangular}}"),
    "A-aula", CLA, "padrões fascículo × tendão", 26, "lâmina 26 e roteiro teórico", extra="In the parallel pattern the fascicles follow the long axis and end in flat tendons." + FIG("padroes"),
    itens=["L26"], lacuna=SEM + "nenhum card classifica os músculos pelo padrão dos fascículos"),
 au("au-peniforme", ORG("<b>Músculos peniformes</b>, pela posição dos fascículos:<br><br>- de <u>um lado</u> do tendão: {{c1::unipenado}}<br>- dos <u>dois lados</u> do tendão: {{c1::bipenado}}<br>- em <u>vários</u> tendões: {{c1::multipenado}}"),
    "A-aula", CLA, "tipos de peniforme", 27, "lâmina 27 e roteiro prático (mesa 9)",
    extra="Lab examples: extensor digitorum longus, rectus femoris and deltoid, in this order." + FIG("peniforme"), itens=["L27"],
    lacuna=SEM + "nenhum card dá os tipos de músculo peniforme"),
 # ---------- classificações morfológicas que faltavam (F-20261116-CLAUDE-05)
 au("au-paralelo", "<b>Fascículos</b> que seguem o eixo longitudinal do músculo formam o padrão {{c1::paralelo}}, de fibras longas, que dá grande amplitude de movimento e menos força.",
    "A-aula", CLA, "padrão paralelo e o que ele dá", 26, "lâminas 26 e 28", extra="The sartorius is the classic strap muscle.<br>Fusiform muscles are almost parallel, with a belly that tapers toward the tendons.", itens=["L26"], lacuna=SEM + "nenhum card dá esta classificação da aula de músculos"),
 au("au-peniforme-forca", "<b>Músculo peniforme</b>: os fascículos são curtos e oblíquos ao tendão, e assim cabem mais fibras no mesmo volume, o que dá mais {{c1::força}} e menor {{c1::amplitude}} de movimento.",
    "A-aula", CLA, "por que o peniforme é forte", 27, "lâminas 27 e 28", extra="Force follows the total cross-sectional area of the fibers, and range follows fiber length.", itens=["L27"], lacuna=SEM + "nenhum card dá esta classificação da aula de músculos"),
 KH("peitoral-maior", 1792517964870, "A-aula", CLA, "músculo peitoral maior (convergente, triangular)", 26, "lâmina 26: exemplo do padrão convergente (F-20261116-CLAUDE-05)", ["L26"]),
 au("au-formato-d", NOM("pelo formato:<br><br>- quadrilátero de dois lados <u>paralelos</u>: {{c1::trapézio}}<br>- borda em <u>dentes de serra</u>: {{c1::serrátil}}<br>- quatro lados de tamanho <u>parecido</u>: {{c1::quadrado}}"),
    "A-aula", CLA, "nomes pelo formato: trapézio, serrátil, quadrado", 33, "lâmina 33: as linhas da tabela que faltavam", extra="Trapezius, serratus anterior and quadratus femoris are the lab examples.", itens=["L33"], lacuna=SEM + "nenhum card dá esta classificação da aula de músculos"),
 au("au-tamanho-c", NOM("pelo tamanho, dentro de um par ou grupo:<br><br>- o de mais <u>volume</u>: {{c1::maior}}<br>- o mais <u>comprido</u>: {{c1::longo}}<br>- o menos comprido: {{c1::curto}}"),
    "A-aula", CLA, "nomes pelo tamanho: maior, longo, curto", 34, "lâmina 34: as linhas da tabela que faltavam", extra="Pectoralis major and minor; adductor longus and brevis.", itens=["L34"], lacuna=SEM + "nenhum card dá esta classificação da aula de músculos"),
 KH("peitoral-menor", 1792571968868, "A-aula", CLA, "músculo peitoral menor (par com o maior)", 34, "lâmina 34: exemplo de maior e menor (F-20261116-CLAUDE-05)", ["L34"]),
 au("au-posicao-b", NOM("pela posição em relação a outro de mesmo nome:<br><br>- voltado para <u>trás</u>: {{c1::posterior}}<br>- <u>longe</u> da linha mediana: {{c1::lateral}}<br>- em direção à <u>cabeça</u>: {{c1::superior}}"),
    "A-aula", CLA, "nomes pela posição: posterior, lateral, superior", 35, "lâmina 35: as linhas da tabela que faltavam", extra="Anterior, medial and inferior name the opposite member of each pair, as in tibialis anterior and posterior.", itens=["L35"], lacuna=SEM + "nenhum card dá esta classificação da aula de músculos"),
 au("au-acao-d", NOM("pela ação:<br><br>- <u>aproxima</u> o osso da linha mediana: {{c1::adutor}}<br>- <u>deprime</u> uma parte do corpo: {{c1::abaixador}}"),
    "A-aula", CLA, "nomes pela ação: adutor, abaixador", 38, "lâmina 38: as linhas da tabela que faltavam", extra="The depressor anguli oris pulls the corner of the mouth down.", itens=["L38"], lacuna=SEM + "nenhum card dá esta classificação da aula de músculos"),
 KH("abaixador-angulo-boca", 1792591018415, "A-aula", CLA, "músculo abaixador do ângulo da boca", 38, "lâmina 38: exemplo de abaixador (F-20261116-CLAUDE-05)", ["L38"]),
 au("au-forca-amplitude", "No <b>músculo</b>, a força depende da área {{c1::transversal}} do ventre (número de fibras), e a amplitude do movimento depende do {{c1::comprimento}} das fibras.",
    "V-pilar", CLA, "força × amplitude", 28, "lâminas 27 e 28", extra="Pennate muscles pack many short fascicles: more force, less range of motion.", itens=["L28", "L27"],
    lacuna=SEM + "nenhum card liga força à área transversal e amplitude ao comprimento das fibras"),
 au("au-ventres", "Pelo número de <b>ventres</b>, o músculo com dois é {{c1::digástrico}}, e o músculo com vários, como o reto do abdome, é {{c1::poligástrico}}.",
    "A-aula", CLA, "digástrico e poligástrico", 29, "lâmina 29 e q-0208", extra="An intermediate tendon separates the two bellies of the digastric muscle." + FIG("ventres"),
    itens=["L29", "Q0208"], lacuna=SEM + "nenhum card classifica os músculos pelo número de ventres"),
 *_m([("digastrico", 1792601429474, "músculo digástrico"), ("tendao-intermedio", 1792602484442, "tendão intermédio do digástrico"), ("reto-abdome", 1792517964878, "músculo reto do abdome (poligástrico)")],
     "A-aula", 29, ["L29", "RP4"], "lâmina 29 e roteiro prático (mesa 5)"),
 au("au-origens", "<b>Bíceps</b>, tríceps e quadríceps: nomes que classificam o músculo pelo número de tendões de {{c1::origem}} (inserção <u>proximal</u>).",
    "V-pilar", CLA, "bíceps, tríceps, quadríceps: origens", 30, "lâmina 30 e q-0208 (caiu em prova)", extra="Two, three and four heads of origin.", itens=["L30", "Q0208"],
    lacuna=SEM + "nenhum card dá o critério por trás de bíceps, tríceps e quadríceps"),
 *_m([("biceps-braquial", 1792517964890, "músculo bíceps braquial"), ("triceps-braquial", 1792517964914, "músculo tríceps braquial"), ("triceps-sural", 1792517964922, "músculo tríceps sural"),
      ("quadriceps", 1792517964894, "músculo quadríceps femoral")], "A-aula", 30, ["L30", "RP3"], "lâmina 30 e roteiro prático (mesa 7)"),
 au("au-insercoes", "Pelo número de tendões de <b>inserção</b>, o músculo com dois é {{c1::bicaudado}}, e o músculo com três ou quatro é {{c1::policaudado}}.",
    "A-aula", CLA, "bicaudado e policaudado", 31, "lâmina 31 e P3", extra="The long extensors and flexors of the fingers and toes are polycaudate." + FIG("insercoes"),
    itens=["L31", "Q0208"], lacuna=SEM + "nenhum card classifica os músculos pelo número de inserções"),
 *_m([("extensor-longo-dedos", 1792517965025, "músculo extensor longo dos dedos (policaudado)"), ("extensor-dedos", 1792517965019, "músculo extensor dos dedos (policaudado)"),
      ("flexor-radial-carpo", 1792540111501, "músculo flexor radial do carpo")], "A-aula", 31, ["L31", "RP3"], "lâmina 31 e roteiro prático (mesa 4)"),
 au("au-ecm", "<b>Esternocleidomastóideo</b>: nome dado pela origem e pela {{c1::inserção}} do músculo, do esterno e da clavícula ao processo <u>mastoide</u>.",
    "R-detalhe", CLA, "nome pela origem e inserção", 32, "lâmina 32", extra="Sterno- and cleido- name the origins; mastoid names the insertion.", itens=["L32"],
    lacuna=SEM + "nenhum card usa o esternocleidomastóideo como exemplo de nome por origem e inserção"),
 kh("kh-ecm", 1792517964867, "A-aula", CLA, "músculo esternocleidomastóideo", 32, "lâmina 32", itens=["L32"]),
 au("au-formato-a", NOM("pelo formato:<br><br>- <u>triangular</u>: {{c1::deltoide}}<br>- <u>circular</u>: {{c1::orbicular}}<br>- em <u>losango</u>: {{c1::romboide}}"),
    "A-aula", CLA, "nomes pelo formato: deltoide, orbicular, romboide", 33, "lâmina 33 e roteiro teórico", extra="Delta is the triangular Greek letter; orbis means circle.", itens=["L33"],
    lacuna=SEM + "nenhum card liga o nome do músculo ao formato"),
 au("au-formato-b", NOM("pelo formato:<br><br>- em <u>pente</u>: {{c1::pectíneo}}<br>- em <u>pera</u>: {{c1::piriforme}}<br>- <u>fino</u>: {{c1::grácil}}"),
    "A-aula", CLA, "nomes pelo formato: pectíneo, piriforme, grácil", 33, "lâmina 33", extra="Pecten means comb and pirum means pear in Latin.", itens=["L33"],
    lacuna=SEM + "nenhum card liga o nome do músculo ao formato"),
 au("au-formato-c", NOM("pelo formato:<br><br>- <u>plano</u>, achatado: {{c1::platisma}}<br>- em <u>faixa</u>: {{c1::esplênio}}<br>- <u>espesso</u>, roliço: {{c1::redondo}}"),
    "R-detalhe", CLA, "nomes pelo formato: platisma, esplênio, redondo", 33, "lâmina 33", extra="Serratus means saw-toothed, trapezius means trapezoid and quadratus means square.", itens=["L33"],
    lacuna=SEM + "nenhum card liga o nome do músculo ao formato"),
 *_m([("orbicular-olho", 1792517965010, "músculos orbiculares dos olhos"), ("orbicular-boca", 1792517965011, "músculo orbicular da boca"), ("trapezio", 1792517964903, "músculo trapézio"),
      ("deltoide", 1792517964902, "músculo deltoide"), ("quadrado-femoral", 1792540112012, "músculo quadrado femoral")], "A-aula", 33, ["L33", "RP1"], "lâmina 33 e roteiro prático (mesa 1)"),
 *_m([("serratil", 1792517965014, "músculo serrátil anterior"), ("romboide", 1792571968763, "músculo romboide maior"), ("pectineo", 1792540111888, "músculo pectíneo"),
      ("piriforme", 1792540111887, "músculo piriforme"), ("platisma", 1792517965013, "platisma"), ("gracil", 1792540111895, "músculo grácil"),
      ("esplenio", 1792571968771, "músculo esplênio da cabeça"), ("redondo-maior", 1792540111496, "músculo redondo maior")], "R-detalhe", 33, ["L33"], "lâmina 33: os demais nomes pelo formato"),
 au("au-tamanho-a", NOM("pelo tamanho:<br><br>- o mais <u>largo</u>: {{c1::latíssimo}}<br>- o de maior <u>comprimento</u>: {{c1::longuíssimo}}<br>- <u>imenso</u>: {{c1::vasto}}"),
    "A-aula", CLA, "nomes pelo tamanho: latíssimo, longuíssimo, vasto", 34, "lâmina 34 e roteiro teórico", extra="Latus means wide in Latin.", itens=["L34"],
    lacuna=SEM + "nenhum card liga o nome do músculo ao tamanho"),
 au("au-tamanho-b", NOM("pelo tamanho:<br><br>- <u>grande</u>: {{c1::magno}}<br>- o maior de um <u>grupo</u>: {{c1::máximo}}<br>- o menor de um grupo: {{c1::mínimo}}"),
    "A-aula", CLA, "nomes pelo tamanho: magno, máximo, mínimo", 34, "lâmina 34 e roteiro prático (mesa 8)", extra="Gluteus maximus, medius and minimus; adductor magnus, longus and brevis.",
    itens=["L34"], lacuna=SEM + "nenhum card liga o nome do músculo ao tamanho"),
 *_m([("gluteo-maximo", 1792517965020, "músculo glúteo máximo"), ("gluteo-medio", 1792540111885, "músculo glúteo médio"), ("gluteo-minimo", 1792540111886, "músculo glúteo mínimo"),
      ("adutor-magno", 1792517965023, "músculo adutor magno"), ("adutor-longo", 1792540111894, "músculo adutor longo"), ("adutor-curto", 1792540111893, "músculo adutor curto")],
     "A-aula", 34, ["L34", "RP6"], "lâmina 34 e roteiro prático (mesa 8)"),
 *_m([("latissimo", 1792517964907, "músculo latíssimo do dorso"), ("longuissimo", 1792571968777, "músculo longuíssimo"), ("vasto-lateral", 1792540111896, "músculo vasto lateral")],
     "R-detalhe", 34, ["L34"], "lâmina 34: os demais nomes pelo tamanho"),
 au("au-direcao", NOM("pela direção dos fascículos em relação à linha mediana:<br><br>- <u>paralelos</u>: {{c1::reto}}<br>- <u>perpendiculares</u>: {{c1::transverso}}<br>- em <u>diagonal</u>: {{c1::oblíquo}}"),
    "A-aula", CLA, "reto, transverso, oblíquo", 35, "lâmina 35 e roteiro teórico", extra="The abdominal wall has the three: rectus abdominis, transversus abdominis and the obliques.", itens=["L35"],
    lacuna=SEM + "nenhum card liga o nome do músculo à direção dos fascículos"),
 *_m([("obliquo-externo", 1792571968918, "músculo oblíquo externo do abdome"), ("transverso-abdome", 1792571969226, "músculo transverso do abdome")], "A-aula", 35, ["L35", "RP4"],
     "lâmina 35 e roteiro prático (mesa 5)"),
 au("au-intrinseco", "<b>Musculatura</b> com origem e inserção na <u>mesma</u> região é {{c1::intrínseca}}, e a que se origina numa região e atua em outra é {{c1::extrínseca}}.",
    "A-aula", CLA, "intrínseca × extrínseca", 36, "lâmina 36 e roteiro teórico", extra="Extrinsic muscles act on the distal segment, as forearm muscles act on the hand." + FIG("intrinseca"),
    itens=["L36"], lacuna=SEM + "nenhum card define musculatura intrínseca e extrínseca"),
 *_m([("temporal", 1792591018399, "músculo temporal"), ("iliaco", 1792540112008, "músculo ilíaco"), ("subescapular", 1792540111493, "músculo subescapular")], "A-aula", 37, ["L37", "RP5"],
     "lâmina 37 e roteiro prático (mesa 6): nomes pela localização"),
 *_m([("infraespinal", 1792540111495, "músculo infraespinal"), ("supraespinal", 1792540111494, "músculo supraespinal")], "R-detalhe", 37, ["L37"], "lâmina 37: manguito rotador, nomes pela localização"),
 au("au-acao-a", NOM("pela ação:<br><br>- <u>enrijece</u> uma parte do corpo: {{c1::tensor}}<br>- <u>reduz</u> um órgão ou passagem: {{c1::constritor}}<br>- <u>eleva</u> uma parte do corpo: {{c1::levantador}}"),
    "A-aula", CLA, "nomes pela ação: tensor, constritor, levantador", 38, "lâmina 38 e roteiro teórico", extra="Flexor, extensor, abductor and adductor name the joint movements.", itens=["L38"],
    lacuna=SEM + "nenhum card liga o nome do músculo à ação"),
 au("au-acao-b", NOM("pela ação:<br><br>- gira a mão para a <u>frente</u>: {{c1::supinador}}<br>- gira a mão para <u>trás</u>: {{c1::pronador}}<br>- gira um osso em torno do seu <u>eixo</u>: {{c1::rotador}}"),
    "R-detalhe", CLA, "nomes pela ação: supinador, pronador, rotador", 38, "lâmina 38", extra="A depressor lowers a part of the body.", itens=["L38"],
    lacuna=SEM + "nenhum card liga o nome do músculo à ação"),
 *_m([("supinador", 1792540111608, "músculo supinador"), ("pronador-redondo", 1792540111500, "músculo pronador redondo"), ("tensor-fascia-lata", 1792517965021, "músculo tensor da fáscia lata"),
      ("levantador-escapula", 1792571968762, "músculo levantador da escápula")], "R-detalhe", 38, ["L38"], "lâmina 38: exemplos de nomes pela ação"),
 au("au-cruzamento", "<b>Sartório</b>: por cruzar o quadril e o joelho, é um músculo {{c1::biarticular}}.",
    "A-aula", CLA, "cruzamento de articulações", 39, "lâmina 39 e mapa mental", extra="In a biarticular muscle, the action at one joint depends on the position of the other.<br>A muscle that crosses one joint is monoarticular, and one that crosses three is triarticular." + FIG("biarticular"),
    itens=["L39", "MM2"], lacuna=SEM + "nenhum card classifica os músculos pelo número de articulações que cruzam"),
 kh("kh-sartorio", 1792540111889, "A-aula", CLA, "músculo sartório (biarticular)", 39, "lâmina 39", itens=["L39", "MM2"]),
 kh("kh-reto-femoral", 1792540111890, "A-aula", CLA, "músculo reto femoral (bipenado e biarticular)", 39, "lâmina 39 e roteiro prático (mesa 9)", itens=["L39", "RP7", "MM2"]),
 # ---------- E. Alavancas (43–47)
 au("au-alavanca-def", ORG("<b>Alavanca anatômica</b>, quem faz cada papel:<br><br>- <u>eixo</u>: {{c1::articulação}}<br>- <u>força</u>: {{c1::contração}} muscular<br>- <u>carga</u> ou resistência: {{c1::peso}} da parte do corpo"),
    "V-pilar", ALA, "elementos da alavanca", 43, "lâmina 43 e q-0209", extra="A lever is a rigid bar, the bone, that turns around a fixed point.", itens=["L43", "Q0209"],
    lacuna="o MCAT só tem a fórmula do torque; nenhum card dá os elementos da alavanca anatômica"),
 au("au-conectores", "Na <b>alavanca anatômica</b>, quem conecta os ossos entre si são os {{c1::ligamentos}}, e quem prende o músculo ao osso são os {{c1::tendões}}.",
    "V-pilar", ALA, "ligamentos e tendões na alavanca", 43, "q-0209 (caiu na P3)", extra="Movement happens at the joint.", itens=["Q0209"],
    lacuna="o MCAT tem um card para ligamento e outro para tendão; falta o par dentro da alavanca, como a questão cobra"),
 au("au-classes", ORG("<b>Alavancas</b>, o que fica no meio em cada classe:<br><br>- <u>primeira</u> classe: {{c1::eixo}}<br>- <u>segunda</u> classe: {{c1::carga}}<br>- <u>terceira</u> classe: {{c1::força}}"),
    "V-pilar", ALA, "três classes de alavanca", 44, "lâmina 44", extra="Seesaw, wheelbarrow and tweezers are the everyday examples." + FIG("classes"), itens=["L44"],
    lacuna=SEM + "nenhum card dá as três classes de alavanca"),
 au("au-alavanca-1", "<b>Alavanca de primeira classe</b>: na articulação {{c1::atlanto-occipital}}, os músculos <u>suboccipitais</u> equilibram o peso do {{c1::crânio}}.",
    "A-aula", ALA, "primeira classe: atlanto-occipital", 45, "lâmina 45 e mapa mental",
    extra="It is the only class that can work at a mechanical advantage or disadvantage, depending on where the axis is." + FIG("alavanca-1"), itens=["L45", "MM1"],
    lacuna=SEM + "nenhum card dá o exemplo de alavanca de primeira classe"),
 kh("kh-suboccipitais", 1792591018430, "R-detalhe", ALA, "músculos suboccipitais", 45, "lâmina 45: a força da alavanca de primeira classe", itens=["L45"]),
 au("au-alavanca-2", "<b>Alavanca de segunda classe</b>: ao ficar na ponta dos pés, o {{c1::tríceps sural}} ergue o peso do corpo, em {{c1::vantagem}} mecânica.",
    "A-aula", ALA, "segunda classe: ponta dos pés", 46, "lâmina 46", extra="The axis is at the metatarsophalangeal joints.<br>More force, less speed and range." + FIG("alavanca-2"), itens=["L46"],
    lacuna=SEM + "nenhum card dá o exemplo de alavanca de segunda classe"),
 au("au-alavanca-3", "<b>Alavanca de terceira classe</b>: é a mais {{c1::comum}} no corpo e opera em {{c1::desvantagem}} mecânica, como o bíceps braquial na <u>flexão do cotovelo</u>.",
    "V-pilar", ALA, "terceira classe: a mais comum", 47, "lâmina 47", extra="The force is applied between the axis (elbow) and the load (weight of the forearm)." + FIG("alavanca-3"), itens=["L47"],
    lacuna=SEM + "nenhum card dá a alavanca de terceira classe"),
 au("au-velocidade", "Na alavanca em <b>desvantagem mecânica</b>, o músculo faz mais força, mas o movimento ganha {{c1::velocidade}} e {{c1::amplitude}}.",
    "A-aula", ALA, "o que a terceira classe ganha", 47, "lâminas 46 e 47: as setas de velocidade, amplitude e força", extra="In mechanical advantage it is the opposite: more force, less speed and range.",
    itens=["L47", "L46"], lacuna=SEM + "nenhum card dá a troca entre força e velocidade nas alavancas"),
 # ---------- F. Inervação, contração, tônus e volume (48–55)
 au("au-unidade-motora", "<b>Unidade motora</b>: é formada por um {{c1::neurônio}} motor e por todas as {{c1::fibras musculares}} que ele inerva.",
    "V-pilar", CON, "unidade motora", 48, "lâmina 48", extra="Muscle force depends on how many motor units are recruited.<br>Skeletal muscle innervation is somatic, voluntary or reflex." + FIG("unidade-motora"),
    itens=["L48", "MM1"], lacuna="o MCAT cita a unidade motora em abalo e fasciculação; falta a definição"),
 K(1479351970168, "A-step", CON, "sistema nervoso somático inerva o músculo esquelético", 48, "AnKing: a inervação somática da lâmina 48, achada pela busca por significado", itens=["L48"]),
 au("au-reflexa", "<b>Contração reflexa</b>: atividade automática do músculo esquelético, como o reflexo {{c1::miotático}} e os movimentos respiratórios do {{c1::diafragma}}.",
    "A-aula", CON, "contração reflexa", 49, "lâmina 49 e roteiro teórico", extra="Skeletal muscle is called voluntary, but part of its activity is not under voluntary control.", itens=["L49"],
    lacuna="o AnKing e o MCAT têm a fisiologia do reflexo; falta a contração reflexa como tipo de contração"),
 sh(1794772766882, "azul", CON, "diafragma", 49, "lâmina 49: o músculo dos movimentos respiratórios reflexos; a nota já é de outra aula e entra aqui por associação", itens=["L49"]),
 au("au-tonus", "<b>Tônus muscular</b>: leve contração do músculo no indivíduo {{c1::consciente}}, que não produz {{c1::movimento}}, mas estabiliza as articulações e mantém a <u>postura</u>.",
    "V-pilar", CON, "tônus muscular", 50, "lâmina 50 e roteiro teórico", extra="It keeps the muscle firm and ready to respond.", itens=["L50"],
    lacuna="o MCAT define hipotonia; nenhum card define o tônus muscular"),
 au("au-tonus-some", "<b>Tônus muscular</b> desaparece em duas situações: na inconsciência (sono ou {{c1::anestesia geral}}) e na lesão do {{c1::nervo}} (paralisia).",
    "A-aula", CON, "quando o tônus some", 50, "lâmina 50", extra="So tone is an active state that depends on continuous nerve input.", itens=["L50"],
    lacuna=SEM + "nenhum card dá as situações em que o tônus desaparece"),
 au("au-tonias", "<b>Distúrbios do tônus</b>: a {{c1::hipotonia}} dá <u>flacidez</u> ao músculo, e a {{c1::hipertonia}} dá <u>rigidez</u> ou espasticidade, com aumento dos reflexos.",
    "R-detalhe", CON, "hipotonia × hipertonia", 51, "lâmina 51", extra="They come from nervous system disorders or from sodium and calcium imbalance.<br>Flaccid paralysis and spastic paralysis.", itens=["L51"],
    lacuna="o MCAT define hipotonia com lacuna de frase; falta o par da lâmina"),
 au("au-fasica", ORG("<b>Contração fásica</b>, tipos:<br><br>- força <u>sem</u> mudar o comprimento, sem movimento: {{c1::isométrica}}<br>- força com <u>encurtamento</u>: isotônica {{c1::concêntrica}}<br>- força no <u>alongamento</u>, freando o movimento: isotônica {{c1::excêntrica}}"),
    "V-pilar", CON, "isométrica, concêntrica, excêntrica", 52, "lâmina 52, roteiro teórico e monitoria",
    extra="Isotonic means the muscle changes length while it produces force.<br>While the agonist shortens, the antagonist relaxes gradually in an eccentric contraction, which makes the movement smooth." + FIG("contracoes"), itens=["L52", "MO1"],
    lacuna=SEM + "nenhum card dá os tipos de contração fásica"),
 au("au-hipertrofia", "<b>Hipertrofia</b> é o aumento do {{c1::volume}} das fibras musculares, e <b>hiperplasia</b> é o aumento do {{c1::número}} de fibras.",
    "V-pilar", CON, "hipertrofia × hiperplasia", 54, "lâmina 54 e roteiro teórico",
    extra="Hypertrophy adds myofibrils, mitochondria and sarcoplasmic reticulum, and needs training frequency and load." + FIG("hipertrofia"), itens=["L54"],
    lacuna="o AnKing diz que o músculo esquelético só faz hipertrofia; falta a definição das duas"),
 K(1487460268378, "A-step", CON, "tecidos permanentes só fazem hipertrofia", 54, "AnKing: o músculo esquelético cresce por hipertrofia (lâmina 54)", itens=["L54"]),
 au("au-atrofia", "<b>Atrofia muscular</b>: pode ser patológica, por {{c1::desnervação}}, ou por {{c1::desuso}}, que é reversível.",
    "A-aula", CON, "atrofia muscular", 55, "lâmina 55 e roteiro teórico", extra="Atrophy is the reduction of fiber volume.", itens=["L55"],
    lacuna="o MCAT define atrofia com lacuna de frase; faltam as duas causas da lâmina"),
 au("au-sarcopenia", "No <b>envelhecimento</b>, a perda de massa e de fibras musculares, com aumento de tecido adiposo, é a {{c1::sarcopenia}}.",
    "R-detalhe", CON, "sarcopenia", 55, "lâmina 55", extra="Sarx means flesh and penia means loss.", itens=["L55"], lacuna=SEM + "nenhum card define sarcopenia"),
 # ---------- G. Classificação funcional (56–57)
 au("au-funcional", ORG("<b>Músculos</b>, classificação funcional:<br><br>- principal responsável pelo <u>movimento</u>: {{c1::agonista}}<br>- <u>opõe-se</u> à ação de outro: {{c1::antagonista}}<br>- <u>complementa</u> a ação do principal: {{c1::sinergista}}"),
    "V-pilar", FNC, "agonista, antagonista, sinergista", 56, "lâmina 56, roteiro teórico e q-0210",
    extra="Synergists also stabilize intermediate joints to prevent unwanted movements.", itens=["L56", "Q0210"], lacuna="o MCAT define só o par antagonista; falta a classificação funcional"),
 au("au-fixador", "<b>Classificação funcional</b>: o músculo que estabiliza a <u>origem</u> do agonista, por contração isométrica, é o {{c1::fixador}}.",
    "A-aula", FNC, "fixador", 56, "lâmina 56 e Moore", extra="The same muscle can be agonist, antagonist, synergist or fixator in different movements.", itens=["L56", "MO1", "MO3"],
    lacuna=SEM + "nenhum card define o músculo fixador"),
 au("au-cotovelo", "Na <b>flexão do cotovelo</b>, o agonista é o {{c1::bíceps braquial}}, e o antagonista é o {{c1::tríceps braquial}}.",
    "A-aula", FNC, "papéis na flexão do cotovelo", 56, "lâmina 56: a figura; a monitoria dá o braquial como agonista e o bíceps como sinergista, e o card segue a lâmina",
    extra="In the lecture figure, brachialis is the synergist and the shoulder muscles are the fixators." + FIG("funcional"), itens=["L56", "M3"],
    lacuna=SEM + "nenhum card dá os papéis dos músculos na flexão do cotovelo"),
 kh("kh-braquial", 1792540111498, "A-aula", FNC, "músculo braquial (sinergista na flexão do cotovelo)", 56, "lâmina 56", itens=["L56", "M3"]),
 au("au-pares", "Nas <b>articulações</b>, os músculos esqueléticos se dispõem em pares {{c1::opostos}}: em geral os flexores são <u>anteriores</u> e os extensores são posteriores.",
    "V-pilar", FNC, "pares opostos", 57, "lâmina 57 e q-0210 (caiu na P3)", extra="One of the pair contracts to produce the action and the other opposes it." + FIG("pares"), itens=["L57", "Q0210"],
    lacuna="o MCAT define o par antagonista; falta a disposição em pares opostos, anteriores e posteriores"),
 au("au-manguito", ORG("<b>Manguito rotador</b>, músculos nomeados pela localização na escápula:<br><br>- <u>acima</u> da espinha da escápula: {{c1::supraespinal}}<br>- <u>abaixo</u> da espinha da escápula: {{c1::infraespinal}}<br>- na face <u>anterior</u> da escápula: {{c1::subescapular}}"),
    "A-aula", CLA, "manguito rotador: nomes pela localização", 37, "lâmina 37: os três músculos como conjunto (falta apontada pelo revisor)",
    extra="The teres minor is the fourth muscle of the rotator cuff.<br>Together they hold the head of the humerus in the glenoid cavity.", itens=["L37"],
    lacuna=SEM + "nenhum card liga os nomes do manguito rotador à localização"),
 au("au-acao-c", NOM("pela ação na articulação:<br><br>- <u>diminui</u> o ângulo: {{c1::flexor}}<br>- <u>aumenta</u> o ângulo: {{c1::extensor}}<br>- <u>afasta</u> o osso da linha mediana: {{c1::abdutor}}"),
    "A-aula", CLA, "nomes pela ação: flexor, extensor, abdutor", 38, "lâmina 38: as primeiras linhas da tabela (falta apontada pelo revisor)",
    extra="Adductors do the opposite and bring the bone toward the midline.", itens=["L38"], lacuna=SEM + "nenhum card liga o nome do músculo à ação"),
 au("au-posicao", NOM("pela posição:<br><br>- <u>superficial</u>: {{c1::externo}}<br>- <u>profundo</u>: {{c1::interno}}<br>- entre o lateral e o medial: {{c1::intermédio}}"),
    "R-detalhe", CLA, "nomes pela posição: externo, interno, intermédio", 35, "lâmina 35: a segunda metade da tabela (falta apontada pelo revisor)",
    extra="In the abdominal wall the external oblique is superficial and the internal oblique lies deep to it.", itens=["L35"],
    lacuna=SEM + "nenhum card liga o nome do músculo à posição"),
 au("au-cardiaco", "No <b>músculo cardíaco</b>, as células se unem pelos {{c1::discos intercalares}}, e a contração é rítmica, vigorosa e rápida.",
    "A-aula", TIP, "músculo cardíaco: discos intercalares", 5, "monitoria: o que distingue o cardíaco (falta apontada pelo revisor)",
    extra="Intercalated discs let the contraction spread from cell to cell.<br>Skeletal fibers are multinucleated.", itens=["M1", "L5"],
    lacuna=SEM + "nenhum card curto do acervo dá os discos intercalares nesta aula"),
 au("au-tensao", ORG("<b>Contração</b>, tensão do músculo em relação à resistência:<br><br>- <u>isométrica</u>: {{c1::igual}}<br>- <u>concêntrica</u>: {{c1::maior}}<br>- <u>excêntrica</u>: {{c1::menor}}"),
    "A-aula", CON, "tensão × resistência em cada contração", 52, "monitoria e lâmina 52 (falta apontada pelo revisor)",
    extra="Shortening needs more tension than the load, and lengthening under load needs less.", itens=["M2"], lacuna=SEM + "nenhum card compara tensão e resistência nos tipos de contração"),
]

_ITENS_SH = {"esquelético: fibra multinucleada": ["M1"], "tecidos permanentes só fazem hipertrofia": ["L54"], "esfíncter da pupila: controle parassimpático": ["L9", "L6"],
             "sistema nervoso somático inerva o músculo esquelético": ["L48"]}
for _c in CARDS:  # acervo() devolve sh() quando a nota já tem cópia NEBLI viva em outra aula, e o sh() sai sem os itens: devolvo os itens aqui
    if _c["kind"] == "compartilhado" and not _c.get("itens") and _c["alvo"] in _ITENS_SH:
        _c["itens"] = list(_ITENS_SH[_c["alvo"]])
_OV = {1559488983062: "Skeletal muscle innervation is somatic: voluntary or reflex.", 1559489248211: "Smooth muscle cells have one central nucleus.",
       1559498226377: "The tendon anchors in the periosteum of the bone.", 1559489537746: "Example: biceps brachii and triceps brachii at the elbow."}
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

_CORF = HERE / "correcoes-revisor.json"
_COR = _json.loads(_CORF.read_text()) if _CORF.exists() else {}  # frente e verso corrigidos pelo revisor único, com as decisões do executor
for _c in CARDS:
    if _c["key"] in _COR:
        _c["text"] = _COR[_c["key"]]["text"] or _c["text"]; _c["extra"] = _COR[_c["key"]]["extra"] or _c["extra"]
# F-20261116-CLAUDE-03: cloze de estrutura localizável sem figura ganha a imagem do Kenhub da estrutura (nota de referência, marca preservada)
_KHIMG = {"au-liso-celula": "khref-dd78e1b3ef8921ee02c6-back.jpg", "au-tendao-nao-fascia": "khref-560ce0ca69b413ffeef8-back.jpg", "au-hierarquia": "khref-bfd00c8611d1a926faf0-back.jpg", "au-mimica": "khref-1a8e2905d8ca3cb09c2d-back.jpg", "au-ecm": "khref-dbb3d47e9e94b3f28a65-back.jpg", "au-formato-a": "khref-75e2d023b7b660403f6f-back.jpg", "au-formato-b": "khref-792fd34e36d993ee8a27-back.jpg", "au-formato-c": "khref-a25aadbfd27373ace095-back.jpg", "au-tamanho-a": "khref-8df1d4ce4b7baffc167b-back.jpg", "au-tamanho-b": "khref-0905c1d70daa9d0df12f-back.jpg", "au-direcao": "khref-85785e723d009dab4fc1-back.jpg", "au-posicao": "khref-8329f67dec65ebec3b95-back.jpg", "au-manguito": "khref-838c2a142921b76f589e-back.jpg", "au-acao-a": "khref-dcd1f9c43c5e4b199f44-back.jpg", "au-acao-b": "khref-73be239d71b71ff73e56-back.jpg", "au-acao-c": "khref-57863a56373f405d945d-back.jpg", "au-reflexa": "khref-5fa33ee2e5a391c52949-back.jpg", "au-origens": "khref-e9b92a5e6f0aa32a7f04-back.jpg", "au-vasos": "khref-455ea5a429a740d6047c-back.jpg", "au-formato-d": "khref-0a4083b530fb09c9818b-back.jpg"}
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
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "khref-0a4083b530fb09c9818b-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo serrátil anterior em destaque, com a borda denteada nas costelas",
 "khref-455ea5a429a740d6047c-back.jpg": "figura do Kenhub (nota de referência, marca preservada): túnica média da artéria em corte histológico",
 "khref-2f99952506fcdd20291b-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo cardíaco em destaque",
 "khref-dd78e1b3ef8921ee02c6-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo liso em destaque",
 "khref-560ce0ca69b413ffeef8-back.jpg": "figura do Kenhub (nota de referência, marca preservada): periósteo em destaque",
 "khref-bfd00c8611d1a926faf0-back.jpg": "figura do Kenhub (nota de referência, marca preservada): sarcômero em destaque",
 "khref-1a8e2905d8ca3cb09c2d-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo orbicular da boca em destaque",
 "khref-dbb3d47e9e94b3f28a65-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo esternocleidomastóideo em destaque",
 "khref-75e2d023b7b660403f6f-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo deltoide em destaque",
 "khref-792fd34e36d993ee8a27-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo piriforme em destaque",
 "khref-a25aadbfd27373ace095-back.jpg": "figura do Kenhub (nota de referência, marca preservada): platisma em destaque",
 "khref-8df1d4ce4b7baffc167b-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo latíssimo do dorso em destaque",
 "khref-0905c1d70daa9d0df12f-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo glúteo máximo em destaque",
 "khref-85785e723d009dab4fc1-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo reto do abdome em destaque",
 "khref-8329f67dec65ebec3b95-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo oblíquo externo do abdome em destaque",
 "khref-838c2a142921b76f589e-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo supraespinal em destaque",
 "khref-dcd1f9c43c5e4b199f44-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo tensor da fáscia lata em destaque",
 "khref-73be239d71b71ff73e56-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo supinador em destaque",
 "khref-57863a56373f405d945d-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo flexor radial do carpo em destaque",
 "khref-5fa33ee2e5a391c52949-back.jpg": "figura do Kenhub (nota de referência, marca preservada): diafragma em destaque",
 "khref-e9b92a5e6f0aa32a7f04-back.jpg": "figura do Kenhub (nota de referência, marca preservada): músculo bíceps braquial em destaque",
 "nebli-uc02-an04-peristalse.png": "lâmina 7: intestino delgado em corte com a musculatura longitudinal e a circular em detalhe",
 "nebli-uc02-an04-composicao.png": "lâmina 11: braço com tendão, ventre, origem (ponto fixo) e inserção (ponto móvel) apontados",
 "nebli-uc02-an04-fascia-camadas.png": "lâmina 12: bloco da pele ao músculo com a fáscia superficial e a fáscia profunda",
 "nebli-uc02-an04-fascia-funcoes.png": "lâmina 14: corte de um membro com pele, camadas de gordura, fáscia profunda, periósteo e osso",
 "nebli-uc02-an04-envoltorios.png": "lâmina 16: músculo em corte com epimísio, perimísio e endomísio e o esquema músculo, fascículo, fibra, miofibrila, sarcômero",
 "nebli-uc02-an04-compartimentos.png": "lâmina 18: corte da perna com os septos intermusculares, a fáscia muscular e os compartimentos rotulados",
 "nebli-uc02-an04-retinaculos.png": "lâmina 19: retináculos dos flexores no pé e dos extensores na mão",
 "nebli-uc02-an04-tendao.png": "lâmina 21: tendão com o órgão tendinoso de Golgi e as junções miotendínea e osteotendínea",
 "nebli-uc02-an04-bainhas.png": "lâmina 22: bainhas sinoviais dos tendões no tornozelo e na mão",
 "nebli-uc02-an04-aponeuroses.png": "lâmina 23: aponeuroses abdominal, epicraniana, palmar, plantar e toracolombar",
 "nebli-uc02-an04-padroes.png": "lâmina 26: desenhos dos padrões paralelo, fusiforme, circular e triangular",
 "nebli-uc02-an04-peniforme.png": "lâmina 27: desenhos dos músculos unipenado, bipenado e multipenado",
 "nebli-uc02-an04-ventres.png": "lâmina 29: digástrico com os dois ventres e o tendão intermediário, e reto do abdome poligástrico",
 "nebli-uc02-an04-insercoes.png": "lâmina 31: flexores do carpo e extensor longo dos dedos com os tendões de inserção",
 "nebli-uc02-an04-intrinseca.png": "lâmina 36: musculatura intrínseca da mão e extrínseca do antebraço",
 "nebli-uc02-an04-biarticular.png": "lâmina 39: exemplos de músculo monoarticular, biarticular (sartório) e triarticular",
 "nebli-uc02-an04-classes.png": "lâminas 45 a 47: os três esquemas de alavanca lado a lado, com eixo, carga e força no meio, nessa ordem",
 "nebli-uc02-an04-origem.png": "lâmina 11: braço em flexão com a origem (ponto fixo), a inserção (ponto móvel), a força e a tração",
 "nebli-uc02-an04-alavanca-1.png": "lâmina 45: cabeça sobre a atlanto-occipital com força, eixo e carga da alavanca de primeira classe",
 "nebli-uc02-an04-alavanca-2.png": "lâmina 46: pé na ponta com o tríceps sural, eixo na metatarsofalângica e o peso do corpo",
 "nebli-uc02-an04-alavanca-3.png": "lâmina 47: cotovelo em flexão com o bíceps braquial, eixo e peso do antebraço",
 "nebli-uc02-an04-unidade-motora.png": "lâmina 48: neurônios motores e as fibras que cada um inerva, com a junção neuromuscular",
 "nebli-uc02-an04-contracoes.png": "lâmina 52: braço com haltere parado, subindo e descendo, para as três contrações",
 "nebli-uc02-an04-hipertrofia.png": "lâmina 54: braço em hipertrofia e atrofia e a fibra com miofibrilas, mitocôndrias e retículo",
 "nebli-uc02-an04-funcional.png": "lâmina 56: cotovelo com bíceps (agonista), braquial (sinergista), tríceps (antagonista) e fixadores do ombro",
 "nebli-uc02-an04-pares.png": "lâmina 57: corpo de frente e de costas com flexores anteriores e extensores posteriores",
}
REVISAO = {}
ESCOPO = {"objetivo": "O músculo como elemento ativo do aparelho locomotor: os três tipos de músculo, a composição e os envoltórios do músculo esquelético, as classificações que dão nome aos músculos, as alavancas, os tipos de contração e a classificação funcional.",
          "centrais": [("elementos passivos e ativos", "au-passivos"),
                       ("tipos de músculo", "au-tipos", "kh-tecido-esqueletico", "kh-tecido-cardiaco", "kh-tecido-liso"),
                       ("composição e fixação do músculo esquelético", "au-composicao", "au-origem-insercao", "au-tendao-nao-fascia"),
                       ("envoltórios", "au-envoltorios", "kh-epimisio", "kh-perimisio", "kh-endomisio"),
                       ("força × amplitude e nomes por origem", "au-forca-amplitude", "au-origens"),
                       ("alavancas", "au-alavanca-def", "au-conectores", "au-classes", "au-alavanca-3"),
                       ("unidade motora, tônus e contração", "au-unidade-motora", "au-tonus", "au-fasica", "au-hipertrofia"),
                       ("classificação funcional", "au-funcional", "au-pares")],
          "exemplos": ["síndrome compartimental e fasciotomia como consequência da fáscia inextensível", "paralisia flácida e espástica como distúrbios do tônus"],
          "outras_aulas": ["histologia e fisiologia da contração (sarcômero, tipos de fibra, junção neuromuscular): Histologia e Fisiologia", "origem, inserção e ação de cada músculo: aulas de membros e tronco"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
