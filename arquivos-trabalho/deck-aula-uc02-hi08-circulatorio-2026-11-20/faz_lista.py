# Gera lista.json (versão 2) da aula UC02 Histologia 08 Sistema circulatório (23 páginas de folheto, 45 lâminas).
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
    {"id": "B1", "laminas": [1, 4], "papel": "principio", "titulo": "Sistema circulatório, túnicas e endotélio"},
    {"id": "B2", "laminas": [4, 10], "papel": "principio", "titulo": "Artérias: elásticas, musculares, arteríolas, metarteríola e sistema porta"},
    {"id": "B3", "laminas": [11, 14], "papel": "principio", "titulo": "Capilares e pericitos"},
    {"id": "B4", "laminas": [15, 19], "papel": "principio", "titulo": "Veias, vênulas, válvulas e artéria × veia"},
    {"id": "B5", "laminas": [19, 22], "papel": "principio", "titulo": "Vasos linfáticos"},
    {"id": "B6", "laminas": [23, 23], "papel": "principio", "titulo": "Coração (monitoria e Junqueira)"},
]
SEM = {"23": "página só com o número da última lâmina, sem conteúdo"}

L(1, "B1", "T4", "Sistema circulatório: vascular sanguíneo (coração, artérias, arteríolas, capilares, vênulas, veias) e linfático (retorno do fluido intersticial)", "O sanguíneo troca, o linfático devolve o fluido")
L(2, "B1", "T2", "A pressão cai das artérias para as veias ao longo da sequência artéria, arteríola, capilar, vênula, veia", "A estrutura de cada vaso acompanha a pressão que ele suporta")
L(3, "B1", "T4", "Três túnicas: íntima (endotélio, lâmina basal, subendotelial, lâmina elástica interna), média (músculo liso e elastina, lâmina elástica externa) e adventícia (conjuntivo, nervos, vasa vasorum)", "Cada túnica tem um papel: revestir, contrair, ancorar")
L(4, "B1", "T2", "Endotélio: epitélio pavimentoso simples de células poligonais orientadas no sentido do fluxo, unidas por zônulas de oclusão, com permeabilidade variável", "A junção define o que passa entre as células")
L(4, "B2", "T4", "Artérias: elásticas de grande calibre (aorta, carótida comum), musculares de médio (radial, tibial, axilar, esplênica), pequenas artérias e arteríolas", "O calibre muda a composição da média", suf="b")
L(5, "B2", "T1", "Artérias elásticas têm vasa vasorum na adventícia", "A parede é grossa demais para ser nutrida só pela luz")
L(6, "B2", "T2", "Artéria elástica: muitas lâminas elásticas fenestradas concêntricas na túnica média", "Distendem na sístole e devolvem a pressão na diástole")
L(7, "B2", "T6", "Artéria muscular em corte", "Reconhecer a média muscular e a lâmina elástica interna")
L(8, "B2", "T3", "Artéria muscular × elástica em HE e no método de Weigert para elastina", "O corante de elastina mostra as lâminas")
L(9, "B2", "T2", "Arteríola: diâmetro < 0,5 mm, média de até 3–4 camadas de músculo liso, adventícia quase ausente, parede de espessura quase igual à luz", "Regula o fluxo para os capilares")
L(10, "B2", "T3", "Metarteríola; sistema porta: um vaso entre duas redes capilares, arterial no glomérulo e venoso no fígado e hipófise", "O sangue passa por dois leitos antes de voltar ao coração")
L(11, "B3", "T2", "Capilar: uma camada de células endoteliais muito permeáveis, local das trocas; pericitos ao redor", "Parede fina e fluxo lento favorecem a troca")
L(12, "B3", "T3", "Capilar contínuo: endotélio e lâmina basal contínuos; músculo, conjuntivos, nervoso, glândulas exócrinas", "Troca só por vesículas e junções")
L(13, "B3", "T3", "Capilar fenestrado: endotélio com fenestras e lâmina basal contínua; rim, intestino, glândulas endócrinas", "As fenestras deixam passar mais substâncias, para troca rápida")
L(14, "B3", "T3", "Capilar sinusoide: endotélio fenestrado e lâmina basal descontínua; fígado e órgãos hemocitopoéticos", "Com lâmina basal descontínua passam até células, como na medula")
L(15, "B4", "T3", "Veias: vênulas pós-capilares, veias, veia cava; sem lâminas elásticas, média escassa, adventícia espessa rica em colágeno, luz ampla e parede delgada", "Baixa pressão dispensa músculo e elastina")
L(16, "B4", "T3", "Artéria × veia: calibre e espessura das túnicas; artéria tem lâmina elástica interna; vasa vasorum mais numerosos nas veias", "A pressão alta pede parede muscular")
L(17, "B4", "T6", "Imagem: identificar artéria e veia", "Parede grossa e luz redonda é artéria")
L(18, "B4", "T6", "Imagem: identificar arteríola e vênula; válvulas venosas são dobras da íntima em meia-lua", "As válvulas impedem o refluxo")
L(19, "B4", "T2", "Válvulas venosas e a musculatura que comprime as veias", "O músculo empurra o sangue e a válvula não deixa voltar")
L(19, "B5", "T2", "Sistema linfático drena o fluido tecidual para o sangue; capilares e vasos linfáticos em quase todos os órgãos, exceto SNC, medula óssea, cartilagem, osso e placenta", "Devolve o excesso de fluido e proteína", suf="b")
L(20, "B5", "T6", "Imagens de vasos linfáticos", "Reconhecer luz ampla e parede fina sem hemácias")
L(21, "B5", "T3", "Vaso linfático: estrutura de veia sem separação clara das túnicas, mais válvulas, sem junções de oclusão; varizes", "Parede frouxa deixa entrar fluido e células")
L(22, "B5", "T6", "Veia de médio calibre × vaso linfático de pequeno calibre e linfáticos de grande calibre", "Comparar parede e conteúdo")

