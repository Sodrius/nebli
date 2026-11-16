import json, pathlib
H = pathlib.Path(__file__).parent
d = json.loads((H / "lista.json").read_text())
d["o_que_a_aula_ensina"] = ("As articulações como união entre os ossos: a classificação estrutural (fibrosa, cartilagínea, sinovial) e a funcional (sinartrose, anfiartrose, diartrose); os tipos de articulação fibrosa (suturas e seus formatos, sindesmose, gonfose, membrana interóssea) e cartilagínea (sincondrose, sínfise), com a sinostose; a estrutura da articulação sinovial e seus elementos acessórios (ligamentos, discos, meniscos, lábios, bolsas); os seis tipos de articulação sinovial pelo formato, número de eixos e movimentos; a vascularização e a inervação (lei de Hilton); e os termos de movimento com o plano e o eixo de cada um.")
d["onde_se_encaixa"] = "Terceira aula de Anatomia da UC02: usa planos e eixos (aula 01) e os ossos (aula 02) para explicar o movimento, e prepara a aula de músculos (04), que move essas articulações."
d["o_que_lembrar"] = ("Mais mobilidade, menos estabilidade. Fibrosa = tecido denso; cartilagínea = cartilagem hialina (sincondrose, primária, imóvel) ou fibrocartilagem (sínfise, secundária, linha mediana); sinovial = cavidade com líquido dentro de uma cápsula. Gonfoses, suturas e sindesmoses são fibrosas. Cápsula: membrana fibrosa por fora, sinovial por dentro, que produz o líquido; cartilagem articular é avascular e sem nervos, nutrida pelo líquido sinovial. Discos e meniscos amortecem. Plana não axial; gínglimo e trocóidea uniaxiais; elipsóidea e selar biaxiais; esferóidea triaxial. Flexão/extensão: plano sagital, eixo látero-lateral; abdução/adução: plano frontal, eixo ântero-posterior; rotação: plano transverso, eixo longitudinal.")
d["clinica_e_tema"] = False
d["blocos"] = [
 {"id": "B1", "laminas": [2, 8], "papel": "principio", "titulo": "Artrologia e as duas classificações das articulações"},
 {"id": "B2", "laminas": [9, 20], "papel": "principio", "titulo": "Articulações fibrosas: suturas, sindesmose, gonfose, membrana interóssea"},
 {"id": "B3", "laminas": [21, 25], "papel": "principio", "titulo": "Articulações cartilagíneas: sincondrose e sínfise"},
 {"id": "B4", "laminas": [26, 29], "papel": "principio", "titulo": "Vascularização e inervação das articulações fibrosas e cartilagíneas; lei de Hilton"},
 {"id": "B5", "laminas": [30, 41], "papel": "principio", "titulo": "Articulação sinovial: estrutura, vascularização e elementos acessórios"},
 {"id": "B6", "laminas": [42, 50], "papel": "principio", "titulo": "Tipos de articulação sinovial"},
 {"id": "B7", "laminas": [51, 51], "papel": "exemplo", "titulo": "Entorse", "ilustra": "B5"},
]
d["laminas_sem_conteudo"] = {"1": "capa", "2": "objetivos da aula", "17": "figura de artigo sobre sinostose das suturas, conteúdo nas lâminas 15 e 16",
    "22": "figura em inglês do desenvolvimento do esterno e da clavícula, sem texto da aula", "33": "figura do plexo periarticular, conteúdo na lâmina 32",
    "34": "figura da vascularização do joelho, conteúdo na lâmina 32", "36": "figura em inglês da articulação sinovial, conteúdo na lâmina 31", "47": "fotos dos movimentos do punho, conteúdo na lâmina 46"}
