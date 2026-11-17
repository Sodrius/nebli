import json, pathlib
H = pathlib.Path(__file__).parent
f = json.loads((H / "fontes.json").read_text())
OUTRA = "é de outra aula de Anatomia da UC02 (busquei aorta, artéria, veia, ázigo, porta, safena, trígono femoral: nenhum ponto desta aula)"
def est(a):
    o = a["original"]
    if a["id"] in ("F1", "F2", "F3") or "aula 06" in o or "Sistema Circulatório (A)" in o or a["categoria"] == "prova" and "P4_composta" in o or a["id"] == "F48" or o.endswith("questoes"): return "lido", ""
    if "Moore" in o: return "lido", "lida a seção do capítulo 1 sobre o sistema circulatório (artérias, veias, anastomoses) para os itens de livro"
    if "Etapas 1 a 3" in o: return "descartado", "material NEBLI antigo derivado do mesmo slide: confirma, nunca origina (MEMORY §3)"
    if "Sistema Circulatório e Linfático III" in o: return "descartado", "mesmo arquivo de F2 (lâminas da aula 06) no Drive da turma"
    if "Sistema Circulatório e Linfático I" in o: return "descartado", "lâminas da aula 05, já tratadas na corrida da aula 05"
    if "Vasos do Corpo Humano" in o: return "descartado", "bibliografia complementar em figuras de atlas, sem texto extraível; os vasos entram pelos IO do Kenhub"
    if "Sistema Circulatório (B)" in o or "Sistema Linfático" in o or "aula 05" in o: return "descartado", "cobre a aula 05 (coração e linfático), já tratada na corrida da aula 05; busquei aorta, ázigo, porta e safena e não há ponto novo"
    if "Gray" in o: return "descartado", "livro sem texto extraído; a referência é o Moore"
    return "descartado", (OUTRA if a["categoria"] != "prova" else "prova ou resumo de outra matéria ou sem questão desta aula (busquei aorta, artéria, veia, ázigo, porta)")
for a in f["arquivos"]:
    a["estado"], a["motivo"] = est(a)
f["referencia"] = {"livro": "Moore, Anatomia Orientada para a Clínica", "secao": "Cap. 1, Sistema circulatório (artérias, veias e anastomoses)"}
(H / "fontes.json").write_text(json.dumps(f, ensure_ascii=False, indent=1))
ID = lambda t: next(a["id"] for a in f["arquivos"] if t in a["original"])
MOORE, GAB, MONA, P4 = ID("Moore"), ID("aula 06"), ID("Sistema Circulatório (A)"), ID("P4_composta")
d = json.loads((H / "lista.json").read_text())
d["o_que_a_aula_ensina"] = ("Os grandes vasos por região: o trajeto do sangue nas circulações pulmonar, sistêmica e coronariana; os ramos do arco da aorta e da aorta descendente torácica e abdominal; as artérias dos membros e da cabeça; o trígono femoral; as veias superficiais e profundas dos membros; as veias abdominais com o sistema porta; o retorno venoso torácico com o sistema ázigo; e a formação das veias cavas.")
d["onde_se_encaixa"] = "Sexta e última aula de Anatomia da UC02 (P3): aplica por região a anatomia geral dos vasos da aula 05 e dá o mapa vascular que as UCs de sistemas vão detalhar."
d["o_que_lembrar"] = ("Arco da aorta: tronco braquiocefálico (só à direita), carótida comum esquerda e subclávia esquerda. As coronárias são os primeiros ramos da aorta e o seio coronário abre no átrio direito. Tronco celíaco: hepática comum, gástrica esquerda e esplênica. Ilíaca externa vai ao membro inferior. Safena magna entra na femoral pelo hiato safeno e a parva na poplítea. A veia porta nasce da esplênica com as mesentéricas. A ázigo liga as duas cavas e drena na cava superior. As braquiocefálicas formam a cava superior e as ilíacas comuns formam a cava inferior.")
d["clinica_e_tema"] = False
d["blocos"] = [
 {"id": "B1", "laminas": [2, 7], "papel": "principio", "titulo": "Tipos de circulação: pulmonar, sistêmica e coronariana"},
 {"id": "B2", "laminas": [8, 12], "papel": "principio", "titulo": "Arco da aorta: cabeça e pescoço, membros superiores e torácicas internas"},
 {"id": "B3", "laminas": [13, 18], "papel": "principio", "titulo": "Aorta descendente: ramos torácicos, abdominais e ilíacas"},
 {"id": "B4", "laminas": [19, 21], "papel": "principio", "titulo": "Trígono femoral e principais artérias"},
 {"id": "B5", "laminas": [22, 26], "papel": "principio", "titulo": "Veias do membro inferior: superficiais, profundas e perfurantes"},
 {"id": "B6", "laminas": [27, 31], "papel": "principio", "titulo": "Veias abdominais e sistema porta hepático"},
 {"id": "B7", "laminas": [32, 39], "papel": "principio", "titulo": "Retorno venoso torácico e sistema ázigo"},
 {"id": "B8", "laminas": [40, 46], "papel": "principio", "titulo": "Veias do membro superior, da cabeça e do pescoço, braquiocefálicas e seio coronário"},
]
d["laminas_sem_conteudo"] = {"1": "capa", "4": "figura da circulação pulmonar, conteúdo na lâmina 3", "13": "figura dos ramos da aorta descendente, conteúdo nas lâminas 14 a 18", "15": "figura da aorta abdominal, conteúdo nas lâminas 16 a 18",
    "19": "figura do trígono femoral, conteúdo na lâmina 20", "21": "figura das principais artérias, sem texto", "25": "figura das veias safenas, conteúdo na lâmina 24", "26": "figura das veias profundas, sem texto",
    "27": "figura das veias abdominais, conteúdo na lâmina 28", "31": "figura sem texto", "34": "repete a lâmina 33", "35": "figura do sistema ázigo, conteúdo na lâmina 36", "37": "figura do retorno venoso superficial do tronco, sem texto",
    "39": "figura sem texto", "41": "figura das veias comunicantes, conteúdo na lâmina 40", "43": "figura sem texto", "47": "lâmina vazia"}
