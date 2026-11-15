# Especificação — Cavidade abdominal e peritônio (UC08 P2, Anatomia; Profa. Patrícia Castelucci; 27 páginas, 2 lâminas cada).
# Pedido de Davi 14/11: "roda a de anato do peritonio da uc08 / foco em ser completo / kenhub + anking / pode puxar io do slide também
# / usa o material extra bem também para identificar prioridades" — o roteiro da prática e as perguntas orientadoras mandam na prioridade.
# Ordem = páginas do slide. Kenhub (estrutura com seta, nome da aula) + AnKing; IO do próprio slide onde a peça da professora é o alvo.
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, acervo, ORG, finalizar

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {
 "ak1486605777827": {"Extra": "crédito do Physeo (frase e dois links de compra) retirado do fim do Extra; as duas figuras ficam"},
 "ak1486605766963": {"Extra": "crédito do Physeo retirado do fim do Extra (regra de crédito fora do card); a figura e a linha 'gastro-omental arteries' ficam"},
 "ak1486605727740": {"Extra": "crédito do Physeo retirado do fim do Extra; os sinônimos (forame de Winslow, epiploico) e as figuras ficam"},
 "ak1520900366581": {"Extra": "crédito do Physeo retirado do fim do Extra; o exemplo (apêndice, vesícula) e a figura ficam"},
 "ak1486605111359": {"Extra": "crédito de imagem retirado do fim do Extra (regra de crédito fora do card); o texto explicativo e a figura ficam", "Text": "lacunas do mnemônico encurtadas para o nome do órgão, com o detalhe fora do cloze (lacuna de 1 a 3 palavras) e sem negrito dentro da lacuna; a lista continua completa e as dicas de letra, preservadas"},
 "sh-1791023357394": {"Text": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o Extra ajustado àquela aula (bt03: a nota foi reescrita para cobrar o mesotélio)", "Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o Extra ajustado àquela aula"},
 "sh-1790979862883": {"Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o Extra ajustado àquela aula (bt03)"},
 "sh-1790979863009": {"Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o Extra ajustado àquela aula (bt03)"},
 "sh-1792659589153": {"Text": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o Extra ajustado àquela aula (BC10: as duas lacunas ficaram no mesmo índice)", "Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o Extra ajustado àquela aula (BC10)"},
 "sh-1792659588801": {"Text": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o Extra ajustado àquela aula (BC10: as duas lacunas ficaram no mesmo índice)", "Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o Extra ajustado àquela aula (BC10)"},
 "sh-1792659604301": {"Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o Extra ajustado àquela aula (an11)"},
 "sh-1792659597350": {"Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o Extra ajustado àquela aula (an11)"},
 "sh-1792659597673": {"Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o Extra ajustado àquela aula (an11)"},
 "sh-1792659597103": {"Extra": "alteração herdada da corrida que instalou a cópia viva (não refeita aqui): o conteúdo é o que já está no Anki de Davi, com crédito de imagem retirado e o Extra ajustado àquela aula (BC10)"},
 "ak1474511963068": {"Text": "negrito retirado de dentro das duas lacunas (negrito é de contexto, fora do cloze); o texto e os níveis C3-C5 não mudam"},
 "ak1486605727740": {"Text": "negrito e sublinhado retirados de dentro das lacunas; o conteúdo e os dois índices do AnKing ficam", "Extra": "crédito de imagem retirado do fim do Extra; os sinônimos (forame de Winslow, epiploico) e as figuras ficam"},
}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc08-an13-20261114a"
SHORT = "an13"
LESSON = "2026-uc08-anatomia-13-cavidade-abdominal-peritonio"
DECK = "NEBLI::UC08::P2::Anatomia::Cavidade abdominal e peritônio"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 14/11/2026"
MEDIA = {"nebli-uc08-an13-cadaver-pregas.png": "img/nebli-uc08-an13-cadaver-pregas.png", "nebli-uc08-an13-cadaver-mesenterio.png": "img/nebli-uc08-an13-cadaver-mesenterio.png", "nebli-uc08-an13-cadaver-mesocolo.png": "img/nebli-uc08-an13-cadaver-mesocolo.png", "nebli-uc08-an13-cadaver-omento-maior.png": "img/nebli-uc08-an13-cadaver-omento-maior.png", "nebli-uc08-an13-cadaver-anel-inguinal.png": "img/nebli-uc08-an13-cadaver-anel-inguinal.png", "nebli-uc08-an13-lam02-top.png": "img/nebli-uc08-an13-lam02-top.png", "nebli-uc08-an13-lam04-top.png": "img/nebli-uc08-an13-lam04-top.png", "nebli-uc08-an13-lam05-top.png": "img/nebli-uc08-an13-lam05-top.png", "nebli-uc08-an13-lam06-top.png": "img/nebli-uc08-an13-lam06-top.png", "nebli-uc08-an13-lam11-top.png": "img/nebli-uc08-an13-lam11-top.png", "nebli-uc08-an13-lam14-top.png": "img/nebli-uc08-an13-lam14-top.png", "nebli-uc08-an13-lam15-top.png": "img/nebli-uc08-an13-lam15-top.png", "nebli-uc08-an13-lam16-top.png": "img/nebli-uc08-an13-lam16-top.png", "nebli-uc08-an13-lam18-bottom.png": "img/nebli-uc08-an13-lam18-bottom.png", "nebli-uc08-an13-lam19-top.png": "img/nebli-uc08-an13-lam19-top.png", "nebli-uc08-an13-lam21-top.png": "img/nebli-uc08-an13-lam21-top.png", "nebli-uc08-an13-lam25-top.png": "img/nebli-uc08-an13-lam25-top.png", "nebli-uc08-an13-lam08-bottom.png": "img/nebli-uc08-an13-lam08-bottom.png", "nebli-uc08-an13-lam10-bottom.png": "img/nebli-uc08-an13-lam10-bottom.png"}
BUSCA = ("Três caminhos (14/11): Kenhub da Referência Externa por estrutura do roteiro; palavra-chave em AnKing "
         "(peritoneum, omentum, mesocolon, umbilical fold, paracolic, Douglas, retroperitoneal); e cópias NEBLI vivas "
         "das aulas an01, an02, an07, an11 e bt03 (associadas em vez de repetidas). ")
L, A_ = LESSON, None
K = lambda nid, cod, bloco, alvo, slide, motivo, **kw: acervo(nid, cod, bloco, alvo, slide, motivo, lesson=L, run_id=RUN_ID, **kw)
CAR, MES, OME, BOL, DRE, REC, PRE, FUN = ("A-caracteristicas", "B-mesos-e-andares", "C-omentos-e-ligamentos", "D-bolsa-omental",
                                           "E-drenagem", "F-recessos", "G-pregas-e-fossas", "H-funcoes")


def io(key, nome, lines, cor, bloco, pagina, half, motivo, itens, title_size=12.5):
    motivo = {"verde": "V-pilar", "azul": "A-aula", "rosa": "R-detalhe"}[cor] + ": " + motivo
    return dict(key=key, kind="slideio", page=pagina, half=half, lines=list(lines), name=nome, remarks="",
                aponta="estrutura", flags={1: {"verde": 3, "azul": 4, "rosa": 5}[cor]}, bloco=bloco, alvo=nome, evid=f"Slide {pagina}", motivo=motivo,
                title_size=title_size, itens=list(itens))


EXCLUIDOS = [
 (1792571969326, "ligamento umbilical mediano (Kenhub): a aula identifica a prega, não o ligamento sob ela; o conteúdo da prega entra pelo cloze 1792571969386"),
 (1792601428895, "ligamento umbilical medial (Kenhub): mesma razão; a relação com a artéria umbilical obliterada entra pelo cloze 1792571969385"),
 (1792571969338, "prega umbilical lateral (Kenhub): a identificação das três pregas é feita na peça da professora (io-prega-*), uma identificação por estrutura"),
 (1792517964960, "segunda nota Kenhub de 'Cavidade peritoneal': duplica 1792571969318, que tem a figura do saco maior"),
 (1463946079893, "AnKing 'median umbilical ligament = urachus': diz o mesmo que o cloze Kenhub em português já puxado"),
 (1463945675644, "AnKing 'medial umbilical ligaments = obliterated umbilical arteries': duplica o cloze Kenhub em português"),
 (1474735479535, "AnKing 'kidneys lie in the retroperitoneal cavity': coberto pelo SAID PUCKER, que traz a lista inteira"),
 (1486591357720, "peritonite bacteriana espontânea: clínica de cirrose, a aula só ensina a peritonite por contaminação/perfuração"),
 (1486522681611, "ascite na hipertensão portal: clínica de outra aula (já vive na UC03)"),
 (1508802208485, "carcinomatose peritoneal no câncer de ovário: clínica, fora do conteúdo da aula"),
 (1518241882006, "cavidade peritoneal como sítio mais semeado por tumor: oncologia, fora da aula"),
 (1536157834210, "FAST não enxerga líquido retroperitoneal: conduta de trauma (Step 2)"),
 (1520726405247, "'bladder is mostly extraperitoneal': a aula não trata da bexiga subperitoneal"),
 (1486781963213, "borda medial do trígono inguinal: parede abdominal e hérnia, fora desta aula (revisor único, 14/11)"),
 (1486781970730, "borda inferior do trígono inguinal: parede abdominal e hérnia, fora desta aula (revisor único, 14/11)"),
 (1551024025440, "dor somática × visceral do AnKing: fonte marcada Only_Step_2, que não entra (MEMORY §4)"),
 (1486781925444, "hérnia inguinal direta: doença, fora da aula (as bordas do trígono entram por serem a fossa inguinal medial da peça)"),
]
FORA_DO_RECORTE = ["Hérnias da parede abdominal e canal inguinal: aula de parede abdominal",
                   "Ligamentos e segmentos do fígado: aula an11 (associados aqui)",
                   "Vasos que correm nos mesentérios: aula an07 (associados aqui)",
                   "Embriologia da rotação intestinal e do mesogástrio: aula BC10",
                   "Peritonite, ascite e paracentese como doença: UC03/clínica"]

CARDS = [
 # ---------- A. Características do peritônio (lâminas 2-5) ----------
 kh("kh-peritonio-parietal", 1792571969298, "V-pilar", CAR, "peritônio parietal", 2, "roteiro 6 e pergunta 1: a lâmina que reveste a parede", itens=["L2", "L4", "PO1"]),
 kh("kh-peritonio-visceral", 1792571969310, "V-pilar", CAR, "peritônio visceral", 2, "pergunta 1: a lâmina que reveste as vísceras", itens=["L2", "PO1"]),
 kh("kh-mesotelio", 1792603707055, "R-detalhe", CAR, "mesotélio do peritônio visceral", 2, "lâmina 2: epitélio simples pavimentoso que forma a serosa", itens=["L2"]),
 kh("kh-intraperitoneal", 1792571969311, "A-aula", CAR, "órgão intraperitoneal", 4, "lâmina 4: órgão quase todo coberto pelo visceral", itens=["L4", "PO10"]),
 kh("kh-retroperitoneal", 1792571969313, "A-aula", CAR, "órgão retroperitoneal", 5, "lâmina 5 e pergunta 10: órgão externo ao peritônio parietal", itens=["L5", "PO10"]),
 au("au-serosa", "<b>Peritônio</b>: membrana {{c1::serosa}} <u>contínua e transparente</u>, de epitélio pavimentoso simples, que reveste a cavidade abdominal, a pelve e as vísceras e produz o líquido peritoneal",
    "V-pilar", CAR, "definição", 2, "pergunta 1 começa por definir peritônio; nenhum card do acervo dá a definição com as duas metades",
    extra="Its epithelium is the mesothelium<br>One continuous sheet: the parietal layer lines the wall, the visceral layer covers the viscera<br><br><img src=\"nebli-uc08-an13-lam02-top.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L2", "PO1", "PO10"],
    lacuna="busquei peritoneum/serosa/mesothelium no AnKing e no Kenhub: o mesotélio aparece como estrutura isolada, nenhum card define o peritônio e o líquido juntos"),
 au("au-parietal-dor", "<b>Peritônio parietal</b>: dói de modo <u>bem localizado</u> porque recebe a mesma inervação {{c1::somática}} da parede que reveste",
    "V-pilar", CAR, "sensibilidade do parietal", 3, "pergunta 1 pede caracterizar as duas lâminas; o que as separa é a inervação",
    extra="The visceral layer has no somatic supply, so its pain is dull and poorly localized", itens=["L3", "PO1", "MO1"],
    lacuna="busquei parietal peritoneum/visceral pain no AnKing: só há o card de dor somática × visceral, que não diz de onde vem a inervação do parietal"),
 au("au-visceral-estimulo", "<b>Peritônio visceral</b>: insensível a toque, calor e frio, responde a {{c1::distensão}} e a {{c2::irritação química}}",
    "V-pilar", CAR, "sensibilidade do visceral", 3, "lâmina 3 insiste nisso e a pergunta 1 cobra",
    extra="Visceral pain is poorly localized, referred to the midline dermatomes", itens=["L3", "PO1"],
    lacuna="busquei visceral peritoneum/stretch/chemical irritation: o AnKing só trata da dor referida, não do estímulo que o visceral reconhece"),
 au("au-dor-referida", ORG("<b>Dor visceral referida</b>, pela origem embrionária do órgão:<br><br>- intestino anterior: {{c1::epigástrio}}<br>- intestino médio: {{c1::região umbilical}}<br>- intestino posterior: {{c2::região púbica}}"),
    "A-aula", CAR, "dor referida por segmento", 3, "Moore cap. 5 explica por que a dor visceral é mal localizada; classificação do livro da aula",
    extra="Visceral pain follows the embryonic origin of the organ and is felt on the midline", itens=["MO2"],
    lacuna="busquei referred pain foregut/midgut/hindgut: o AnKing traz só o exemplo da apendicite, sem o quadro dos três segmentos"),
 K(1474511963068, "A-aula", CAR, "dor referida ao ombro", 3, "a irritação da parte central do diafragma é referida em C3-C5, como diz o Moore na seção do parietal", itens=["MO1"],
   fields_override={"Text": '<div>Pain from <b>diaphragm irritation</b> can be referred to the {{c1::shoulder}} (C5) or {{c2::trapezius ridge}} (C3 and C4)</div>'}),
 K(1486605111359, "V-prova", CAR, "órgãos retroperitoneais", 5, "pergunta 10 pede os órgãos do espaço retroperitoneal; o mnemônico traz a lista inteira", itens=["L5", "PO10"],
   fields_override={"Text": 'The {{c1::retroperitoneal structures}} may be remembered with the mnemonic "<b>SAID</b> <b>PUCKER</b>": <div><div class="mnemonics"><br><div>{{c1::Suprarenal glands::S}}</div><div>{{c1::Aorta::A}} </div><div><div>{{c1::IVC::I}} (inferior vena cava)</div></div><div>{{c1::Duodenum::D}} (2nd through 4th part) </div><br><div>{{c1::Pancreas::P}} (except tail) </div><div>{{c1::Ureters::U}} </div><div>{{c1::Colon::C}} (ascending and descending) </div><div>{{c1::Kidneys::K}}</div><div>{{c1::Esophagus::E}} (thoracic portion) </div><div>{{c1::Rectum::R}} (partially) </div></div></div>'}),
 sh(1790979862883, "azul", CAR, "serosa do órgão intraperitoneal", 4, "cópia viva (Biologia Tecidual): a camada externa é serosa quando o órgão é intraperitoneal", itens=["L4"]),
 sh(1790979863009, "azul", CAR, "adventícia do retroperitoneal", 5, "cópia viva (Biologia Tecidual): a camada externa é adventícia quando o órgão é retroperitoneal", itens=["L5"]),
 sh(1791023357394, "rosa", CAR, "mesotélio da serosa", 2, "cópia viva (Biologia Tecidual): a serosa é recoberta por epitélio pavimentoso simples", itens=["L2"]),
 sh(1790974689756, "azul", CAR, "secundariamente retroperitoneais", 5, "suspenso na an02 por não ser daquela aula; é desta: colo ascendente e descendente tornaram-se retroperitoneais", itens=["L5", "MO3"], reavaliar=True),
 au("au-peritonite", "A <b>peritonite</b> aguda instala-se quando gás, material fecal e bactérias entram na cavidade peritoneal por {{c1::perfuração}} traumática ou por contaminação durante uma laparotomia",
    "A-aula", CAR, "peritonite", 5, "a lâmina 5 é 'Aplicação Clínica' da aula e o caso clínico da pergunta 10 parte dela",
    extra="The pain is well localized because it is the parietal peritoneum that is inflamed<br><br><img src=\"nebli-uc08-an13-lam05-top.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L5"],
    lacuna="busquei peritonitis no AnKing: os cards são de peritonite bacteriana espontânea e de conduta, clínica que a aula não dá"),
 # ---------- B. Mesentério, mesos e andares (lâminas 6-9) ----------
 kh("kh-mesenterio", 1792571969320, "V-pilar", MES, "mesentério", 6, "roteiro 7 e pergunta 10: estrutura a identificar", itens=["L6", "RO7", "PO10"]),
 kh("kh-raiz-mesenterio", 1792591018079, "A-aula", MES, "raiz do mesentério", 17, "lâmina 17: é a raiz que divide o compartimento infracólico", itens=["L17"]),
 kh("kh-mesocolo-transverso", 1792571969308, "V-pilar", MES, "mesocolo transverso", 8, "roteiro 7: estrutura a identificar; divide os andares", itens=["L8", "RO7"]),
 kh("kh-mesocolo-sigmoide", 1792571969337, "A-aula", MES, "mesocolo sigmoide", 7, "roteiro 7: estrutura a identificar", itens=["L7", "RO7"]),
 kh("kh-mesoapendice", 1792591018210, "A-aula", MES, "mesoapêndice", 7, "roteiro 7 e pergunta 10: estrutura a identificar", itens=["L7", "RO7", "PO10"]),
 au("au-mesenterio-def", "Como toda prega que fixa uma víscera à parede posterior, o <b>mesentério</b> é feito de {{c1::lâmina dupla}} de peritônio, com <u>vasos, nervos, linfonodos e gordura</u> no centro",
    "V-pilar", MES, "definição de mesentério", 6, "pergunta 2 e pergunta 10 pedem a definição; a lâmina 6 dá o conteúdo do centro",
    extra="It is the neurovascular route between the body wall and the organ<br>Strictly, the mesentery is the small-bowel fold; the others are named meso- plus the organ<br><br><img src=\"nebli-uc08-an13-cadaver-mesenterio.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L6", "PO2", "PO10"],
    lacuna="busquei mesentery/double layer/peritoneal fold: o AnKing só diz que o mesentério prende jejuno e íleo, sem o que corre dentro"),
 au("au-mesos", ORG("<b>Mesos</b>, lâminas duplas que prendem a víscera à parede posterior:<br><br>- suspende as alças do delgado: {{c1::mesentério}}<br>- divide a cavidade em dois andares: {{c1::mesocolo transverso}}<br>- prende a alça em S que desce à pelve: {{c2::mesocolo sigmoide}}<br>- prende o divertículo vermiforme do ceco: {{c2::mesoapêndice}}"),
    "V-pilar", MES, "os quatro mesos", 6, "lista da lâmina 6, repetida no roteiro 7 e na pergunta 10",
    extra="All are double peritoneal folds carrying the vessels of the organ<br><br><img src=\"nebli-uc08-an13-lam08-bottom.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L6", "L7", "PO2"],
    lacuna="busquei mesocolon/mesoappendix no AnKing e no Kenhub: há identificação de cada um, nenhum card reúne os quatro"),
 au("au-andares", ORG("<b>Andares da cavidade abdominal</b>, separados pelo mesocolo transverso:<br><br>- estômago, fígado e baço: {{c1::supramesocólico}}<br>- delgado, colo ascendente e descendente: {{c1::inframesocólico}}"),
    "V-pilar", MES, "os dois andares", 8, "pergunta 9 cobra os andares e os órgãos de cada um; classificação da lâmina 8",
    extra="The transverse mesocolon is the divider; the two floors communicate through the paracolic gutters<br><br><img src=\"nebli-uc08-an13-cadaver-mesocolo.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L8", "PO9"],
    lacuna="busquei supracolic/infracolic compartment: nenhum card do AnKing ou do Kenhub divide a cavidade nos dois andares"),
 au("au-mesocolo-conteudo", "Entre as lâminas do <b>mesocolo transverso</b> correm as artérias e veias {{c1::cólicas médias}}",
    "A-aula", MES, "conteúdo do mesocolo transverso", 8, "a lâmina 8 destaca o conteúdo vascular do mesocolo",
    extra="The middle colic artery is a branch of the superior mesenteric artery", itens=["L8"],
    lacuna="busquei middle colic artery/transverse mesocolon: a cópia viva da an07 diz o território da artéria, não que ela corre no mesocolo"),
 sh(1790972070012, "azul", MES, "mesentério do delgado", 6, "cópia viva (an01): o mesentério prende jejuno e íleo à parede posterior", itens=["L6"]),
 sh(1790981522327, "rosa", MES, "território da cólica média", 8, "cópia viva (an07): a cólica média irriga o colo transverso que o mesocolo sustenta", itens=["L8"]),
 io("io-mesocolo-peca", "Mesocolo transverso", ["Mesocolo transverso"], "azul", MES, 9, "bottom",
    "lâmina 9: a peça da professora, que é a figura da prática", ["L9", "RO7"]),
 io("io-andar-supra", "Andar supramesocólico", ["Andar supramesocólico"], "azul", MES, 9, "bottom",
    "lâmina 9 e pergunta 9: reconhecer o andar acima do mesocolo na peça", ["L9", "PO9"]),
 io("io-andar-infra", "Andar inframesocólico", ["Andar Inframesocólico"], "azul", MES, 9, "bottom",
    "lâmina 9 e pergunta 9: reconhecer o andar abaixo do mesocolo na peça", ["L9", "PO9"]),
 # ---------- C. Omentos e ligamentos (lâminas 10-13) ----------
 kh("kh-omento-maior", 1792571969292, "V-pilar", OME, "omento maior", 10, "roteiro 7 e pergunta 3: estrutura a identificar", itens=["L10", "RO7", "PO3"]),
 kh("kh-gastroesplenico", 1792591018064, "A-aula", OME, "ligamento gastroesplênico", 10, "roteiro 9: estrutura a identificar", itens=["L10", "RO9", "PO3"]),
 au("au-omento-maior", "Como um avental, o <b>omento maior</b> desce da <u>curvatura maior</u> do estômago e, ao dobrar-se de volta, sobe até fixar-se à face anterior do {{c1::colo transverso}}",
    "V-pilar", OME, "trajeto do omento maior", 10, "pergunta 3 e lâmina 10: o percurso é o que define o omento maior",
    extra="Four layers, because it descends and folds back on itself<br><br><img src=\"nebli-uc08-an13-cadaver-omento-maior.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L10", "PO3", "PO10"],
    lacuna="busquei greater omentum no AnKing: o card vivo diz de que ligamentos ele é formado, não por onde ele desce e volta"),
 au("au-gastrocolico", "O ligamento <b>gastrocólico</b> chega ao colo transverso descendo da <u>curvatura maior</u> do estômago; o <b>mesocolo transverso</b> chega ao mesmo colo vindo da {{c1::parede posterior}} do abdome",
    "V-pilar", OME, "gastrocólico × mesocolo", 11, "a lâmina 11 existe só para separar os dois; é a confusão que a aula antecipa",
    extra="The gastrocolic ligament hangs in front; the transverse mesocolon is the divider between the two floors<br><br><img src=\"nebli-uc08-an13-lam11-top.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L11"],
    lacuna="busquei gastrocolic ligament/transverse mesocolon: o AnKing diz o que corre dentro do gastrocólico, nenhum card o distingue do mesocolo"),
 au("au-ligamentos-estomago", ORG("<b>Ligamentos do estômago</b>, todos presos à curvatura maior, e o que cada um alcança:<br><br>- alcança a face inferior do diafragma: {{c1::gastrofrênico}}<br>- alcança o hilo do baço: {{c1::gastroesplênico}}<br>- continua como avental sobre as alças do delgado: {{c2::gastrocólico}}"),
    "V-pilar", OME, "ligamentos do estômago", 10, "roteiro 9 e pergunta 3 cobram os três juntos; classificação da lâmina 10",
    extra="All three belong to the greater omentum and share a continuous attachment along the greater curvature<br><br><img src=\"nebli-uc08-an13-lam10-bottom.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L10", "PO3"],
    lacuna="busquei gastrophrenic/gastrosplenic/gastrocolic: o AnKing traz o conteúdo de cada um, nenhum card reúne os três pela inserção"),
 K(1486605766963, "A-aula", OME, "conteúdo do gastrocólico", 10, "o que passa dentro do ligamento gastrocólico", itens=["L10", "RO9"]),
 K(1486605777827, "A-aula", OME, "conteúdo do gastroesplênico", 10, "o que passa dentro do ligamento gastroesplênico", itens=["L10", "RO9"],
   fields_override={"Extra": '<img src="deea37ee076e159f96e016d0c783feec.png"><br><br><img src="46bcc798f958c7930469eb775aa1fcdc.png" width="828">'}),
 sh(1792659589153, "azul", OME, "omento maior = gastrocólico + gastroesplênico", 10, "cópia viva (BC10): de que ligamentos o omento maior é formado", itens=["L10", "PO3"]),
 sh(1792659588801, "azul", OME, "omento menor = hepatogástrico + hepatoduodenal", 12, "cópia viva (BC10): de que ligamentos o omento menor é formado", itens=["L12", "PO3", "RO8"]),
 sh(1792713397128, "verde", OME, "omento menor (identificação)", 12, "IO Kenhub já vivo na an11: uma identificação por estrutura", itens=["L12", "RO8"]),
 sh(1792713397629, "verde", OME, "ligamento hepatogástrico (identificação)", 12, "IO Kenhub já vivo na an11", itens=["L12", "RO8"]),
 sh(1792713398127, "verde", OME, "ligamento hepatoduodenal (identificação)", 12, "IO Kenhub já vivo na an11", itens=["L12", "RO8"]),
 sh(1792713397381, "azul", OME, "o que o omento menor une", 12, "suspenso na an11; é o conteúdo da pergunta 3 desta aula: curvatura menor e duodeno ao fígado", itens=["L12", "PO3"], reavaliar=True),
 sh(1792659604301, "azul", OME, "tríade portal no hepatoduodenal", 12, "cópia viva (an11): o que a margem livre do omento menor carrega", itens=["L12", "MO5"]),
 sh(1792713389602, "verde", OME, "ligamento falciforme (identificação)", 13, "IO Kenhub já vivo na an11", itens=["L13", "PO4"]),
 sh(1792659597350, "azul", OME, "falciforme liga o fígado à parede anterior", 13, "cópia viva (an11): o que o falciforme fixa", itens=["L13", "PO4"]),
 sh(1792713395706, "azul", OME, "coronário e área nua", 13, "cópia viva (an11): o coronário fixa o fígado ao diafragma e delimita a área nua", itens=["L13", "PO4", "MO4"]),
 sh(1792713396304, "azul", OME, "ligamentos triangulares", 13, "cópia viva (an11): as lâminas do coronário se unem nos triangulares", itens=["L13", "PO4"]),
 sh(1792713395453, "verde", OME, "área nua (identificação)", 13, "IO Kenhub já vivo na an11; o Moore define área nua nesta seção", itens=["L13", "MO4"]),
 sh(1792659597673, "azul", OME, "ligamento redondo na margem livre", 13, "suspenso na an11; o Moore o traz nesta seção: o falciforme encerra o ligamento redondo, resto da veia umbilical", itens=["L13", "MO8"], reavaliar=True),
 sh(1792659597103, "rosa", OME, "falciforme vem do mesentério ventral", 13, "cópia viva (BC10): de onde vem o ligamento falciforme", itens=["L13", "PO4"]),
 io("io-gastrofrenico", "Ligamento gastrofrênico", ["Ligamento gastrofrênico"], "azul", OME, 10, "bottom",
    "roteiro 9: identificar na peça da professora; o Kenhub não tem esta estrutura", ["L10", "RO9"]),
 io("io-gastroesplenico-peca", "Ligamento gastroesplênico", ["Ligamento gastroesplênico"], "azul", OME, 10, "bottom",
    "roteiro 9: a peça da aula mostra o ligamento entre estômago e baço", ["L10", "RO9"]),
 io("io-gastrocolico", "Ligamento gastrocólico", ["Ligamento gastrocólico"], "azul", OME, 10, "bottom",
    "roteiro 9: identificar na peça; o Kenhub não tem esta estrutura", ["L10", "L11", "RO9"]),
 # ---------- D. Bolsa omental, forame e cavidade (lâminas 14-16) ----------
 kh("kh-bolsa-omental", 1792571969319, "V-pilar", BOL, "bolsa omental", 14, "pergunta 7: a bolsa é o alvo da pergunta orientadora", itens=["L14", "PO7"]),
 kh("kh-forame-omental", 1792571969317, "V-pilar", BOL, "forame omental", 16, "pergunta 7 pede o forame e suas delimitações", itens=["L16", "PO7"]),
 kh("kh-recesso-superior", 1792571969324, "A-aula", BOL, "recesso superior da bolsa omental", 15, "lâmina 15: os dois recessos da bolsa", itens=["L15"]),
 kh("kh-recesso-inferior", 1792571969325, "A-aula", BOL, "recesso inferior da bolsa omental", 15, "lâmina 15: os dois recessos da bolsa", itens=["L15"]),
 kh("kh-cavidade-peritoneal", 1792571969318, "V-pilar", BOL, "cavidade peritoneal", 16, "pergunta 10 pede definir a cavidade peritoneal", itens=["L16", "PO10"]),
 au("au-bolsa-posicao", "A <b>bolsa omental</b> é a parte da cavidade peritoneal que fica {{c1::atrás do estômago}} e do omento menor",
    "V-pilar", BOL, "posição da bolsa", 14, "lâmina 14 e pergunta 7: onde a bolsa está é o que a define",
    extra="Also called the lesser sac; it lets the stomach slide over the structures behind it<br><br><img src=\"nebli-uc08-an13-lam14-top.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L14", "PO7"],
    lacuna="busquei lesser sac/omental bursa: o AnKing só liga a bolsa ao forame, sem dizer onde ela fica"),
 au("au-forame-limites", ORG("<b>Limites do forame omental</b>:<br><br>- anterior: ligamento {{c1::hepatoduodenal}}<br>- posterior: {{c1::veia cava inferior}}<br>- superior: {{c1::fígado}}<br>- inferior: parte superior do {{c1::duodeno}}"),
    "V-pilar", BOL, "limites do forame", 16, "pergunta 7 pede as delimitações; classificação do Moore cap. 5",
    extra="Behind it, besides the vena cava, lies the right crus of the diaphragm<br>A finger slid along the gallbladder to the free edge of the lesser omentum enters the foramen<br><br><img src=\"nebli-uc08-an13-lam16-top.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L16", "PO7", "MO5"],
    lacuna="busquei omental foramen/epiploic foramen boundaries: o AnKing só diz que o hepatoduodenal faz a borda anterior"),
 au("au-recessos-bolsa", ORG("<b>Recessos da bolsa omental</b>, pelo que os delimita:<br><br>- <b>superior</b>: ligamento {{c1::coronário}} do fígado<br>- <b>inferior</b>: parte superior do {{c2::omento maior}}"),
    "A-aula", BOL, "recessos da bolsa", 15, "lâmina 15 nomeia os dois recessos pelos marcos",
    extra="In the adult the inferior recess is closed off when the omental layers fuse<br><br><img src=\"nebli-uc08-an13-lam15-top.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L15"],
    lacuna="busquei superior/inferior recess omental bursa: nenhum card do AnKing ou do Kenhub dá os marcos dos dois recessos"),
 au("au-cavidade-virtual", "A <b>cavidade peritoneal</b> não contém órgãos: é um espaço {{c1::virtual}} entre as lâminas parietal e visceral, com uma película de líquido",
    "V-pilar", BOL, "cavidade é espaço virtual", 16, "pergunta 10 pede definir a cavidade peritoneal; a lâmina 16 insiste no 'espaço virtual'",
    extra="Intraperitoneal organs are inside the abdominal cavity, never inside the peritoneal cavity", itens=["L16", "PO10"],
    lacuna="busquei peritoneal cavity/potential space: o Kenhub identifica a cavidade na figura, nenhum card diz que ela é virtual e sem órgãos"),
 au("au-liquido-absorcao", "Lubrificando as faces peritoneais, o <b>líquido peritoneal</b> é absorvido pelos <u>vasos linfáticos</u> da face inferior do {{c1::diafragma}}",
    "A-aula", BOL, "absorção do líquido", 16, "a lâmina 16 traz a absorção; o Moore acrescenta a defesa",
    extra="It also carries leukocytes and antibodies that fight infection", itens=["L16", "L18", "MO7"],
    lacuna="busquei peritoneal fluid/lymphatic absorption: nenhum card do acervo trata da absorção do líquido"),
 K(1486605727740, "V-prova", BOL, "forame liga os dois sacos", 16, "o forame omental conecta o saco maior à bolsa, com o hepatoduodenal à frente", itens=["L16", "PO7", "MO5"],
   fields_override={"Text": '<div>The <b>hepatoduodenal</b> ligament borders the {{c1::omental foramen}}, which <i>connects</i> the greater sac to the {{c2::lesser sac}}</div>'}),
 sh(1790972067961, "azul", BOL, "parede anterior da bolsa", 14, "cópia viva (an01): a face posterior do estômago forma a parede anterior da bolsa omental", itens=["L14"]),
 # ---------- E. Compartimento infracólico e drenagem (lâminas 17-19) ----------
 kh("kh-recesso-subfrenico", 1792571969323, "R-detalhe", DRE, "recesso subfrênico", 19, "lâmina 19: para onde o líquido sobe no andar supramesocólico", itens=["L19"]),
 au("au-infracolico", "Compartimento <b>infracólico</b>: partido em espaços direito e esquerdo pela {{c1::raiz do mesentério}}, com os {{c2::sulcos paracólicos}} de cada lado dos colos",
    "V-prova", DRE, "divisão do infracólico", 17, "lâmina 17 e pergunta 6: é o mapa que explica para onde o líquido corre",
    extra="Free communication between the supracolic and infracolic compartments runs along these gutters", itens=["L17", "PO6"],
    lacuna="busquei infracolic compartment/paracolic gutter: o AnKing só diz de onde vem o líquido que se acumula no sulco direito"),
 au("au-drenagem-desce", "Pela <b>gravidade</b>, o líquido peritoneal desce pelos sulcos paracólicos e pela divisão esquerda do andar inframesocólico até a {{c1::pelve}}",
    "V-prova", DRE, "para onde o líquido desce", 18, "pergunta 6 pede o caminho da drenagem; lâmina 18",
    extra="In women the rectouterine pouch is the lowest point and collects it<br><br><img src=\"nebli-uc08-an13-lam18-bottom.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L18", "PO6"],
    lacuna="busquei peritoneal fluid drainage/gravity: nenhum card do acervo descreve o caminho de descida"),
 au("au-drenagem-sobe", "As pressões intra-abdominais da <b>respiração</b> levam o líquido peritoneal em direção cefálica, dos sulcos paracólicos ao recesso {{c1::hepatorrenal}} e ao andar supramesocólico",
    "V-prova", DRE, "para onde o líquido sobe", 19, "lâmina 19 e pergunta 6: a subida é a metade que se esquece",
    extra="Morison pouch, the hepatorenal recess, is the lowest point of the supine abdomen<br><br><img src=\"nebli-uc08-an13-lam19-top.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L19", "PO6"],
    lacuna="busquei hepatorenal recess/Morison pouch: o AnKing só tem a síndrome hepatorrenal, que é clínica de outra aula"),
 au("au-bolsa-drena", "Saindo pelo forame omental, o líquido da <b>bolsa omental</b> escorre para os {{c1::sulcos paracólicos}}",
    "A-aula", DRE, "drenagem da bolsa", 19, "lâmina 19 fecha o circuito da drenagem pela bolsa",
    extra="The same opening that lets a finger in lets the fluid out", itens=["L19", "PO6", "PO7"],
    lacuna="busquei omental bursa drainage: nenhum card liga a bolsa aos sulcos paracólicos"),
 au("au-liquido-composicao", "Parecido com o líquido intersticial (água, proteínas, eletrólitos), o <b>líquido peritoneal</b> leva células de defesa: {{c1::macrófagos}} e {{c1::linfócitos}}",
    "R-detalhe", DRE, "composição do líquido", 18, "a lâmina 18 dá a composição antes de falar da drenagem",
    extra="Only a thin film lubricates the cavity; a larger collection there is called ascites", itens=["L18"],
    lacuna="busquei peritoneal fluid composition: o acervo não tem a composição do líquido"),
 K(1520900366581, "A-aula", DRE, "sulco paracólico direito", 18, "de onde vem o líquido que se junta no sulco paracólico direito", itens=["L18", "MO6"]),
 # ---------- F. Recessos e escavações (lâminas 20-21) ----------
 kh("kh-escavacao-retovesical", 1792571969316, "R-detalhe", REC, "escavação retovesical", 21, "no homem é a escavação correspondente à retouterina", itens=["L21"]),
 au("au-recesso-def", "Entre os órgãos e o peritônio ficam fendas de <u>limites incompletos</u>, como o subfrênico e o hepatorrenal: são os {{c1::recessos}} peritoneais",
    "A-aula", REC, "definição de recesso", 20, "lâmina 20 define recesso antes de mostrar as escavações",
    extra="Examples: subphrenic and hepatorenal recesses, rectouterine pouch", itens=["L20"],
    lacuna="busquei peritoneal recess/fossa definition: o acervo identifica recessos específicos, nenhum card define o que é um recesso"),
 au("au-cavidade-mulher", "A cavidade peritoneal é <b>fechada no homem</b>; na mulher ela se comunica com o exterior pelo {{c1::óstio abdominal}} da tuba uterina",
    "A-aula", REC, "cavidade aberta na mulher", 21, "lâmina 21 e 22 contrapõem os dois sexos; é via de infecção",
    extra="This is a possible route of external infection<br><br><img src=\"nebli-uc08-an13-lam21-top.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L21", "L22"],
    lacuna="busquei peritoneal cavity closed/communicates fallopian: nenhum card do acervo traz a comunicação pela tuba"),
 sh(1790974695506, "verde", REC, "escavação retouterina (identificação)", 21, "IO Kenhub já vivo na an02; cobrado na prática II", itens=["L21", "PR11"]),
 sh(1790974695630, "azul", REC, "escavação vesicouterina (identificação)", 21, "IO suspenso na an02 e mostrado nesta lâmina: entre bexiga e útero", itens=["L21"], reavaliar=True),
 sh(1790974695755, "azul", REC, "retouterina é o ponto mais baixo", 21, "cópia viva (an02): o fundo de saco de Douglas é o espaço peritoneal mais profundo na mulher", itens=["L21", "PR11"]),
 # ---------- G. Pregas e fossas (lâminas 22-24) ----------
 kh("kh-cloze-prega-mediana", 1792571969386, "A-aula", PRE, "conteúdo da prega mediana", 23, "roteiro 6 e pergunta 5: a prega mediana recobre o úraco", itens=["L23", "PO5"]),
 kh("kh-cloze-prega-medial", 1792571969385, "A-aula", PRE, "conteúdo da prega medial", 23, "roteiro 6 e pergunta 5: a prega medial recobre a artéria umbilical obliterada", itens=["L23", "PO5"]),
 au("au-prega-lateral", "A prega umbilical <b>lateral</b> recobre os vasos {{c1::epigástricos inferiores}} e por isso <u>sangra</u> quando seccionada",
    "A-aula", PRE, "conteúdo da prega lateral", 23, "roteiro 6 e pergunta 5; o Moore explica por que só esta sangra",
    extra="The median and medial folds cover obliterated fetal structures, which do not bleed", itens=["L23", "PO5"],
    lacuna="busquei lateral umbilical fold/inferior epigastric: o Kenhub tem a prega como figura e o AnKing só os ligamentos obliterados"),
 au("au-pregas-def", "As <b>pregas peritoneais</b> da parede anterior são o peritônio parietal levantado por vasos sanguíneos e por {{c1::vasos fetais obliterados}}",
    "A-aula", PRE, "o que levanta as pregas", 22, "lâmina 22 define prega antes de nomear as três",
    extra="Five folds converge on the umbilicus: one median, plus a medial and a lateral on each side<br><br><img src=\"nebli-uc08-an13-cadaver-pregas.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L22", "PO5"],
    lacuna="busquei peritoneal fold definition: nenhum card do acervo diz o que levanta uma prega peritoneal"),
 au("au-fossas", ORG("<b>Fossas peritoneais</b> da parede anterior, pela posição entre as pregas umbilicais:<br><br>- ao lado do úraco, logo acima da bexiga: {{c1::supravesical}}<br>- entre a artéria umbilical obliterada e os vasos epigástricos: {{c1::inguinal medial}}<br>- por fora dos vasos epigástricos, onde se abre o anel inguinal profundo: {{c2::inguinal lateral}}"),
    "V-pilar", PRE, "as três fossas", 24, "roteiro 6 e pergunta 5 cobram as fossas; classificação do Moore e da lâmina 24",
    extra="Each fossa is a potential hernia site<br><br><img src=\"nebli-uc08-an13-cadaver-anel-inguinal.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["PO5"],
    lacuna="busquei supravesical/inguinal fossa: o AnKing traz as bordas do trígono inguinal, nenhum card situa as três fossas entre as pregas"),
 K(1486781967050, "A-aula", PRE, "borda lateral do trígono inguinal", 24, "a fossa inguinal medial é o trígono inguinal: borda lateral", itens=["L24", "RO6"]),
 io("io-prega-mediana", "Prega umbilical mediana", ["Prega umbilical Mediana (Úraco)"], "azul", PRE, 23, "bottom",
    "roteiro 6: identificar as pregas na peça da professora", ["L22", "L23", "RO6"]),
 io("io-prega-medial", "Prega umbilical medial", ["Prega umbilical Medial (a. umbilical obliterada)"], "azul", PRE, 23, "bottom",
    "roteiro 6: identificar as pregas na peça da professora", ["L22", "L23", "RO6"]),
 io("io-prega-lateral", "Prega umbilical lateral", ["Prega umbilical Lateral (a.v. epigástricas", "inferiores)"], "azul", PRE, 23, "bottom",
    "roteiro 6: identificar as pregas na peça da professora", ["L22", "L23", "RO6"]),
 io("io-fossa-supravesical", "Fossa supravesical", ["Fossa supravesical"], "azul", PRE, 24, "top",
    "roteiro 6: identificar as fossas; a lâmina 24 traz a figura com as três", ["L24", "RO6"]),
 io("io-fossa-inguinal-medial", "Fossa inguinal medial", ["Fossa inguinal Medial"], "azul", PRE, 24, "top",
    "roteiro 6: identificar as fossas", ["L24", "RO6"]),
 io("io-fossa-inguinal-lateral", "Fossa inguinal lateral", ["Fossa inguinal lateral"], "azul", PRE, 24, "top",
    "roteiro 6: identificar as fossas", ["L24", "RO6"]),
 # ---------- H. Funções (lâmina 25) ----------
 au("au-funcoes", ORG("<b>Funções do peritônio</b>:<br><br>- lâminas lisas e úmidas: {{c1::redução do atrito}} entre as vísceras<br>- mesos e ligamentos: {{c1::fixação}} das vísceras<br>- cobertura dos órgãos abdominais: proteção e {{c2::isolamento térmico}}"),
    "V-pilar", FUN, "funções do peritônio", 25, "pergunta 8 é inteira sobre as funções; lista da lâmina 25",
    extra="The peritoneal fluid makes the sliding possible<br><br><img src=\"nebli-uc08-an13-lam25-top.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L25", "PO8"],
    lacuna="busquei peritoneum function: o acervo não tem card das funções do peritônio"),
 au("au-omento-policial", "Móvel dentro da <b>cavidade</b>, o {{c1::omento maior}} desloca-se para <u>tamponar áreas infectadas</u> e impede a aderência entre os peritônios visceral e parietal",
    "A-aula", FUN, "omento maior tampona", 25, "pergunta 8 e lâmina 25: é a função própria do omento maior",
    extra="Called the abdominal policeman: it wraps an inflamed appendix and walls off the infection", itens=["L25", "PO8"],
    lacuna="busquei greater omentum function/abdominal policeman: nenhum card do AnKing traz a função de tamponamento"),
 au("au-intraperitoneais", ORG("Órgãos <b>intraperitoneais</b>, quase todos cobertos pelo peritônio visceral:<br><br>- víscera oca da parte alta: {{c1::estômago}}<br>- maior glândula: {{c1::fígado}}<br>- órgão linfoide do hipocôndrio esquerdo: {{c2::baço}}<br>- alça longa suspensa pelo mesentério: {{c2::intestino delgado}}"),
    "V-pilar", CAR, "órgãos intraperitoneais", 4, "lâmina 4 lista os órgãos intraperitoneais e a pergunta 10 cobra o par com os retroperitoneais (falta apontada pelo revisor)",
    extra="They lie inside the abdominal cavity, never inside the peritoneal cavity itself<br><br><img src=\"nebli-uc08-an13-lam04-top.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L4", "PO10"],
    lacuna="busquei intraperitoneal organs no AnKing e no Kenhub: há a identificação da categoria e o mnemônico dos retroperitoneais, nenhum card lista os intraperitoneais da lâmina"),
 au("au-formacoes", ORG("<b>Formações do peritônio</b>, pelo que cada uma faz:<br><br>- fixam vísceras à parede posterior: {{c1::mesentério}} e mesocolos<br>- descem das curvaturas do estômago: {{c1::omentos}}<br>- faixas que unem órgão a órgão ou à parede: {{c2::ligamentos}}<br>- cavidade atrás do estômago: {{c2::bolsa omental}}<br>- reflexões que a parede anterior levanta: {{c3::pregas}} e fossas"),
    "V-pilar", MES, "as formações peritoneais", 6, "lâmina 6 as enumera e a pergunta 2 manda caracterizá-las (falta apontada pelo revisor)",
    extra="Each heading has its own cards in this deck<br><br><img src=\"nebli-uc08-an13-lam06-top.png\" style=\"width:100%;max-width:850px;height:auto\">", itens=["L6", "PO2"],
    lacuna="busquei peritoneal formations/folds no AnKing e no Kenhub: nenhum card reúne as formações que a aula enumera"),
 au("au-sulco-direito", "Dos <b>sulcos paracólicos</b>, o do lado {{c1::direito}} comunica mais livremente o compartimento infracólico com o supracólico, e por ele o líquido sobe ao <u>recesso hepatorrenal</u>",
    "A-aula", DRE, "lado de comunicação mais livre", 19, "Moore cap. 5 (p. 706) diz que o fluxo é mais livre à direita; a lâmina 19 mostra a subida (falta apontada pelo revisor)",
    extra="The left gutter is less open, partly blocked by the phrenicocolic ligament", itens=["MO6"],
    lacuna="busquei paracolic gutter no AnKing: o card existente diz de onde vem o líquido do sulco direito, não que ele é a via mais livre entre os andares"),
]