# simulado (F1): p. 1–14 cardiovascular, 15–27 nervoso
for p in range(1, 13):
    it(f"F1p{p}", "exercicio", f"Simulado cardiovascular, p. {p}", "B2" if p < 7 else "B4", "T6",
       "Simulado: identificar artéria elástica, artéria muscular, arteríola, capilar, vasa vasorum, veia, vênula e vaso linfático nas imagens",
       "O reconhecimento de cada vaso na lâmina é o que a prática e a P4 cobram", arquivo="F1", paginas=[p])
it("F1p13", "exercicio", "Simulado cardiovascular, gabarito p. 13–14", "B2", "T6", "Gabarito do simulado: elástica (aorta, carótida), muscular, arteríola, capilar, vasa vasorum, veia, vênula, linfático e fibra de Purkinje", "Lista o que cada imagem mostra", arquivo="F1", paginas=[13, 14])
# monitoria (F21)
MON = {1: ("B2", "T3", "Monitoria: artérias elásticas × musculares; vasa vasorum existem nas duas grandes"), 2: ("B6", "T3", "Monitoria: arteríolas, veias, pericitos e vênulas pós-capilares (diapedese); esqueleto fibroso como isolante elétrico; endocárdio, miocárdio, epicárdio e pericárdio"),
       3: ("B3", "T3", "Monitoria: capilares contínuo, fenestrado (diafragma) e sinusoide; sistemas porta"), 4: ("B4", "T3", "Monitoria: veias, válvulas e vasos linfáticos"),
       5: ("B6", "T3", "Monitoria: identificação e gabarito"), 6: ("B6", "T3", "Monitoria: gabarito das questões")}
for p, (b, t, s) in MON.items():
    it(f"F21p{p}", "monitoria", f"Monitoria - Circulatório, p. {p}", b, t, s, "Pegadinhas de prova sobre vasos e coração", arquivo="F21", paginas=[p])
RES = {2: ("B1", "Resumo: túnica íntima, média (a mais importante para distinguir artérias) e adventícia com vasa vasorum"), 3: ("B2", "Resumo: elásticas com 30–60 lâminas, musculares com lâmina elástica interna ondulada e até 40 camadas de músculo, arteríolas com 1–3 camadas"),
       4: ("B3", "Resumo: capilares contínuo, fenestrado e sinusoide; pericitos contráteis"), 5: ("B4", "Resumo: vênulas pós-capilares (endotélio e pericitos); veias com adventícia mais espessa e válvulas"),
       6: ("B6", "Resumo: endocárdio, miocárdio, epicárdio e fibras de Purkinje"), 7: ("B4", "Resumo comparativo de artérias, veias, vênulas e capilares"), 8: ("B5", "Resumo: vasos linfáticos com parede fina e válvulas")}