L = {
 2: ("B1", "T4", "Tipos de circulação: pulmonar, sistêmica e fetal, e a circulação coronariana como parte da sistêmica"),
 3: ("B1", "T2", "Trajeto do sangue: veias cavas e seio coronário, átrio direito, valva tricúspide, ventrículo direito, valva pulmonar, tronco pulmonar, artérias pulmonares, pulmões, veias pulmonares, átrio esquerdo, valva mitral, ventrículo esquerdo, valva aórtica, aorta"),
 5: ("B1", "T6", "Grandes vasos da circulação sistêmica: carótida, aorta, mesentéricas, renais e ilíacas do lado arterial; jugular, cavas superior e inferior, hepática, porta, renais e ilíacas do lado venoso"),
 6: ("B1", "T4", "A aorta se divide em torácica (ascendente, arco e descendente) e abdominal (ramos abdominais e pélvicos da descendente)"),
 7: ("B1", "T6", "Circulação coronariana: as artérias coronárias correm nos sulcos coronário e interventriculares, e o sangue venoso volta pelo seio coronário"),
 8: ("B2", "T4", "Ramos do arco da aorta: tronco braquiocefálico (membro superior direito e lado direito da cabeça e do pescoço), carótida comum esquerda (cabeça e pescoço) e subclávia esquerda (membro superior esquerdo)"),
 9: ("B2", "T5", "A circulação cerebral vem das artérias carótidas internas e vertebrais, que se unem no polígono de Willis"),
 10: ("B2", "T6", "Artérias da cabeça e do pescoço: carótida comum, que se divide em interna e externa, e vertebral"),
 11: ("B2", "T6", "Artérias do membro superior: do tronco braquiocefálico (direita) ou direto do arco (subclávia esquerda), seguem subclávia, axilar, braquial, radial e ulnar"),
 12: ("B2", "T5", "As artérias torácicas internas (antigas mamárias internas) são ramos das subclávias e irrigam a parede anterior do tórax"),
 14: ("B3", "T4", "Aorta torácica descendente: ramos viscerais (pericárdicas, bronquiais, esofágicas, mediastinais) e parietais (intercostais posteriores, subcostais, frênicas superiores)"),
 16: ("B3", "T4", "Aorta abdominal: frênicas inferiores, tronco celíaco (hepática comum, gástrica esquerda, esplênica), suprarrenais e mesentérica superior (intestino delgado, ceco, colo ascendente e transverso, pâncreas)"),
 17: ("B3", "T4", "Aorta abdominal: renais, gonadais (testiculares ou ováricas) e mesentérica inferior (colo transverso, descendente, sigmoide e reto)"),
 18: ("B3", "T3", "Artérias ilíacas: a externa vai ao membro inferior e a interna aos órgãos pélvicos (útero, próstata, bexiga) e à região glútea"),
 20: ("B4", "T4", "Trígono femoral: limites são o ligamento inguinal (superior), o sartório (lateral) e o adutor longo (medial); de lateral para medial contém o nervo femoral, a artéria femoral, a veia femoral e os linfonodos inguinais profundos"),
 22: ("B5", "T6", "Principais veias do membro inferior: arco venoso dorsal, dorsal do pé, tibial posterior, fibular, poplítea, femoral, safena magna, safena parva e ilíaca comum"),
 23: ("B5", "T4", "Drenagem venosa do membro inferior: veias profundas, sob a fáscia, acompanham as artérias; veias superficiais, na tela subcutânea, seguem independentes (safenas); veias perfurantes ligam as duas"),
 24: ("B5", "T3", "A safena magna sobe pela face medial e entra na veia femoral pelo hiato safeno; a safena parva sobe pela face posterior da perna, perfura a fáscia e entra na veia poplítea"),
 28: ("B6", "T6", "Veias abdominais: ilíacas comuns, renais, suprarrenais, gonadais, frênicas inferiores e hepáticas chegam à veia cava inferior; a veia porta leva sangue ao fígado"),
 29: ("B6", "T1", "O sistema porta hepático conduz o sangue venoso dos órgãos gastrointestinais e do baço para o fígado, para armazenamento de energia e detoxificação"),
 30: ("B6", "T4", "A veia porta se forma pela esplênica com as mesentéricas superior e inferior, e recebe as gástricas direita e esquerda e a cística"),
 32: ("B7", "T6", "Retorno venoso torácico: as veias torácicas internas drenam para as veias braquiocefálicas"),
 33: ("B7", "T1", "A veia ázigo forma uma via colateral entre a cava superior e a cava inferior e é tributária da cava superior: é a alternativa de drenagem do tórax, do abdome e do dorso quando a cava inferior obstrui"),
 36: ("B7", "T4", "Sistema ázigo: a ázigo recebe as intercostais posteriores direitas, a hemiázigo e a hemiázigo acessória; a hemiázigo e a hemiázigo acessória recebem as intercostais posteriores esquerdas"),
 38: ("B7", "T7", "Na síndrome da veia cava superior e na compressão da veia cava inferior, o sangue volta pelo sistema ázigo"),
 40: ("B8", "T3", "Veias do membro superior: superficiais são a cefálica, a basílica e a mediana do cotovelo; profundas são radial, ulnar, braquial e axilar"),
 42: ("B8", "T6", "Identificar as veias do membro superior em vista anterior: cefálica (lateral), basílica (medial), mediana do cotovelo, braquiais, axilar e subclávia"),
 44: ("B8", "T6", "Veias da cabeça e do pescoço: jugular interna, jugular externa e vertebral, que chegam às subclávias e braquiocefálicas"),
 45: ("B8", "T1", "Cada veia braquiocefálica se forma pela jugular interna com a subclávia, e as duas braquiocefálicas se fundem na veia cava superior"),
 46: ("B8", "T5", "O seio coronário recebe as veias do coração, corre no sulco coronário e se abre no átrio direito"),
}
itens = [{"id": f"L{n}", "fonte": "lamina", "ref": f"lâmina {n}", "arquivo": "F2", "bloco": b, "saber": s, "tipo": t, "fora": ""} for n, (b, t, s) in L.items()]
def novo(i, fonte, ref, arq, bloco, tipo, saber, fora=""):
    itens.append({"id": i, "fonte": fonte, "ref": ref, "arquivo": arq, "bloco": bloco, "saber": saber, "tipo": tipo, "fora": fora})
