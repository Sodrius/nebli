# Gera lista.json (versão 2) da aula UC02 Histologia 10 Sistema linfático (49 lâminas).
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


def L(n, b, t, s, q, fora=""):
    it(f"L{n}", "lamina", str(n), b, t, s, q, fora=fora)


blocos = [
    {"id": "B1", "laminas": [2, 14], "papel": "principio", "titulo": "Defesa, imunidade e linfócitos"},
    {"id": "B2", "laminas": [15, 21], "papel": "principio", "titulo": "Tecido linfoide: células, arranjos, nódulos e MALT"},
    {"id": "B3", "laminas": [22, 32], "papel": "principio", "titulo": "Órgãos linfoides e timo"},
    {"id": "B4", "laminas": [33, 41], "papel": "principio", "titulo": "Linfonodo"},
    {"id": "B5", "laminas": [42, 48], "papel": "principio", "titulo": "Baço"},
]
SEM = {"1": "capa com título e nome da professora", "41": "só o link de um vídeo", "46": "lâmina em branco", "47": "só o link de um vídeo", "49": "referências bibliográficas"}

L(2, "B1", "T4", "Objetivos: origem e funções de linfócitos T e B, macrófagos e apresentadoras; distinguir tecido linfoide frouxo, denso e nodular", "Organiza o que a aula cobra em histologia")
L(3, "B3", "T4", "Órgãos linfoides primários (medula óssea, timo) produzem os linfócitos; secundários (linfonodos, baço, MALT) fazem a resposta imune", "A função separa os dois grupos")
L(4, "B1", "T2", "Constante circulação das células imunitárias entre sangue, linfa e conjuntivo", "A recirculação espalha a informação do antígeno pelo corpo")
L(5, "B1", "T2", "Função: proteger contra antígenos, distinguindo o próprio do não próprio", "Distinguir o próprio do estranho é o que evita a autoimunidade")
L(6, "B1", "T3", "Três defesas: barreiras de superfície, imunidade inata (inflamação, macrófagos, neutrófilos, NK) e adquirida", "Cada linha de defesa age num momento diferente da infecção")
L(7, "B1", "T2", "Imunidade adquirida: específica, precisa de exposição prévia e gera memória; humoral (B e anticorpos, extracelulares) e celular (T, células infectadas)", "Explica por que a segunda infecção é mais branda")
L(8, "B1", "T3", "B originam plasmócitos que produzem anticorpos; T destroem células malignas e infectadas, ajudam por interleucinas e desativam a resposta", "Divisão de trabalho entre B e T")
L(9, "B1", "T2", "Linfócitos B, T e NK nascem na medula; T amadurecem no timo e B na medula", "O local de maturação nomeia a célula")
L(10, "B1", "T6", "Imagem de linfócitos com núcleo grande e pouco citoplasma", "Reconhecer o linfócito pelo núcleo grande e redondo")
L(11, "B1", "T3", "B têm IgM e IgD na superfície e originam plasmócitos; NK (10–15%) atacam células tumorais e infectadas sem estímulo prévio", "NK pertencem à imunidade inata")
L(12, "B1", "T3", "T têm o receptor TCR; T citotóxico mata com perforinas; T helper secreta interleucinas que ativam B, citotóxicos e macrófagos", "Helper coordena, citotóxico executa")
L(13, "B1", "T3", "T reguladores evitam respostas excessivas e autoimunidade; células de memória T e B respondem mais rápido ao mesmo antígeno", "Os Treg freiam a resposta e a memória a acelera na segunda vez")
L(14, "B1", "T6", "Esquema da origem dos linfócitos e de suas funções", "Resumo visual da medula e do timo")
L(15, "B2", "T3", "Tecido linfoide: rede de células fixas (macrófagos fixos, células reticulares com fibras reticulares) e células livres (macrófagos, linfócitos, plasmócitos)", "O estroma reticular sustenta as células livres")
L(16, "B2", "T2", "Arranjos: frouxo (predomina a rede fixa, seios), denso (predominam células livres, cordões) e nodular (denso em esfera, nódulos)", "O arranjo diz onde a linfa passa e onde as células ficam")
L(17, "B2", "T6", "Imagens do tecido linfoide frouxo e denso", "Reconhecer seio e cordão")
L(18, "B2", "T6", "Imagem da rede reticular do tecido linfoide", "Fibras reticulares sustentam o órgão")
L(19, "B2", "T2", "Nódulo linfático: células livres em esfera, centro germinativo onde os linfócitos B proliferam, sem cápsula, temporário, depende de estímulo antigênico", "O centro claro é sinal de resposta ativa")
L(20, "B2", "T6", "Tecido linfático difuso, nódulos e MALT em imagem", "Reconhecer os três arranjos")
L(21, "B2", "T3", "Difuso nos sistemas digestivo, urinário, genital e respiratório; nodular em nódulos isolados, agregados intestinais, placas de Peyer no íleo e tonsilas", "Fica onde chegam antígenos de fora")
L(22, "B3", "T3", "Primários ou centrais: timo e medula óssea; secundários ou periféricos: linfonodos e baço", "Primários formam os linfócitos e secundários fazem a resposta")
L(23, "B3", "T6", "Imagem dos órgãos e vasos linfáticos do corpo", "Localiza cada órgão")
L(24, "B3", "T6", "Timo: lóbulos tímicos com células reticulares epiteliais e linfócitos", "Reconhecer os lóbulos")
L(25, "B3", "T2", "Lóbulos incompletos: córtex e medula contínuos entre lóbulos", "Os septos não chegam à medula, então os lóbulos se comunicam")
L(26, "B3", "T6", "Timo com septo, córtex e medula; poucos macrófagos, sobretudo no córtex", "Córtex escuro, medula clara")
L(27, "B3", "T2", "Células reticulares epiteliais formam o estroma e produzem hormônios; timócitos formam o parênquima", "O estroma do timo é epitelial, não conjuntivo")
L(28, "B3", "T6", "Arranjo das células reticulares epiteliais entre os timócitos", "Rede de prolongamentos unidos por desmossomos")
L(29, "B3", "T2", "Corpúsculo tímico (de Hassall) na medula: células reticulares epiteliais degeneradas; auxilia a formação dos Treg", "O Hassall é o achado exclusivo que diagnostica o timo")
L(30, "B3", "T2", "Barreira hematotímica, só no córtex, formada pelas células reticulares epiteliais: dificulta a entrada de antígenos do sangue", "A barreira protege os linfócitos T que ainda estão amadurecendo")
L(31, "B3", "T6", "Timo de idoso: involução com gordura, linfopoiese T residual", "O timo involui mas não some")
L(32, "B3", "T6", "Diagnóstico diferencial: corpúsculo de Hassall identifica o timo", "Achado exclusivo do órgão")
L(33, "B4", "T6", "Imagem dos vasos linfáticos do abdome com linfonodos", "Linfonodos no trajeto dos vasos")
L(34, "B4", "T2", "Linfonodos filtram a linfa, ficam no trajeto dos vasos linfáticos, produzem linfócitos B e fazem a recirculação", "O linfonodo é o filtro da linfa no trajeto dos vasos")
L(35, "B4", "T3", "Linfonodo: cápsula, córtex, medula e hilo", "O plano geral do órgão orienta onde procurar cada estrutura")
L(36, "B4", "T3", "Córtex: seio subcapsular, seios peritrabeculares e nódulos linfáticos", "Os seios do córtex são o caminho da linfa que acabou de entrar")
L(37, "B4", "T2", "Paracórtex timo-dependente com vênulas de endotélio alto, entrada dos linfócitos do sangue", "As vênulas de endotélio alto explicam a recirculação dos linfócitos")
L(38, "B4", "T2", "Medula: seios medulares (células reticulares e macrófagos) e cordões medulares (B, macrófagos, plasmócitos)", "Seio leva a linfa, cordão guarda as células")
L(39, "B4", "T3", "Circulação no linfonodo: aferentes na face convexa, eferente e vasos sanguíneos no hilo; córtex externo B, interno T", "Linfa entra por um lado e sai pelo hilo")
L(40, "B4", "T6", "Diagnóstico diferencial: seio subcapsular identifica o linfonodo", "Achado exclusivo do órgão")
L(42, "B5", "T2", "Baço filtra o sangue, produz linfócitos e faz a recirculação", "O baço é o filtro do sangue, interposto na circulação")
L(43, "B5", "T3", "Baço: cápsula e trabéculas; polpa branca com bainhas e nódulos e artéria central; polpa vermelha com cordões esplênicos e sinusoides", "As duas polpas do baço têm duas funções diferentes")
L(44, "B5", "T2", "Circulação: artéria trabecular, artéria central com PALS (T), periferia da polpa branca (B), arteríola penicilada, sinusoide; circulação aberta e fechada; seios da zona marginal", "O trajeto do sangue explica como o baço filtra e destrói hemácias")
L(45, "B5", "T6", "Cordão esplênico e sinusoide: circulação aberta e fechada", "Hemácias velhas ficam presas no cordão")
L(48, "B5", "T6", "Diagnóstico diferencial: nódulo linfático com artéria central identifica o baço", "Achado exclusivo do órgão")

