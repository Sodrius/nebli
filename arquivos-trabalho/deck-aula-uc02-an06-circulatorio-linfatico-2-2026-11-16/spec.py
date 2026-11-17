# Especificação — Generalidades sobre os sistemas circulatório e linfático II (UC02 P3, Anatomia; Profa. Katiúcia Paiva; 47 lâminas).
# Linha de Davi para anatomia da UC02 (F-20261115-CLAUDE-04 e -06): IO do Kenhub de toda estrutura da aula › AnKing ligado › cloze do slide;
# Kenhub em IO sempre antes de IO ou cloze do slide; figura com um destaque para identificar, várias setas para relação; sem figura repetida.
# Organizador com no máximo 3 lacunas por card (MODELOS-AUTORAL C4, 16/11). Ordem = lâminas. Frente em português, verso em inglês.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, acervo, ORG, finalizar, _call

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-an06-20261116a"
SHORT = "u2an06"
LESSON = "2026-uc02-anatomia-06-circulatorio-linfatico-2"
DECK = "NEBLI::UC02::P3::Anatomia::21 Sistemas circulatório e linfático II"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (com Parte E e C4 de 16/11) + GUIA-4 + pipeline v20, 16/11/2026 (F-20261115-CLAUDE-04 e -06, F-20261116-CLAUDE-01 e -02)"
_FIGS = ["trajeto", "arco", "toracicos", "trigono", "safenas", "porta", "azigo", "veias-abdominais", "veias-ms", "veias-mi", "superficial-tronco", "sistemas-veias", "aorta-abdominal"]
MEDIA = {f"nebli-uc02-an06-{n}.png": f"img/nebli-uc02-an06-{n}.png" for n in _FIGS}
BUSCA = ("Três caminhos (16/11): Kenhub da Referência Externa por nome de cada artéria e veia da aula (busca/kenhub-inventario.txt); palavra-chave em AnKing e Referências "
         "Externas (busca/anking.txt: aortic arch branches, celiac trunk, mesenteric arteries, iliac arteries, femoral triangle, saphenous veins, portal vein, azygos vein, "
         "vena cava, circle of Willis, internal thoracic artery, coronary sinus, cephalic/basilic veins, collateral circulation, gonadal vessels); significado em todos os "
         "acervos (busca/semantica.jsonl). ")
L = LESSON
def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    c = acervo(nid, cod, bloco, alvo, slide, motivo, lesson=L, run_id=RUN_ID, **kw)
    if not c.get("itens"): c["itens"] = list(kw.get("itens", []))  # acervo() devolve sh() sem os itens quando a nota já tem cópia NEBLI viva
    return c
_COR = {"V": "verde", "A": "azul", "R": "rosa"}
def KH(key, nid, cod, bloco, alvo, slide, motivo, itens):
    """IO do Kenhub; se a nota já tem cópia NEBLI viva em outra aula (aulas 01, 04 e 05 já puxaram vários vasos), entra por associação, sem duplicar."""
    vivas = _call("findNotes", query=f'"tag:NEBLI::source::nid-{nid}" -"tag:NEBLI::retirado::*" -"tag:NEBLI::run::{RUN_ID}"')
    if vivas:
        return sh(vivas[0], _COR[cod[0]], bloco, alvo, slide, motivo + "; a nota já é de outra aula e entra aqui por associação", itens=list(itens))
    return kh("kh-" + key, nid, cod, bloco, alvo, slide, motivo, itens=list(itens))
def _m(pares, cod, slide, itens, motivo, bloco):
    return [KH(k, nid, cod, bloco, alvo, slide, motivo, itens) for k, nid, alvo in pares]
# notas da aula 05 associadas aqui: o id vem do recibo vivo da aula 05 (a atualização de lá pode recriar a nota com id novo)
_A5 = {x["key"]: x["nid"] for x in _json.loads((HERE.parent / "deck-aula-uc02-an05-circulatorio-linfatico-1-2026-11-16" / "receipt.json").read_text())["notes"]}
CIR, ARC, DES, FEM, VMI, ABD, AZI, VMS = ("A-tipos-de-circulacao", "B-arco-da-aorta", "C-aorta-descendente", "D-trigono-femoral-e-arterias-do-membro-inferior",
                                          "E-veias-do-membro-inferior", "F-veias-abdominais-e-porta", "G-retorno-toracico-e-azigo", "H-veias-do-membro-superior-e-cavas")
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: IMG(f"nebli-uc02-an06-{n}.png")
SEM = "busquei em AnKing, MCAT, AnatoKing, Dope, BlueLink e Kenhub (busca/anking.txt e semantica.jsonl); "
CLI = SEM + "o AnKing só tem a clínica (dissecção, coarctação, varizes, síndrome da cava, isquemia mesentérica); "

