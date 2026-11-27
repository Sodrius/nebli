import json, pathlib
H = pathlib.Path(__file__).parent
d = json.loads((H / "lista.json").read_text())
d["o_que_a_aula_ensina"] = ("A linguagem com que a anatomia descreve o corpo: as formas de estudar anatomia, a terminologia anatômica (descritiva, sem epônimos, com abreviações), a posição anatômica padrão e os decúbitos, os conceitos de normal, variação, anomalia e monstruosidade com os fatores de variação e os biotipos, os princípios de construção do corpo (antimeria, metameria, paquimeria, estratimeria), os planos de delimitação e de secção, os cortes, as direções, os três eixos, os termos de relação (intermédio × médio) e de lateralidade, as regiões e partes do corpo e as cavidades dorsal e ventral com suas subdivisões.")
d["onde_se_encaixa"] = "Primeira aula de Anatomia da UC02: dá o vocabulário usado em ossos, articulações (movimento = plano + eixo), músculos e circulatório, e em toda a anatomia das UCs seguintes (UC07, UC08)."
d["o_que_lembrar"] = ("Posição anatômica: em pé, palmas para a frente, pés paralelos. Mediano divide em direita e esquerda, frontal em anterior e posterior, transverso em superior e inferior; sagitais são paralelos ao mediano. Eixo longitudinal (altura), ântero-posterior ou sagital (profundidade), látero-lateral ou transversal (largura). Intermédio para superficial/profundo, lateral/medial, interno/externo; médio para anterior/posterior, superior/inferior, proximal/distal. Variação não prejudica a função, anomalia prejudica e é compatível com a vida, monstruosidade é incompatível. Cavidade dorsal contínua (craniana + canal vertebral), ventral descontínua pelo diafragma (torácica e abdominopélvica).")
d["clinica_e_tema"] = False
d["blocos"] = [
 {"id": "B1", "laminas": [2, 12], "papel": "principio", "titulo": "O que é anatomia e as formas de estudá-la"},
 {"id": "B2", "laminas": [13, 16], "papel": "principio", "titulo": "Terminologia anatômica: descritiva, epônimos, abreviações"},
 {"id": "B3", "laminas": [17, 18], "papel": "principio", "titulo": "Posição anatômica padrão e decúbitos"},
 {"id": "B4", "laminas": [19, 26], "papel": "principio", "titulo": "Normal, variação, anomalia, monstruosidade; fatores de variação e biotipos"},
 {"id": "B5", "laminas": [27, 28], "papel": "principio", "titulo": "Princípios gerais de construção corpórea"},
 {"id": "B6", "laminas": [29, 35], "papel": "principio", "titulo": "Planos de delimitação, planos de secção e cortes"},
 {"id": "B7", "laminas": [36, 37], "papel": "principio", "titulo": "Direções e eixos anatômicos"},
 {"id": "B8", "laminas": [38, 46], "papel": "principio", "titulo": "Termos de relação (intermédio e médio) e de lateralidade"},
 {"id": "B9", "laminas": [47, 47], "papel": "principio", "titulo": "Regiões anatômicas e partes do corpo"},
 {"id": "B10", "laminas": [48, 63], "papel": "principio", "titulo": "Cavidades do corpo"},
]
d["laminas_sem_conteudo"] = {"1": "capa", "2": "objetivos da aula (roteiro, sem conteúdo próprio)", "45": "quadro-resumo dos pares já ensinados nas lâminas 38 a 44",
                             "23": "pintura Operários ilustrando etnia, sem conteúdo anatômico próprio", "52": "figura de transição que repete a divisão torácica × abdominopélvica da lâmina 51"}