# simulado (F2): imagens p. 1–13, gabarito p. 14–16
SIM = {1: ("B3", "Simulado 1–3: Hassall, timócito e célula reticular; seio subcapsular; nódulos linfáticos"), 2: ("B5", "Simulado 4–5: baço com nódulo e artéria central; seio peritrabecular"),
       3: ("B4", "Simulado 6–7: seio peritrabecular e subcapsular do linfonodo"), 4: ("B4", "Simulado 8: córtex e medula do linfonodo"), 5: ("B3", "Simulado 10–11: córtex e medula do timo; Hassall"),
       6: ("B3", "Simulado 12–13: Hassall; baço com nódulo e artéria central"), 7: ("B3", "Simulado 14–15: células reticulares e timócitos; Hassall"), 8: ("B5", "Simulado 16–17: baço, polpas branca e vermelha"),
       9: ("B5", "Simulado 18–19: polpas do baço; baço"), 10: ("B3", "Simulado 20–21: células reticulares e timócitos; baço"), 11: ("B5", "Simulado 22: baço com nódulo e artéria central"),
       12: ("B5", "Simulado 23–24: zona marginal entre as polpas; linfonodo com nódulos"), 13: ("B4", "Simulado 25–26: córtex e medula do linfonodo; células reticulares do timo"),
       14: ("B3", "Simulado: gabarito das questões 1 a 12"), 15: ("B5", "Simulado: gabarito das questões 12 a 23"), 16: ("B4", "Simulado: gabarito das questões 24 a 26")}