novo("Q0263", "prova", "q-0263", "banco", "B1", "T1", "A cavidade dorsal é contínua e a ventral é dividida pelo diafragma", "outra aula: Anatomia 01 (cavidades do corpo); a questão foi classificada nesta aula, mas cobra as cavidades")
novo("Q0359", "prova", "q-0359", "banco", "B8", "T2", "O ducto linfático direito drena o lado direito do tórax, da cabeça, do pescoço e o membro superior direito; o ducto torácico drena o resto, nasce na cisterna do quilo; ambos se abrem no ângulo das veias subclávia e jugular")
novo("PV1", "prova", "P4 composta (turma 108): assinale a incorreta sobre os grandes vasos", P4, "B2", "T3", "O tronco braquiocefálico existe só do lado direito e dá a carótida comum e a subclávia direitas; os últimos ramos da aorta são as ilíacas; as braquiocefálicas direita e esquerda formam a cava superior")
novo("RT1", "apostila", "roteiro teórico e gabarito dos exercícios", "F3", "B6", "T1", "A veia cava inferior recebe todo o sangue da cavidade abdominopélvica e dos membros inferiores, e a cava superior recebe o do tórax, dos membros superiores, da cabeça e do pescoço")
novo("RT2", "apostila", "roteiro teórico e gabarito dos exercícios", "F3", "B7", "T5", "O retorno venoso superficial do tronco drena para as veias axilares e femorais")
novo("EX1", "exercicio", "gabarito não oficial dos exercícios da aula 06", GAB, "B5", "T2", "Veias profundas do membro inferior, de baixo para cima: plantares, tibiais e fibulares, poplítea e femoral")
novo("M1", "monitoria", "Monitoria Sistema Circulatório (A): veias", MONA, "B5", "T2", "A veia femoral entra na pelve como ilíaca externa, que se une à ilíaca interna e forma a ilíaca comum; as duas ilíacas comuns formam a cava inferior")
novo("MO1", "livro", "Moore cap. 1, artérias", MOORE, "B2", "T1", "Quando um canal principal é ocluído, os canais colaterais aumentam e dão um trajeto alternativo (circulação colateral), mas levam tempo para abrir e não compensam uma oclusão súbita")
novo("MO2", "livro", "Moore cap. 1, veias", MOORE, "B5", "T1", "As veias profundas dos membros costumam se apresentar como pares de veias acompanhantes, embora sejam desenhadas como um vaso só")
novo("MO3", "livro", "Moore cap. 1, artérias terminais", MOORE, "B1", "T5", "Artérias terminais verdadeiras não se anastomosam com as vizinhas, e sua oclusão interrompe a irrigação do território (a retina é o exemplo)")
d["itens"] = itens
(H / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1)); print(len(itens), "itens")
