import json, pathlib
H = pathlib.Path(__file__).parent
# ---- estado de cada fonte (lida ou descartada com motivo)
f = json.loads((H / "fontes.json").read_text())
OUTRA = "é de outra aula de Anatomia da UC02 (busquei músculo, tendão, fáscia, alavanca, agonista, tônus: nenhum ponto desta aula)"
EST = {"F1": ("lido", ""), "F2": ("lido", ""), "F4": ("lido", ""), "F5": ("lido", ""), "F6": ("lido", ""), "F7": ("lido", ""),
       "F3": ("descartado", "material NEBLI antigo derivado do mesmo slide: confirma, nunca origina (MEMORY §3); li as partes I a III para conferir"),
       "F15": ("lido", ""), "F16": ("descartado", "segunda versão do mesmo gabarito da P3 (F15), mesmo texto"), "F17": ("lido", ""),
       "F21": ("descartado", "mesmo arquivo de F1 (lâminas, parte I) no Drive da turma"), "F22": ("descartado", "mesmo arquivo de F2 (lâminas, parte II) no Drive da turma"),
       "F29": ("descartado", "mesmo roteiro teórico de F7"), "F30": ("descartado", "mesmo roteiro prático de F6"),
       "F37": ("lido", ""), "F38": ("lido", ""), "F48": ("lido", ""),
       "F46": ("descartado", "livro sem texto extraído; a referência é o Moore"),
       "F47": ("lido", "lida só a seção do capítulo 1 sobre contração e funções dos músculos (agonista, fixador, sinergista, antagonista)")}
for a in f["arquivos"]:
    e, m = EST.get(a["id"], ("descartado", OUTRA if a["categoria"] != "prova" else "prova ou resumo de outra matéria ou sem questão desta aula (busquei músculo, tendão, fáscia, alavanca, agonista, tônus)"))
    a["estado"], a["motivo"] = e, m
f["referencia"] = {"livro": "Moore, Anatomia Orientada para a Clínica", "secao": "Cap. 1, Tecido muscular e sistema muscular (contração e funções dos músculos)"}
(H / "fontes.json").write_text(json.dumps(f, ensure_ascii=False, indent=1))
# ---- lista
d = json.loads((H / "lista.json").read_text())
d["o_que_a_aula_ensina"] = ("Os músculos como elemento ativo do aparelho locomotor: os três tipos de músculo e o que o liso faz (peristalse, esfíncteres, vasoconstrição); a composição do músculo esquelético (fáscia, ventre, tendão) com os envoltórios, retináculos, bainhas e aponeuroses; as classificações anatômicas que dão nome aos músculos; as três classes de alavanca; os tipos de contração, o tônus e as mudanças de volume da fibra; e a classificação funcional (agonista, sinergista, antagonista, fixador).")
d["onde_se_encaixa"] = "Quarta aula de Anatomia da UC02: fecha o aparelho locomotor, depois dos ossos (02) e das articulações (03), e dá o vocabulário para os músculos de cada região nas UCs seguintes."
d["o_que_lembrar"] = ("Ossos e articulações são passivos, músculo é o elemento ativo. Esquelético: estriado, voluntário, somático; cardíaco: estriado, involuntário; liso: não estriado, involuntário, visceral. O músculo se fixa ao osso pelo tendão, no periósteo, não pela fáscia. Epimísio no músculo, perimísio no fascículo, endomísio na fibra. Mais fibras, mais força; fibras mais longas, mais amplitude; peniforme é forte e de pouca amplitude. Alavanca de terceira classe é a mais comum, em desvantagem mecânica, e ganha velocidade e amplitude. Isométrica sem movimento; concêntrica encurta; excêntrica alonga. Hipertrofia é volume, hiperplasia é número.")
d["clinica_e_tema"] = False
d["blocos"] = [
 {"id": "B1", "laminas": [2, 4], "papel": "principio", "titulo": "Miologia: funções dos músculos e aparelho locomotor"},
 {"id": "B2", "laminas": [5, 10], "papel": "principio", "titulo": "Tipos de músculo e o músculo liso em ação"},
 {"id": "B3", "laminas": [11, 24], "papel": "principio", "titulo": "Músculo esquelético: composição, fáscias, tendões e aponeuroses"},
 {"id": "B4", "laminas": [25, 39], "papel": "principio", "titulo": "Classificação anatômica e nomes dos músculos"},
 {"id": "B5", "laminas": [40, 47], "papel": "principio", "titulo": "Sistema de alavancas"},
 {"id": "B6", "laminas": [48, 55], "papel": "principio", "titulo": "Inervação, tipos de contração, tônus e volume das fibras"},
 {"id": "B7", "laminas": [56, 57], "papel": "principio", "titulo": "Classificação funcional"},
]
d["laminas_sem_conteudo"] = {"1": "capa", "2": "objetivos da aula", "13": "figura das fáscias, conteúdo nas lâminas 12 e 14", "15": "figura com as fáscias, conteúdo na lâmina 16",
    "18": "figura dos compartimentos, conteúdo na lâmina 17", "25": "índice das classificações das lâminas 26 a 39", "40": "capa da parte II", "41": "pergunta de abertura da parte II",
    "42": "repete as lâminas 4 e 11 (músculo traciona o osso)", "53": "fotos de exercícios isométricos e de hipertrofia, conteúdo nas lâminas 52 e 54"}