for p, (b, s) in SIM.items():
    it(f"F2p{p}", "exercicio", f"Simulado linfático, p. {p}", b, "T6", s, "Identificar a estrutura e o órgão na imagem é o que a prova cobra", arquivo="F2", paginas=[p])
RES = {1: ("B2", "Resumo: drenagem e defesa; tecido difuso, nodular, centro germinativo e zona do manto"), 2: ("B1", "Resumo: inata e adquirida; humoral e celular; T CD4 e CD8; APC e MHC I e II; B, NK, naive, Treg"),
       3: ("B3", "Resumo: timo bilobado, lóbulos incompletos, CREs com desmossomos, Hassall, barreira hematotímica, só linfáticos eferentes"), 4: ("B3", "Resumo: córtex escuro e medula clara; Hassall acidófilo; CREs de origem endodérmica"),
       5: ("B4", "Resumo: linfonodo encapsulado com trabéculas; trajeto da linfa; córtex B, paracórtex T com HEV; medula com cordões e seios"), 6: ("B4", "Resumo: cápsula, córtex com folículos e centro germinativo, medula"),
       7: ("B5", "Resumo: baço sem aferentes; polpa branca com nódulos e PALS; polpa vermelha com cordões de Billroth e sinusoides; hemocaterese"), 8: ("B2", "Resumo: tonsila palatina com criptas; placas de Peyer com células M; MALT")}
for p, (b, s) in RES.items():
    it(f"F1p{p}", "resumo", f"Resumo da Aula 9 - Sistema Linfático, p. {p}", b, "T3", s, "Confirma a função e o reconhecimento na lâmina", arquivo="F1", paginas=[p])
MON = {1: ("B2", "Monitoria: tecido difuso; folículos ricos em B; centro germinativo claro com B proliferando"), 2: ("B1", "Monitoria: inata (macrófagos, neutrófilos, NK); CD4 helper ativa o CD8; APC e MHC; baço e polpas; CD4 × CD8 × Treg"),
       3: ("B4", "Monitoria: trajeto da linfa no linfonodo; MALT difuso; completar Hassall, barreira hematotímica, HEV, PALS, cordões de Billroth, células M"),
       4: ("B4", "Monitoria: questões práticas de timo e linfonodo (cápsula, seios, folículos, paracórtex, cordões)"), 5: ("B5", "Monitoria: questões práticas do baço (artéria central, centro germinativo, coroa) e gabarito 1–4"),
       6: ("B5", "Monitoria: gabarito 5–12 (polpas do baço, trajeto da linfa)"), 7: ("B4", "Monitoria: gabarito 13–22 (seios, Hassall, CREs, HEV, PALS, cordões)")}
for p, (b, s) in MON.items():
    it(f"F24p{p}", "monitoria", f"Monitoria - Linfático, p. {p}", b, "T3", s, "Pegadinhas de prova sobre os órgãos linfoides", arquivo="F24", paginas=[p])
