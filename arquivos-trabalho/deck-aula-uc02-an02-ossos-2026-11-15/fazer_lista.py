import json, pathlib
H = pathlib.Path(__file__).parent
d = json.loads((H / "lista.json").read_text())
d["o_que_a_aula_ensina"] = ("O osso como órgão e o esqueleto como sistema: funções (suporte, proteção, locomoção, hematopoese e funções metabólicas), origem embrionária e os dois tipos de ossificação, arquitetura (cortical × esponjoso, ósteon) e superfícies (periósteo, endósteo, cartilagem articular), crescimento aposicional, classificação dos ossos pela morfologia (longo, curto, plano, irregular, pneumático) e pela localização (sesamoide, heterotópico, acessório, sutural), partes do osso longo, vascularização e inervação, acidentes ósseos e a organização do esqueleto em axial (80) e apendicular (126), com o nome e a localização de cada osso.")
d["onde_se_encaixa"] = "Segunda aula de Anatomia da UC02: base de articulações e músculos (aulas 03 e 04) e da histologia do tecido ósseo (Histologia 07); os nomes dos ossos e dos acidentes ósseos voltam em toda a anatomia regional."
d["o_que_lembrar"] = ("206 ossos: 80 axiais e 126 apendiculares; cíngulo escapular = clavícula e escápula, cíngulo pélvico = ossos do quadril. Longo é endocondral, com epífises, metáfises e diáfise, periósteo por fora e endósteo por dentro; plano tem díploe entre duas lâminas corticais. Periósteo: lâmina fibrosa e lâmina osteogênica, crescimento em espessura, vasos e nervos, fixação de tendões e ligamentos, reparo. Sesamoide nasce dentro de tendão; pneumático tem cavidade com ar. Artéria nutrícia entra pelo forame nutrício da diáfise. Depressões e orifícios dão passagem; processos articulam ou fixam tendões e ligamentos.")
d["clinica_e_tema"] = False
d["blocos"] = [
 {"id": "B1", "laminas": [2, 8], "papel": "principio", "titulo": "Osteologia, esqueleto e funções dos ossos"},
 {"id": "B2", "laminas": [9, 17], "papel": "principio", "titulo": "Origem embrionária, ossificação, osso como órgão e mineralização"},
 {"id": "B3", "laminas": [18, 25], "papel": "principio", "titulo": "Arquitetura óssea e superfícies ósseas"},
 {"id": "B4", "laminas": [26, 42], "papel": "principio", "titulo": "Tipos de ossos: morfologia e localização"},
 {"id": "B5", "laminas": [43, 47], "papel": "principio", "titulo": "Vascularização e inervação"},
 {"id": "B6", "laminas": [48, 52], "papel": "principio", "titulo": "Acidentes ósseos"},
 {"id": "B7", "laminas": [53, 55], "papel": "principio", "titulo": "Organização do esqueleto: axial e apendicular"},
]
d["laminas_sem_conteudo"] = {"1": "capa", "2": "objetivos da aula", "7": "roteiro das classificações (marcador de seção)", "18": "marcador de seção", "26": "marcador de seção",
    "43": "marcador de seção", "48": "marcador de seção", "53": "marcador de seção", "10": "figura de artigo sobre desenvolvimento musculoesquelético, sem conteúdo próprio além da lâmina 9",
    "11": "figura de artigo sobre desenvolvimento craniofacial, retomada na lâmina 14", "33": "figura de transição (medula vermelha e amarela), conteúdo nas lâminas 6 e 28",
    "45": "figura de artigo sobre os canais perfurantes, conteúdo na lâmina 20", "46": "figura de artigo sobre a rede vascular do osso, conteúdo na lâmina 47"}