L = {
 3: ("B1", "T5", "Miologia é o estudo dos músculos: cerca de 400, em geral em pares, 40 a 60% da massa corporal; além de mover, sustentam e protegem vísceras, movem substâncias dentro do corpo e produzem calor (termogênese)"),
 4: ("B1", "T1", "No aparelho locomotor, ossos e articulações são os elementos passivos e os músculos os ativos; os músculos mantêm as peças ósseas unidas e a postura, e podem se fixar em ossos, cartilagens, ligamentos, fáscias, pele, mucosa e órgãos"),
 5: ("B2", "T4", "Três tipos de músculo por três critérios: esquelético (estriado, voluntário, somático), cardíaco (estriado, involuntário, visceral, no coração) e liso (não estriado, involuntário, visceral, em órgãos ocos e vasos)"),
 6: ("B2", "T5", "Músculo liso: células fusiformes, pequenas, com um núcleo central, sem estrias; inervado pelo simpático e parassimpático; contração lenta, fraca, rítmica ou tônica mantida; liso visceral (vísceras ocas, pequenos vasos) e multiunitário (vias respiratórias, grandes vasos, olho, pele)"),
 7: ("B2", "T1", "Peristalse é o movimento ondulatório das camadas longitudinal e circular de músculo liso na parede de órgãos ocos (tubo digestório, tubas uterinas, ductos deferentes, ureteres)"),
 8: ("B2", "T1", "Esfíncter é a musculatura circular que controla a abertura de um orifício ou canal; em geral é liso e involuntário, e a exceção é o esfíncter de músculo esquelético, voluntário"),
 9: ("B2", "T5", "Há músculo liso na íris e no corpo ciliar (músculo esfíncter da pupila) e nos folículos pilosos (músculo eretor do pelo)"),
 10: ("B2", "T5", "Nos vasos, o músculo liso da túnica média faz a vasoconstrição, e os esfíncteres do leito capilar fazem a vasomotricidade"),
 11: ("B3", "T4", "Músculo esquelético = fáscia + ventre (porção contrátil) + tendão (porção não contrátil); a origem ou inserção proximal é o ponto fixo e a inserção distal é o ponto móvel"),
 12: ("B3", "T5", "A fáscia muscular ou profunda é tecido conjuntivo denso, organizado e sem gordura, logo abaixo da tela subcutânea, que envolve e isola as estruturas profundas"),
 14: ("B3", "T1", "A fáscia muscular reveste músculos, tendões e ossos (funde-se ao periósteo), evita o atrito entre músculos, fixa músculos da face e limita a expansão do ventre, o que ajuda o retorno venoso"),
 16: ("B3", "T4", "Envoltórios: o epimísio envolve o músculo, o perimísio o fascículo e o endomísio a fibra; a hierarquia é músculo, fascículo, fibra, miofibrila e sarcômero (unidade estrutural)"),
 17: ("B3", "T1", "Septos intermusculares são espessamentos da fáscia que dividem os músculos em compartimentos funcionais; se a pressão sobe no compartimento (síndrome compartimental tibial anterior), o tratamento é a fasciotomia"),
 19: ("B3", "T6", "Retináculos são espessamentos transversais da fáscia muscular que retêm os tendões no lugar durante o movimento (retináculos dos extensores na mão, dos flexores no pé)"),
 20: ("B3", "T5", "A fáscia subserosa, com tecido adiposo variável, fica entre a parede musculoesquelética e as serosas: endotorácica, endoabdominal e endopélvica"),
 21: ("B3", "T5", "Tendões: cordas ou lâminas de conjuntivo denso modelado (colágeno), inextensíveis, pouco vascularizados (brancos), inseridos no osso pelo periósteo, com o órgão tendinoso de Golgi; junção miotendínea e junção osteotendínea"),
 22: ("B3", "T1", "A bainha sinovial tendínea é uma bolsa tubular que envolve o tendão nos túneis fibro-ósseos de articulações de grande movimentação"),
 23: ("B3", "T6", "Aponeuroses são tendões laminares que distribuem a força e inserem músculo em osso ou em outro músculo: abdominal, toracolombar, epicraniana, palmar e plantar"),
 24: ("B3", "T5", "Os músculos da mímica se inserem na pele, na aponeurose epicraniana, em outros músculos ou em ossos, e por isso produzem as expressões faciais"),
 26: ("B4", "T4", "Padrão fascículo × tendão: paralelo, fusiforme (ventre que se afila para os tendões), circular (esfíncteres) e triangular ou convergente (ampla área que converge num tendão)"),
 27: ("B4", "T4", "Peniforme: fascículos curtos e oblíquos ao tendão; semipeniforme ou unipenado (um lado do tendão), peniforme ou bipenado (dois lados) e multipeniforme (muitos tendões); muitos fascículos dão mais força e menor amplitude"),
 28: ("B4", "T1", "A força depende da área transversal do ventre (número de fibras) e a amplitude do movimento depende do comprimento das fibras; o arranjo dos fascículos ajusta força e amplitude"),
 29: ("B4", "T4", "Pelo número de ventres: digástrico (dois, com tendão intermediário) e poligástrico (vários, como o reto do abdome)"),
 30: ("B4", "T4", "Pelo número de tendões de origem: bíceps (duas), tríceps (três) e quadríceps (quatro)"),
 31: ("B4", "T4", "Pelo número de tendões de inserção: bicaudado (duas) e policaudado (três ou quatro, como o extensor longo dos dedos)"),
 32: ("B4", "T5", "Nome pela origem e inserção: esternocleidomastóideo (do esterno e da clavícula ao processo mastoide)"),
 33: ("B4", "T4", "Nomes pelo formato: deltoide (triangular), trapézio, serrátil (serrilhado), romboide (losango), orbicular (circular), pectíneo (pente), piriforme (pera), platisma (plano), quadrado, grácil (fino), esplênio (faixa), redondo (espesso)"),
 34: ("B4", "T4", "Nomes pelo tamanho: máximo e mínimo, longo e curto, latíssimo (o mais largo), longuíssimo (o mais longo), magno (grande), maior e menor, vasto (imenso)"),
 35: ("B4", "T4", "Nomes pela direção dos fascículos em relação à linha mediana: reto (paralelo), transverso (perpendicular) e oblíquo (diagonal), como na musculatura abdominal"),
 36: ("B4", "T3", "Musculatura intrínseca tem origem e inserção na mesma região; a extrínseca se origina numa região e se insere em outra, atuando no segmento distal"),
 37: ("B4", "T5", "Nome pela localização: temporal (sobre o osso temporal), subescapular, infraespinal e supraespinal (manguito rotador)"),
 38: ("B4", "T4", "Nomes pela ação: flexor, extensor, abdutor, adutor, levantador, abaixador, supinador, pronador, tensor (enrijece), rotador e constritor (reduz órgãos ou passagens)"),
 39: ("B4", "T4", "Pelo cruzamento de articulações: monoarticular, biarticular e triarticular; a maioria dos músculos cruza ao menos uma articulação"),
 43: ("B5", "T1", "Alavanca é uma estrutura rígida que gira em torno de um eixo sob duas forças: a força (contração muscular) e a resistência ou carga (peso da parte do corpo); no corpo, o eixo é a articulação"),
 44: ("B5", "T4", "Três classes de alavanca pela posição relativa de eixo, força e carga: na primeira o eixo fica no meio, na segunda a carga, na terceira a força; a distância entre eles decide se há vantagem (pouca força) ou desvantagem mecânica (muita força)"),
 45: ("B5", "T5", "Alavanca de primeira classe: articulação atlanto-occipital, com os músculos suboccipitais (força) equilibrando o peso anterior do crânio (carga) na extensão"),
 46: ("B5", "T5", "Alavanca de segunda classe: ficar na ponta dos pés, com eixo na metatarsofalângica, carga no peso do corpo e força do tríceps sural; opera em vantagem mecânica (mais força, menos velocidade e amplitude)"),
 47: ("B5", "T5", "Alavanca de terceira classe: flexão do cotovelo pelo bíceps braquial contra o peso do antebraço; é a mais comum no corpo, em desvantagem mecânica, e ganha velocidade e amplitude"),
 48: ("B6", "T5", "A unidade motora (funcional) é o neurônio motor mais as fibras musculares que ele inerva, na junção neuromuscular; a inervação do esquelético é somática, voluntária ou reflexa"),
 49: ("B6", "T5", "Contração reflexa é a atividade automática, involuntária, do músculo esquelético: reflexo miotático e movimentos respiratórios do diafragma"),
 50: ("B6", "T1", "Contração tônica (tônus): no indivíduo consciente o músculo fica levemente contraído, sem movimento nem resistência ativa, dando firmeza, estabilizando articulações e mantendo a postura; some na inconsciência (sono, anestesia geral) e na lesão do nervo (paralisia)"),
 51: ("B6", "T3", "Hipotonia dá flacidez (paralisia flácida) e hipertonia dá rigidez ou espasticidade, com aumento dos reflexos (paralisia espástica); vêm de distúrbios do sistema nervoso ou do equilíbrio de sódio e cálcio"),
 52: ("B6", "T4", "Contração fásica: isométrica (força sem encurtamento, sem movimento, músculos fixadores), isotônica concêntrica (força com encurtamento, o agonista faz o movimento) e isotônica excêntrica (força no alongamento, desacelera o movimento)"),
 54: ("B6", "T3", "Hipertrofia é o aumento do volume das fibras (mais miofibrilas, mitocôndrias e retículo sarcoplasmático), e exige frequência e carga; hiperplasia é o aumento do número de fibras, do desenvolvimento"),
 55: ("B6", "T3", "Atrofia muscular é patológica (desnervação) ou por desuso (reversível); sarcopenia é a perda de massa e de fibras pelo envelhecimento, com aumento de tecido adiposo"),
 56: ("B7", "T4", "Classificação funcional: agonista (principal responsável pelo movimento), sinergista (complementa o agonista e estabiliza articulações intermediárias), antagonista (opõe-se à ação) e fixador (estabiliza a origem do agonista)"),
 57: ("B7", "T5", "Os músculos se coordenam em pares opostos nas articulações: em geral flexores anteriores e extensores posteriores"),
}
itens = [{"id": f"L{n}", "fonte": "lamina", "ref": f"lâmina {n}", "arquivo": "F1" if n < 40 else "F2", "bloco": b, "saber": s, "tipo": t, "fora": ""} for n, (b, t, s) in L.items()]
def novo(i, fonte, ref, arq, bloco, tipo, saber, fora=""):
    itens.append({"id": i, "fonte": fonte, "ref": ref, "arquivo": arq, "bloco": bloco, "saber": saber, "tipo": tipo, "fora": fora})
