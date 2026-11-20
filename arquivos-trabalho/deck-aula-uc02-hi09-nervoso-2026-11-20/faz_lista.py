# Gera lista.json (versão 2) da aula UC02 Histologia 09 Tecido nervoso (22 páginas de folheto, ~100 lâminas; texto por OCR).
import json
from pathlib import Path

R = Path(__file__).parent
itens = []


def it(id, fonte, ref, bloco, tipo, saber, porque="", arquivo=None, fora="", paginas=None):
    d = {"id": id, "fonte": fonte, "ref": ref, "bloco": bloco, "tipo": tipo, "saber": saber, "porque": porque, "fora": fora}
    if arquivo:
        d["arquivo"] = arquivo
    if paginas:
        d["paginas"] = paginas
    itens.append(d)


def L(n, b, t, s, q="", fora="", suf=""):
    it(f"L{n}{suf}", "lamina", str(n), b, t, s, q, fora=fora)


blocos = [
    {"id": "B1", "laminas": [1, 2], "papel": "principio", "titulo": "Funções, divisão e histogênese do sistema nervoso"},
    {"id": "B2", "laminas": [3, 7], "papel": "principio", "titulo": "Neurônio: partes, tipos, pericário, dendritos, axônio e transporte"},
    {"id": "B3", "laminas": [8, 9], "papel": "principio", "titulo": "Potencial de membrana e sinapse"},
    {"id": "B4", "laminas": [9, 12], "papel": "principio", "titulo": "Células da glia"},
    {"id": "B5", "laminas": [13, 15], "papel": "principio", "titulo": "Mielinização e condução; células satélites"},
    {"id": "B6", "laminas": [15, 19], "papel": "principio", "titulo": "SNC: substâncias, córtex cerebral, cerebelo, medula, meninges e líquor"},
    {"id": "B7", "laminas": [19, 22], "papel": "principio", "titulo": "SNP: fibras, nervos, gânglios e terminações"},
]

