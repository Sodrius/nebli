import json, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
d = json.loads((R / "lista.json").read_text())
d["o_que_a_aula_ensina"] = ("Implantação do blastocisto (progesterona e decídua, janela de implantação, aposição, adesão e invasão, trofoblasto em citotrofoblasto e sinciciotrofoblasto que invade, abre capilares e faz hCG, vilosidades coriônicas, disco bilaminar com epiblasto e hipoblasto) "
  "e gastrulação: reorganização do epiblasto que traz precursores de endoderma e mesoderma para dentro, linha primitiva e nó primitivo como porta de entrada, epiblasto formando os três folhetos (ectoderma fica, mesoderma no meio, endoderma substitui o hipoblasto), hipoblasto deslocado para tecidos extraembrionários, "
  "e as subdivisões do mesoderma (paraxial → somitos: vértebras, costelas, músculo esquelético, derme; intermediário → rins e gônadas; lateral → vasos, sangue, serosas e anexos) com os derivados de cada folheto.")
d["onde_se_encaixa"] = "Continua a Embriologia I (blastocisto); prepara a Embriologia III (notocorda, neurulação, dobramentos) e a histologia e anatomia de cada órgão pela origem."
d["o_que_lembrar"] = "Tudo do embrião vem do epiblasto; a linha primitiva é a porta de entrada; o hipoblasto vira saco vitelino; sinciciotrofoblasto invade e faz hCG; ectoderma: pele, SNC, crista neural; mesoderma: músculo, osso, rim, sangue; endoderma: tubo digestório e respiratório."
d["clinica_e_tema"] = False
d["blocos"] = [
 {"id": "B1", "papel": "principio", "titulo": "Implantação e disco bilaminar"},
 {"id": "B2", "papel": "principio", "titulo": "Gastrulação: linha primitiva e formação dos três folhetos"},
 {"id": "B3", "papel": "principio", "titulo": "Destino dos folhetos e subdivisões do mesoderma"},
]
def L(n, b, t, s, p=""): return {"id": f"L{n}", "fonte": "lamina", "ref": str(n), "bloco": b, "saber": s, "tipo": t, "fora": "", "porque": p}
def M(i, f, ref, arq, pg, b, t, s, p="", fora=""): return {"id": i, "fonte": f, "ref": ref, "arquivo": arq, "paginas": pg, "bloco": b, "saber": s, "tipo": t, "fora": fora, "porque": p}
I = [
 L(1, "B2", "T1", "Gastrulação é o evento mais importante da vida (Wolpert), porque organiza o plano do corpo", "sem gastrulação não há folhetos nem eixos"),
 L(2, "B2", "T1", "Gastrulação reorganiza as células da blástula: elas assumem novas posições, o plano do corpo se estabelece por morfogênese e sinalização, precursores de endoderma e mesoderma vão para dentro e os de pele e sistema nervoso ficam fora", "a posição final decide o destino"),
 L(3, "B2", "T4", "Eventos da gastrulação: início da morfogênese, linha primitiva, notocorda (indução da neurulação), folhetos e orientação dos eixos, por movimentos celulares coordenados", "cada evento prepara o seguinte"),
 L(4, "B2", "T2", "O desenvolvimento combina divisão, morfogênese e diferenciação, em sequência: gastrulação, neurulação, dobramento do corpo, fechamento do tubo endodérmico e expansão do âmnio", "a forma do corpo se monta antes dos órgãos"),
 L(6, "B2", "T1", "O epiblasto gera os três folhetos (ectoderma, mesoderma, endoderma); o hipoblasto forma tecidos extraembrionários", "só o epiblasto contribui para o corpo do embrião"),
 L(7, "B2", "T1", "As células do epiblasto entram pela linha primitiva; o nó primitivo fica na extremidade anterior dela", "a linha marca o eixo cefalocaudal"),
 L(8, "B2", "T4", "Células do epiblasto que migram para o espaço do meio formam o mesoderma; as que entram na camada do hipoblasto formam o endoderma; as que ficam formam o ectoderma; o hipoblasto é deslocado lateralmente", "o lugar onde a célula para decide o folheto"),
 L(9, "B2", "T4", "Disco bilaminar entre o âmnio (sobre o epiblasto) e o saco vitelino (sob o hipoblasto); na gastrulação o epiblasto migra para o espaço entre as camadas e para dentro do hipoblasto", "as cavidades ficam dos dois lados do disco"),
 L(22, "B3", "T4", "Subdivisões do mesoderma: notocorda (axial), paraxial (somitos), intermediário e lateral (somático e visceral); somitos formam vértebras, costelas, derme e músculo esquelético", "a distância da linha média decide o destino"),
 L(23, "B3", "T4", "Destinos: paraxial → músculo, esqueleto e derme; intermediário → rins e gônadas; lateral → sistema vascular e hematopoiético, pleura e peritônio, anexos extraembrionários", "cada faixa do mesoderma forma um grupo de tecidos"),
 L(35, "B2", "T4", "Modelo de origami: ectoderma (azul), mesoderma (vermelho), endoderma (amarelo), pregas neurais e ectoderma de superfície", "as cores marcam o folheto de cada estrutura"),
 L(36, "B3", "T4", "No corte do embrião: tubo neural, notocorda, mesoderma intermediário, mesoderma lateral e esplancnopleura", "a posição transversal mostra os derivados"),
 L(37, "B3", "T4", "Mesoderma intermediário, somitos e placa do mesoderma lateral (somático e visceral) lado a lado", "da linha média para fora muda o destino do mesoderma"),
]
M_ = [
 M("M1", "apostila", "monitoria gastrulação p. 1", "F24", [1], "B2", "T1", "Na gastrulação as células mudam de posição, o embrião ganha organização espacial, surgem os folhetos e os eixos", "é a passagem de um conjunto de células a um plano de corpo"),
 M("M2", "apostila", "monitoria gastrulação p. 1-2", "F24", [1, 2], "B3", "T4", "Ectoderma (fora): epiderme, sistema nervoso, crista neural; mesoderma (meio): notocorda, músculo, rins, sangue, vasos, gônadas, derme, esqueleto; endoderma (dentro): tubo digestório, faringe, tubo respiratório", "a camada indica a posição e o destino"),
 M("M3", "apostila", "monitoria gastrulação p. 2", "F24", [2], "B2", "T2", "Epiblasto que fica em cima → ectoderma; que migra para o meio → mesoderma; que substitui o hipoblasto → endoderma; hipoblasto deslocado → vesícula vitelínica; linha primitiva como porta de entrada e nó primitivo na ponta anterior", "a migração pela linha primitiva distribui as células"),
 M("M4", "apostila", "monitoria gastrulação p. 2-3", "F24", [2, 3], "B2", "T4", "Movimentos celulares: invaginação, ingressão, involução, epibolia, intercalação, extensão convergente; eventos associados preparam neurulação e dobramento", "as células mudam de forma e posição de modo coordenado"),
 M("M5", "livro", "Liao p. 33-35", "F20", [33, 34, 35], "B1", "T1", "Implantação a partir do 7º dia; a progesterona do corpo lúteo transforma o endométrio (decídua com células deciduais imunes e endócrinas); implantação intersticial na janela de receptividade, sincronizada com a saída da ZP", "o útero só aceita o embrião num período curto"),
 M("M6", "livro", "Liao p. 36-38", "F20", [36, 37, 38], "B1", "T2", "Fases: aposição (sinais trocados), adesão (ligantes e receptores), invasão (sinciciotrofoblasto invade o estroma); o trofoblasto se divide em citotrofoblasto (proliferação) e sinciciotrofoblasto (fusão); disco bilaminar com epiblasto colunar e hipoblasto cúbico", "o contato dispara a diferenciação do trofoblasto"),
 M("M7", "livro", "Liao p. 39-40", "F20", [39, 40], "B1", "T1", "O sinciciotrofoblasto abre capilares maternos, forma lacunas com sangue e produz hCG, que impede a menstruação; o citotrofoblasto e o mesoderma formam as vilosidades coriônicas e as de ancoragem", "o embrião precisa manter o corpo lúteo e se nutrir"),
 M("M8", "livro", "Liao p. 42-44", "F20", [42, 43, 44], "B2", "T2", "Linha primitiva como fenda no epiblasto; células mudam de cúbicas para em garrafa e mesenquimais; hipoblasto deslocado forma a vesícula vitelínica; ectoderme pele, SNC e crista neural; mesoderme notocorda, músculo, rins, sangue; endoderme faringe, tubo digestivo e respiratório", "a transição epitélio-mesênquima permite a migração"),
 M("M9", "apostila", "monitoria Embriologia (A)", "F21", [1], "B1", "T4", "Pontos cobrados: ativação do genoma, compactação, blastocisto, funções da ZP, chegada ao útero, decidualização e receptividade, aposição e adesão, diferenciação e invasão do trofoblasto com hCG, disco bidérmico, âmnio, saco vitelino, mesoderma extraembrionário, lacunas e vilosidades", "o roteiro do curso inclui a implantação"),
 M("M10", "resumo", "resumo 2026 parte II p. 1", "F26", [1], "B2", "T2", "Linha primitiva no epiblasto; células invaginam e substituem o hipoblasto, formando endoderme, mesoderme e ectoderme; nó primitivo forma a notocorda; membranas bucofaríngea e cloacal sem mesoderme; vilosidades primárias, secundárias (mesoderma) e terciárias (vasos)", "as regiões sem mesoderme viram as membranas que se rompem"),
 M("M11", "prova", "P4 composta p. 1-2; P4 histologia p. 1; banco q-0271", "F14", [1, 2], "B3", "T4", "Gastrulação é a formação dos três folhetos; derivados de ecto, meso e endoderma respectivamente: crista neural, músculo esquelético, epitélio intestinal (ou epiderme, notocorda, intestino)", "músculo esquelético vem do mesoderma paraxial, não do ectoderma"),
 M("M14", "prova", "q-0271", "F28", [], "B3", "T4", "Derivados de ecto, meso e endoderma respectivamente: crista neural, músculo esquelético e epitélio intestinal (gabarito A)", "músculo esquelético vem dos miótomos do mesoderma paraxial"),
 M("M12", "prova", "P4 composta p. 9 e 13; P4 histologia p. 3, 10 e 12", "F14", [9, 13], "B1", "T1", "O trofoblasto se diferencia em cito e sinciciotrofoblasto após aderir ao epitélio; o sinciciotrofoblasto produz hCG cedo; implantação humana é intersticial, com decidualização; o diálogo molecular começa antes da implantação; na figura, 3 é o sinciciotrofoblasto", "a invasão depende do sinciciotrofoblasto"),
 M("M13", "prova", "P4 histologia p. 3, 10 e 12", "F15", [3, 10, 12], "B1", "T1", "A janela de implantação é um estado do endométrio, não do trofoblasto; implantação só em certa fase do ciclo; o citotrofoblasto é fonte do sincício; o sinciciotrofoblasto invade, produz hCG e forma o espaço interviloso", "a receptividade depende da progesterona"),
]
d["itens"] = I + M_
OUT = "outra aula: Embriologia III (notocorda, neurulação, crista neural ou dobramentos)"
d["laminas_sem_conteudo"] = {"5": "repete a sequência de eventos da L4", "38": "bibliografia (Moore) e encerramento", **{str(n): OUT for n in list(range(10, 22)) + list(range(24, 35))}}
d["paginas_sem_conteudo"] = {"F20": {"41": "página em branco"}}
d["trechos"] = {"F24": "1-3", "F20": "33-44", "F21": "1", "F26": "1", "F14": "1,2,9,13", "F15": "3,10,12"}
(R / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(len(d["itens"]))