L = {
 3: ("B1", "T5", "Osteologia é o estudo dos ossos (osteo = osso; -logia = estudo de)"),
 4: ("B1", "T5", "O sistema esquelético é formado por ossos e cartilagem; o tecido ósseo responde por cerca de 18% do peso corporal"),
 5: ("B1", "T4", "Funções mecânicas dos ossos: suporte dos tecidos moles, proteção de órgãos ao delimitar cavidades e locomoção (os músculos se fixam aos ossos e os tracionam)"),
 6: ("B1", "T1", "Hematopoese: a medula óssea vermelha produz eritrócitos, leucócitos e plaquetas"),
 8: ("B1", "T5", "O adulto tem 206 ossos: 126 no esqueleto apendicular e 80 no axial; os ossos diferem pela origem embrionária, morfologia, arquitetura e hematopoese"),
 9: ("B2", "T2", "O esqueleto vem do mesoderma: o mesoderma paraxial forma somitos, cujo esclerótomo dá ossos e cartilagem do esqueleto axial, e o mesoderma lateral dá os ossos dos membros"),
 12: ("B2", "T2", "Ossificação intramembranosa: células mesenquimais viram osteoblastos direto, formam o centro de ossificação, secretam osteoide que calcifica e aprisiona osteócitos; surgem trabéculas e o periósteo"),
 13: ("B2", "T2", "Ossificação endocondral: modelo de cartilagem hialina, colar ósseo periosteal, centro primário na diáfise, centros secundários nas epífises e lâmina epifisial que vira linha epifisial"),
 14: ("B2", "T3", "No crânio, o viscerocrânio e a parte frontal vêm da crista neural e o restante do mesoderma; a calvária ossifica por via intramembranosa e a base do crânio por via endocondral"),
 15: ("B2", "T6", "No feto de 12 semanas, ossos da calvária mostram ossificação intramembranosa e os ossos longos, osso endocondral calcificado com extremidades ainda cartilaginosas"),
 16: ("B2", "T4", "O osso é um órgão: reúne tecido ósseo, cartilaginoso, adiposo, nervoso, hematopoiético, conjuntivo denso e vasos, e secreta hormônios"),
 17: ("B2", "T3", "O grau de mineralização depende do equilíbrio da remodelação, idade, hormônios, doenças e terapias: menos massa óssea é osteopenia e osteoporose, e excesso é osteopetrose"),
 19: ("B3", "T5", "Osso cortical (compacto) é denso, forma a superfície do osso e é poroso ao microscópio"),
 20: ("B3", "T6", "O ósteon (sistema de Havers) tem lamelas concêntricas em torno do canal central, com osteócitos em lacunas ligadas por canalículos; canais perfurantes (de Volkmann) ligam os canais centrais e fibras perfurantes (de Sharpey) prendem o periósteo"),
 21: ("B3", "T5", "Osso esponjoso (trabecular) fica no interior, recoberto por osso cortical e preenchido por medula"),
 22: ("B3", "T4", "Três superfícies ósseas: periósteo por fora, endósteo por dentro e cartilagem articular (hialina, avascular) nas articulações"),
 23: ("B3", "T5", "Endósteo: interno, recobre o osso esponjoso, é descontínuo e osteogênico"),
 24: ("B3", "T4", "Periósteo: externo, recobre o osso cortical, com lâmina fibrosa externa e lâmina osteogênica interna; faz o crescimento aposicional, leva vasos e nervos, fixa ligamentos e tendões e repara fraturas"),
 25: ("B3", "T1", "Crescimento aposicional: osteoblastos do periósteo depositam osso por fora e osteoclastos reabsorvem por dentro, aumentando a espessura e a cavidade medular"),
 27: ("B4", "T4", "Ossos longos: comprimento maior que a largura, com epífises e diáfise, fazem hematopoese (úmero, ulna, rádio, fêmur, tíbia, fíbula, metacarpais, metatarsais e falanges)"),
 28: ("B4", "T6", "Partes do osso longo: epífises proximal e distal, metáfises, diáfise com canal medular e linha epifisial"),
 29: ("B4", "T1", "Idade óssea: no indivíduo em crescimento a radiografia mostra as lâminas epifisiais abertas, que no adulto se fecham"),
 30: ("B4", "T4", "Ossos curtos: comprimento, largura e altura parecidos (cuboides), com predomínio de osso esponjoso (carpais e tarsais)"),
 31: ("B4", "T4", "Ossos planos: finos, duas lâminas de osso cortical com esponjoso no meio, função de proteção (crânio, esterno, costelas, escápula e quadril)"),
 32: ("B4", "T5", "Díploe é o osso esponjoso entre as duas lâminas corticais dos ossos planos do crânio"),
 34: ("B4", "T4", "Ossos irregulares: formas complexas e arquitetura variável (vértebras, alguns ossos da face e o calcâneo)"),
 35: ("B4", "T1", "Ossos sesamoides se desenvolvem dentro de tendões, protegem o tendão do atrito, têm número variável nos membros; a patela é o exemplo"),
 36: ("B4", "T6", "Reconhecer sesamoides: a patela no tendão do quadríceps e os sesamoides do hálux na vista inferior do pé"),
 37: ("B4", "T4", "Ossos pneumáticos são ocos, com cavidades cheias de ar revestidas por mucosa (seios paranasais): frontal, maxilas, etmoide e esfenoide"),
 38: ("B4", "T6", "Reconhecer os seios paranasais num corte coronal de tomografia"),
 39: ("B4", "T5", "O osso temporal também é pneumático"),
 40: ("B4", "T5", "Ossos heterotópicos resultam da ossificação de tecidos moles"),
 41: ("B4", "T1", "Ossos acessórios (supranumerários) vêm de centros de ossificação extras que não se fundem ao osso principal"),
 42: ("B4", "T5", "Ossos suturais (wormianos) ficam dentro das suturas do crânio"),
 44: ("B5", "T5", "A artéria nutrícia entra no osso longo pelo forame nutrício, na diáfise"),
 47: ("B5", "T4", "Cada osso longo recebe artéria, veia e nervo nutrícios (diáfise), metafisiais, epifisiais e periosteais"),
 49: ("B6", "T1", "Acidentes ósseos são pontos de referência adaptados a funções: resposta a forças e fixação de tendões (músculo-osso) e ligamentos (osso-osso)"),
 50: ("B6", "T4", "Depressões e orifícios dão passagem a tecidos moles: fissura (fenda estreita), forame (orifício), fossa (depressão rasa), sulco (canaleta para vaso ou tendão), meato (orifício em tubo) e incisura (entalhe)"),
 51: ("B6", "T4", "Processos que formam articulações: côndilo (arredondado, grande, em pares), cabeça (grande, apoiada num colo), capítulo (cabeça pequena) e fóvea (face articular plana e lisa)"),
 52: ("B6", "T4", "Processos de fixação: crista, linha, epicôndilo (acima do côndilo), processo espinhoso, espinha, trocânter (muito grande), tubérculo (arredondado), tuberosidade (rugosa), protuberância; tróclea tem forma de roda"),
 54: ("B7", "T4", "Esqueleto axial: ossos da cabeça, do pescoço (hioide e vértebras cervicais) e do tronco (costelas, esterno, vértebras e cóccix); apendicular: ossos dos membros e os cíngulos escapular e pélvico"),
 55: ("B7", "T3", "Cíngulo escapular = clavícula e escápula; cíngulo pélvico = ossos do quadril, e não é o mesmo que pelve óssea (quadris + sacro e cóccix)"),
}
itens = []
for i in d["itens"]:
    if i["id"].startswith("L"):
        n = int(i["ref"])
        if str(n) in d["laminas_sem_conteudo"]: continue
        b, t, s = L[n]; i.update(bloco=b, tipo=t, saber=s, arquivo="F4"); itens.append(i)
