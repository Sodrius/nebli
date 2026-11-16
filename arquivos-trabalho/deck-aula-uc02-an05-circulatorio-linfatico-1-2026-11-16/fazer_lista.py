import json, pathlib
H = pathlib.Path(__file__).parent
f = json.loads((H / "fontes.json").read_text())
OUTRA = "é de outra aula de Anatomia da UC02 (busquei coração, valva, pericárdio, linfático, ducto torácico, capilar: nenhum ponto desta aula)"
LIDOS = {"F1", "F2", "F3", "F4", "F18", "F34", "F44", "F45", "F46", "F48"}
DESC = {"F5": "material NEBLI antigo derivado do mesmo slide: confirma, nunca origina (MEMORY §3)", "F6": "material NEBLI antigo derivado do mesmo slide: confirma, nunca origina (MEMORY §3)",
        "F21": "mesmo arquivo de F1 (lâminas, parte 1) no Drive da turma", "F22": "mesmo arquivo de F2 (lâminas, parte 2) no Drive da turma",
        "F23": "lâminas da aula 06 (Sistema circulatório e linfático II): entram na corrida da aula 06", "F20": "bibliografia complementar dos vasos do corpo: é da aula 06 (vasos por região)",
        "F35": "gabarito dos exercícios da aula 06", "F17": "P4 de anatomia (edição de férias): só sistema nervoso, de outra aula"}
for a in f["arquivos"]:
    if a["id"] in LIDOS: a["estado"], a["motivo"] = "lido", ("lidas só as seções do capítulo 1 e do tórax sobre pericárdio, esqueleto fibroso e sistema linfático" if "Moore" in a["original"] else "")
    elif a["id"] in DESC: a["estado"], a["motivo"] = "descartado", DESC[a["id"]]
    elif "Gray" in a["original"]: a["estado"], a["motivo"] = "descartado", "livro sem texto extraído; a referência é o Moore"
    else: a["estado"], a["motivo"] = "descartado", (OUTRA if a["categoria"] != "prova" else "prova ou resumo de outra matéria ou sem questão desta aula (busquei coração, valva, pericárdio, linfático, ducto torácico)")
f["referencia"] = {"livro": "Moore, Anatomia Orientada para a Clínica", "secao": "Cap. 1 (sistema linfático) e cap. 4 (pericárdio e esqueleto fibroso do coração)"}
(H / "fontes.json").write_text(json.dumps(f, ensure_ascii=False, indent=1))
MOORE = next(a["id"] for a in f["arquivos"] if "Moore" in a["original"])
d = json.loads((H / "lista.json").read_text())
d["o_que_a_aula_ensina"] = ("O sistema circulatório em três partes: os vasos sanguíneos (túnicas, tipos de artéria, capilar e veia, microcirculação e retorno venoso), o coração (posição no mediastino, faces, pericárdio, camadas da parede, câmaras, valvas e esqueleto fibroso) e o sistema linfático (capilares, vasos, troncos, cisterna do quilo, ductos e órgãos linfoides).")
d["onde_se_encaixa"] = "Quinta aula de Anatomia da UC02 e primeira da P3: dá a anatomia geral do coração e dos vasos, que a aula 06 detalha por região (grandes vasos e drenagem), e a base para a histologia dos vasos e a fisiologia cardiovascular."
d["o_que_lembrar"] = ("Artéria sai do coração e veia chega, qualquer que seja o sangue. Túnicas íntima, média e adventícia. Elástica conduz, muscular distribui. Esfíncter pré-capilar faz a vasomotricidade. Veias guardam 64% do sangue e contam com válvulas e a bomba muscular. Coração no mediastino médio, um terço à direita. Face esternocostal é o ventrículo direito; a diafragmática, os dois ventrículos. Pericárdio fibroso por fora, seroso parietal e visceral (epicárdio). Tricúspide à direita, mitral à esquerda; na sístole ventricular abrem as semilunares. Ducto torácico drena quase tudo e desemboca no ângulo venoso esquerdo; o ducto linfático direito drena o quadrante superior direito.")
d["clinica_e_tema"] = False
d["blocos"] = [
 {"id": "B1", "laminas": [2, 5], "papel": "principio", "titulo": "Sistema circulatório: funções e componentes"},
 {"id": "B2", "laminas": [6, 20], "papel": "principio", "titulo": "Vasos sanguíneos: túnicas, tipos, microcirculação e retorno venoso"},
 {"id": "B3", "laminas": [21, 25], "papel": "principio", "titulo": "Coração: funções, localização e faces"},
 {"id": "B4", "laminas": [26, 32], "papel": "principio", "titulo": "Pericárdio e camadas da parede do coração"},
 {"id": "B5", "laminas": [33, 36], "papel": "principio", "titulo": "Anatomia externa, câmaras e estruturas internas"},
 {"id": "B6", "laminas": [37, 44], "papel": "principio", "titulo": "Valvas cardíacas e esqueleto fibroso"},
 {"id": "B7", "laminas": [45, 52], "papel": "principio", "titulo": "Sistema linfático: funções, capilares, vasos e transporte da linfa"},
 {"id": "B8", "laminas": [53, 61], "papel": "principio", "titulo": "Linfonodos, troncos, cisterna do quilo e ductos"},
 {"id": "B9", "laminas": [62, 64], "papel": "principio", "titulo": "Tecidos e órgãos linfoides"},
]
d["laminas_sem_conteudo"] = {"1": "capa", "2": "sumário da aula", "9": "título de seção (classificação dos vasos)", "28": "figura do pericárdio em corte, conteúdo nas lâminas 27 e 30",
    "29": "figura do pericárdio em corte coronal, conteúdo na lâmina 27", "32": "figura das camadas da parede, conteúdo na lâmina 31", "39": "figura das valvas semilunares, conteúdo nas lâminas 37 e 41",
    "43": "figura das bulhas e focos cardíacos, sem texto da aula", "45": "capa da parte 2", "47": "figura das redes linfáticas superficiais e profundas, sem outro texto",
    "53": "figura do linfonodo, conteúdo na lâmina 63", "54": "figura sem texto", "55": "figura sem texto", "57": "figura dos troncos linfáticos, conteúdo na lâmina 56", "59": "figura da cisterna do quilo, conteúdo na lâmina 58"}