L(1, "B1", "T4", "Sistema nervoso detecta, analisa, transmite e coordena; o que se deve saber: neurônios, sinapse, glia, medula, córtex, cerebelo, nervo e gânglio", "Funções explicam a forma das células")
L(2, "B1", "T2", "Neurônios e glia vêm do neuroectoderma (tubo e crista neural); a micróglia vem do mesoderma; SNC = encéfalo e medula, SNP = nervos e gânglios", "A origem explica por que a micróglia é um macrófago")
L(3, "B2", "T4", "Neurônio: corpo celular (pericário), dendritos e axônio; tipos multipolar, bipolar e pseudounipolar", "Cada parte tem uma função na via do impulso")
L(4, "B2", "T3", "Tipos pela função: aferentes (sensitivos, pseudounipolares nos gânglios), interneurônios (maioria, no SNC) e eferentes (motores, multipolares); bipolares em retina, olfatória e gânglios coclear e vestibular", "A forma de cada neurônio acompanha a função que ele cumpre na via")
L(5, "B2", "T2", "Pericário: centro trófico, núcleo claro de cromatina distendida e nucléolo evidente, corpúsculos de Nissl (RER e ribossomos), Golgi, neurofilamentos, lipofuscina; dendritos aumentam a superfície, não têm Golgi e afinam ao ramificar", "Síntese proteica intensa explica a basofilia")
L(6, "B2", "T2", "Espinhas dendríticas: primeiro local de processamento e plasticidade; axônio único de diâmetro constante, cone de implantação e segmento inicial (zona de disparo), axoplasma pobre em organelas, telodendro", "O cone sem Nissl dispara o impulso")
L(7, "B2", "T2", "Transporte axônico anterógrado (cinesina) e retrógrado (dineína) sobre microtúbulos; o vírus da raiva sobe pelo retrógrado", "O pericário fabrica as proteínas e o axônio depende do transporte")
L(8, "B3", "T2", "Potencial de repouso mantido pela bomba de sódio e potássio; despolarização pela entrada de sódio gera o impulso", "A base elétrica explica por que o impulso nasce no segmento inicial")
L(9, "B3", "T2", "Sinapse química: despolarização abre canais de cálcio no terminal, o cálcio dispara a exocitose das vesículas e o neurotransmissor despolariza a membrana pós-sináptica", "Transforma sinal elétrico em químico")
L(9, "B4", "T3", "Glia: cerca de 10 por neurônio no SNC, metade do volume; sustentação, guia do crescimento, transporte entre capilar e neurônio, cicatrização", "O neurônio depende da glia para sustentação, nutrição e reparo", suf="b")
L(10, "B4", "T3", "Astrócitos: estrelados, filamentos de GFAP, ligam neurônios a capilares e pia-máter; fibrosos (substância branca, prolongamentos longos e pouco ramificados) e protoplasmáticos (cinzenta, curtos e muito ramificados)", "O formato dos prolongamentos separa os dois tipos na lâmina")
L(11, "B4", "T2", "Barreira hematoencefálica: endotélio contínuo com junções de oclusão, lâmina basal e pés vasculares dos astrócitos; protege o cérebro de drogas e toxinas", "Explica por que muitos fármacos não entram no SNC")
L(12, "B4", "T3", "Micróglia: sistema mononuclear fagocitário do SNC, origem mesodérmica, inflamação e reparo; células ependimárias: cúbicas a cilíndricas, ciliadas, revestem ventrículos e canal central", "Defesa e revestimento das cavidades")
L(13, "B5", "T2", "Oligodendrócitos (SNC) e células de Schwann (SNP) formam a mielina, isolante elétrico; um oligodendrócito mieliniza segmentos de vários axônios, uma Schwann um segmento de um axônio; mesaxônio", "Diferença SNC × SNP cobrada em prova")
L(14, "B5", "T2", "Mielina descontínua: nódulos de Ranvier; condução saltatória (rápida, só nos nódulos) × contínua (sem mielina, lenta); incisuras de Schmidt-Lanterman", "A mielina acelera o impulso porque ele salta de nódulo em nódulo")
L(15, "B5", "T3", "Células satélites: achatadas, circundam os corpos dos neurônios nos gânglios do SNP", "As satélites são a glia que envolve o neurônio do gânglio", suf="")
L(15, "B6", "T3", "Substância branca (axônios mielinizados, astrócito fibroso, sem pericários) e cinzenta (pericários, astrócito protoplasmático); córtex cerebral com 6 camadas, cerebelar com 3", "A mielina gordurosa dá a cor branca e separa as duas substâncias", suf="b")
L(16, "B6", "T3", "Córtex cerebral: camadas molecular a fusiforme, neurônios piramidais; Golgi e Cajal pela impregnação por prata; cerebelo: equilíbrio e coordenação", "Corantes especiais mostram a forma dos neurônios")
L(17, "B6", "T6", "Córtex cerebelar: camada molecular, de Purkinje e granulosa; medula espinal em corte com substâncias branca e cinzenta", "Reconhecer as camadas na lâmina")
L(18, "B6", "T3", "Medula espinal: canal central com epêndima, cinzenta interna em H com pericários e Nissl, branca externa; proteção por ossos, meninges (dura, aracnoide, pia) e líquor", "Disposição inversa à do encéfalo")
L(19, "B6", "T2", "Líquor: filtrado do plasma no plexo coroide, circula nos ventrículos e espaço subaracnóideo, volta ao sangue no seio sagital; nutre, protege e remove metabólitos", "O líquor é o colchão líquido que protege e nutre o SNC")
L(19, "B7", "T3", "SNP: fibras nervosas, gânglios e terminações; fibra = axônio e suas bainhas; axônios finos numa dobra única (amielínicos), calibrosos com dobra em espiral (mielínicos)", "O calibre do axônio decide se a fibra é mielínica ou não", suf="b")
L(20, "B7", "T2", "Nervo: fibras envolvidas por conjuntivo, sensitivo, motor ou misto; epineuro (denso, envolve o nervo), perineuro (células achatadas justapostas, envolve o fascículo), endoneuro (Schwann e fibras reticulares, envolve a fibra)", "Cada envoltório tem um alcance")
L(21, "B7", "T3", "Nervo periférico em corte: fascículos, epi, peri e endoneuro, nó de Ranvier, núcleos de Schwann; gânglios sensitivos (pseudounipolares, cranianos e espinais) e autônomos (multipolares, intramurais)", "Reconhecer nervo e gânglio pela organização e pelas células")
L(22, "B7", "T3", "Terminações nervosas sensitivas (receptores) e motoras (placas motoras)", "Fim da via aferente e eferente")