Q = {"Q0191": ("B3", "T3", "O periósteo é osteogênico e vascularizado; as membranas não envolvem só osso compacto e o endósteo reveste também os canais de Havers"),
     "Q0202": ("B7", "T5", "Escápula e clavícula formam o cíngulo escapular"),
     "Q0203": ("B4", "T4", "Ossos com comprimento maior que a largura são longos, têm endósteo por dentro e periósteo por fora e se formam por ossificação endocondral")}
for i in d["itens"]:
    if i["id"] in Q:
        b, t, s = Q[i["id"]]; i.update(bloco=b, tipo=t, saber=s); itens.append(i)
def novo(id, fonte, ref, arq, b, t, s, fora=""):
    itens.append({"id": id, "fonte": fonte, "ref": ref, "arquivo": arq, "bloco": b, "saber": s, "tipo": t, "fora": fora})
novo("C1", "apostila", "Material complementar, p. 3–4", "F1", "B2", "T4", "Células do tecido ósseo: osteoblasto secreta a matriz orgânica (osteoide), osteócito mantém a matriz (95% das células) e osteoclasto reabsorve a matriz; formação e reabsorção em equilíbrio são o remodelamento")
novo("C2", "apostila", "Material complementar, p. 5", "F1", "B1", "T5", "Função metabólica: o osso armazena e libera cálcio (99% do cálcio do corpo) e fósforo")
novo("C3", "apostila", "Material complementar, p. 6–8", "F1", "B1", "T5", "Função endócrina: osteocalcina, FGF23, esclerostina e lipocalina-2 são hormônios do osso; a medula amarela armazena triglicerídeos", fora="assunto que a aula não deu: material complementar de leitura sobre hormônios ósseos, sem lâmina na aula nem cobrança em prova, roteiro ou monitoria; o armazenamento de gordura na medula amarela entra no verso do card da medula")
novo("P1", "apostila", "Material preparatório, p. 4–6", "F2", "B7", "T4", "Membro superior (64 ossos): cíngulo (escápula, clavícula), braço (úmero), antebraço (rádio lateral, ulna medial), mão (8 carpais em duas fileiras, 5 metacarpais, 14 falanges)")
novo("P2", "apostila", "Material preparatório, p. 5–6", "F2", "B7", "T6", "Ossos do carpo: fileira proximal escafoide, semilunar, piramidal e pisiforme; fileira distal trapézio, trapezoide, capitato e hamato")
novo("P3", "apostila", "Material preparatório, p. 7–10", "F2", "B7", "T4", "Membro inferior (62 ossos): cíngulo (osso do quadril), coxa (fêmur), joelho (patela), perna (tíbia medial, fíbula lateral), pé (7 tarsais, 5 metatarsais, 14 falanges)")
novo("P4", "apostila", "Material preparatório, p. 9–10", "F2", "B7", "T6", "Ossos do tarso: tálus, calcâneo, navicular, cuboide e cuneiformes medial, intermédio e lateral")
novo("P5", "apostila", "Material preparatório, p. 6 e 8", "F2", "B7", "T3", "O polegar é o dedo mais lateral da mão e o hálux o mais medial do pé; o polegar e o hálux têm só duas falanges")
novo("P6", "apostila", "Material preparatório, p. 12–16", "F2", "B7", "T4", "Neurocrânio: 8 ossos que alojam o encéfalo (frontal, occipital, etmoide, esfenoide, 2 temporais e 2 parietais)")
novo("P7", "apostila", "Material preparatório, p. 12 e 17", "F2", "B7", "T4", "Viscerocrânio: 14 ossos da face (mandíbula, vômer, 2 maxilas, 2 zigomáticos, 2 palatinos, 2 nasais, 2 conchas nasais inferiores e 2 lacrimais)")
novo("P8", "apostila", "Material preparatório, p. 24–26", "F2", "B7", "T5", "Ossículos da orelha: martelo, bigorna e estribo; o hioide é o único osso que não se articula com outro osso")
novo("P9", "apostila", "Material preparatório, p. 27", "F2", "B7", "T5", "Coluna vertebral: 7 vértebras cervicais, 12 torácicas, 5 lombares, sacro (5 fundidas) e cóccix (4 fundidas), 33 vértebras em 26 ossos; 12 pares de costelas e um esterno")
novo("R1", "exercicio", "Roteiro de estudo teórico, Aula 2", "F22", "B2", "T3", "Correlacionar origem embrionária, ossificação e morfologia: ossos longos são endocondrais; ossos planos da calvária são intramembranosos")
novo("R2", "exercicio", "Roteiro de estudo teórico, Aula 2", "F22", "B7", "T1", "Sesamoides, acessórios e suturais aumentam o total de ossos de uma pessoa; idade também muda o número, pela fusão de ossos (sinostose)")
novo("R3", "exercicio", "Roteiro de estudo teórico, Aula 2", "F22", "B6", "T5", "Sinostose é a fusão óssea de duas partes, como a que fecha a lâmina epifisial")
novo("M1", "monitoria", "Monitoria A, p. 4", "F37", "B4", "T5", "O osso longo típico tem 2 epífises, 2 metáfises e 1 diáfise; a metáfise fica entre epífise e diáfise; a clavícula é longa sem cavidade medular")
novo("M2", "monitoria", "Monitoria B, p. 4", "F38", "B1", "T3", "No adulto a medula vermelha se limita às epífises dos ossos longos, costelas, esterno, vértebras e quadril; a amarela é rica em adipócitos")
novo("M3", "monitoria", "Monitoria A, p. 2", "F37", "B7", "T3", "A clavícula é o osso do cíngulo escapular que se articula com o esterno, ligando o membro superior ao esqueleto axial")
novo("PV1", "prova", "P3 Anatomia, gabarito comentado, item 5", "F12", "B2", "T3", "Segundo o gabarito da P3, não há ossificação intramembranosa no esqueleto apendicular")
novo("PV2", "prova", "P3 Anatomia, gabarito comentado, item 7", "F12", "B3", "T5", "Os tendões se fixam ao periósteo")
novo("PV3", "prova", "P3 Anatomia, gabarito comentado, item 10", "F12", "B3", "T5", "Na diáfise há pouco osso trabecular, às vezes nenhum")
novo("PV4", "prova", "P3 composta turma 108, p. 9", "F14", "B5", "T5", "O canal nutrício leva o feixe vasculonervoso para a diáfise do osso longo")
novo("PV5", "prova", "P3 composta turma 108, p. 4–5", "F14", "B2", "T2", "Histologia do tecido ósseo (osteoblasto, osteócito, osteoclasto, osso primário × secundário, zonas da cartilagem epifisial)", fora="outra aula: Histologia 07 Tecido cartilaginoso e tecido ósseo (questões da prova de histologia)")
novo("MO1", "livro", "Moore cap. 1, desenvolvimento ósseo", "F45", "B2", "T2", "A diáfise ossifica a partir do centro primário e as epífises a partir dos centros secundários; a fusão (sinostose) deixa a linha epifisial")
novo("MO2", "livro", "Moore cap. 1, classificação dos ossos", "F45", "B4", "T5", "Os ossos curtos existem apenas no carpo e no tarso; os sesamoides também mudam o ângulo do tendão")
novo("MO3", "livro", "Moore cap. 1, ossos acessórios e heterotópicos", "F45", "B4", "T5", "Ossos acessórios são comuns no pé e podem ser confundidos com fragmentos de fratura em radiografias", fora="assunto que a aula não deu: detalhe clínico de imagem; o conceito de osso acessório está coberto pelo item L41")
d["itens"] = itens
(H / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1)); print(len(itens), "itens")