L = {
 3: ("B1", "T5", "Funções do sistema circulatório: nutrir e oxigenar tecidos e células, remover resíduos do metabolismo e carrear células do sistema imunológico"),
 4: ("B1", "T4", "Sistema cardiovascular = coração e vasos sanguíneos; sistema linfático = vasos linfáticos e órgãos linfoides; órgãos hematopoiéticos = medula óssea, baço e fígado"),
 5: ("B1", "T2", "O sistema cardiovascular é fechado: coração, artérias, capilares, veias e retorno ao coração; o linfático corre em paralelo e devolve líquido às veias"),
 6: ("B2", "T3", "Artérias levam sangue para fora do coração e veias para dentro: na circulação sistêmica a artéria leva sangue oxigenado, e na pulmonar leva sangue desoxigenado (nas veias é o inverso)"),
 7: ("B2", "T2", "Sequência dos vasos: artéria, arteríola, capilar, vênula, veia; artérias se ramificam (irrigação) e veias se fundem como tributárias (drenagem)"),
 8: ("B2", "T4", "Três túnicas do vaso: íntima (endotélio e camada subendotelial), média (músculo liso, entre as lâminas elásticas) e adventícia (externa); o capilar tem só endotélio e membrana basal; as veias têm válvulas"),
 10: ("B2", "T3", "Artérias elásticas (aorta, ramos principais, tronco pulmonar) são de condução e amortecem as oscilações da pressão; artérias musculares, de porte médio, são distribuidoras e regulam o fluxo por vasoconstrição e vasodilatação; as arteríolas são as de resistência"),
 11: ("B2", "T4", "Capilares: contínuos, fenestrados (poros) e sinusoides (membrana basal incompleta e grandes fendas); são os vasos de troca e faltam nos epitélios de revestimento, na córnea, na lente e na cartilagem"),
 12: ("B2", "T4", "Comunicações arteriovenosas: microcirculação (leito capilar), anastomoses arteriovenosas, glomérulo e circulação porta (uma rede capilar venosa ligada a outra)"),
 13: ("B2", "T2", "Microcirculação: da arteríola terminal passa-se à metarteríola, aos capilares e à vênula pós-capilar"),
 14: ("B2", "T1", "Vasomotricidade: os esfíncteres pré-capilares contraem e relaxam para regular o fluxo no leito capilar (10 a 100 capilares por metarteríola); contraídos, o sangue segue pelo canal de escoamento"),
 15: ("B2", "T1", "Anastomoses arteriovenosas regulam a temperatura corporal e evitam perda de calor nas extremidades e mucosas"),
 16: ("B2", "T4", "Veias: vênulas drenam os capilares e formam plexos; veias médias têm válvulas e acompanham as artérias médias; grandes veias devolvem o sangue ao coração; seio venoso não tem musculatura"),
 17: ("B2", "T1", "Bomba muscular esquelética: a contração do tríceps sural comprime as veias médias dos membros e empurra o sangue, o 'segundo coração'"),
 18: ("B2", "T1", "Veias perfurantes (comunicantes) atravessam a fáscia muscular e levam o sangue das veias superficiais para as profundas"),
 19: ("B2", "T1", "Veias acompanhantes, em geral duas ou mais nos membros, seguem a artéria e levam o mesmo nome; a pulsação da artéria ajuda o retorno (bomba arteriovenosa)"),
 20: ("B2", "T5", "As veias guardam cerca de 64% do sangue e as artérias cerca de 13%"),
 21: ("B3", "T3", "Lado direito do coração recebe o sangue desoxigenado do corpo e o bombeia aos pulmões (circulação pulmonar, pequena); lado esquerdo recebe o sangue oxigenado dos pulmões e o bombeia ao corpo (circulação sistêmica, grande)"),
 22: ("B3", "T5", "O coração fica um terço à direita e dois terços à esquerda da linha mediana e pesa de 250 a 350 g"),
 23: ("B3", "T6", "O mediastino se divide em superior e inferior pelo plano do ângulo esternal, e o inferior em anterior, médio e posterior; o coração fica no mediastino médio"),
 24: ("B3", "T5", "A base do coração é superior, onde estão os grandes vasos, atrás do esterno na altura da terceira cartilagem costal; o ápice é inferior e voltado para a esquerda"),
 25: ("B3", "T4", "Faces do coração: esternocostal (anterior, ventrículo direito), diafragmática (inferior, os dois ventrículos, sobre o centro tendíneo), pulmonar direita (átrio direito) e pulmonar esquerda (ventrículo esquerdo)"),
 26: ("B4", "T1", "O pericárdio é a membrana fibrosserosa que envolve o coração e o início dos grandes vasos, dá liberdade de movimento e mantém a posição no mediastino"),
 27: ("B4", "T5", "O pericárdio fibroso é superficial, de tecido conjuntivo denso não modelado, resistente e inelástico, contínuo com a adventícia dos grandes vasos e com o centro tendíneo do diafragma (ligamento pericardicofrênico)"),
 30: ("B4", "T4", "O pericárdio seroso é profundo e tem duas lâminas: a parietal, fundida ao pericárdio fibroso, e a visceral, que é o epicárdio; entre elas fica a cavidade pericárdica, com o líquido pericárdico"),
 31: ("B4", "T4", "Camadas da parede do coração: endocárdio (endotélio e conjuntivo, reveste câmaras e valvas), miocárdio (músculo cardíaco, 95%) e epicárdio (mesotélio, tecido adiposo, vasos e nervos; é o pericárdio seroso visceral)"),
 33: ("B5", "T6", "Anatomia externa: o sulco coronário separa átrios de ventrículos, e os sulcos interventriculares anterior e posterior marcam o septo; aurículas direita e esquerda; grandes vasos da base (veias cavas, tronco pulmonar, aorta, veias pulmonares)"),
 34: ("B5", "T4", "O coração é uma bomba dupla com quatro câmaras: dois átrios, superiores e receptores, e dois ventrículos, inferiores e de bombeamento, separados pelos septos interatrial e interventricular"),
 35: ("B5", "T5", "Nos átrios a parede posterior é lisa, e a parede anterior do átrio direito e as aurículas têm músculos pectíneos; as aurículas aumentam a capacidade de armazenamento dos átrios"),
 36: ("B5", "T6", "Nos ventrículos: trabéculas cárneas e músculos papilares são de miocárdio, e as cordas tendíneas, de tecido conjuntivo, ligam os papilares às valvas atrioventriculares"),
 37: ("B6", "T3", "Valvas atrioventriculares evitam o refluxo dos ventrículos para os átrios; valvas semilunares evitam o refluxo das artérias para os ventrículos"),
 38: ("B6", "T1", "A valva atrioventricular abre quando a pressão atrial supera a ventricular, com papilares relaxados e cordas frouxas; quando o ventrículo contrai, o sangue empurra as válvulas para cima e os papilares puxam as cordas tendíneas, impedindo a eversão"),
 40: ("B6", "T4", "Valva atrioventricular direita = tricúspide (válvulas anterior, posterior e septal); esquerda = bicúspide ou mitral (válvulas anterior e posterior)"),
 41: ("B6", "T5", "Valva aórtica fica entre o ventrículo esquerdo e a aorta, e sobre suas válvulas direita e esquerda abrem-se os óstios das artérias coronárias; a valva pulmonar fica entre o ventrículo direito e o tronco pulmonar"),
 42: ("B6", "T3", "Na sístole ventricular as valvas semilunares estão abertas e as atrioventriculares fechadas; na diástole é o inverso"),
 44: ("B6", "T1", "O esqueleto fibroso do coração é tecido conjuntivo denso que fixa as valvas e evita a dilatação excessiva dos óstios"),
 46: ("B7", "T4", "Sistema linfático: linfa, vasos linfáticos, linfócitos e tecidos e órgãos linfoides; drena o excesso de líquido intersticial, transporta lipídios e vitaminas lipossolúveis absorvidos no intestino e participa da defesa"),
 48: ("B7", "T2", "Circulação linfática: capilar sanguíneo, espaço intersticial, capilares linfáticos, vasos linfáticos, linfonodos, troncos linfáticos, ductos coletores e rede venosa"),
 49: ("B7", "T5", "Capilares linfáticos: células endoteliais sobrepostas (miniválvulas), sem membrana basal (mais permeáveis), em fundo cego, formando plexos"),
 50: ("B7", "T5", "Vasos linfáticos coletores têm membrana basal descontínua e válvulas numerosas"),
 51: ("B7", "T1", "A linfa é transportada pela contração do músculo liso do vaso, pela bomba muscular esquelética e pela bomba respiratória (diferença de pressão entre tórax e abdome)"),
 52: ("B7", "T5", "Não têm vasos linfáticos: tecidos avasculares (cartilagem, epiderme, córnea), sistema nervoso central, partes do baço, medula óssea, ossos e dentes"),
 56: ("B8", "T4", "Troncos linfáticos: jugulares (cabeça e pescoço), subclávios (membros superiores), broncomediastinais (parede torácica, pulmões e coração), intestinais (vísceras abdominais) e lombares (membros inferiores, parede abdominal e pelve)"),
 58: ("B8", "T5", "A cisterna do quilo é a base dilatada do ducto torácico e recebe os troncos lombares e o intestinal"),
 60: ("B8", "T5", "O ducto torácico é o maior vaso linfático (38 a 45 cm, começa na altura de L2); o outro ducto coletor é o ducto linfático direito"),
 61: ("B8", "T6", "Os ductos desembocam nos ângulos venosos, entre as veias subclávia e jugular interna: o ducto torácico no esquerdo e o ducto linfático direito no direito"),
 62: ("B9", "T4", "Órgãos linfoides primários, onde surgem as células imunocompetentes: medula óssea vermelha (linfócitos B e pré-T) e timo (maturação dos linfócitos T), bilobado, no mediastino"),
 63: ("B9", "T4", "Órgãos linfoides secundários, onde ocorre a resposta imune: linfonodos (cerca de 600, filtram a linfa; cadeias no pescoço, axila, epitroclear, inguinal, poplítea) e baço, o maior órgão linfoide"),
 64: ("B9", "T5", "Também são secundários os nódulos linfáticos das mucosas (MALT), os nódulos agregados do íleo e do apêndice e o anel linfático da faringe (tonsilas faríngea, palatinas, tubária e linguais)"),
}
itens = [{"id": f"L{n}", "fonte": "lamina", "ref": f"lâmina {n}", "arquivo": "F1" if n < 45 else "F2", "bloco": b, "saber": s, "tipo": t, "fora": ""} for n, (b, t, s) in L.items()]
def novo(i, fonte, ref, arq, bloco, tipo, saber, fora=""):
    itens.append({"id": i, "fonte": fonte, "ref": ref, "arquivo": arq, "bloco": bloco, "saber": saber, "tipo": tipo, "fora": fora})