# aula prática (F1, estudo de lâminas)
PR = {3: ("B1", "T3", "Prática: SN detecta, analisa e coordena; SNC encéfalo e medula, SNP nervos e gânglios"),
      4: ("B6", "T3", "Prática: cinzenta com pericários (processamento) e branca com axônios mielinizados (condução); núcleos e tratos no SNC, gânglios e nervos no SNP"),
      5: ("B6", "T6", "Prática: substância cinzenta ao HE, núcleos grandes e claros com nucléolo, aspecto pontilhado"),
      6: ("B6", "T6", "Prática: substância branca, só núcleos pequenos de glia em fundo fibroso e esburacado pela mielina dissolvida"),
      7: ("B6", "T6", "Prática: células grandes com nucléolo indicam cinzenta, só pontinhos escuros indicam branca"),
      8: ("B1", "T3", "Prática: resumo; colorações HE, Luxol fast blue (mielina) e impregnação por prata (Golgi)"),
      10: ("B2", "T3", "Prática: neurônio com corpo celular, dendritos e axônio"),
      11: ("B2", "T3", "Prática: multipolares (Purkinje), bipolares (mucosa olfatória), pseudounipolares (gânglios sensitivos)"),
      12: ("B2", "T3", "Prática: citoplasma rico em RER (Nissl), núcleo grande de cromatina frouxa e nucléolo visível"),
      13: ("B2", "T6", "Prática: neurônios com corpúsculos de Nissl em HE e cresil violeta"),
      14: ("B4", "T3", "Prática: glia do SNC (astrócitos, oligodendrócitos, micróglia, ependimárias) e do SNP (Schwann, satélites)"),
      15: ("B4", "T6", "Prática: astrócitos estrelados com pés vasculares na impregnação"),
      16: ("B4", "T6", "Prática: barreira hematoencefálica, junções de oclusão e pés dos astrócitos"),
      17: ("B4", "T3", "Prática: oligodendrócito mieliniza vários axônios; micróglia mesodérmica; ependimárias e plexo coroide (LCR)"),
      18: ("B4", "T6", "Prática: células da glia em HE (astrócito, oligodendrócito)"),
      20: ("B5", "T3", "Prática: mielina (proteína básica, P0 no SNP, PLP no SNC); mielínica × amielínica; nódulo de Ranvier"),
      21: ("B5", "T6", "Prática: nervo longitudinal com mielina, axônio, núcleo de Schwann e nódulo de Ranvier"),
      22: ("B7", "T6", "Prática: nervo em corte com epineuro (colágeno I), perineuro (junções de oclusão) e endoneuro (colágeno III)"),
      23: ("B7", "T6", "Prática: epineuro, perineuro e endoneuro em corte com fascículos"),
      24: ("B7", "T3", "Prática: gânglio com pseudounipolares ou multipolares e células satélites"),
      25: ("B7", "T6", "Prática: gânglio com pericários grandes, Nissl e anel de satélites"),
      27: ("B6", "T6", "Prática: medula com branca na periferia e cinzenta em H no centro"),
      28: ("B6", "T6", "Prática: substância branca × cinzenta na medula"),
      29: ("B6", "T6", "Prática: canal central revestido por epêndima, com líquor"),
      30: ("B6", "T6", "Prática: resumo da medula, canal central e neurônios motores dos cornos anteriores")}
for p, (b, t, s) in PR.items():
    it(f"F1p{p}", "apostila", f"Estudo de lâminas do tecido nervoso, p. {p}", b, t, s, "A aula prática cobra o reconhecimento de cada estrutura", arquivo="F1", paginas=[p])
RS = {1: ("B1", "Resumo: SNC e SNP; neurônio com pericário, dendritos e axônio; nervo e gânglio"),
      2: ("B2", "Resumo: neurônio tem RER e nucléolo evidentes; tipos estruturais e funcionais; sinapse"),
      3: ("B2", "Resumo: espículas dendríticas e plasticidade; Purkinje; Nissl; cone de implantação; branca e cinzenta; mielina e Ranvier"),
      4: ("B4", "Resumo: terminal com canais de cálcio; astrócitos fibrosos e protoplasmáticos; oligodendrócitos; micróglia; ependimárias; nervo e envoltórios; Schwann e satélites"),
      5: ("B2", "Resumo: lâmina de neurônio multipolar, núcleo esférico com nucléolo, glia e capilares"),
      6: ("B6", "Resumo: cinzenta × branca no córtex; cerebelo com camadas granular, de Purkinje e molecular"),
      7: ("B6", "Resumo: camadas do córtex cerebelar e células de Purkinje"),
      8: ("B4", "Resumo: astrócitos fibrosos, protoplasmáticos e oligodendrócitos na impregnação"),
      9: ("B6", "Resumo: micróglia e medula com cinzenta central em borboleta"),
      10: ("B7", "Resumo: nervo em corte, perineuro, endoneuro, mielina dissolvida, axônio e Schwann"),
      11: ("B7", "Resumo: nervo longitudinal rendilhado, nódulos de Ranvier, nervo amielínico e gânglio com satélites")}
