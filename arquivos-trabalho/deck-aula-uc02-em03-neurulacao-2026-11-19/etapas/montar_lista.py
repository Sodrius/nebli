import json, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
d = json.loads((R / "lista.json").read_text())
d["o_que_a_aula_ensina"] = ("Segunda metade da aula da Profa. Marilene: notocorda (mesoderma axial, processo notocordal, eixo de apoio, núcleo pulposo) e sua indução do ectoderma em placa neural; "
  "neurulação (placa, pregas e sulco neural, fechamento do tubo neural em zíper com neuroporos, perda da conexão com o ectoderma, ácido fólico e defeitos do tubo neural); "
  "crista neural (transição epitélio-mesênquima, migração dorso-ventral, divisões craniocaudais e derivados cranial, de tronco e cardíaco); domínios do embrião e somitos; "
  "dobramentos céfalo-caudal e lateral que tornam o disco tridimensional, mesoderma lateral somático e visceral, fechamento do tubo endodérmico com boca e ânus, membrana bucofaríngea e expansão do âmnio.")
d["onde_se_encaixa"] = "Continua a Embriologia II (gastrulação e folhetos); prepara neuroanatomia (UC07), histologia do sistema nervoso e do tubo digestório e a origem de cada órgão."
d["o_que_lembrar"] = "A notocorda induz a placa neural; as pregas se fundem e o tubo neural se fecha como um zíper (falha = defeito do tubo neural); a crista neural sai das bordas por EMT e forma SNP, melanócitos, medula da adrenal e face; o dobramento céfalo-caudal e o lateral fecham o corpo e fazem do endoderma o tubo digestório."
d["clinica_e_tema"] = False
d["blocos"] = [
 {"id": "B1", "papel": "principio", "titulo": "Notocorda e indução neural"},
 {"id": "B2", "papel": "principio", "titulo": "Neurulação: placa, pregas e fechamento do tubo neural"},
 {"id": "B3", "papel": "principio", "titulo": "Crista neural, domínios e somitos"},
 {"id": "B4", "papel": "principio", "titulo": "Dobramento do corpo e tubo endodérmico"},
]
def L(n, b, t, s, p=""): return {"id": f"L{n}", "fonte": "lamina", "ref": str(n), "bloco": b, "saber": s, "tipo": t, "fora": "", "porque": p}
def M(i, f, ref, arq, pg, b, t, s, p="", fora=""): return {"id": i, "fonte": f, "ref": ref, "arquivo": arq, "paginas": pg, "bloco": b, "saber": s, "tipo": t, "fora": fora, "porque": p}
I = [
 L(11, "B2", "T1", "A neurulação forma o tubo neural", "é o primeiro passo do sistema nervoso central"),
 L(12, "B1", "T2", "Notocorda: mesoderma axial pelo processo notocordal (células pré-cordais), extensão máxima no 20º dia, tubo sólido no 24º, resto vira núcleo pulposo; funções: eixo rígido de apoio, precursor da coluna (discos), indução da placa neural", "um bastão axial temporário organiza o eixo e sinaliza ao ectoderma"),
 L(13, "B1", "T1", "A notocorda induz o ectoderma acima dela a formar a placa neural, por volta do 18º dia", "sem o sinal da notocorda o ectoderma vira epiderme"),
 L(14, "B2", "T5", "Placa neural vista no embrião de 20 dias; a linha primitiva desaparece até o dia 25", "a gastrulação termina enquanto a neurulação avança"),
 L(15, "B2", "T2", "As dobras (pregas) neurais da periferia da placa se elevam e o tubo neural se fecha, perdendo a conexão com o ectoderma de revestimento", "as bordas se encontram na linha média e o tubo se internaliza"),
 L(16, "B2", "T1", "As extremidades livres do tubo neural expressam proteínas que ligam ácido fólico", "o folato participa do fechamento, por isso a falta dele causa defeito"),
 L(17, "B2", "T2", "Fechamento do tubo neural entre os dias 24 e 26 forma o SNC com as vesículas encefálicas; falhas no fechamento são os defeitos do tubo neural (DTN)", "o tubo aberto não forma encéfalo ou medula normais"),
 L(18, "B3", "T1", "Células da crista neural migram por transição epitélio-mesênquima, junto com o dobramento lateral e o fechamento do tubo", "perder as junções epiteliais permite migrar"),
 L(19, "B3", "T4", "A crista migra do dorso para a região ventrolateral, em quatro divisões craniocaudais: cranial, vagal, tronco e lombossacral", "a origem ao longo do eixo decide o destino"),
 L(20, "B3", "T4", "Derivados da crista cranial (conjuntivo, cartilagem e osso da face, melanócitos, ossículos, neurônios e glia periféricos, leptomeninges, timo, odontoblastos), do tronco (SNP, leptomeninges da medula, medula da adrenal, melanócitos) e cardíaca (septo aorticopulmonar, parede das grandes artérias, células parafoliculares, cartilagens da laringe); o corpo se divide em domínios e subdomínios", "uma população migratória multipotente dá tecidos em todo o corpo"),
 L(21, "B3", "T2", "Linhagem neural: epiblasto → ectoderma → neuroectoderma → progenitores neurais", "cada passo restringe o destino"),
 L(25, "B4", "T1", "Concomitante ao tubo neural, o embrião sofre dobramento céfalo-caudal e lateral", "o disco plano vira corpo tubular"),
 L(26, "B4", "T1", "A cavidade amniótica fica dorsal ao embrião; no dobramento céfalo-caudal o embrião se curva ventralmente", "o crescimento mais rápido do tubo neural curva as pontas para baixo"),
 L(27, "B4", "T1", "Pregas cranial e caudal (corte sagital) dão tridimensionalidade ao embrião", "as extremidades se aproximam ventralmente"),
 L(29, "B4", "T1", "No dobramento lateral as pregas laterais fecham o corpo na região do ventre", "as bordas do disco se encontram na linha média ventral"),
 L(30, "B4", "T1", "Com o dobramento lateral uma folha do mesoderma lateral se curva dorsalmente e a outra ventralmente", "o celoma separa a folha somática da visceral"),
 L(31, "B4", "T1", "O endoderma fica ventral ao mesoderma", "o dobramento leva o endoderma para dentro"),
 L(32, "B4", "T1", "Durante o dobramento o endoderma forma um tubo que origina o tubo digestório, da boca ao ânus", "o fechamento ventral transforma a camada em tubo"),
 L(33, "B4", "T1", "Não há mesoderma na região cloacal nem na placa precordal; ali ectoderma e endoderma se tocam e formam a membrana bucofaríngea e o estomodeu (boca primitiva)", "sem mesoderma no meio, as duas camadas formam uma membrana que depois se rompe"),
]
M_ = [
 M("M1", "apostila", "monitoria p. 3", "F24", [3], "B1", "T2", "Notocorda deriva do mesoderma axial; temporária e essencial; 20º dia extensão máxima, 24º tubo sólido, núcleo pulposo; apoio, coluna e indução; ponto de prova: induz o ectoderma a formar a placa neural", "é o organizador do eixo: dá apoio e manda o sinal que cria a placa neural"),
 M("M2", "apostila", "monitoria p. 3-4", "F24", [3, 4], "B2", "T2", "Sequência: notocorda → indução → placa neural → pregas neurais → sulco neural → tubo neural → SNC; placa = ectoderma dorsal espessado, cujas bordas se elevam em pregas com o sulco entre elas", "cada passo é a forma seguinte da mesma placa"),
 M("M3", "apostila", "monitoria p. 4", "F24", [4], "B2", "T2", "Fechamento começa por volta do 22º dia numa região intermediária e segue como zíper para as extremidades; neuroporo cranial fecha por volta do 25º dia, caudal no 27º-28º; ácido fólico essencial; DTN: anencefalia, espinha bífida, encefalocele; suplementação reduz o risco", "o último ponto a fechar é o mais vulnerável"),
 M("M4", "apostila", "monitoria p. 4-5", "F24", [4, 5], "B3", "T4", "Crista neural: células das bordas da placa sofrem EMT e migram; derivados cranial, tronco e cardíaca; o endotélio dos vasos é mesodérmico, não da crista; a crista é uma população migratória multipotente", "multipotência mais migração explicam derivados espalhados"),
 M("M5", "apostila", "monitoria p. 5", "F24", [5], "B3", "T4", "Domínios e subdomínios; subdivisões do mesoderma (notocorda, paraxial com somitos, intermediário, lateral somático e visceral); somitos: blocos segmentados do paraxial ao lado do tubo neural, dão vértebras, costelas, derme e músculo esquelético", "a posição ao lado do eixo decide o destino"),
 M("M6", "apostila", "monitoria p. 5-7", "F24", [5, 6, 7], "B4", "T2", "Dobramento junto ao fechamento do tubo neural; âmnion já existe antes da gastrulação e se expande envolvendo o corpo; céfalo-caudal curva ventralmente; lateral fecha o ventre, endoderma ventral; tubo endodérmico com boca e ânus; placa precordal e região cloacal sem mesoderma, membrana bucofaríngea e estomodeu; os processos se sobrepõem no tempo", "o disco plano vira um corpo tubular dentro do âmnion"),
 M("M7", "livro", "Liao p. 46-47", "F20", [46, 47], "B2", "T2", "Processo notocordal a partir da fosseta primitiva, inicialmente oco, depois maciço; notocorda induz espessamento do ectoderma em placa neural; pregas se elevam, se unem e o tubo perde contato com o ectoderma; a crista migra pelo mesoderma; fechamento segue para as extremidades, primeiro a cranial", "a fusão das pregas libera a crista"),
 M("M8", "livro", "Liao p. 48", "F20", [48], "B3", "T4", "Tubo neural em domínios (precursor encefálico, precursor da medula); mesoderma axial, paraxial (somitos: esqueleto axial, derme, músculos), intermediário (rins, gônadas), lateral somático e visceral (vasos, sangue, pleura, peritônio, anexos)", "cada domínio recebe sinais próprios"),
 M("M9", "livro", "Liao p. 49-50", "F20", [49, 50], "B4", "T2", "Céfalo-caudal: de bastão a forma de C; lateral: fecha o ventre, folhas do mesoderma lateral dorsal e ventral; fechamento do tubo endodérmico separa o embrião do saco vitelino, que involui; boca na placa precordal e ânus na região cloacal; membrana bucofaríngea se rompe na 4ª semana; o âmnio se expande", "o tubo digestório nasce do dobramento lateral"),
 M("M10", "resumo", "resumo 2026 parte II p. 2", "F26", [2], "B2", "T4", "Pregas fundem-se na linha média; neuroporos cranial (dia 25) e caudal (dia 28) comunicam o tubo com o âmnion; anencefalia = neuroporo cranial aberto; espinha bífida = neuroporo caudal aberto; crista: glia, neurônios e gânglios periféricos, medula da suprarrenal, pia-máter e aracnoide, melanócitos; placoides cristalino e ótico", "o lugar que não fecha decide o defeito"),
 M("M11", "resumo", "resumo 2026 parte II p. 2-3", "F26", [2, 3], "B3", "T4", "Somitos a partir do 20º dia (cerca de 3 pares por dia, 44 pares); esclerótomo → vértebras e costelas, miótomo → músculo esquelético, dermátomo → derme; lateral somática → esqueleto apendicular, derme lateral, serosas parietais; esplâncnica → coração, vasos, músculo liso e estroma das vísceras; intermediário → rins e gônadas", "cada parte do somito forma um tecido"),
 M("M12", "prova", "P4 composta p. 9; P4 histologia p. 8", "F14", [9], "B1", "T1", "A estrutura ligada à indução neural (formação da placa neural) é a notocorda (gabarito), não o nó primitivo, a linha primitiva ou o somito", "o sinal indutor vem do mesoderma axial"),
 M("M12b", "prova", "P4 histologia p. 8", "F15", [8], "B1", "T1", "Mesma questão da indução neural na P4 de histologia: notocorda (gabarito)", "a mesma prova cobra a indução duas vezes, o que marca o ponto como central"),
 M("M13", "prova", "P4 histologia p. 11", "F15", [11], "B2", "T1", "Durante a neurulação ocorre espessamento do ectoderma e formação da placa neural (gabarito); involução do endoderma, linha primitiva e migração do ectoderma são da gastrulação", "a neurulação começa pelo espessamento"),
]
d["itens"] = I + M_
OUT = "outra aula: Embriologia II (implantação e gastrulação)"
d["laminas_sem_conteudo"] = {**{str(n): OUT for n in list(range(1, 10)) + [22, 23, 35, 36, 37, 38]},
  "10": "título de seção (neurulação e dobramento do corpo) sem conteúdo",
  "24": "repete a sequência de eventos (gastrulação a expansão do âmnion)", "28": "repete a sequência de eventos",
  "34": "repete a sequência de eventos e link do vídeo de origami"}
d["paginas_sem_conteudo"] = {"F20": {"45": "página em branco"}}
d["trechos"] = {"F24": "3-7", "F20": "45-50", "F26": "2-3", "F14": "9", "F15": "8,11"}
(R / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(len(d["itens"]))