P = [("F16", 2, "B5", "T3", "P4: artéria central nos nódulos é exclusiva do baço; polpa branca e vermelha"), ("F16", 4, "B3", "T6", "P4: identificar o corpúsculo de Hassall"),
     ("F16", 5, "B4", "T3", "P4: seio subcapsular comunica com o peritrabecular; manto rico em B; estroma de colágeno III; mitoses nos centros germinativos"),
     ("F16", 7, "B3", "T3", "P4: Hassall de células reticuloepiteliais, pode queratinizar, só no timo; timo tem macrófagos; timo adulto involui"),
     ("F16", 15, "B4", "T3", "P4: linfonodos e nódulos linfáticos não são sinônimos; timo fica no tórax"),
     ("F17", 1, "B5", "T3", "P4 histologia: artéria central exclusiva do baço; HEV não típicas do baço; seios esplênicos com lâmina basal descontínua"),
     ("F17", 2, "B3", "T6", "P4 histologia: timo adulto involuído na imagem"), ("F17", 3, "B4", "T3", "P4 histologia: seio subcapsular não é isolado do peritrabecular"),
     ("F17", 5, "B3", "T3", "P4 histologia: Hassall de células reticuloepiteliais; há macrófagos no timo"), ("F17", 7, "B3", "T6", "P4 histologia: tecido linfático do timo e Hassall na imagem"),
     ("F17", 8, "B5", "T6", "P4 histologia: artéria central do baço na imagem"),
     ("F10", 5, "B1", "T3", "P2: plasmócitos derivam de linfócitos B"), ("F10", 6, "B1", "T3", "P2: plasmócitos na inflamação crônica"), ("F11", 1, "B2", "T3", "P2 histologia: plasmócitos são células transitórias do conjuntivo"),
     ("F5", 4, "B5", "T3", "Resumo P1: hemácias são digeridas sobretudo pelos macrófagos do baço"), ("F7", 17, "B1", "T3", "Resumo P2: plasmócito com citoplasma basófilo, vindo de B; linfócitos circulam entre compartimentos"),
     ("F7", 18, "B1", "T3", "Resumo P2: linfócitos B, T e NK")]
for f, p, b, t, s in P:
    it(f"{f}p{p}", "prova", f"{f} p. {p}", b, t, s, "Prova ou resumo de prova da UC02 cobra este ponto", arquivo=f, paginas=[p])
it("F19p11", "apostila", "Laminário UC2, p. 11–13", "B4", "T6", "Laminário: vaso linfático, córtex, medula, cápsula, seio subcapsular, trabécula e seio trabecular do linfonodo; timo, córtex, medula, trabécula e Hassall; baço, polpas, arteríola central e penicilada", "Estruturas que o laminário pede para reconhecer", arquivo="F19", paginas=[11, 12, 13])
LI = {166: ("B1", "Liao: barreiras, imunidade inata e adquirida"), 167: ("B1", "Liao: células do sistema imune, B, T e NK, citotóxicos e helper"), 168: ("B2", "Liao: estroma de fibras reticulares, células fixas e livres"),
      169: ("B2", "Liao: arranjos frouxo (seios), denso (cordões) e nodular"), 170: ("B2", "Liao: nódulos temporários sem cápsula, centros germinativos, placas de Peyer e tonsilas"),
      172: ("B4", "Liao: linfonodo com cápsula e trabéculas, córtex externo B e interno T com HEV"), 173: ("B4", "Liao: córtex superficial com nódulos, profundo com T, medula com cordões e seios"),
      174: ("B4", "Liao: trajeto da linfa do aferente ao eferente; HEV permitem a diapedese"), 175: ("B3", "Liao: timo com seleção e deleção de T autorreativos, lóbulos incompletos"),
      176: ("B3", "Liao: córtex basófilo e medula com CREs e Hassall queratinizados"), 177: ("B5", "Liao: baço em polpas, vermelha elimina hemácias, branca imunológica"),
      178: ("B5", "Liao: nódulos esplênicos com artéria central excêntrica e PALS de T"), 179: ("B5", "Liao: circulação do baço, artérias peniciladas, circulação aberta e fechada")}
for p, (b, s) in LI.items():
    it(f"F20p{p}", "apostila", f"Liao - Histologia, p. {p}", b, "T2", s, "Mesmo conteúdo da lâmina, explicado pela função", arquivo="F20", paginas=[p])
