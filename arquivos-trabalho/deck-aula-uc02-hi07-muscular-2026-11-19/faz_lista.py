# Gera lista.json (versão 2) da aula UC02 Histologia 07 Tecido muscular (59 lâminas teóricas + 19 da aula prática).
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


def L(n, b, t, s, q="", fora=""):
    it(f"L{n}", "lamina", str(n), b, t, s, q, fora=fora)


blocos = [
    {"id": "B1", "laminas": [2, 6], "papel": "principio", "titulo": "Tipos de músculo e nomenclatura"},
    {"id": "B2", "laminas": [7, 9], "papel": "principio", "titulo": "Esquelético: bainhas conjuntivas e fibra"},
    {"id": "B3", "laminas": [10, 16], "papel": "principio", "titulo": "Sarcômero e filamentos"},
    {"id": "B4", "laminas": [17, 27], "papel": "principio", "titulo": "Túbulos T, tríade, acoplamento e unidade motora"},
    {"id": "B5", "laminas": [28, 40], "papel": "principio", "titulo": "Esquelético: reconhecimento, proprioceptores, regeneração e junção músculo-tendão"},
    {"id": "B6", "laminas": [41, 50], "papel": "principio", "titulo": "Cardíaco"},
    {"id": "B7", "laminas": [51, 57], "papel": "principio", "titulo": "Liso"},
    {"id": "B8", "laminas": [59, 59], "papel": "resumo", "titulo": "Prática: o que identificar"},
]
SEM = {"1": "capa", "3": "imagem humorística sem conteúdo", "4": "foto de hipertrofia por mutação da miostatina, curiosidade sem texto a cobrar (a hipertrofia entra em L36)",
       "17": "título (sarcoplasma e túbulos T)", "20": "eletromicrografia das bandas, repete L19", "21": "eletromicrografia da tríade, repete L18", "22": "lâmina preta (vídeo)",
       "24": "pergunta que abre L26", "25": "eletromicrografia da placa motora, entra em L26", "37": "imagem humorística sem conteúdo", "39": "imagem humorística sem conteúdo",
       "41": "título (cardíaco)", "43": "eletromicrografia do cardíaco, repete L44", "50": "corte de cardíaco, repete L48", "56": "músculo de inseto (curiosidade), fora da histologia humana",
       "57": "imagem humorística sem conteúdo", "58": "bibliografia (referência declarada: Junqueira cap. 10)"}