L = {
 3: ("B1", "T5", "Anatomia vem do grego ana (de alto a baixo) + tome (corte) e estuda as estruturas e a relação entre elas; desde o século XVII baseia-se na dissecação (dis: separação; secção: cortar) de cadáveres"),
 4: ("B1", "T4", "A anatomia macroscópica se liga às subdisciplinas microscópicas e do desenvolvimento: histologia, biologia celular, embriologia e biologia evolutiva"),
 5: ("B1", "T4", "Sete formas de estudar anatomia: de superfície, topográfica (regional), seccional, sistêmica (descritiva), radiográfica, patológica e clínica (aplicada)"),
 6: ("B1", "T5", "Anatomia de superfície usa pontos de referência superficiais, por visualização e palpação, para compreender as relações da anatomia interna e profunda"),
 7: ("B1", "T5", "Anatomia seccional estuda a estrutura interna e as relações do corpo pela observação de cortes"),
 8: ("B1", "T3", "Anatomia topográfica (regional) estuda regiões ou segmentos do corpo (cabeça e pescoço, face, cavidade nasal), em contraste com a sistêmica"),
 9: ("B1", "T3", "Anatomia sistêmica estuda estruturas de sistemas funcionalmente relacionados; o aparelho locomotor reúne os sistemas esquelético, articular e muscular, e o circulatório reúne cardiovascular e linfático"),
 10: ("B1", "T5", "Anatomia radiográfica vê as estruturas internas por técnicas de imagem (radiografia, TC, RM, ultrassonografia) e endoscópicas"),
 11: ("B1", "T4", "Anatomia clínica (aplicada): o exame físico junta anatomia topográfica e de superfície e usa palpação (toque), ausculta (escuta com instrumento, ex. estetoscópio) e percussão (bater de leve e ouvir o eco)"),
 12: ("B1", "T3", "Anatomia patológica estuda alterações estruturais macro e microscópicas associadas a doenças, e não se confunde com a anatomia clínica"),
 13: ("B2", "T5", "A Terminologia Anatomica (FIPAT/IFAA, 1998; 2ª edição 2019) é a nomenclatura internacional oficial, ao lado das terminologias histológica, embriológica e neuroanatômica"),
 14: ("B2", "T4", "A terminologia é em latim, traduzida para cada língua, e descritiva: os nomes indicam formato (piriforme), tamanho (latíssimo do dorso), localização (temporal) ou função (adutor magno)"),
 15: ("B2", "T3", "Epônimos (nomes de pessoas: trompa de Eustáquio, ângulo de Louis) são da terminologia clínica e foram removidos da anatômica (tuba auditiva, ângulo do esterno); os termos caíram de cerca de 20.000 para 5.000"),
 16: ("B2", "T5", "Abreviações anatômicas: singular com uma letra e plural com a letra dobrada (m./mm., a./aa., v./vv., n./nn., r./rr., lig./ligg.)"),
 17: ("B3", "T4", "Posição anatômica padrão: em pé (ortostática), cabeça, olhar e dedos dos pés para a frente, membros superiores ao lado do corpo com as palmas para a frente (polegares laterais, antebraços supinados), membros inferiores próximos com os pés paralelos"),
 18: ("B3", "T4", "Posições cirúrgicas: decúbito dorsal (supina), decúbito ventral (prona), decúbito lateral direito e esquerdo, posição de Fowler e de Trendelenburg"),
 19: ("B4", "T3", "Normal é o que está presente na maioria das pessoas (dado estatístico: mãos com 5 dedos); variação anatômica difere do normal sem prejuízo funcional (músculo fibular terceiro)"),
 20: ("B4", "T3", "Anomalia difere do normal com prejuízo da função, mas é compatível com a vida; monstruosidade traz prejuízo incompatível com a vida (ex. anencefalia)"),
 21: ("B4", "T4", "Fatores de variação anatômica: idade (quantidade e tamanho dos ossos ao longo da vida), sexo, etnia, evolução e biotipo"),
 22: ("B4", "T5", "Sexo como fator de variação: a pelve feminina tem abertura superior circular e ângulo subpúbico maior (80–85°) que a masculina (50–60°, abertura em forma de coração)"),
 24: ("B4", "T5", "Evolução como fator de variação anatômica entre populações e ao longo da linhagem humana"),
 25: ("B4", "T4", "Biotipo pela altura: brevilíneo (baixo, pescoço e membros curtos, tórax de grande diâmetro ântero-posterior), normolíneo (intermediário) e longilíneo (alto, magro, pescoço e membros longos, tórax achatado)"),
 26: ("B4", "T4", "Biotipo pela composição corporal: ectomorfo (ossatura pequena, metabolismo acelerado), mesomorfo (ossatura grande, musculoso, cintura estreita) e endomorfo (facilidade para engordar, ombros e cintura largos)"),
 27: ("B5", "T4", "Princípios de construção: antimeria (plano mediano divide em antímeros direito e esquerdo, semelhantes mas não simétricos), metameria (segmentos transversais sucessivos, os metâmeros) e paquimeria (tubo dorsal neural com cavidade craniana e canal vertebral, e tubo ventral visceral)"),
 28: ("B5", "T2", "Estratimeria (estratigrafia): o corpo é construído em camadas, da superfície para a profundidade: pele, tela subcutânea, fáscia muscular, músculo, osso"),
 29: ("B6", "T4", "Planos de delimitação são seis limites tangentes ao corpo: superior (cranial) e inferior (caudal), anterior (ventral) e posterior (dorsal), laterais direito e esquerdo"),
 30: ("B6", "T5", "Posições intermediárias combinam dois termos (superolateral, inferomedial, inferolateral), como nos pontos de injeção do joelho"),
 31: ("B6", "T4", "Planos de secção são quatro planos imaginários que cruzam o corpo na posição anatômica: mediano, sagital, frontal (coronal) e transverso"),
 32: ("B6", "T3", "Plano mediano: vertical, passa pela linha mediana e divide o corpo em metades direita e esquerda; planos sagitais (paramedianos) são verticais e paralelos ao mediano"),
 33: ("B6", "T3", "Plano frontal (coronal): vertical, em ângulo reto com o mediano, divide em anterior e posterior; plano transverso: horizontal, em ângulo reto com mediano e frontal, divide em superior e inferior"),
 34: ("B6", "T4", "Cortes: longitudinal (paralelo ao eixo longitudinal do corpo ou da parte), transverso (perpendicular ao eixo longitudinal) e oblíquo (fora de qualquer plano anatômico)"),
 35: ("B6", "T5", "Na mão o plano mediano passa pelo dedo III e no pé pelo dedo II; como o eixo longitudinal do pé é horizontal, o corte transverso do pé está no plano frontal (coronal)"),
 36: ("B7", "T4", "Direções em pares: superior/inferior, cranial/caudal (cabeça × pés ou cóccix), rostral (em direção ao rosto), anterior/posterior, medial/lateral, proximal/distal, palmar/dorsal na mão e plantar/dorsal no pé"),
 37: ("B7", "T4", "Três eixos: longitudinal (vertical, súpero-inferior), ântero-posterior (sagital, de profundidade) e látero-lateral (transversal ou horizontal, de largura)"),
 38: ("B8", "T3", "Estrutura mediana está sobre a linha mediana e medial é a mais próxima dela; a estrutura situada entre duas outras recebe o nome de média ou intermédia conforme o par"),
 39: ("B8", "T4", "Intermédio é o termo do meio nos pares superficial/profundo (camadas em relação à pele, independente dos planos: gastrocnêmio, sóleo, tibial posterior) e lateral/medial (aproximação do plano mediano)"),
 40: ("B8", "T5", "Lateral/intermédio/medial nomeia estruturas em série: vastos lateral, intermédio e medial do quadríceps; cuneiformes lateral, intermédio e medial do tarso"),
 41: ("B8", "T3", "Interno/intermédio/externo refere-se a uma mesma estrutura, órgão ou cavidade, ou à pele como camada mais externa (óstio interno × externo da uretra; endocárdio, miocárdio, epicárdio)"),
 42: ("B8", "T4", "Médio é o termo do meio nos pares anterior/posterior (eixo ântero-posterior: veia cava inferior, esôfago, aorta) e superior/inferior (eixo longitudinal: cavidade craniana, nasal, oral)"),
 43: ("B8", "T3", "Nos membros: proximal é mais perto da raiz do membro (em direção ao tronco), distal mais longe, e médio fica entre os dois (falanges proximal, média e distal)"),
 44: ("B8", "T3", "Lateralidade, sempre em relação à linha mediana: bilateral (com correspondente do outro lado: pulmões, rins) × unilateral (única: fígado, baço); ipsilateral (mesmo lado) × contralateral (lado oposto)"),
 46: ("B8", "T6", "No encéfalo: plano frontal e plano mediano dão cortes longitudinais, plano transverso dá corte transverso; cranial, caudal e rostral descrevem relações (lobo frontal é rostral ao cerebelo; cerebelo é caudal ao lobo parietal)"),
 47: ("B9", "T4", "Três regiões (cabeça e pescoço, tronco, membros) e oito partes principais do corpo: cabeça, pescoço, tórax, dorso, abdome, pelve/períneo, membro superior e membro inferior; no membro inferior, regiões glútea, femoral, genicular, crural, talocrural e do pé"),
 48: ("B10", "T1", "As cavidades do corpo protegem, separam e sustentam os órgãos internos e são delimitadas por ossos, músculos e ligamentos"),
 49: ("B10", "T3", "A cavidade dorsal é contínua, com tecidos comuns (meninges e líquido cerebrospinal), ao contrário da ventral"),
 50: ("B10", "T4", "Cavidade dorsal: cavidade craniana (ossos do crânio, encéfalo) e canal vertebral (coluna vertebral, medula espinal e início dos nervos espinais)"),
 51: ("B10", "T1", "A cavidade ventral contém as vísceras e é descontínua porque o músculo diafragma a separa em torácica e abdominopélvica"),
 53: ("B10", "T4", "A cavidade torácica compreende a caixa torácica, as cavidades pleurais, o mediastino e a cavidade do pericárdio"),
 54: ("B10", "T4", "Caixa torácica: esterno, costelas, vértebras torácicas, musculatura torácica e músculo diafragma"),
 55: ("B10", "T5", "Cavidades pleurais contêm os pulmões e as pleuras"),
 56: ("B10", "T4", "Mediastino contém os grandes vasos, o esôfago, a traqueia, o timo e a cavidade do pericárdio"),
 57: ("B10", "T5", "A cavidade do pericárdio contém o pericárdio e o coração"),
 58: ("B10", "T6", "O músculo diafragma tem o centro tendíneo e três passagens: forame da veia cava, hiato esofágico e hiato aórtico"),
 59: ("B10", "T4", "A cavidade abdominopélvica é contínua (abdominal + pélvica) e limitada pelo diafragma, musculatura abdominal, coluna lombar, ligamento inguinal e ossos da pelve"),
 60: ("B10", "T3", "Cavidade abdominal: rins, suprarrenais, estômago, baço, fígado, vesícula biliar, pâncreas, intestino delgado, maior parte do grosso e peritônio; cavidade pélvica: bexiga, parte do intestino grosso e órgãos reprodutores internos"),
 61: ("B10", "T5", "A cavidade abdominal é delimitada pela musculatura abdominal ântero-lateral e pela musculatura profunda posterior, não só anteriormente"),
 62: ("B10", "T5", "A cavidade pélvica é delimitada pela pelve óssea e fechada inferiormente pelo assoalho pélvico (períneo)"),
 63: ("B10", "T5", "A pelve óssea (abertura superior da pelve, pelve verdadeira) marca o limite virtual entre a cavidade abdominal e a pélvica"),
}
itens = []
for i in d["itens"]:
    if i["id"].startswith("L"):
        n = int(i["ref"])
        if str(n) in d["laminas_sem_conteudo"]:
            continue
        b, t, s = L[n]
        i.update(bloco=b, tipo=t, saber=s, arquivo="F2"); itens.append(i)