for _c in CARDS:  # gate 7: cada autoral carrega a busca que provou a lacuna
    if _c["kind"] == "autoral":
        _c["busca"] = BUSCA + _c["lacuna"]

finalizar([c for c in CARDS if c["kind"] != "slideio"], HERE, BUSCA)

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"nebli-uc08-an13-cadaver-pregas.png": "foto de cadáver (BlueLink/Michigan), parede anterior rebatida vista por dentro, com as pregas umbilicais mediana, medial e lateral rotuladas", "nebli-uc08-an13-cadaver-mesenterio.png": "foto de cadáver (BlueLink), cavidade aberta com o mesentério do delgado e a raiz do mesentério rotulados", "nebli-uc08-an13-cadaver-mesocolo.png": "foto de cadáver (BlueLink), colo transverso rebatido mostrando o mesocolo transverso e o mesentério", "nebli-uc08-an13-cadaver-omento-maior.png": "foto de cadáver (BlueLink), avental do omento (ligamento gastrocólico) sobre as alças, com fígado e estômago", "nebli-uc08-an13-cadaver-anel-inguinal.png": "foto de cadáver (BlueLink), face posterior da parede anterior com anel inguinal profundo e vasos epigástricos inferiores", "nebli-uc08-an13-lam02-top.png": "lâmina 2: características do peritônio, com o esquema do Netter e a foto da peça", "nebli-uc08-an13-lam04-top.png": "lâmina 4: órgãos intraperitoneais na figura do Netter", "nebli-uc08-an13-lam05-top.png": "lâmina 5: órgãos retroperitoneais e o quadro da peritonite", "nebli-uc08-an13-lam06-top.png": "lâmina 6: lista das formações peritoneais e o mesentério do delgado", "nebli-uc08-an13-lam08-bottom.png": "lâmina 8: mesocolo transverso dividindo os dois andares, com os vasos cólicos médios", "nebli-uc08-an13-lam11-top.png": "lâmina 11: ligamentos do estômago na peça, com o gastrocólico separado do mesocolo", "nebli-uc08-an13-lam10-bottom.png": "lâmina 10: foto da peça com os ligamentos gastrofrênico, gastroesplênico, gastrocólico, hepatogástrico e hepatoduodenal rotulados", "nebli-uc08-an13-lam14-top.png": "lâmina 14: bolsa omental atrás do estômago, com o forame omental", "nebli-uc08-an13-lam15-top.png": "lâmina 15: recessos superior e inferior da bolsa omental em corte sagital", "nebli-uc08-an13-lam16-top.png": "lâmina 16: forame omental na peça, comunicando bolsa e cavidade", "nebli-uc08-an13-lam18-bottom.png": "lâmina 18: esquema da drenagem do líquido peritoneal, com os sulcos paracólicos numerados", "nebli-uc08-an13-lam19-top.png": "lâmina 19: subida do líquido ao recesso hepatorrenal e drenagem da bolsa pelo forame", "nebli-uc08-an13-lam21-top.png": "lâmina 21: cavidade peritoneal aberta na mulher, com as escavações vesicouterina e retouterina", "nebli-uc08-an13-lam25-top.png": "lâmina 25: funções do peritônio, com a foto do mesentério"}
REVISAO = {}
ESCOPO = {"objetivo": "Caracterizar o peritônio parietal e visceral, as formações peritoneais, a drenagem peritoneal e as pregas e fossas",
          "centrais": [["peritônio e relação com as vísceras", "au-intraperitoneais", "kh-peritonio-parietal", "kh-peritonio-visceral", "au-serosa", "au-parietal-dor", "au-visceral-estimulo"],
                       ["mesos e andares", "au-formacoes", "kh-mesenterio", "au-mesenterio-def", "au-mesos", "au-andares", "kh-mesocolo-transverso"],
                       ["omentos e ligamentos", "kh-omento-maior", "au-omento-maior", "au-gastrocolico", "au-ligamentos-estomago"],
                       ["bolsa, forame e cavidade", "kh-bolsa-omental", "au-bolsa-posicao", "kh-forame-omental", "au-forame-limites", "kh-cavidade-peritoneal", "au-cavidade-virtual"],
                       ["drenagem", "au-infracolico", "au-drenagem-desce", "au-drenagem-sobe"],
                       ["pregas, fossas e funções", "au-fossas", "au-funcoes"]],
          "exemplos": ["peritonite aguda", "caso da evisceração"],
          "outras_aulas": ["ligamentos do fígado (an11)", "vasos dos mesentérios (an07)", "escavações pélvicas (an02)"]}

CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