for p, (b, s) in RS.items():
    it(f"F2p{p}", "resumo", f"Resumo da Aula 8 - Sistema Nervoso, p. {p}", b, "T3", s, "Confirma a função e o reconhecimento na lâmina", arquivo="F2", paginas=[p])
for p, (b, t, s) in {1: ("B6", "T6", "Simulado: substância cinzenta e branca da medula; cornos dorsal (sensitivo) e ventral (motor)"),
                     2: ("B2", "T6", "Simulado: neurônios, corpúsculos de Nissl, canal central com células ependimárias"),
                     3: ("B7", "T6", "Simulado: pericário, espinhas dendríticas; epineuro, perineuro e endoneuro"),
                     4: ("B7", "T6", "Simulado: gabarito das 10 questões")}.items():
    it(f"F5p{p}", "exercicio", f"UC2 - Simulado tecido nervoso, p. {p}", b, t, s, "O reconhecimento é o que a prova cobra", arquivo="F5", paginas=[p])
for p in range(15, 28):
    b = "B6" if p in (16, 17, 18, 19, 20, 24, 25) else ("B7" if p in (21, 22, 23) else "B2")
    it(f"F44p{p}", "exercicio", f"Simulado de células do tecido nervoso, p. {p}", b, "T6",
       "Simulado: célula de Purkinje, medula (cinzenta e branca), camadas do cerebelo, axônio, gânglio, epineuro e perineuro, células satélites, núcleo de glia",
       "Reconhecimento em imagem cobrado na prática", arquivo="F44", paginas=[p])
MON = {1: ("B2", "Monitoria: Nissl é RER; camada de Purkinje; epineuro; pseudounipolar com ramos periférico e central"),
       2: ("B4", "Monitoria: cone de implantação rico em canais; micróglia mesodérmica; sinapse pelo cálcio; oligodendrócito tem poucos prolongamentos; medula invertida; BHE"),
       3: ("B6", "Monitoria: camadas do cerebelo; oligodendrócito × Schwann; completar envoltórios e transporte"),
       4: ("B7", "Monitoria: questões práticas de ependimárias, perineuro, epineuro, Ranvier e astrócitos"),
       5: ("B6", "Monitoria: camadas do cerebelo e substâncias na imagem; gabarito 1 a 5"),
       6: ("B4", "Monitoria: gabarito 6 a 14 (micróglia, cálcio, oligodendrócito, medula, BHE, cerebelo, mielina)"),
       7: ("B7", "Monitoria: gabarito 15 a 22 (via sensitiva, funções da glia, imagens)")}
for p, (b, s) in MON.items():
    it(f"F27p{p}", "monitoria", f"Monitoria - Nervoso, p. {p}", b, "T3", s, "Pegadinhas de prova sobre o tecido nervoso", arquivo="F27", paginas=[p])
P = [("F16", 2, "B6", "T3", "P4 anatomia: substância cinzenta = corpos de neurônios e glia"),
     ("F17", 6, "B4", "T3", "P4: BHE = endotélio com junções oclusivas, lâmina basal e pés de astrócitos; Schwann só no SNP; oligodendrócito mieliniza vários segmentos; mielina proporcional ao calibre"),
     ("F17", 8, "B4", "T6", "P4: identificar neurônio e célula da glia na imagem"),
     ("F17", 11, "B6", "T6", "P4: substância cinzenta e branca na imagem"),
     ("F17", 15, "B6", "T3", "P4: substância cinzenta e divisões do sistema nervoso"),
     ("F18", 1, "B4", "T3", "P4 histologia: associar componentes ao SNC (ependimárias, oligodendrócitos, micróglia) e ao SNP (pseudounipolares, perineuro, Schwann, satélites)"),
     ("F18", 3, "B6", "T6", "P4 histologia: substância cinzenta e branca na imagem"),
     ("F18", 6, "B7", "T6", "P4 histologia: células satélites na imagem; Schwann não mieliniza o SNC"),
     ("F18", 8, "B4", "T3", "P4 histologia: composição da barreira hematoencefálica"),
     ("F18", 11, "B4", "T6", "P4 histologia: astrócito fibroso e oligodendrócito na imagem")]