Q = {
 "Q0199": ("B7", "T3", "Pares de opostos: palmar/dorsal, distal/proximal, contralateral/ipsilateral, superficial/profundo; rostral e plantar não formam par (rostral opõe-se a caudal, plantar a dorsal)"),
 "Q0200": ("B6", "T6", "Reconhecer na figura numerada os planos coronal, sagital mediano e transverso e os eixos longitudinal, transverso e sagital"),
 "Q0201": ("B1", "T3", "A definição 'alterações estruturais associadas a doenças' é da anatomia patológica, não da clínica; divisão do abdome em quadrantes é exemplo de anatomia de superfície"),
 "Q0262": ("B6", "T4", "O conjunto correto de planos e eixos de referência é: plano coronal, plano sagital mediano, plano transverso, eixo longitudinal, eixo transversal e eixo sagital (P2 2023)"),
}
for i in d["itens"]:
    if i["id"] in Q:
        b, t, s = Q[i["id"]]; i.update(bloco=b, tipo=t, saber=s); itens.append(i)
def novo(id, fonte, ref, arq, b, t, s, fora=""):
    itens.append({"id": id, "fonte": fonte, "ref": ref, "arquivo": arq, "bloco": b, "saber": s, "tipo": t, "fora": fora})
novo("P23-1", "prova", "P2 Anatomia 2023, cavidades (incorreta 1)", "F6", "B10", "T3", "Falso: 'a cavidade dorsal é descontínua e a ventral é contínua'; a dorsal é contínua e a ventral descontínua pelo diafragma; cavidade craniana e canal vertebral são contínuos e delimitados por ossos")
novo("P23-2", "prova", "P2 Anatomia 2023, cavidades (incorreta 2)", "F6", "B10", "T3", "Falso: 'a cavidade abdominal é delimitada por musculatura apenas anteriormente'; verdadeiros: a pélvica é delimitada inferiormente pelo períneo e a torácica subdivide-se em cavidades pleurais, do pericárdio e mediastino")
novo("P23-3", "prova", "P2 Anatomia 2023, cavidades", "F6", "B10", "T5", "A cavidade abdominopélvica é subdividida em abdominal e pélvica pela delimitação da pelve verdadeira")
novo("P23-4", "prova", "P2 Anatomia 2023, figura de relações", "F6", "B8", "T6", "Aplicar numa figura os termos intermédia (entre anterior e posterior de um par lateral/medial), ipsilateral, bilateral e unilateral")
novo("P3-1", "prova", "P3 composta turma 108, p. 10", "F12", "B7", "T1", "Rotação interna/externa ocorre em torno do eixo longitudinal, no plano transverso", fora="outra aula: Anatomia 03 Articulações (movimentos por plano e eixo)")
novo("P4-1", "prova", "P4 Anatomia v2, p. 2", "F13", "B10", "T5", "O sistema nervoso central (encéfalo e medula espinal) fica na cavidade craniana e no canal vertebral", fora="outra aula: UC07 Anatomia 01 (divisões do sistema nervoso); a localização nas cavidades está coberta pelo item L50")
novo("R1", "exercicio", "Roteiro de estudo teórico, Aula 1", "F17", "B10", "T4", "Pelo princípio de paquimeria há duas cavidades: dorsal (contínua) e ventral (descontínua); o diafragma separa a torácica da abdominopélvica")
novo("R2", "exercicio", "Roteiro de estudo teórico, Aula 1", "F17", "B10", "T5", "O osso importante para a delimitação virtual entre cavidade abdominal e pélvica é o osso do quadril (pelve óssea)")
novo("R3", "exercicio", "Roteiro de estudo teórico, Aula 1", "F17", "B8", "T4", "Reunir os termos de relação pelo critério: superfície/pele, aproximação do plano mediano, mesma estrutura ou cavidade, eixo ântero-posterior, eixo longitudinal")
novo("M1", "monitoria", "Monitoria A, p. 2", "F35", "B4", "T5", "Exemplos dos fatores de variação: sexo (formato e ângulos da pelve), etnia (cor da pele, formato do rosto), evolução (maior capacidade pulmonar em altitude), biotipo (distribuição de músculo e gordura)")
novo("M2", "monitoria", "Monitoria A, p. 4", "F35", "B7", "T3", "Medial e lateral dependem da referência: a linha mediana do corpo ou a de um órgão, membro ou estrutura; proximal é em direção à raiz da estrutura")
novo("M3", "monitoria", "Monitoria A, p. 3", "F35", "B5", "T5", "Os antímeros direito e esquerdo são semelhantes, mas não simétricos, porque os órgãos não têm correspondência exata")
novo("M4", "monitoria", "Monitoria B, p. 2", "F36", "B4", "T5", "As veias são as estruturas que mais variam e os nervos, as que menos variam")
novo("M5", "monitoria", "Monitoria B, p. 6–7", "F36", "B5", "T5", "Antimeria e metameria são mais evidentes no início do desenvolvimento embrionário")
novo("MO1", "livro", "Moore cap. 1, planos anatômicos", "F41", "B6", "T3", "Linha mediana não é sinônimo de plano mediano; 'parassagital' é desnecessário, pois todo plano paralelo ao mediano é sagital; paramediano é o sagital próximo ao mediano")
novo("MO2", "livro", "Moore cap. 1, planos anatômicos", "F41", "B6", "T5", "Os radiologistas chamam os planos transversos de transaxiais ou axiais")
novo("MO3", "livro", "Moore cap. 1, termos de relação", "F41", "B7", "T5", "O polegar é lateral aos outros dedos e o dedo mínimo é medial, porque na posição anatômica as palmas estão voltadas para a frente")
novo("MO4", "livro", "Moore cap. 1, termos de relação", "F41", "B7", "T5", "Superior refere-se ao vértice (ponto mais alto do crânio); dorso é a face superior de partes que se salientam anteriormente (pé, língua, nariz) e a face posterior da mão")
novo("MO5", "livro", "Moore cap. 1, posição anatômica", "F41", "B3", "T1", "Todas as descrições usam a posição anatômica, mesmo com o paciente deitado, para não haver ambiguidade")
novo("MO6", "livro", "Moore cap. 1, termos de movimento", "F41", "B7", "T4", "Flexão/extensão ocorrem em planos sagitais em torno de eixo transverso; abdução/adução em plano frontal em torno de eixo ântero-posterior; rotação em torno do eixo longitudinal", fora="outra aula: Anatomia 03 Articulações (as lâminas desta aula não trazem movimentos; o material preparatório de movimentos é da aula 03)")
d["itens"] = itens
(H / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(len(itens), "itens")