EXCLUIDOS = [
 (1471990657613, "AnKing coarctação da aorta, dissecção, ruptura traumática e demais cards do arco: patologia vascular, fora da aula"),
 (1482289647560, "AnKing isquemia mesentérica, atresias, varicocele e torção testicular: clínica, fora da aula"),
 (1486778696654, "AnKing 'contents of the femoral triangle' e 'femoral sheath': lacuna de quatro itens; o conteúdo do trígono entra pelo AnKing da ordem lateral-medial"),
 (1463078999188, "AnKing drenagem da gônada esquerda (veia gonadal, renal, cava): lacuna de frase; anatomia regional da UC do sistema urinário"),
 (1473733277472, "AnKing síndrome da veia cava superior e varizes esofágicas: clínica; a aula só usa a obstrução das cavas para mostrar o papel do sistema ázigo"),
 (1474511979294, "AnKing nível de bifurcação da carótida e demais cards do polígono de Willis: neuroanatomia vascular (UC07)"),
 (1486778716772, "AnKing limite superior do trígono femoral (duplica o organizador dos limites, verso vazio), safena magna no trígono 1521680301551 (raiz na frente, verso cirúrgico) e formação da cava inferior 1521594761405 (nível vertebral fora da aula, siglas): retirados pelo revisor único, 16/11"),
 (1792571968925, "Kenhub ramos de cada artéria (ramos mamários, gástricas curtas, cólicas), veias de cada órgão e artérias do pé: anatomia regional detalhada, das UCs de sistemas"),
]
FORA_DO_RECORTE = []
ESTRUTURAS_FORA = {
 "Bexiga": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula",
 "Caixa torácica": "expressão genérica do roteiro (parede do tórax), não é uma estrutura a identificar nesta aula",
 "Canal vertebral": "aparece só numa questão do banco sobre cavidades, que é da Anatomia 01",
 "Cavidade abdominopélvica": "aparece só na questão do banco sobre cavidades, que é da Anatomia 01",
 "Cavidade pélvica": "aparece só na questão do banco sobre cavidades, que é da Anatomia 01",
 "Cavidade torácica": "aparece como território drenado pela veia cava superior; a cavidade é card da Anatomia 01",
 "Central": "palavra comum no texto (parte central), não a estrutura do Kenhub",
 "Cisterna do quilo": "questão dos ductos linfáticos classificada nesta aula; a estrutura é card da Anatomia 05 (associado pelo card do ducto torácico)",
 "Coração": "o coração inteiro é o assunto da Anatomia 05; aqui entram as câmaras e valvas do trajeto, por associação",
 "Cranial": "termo de direção numa questão do banco, da Anatomia 01",
 "Crânio": "aparece só na questão do banco sobre cavidades, da Anatomia 01",
 "Diafragma": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula",
 "Ducto linfático direito": "questão dos ductos linfáticos classificada nesta aula; a estrutura é card da Anatomia 05",
 "Ducto torácico": "questão dos ductos linfáticos classificada nesta aula; o card do ducto torácico da Anatomia 05 entra por associação",
 "Duodeno": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula",
 "Escápula": "rótulo de osso numa figura do material complementar; osso é da Anatomia 02",
 "Estômago": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula",
 "Esôfago": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula",
 "Fáscia lata": "citada só como referência de profundidade das veias; a fáscia é card da Anatomia 04",
 "Fígado": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula",
 "Intestino delgado": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula",
 "Limbo da fossa oval": "detalhe interno do átrio direito numa figura do material complementar; não é vaso nem ponto da aula",
 "Mediastino": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula",
 "Membro superior": "território dos ramos do arco, não uma estrutura; as artérias e veias do membro entram como IO",
 "Ovário": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula",
 "Pericárdio": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula",
 "Porta hepática": "o texto diz 'veia porta hepática', que tem IO; 'porta hepática' no Kenhub é o hilo do fígado, de outra aula",
 "Próstata": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula",
 "Pâncreas": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula",
 "Quadrante superior direito": "aparece na explicação da questão dos ductos linfáticos, que é da Anatomia 05",
 "Radial": "palavra dentro de 'veia radial' e 'artéria radial', que já têm IO",
 "Testículo": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula",
 "Tronco intestinal": "aparece só na questão dos ductos linfáticos; é card da Anatomia 05",
 "Ulnar": "palavra dentro de 'veia ulnar' e 'artéria ulnar', que já têm IO",
 "Útero": "órgão citado só como território irrigado ou drenado pelo vaso; o órgão é de outra aula"
}