L = {
 3: ("B1", "T5", "Artrologia é o estudo das articulações e cinesiologia o estudo do movimento"),
 4: ("B1", "T1", "Os ossos nunca se tocam diretamente: há sempre tecido conjuntivo entre eles (massa sólida ou cavidade lubrificada); quanto mais mobilidade, menos estabilidade"),
 5: ("B1", "T5", "Os 206 ossos se articulam por cerca de 360 articulações"),
 6: ("B1", "T4", "Classificação estrutural: fibrosa (massa de tecido denso não modelado), cartilagínea (cartilagem hialina ou fibrocartilagem, pouco ou nenhum movimento) e sinovial (cavidade entre os ossos, envolta por cápsula)"),
 7: ("B1", "T4", "Classificação funcional: sinartrose (imóvel), anfiartrose (ligeiramente móvel) e diartrose (livre movimento)"),
 8: ("B1", "T4", "Mapa dos tipos: fibrosa (sutura, sindesmose, membrana interóssea); cartilagínea (sincondrose, sínfise); sinovial (plana; trocóidea e gínglimo uniaxiais; elipsóidea e selar biaxiais; esferóidea triaxial)"),
 9: ("B2", "T1", "Nas articulações fibrosas o grau de movimento depende do comprimento das fibras que unem os ossos; a ossificação desse tecido é uma sinostose"),
 10: ("B2", "T5", "Suturas existem apenas entre ossos do crânio e da face, unidos por tecido conjuntivo denso não modelado"),
 11: ("B2", "T4", "Sutura plana: união retilínea (internasal, intermaxilar, interpalatina)"),
 12: ("B2", "T5", "Sutura escamosa: união entre ossos em bisel, de grande curvatura (temporal com parietal)"),
 13: ("B2", "T4", "Suturas serreadas ou dentadas: coronal, sagital e lambdóidea"),
 14: ("B2", "T5", "Esquindilese: encaixe de um osso numa fenda de outro (vômer no esfenoide)"),
 15: ("B2", "T1", "Fontanelas (fontículos) são as áreas fibrosas largas entre os ossos do crânio do recém-nascido, que fecham por sinostose entre 8 e 18 meses; o fechamento prematuro é a craniossinostose"),
 16: ("B2", "T5", "As suturas fecham ao longo da vida (frontal por volta dos 8 anos, término por volta dos 80); a sutura frontal que persiste é a sutura metópica"),
 18: ("B2", "T3", "Sindesmose: fibras em feixes (ligamento); a tibiofibular distal e a radioulnar são exemplos"),
 19: ("B2", "T5", "Gonfose (sindesmose dentoalveolar): o dente preso ao alvéolo pelo ligamento periodontal, uma sinartrose"),
 20: ("B2", "T3", "Membrana interóssea: fibras dispostas em lâmina entre rádio e ulna e entre tíbia e fíbula"),
 21: ("B3", "T4", "Sincondrose: cartilagínea primária, imóvel, de cartilagem hialina, que ossifica (sinostose); exemplos: lâmina epifisial (transitória), costocondrais e a esternocostal da costela I"),
 23: ("B3", "T4", "Sínfise: cartilagínea secundária, forte e ligeiramente móvel, com disco de fibrocartilagem e cartilagem articular nas faces ósseas, na linha mediana (púbica, manubrioesternal, xifoesternal)"),
 24: ("B3", "T5", "Os discos intervertebrais e a sínfise sacrococcígea são sínfises"),
 25: ("B3", "T6", "No corpo vertebral em corte: osso cortical por fora, trabecular com medula por dentro e cartilagem na face voltada para o disco (epífise anular)"),
 26: ("B4", "T1", "Articulações fibrosas e cartilagíneas são avasculares e se nutrem por difusão de estruturas vizinhas, sobretudo o periósteo"),
 27: ("B4", "T5", "Exceção vascularizada: o ligamento periodontal (gonfose)"),
 28: ("B4", "T5", "Exceção vascularizada: as suturas"),
 29: ("B4", "T1", "Lei de Hilton: os nervos que suprem os músculos que movem uma articulação também inervam a articulação e a pele sobre ela"),
 30: ("B5", "T4", "Articulação sinovial: cavidade envolta por cápsula; classifica-se pelo formato do encaixe e pelo número de eixos; elementos acessórios: ligamentos, bolsas, discos, meniscos e lábios articulares"),
 31: ("B5", "T6", "Partes da articulação sinovial: cartilagem articular (hialina), cavidade articular com líquido sinovial e cápsula articular com membrana fibrosa externa e membrana sinovial interna"),
 32: ("B5", "T3", "Vascularização: membrana sinovial muito vascularizada (plexos periarticular e sinovial); cápsula e ligamentos moderadamente; cartilagem articular avascular, nutrida por difusão do líquido sinovial"),
 35: ("B5", "T5", "A cartilagem articular é avascular e não inervada"),
 37: ("B5", "T3", "Ligamentos ligam osso a osso e limitam a amplitude; não são contráteis; podem ser intracapsulares (cruzados do joelho) ou extracapsulares (colateral medial)"),
 38: ("B5", "T1", "Disco articular: fibrocartilagem que divide a cavidade articular em duas (temporomandibular, esternoclavicular)"),
 39: ("B5", "T5", "Meniscos são discos incompletos, em meia-lua, do joelho"),
 40: ("B5", "T1", "Lábio articular: fibrocartilagem na margem da cavidade que aumenta a área de contato (lábio glenoidal no ombro, acetabular no quadril)"),
 41: ("B5", "T1", "Bolsas sinoviais (bursas) têm parede como a da cápsula e protegem estruturas durante o movimento; sua inflamação é a bursite"),
 42: ("B6", "T4", "Plana: faces planas, pequenas, não axial, com deslizamento (intercarpais, intermetacarpais, intertarsais, intermetatarsais)"),
 43: ("B6", "T4", "Gínglimo (dobradiça): face convexa em face côncava, uniaxial, flexão e extensão em torno do eixo látero-lateral, no plano sagital (talocrural)"),
 44: ("B6", "T4", "Trocóidea: pivô dentro de um anel de osso e ligamento, uniaxial, rotação em torno do eixo longitudinal (atlantoaxial)"),
 45: ("B6", "T5", "As radioulnares proximal e distal são trocóideas e fazem a supinação e a pronação do antebraço"),
 46: ("B6", "T4", "Elipsóidea: projeção oval convexa em depressão oval, biaxial, flexão/extensão e abdução/adução (radiocarpal, carpometacarpais II a V)"),
 48: ("B6", "T4", "Selar: faces em sela que se encaixam, biaxial (carpometacarpal do polegar, entre o trapézio e o primeiro metacarpal)"),
 49: ("B6", "T3", "No polegar os planos se invertem: flexão/extensão no plano frontal (eixo ântero-posterior) e abdução/adução no plano sagital (eixo látero-lateral)"),
 50: ("B6", "T4", "Esferóidea: cabeça esférica em cavidade em forma de taça, triaxial (ombro e quadril): flexão/extensão no eixo látero-lateral, abdução/adução no ântero-posterior, rotação no longitudinal"),
 51: ("B7", "T7", "Entorse: torção da articulação que estira ou rompe ligamentos, sem luxação dos ossos, podendo lesar vasos, músculos, tendões ou nervos vizinhos"),
}
itens = []
for i in d["itens"]:
    if i["id"].startswith("L"):
        n = int(i["ref"])
        if str(n) in d["laminas_sem_conteudo"]: continue
        b, t, s = L[n]; i.update(bloco=b, tipo=t, saber=s, arquivo="F4"); itens.append(i)