for f, p, b, t, s in P:
    it(f"{f}p{p}", "prova", f"{f} p. {p}", b, t, s, "Prova antiga da UC02 cobra exatamente este ponto", arquivo=f, paginas=[p])
for p, s in {7: "Laminário: tipos de neurônios e componentes do sistema nervoso", 8: "Laminário: glia (oligodendrócito, astrócitos fibroso e protoplasmático, micróglia), núcleo de neurônio na cinzenta, substância branca",
             9: "Laminário: camadas do córtex cerebelar, medula, substâncias branca e cinzenta medulares, Purkinje, canal central e ependimárias, plexo coroide"}.items():
    it(f"F20p{p}", "apostila", f"Laminário UC2, p. {p}", "B6" if p == 9 else "B4", "T6", s, "Estruturas que o laminário pede para reconhecer", arquivo="F20", paginas=[p])
it("F20p10", "apostila", "Laminário UC2, p. 10", "B7", "T6", "Laminário: componentes de um nervo e de um nervo mielínico", "Estruturas que o laminário pede para reconhecer", arquivo="F20", paginas=[10])
LI = {143: "Liao: funções, SNC e SNP, neurulação", 144: "Liao: neurônios e neuroglia", 145: "Liao: pericário com Nissl, dendritos e espículas", 146: "Liao: neurofilamentos, lipofuscina, cromatina frouxa",
      147: "Liao: transporte anterógrado (cinesina) e retrógrado (dineína)", 148: "Liao: sinapses excitatórias e inibitórias", 149: "Liao: multipolares, bipolares, pseudounipolares", 150: "Liao: substância branca e cinzenta",
      151: "Liao: glia numerosa e proliferativa, gliose", 152: "Liao: astrócitos protoplasmáticos e fibrosos", 153: "Liao: barreira hematoencefálica e glia limitante", 154: "Liao: oligodendrócitos e mielina",
      155: "Liao: micróglia mesodérmica fagocítica", 156: "Liao: epêndima cúbico ciliado", 157: "Liao: plexo coroide produz o líquor", 158: "Liao: meninges dura-máter, aracnoide e pia-máter revestem o SNC", 159: "Liao: células satélites isolam o corpo do neurônio no gânglio",
      160: "Liao: Schwann e incisuras de Schmidt-Lanterman", 161: "Liao: fibras mielinizadas e não mielinizadas", 162: "Liao: epineuro (colágeno I), perineuro (junções oclusivas), endoneuro (colágeno III)",
      163: "Liao: cromatólise após lesão; SNP regenera, SNC dificilmente", 164: "Liao: degeneração walleriana e regeneração"}
for p, s in LI.items():
    b = "B2" if p < 148 else "B3" if p == 148 else "B6" if p in (150, 157, 158) else "B4" if p < 158 else "B7"
    it(f"F21p{p}", "apostila", f"Liao - Histologia, p. {p}", b, "T2", s, "Mesmo conteúdo da lâmina, explicado pela função", arquivo="F21", paginas=[p])