J = {272: ("B1", "Junqueira: sistema imunitário distingue próprio de estranho; MALT"), 273: ("B1", "Junqueira: T amadurecem no timo e B saem maduros da medula; órgãos centrais e periféricos; resposta humoral e celular"),
     274: ("B1", "Junqueira: anticorpos feitos por plasmócitos; imunoglobulinas"), 275: ("B1", "Junqueira: IgG, IgA, IgM, IgE, IgD; linfócitos B com IgM e T com TCR"),
     276: ("B1", "Junqueira: origem dos linfócitos; bursa de Fabricius e timo"), 277: ("B1", "Junqueira: B 5–10% e T 65–75% dos linfócitos do sangue; helper, supressor, citotóxico com perforinas; NK; B e T não se distinguem na lâmina"),
     278: ("B1", "Junqueira: APC com MHC II, células dendríticas, foliculares dendríticas; MHC I e II"),
     281: ("B3", "Junqueira: timo linfoepitelial no mediastino, sem nódulos; córtex escuro e medula clara; origem dupla; CREs com desmossomos e queratina"),
     283: ("B3", "Junqueira: Hassall de 30–150 µm; barreira hematotímica só no córtex; só linfáticos eferentes"), 284: ("B3", "Junqueira: involução com a idade; mais de 95% dos T eliminados por apoptose"),
     285: ("B3", "Junqueira: áreas timo-dependentes; hormônios tímicos"), 286: ("B4", "Junqueira: linfonodo em forma de rim, hilo, estroma reticular"),
     287: ("B4", "Junqueira: linfa unidirecional; córtex com seios e nódulos de B; células foliculares dendríticas"), 288: ("B4", "Junqueira: paracórtex com T; medula com cordões de B e plasmócitos e seios"),
     289: ("B4", "Junqueira: linfonodo filtra a linfa"), 290: ("B4", "Junqueira: seios lentificam a linfa para a fagocitose; HEV cuboides para a recirculação; baço é o maior órgão linfoide, interposto no sangue"),
     292: ("B5", "Junqueira: polpa branca descontínua, cordões de Billroth e sinusoides; artérias centrais com bainha linfática"), 293: ("B5", "Junqueira: arteríolas peniciladas, elipsoides, circulação aberta favorecida no ser humano"),
     294: ("B5", "Junqueira: PALS com T, nódulos com B; zona marginal; cordões e sinusoides com lâmina basal descontínua; funções do baço"),
     295: ("B5", "Junqueira: hemocaterese pelos macrófagos dos cordões"), 296: ("B2", "Junqueira: MALT e tonsilas")}
for p, (b, s) in J.items():
    it(f"F40p{p}", "livro", f"Junqueira cap. 14, pdf {p}", b, "T2", s, "Detalhe do livro que explica a forma ou a função vista na lâmina", arquivo="F40", paginas=[p])

lista = {
    "versao": 2, "revisao_feedback": 1,
    "o_que_a_aula_ensina": "Histologia do sistema linfático: linfócitos B, T e NK e seus papéis; tecido linfoide frouxo, denso e nodular, nódulos e MALT; timo (lóbulos, córtex e medula, células reticulares epiteliais, Hassall, barreira hematotímica, involução); linfonodo (cápsula, seios, córtex com nódulos, paracórtex com vênulas de endotélio alto, medula, trajeto da linfa); baço (polpa branca com artéria central e PALS, polpa vermelha com cordões e sinusoides, circulação, hemocaterese) e o diagnóstico de cada órgão.",
    "onde_se_encaixa": "Última aula de histologia da P1/P4 da UC02; base para a imunologia.",
    "o_que_lembrar": "Hassall = timo; seio subcapsular = linfonodo; nódulo com artéria central = baço; córtex B, paracórtex T com HEV; PALS de T; cordões de Billroth e hemocaterese; barreira hematotímica só no córtex.",
    "clinica_e_tema": False, "motivo_clinica": "",
    "blocos": blocos, "itens": itens, "laminas_sem_conteudo": SEM,
    "paginas_sem_conteudo": {"F20": {"171": "vasos linfáticos, cobertos na aula 08 de sistema circulatório"}, "F40": {"279": "processamento de antígeno e transplante: imunologia, não dados na aula", "280": "citocinas e doenças autoimunes: imunologia, não dados na aula", "282": "sistema do complemento: imunologia, não dado na aula; a figura do timo está no item da pdf 281", "291": "imunodeficiências no linfonodo: clínica, não dada na aula"}},
    "trechos": {"F5": "4", "F7": "17-18", "F10": "5-6", "F11": "1", "F16": "2,4,5,7,15", "F17": "1-3,5,7,8", "F19": "11-13", "F20": "166-179", "F24": "1-7", "F40": "272-296"},
}
(R / "lista.json").write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "itens")