# B1
L(2, "B1", "T4", "Tecido muscular é mesodérmico e faz os movimentos; três tipos: liso, estriado esquelético e estriado cardíaco, com morfologia e função distintas", "O arranjo dos filamentos e o controle definem cada tipo")
L(5, "B1", "T3", "Esquelético: contração rápida, descontínua e voluntária; cardíaco: forte, contínua e involuntária; liso: fraca, lenta e involuntária", "A função de cada órgão pede um tipo de contração")
L(6, "B1", "T4", "Nomes especiais: sarcolema (membrana), sarcoplasma (citoplasma), retículo sarcoplasmático (retículo liso), sarcossoma (mitocôndria)", "O prefixo sarco- marca a célula muscular")
# B2
L(7, "B2", "T4", "Bainhas do esquelético: epimísio envolve o músculo, perimísio cada fascículo, endomísio cada fibra (fibras reticulares e lâmina basal)", "O conjuntivo une as fibras e transmite a força ao tendão")
L(8, "B2", "T2", "Vasos e nervos usam as bainhas de conjuntivo para alcançar as fibras", "As bainhas são as vias de entrada")
L(9, "B2", "T6", "Fibra em corte transversal com núcleo periférico, miofibrilas, perimísio, endomísio e célula satélite", "Reconhecer as estruturas da fibra")
# B3
L(10, "B3", "T1", "Miofibrilas são feitas de sarcômeros repetidos; o sarcômero é a unidade de contração", "A repetição dos sarcômeros gera a estria")
L(11, "B3", "T4", "Filamento fino: actina, tropomiosina e troponina (TnI, TnC, TnT)", "Tropomiosina e troponina regulam o acesso da miosina")
L(12, "B3", "T2", "Disco Z com α-actinina ancora a actina; linha M com creatina quinase sustenta a miosina; bandas I, A e zona H", "Proteínas de suporte mantêm o arranjo dos filamentos")
L(13, "B3", "T1", "Miosina: moléculas associadas sem ligação covalente em filamento bipolar, cabeças com sítio para actina", "As cabeças fazem as pontes com a actina")
L(14, "B3", "T2", "Titina vai do disco Z à linha M e mantém os filamentos espessos centrados; nebulina acompanha o fino e regula seu comprimento", "São réguas e molas do sarcômero")
L(15, "B3", "T2", "Sem Ca2+, a tropomiosina cobre o sítio da actina; com Ca2+ na troponina, o sítio é exposto à cabeça da miosina", "O cálcio é o gatilho da contração")
L(16, "B3", "T2", "Na contração o comprimento dos filamentos não muda; o sarcômero encurta pelo deslizamento", "Filamentos deslizam, não encolhem")
# B4
L(18, "B4", "T2", "Túbulos T são invaginações do sarcolema; com duas cisternas do retículo sarcoplasmático formam a tríade, na junção A-I", "Levam o potencial ao interior da fibra para contração uniforme")
L(19, "B4", "T3", "Banda I só actina, banda A com miosina; sarcômero entre dois discos Z; núcleos periféricos", "A sobreposição dos filamentos dá as bandas")
L(23, "B4", "T4", "Fibra esquelética: sincício multinucleado, 10–100 µm de diâmetro, núcleos periféricos, lâmina basal e células satélite, túbulos T e tríades, 80% miofibrilas e mitocôndrias", "A fusão de mioblastos explica os muitos núcleos")
L(26, "B4", "T4", "Acoplamento: acetilcolina na placa motora despolariza o sarcolema, o potencial desce pelos túbulos T, as tríades liberam Ca2+ do retículo, o Ca2+ liga a troponina C", "Cada passo leva o sinal até os filamentos")
L(27, "B4", "T2", "Unidade motora = neurônio motor + fibras que inerva; poucas fibras por unidade dão controle fino", "Força e precisão dependem do tamanho das unidades")
# B5
L(28, "B5", "T6", "Esquelético em corte transversal (fibras poligonais, núcleos periféricos) e longitudinal (estrias)", "Reconhecer pelo núcleo e pela estria")
L(29, "B5", "T6", "Esquelético longitudinal com núcleos periféricos e estrias", "Reconhecer pelo núcleo e pela estria")
L(30, "B5", "T6", "Esquelético em corte transversal", "Fibras grandes poligonais com núcleos na borda")
L(31, "B5", "T6", "Esquelético em corte longitudinal", "Estrias transversais e núcleos na periferia")
L(32, "B5", "T1", "Fuso neuromuscular: proprioceptor de comprimento entre as fibras", "Informa a medula sobre o estiramento")
L(33, "B5", "T1", "Órgão tendinoso de Golgi: proprioceptor de tensão no tendão", "Informa a força exercida sobre o tendão")
L(34, "B5", "T2", "Regeneração parcial do esquelético pela diferenciação das células satélite", "As fibras não se dividem, então o reparo depende das células de reserva")
L(35, "B5", "T6", "Célula satélite entre a lâmina basal e a fibra (eletromicrografia)", "Localização da célula de reserva")
L(36, "B5", "T2", "Diâmetro da fibra varia com sexo, nutrição, idade e atividade; o músculo cresce por hipertrofia (síntese de miofilamentos), sem mitose", "Fibra esquelética não se divide")
L(38, "B5", "T1", "Rabdomiólise: destruição rápida do músculo libera mioglobina, que lesa o rim, e eleva a creatina quinase", "Conteúdo da fibra vai ao sangue")
L(40, "B5", "T6", "Junção músculo-tendão: fibras colágenas inseridas em dobras do sarcolema", "Transmite a força ao tendão")
# B6
L(42, "B6", "T4", "Disco intercalar: zônula de adesão, desmossomo e junção comunicante", "Une as células mecanicamente e eletricamente")
L(44, "B6", "T3", "Cardiócito: núcleo central, disco intercalar, muitas mitocôndrias", "Diferenças que o separam do esquelético")
L(45, "B6", "T2", "No disco, a parte transversal tem zônulas de adesão e desmossomos; a longitudinal, junções comunicantes", "Força passa pela transversal, íons pela longitudinal")
L(46, "B6", "T4", "Cardiócitos ramificados, 1–2 núcleos centrais, túbulos T no disco Z e maiores, retículo menos extenso, díades, mitocôndrias abundantes, secretam hormônio natriurético", "Metabolismo aeróbio contínuo e células acopladas")
L(47, "B6", "T6", "Cardíaco em corte longitudinal com discos intercalares", "Reconhecer o disco")
L(48, "B6", "T6", "Cardíaco em corte transversal com núcleos centrais", "Reconhecer o núcleo central")
L(49, "B6", "T6", "Fibras de Purkinje no coração", "Células modificadas de condução")
# B7
L(51, "B7", "T1", "Liso: células fusiformes e afiladas, núcleo central", "Sem sarcômero os filamentos não se alinham, por isso não há estria")
L(52, "B7", "T2", "Liso: cavéolas fazem papel de túbulo T, junções comunicantes, lâmina basal transmite tensão, Ca2+ do meio externo, quinase da cadeia leve da miosina; responde a hormônio, nervo e estiramento", "Sem túbulos T nem troponina, o controle é mais lento e difuso")
L(53, "B7", "T2", "Liso: trama de miosina II, actina e filamentos intermediários (desmina e vimentina) presos a corpos densos com α-actinina", "Corpos densos equivalem ao disco Z")
L(54, "B7", "T6", "Célula lisa relaxada e contraída: o núcleo se deforma", "A contração puxa os corpos densos")
L(55, "B7", "T6", "Liso em corte longitudinal e transversal", "Reconhecer o liso")
L(59, "B8", "T4", "Prática: identificar epimísio, perimísio, endomísio, miofibrilas e núcleos periféricos no esquelético; discos intercalares, Purkinje e núcleos centrais no cardíaco; o liso", "Lista do que se cobra na lâmina")