J = {170: ("B1", "Junqueira: SNC e SNP; branca e cinzenta; neurônios excitáveis; funções"), 171: ("B2", "Junqueira: pericário, dendritos e axônio; tipos; pseudounipolar nasce bipolar; onde ficam bipolares e pseudounipolares"),
     173: ("B2", "Junqueira: núcleo claro com nucléolo central; corpúsculos de Nissl = RER e polirribossomos, mais abundantes nos motores"), 174: ("B2", "Junqueira: Golgi só no pericário; neurofilamentos; lipofuscina; dendritos sem Golgi; gêmulas e plasticidade; cone de implantação e segmento inicial"),
     175: ("B2", "Junqueira: axoplasma pobre; telodendro; fluxo anterógrado e retrógrado, cinesina e dineína; raiva; potencial de repouso e de ação; anestésicos locais bloqueiam canais de sódio"),
     176: ("B3", "Junqueira: sinapse com terminal pré, fenda e pós; axodendrítica, axossomática, axoaxônica"), 177: ("B3", "Junqueira: sinapses elétricas por junções comunicantes; sequência da sinapse química; excitatórias e inibitórias"),
     178: ("B4", "Junqueira: glia vista por impregnação; 10 por neurônio; oligodendrócitos e Schwann; astrócitos com GFAP, fibrosos e protoplasmáticos, pés vasculares; gliose"),
     179: ("B4", "Junqueira: ependimárias colunares ciliadas; micróglia de núcleo escuro alongado, vinda da medula óssea"), 180: ("B6", "Junqueira: esclerose múltipla; branca e cinzenta; córtex cerebral com 6 camadas"),
     181: ("B6", "Junqueira: cerebelo com molecular, Purkinje e granulosa; medula em H, canal central, cornos anteriores motores e posteriores sensitivos; meninges"),
     182: ("B6", "Junqueira: dura-máter, aracnoide e espaço subaracnóideo, vilosidades aracnóideas"), 184: ("B6", "Junqueira: pia-máter e pés dos astrócitos; espaços perivasculares"),
     185: ("B4", "Junqueira: BHE por junções oclusivas do endotélio não fenestrado, induzidas pelos astrócitos; plexo coroide e líquor; hidrocefalia"),
     186: ("B7", "Junqueira: fibra nervosa; amielínicas numa dobra, mielínicas em espiral; mesaxônio"), 187: ("B7", "Junqueira: mielina, nódulos de Ranvier, internódulo, Schmidt-Lanterman; amielínicas; epineuro, perineuro com junções oclusivas, endoneuro reticular; nervos mistos"),
     188: ("B7", "Junqueira: gânglios sensoriais com pseudounipolares e satélites"), 189: ("B7", "Junqueira: gânglios autônomos multipolares, intramurais, satélites incompletas"),
     193: ("B7", "Junqueira: neurônio não se divide; glia prolifera; cromatólise; degeneração e regeneração do nervo; plasticidade")}
for p, (b, s) in J.items():
    it(f"F41p{p}", "livro", f"Junqueira cap. 9, pdf {p}", b, "T2", s, "Detalhe do livro que explica a forma ou a função vista na lâmina", arquivo="F41", paginas=[p])

PSC = {}
PSC["F1"] = {str(p): "página de título ou de encerramento da aula prática, sem conteúdo" for p in (1, 2, 9, 19, 26, 31)}
PSC["F41"] = {"172": "só figuras de tipos de neurônios, já no item da pdf 171", "183": "só figuras da medula e da substância cinzenta, já no item da pdf 181", "190": "sistema nervoso autônomo: vias e mediadores são neurofisiologia (UC07), não dados na aula", "191": "sistema nervoso autônomo simpático e parassimpático: UC07, não dado na aula", "192": "parassimpático e figuras de nervo; os envoltórios já estão no item da pdf 187"}
PSC["F44"] = {str(p): "página do simulado cardiovascular, coberta na aula 08" for p in range(1, 15)}
lista = {
    "versao": 2, "revisao_feedback": 1,
    "o_que_a_aula_ensina": "Tecido nervoso: neurônio (pericário com Nissl, dendritos e espinhas, axônio com cone de implantação e transporte), tipos de neurônio, sinapse química, células da glia (astrócitos e barreira hematoencefálica, oligodendrócitos, micróglia, ependimárias, Schwann e satélites), mielina e condução saltatória, substâncias branca e cinzenta, córtex cerebral e cerebelar, medula, meninges e líquor, nervo com seus envoltórios e gânglios.",
    "onde_se_encaixa": "Aula de histologia da P1/P4 da UC02; base para neuroanatomia e neurofisiologia (UC07).",
    "o_que_lembrar": "Nissl = RER; cone de implantação dispara; multipolar, bipolar, pseudounipolar; astrócito fibroso × protoplasmático; BHE; oligodendrócito × Schwann; micróglia mesodérmica; branca × cinzenta e medula invertida; cerebelo molecular, Purkinje, granulosa; epineuro, perineuro, endoneuro; gânglio com satélites.",
    "clinica_e_tema": False, "motivo_clinica": "",
    "blocos": blocos, "itens": itens, "laminas_sem_conteudo": {},
    "paginas_sem_conteudo": PSC,
    "trechos": {"F1": "3-8,10-18,20-25,27-30", "F16": "2", "F17": "6,8,11,15", "F18": "1,3,6,8,11", "F20": "7-10", "F21": "143-164", "F27": "1-7", "F41": "170-193", "F44": "15-27"},
}
(R / "lista.json").write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "itens")