Q = {"Q0205": ("B2", "T4", "Gonfoses, suturas e sindesmoses são todas articulações fibrosas"),
     "Q0206": ("B5", "T1", "Discos articulares e meniscos são as estruturas que amortecem o impacto nas articulações sinoviais"),
     "Q0278": ("B5", "T3", "A cápsula tem membrana sinovial interna, que produz o líquido sinovial, e membrana fibrosa externa; a cartilagem hialina é avascular e nutrida por difusão do líquido sinovial")}
for i in d["itens"]:
    if i["id"] in Q:
        b, t, s = Q[i["id"]]; i.update(bloco=b, tipo=t, saber=s); itens.append(i)
def novo(id, fonte, ref, arq, b, t, s, fora=""):
    itens.append({"id": id, "fonte": fonte, "ref": ref, "arquivo": arq, "bloco": b, "saber": s, "tipo": t, "fora": fora})
novo("MV1", "apostila", "Material preparatório de movimentos, p. 2–3", "F2", "B6", "T4", "Cada movimento ocorre num plano em torno de um eixo perpendicular a ele: flexão/extensão no plano sagital e eixo látero-lateral; abdução/adução no plano frontal e eixo ântero-posterior; rotação no plano transverso e eixo longitudinal")
novo("MV2", "apostila", "Material preparatório, p. 4–5", "F2", "B6", "T3", "Flexão aproxima dois segmentos (diminui o ângulo) e extensão faz o contrário; no tornozelo chamam-se dorsiflexão e flexão plantar")
novo("MV3", "apostila", "Material preparatório, p. 6–7", "F2", "B6", "T3", "Abdução afasta o segmento da linha mediana e adução aproxima; no pé, os movimentos correspondentes são eversão e inversão")
novo("MV4", "apostila", "Material preparatório, p. 8", "F2", "B6", "T5", "Inclinação (flexão) lateral é o afastamento da coluna (tronco ou cabeça) da linha mediana")
novo("MV5", "apostila", "Material preparatório, p. 9", "F2", "B6", "T3", "Rotação lateral (externa) volta a face anterior para fora e rotação medial (interna) para dentro; no antebraço, supinação deixa a palma anterior e pronação a deixa posterior")
novo("MV6", "apostila", "Material preparatório, p. 10", "F2", "B6", "T2", "Circundução é o movimento circular que descreve um cone, combinando flexão, abdução, extensão e adução")
novo("MV7", "apostila", "Material preparatório, p. 11–13", "F2", "B6", "T4", "Movimentos próprios: escápula (elevação e depressão), mandíbula (protrusão, retrusão, elevação, abaixamento e desvio lateral) e pelve (anteversão e retroversão)")
novo("MV8", "apostila", "Material preparatório, p. 14", "F2", "B6", "T5", "Oposição do polegar aproxima sua polpa das polpas dos outros dedos; o movimento contrário é a reposição")
novo("MC1", "apostila", "Material complementar, p. 2–8", "F1", "B6", "T4", "Outras planas: acromioclavicular, esternoclaviculares, esternocostais, zigoapofisárias, sacroilíaca, tibiofibular proximal, subtalar e tarsometatarsais")
novo("MC2", "apostila", "Material complementar, p. 9–14", "F1", "B6", "T4", "Outros gínglimos: cotovelo (umeroulnar e umerorradial), joelho, interfalângicas e temporomandibular")
novo("MC3", "apostila", "Material complementar, p. 15–16", "F1", "B6", "T5", "As costovertebrais das costelas I a VII são trocóideas (movimento de alavanca de bomba) e as das costelas VIII a X são planas (alça de balde)")
novo("MC4", "apostila", "Material complementar, p. 18–24", "F1", "B6", "T4", "Outras elipsóideas: metacarpofalângicas, metatarsofalângicas e atlanto-occipitais")
novo("RP1", "exercicio", "Roteiro prático, Aula 3", "F5", "B5", "T6", "Identificar na peça os elementos da articulação sinovial: lábio articular, cápsula articular, cartilagem articular, meniscos, ligamentos e discos articulares")
novo("RP2", "exercicio", "Roteiro prático, Aula 3", "F5", "B6", "T6", "Identificar um exemplo de cada tipo sinovial: planas (carpo e tarso), esferóideas (ombro e quadril), trocóidea (radioulnar proximal), elipsóidea (radiocarpal, metacarpofalângicas), selar (polegar) e gínglimo (cotovelo e tornozelo)")
novo("RT1", "exercicio", "Roteiro de estudo teórico, Aula 3", "F6", "B3", "T3", "Sinostose é a ossificação do tecido que une os ossos e ocorre em articulações fibrosas (suturas) e cartilagíneas (sincondroses)")
novo("M1", "monitoria", "Monitoria A, p. 4", "F35", "B5", "T3", "Disco articular e menisco aumentam a congruência entre os ossos e absorvem choque; o menisco é em meia-lua e não atravessa toda a face articular")
novo("M2", "monitoria", "Monitoria B, p. 3", "F36", "B5", "T1", "A membrana sinovial é ricamente vascularizada e produz o líquido sinovial, que lubrifica a articulação")
novo("PV1", "prova", "P3 Anatomia, gabarito comentado, item 11", "F14", "B3", "T1", "A classificação funcional de uma articulação pode mudar com a idade: uma que é anfiartrose antes dos 25 anos passa a sinartrose depois, quando ossifica")
novo("PV2", "prova", "P3 composta turma 108, p. 10", "F16", "B6", "T1", "Considerando o eixo longitudinal e o plano transverso, o movimento é a rotação interna/externa")
novo("PV3", "prova", "P3 composta turma 108, p. 10", "F16", "B5", "T2", "Na alavanca anatômica, os ligamentos conectam os ossos, o movimento ocorre nas articulações e os músculos se inserem nos ossos pelos tendões")
novo("MO1", "livro", "Moore cap. 1, articulações sinoviais", "F47", "B5", "T5", "A cavidade articular é um espaço potencial com pequeno volume de líquido; a membrana fibrosa e os ligamentos têm muitas fibras de dor, e a membrana sinovial é relativamente insensível")
novo("MO2", "livro", "Moore cap. 1, vascularização e inervação", "F47", "B4", "T5", "Os nervos articulares levam a propriocepção, a percepção do movimento e da posição das partes do corpo")
novo("MO3", "livro", "Moore cap. 1, tipos de articulação sinovial", "F47", "B6", "T5", "Nas articulações biaxiais e na esferóidea também é possível a circundução; o gínglimo tem cápsula frouxa na frente e atrás e ligamentos colaterais fortes dos lados")
d["itens"] = itens
(H / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1)); print(len(itens), "itens")