# aula prática (F3)
PR = {3: ("B5", "T3", "Prática: esquelético bem acidófilo, fibras grandes, vários núcleos periféricos, estrias"),
      4: ("B5", "T6", "Prática: células satélite × núcleos das fibras esqueléticas"),
      5: ("B5", "T6", "Prática: núcleos de fibroblastos × núcleos das fibras esqueléticas"),
      7: ("B2", "T6", "Prática: perimísio, endomísio e epimísio no corte transversal"),
      8: ("B5", "T6", "Prática: fuso muscular com cápsula e fibras intrafusais"),
      12: ("B6", "T3", "Prática: cardíaco com 1–2 núcleos centrais, fibras menores, irregulares e ramificadas, discos intercalares"),
      13: ("B6", "T6", "Prática: discos intercalares em HE"),
      14: ("B6", "T6", "Prática: discos intercalares em PTAH"),
      15: ("B6", "T6", "Prática: células de Purkinje em PTAH"),
      17: ("B7", "T3", "Prática: liso transversal com células pequenas e núcleo central com halo; longitudinal sem estria, núcleo único central, saca-rolhas na contraída"),
      19: ("B7", "T6", "Prática: intestino com liso em corte longitudinal e transversal, conjuntivo denso e epitélio")}
for p, (b, t, s) in PR.items():
    it(f"F3p{p}", "apostila", f"Tecido muscular, aula prática, p. {p}", b, t, s, "Critério de reconhecimento que a prática cobra na lâmina", arquivo="F3", paginas=[p])
it("F5p1", "resumo", "Mapa mental de tecido muscular", "B1", "T4", "Mapa mental: mesmo motor actina-miosina-ATP-Ca2+ nos três; esquelético sincício com núcleos periféricos; organização músculo→fascículo→fibra→miofibrila→sarcômero; cardíaco com díade e cálcio que induz cálcio; liso com calmodulina", "Resume as diferenças de organização e controle", arquivo="F5", paginas=[1])
P3 = [("a", "B6", "T3", "P3: o cardíaco tem normalmente um ou dois núcleos centrais (verdadeiro)"),
      ("b", "B7", "T2", "P3: no liso o Ca2+ liga a calmodulina, não a troponina, que o liso não tem (falso que ambos usem troponina)"),
      ("c", "B4", "T2", "P3: a fenda sináptica da placa motora tem lâmina basal (falso que não tenha)"),
      ("d", "B2", "T3", "P3: endomísio envolve cada fibra e perimísio cada feixe (a afirmação trocada é falsa)"),
      ("e", "B4", "T2", "P3: túbulos T conduzem o potencial de ação; miofibrilas com sarcômeros não existem no liso; o esquelético tem núcleos periféricos e conjuntivo; o retículo guarda Ca2+, não sarcômeros")]