novo("Q0207", "prova", "q-0207", "banco", "B7", "T1", "Considerando o eixo longitudinal e o plano transverso, o movimento é a rotação interna e externa", "outra aula: Anatomia 03 Articulações (movimentos, planos e eixos; card au-mv-eixos); a questão foi classificada nesta aula, mas cobra movimento articular")
novo("Q0208", "prova", "q-0208", "banco", "B3", "T1", "Os músculos se fixam aos ossos pelos tendões, não pela fáscia muscular; a inserção proximal fica na peça óssea imóvel e a distal na peça móvel")
novo("Q0209", "prova", "q-0209", "banco", "B5", "T2", "Na alavanca anatômica, os ligamentos conectam os ossos, a articulação é o local do movimento e os músculos se inserem nos ossos pelos tendões, no periósteo")
novo("Q0210", "prova", "q-0210", "banco", "B7", "T1", "Os músculos esqueléticos se dispõem em pares opostos nas articulações: o agonista se contrai para produzir a ação e o antagonista se opõe e permite o movimento contrário")
novo("PV1", "prova", "P3 composta (turma 108), verdadeiro ou falso", "F17", "B3", "T4", "Pegadinha de prova: trocar os envoltórios; o certo é epimísio no músculo inteiro, perimísio no feixe de fibras e endomísio em cada fibra")
novo("PV2", "prova", "gabarito comentado da P3, item 7", "F15", "B3", "T1", "O tendão se prende ao periósteo do osso (resposta dada como a mais correta)")
novo("RP1", "apostila", "roteiro prático, mesa 1", "F6", "B4", "T6", "Identificar pelo formato: orbiculares da boca e do olho, quadrado, trapézio e deltoide")
novo("RP2", "apostila", "roteiro prático, mesas 2 e 3", "F6", "B3", "T6", "Identificar os retináculos da mão e do pé e as aponeuroses epicraniana, palmar e plantar")
novo("RP3", "apostila", "roteiro prático, mesas 4 e 7", "F6", "B4", "T6", "Identificar policaudados (extensores e flexores dos dedos) e, pela origem, bíceps braquial, tríceps sural e quadríceps")
novo("RP4", "apostila", "roteiro prático, mesa 5", "F6", "B4", "T6", "Identificar pela orientação o reto do abdome, o oblíquo e o transverso, e pelo número de ventres o digástrico e o reto do abdome (poligástrico)")
novo("RP5", "apostila", "roteiro prático, mesa 6", "F6", "B4", "T6", "Identificar pela localização o temporal, o ilíaco e o subescapular")
novo("RP6", "apostila", "roteiro prático, mesa 8", "F6", "B4", "T6", "Identificar pelo tamanho os glúteos máximo, médio e mínimo e os adutores magno, longo e curto")
novo("RP7", "apostila", "roteiro prático, mesa 9", "F6", "B4", "T6", "Identificar os peniformes: extensor longo dos dedos (unipenado), reto femoral (bipenado) e deltoide (multipenado)")
novo("M1", "monitoria", "Monitoria Músculos (A)", "F37", "B2", "T5", "A fibra do músculo esquelético é multinucleada; o cardíaco tem células unidas por discos intercalares e contração rítmica, vigorosa e rápida")
novo("M2", "monitoria", "Monitoria Músculos (B), tipos de contração", "F38", "B6", "T3", "Na concêntrica a tensão do músculo supera a resistência, na excêntrica é menor que a resistência e na isométrica as duas se igualam")
novo("M3", "monitoria", "Monitoria Músculos (B), funções", "F38", "B7", "T5", "Na flexão do cotovelo, o braquial é o agonista, o bíceps braquial o sinergista e o tríceps braquial o antagonista")
novo("M4", "monitoria", "Monitoria Músculos (B), fibras e miostatina", "F38", "B6", "T5", "Tipos de fibra (I, IIA, IIB), miostatina e sarcômero", "histologia e fisiologia do músculo, que a aula de Anatomia não deu: Histologia e Fisiologia")
novo("MO1", "livro", "Moore cap. 1, contração e funções dos músculos", "F47", "B7", "T1", "Músculos puxam e nunca empurram; o fixador estabiliza as partes proximais por contração isométrica; enquanto o agonista se contrai concentricamente, o antagonista relaxa de forma progressiva (contração excêntrica)")
novo("MM1", "resumo", "mapa mental, parte 1", "F4", "B5", "T1", "A alavanca de primeira classe é a única que pode operar em vantagem ou em desvantagem mecânica, conforme a posição do eixo; a força do músculo depende do número de unidades motoras recrutadas")
novo("MM2", "resumo", "mapa mental, parte 2", "F5", "B4", "T5", "Exemplos pelo cruzamento articular: o sartório e o reto femoral cruzam o quadril e o joelho (biarticulares); no biarticular, a ação numa articulação depende da posição da outra")
novo("RT1", "apostila", "roteiro teórico", "F7", "B3", "T3", "Tipos de tendão: em corda (tendão propriamente dito) e em lâmina (aponeurose)")
novo("MO2", "livro", "Moore cap. 1, contração dos músculos", "F47", "B3", "T1", "A origem costuma ser a extremidade proximal e fixa e a inserção a distal e móvel, mas alguns músculos agem nas duas direções (na flexão de braços no solo a mão fica fixa e o tronco se move)")
novo("MO3", "livro", "Moore cap. 1, funções dos músculos", "F47", "B7", "T1", "O mesmo músculo pode agir como agonista, antagonista, sinergista ou fixador em situações diferentes")
d["itens"] = itens
(H / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1)); print(len(itens), "itens")