for p, (b, s) in RES.items():
    it(f"F27p{p}", "resumo", f"Questões de Histologia IX (resumo de circulatório, OCR), p. {p}", b, "T3", s, "Confirma os critérios de reconhecimento dos vasos", arquivo="F27", paginas=[p])
# P4 (F15 composta e F16 histologia)
P4 = [("F15", 1, "B2", "T6", "P4: artéria elástica × muscular em imagem; vasa vasorum também nas artérias grandes; a média é mais espessa nas artérias, não nas veias"),
      ("F15", 2, "B3", "T3", "P4: sinusoides com lâmina basal descontínua; capilares unidos por zônulas de oclusão, não por junções comunicantes"),
      ("F15", 3, "B4", "T3", "P4: válvulas são projeções da íntima; três túnicas são íntima, média e adventícia; linfáticos com estrutura parecida com a das vênulas"),
      ("F15", 7, "B5", "T6", "P4: vaso sanguíneo × vaso linfático na imagem"),
      ("F15", 8, "B1", "T6", "P4: túnicas íntima, média e adventícia na imagem; endotélio na íntima de todos os vasos"),
      ("F15", 12, "B3", "T6", "P4: artéria, veia e capilares na imagem"),
      ("F15", 15, "B5", "T3", "P4: sequência linfática capilar, vaso, linfonodo, tronco e ducto"),
      ("F16", 1, "B3", "T3", "P4 histologia: capilares contínuos trocam por vesículas pinocíticas e têm zônulas de oclusão e lâmina basal contínua"),
      ("F16", 3, "B1", "T6", "P4 histologia: túnicas na imagem e endotélio de todos os vasos"),
      ("F16", 4, "B5", "T6", "P4 histologia: vaso sanguíneo × linfático na imagem"),
      ("F16", 5, "B4", "T3", "P4 histologia: válvulas, túnicas e linfáticos (mesmas afirmações da composta)"),
      ("F16", 9, "B3", "T6", "P4 histologia: artéria, veia e capilares na imagem"),
      ("F16", 12, "B2", "T6", "P4 histologia: artéria muscular com lâminas elásticas interna e externa coradas em preto"),
      ("F16", 14, "B2", "T6", "P4 histologia: artéria elástica × muscular (mesma questão da composta)")]
for f, p, b, t, s in P4:
    it(f"{f}p{p}", "prova", f"{'P4 composta' if f == 'F15' else 'P4 histologia'}, p. {p}", b, t, s, "Prova antiga da UC02 cobra exatamente este ponto", arquivo=f, paginas=[p])
it("F18p10", "apostila", "Laminário UC2, p. 10–11", "B1", "T6", "Laminário: túnicas, artéria elástica, de médio calibre, arteríola, veias de grande e médio calibre, vênula, endocárdio, miocárdio, epicárdio, fibras elásticas", "Estruturas que o laminário pede para reconhecer", arquivo="F18", paginas=[10, 11])
LI = {181: ("B1", "Liao: sistema vascular sanguíneo e linfático"), 182: ("B1", "Liao: circulação sistêmica e pulmonar"), 183: ("B1", "Liao: artérias, arteríolas, veias, vênulas e capilares"),
      184: ("B1", "Liao: túnicas íntima, média e adventícia da artéria"), 185: ("B2", "Liao: elásticas estabilizam o fluxo, musculares controlam a resistência, arteríolas"), 186: ("B3", "Liao: metarteríolas, esfíncteres pré-capilares, pericitos, três capilares"),
      187: ("B4", "Liao: veias com adventícia predominante e válvulas"), 188: ("B6", "Liao: endocárdio, miocárdio e epicárdio")}
for p, (b, s) in LI.items():
    it(f"F19p{p}", "apostila", f"Liao - Histologia, p. {p}", b, "T2", s, "Mesmo conteúdo da lâmina, explicado pela função", arquivo="F19", paginas=[p])