for x, b, t, s in P3:
    it(f"F15p3{x}", "prova", "P3 composta online turma 108, p. 3", b, t, s, "Prova antiga da UC02 cobra exatamente este ponto", arquivo="F15", paginas=[3])
for p, b, s in [(4, "B5", "Laminário: visão geral do esquelético e do liso"), (5, "B6", "Laminário: visão geral do cardíaco, epimísio, perimísio e endomísio, miócito e núcleo, estrias, disco intercalar, esquelético e cardíaco"), (6, "B7", "Laminário: tecido muscular liso")]:
    it(f"F21p{p}", "apostila", f"Laminário UC2, p. {p}", b, "T6", s, "Estruturas que o laminário pede para reconhecer", arquivo="F21", paginas=[p])
LI = {121: ("B1", "Liao: mesodérmico, mioblastos sob controle da miostatina se fundem em miotubos"), 122: ("B1", "Liao: três tipos e onde ficam"), 123: ("B2", "Liao: fascículos, fibras multinucleadas por fusão, núcleo periférico"),
      124: ("B5", "Liao: vascularizado e inervado, bandas I e A, células satélite"), 125: ("B2", "Liao: epimísio, perimísio e endomísio"), 126: ("B3", "Liao: miofibrilas, sarcômero, disco Z, linha M e zona H"),
      127: ("B3", "Liao: tropomiosina e troponina nos filamentos finos"), 128: ("B3", "Liao: filamento espesso de miosina com cabeça"), 129: ("B3", "Liao: ciclo de pontes cruzadas com ATP"),
      130: ("B3", "Liao: discos Z se aproximam pelo encurtamento do sarcômero"), 131: ("B3", "Liao: Ca2+ na troponina C desloca a tropomiosina"), 132: ("B4", "Liao: retículo sarcoplasmático, túbulos T e tríade na junção A-I"),
      133: ("B4", "Liao: junção neuromuscular, acetilcolina e acetilcolinesterase"), 134: ("B5", "Liao: fibras vermelhas oxidativas e brancas glicolíticas"), 135: ("B5", "Liao: fusos neuromusculares e órgãos tendinosos"),
      136: ("B5", "Liao: regeneração por células satélite, sem proliferação; hipertrofia"), 137: ("B5", "Liao: junção músculo-tendão com dobras"), 138: ("B6", "Liao: díades no disco Z e discos intercalares"),
      139: ("B6", "Liao: cardiócitos uni ou binucleados com núcleo central"), 140: ("B6", "Liao: fibras de Purkinje conduzem o estímulo"), 141: ("B7", "Liao: liso fusiforme, núcleo central em saca-rolhas, corpos densos e miosina II")}
for p, (b, s) in LI.items():
    it(f"F22p{p}", "apostila", f"Liao - Histologia, p. {p}", b, "T2", s, "Mesmo conteúdo da lâmina, explicado pela função", arquivo="F22", paginas=[p])