novo("Q0356", "prova", "q-0356", "banco", "B3", "T4", "Pegadinha das faces: a esternocostal é o ventrículo direito, mas não corresponde à margem superior; a pulmonar esquerda é o ventrículo esquerdo e a margem esquerda, não a inferior; a diafragmática corresponde à margem inferior")
novo("Q0357", "prova", "q-0357", "banco", "B6", "T2", "Na contração dos ventrículos direito e esquerdo, abrem-se as valvas pulmonar e da aorta, e o sangue vai para os pulmões e para a aorta")
novo("Q0358", "prova", "q-0358", "banco", "B6", "T5", "As artérias coronárias direita e esquerda são os primeiros ramos da aorta, e o seio coronário faz o retorno venoso do coração e se abre no átrio direito (os demais itens são dos grandes vasos)", "")
novo("PV1", "prova", "P4 composta (turma 108): sequência da circulação linfática", "F18", "B7", "T2", "O líquido intersticial entra nos capilares linfáticos e a linfa segue por vasos linfáticos, linfonodos, troncos linfáticos e ductos coletores até a rede venosa")
novo("PV2", "prova", "P4 composta (turma 108): verdadeiro ou falso do linfático", "F18", "B9", "T3", "Ossos e dentes não têm vasos linfáticos; linfonodo e nódulo linfático não são sinônimos; o timo fica no tórax (mediastino), não no abdome")
novo("PV3", "prova", "P4 composta (turma 108): verdadeiro ou falso dos vasos", "F18", "B2", "T3", "As túnicas são íntima, média e adventícia (não 'muscular e elástica'); a circulação venosa também é ajudada pela contração muscular, como a linfática")
novo("RP1", "apostila", "roteiro prático, mesas 1 a 3", "F3", "B5", "T6", "Identificar no coração: átrios direito (músculo pectíneo) e esquerdo, ventrículos, septos interatrial e interventricular, valvas tricúspide e mitral, miocárdio, trabéculas cárneas, cordas tendíneas e músculo papilar")
novo("RP2", "apostila", "roteiro prático, mesas 4 e 5", "F3", "B6", "T6", "Identificar a valva aórtica com os óstios das coronárias, a coronária esquerda no sulco interventricular anterior, a coronária direita, o sulco atrioventricular e o seio coronário")
novo("RP3", "apostila", "roteiro prático, mesas 6 a 9", "F3", "B5", "T6", "Identificar o pericárdio, o ligamento pericardicofrênico, o ápice e os vasos da base: aorta e arco, tronco pulmonar e artérias pulmonares, veias pulmonares, veias cavas, tronco braquiocefálico, carótida comum esquerda e subclávia esquerda")
novo("RT1", "apostila", "roteiro teórico e gabarito dos exercícios", "F4", "B6", "T5", "Função de cada valva: a tricúspide impede o refluxo do ventrículo direito para o átrio direito, a mitral do ventrículo esquerdo para o átrio esquerdo, a aórtica da aorta para o ventrículo esquerdo e a pulmonar do tronco pulmonar para o ventrículo direito")
novo("EX1", "exercicio", "gabarito não oficial dos exercícios da aula 05", "F34", "B8", "T3", "O ducto linfático direito drena a metade direita da cabeça e do pescoço, o membro superior direito e o lado direito do tórax; o ducto torácico drena todo o resto do corpo")
novo("M1", "monitoria", "Monitoria Sistema Circulatório (A)", "F44", "B5", "T5", "O ápice do coração é formado pelo ventrículo esquerdo; a valva pulmonar é a mais superior; as valvas semilunares não têm cordas tendíneas")
novo("M2", "monitoria", "Monitoria Sistema Circulatório (A): pericárdio", "F44", "B4", "T7", "No tamponamento cardíaco o líquido se acumula na cavidade pericárdica e, como o pericárdio fibroso é inextensível, comprime o coração e impede o enchimento")
novo("M3", "monitoria", "Monitoria Sistema Circulatório (B)", "F45", "B5", "T5", "As aurículas são reservatórios extras de sangue dos átrios; o coração fica oblíquo, sobre o diafragma e atrás do esterno")
novo("RC1", "resumo", "Resumo complementar do sistema linfático", "F46", "B7", "T1", "Cerca de 3 litros de líquido por dia deixam de ser reabsorvidos pelos capilares sanguíneos e voltam pela linfa; sem essa drenagem há edema")
novo("MO1", "livro", "Moore cap. 1, sistema linfático", MOORE, "B8", "T2", "O ducto torácico sobe do abdome pelo tórax até o ângulo venoso esquerdo (junção da jugular interna com a subclávia esquerdas); os troncos da metade inferior do corpo se unem na cisterna do quilo")
novo("MO2", "livro", "Moore cap. 4, pericárdio", MOORE, "B4", "T5", "O pericárdio fibroso se fixa ao esterno pelos ligamentos esternopericárdicos e é contínuo, embaixo, com o centro tendíneo do diafragma; o pericárdio seroso é mesotélio")
novo("MO3", "livro", "Moore cap. 4, esqueleto fibroso do coração", MOORE, "B6", "T1", "O esqueleto fibroso forma quatro anéis fibrosos em volta dos óstios das valvas, dá inserção às válvulas e ao miocárdio e isola eletricamente os átrios dos ventrículos")
d["itens"] = itens
(H / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1)); print(len(itens), "itens")