J = {220: ("B1", "T2", "Junqueira: macro e microcirculação; endotélio de origem mesenquimal; só endotélio e membrana basal em capilares e vênulas pós-capilares"),
     221: ("B1", "T2", "Junqueira: funções do endotélio (angiotensina, inativação de mediadores, lipases, fatores vasoativos, VEGF, antitrombogênico)"),
     222: ("B1", "T2", "Junqueira: íntima com lâmina elástica interna fenestrada e ondulada; média helicoidal; adventícia de colágeno I; vasa vasorum mais frequentes nas veias"),
     223: ("B2", "T2", "Junqueira: artérias elásticas estabilizam o fluxo, cor amarelada, íntima rica em elastina"),
     224: ("B2", "T2", "Junqueira: 40 a 70 lâminas elásticas na média da aorta; distendem na sístole e mantêm a pressão na diástole"),
     225: ("B2", "T2", "Junqueira: seio carotídeo; artérias musculares com lâmina elástica interna proeminente"),
     226: ("B2", "T2", "Junqueira: lâmina elástica externa nas musculares maiores; arteríolas < 0,5 mm, 1–2 camadas de músculo; anastomoses arteriovenosas"),
     228: ("B3", "T2", "Junqueira: capilar de 7–9 µm, 1 a 3 células endoteliais com zônulas de oclusão"),
     229: ("B3", "T2", "Junqueira: pericitos envolvem capilares e vênulas pós-capilares"),
     230: ("B3", "T3", "Junqueira: pericitos reparam e contraem; capilares contínuo, fenestrado com diafragma, glomerular sem diafragma e sinusoide; vênulas inflamatórias permeáveis"),
     231: ("B3", "T2", "Junqueira: sinusoides no fígado e órgãos hemocitopoéticos; metarteríolas"),
     232: ("B4", "T2", "Junqueira: fluxo lento nos capilares favorece a troca; vênulas pós-capilares com junções mais frouxas"),
     233: ("B6", "T2", "Junqueira: veias, válvulas; endocárdio, camada subendocárdica com Purkinje, miocárdio, epicárdio com mesotélio, esqueleto fibroso, valvas com endotélio dos dois lados"),
     234: ("B6", "T2", "Junqueira: nodos sinoatrial e atrioventricular, feixe de His, células de Purkinje com glicogênio e poucas miofibrilas"),
     235: ("B5", "T2", "Junqueira: capilares linfáticos de fundo cego com lâmina basal incompleta, filamentos de ancoragem; vasos linfáticos sem separação de túnicas e com mais válvulas")}
for p, (b, t, s) in J.items():
    it(f"F39p{p}", "livro", f"Junqueira cap. 11, pdf {p}", b, t, s, "Detalhe do livro que explica a forma ou a função vista na lâmina", arquivo="F39", paginas=[p])

lista = {
    "versao": 2,
    "revisao_feedback": 1,
    "o_que_a_aula_ensina": "Histologia dos vasos: plano das três túnicas e o endotélio; artérias elásticas, musculares e arteríolas, metarteríola e sistemas porta; capilares contínuo, fenestrado e sinusoide com pericitos; veias e vênulas, válvulas e como distinguir artéria de veia na lâmina; vasos linfáticos; e, pela monitoria e pelo Junqueira, as camadas do coração e o sistema de condução.",
    "onde_se_encaixa": "Aula 9 da P1/P4 de Histologia da UC02; base para fisiologia cardiovascular, anatomia dos vasos (janela C) e patologia vascular.",
    "o_que_lembrar": "Íntima, média e adventícia; lâmina elástica interna; elástica × muscular × arteríola; vasa vasorum; capilar contínuo × fenestrado × sinusoide; pericito; vênula pós-capilar; veia com adventícia espessa e válvulas; linfático sem túnicas distintas e com mais válvulas; endocárdio, miocárdio, epicárdio, Purkinje.",
    "clinica_e_tema": False, "motivo_clinica": "",
    "blocos": blocos, "itens": itens, "laminas_sem_conteudo": SEM,
    "paginas_sem_conteudo": {"F1": {str(p): "página do simulado de tecido nervoso, coberta na aula de tecido nervoso" for p in range(15, 28)}},
    "trechos": {"F21": "1-6", "F15": "1-3,7,8,12,15", "F16": "1,3-5,9,12,14", "F18": "10-11", "F19": "181-188", "F27": "2-8", "F39": "220-226,228-235"},
}
(R / "lista.json").write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "itens")