J = {198: ("B1", "T3", "Junqueira: três tipos; esquelético até 30 cm, 10–100 µm, multinucleado por fusão de mioblastos, núcleos periféricos; hipertrofia × hiperplasia (só o liso faz hiperplasia)"),
     199: ("B2", "T2", "Junqueira: epimísio, perimísio e endomísio (lâmina basal + fibras reticulares); conjuntivo transmite a força; bandas A anisotrópica e I isotrópica, linha Z, sarcômero 2,5 µm, banda H"),
     201: ("B3", "T2", "Junqueira: miofibrilas de 1–2 µm; desmina liga miofibrilas; distrofina liga actina ao sarcolema (Duchenne)"),
     202: ("B3", "T3", "Junqueira: banda I só finos, A finos e grossos, H só grossos; hexágono; actina, tropomiosina, troponina e miosina; actina F de actina G"),
     203: ("B3", "T2", "Junqueira: troponina TnT, TnC, TnI; cabeça da miosina com ATPase; linha M com creatinoquinase; pontes transversais"),
     204: ("B4", "T2", "Junqueira: retículo sarcoplasmático guarda e libera Ca2+ passivamente e recapta com gasto de energia"),
     206: ("B4", "T2", "Junqueira: sistema T garante contração uniforme; tríade; deslizamento sem mudar o comprimento dos filamentos"),
     209: ("B4", "T2", "Junqueira: ATP solta a miosina (rigor mortis sem ATP); bandas I e H diminuem; placa motora com acetilcolina e dobras juncionais"),
     210: ("B5", "T2", "Junqueira: colinesterase; miastenia; unidade motora; fusos musculares com fibras intrafusais"),
     211: ("B6", "T2", "Junqueira: órgão tendinoso; fibras tipo I e II; cardíaco ramificado com 1–2 núcleos centrais e discos intercalares"),
     213: ("B6", "T2", "Junqueira: díades; mitocôndrias 40% do volume cardíaco; grânulos de peptídio natriurético; liso fusiforme com lâmina basal, fibras reticulares, cavéolas e corpos densos"),
     215: ("B6", "T2", "Junqueira: zônulas e desmossomos na parte transversal do disco, junções comunicantes na longitudinal; liso sem sarcômero nem troponina"),
     216: ("B7", "T2", "Junqueira: no liso o Ca2+ vem de fora, liga a calmodulina, ativa a quinase da cadeia leve da miosina II"),
     217: ("B7", "T2", "Junqueira: filamentos presos a desmina e vimentina e aos corpos densos com α-actinina; o liso sintetiza colágeno III, elastina e proteoglicanos; sem placa motora")}
for p, (b, t, s) in J.items():
    it(f"F42p{p}", "livro", f"Junqueira cap. 10, pdf {p}", b, t, s, "Detalhe do livro que explica a forma ou a função vista na lâmina", arquivo="F42", paginas=[p])

lista = {
    "versao": 2,
    "revisao_feedback": 1,
    "o_que_a_aula_ensina": "Os três tecidos musculares e como reconhecê-los: esquelético (bainhas, fibra multinucleada com núcleos periféricos, sarcômero com bandas e filamentos, túbulos T e tríade, acoplamento excitação-contração, unidade motora, proprioceptores, regeneração por células satélite), cardíaco (núcleo central, disco intercalar e suas junções, díades, Purkinje) e liso (fusiforme, sem sarcômero, corpos densos, calmodulina).",
    "onde_se_encaixa": "Aula 7 da P1 de Histologia da UC02; base para fisiologia muscular e cardíaca, anatomia dos músculos (janela C) e histologia dos vasos e órgãos ocos.",
    "o_que_lembrar": "Epimísio, perimísio, endomísio; núcleo periférico × central; banda I, A, H, linha Z e M; troponina e tropomiosina; túbulo T e tríade na junção A-I; díade no cardíaco; disco intercalar com zônula, desmossomo e junção comunicante; liso com corpos densos, cavéolas e calmodulina; células satélite; fuso e órgão tendinoso.",
    "clinica_e_tema": False, "motivo_clinica": "",
    "blocos": blocos, "itens": itens, "laminas_sem_conteudo": SEM,
    "paginas_sem_conteudo": {"F3": {"1": "capa da aula prática", "2": "pergunta que abre a p. 3", "6": "pergunta que abre a p. 7", "9": "repete a p. 8 (fuso)", "10": "imagem sem resposta, aberta na p. 12",
                                    "11": "pergunta que abre a p. 12", "16": "imagem sem resposta, aberta na p. 17", "18": "pergunta que abre a p. 19"},
                             "F42": {"200": "figuras de bainhas e capilares, repetem o texto da p. 199", "205": "figuras dos filamentos, repetem a p. 203", "207": "eletromicrografias do sistema T, repetem a p. 206",
                                     "208": "diagrama da fibra, repete a p. 206", "212": "figura da mioglobina na língua e início do cardíaco, coberto pela p. 211", "214": "figuras do disco intercalar, repetem a p. 215"}},
    "trechos": {"F15": "3", "F21": "4-6", "F22": "121-141", "F42": "198-217"},
}
(R / "lista.json").write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "itens")