CARDS = [
 # ---------- A. Tipos de circulação (2–7)
 au("au-coronariana", "<b>Circulação coronariana</b>: é a parte da circulação {{c1::sistêmica}} que irriga o próprio coração.",
    "A-aula", CIR, "circulação coronariana", 2, "lâmina 2", extra="The lecture lists pulmonary, systemic and fetal circulation." + IMG("khref-a6c3092bd5cd1561a35b-back.jpg"), itens=["L2"], lacuna=CLI + "nenhum card situa a circulação coronariana"),
 au("au-trajeto-direito", "Do <b>átrio direito</b>, o sangue passa pela valva tricúspide ao ventrículo direito e, pela valva {{c1::pulmonar}}, ao {{c1::tronco pulmonar}}.",
    "V-pilar", CIR, "trajeto do sangue no lado direito", 3, "lâmina 3 e roteiro teórico", extra="The right atrium receives the two venae cavae and the coronary sinus." + FIG("trajeto"), itens=["L3"],
    lacuna="o MCAT tem o trajeto inteiro numa lacuna de dez etapas; falta o trecho em lacunas curtas"),
 au("au-trajeto-esquerdo", "Depois da <b>hematose</b>, o sangue oxigenado chega ao {{c1::átrio}} esquerdo por quatro veias e sai do ventrículo esquerdo pela valva {{c1::aórtica}}.",
    "V-pilar", CIR, "trajeto do sangue no lado esquerdo", 3, "lâmina 3 e roteiro teórico", extra="Pulmonary veins, left atrium, mitral valve, left ventricle, aortic valve, aorta." + IMG("khref-361e8082503cf3ed0323-back.jpg"), itens=["L3"],
    lacuna="o MCAT tem o trajeto inteiro numa lacuna de dez etapas; falta o trecho em lacunas curtas"),
 *_m([("tronco-pulmonar", 1792571969029, "tronco pulmonar"), ("pulmonar-direita", 1792571969031, "artéria pulmonar direita"), ("veias-pulmonares", 1792571969030, "veias pulmonares")],
     "A-aula", 3, ["L3", "L5"], "lâmina 3: os vasos da circulação pulmonar", CIR),
 au("au-aorta-partes", "<b>Aorta torácica</b>: reúne a parte ascendente, o {{c1::arco}} e a parte descendente até o diafragma, e abaixo dele a aorta passa a se chamar {{c1::abdominal}}.",
    "A-aula", CIR, "partes da aorta", 6, "lâmina 6", extra="The abdominal aorta gives the abdominal and pelvic branches." + IMG("khref-24acfb83ca071661fd0f-back.jpg"), itens=["L6"], lacuna=CLI + "nenhum card dá as partes da aorta"),
 *_m([("aorta-ascendente", 1792571968966, "aorta ascendente"), ("arco-aortico", 1792571968946, "arco da aorta"), ("aorta-toracica", 1792571968740, "aorta descendente torácica"),
      ("aorta-abdominal", 1792571968752, "aorta abdominal")], "A-aula", 6, ["L6", "L5"], "lâminas 5 e 6: as partes da aorta", CIR),
 *_m([("coronaria-direita", 1792571969102, "artéria coronária direita"), ("coronaria-esquerda", 1792571969171, "artéria coronária esquerda"), ("ostio-seio-coronario", 1792571969123, "óstio do seio coronário")],
     "A-aula", 7, ["L7", "L46"], "lâminas 7 e 46: circulação coronariana e seio coronário", CIR),
 au("au-colateral", "<b>Circulação colateral</b>: quando um vaso principal é ocluído, as {{c1::anastomoses}} aumentam e dão um trajeto alternativo, mas levam tempo para abrir.",
    "R-detalhe", CIR, "circulação colateral", 5, "Moore, capítulo 1: artérias", extra="That is why they usually cannot compensate for a sudden occlusion.", itens=["MO1"],
    lacuna="o AnKing cita colaterais só na coarctação; falta o princípio"),
 au("au-terminais", "<b>Artérias terminais</b> não se anastomosam com as vizinhas, e por isso a sua oclusão interrompe a irrigação, como na {{c1::retina}}.",
    "R-detalhe", CIR, "artérias terminais", 5, "Moore, capítulo 1: artérias", extra="Functional end arteries supply parts of the brain, liver, kidneys, spleen and intestines.", itens=["MO3"],
    lacuna=SEM + "nenhum card define artéria terminal"),
 # ---------- B. Arco da aorta (8–12)
 au("au-arco", ORG("<b>Arco da aorta</b>, ramos e território:<br><br>- lado <u>direito</u> da cabeça e membro superior direito: tronco {{c1::braquiocefálico}}<br>- lado <u>esquerdo</u> da cabeça e do pescoço: {{c1::carótida comum}} esquerda<br>- <u>membro superior</u> esquerdo: {{c1::subclávia}} esquerda"),
    "V-pilar", ARC, "ramos do arco da aorta", 8, "lâmina 8, roteiro teórico e P4", extra="Three branches, from right to left." + FIG("arco"), itens=["L8", "PV1"],
    lacuna="o AnKing cita o arco só em doenças; falta a lista dos ramos com o território"),
 au("au-tronco-braquiocefalico", "<b>Tronco braquiocefálico</b>: existe só do lado {{c1::direito}} e se divide na carótida comum e na {{c1::subclávia}} desse lado.",
    "V-pilar", ARC, "tronco braquiocefálico só à direita", 8, "P4 (assinale a incorreta) e lâmina 8", extra="On the left, the common carotid and the subclavian arteries arise directly from the arch." + IMG("khref-d6c6669c60d6033a0dcd-back.jpg"), itens=["PV1", "L8"],
    lacuna="o AnKing não tem o tronco braquiocefálico como card; a pegadinha da prova é o lado"),
 *_m([("tronco-braquiocefalico", 1792571968969, "tronco braquiocefálico"), ("carotida-comum-esquerda", 1792571968960, "artéria carótida comum esquerda"),
      ("subclavia-esquerda", 1792571968929, "artéria subclávia esquerda")], "A-aula", 8, ["L8", "PV1"], "lâmina 8: os três ramos do arco", ARC),
 *_m([("carotida-comum-direita", 1792571968959, "artéria carótida comum direita"), ("subclavia-direita", 1792571968964, "artéria subclávia direita")], "A-aula", 8, ["L8", "PV1"],
     "lâmina 8 e P4: os ramos do tronco braquiocefálico", ARC),
 au("au-willis", "<b>Circulação cerebral</b>: vem das artérias carótidas {{c1::internas}} e das {{c1::vertebrais}}, que se unem no polígono de Willis.",
    "A-aula", ARC, "artérias da circulação cerebral", 9, "lâmina 9", extra="The vertebral arteries are branches of the subclavian arteries." + IMG("khref-00f35e9dfc0f4b36057e-back.jpg"), itens=["L9"],
    lacuna="o AnKing detalha o polígono na neuroanatomia; falta de onde vem o sangue"),
 *_m([("carotida-interna", 1792591018434, "artéria carótida interna"), ("carotida-externa", 1792591018433, "artéria carótida externa"), ("vertebral", 1792571968741, "artéria vertebral")],
     "A-aula", 10, ["L10", "L9"], "lâminas 9 e 10: artérias da cabeça e do pescoço", ARC),
 au("au-ms-arterias", "No <b>membro superior</b>, a artéria subclávia continua como {{c1::axilar}} e depois como {{c1::braquial}}, que se divide em radial e ulnar.",
    "A-aula", ARC, "sequência das artérias do membro superior", 11, "lâmina 11 e roteiro teórico", extra="The name changes with the region the artery crosses." + IMG("khref-dbe7f1aae0914e6d-back.jpg"), itens=["L11"],
    lacuna="o AnKing cita a braquial com o nervo mediano; falta a sequência"),
 *_m([("axilar", 1792540111695, "artéria axilar"), ("braquial", 1792540111712, "artéria braquial"), ("radial", 1792540111767, "artéria radial"), ("ulnar", 1792540111770, "artéria ulnar")],
     "A-aula", 11, ["L11"], "lâmina 11: artérias do membro superior", ARC),
 au("au-toracica-interna", "<b>Artéria torácica interna</b> (antiga mamária interna): é ramo da {{c1::subclávia}} e irriga a parede {{c1::anterior}} do tórax.",
    "A-aula", ARC, "artéria torácica interna", 12, "lâmina 12 e roteiro teórico", extra="There is one on each side, running beside the sternum." + IMG("khref-449a14b055deef4482b3-back.jpg"), itens=["L12"],
    lacuna="o AnKing cita a torácica interna só na coarctação; falta a origem"),
 KH("toracica-interna", 1792571968870, "A-aula", ARC, "artéria torácica interna", 12, "lâmina 12", ["L12"]),
 # ---------- C. Aorta descendente (13–18)
 au("au-toracica-ramos", ORG("<b>Aorta torácica descendente</b>, ramos:<br><br>- <u>viscerais</u>: pericárdicas, {{c1::bronquiais}}, esofágicas e mediastinais<br>- <u>parietais</u>: {{c1::intercostais posteriores}}, subcostais e frênicas superiores"),
    "A-aula", DES, "ramos da aorta torácica", 14, "lâmina 14 e roteiro teórico", extra="Visceral branches go to organs; parietal branches go to the wall and the diaphragm." + FIG("toracicos"), itens=["L14"],
    lacuna=CLI + "nenhum card lista os ramos da aorta torácica"),
 K(1486767263733, "A-step", DES, "três ramos do tronco celíaco", 16, "AnKing: hepática comum, esplênica e gástrica esquerda (lâmina 16)", itens=["L16"]),
 *_m([("tronco-celiaco", 1792571969281, "tronco celíaco"), ("hepatica-comum", 1792571968962, "artéria hepática comum"), ("gastrica-esquerda", 1792571968961, "artéria gástrica esquerda"),
      ("esplenica", 1792571968963, "artéria esplênica"), ("mesenterica-superior", 1792571969306, "artéria mesentérica superior")], "A-aula", 16, ["L16"], "lâmina 16: ramos da aorta abdominal", DES),
 au("au-mesentericas", "<b>Artérias mesentéricas</b>: a {{c1::superior}} irriga o intestino delgado e o colo até o transverso, e a {{c1::inferior}} irriga do colo transverso ao reto.",
    "A-aula", DES, "território das mesentéricas", 16, "lâminas 16 e 17", extra="The superior mesenteric artery also supplies the cecum and part of the pancreas." + FIG("aorta-abdominal"), itens=["L16", "L17"],
    lacuna="o AnKing trata da isquemia mesentérica; falta o território de cada uma"),
 au("au-abdominal-pares", ORG("<b>Aorta abdominal</b>, ramos pares e o que irrigam:<br><br>- <u>rins</u>: {{c1::renais}}<br>- testículos ou <u>ovários</u>: {{c1::gonadais}}<br>- face inferior do <u>diafragma</u>: {{c1::frênicas}} inferiores"),
    "A-aula", DES, "ramos pares da aorta abdominal", 17, "lâminas 16 e 17 e roteiro teórico", extra="The suprarenal arteries are also paired branches." + IMG("khref-c1e526a56a0057c3f18b-back.jpg"), itens=["L16", "L17"],
    lacuna=CLI + "nenhum card lista os ramos pares da aorta abdominal"),
 *_m([("renal", 1792591018263, "artéria renal"), ("testicular", 1792571969253, "artéria testicular"), ("mesenterica-inferior", 1792591018074, "artéria mesentérica inferior")], "A-aula", 17,
     ["L17"], "lâmina 17: ramos da aorta abdominal", DES),
 au("au-iliacas", "<b>Artérias ilíacas</b>: a {{c1::externa}} segue para o membro inferior, e a {{c1::interna}} irriga os órgãos da pelve e a região glútea.",
    "V-pilar", DES, "ilíaca externa e interna", 18, "lâmina 18, roteiro teórico e P4", extra="The common iliac arteries are the terminal branches of the aorta." + IMG("khref-e705a217380c019a03fe-back.jpg"), itens=["L18", "PV1"],
    lacuna="o AnKing cita a ilíaca interna em relações pélvicas; falta o par externa e interna"),
 *_m([("iliaca-comum", 1792571968753, "artéria ilíaca comum"), ("iliaca-externa", 1792571969251, "artéria ilíaca externa"), ("iliaca-interna", 1792571968754, "artéria ilíaca interna")],
     "A-aula", 18, ["L18", "PV1"], "lâmina 18", DES),
 # ---------- D. Trígono femoral e artérias do membro inferior (19–21)
 au("au-trigono-limites", ORG("<b>Trígono femoral</b>, limites:<br><br>- <u>superior</u>: ligamento {{c1::inguinal}}<br>- <u>lateral</u>: músculo {{c1::sartório}}<br>- <u>medial</u>: músculo {{c1::adutor longo}}"),
    "V-pilar", FEM, "limites do trígono femoral", 20, "lâmina 20 e roteiro teórico", extra="From lateral to medial it holds the femoral nerve, artery, vein and the deep inguinal lymph nodes." + FIG("trigono"), itens=["L20"],
    lacuna="o AnKing dá o conteúdo do trígono; faltam os três limites lado a lado"),
 K(1486778497083, "A-step", FEM, "região femoral de lateral para medial: nervo, artéria, veia, linfáticos", 20, "AnKing: a ordem do conteúdo do trígono femoral (lâmina 20)", itens=["L20"]),
 *_m([("ligamento-inguinal", 1792571969233, "ligamento inguinal"), ("sartorio", 1792540111889, "músculo sartório"), ("adutor-longo", 1792540111894, "músculo adutor longo"),
      ("nervo-femoral", 1792571969263, "nervo femoral"), ("arteria-femoral", 1792571969250, "artéria femoral"), ("veia-femoral", 1792571969268, "veia femoral")], "A-aula", 20, ["L20"],
     "lâmina 20: limites e conteúdo do trígono femoral", FEM),
 au("au-mi-arterias", "No <b>membro inferior</b>, a artéria ilíaca externa continua como {{c1::femoral}} e, atrás do joelho, como {{c1::poplítea}}.",
    "A-aula", FEM, "sequência das artérias do membro inferior", 20, "lâminas 18 e 20 e roteiro teórico", extra="Below the knee it divides into the anterior and posterior tibial arteries." + IMG("khref-4831abf03b0090ed400e-back.jpg"), itens=["L18", "L20"],
    lacuna="o AnKing cita a femoral no trígono; falta a sequência"),
 *_m([("poplitea", 1792571968619, "artéria poplítea"), ("tibial-anterior", 1792571968622, "artéria tibial anterior"), ("tibial-posterior", 1792571968623, "artéria tibial posterior"),
      ("dorsal-pe", 1792571968630, "artéria dorsal do pé")], "R-detalhe", 20, ["L18"], "lâmina 21: principais artérias do membro inferior", FEM),
 # ---------- E. Veias do membro inferior (22–26)
 au("au-drenagem-mi", ORG("<b>Veias do membro inferior</b>, sistemas:<br><br>- sob a <u>fáscia</u>, junto das artérias: {{c1::profundas}}<br>- na tela <u>subcutânea</u>, independentes das artérias: {{c1::superficiais}}<br>- <u>ligam</u> os dois sistemas: {{c1::perfurantes}}"),
    "V-pilar", VMI, "veias profundas, superficiais e perfurantes", 23, "lâmina 23 e roteiro teórico", extra="Deep veins of the limbs usually run in pairs beside the artery." + FIG("veias-mi"), itens=["L23", "MO2"],
    lacuna="o AnKing cita as veias em varizes; falta a organização em três sistemas"),
 au("au-safenas", "<b>Veia safena magna</b>: entra na veia {{c1::femoral}} pelo hiato safeno, e a safena <u>parva</u> entra na veia {{c1::poplítea}}.",
    "V-pilar", VMI, "onde desembocam as safenas", 24, "lâmina 24 e roteiro teórico", extra="The great saphenous vein runs on the medial side; the small one runs behind the leg and pierces the fascia." + FIG("safenas"),
    itens=["L24", "L22"], lacuna="o AnKing diz que a safena magna chega à femoral no trígono; falta o par com a safena parva"),
 *_m([("safena-magna", 1792571968629, "veia safena magna"), ("safena-parva", 1792571968627, "veia safena parva"), ("arco-venoso-dorsal", 1792540111936, "arco venoso dorsal do pé")],
     "A-aula", 22, ["L22", "L24"], "lâminas 22 e 24: veias superficiais do membro inferior", VMI),
 au("au-femoral-iliaca", "<b>Veia femoral</b>: ao entrar na pelve, passa a se chamar veia ilíaca {{c1::externa}}, que se une à ilíaca interna e forma a ilíaca {{c1::comum}}.",
    "A-aula", VMI, "da veia femoral à ilíaca comum", 22, "monitoria e gabarito dos exercícios", extra="Deep veins from below upward: plantar, tibial and fibular, popliteal and femoral." + IMG("khref-3853c220f0d2fcc24626-back.jpg"), itens=["M1", "EX1"],
    lacuna=SEM + "nenhum card dá a continuação da veia femoral"),
 *_m([("v-iliaca-comum", 1792571969269, "veia ilíaca comum"), ("v-iliaca-externa", 1792591018237, "veia ilíaca externa"), ("v-iliaca-interna", 1792571969271, "veia ilíaca interna")], "A-aula", 22,
     ["L22", "M1", "L28"], "lâminas 22 e 28: veias ilíacas", VMI),
 # ---------- F. Veias abdominais e porta (27–31)
 au("au-cavas", "<b>Veias cavas</b>: a inferior nasce da união das duas veias {{c1::ilíacas comuns}}, e a superior nasce da união das duas veias {{c1::braquiocefálicas}}.",
    "V-pilar", ABD, "formação das veias cavas", 28, "roteiro teórico, monitoria e P4", extra="The inferior vena cava drains the abdomen, pelvis and lower limbs; the superior drains the thorax, upper limbs, head and neck." + FIG("braquiocefalicas"),
    itens=["RT1", "M1", "PV1", "L45"], lacuna="o AnKing dá a formação da cava inferior; falta o par com a cava superior"),
 *_m([("veia-cava-inferior", 1792571968914, "veia cava inferior"), ("veia-renal", 1792591018277, "veia renal"), ("veias-hepaticas", 1792591018083, "veias hepáticas")], "A-aula", 28, ["L28", "L5"],
     "lâmina 28: tributárias da veia cava inferior", ABD),
 au("au-abdominais", "Chegam direto à <b>veia cava inferior</b> as veias renais, suprarrenais, gonadais, frênicas inferiores e {{c1::hepáticas}}, que trazem o sangue que já passou pelo fígado.",
    "A-aula", ABD, "tributárias da veia cava inferior", 28, "lâmina 28 e roteiro teórico", extra="Blood from the gut goes through the portal vein and the liver before it reaches the vena cava." + FIG("veias-abdominais"), itens=["L28"],
    lacuna=SEM + "nenhum card lista as tributárias da cava inferior"),
 au("au-porta-funcao", "<b>Sistema porta hepático</b>: leva o sangue venoso dos órgãos gastrointestinais e do {{c1::baço}} ao {{c1::fígado}}, antes de ele chegar à veia cava inferior.",
    "V-pilar", ABD, "sistema porta hepático", 29, "lâmina 29 e roteiro teórico", extra="There the absorbed nutrients are stored and substances are detoxified." + IMG("khref-312443cbccef9bd1184b-back.jpg"), itens=["L29"],
    lacuna="o AnKing trata das anastomoses portossistêmicas; falta a definição"),
 au("au-porta-formacao", "<b>Veia porta</b>: forma-se pela veia {{c1::esplênica}} com as veias {{c1::mesentéricas}} superior e inferior.",
    "V-pilar", ABD, "formação da veia porta", 30, "lâmina 30", extra="The right and left gastric veins and the cystic vein also drain into it." + FIG("porta"), itens=["L30"],
    lacuna="o AnKing cita a porta em hipertensão portal; falta a formação"),
 *_m([("veia-porta", 1792571969299, "veia porta hepática"), ("v-mesenterica-superior", 1792591018082, "veia mesentérica superior"), ("v-mesenterica-inferior", 1792591018187, "veia mesentérica inferior")],
     "A-aula", 30, ["L30", "L28"], "lâmina 30: veias do sistema porta", ABD),
 # ---------- G. Retorno torácico e ázigo (32–39)
 au("au-azigo", "<b>Veia ázigo</b>: é tributária da veia cava {{c1::superior}} e forma uma via {{c1::colateral}} entre as duas cavas.",
    "V-pilar", AZI, "veia ázigo", 33, "lâminas 33 e 38 e roteiro teórico", extra="It drains the thorax, abdomen and back when the inferior vena cava is obstructed." + FIG("azigo"), itens=["L33", "L38"],
    lacuna="o AnKing cita a ázigo no diafragma e na síndrome da cava; falta o papel de via colateral"),
 au("au-azigo-lados", "<b>Sistema ázigo</b>: a veia ázigo recebe as intercostais posteriores {{c1::direitas}}, e a hemiázigo e a hemiázigo acessória recebem as {{c1::esquerdas}}.",
    "A-aula", AZI, "lados do sistema ázigo", 36, "lâmina 36", extra="The hemiazygos veins cross the midline and empty into the azygos vein." + IMG("khref-12a48860b7a62041954c-back.jpg"), itens=["L36"],
    lacuna=SEM + "nenhum card dá os lados do sistema ázigo"),
 *_m([("azigo", 1792571968878, "veia ázigo"), ("hemiazigo", 1792571968879, "veia hemiázigo"), ("hemiazigo-acessoria", 1792571968901, "veia hemiázigo acessória")], "A-aula", 36,
     ["L36", "L33"], "lâmina 36: o sistema ázigo", AZI),
 KH("v-toracica-interna", 1792571968876, "A-aula", AZI, "veia torácica interna", 32, "lâmina 32: drena para a veia braquiocefálica", ["L32"]),
 au("au-superficial-tronco", "No <b>tronco</b>, o retorno venoso superficial drena para as veias {{c1::axilares}}, em cima, e para as veias {{c1::femorais}}, embaixo.",
    "R-detalhe", AZI, "retorno venoso superficial do tronco", 37, "roteiro teórico e gabarito dos exercícios (lâmina 37)", extra="These superficial veins also become a collateral route when a vena cava is obstructed.", itens=["RT2"],
    lacuna=SEM + "nenhum card dá o retorno superficial do tronco"),
 # ---------- H. Membro superior, cabeça e cavas (40–46)
 au("au-ms-veias", ORG("<b>Veias do membro superior</b>, superficiais:<br><br>- do lado <u>lateral</u>: {{c1::cefálica}}<br>- do lado <u>medial</u>: {{c1::basílica}}<br>- liga as duas na frente do <u>cotovelo</u>: {{c1::mediana}} do cotovelo"),
    "A-aula", VMS, "veias superficiais do membro superior", 42, "lâminas 40 e 42 e gabarito dos exercícios; a lâmina 40 põe a basílica entre as profundas, e o card segue o gabarito e o atlas",
    extra="Deep veins: radial, ulnar, brachial and axillary." + FIG("veias-ms"), itens=["L40", "L42"], lacuna=SEM + "nenhum card dá as veias superficiais do membro superior"),
 *_m([("cefalica", 1792571968934, "veia cefálica"), ("basilica", 1792571968932, "veia basílica"), ("v-axilar", 1792571968931, "veia axilar"), ("v-braquiais", 1792571968933, "veias braquiais"),
      ("v-subclavia", 1792591018450, "veia subclávia")], "A-aula", 42, ["L42", "L40"], "lâmina 42: veias do membro superior", VMS),
 *_m([("jugular-interna", 1792591018451, "veia jugular interna"), ("jugular-externa", 1792591018453, "veia jugular externa")], "A-aula", 44, ["L44", "L5"], "lâmina 44: veias da cabeça e do pescoço", VMS),
 au("au-braquiocefalica", "<b>Veia braquiocefálica</b>: forma-se pela união da veia jugular {{c1::interna}} com a veia {{c1::subclávia}}.",
    "V-pilar", VMS, "formação da veia braquiocefálica", 45, "lâmina 45 e roteiro teórico", extra="There is one on each side, unlike the brachiocephalic trunk.<br>The external jugular vein drains into the subclavian vein, and the vertebral vein into the brachiocephalic vein." + IMG("khref-65b81abded834b54b54c-back.jpg"), itens=["L45"],
    lacuna="o AnKing cita a obstrução da braquiocefálica; falta a formação"),
 *_m([("braquiocefalica-direita", 1792571968972, "veia braquiocefálica direita"), ("braquiocefalica-esquerda", 1792571968880, "veia braquiocefálica esquerda"),
      ("veia-cava-superior", 1792571968958, "veia cava superior")], "A-aula", 45, ["L45", "RT1", "L32"], "lâmina 45", VMS),
 # ---------- estruturas citadas nas lâminas e no material complementar, achadas pelo gate nebli.estruturas (F-20261116-CLAUDE-03)
 KH("aorta", 1792500994223, "A-aula", CIR, "aorta", 6, "lâminas da aula", ["L6"]),
 KH("aorta-descendente", 1792602484736, "A-aula", CIR, "aorta descendente", 6, "lâminas da aula", ["L6"]),
 KH("arco-palmar-superficial", 1792501027647, "R-detalhe", ARC, "arco palmar superficial", 11, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L11"]),
 KH("arteria-alveolar-inferior", 1792601429109, "R-detalhe", ARC, "artéria alveolar inferior", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arteria-auricular-posterior", 1792591018446, "R-detalhe", ARC, "artéria auricular posterior", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arteria-bucal", 1792591018648, "R-detalhe", ARC, "artéria bucal", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arteria-carotida-comum", 1792591018431, "A-aula", ARC, "artéria carótida comum", 10, "lâminas da aula", ["L10"]),
 KH("arteria-cervical-ascendente", 1792571968742, "R-detalhe", ARC, "artéria cervical ascendente", 11, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L11"]),
 KH("arteria-cervical-profunda", 1792591018443, "R-detalhe", ARC, "artéria cervical profunda", 11, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L11"]),
 KH("arteria-cervical-transversa", 1792571968803, "R-detalhe", ARC, "artéria cervical transversa", 11, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L11"]),
 KH("arteria-facial", 1792591018435, "R-detalhe", ARC, "artéria facial", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arteria-facial-transversa", 1792591018438, "R-detalhe", ARC, "artéria facial transversa", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arteria-faringea-ascendente", 1792601429101, "R-detalhe", ARC, "artéria faríngea ascendente", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arteria-fibular", 1792571968620, "R-detalhe", DES, "artéria fibular", 18, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L18"]),
 KH("arteria-labial-inferior", 1792591018643, "R-detalhe", ARC, "artéria labial inferior", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arteria-labial-superior", 1792591018642, "R-detalhe", ARC, "artéria labial superior", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arteria-lingual", 1792601429103, "R-detalhe", ARC, "artéria lingual", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arteria-maxilar", 1792591018439, "R-detalhe", ARC, "artéria maxilar", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arteria-occipital", 1792571968804, "R-detalhe", ARC, "artéria occipital", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arteria-sacral-mediana", 1792571968748, "R-detalhe", DES, "artéria sacral mediana", 17, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L17"]),
 KH("arteria-subclavia", 1792540111694, "A-aula", ARC, "artéria subclávia", 11, "lâminas da aula", ["L11"]),
 KH("arteria-supraescapular", 1792540111714, "R-detalhe", ARC, "artéria supraescapular", 11, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L11"]),
 KH("arteria-supraorbital", 1792591018449, "R-detalhe", ARC, "artéria supraorbital", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arteria-temporal-superficial", 1792591018436, "R-detalhe", ARC, "artéria temporal superficial", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arteria-zigomatico-orbital", 1792591018437, "R-detalhe", ARC, "artéria zigomático-orbital", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("arterias-lombares", 1792571968745, "R-detalhe", DES, "artérias lombares", 17, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L17"]),
 KH("circulacao-fetal", 1792601428952, "A-aula", CIR, "circulação fetal", 3, "lâminas da aula", ["L3"]),
 KH("circulacao-pulmonar", 1792517965098, "A-aula", CIR, "circulação pulmonar", 3, "lâminas da aula", ["L3"]),
 KH("circulacao-sistemica", 1792517965097, "A-aula", CIR, "circulação sistêmica", 3, "lâminas da aula", ["L3"]),
 KH("fossa-poplitea", 1792517964921, "A-aula", VMI, "fossa poplítea", 24, "lâminas da aula", ["L24"]),
 KH("linfonodos-inguinais-profundos", 1792591018356, "A-aula", FEM, "linfonodos inguinais profundos", 20, "lâminas da aula", ["L20"]),
 KH("ramo-frontal-da-arteria-temporal-superficial", 1792591018639, "R-detalhe", ARC, "ramo frontal da artéria temporal superficial", 10, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L10"]),
 KH("seio-reto", 1792603706953, "R-detalhe", VMS, "seio reto", 44, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L44"]),
 KH("seio-sagital-superior", 1792602484562, "R-detalhe", VMS, "seio sagital superior", 44, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L44"]),
 KH("tronco-tireocervical", 1792540111696, "R-detalhe", ARC, "tronco tireocervical", 11, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L11"]),
 KH("valva-aortica", 1792571969140, "A-aula", CIR, "valva aórtica", 3, "lâminas da aula", ["L3"]),
 KH("valva-pulmonar", 1792571969133, "A-aula", CIR, "valva pulmonar", 3, "lâminas da aula", ["L3"]),
 KH("valva-tricuspide", 1792571969132, "A-aula", CIR, "valva tricúspide", 3, "lâminas da aula", ["L3"]),
 KH("veia-pulmonar-inferior-direita", 1792571969042, "R-detalhe", CIR, "veia pulmonar inferior direita", 3, "rótulo das figuras do material complementar e das lâminas (gate de estruturas, F-20261116-CLAUDE-03)", ["L3"]),
 KH("atrio-direito", 1792571969095, "A-aula", CIR, "átrio direito", 3, "lâminas da aula", ["L3"]),
 KH("atrio-esquerdo", 1792571969113, "A-aula", CIR, "átrio esquerdo", 3, "lâminas da aula", ["L3"]),
 # ---------- vasos principais pedidos por Davi (F-20261116-CLAUDE-05)
 KH("arco-palmar-profundo", 1792501025498, "A-aula", ARC, "arco palmar profundo", 11, "vaso principal do segmento, mostrado na figura da lâmina 11 (F-20261116-CLAUDE-05)", ["L11"]),
 KH("femoral-profunda", 1792540111917, "A-aula", FEM, "artéria femoral profunda", 20, "vaso principal do segmento, mostrado na figura da lâmina 20 (F-20261116-CLAUDE-05)", ["L20"]),
 KH("v-cubital-mediana", 1792540111523, "A-aula", VMS, "veia cubital mediana (intermédia do cotovelo)", 42, "vaso principal do segmento, mostrado na figura da lâmina 42 (F-20261116-CLAUDE-05)", ["L42"]),
 KH("vv-tibiais-posteriores", 1792540111934, "A-aula", VMI, "veias tibiais posteriores", 22, "vaso principal do segmento, mostrado na figura da lâmina 22 (F-20261116-CLAUDE-05)", ["L22"]),
 KH("v-femoral-profunda", 1792540111931, "A-aula", VMI, "veia femoral profunda", 22, "vaso principal do segmento, mostrado na figura da lâmina 22 (F-20261116-CLAUDE-05)", ["L22"]),
 au("au-profundas-mi", ORG("Veias <b>profundas</b> do <b>membro inferior</b>, de baixo para cima:<br><br>- na <u>perna</u>: {{c1::tibiais}} e fibulares<br>- atrás do <u>joelho</u>: {{c1::poplítea}}<br>- na <u>coxa</u>: {{c1::femoral}}"),
    "A-aula", VMI, "veias profundas do membro inferior em sequência", 22, "gabarito dos exercícios e lâmina 22 (falta apontada pelo revisor)",
    extra="Each deep vein accompanies the artery of the same name.<br>Above the inguinal ligament the femoral vein continues as the external iliac vein." + FIG("veias-mi"), itens=["EX1", "L22"],
    lacuna=SEM + "nenhum card dá a sequência das veias profundas do membro inferior"),
 au("au-cavas-territorio", "<b>Veia cava inferior</b>: recebe todo o sangue da cavidade {{c1::abdominopélvica}} e dos membros inferiores, e a superior recebe o do tórax, da cabeça, do pescoço e dos membros superiores.",
    "A-aula", ABD, "território de cada veia cava", 28, "roteiro teórico: pergunta direta (falta apontada pelo revisor)",
    extra="Two large trunks collect the whole systemic venous return: one from below the diaphragm and one from above." + IMG("khref-a3042ff5bb8c94b58d53-back.jpg"), itens=["RT1"],
    lacuna=SEM + "nenhum card dá o território de cada veia cava"),
 sh(_A5["au-coronarias"], "verde", CIR, "coronárias e seio coronário", 46, "lâminas 7 e 46: o seio coronário se abre no átrio direito; o card é da aula 05 e entra aqui por associação (proposta do revisor)", itens=["L46", "L7"]),
 sh(_A5["au-ducto-toracico"], "verde", VMS, "ducto torácico e ângulo venoso", 45, "q-0359: a questão dos ductos linfáticos foi classificada nesta aula; o card é da aula 05 e entra aqui por associação", itens=["Q0359"]),
]

_ASS = "alteração feita pela aula de origem da cópia NEBLI viva (outra corrida); esta corrida só associa a nota e não mexe no texto"
for _c in CARDS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS[_c["key"]] = {"Text": _ASS, "Extra": _ASS}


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
finalizar(CARDS, HERE, BUSCA)
for _c in CARDS:
    if _c["kind"] == "autoral" and not _c.get("busca"):
        _c["busca"] = BUSCA + _c["lacuna"]

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"au-femoral-iliaca": "ganho: aqui externa e interna são as veias ilíacas que continuam a veia femoral e formam a ilíaca comum; no outro card são as artérias e o território de cada uma", "au-profundas-mi": "ganho: aqui poplítea e femoral são etapas da sequência das veias profundas; nos outros cards são o destino de cada safena e os nomes da artéria", "au-safenas": "ganho: femoral e poplítea aqui são as veias onde cada safena desemboca; no card das artérias são os nomes sucessivos da artéria do membro inferior"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "khref-dbe7f1aae0914e6d-back.jpg": "figura do Kenhub (nota de referência, marca preservada): artéria braquial no braço, com a axilar acima e a divisão no cotovelo",
 "nebli-uc02-an06-aorta-abdominal.png": "lâmina 17: aorta abdominal em vista anterior, com o tronco celíaco, as mesentéricas superior e inferior, as renais e as ilíacas comuns rotulados",
 "khref-3853c220f0d2fcc24626-back.jpg": "figura do Kenhub (nota de referência, marca preservada): veia ilíaca comum no corpo inteiro, com o eixo venoso do membro inferior",
 "khref-a0d3a07025dd63c5833b-back.jpg": "figura do Kenhub (nota de referência, marca preservada): veia cava superior em destaque",
 "nebli-uc02-an06-sistemas-veias.png": "recorte da figura da lâmina 18 da aula 05: veia profunda (rótulo acrescentado), veia superficial, veia perfurante e fáscia, sem o rótulo clínico",
 "nebli-uc02-an06-superficial-tronco.png": "lâmina 37: veias superficiais do tronco, com a toracoepigástrica entre a axilar e a femoral",
 "khref-a3042ff5bb8c94b58d53-back.jpg": "figura do Kenhub (nota de referência, marca preservada): veia cava inferior em destaque",
 "nebli-uc02-an06-veias-mi.png": "lâmina 22: principais veias do membro inferior em vista anterior e posterior, com os nomes",
 "khref-a6c3092bd5cd1561a35b-back.jpg": "figura do Kenhub (nota de referência, marca preservada): artéria coronária direita no sulco coronário",
 "khref-361e8082503cf3ed0323-back.jpg": "figura do Kenhub (nota de referência, marca preservada): valva mitral entre o átrio e o ventrículo esquerdos",
 "khref-24acfb83ca071661fd0f-back.jpg": "figura do Kenhub (nota de referência, marca preservada): hiato aórtico do diafragma",
 "khref-d6c6669c60d6033a0dcd-back.jpg": "figura do Kenhub (nota de referência, marca preservada): tronco braquiocefálico saindo do arco da aorta",
 "khref-00f35e9dfc0f4b36057e-back.jpg": "figura do Kenhub (nota de referência, marca preservada): artéria basilar na base do encéfalo, com o círculo arterial",
 "khref-449a14b055deef4482b3-back.jpg": "figura do Kenhub (nota de referência, marca preservada): artéria torácica interna ao lado do esterno",
 "khref-c1e526a56a0057c3f18b-back.jpg": "figura do Kenhub (nota de referência, marca preservada): artéria renal saindo da aorta",
 "khref-e705a217380c019a03fe-back.jpg": "figura do Kenhub (nota de referência, marca preservada): artéria ilíaca externa direita, ao lado da interna",
 "khref-4831abf03b0090ed400e-back.jpg": "figura do Kenhub (nota de referência, marca preservada): artéria femoral na coxa",
 "khref-3853c220f0d2fcc24626-back.jpg": "figura do Kenhub (nota de referência, marca preservada): veia ilíaca externa na pelve",
 "khref-312443cbccef9bd1184b-back.jpg": "figura do Kenhub (nota de referência, marca preservada): veia porta hepática chegando ao fígado",
 "khref-12a48860b7a62041954c-back.jpg": "figura do Kenhub (nota de referência, marca preservada): veia hemiázigo do lado esquerdo da coluna",
 "khref-65b81abded834b54b54c-back.jpg": "figura do Kenhub (nota de referência, marca preservada): veia braquiocefálica esquerda",
 "nebli-uc02-an06-veias-abdominais.png": "lâmina 28: veia cava inferior com as tributárias rotuladas e a seta da veia porta às hepáticas",
 "nebli-uc02-an06-veias-ms.png": "lâmina 42: veias superficiais e profundas do membro superior em vista anterior",
 "nebli-uc02-an06-trajeto.png": "lâmina 3: coração em corte com o trajeto numerado da circulação venosa e da arterial",
 "nebli-uc02-an06-arco.png": "lâmina 8: arco da aorta com os três ramos e o território de cada um",
 "nebli-uc02-an06-toracicos.png": "lâmina 14: aorta torácica com os ramos viscerais e parietais rotulados",
 "nebli-uc02-an06-trigono.png": "lâmina 20: trígono femoral com os limites e o conteúdo",
 "nebli-uc02-an06-safenas.png": "lâmina 24: safena magna no hiato safeno e safena parva na fossa poplítea",
 "nebli-uc02-an06-porta.png": "lâmina 30: veia porta formada pela esplênica e pelas mesentéricas",
 "nebli-uc02-an06-azigo.png": "lâmina 36: sistema ázigo no tórax, com a ázigo, a hemiázigo e a hemiázigo acessória",
}
REVISAO = {}
ESCOPO = {"objetivo": "O mapa dos grandes vasos: o trajeto do sangue, os ramos do arco e da aorta descendente, o trígono femoral, as veias superficiais e profundas dos membros, o sistema porta, o sistema ázigo e a formação das veias cavas.",
          "centrais": [("trajeto do sangue", "au-trajeto-direito", "au-trajeto-esquerdo"),
                       ("ramos do arco da aorta", "au-arco", "au-tronco-braquiocefalico"),
                       ("ilíacas e trígono femoral", "au-iliacas", "au-trigono-limites"),
                       ("veias do membro inferior", "au-drenagem-mi", "au-safenas"),
                       ("cavas, porta e ázigo", "au-cavas", "au-porta-funcao", "au-porta-formacao", "au-azigo", "au-braquiocefalica")],
          "exemplos": ["obstrução das veias cavas como situação em que o sistema ázigo vira a via de retorno"],
          "outras_aulas": ["coração, pericárdio e sistema linfático: Anatomia 05", "ramos de cada artéria e veias de cada órgão: UCs de sistemas", "polígono de Willis em detalhe: UC07"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
