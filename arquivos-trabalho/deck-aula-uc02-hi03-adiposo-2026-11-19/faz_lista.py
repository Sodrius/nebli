# Gera lista.json (versão 2) da aula UC02 Histologia 03 Tecido adiposo (58 lâminas, profa. Fernanda Ortis).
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
    {"id": "B1", "laminas": [1, 9], "papel": "principio", "titulo": "Definição, histogênese e classificação"},
    {"id": "B2", "laminas": [10, 16], "papel": "principio", "titulo": "Unilocular: morfologia"},
    {"id": "B3", "laminas": [17, 27], "papel": "principio", "titulo": "Unilocular: deposição e mobilização dos lipídios"},
    {"id": "B4", "laminas": [28, 40], "papel": "principio", "titulo": "Unilocular: funções, distribuição e órgão endócrino"},
    {"id": "B5", "laminas": [41, 43], "papel": "exemplo", "ilustra": "B4", "titulo": "Unilocular e obesidade"},
    {"id": "B6", "laminas": [44, 55], "papel": "principio", "titulo": "Multilocular: morfologia, termogênese e adulto"},
    {"id": "B7", "laminas": [56, 58], "papel": "resumo", "titulo": "Diferenciação das linhagens, tabela-resumo e questões"},
]
SEM = {"1": "capa", "2": "bibliografia (referência declarada: Junqueira cap. 6)", "3": "sumário da aula",
       "4": "título: forma especializada de conjuntivo (o conteúdo entra na L6)", "5": "figura dos quatro tecidos (tema da aula 01, sem conteúdo novo)",
       "8": "repete L9 (classificação)", "11": "repete L12 (morfologia, acumulativa)", "13": "repete L12 e L14 (acumulativa)",
       "15": "repete L16 (lâmina basal, acumulativa)", "19": "micrografias das lipoproteínas ao ME, sem texto (o transporte entra na L18)",
       "21": "repete L20", "23": "repete L24 (acumulativa)", "26": "repete L24 (as três origens)", "29": "repete L40 (lista acumulativa de funções)",
       "30": "repete L40", "32": "repete L40", "35": "repete L40", "36": "repete L40", "39": "figura de órgãos-alvo das adipocinas, sem texto (entra na L37 e L38)",
       "43": "charge sobre obesidade, sem conteúdo", "44": "repete L9 (classificação)", "46": "repete L45 com micrografias (a figura vai à L45)",
       "48": "repete L47 (distribuição no recém-nascido)", "49": "repete L47 e L50 (acumulativa)", "53": "repete L47 (figura do feto) e L54"}

L(6, "B1", "T1", "Tecido adiposo é forma especializada de conjuntivo em que predominam adipócitos; adipócitos isolados ou em grupos aparecem em todo conjuntivo frouxo",
  "O estroma conjuntivo (fibras, vasos, nervos) continua entre as células; o adipócito só passou a dominar")
L(7, "B1", "T2", "Histogênese: célula-tronco mesenquimal multipotente → fibroblasto ou lipoblasto; o lipoblasto acumula gotículas e vira adipócito unilocular (gotículas fundem-se) ou multilocular",
  "Lipoblasto parece fibroblasto mas acumula gordura; a fusão das gotículas faz a célula unilocular")
L(9, "B1", "T4", "Classificação: unilocular (amarelo/branco) × multilocular (marrom/pardo), pelo número de gotículas da célula",
  "Uma gotícula guarda; várias gotículas e muitas mitocôndrias queimam")
L(10, "B2", "T6", "Desenho: adipócito branco (uma gotícula LV, núcleo N achatado na borda) × marrom (várias gotículas, núcleo central, muitas mitocôndrias M)")
L(12, "B2", "T1", "Unilocular: células grandes (50–150 µm), poliédricas no tecido por compressão, uma gotícula principal; ao ME há gotículas menores; nenhuma gotícula é envolta por membrana",
  "A célula esférica fica poliédrica porque as vizinhas a comprimem; o lipídio fica em contato direto com o citosol")
L(14, "B2", "T1", "Nos cortes comuns a gotícula é removida pelos solventes orgânicos, deixando um anel de citoplasma em volta de um espaço vazio; para ver o lipídio usa-se corte por congelação com Sudan",
  "Álcool e xilol dissolvem o triglicerídio; a congelação evita os solventes")
L(16, "B2", "T1", "O unilocular tem septos de conjuntivo com vasos e nervos, de onde partem fibras reticulares (colágeno III) que sustentam os adipócitos; cada adipócito tem lâmina basal própria (BL)",
  "Cada célula é ancorada individualmente, como um epitélio; os septos levam vasos e nervos a todas")
L(17, "B3", "T1", "Função de reserva: triacilglicerol é armazenado sem água, com o dobro da densidade calórica de carboidratos e proteínas (9 × 4 kcal/g)",
  "Por ser hidrofóbico, o lipídio não carrega água de hidratação, ao contrário do glicogênio")
L(18, "B3", "T1", "Triacilglicerídeos viajam no sangue em lipoproteínas (quilomícron, VLDL)", "Lipídio é insolúvel na água; a capa de proteína e fosfolipídio o carrega no plasma")
L(20, "B3", "T2", "Origem 1: triglicerídeos da dieta chegam ao adipócito nos quilomícrons; a lipase lipoproteica do capilar libera ácidos graxos e glicerol, que entram e são reesterificados",
  "Só ácidos graxos e glicerol atravessam a parede; a hidrólise é no capilar")
L(22, "B3", "T2", "Origem 2: triglicerídeos feitos no fígado chegam como VLDL e sofrem a mesma lipase lipoproteica", "Mesma enzima, outra lipoproteína")
L(24, "B3", "T2", "Origem 3: o próprio adipócito sintetiza triglicerídeo a partir da glicose (lipogênese)", "A glicose dá o glicerol-fosfato e o acetil-CoA dos ácidos graxos")
L(25, "B3", "T1", "Lipogênese a partir da glicose é estimulada pela insulina e contrariada pelo glucagon", "A insulina põe GLUT4 na membrana e sinaliza armazenar")
L(27, "B3", "T2", "Lipólise: norepinefrina das terminações simpáticas → AMPc → lipase sensível a hormônio hidrolisa o triglicerídeo; ácidos graxos saem ligados à albumina e o glicerol vai ao fígado",
  "Ácido graxo é insolúvel no plasma e precisa da albumina; o glicerol é solúvel")
L(28, "B4", "T1", "Isolamento térmico: a gordura subcutânea tem baixa condutividade", "Gordura conduz mal o calor, então a camada sob a pele retém o calor do corpo")
L(31, "B4", "T1", "Panículo adiposo: camada subcutânea (hipoderme); no adulto sua distribuição é seletiva, regulada por hormônios sexuais e da adrenal (córtex)",
  "Os hormônios decidem onde depositar, o que dá a modelação corporal")
L(33, "B4", "T3", "Gordura subcutânea × visceral (mesentérica, omental, retroperitoneal)", "A visceral é metabolicamente mais ativa e mais ligada a doença")
L(34, "B4", "T1", "A mobilização não é igual nos depósitos: primeiro subcutâneo, mesentério e retroperitônio; os coxins de mãos e pés resistem a longos jejuns",
  "Os coxins têm papel mecânico, então o corpo os preserva")
L(37, "B4", "T1", "O tecido adiposo é órgão endócrino e imunológico: produz hormônios, fatores de crescimento e citocinas", "As adipocinas comunicam o estoque de energia a outros órgãos")
L(38, "B4", "T1", "Leptina: controle da composição corporal e do apetite, puberdade e reprodução, resposta imune, sensibilidade à insulina no músculo e fígado",
  "A leptina é proporcional à massa de gordura e informa o hipotálamo sobre a reserva")
L(40, "B4", "T4", "Funções do unilocular: reserva energética, isolamento térmico, proteção das vísceras, amortecimento (coxins), modelação corpórea, preenchimento e metabolismo (endócrino e imune)",
  "Cada função decorre de onde a gordura está e do que o adipócito secreta")
L(41, "B5", "T3", "Obesidade hipertrófica (adulto: adipócitos maiores, número fixo) × hiperplásica (criança: mais adipócitos); a superalimentação do recém-nascido prolifera precursores",
  "No adulto quase não há novos adipócitos; na infância os precursores ainda se dividem")
L(42, "B5", "T1", "Tecido adiposo magro tem macrófagos M2; no obeso infiltram macrófagos M1, com inflamação, menos adiponectina, mais leptina e TNF-α e resistência à insulina",
  "O adipócito hipertrofiado atrai macrófagos inflamatórios cujas citocinas bloqueiam a sinalização da insulina")
L(45, "B6", "T1", "Multilocular: várias gotículas lipídicas, mitocôndrias abundantes e vascularização abundante",
  "A célula queima o próprio lipídio: precisa de muitas mitocôndrias, contato gotícula–mitocôndria e sangue para levar o calor")
L(47, "B6", "T1", "Em humanos o multilocular tem localização bem determinada, sobretudo no recém-nascido (interescapular, pescoço, em torno dos grandes vasos)",
  "O recém-nascido ainda não regula a temperatura pelo tremor")
L(50, "B6", "T2", "Termogênese: norepinefrina → lipólise → oxidação dos ácidos graxos → calor", "No marrom os ácidos graxos são oxidados na própria célula")
L(51, "B6", "T1", "A UCP-1 (termogenina) da membrana mitocondrial interna devolve os prótons à matriz sem passar pela ATP sintase: a energia vira calor, distribuído pela rede capilar",
  "O gradiente de prótons é dissipado em vez de virar ATP")
L(52, "B6", "T5", "O estímulo nervoso no multilocular distribui sangue aquecido; termografia de morcego despertando da hibernação mostra o depósito quente")
L(54, "B6", "T1", "Acreditava-se que o multilocular só funcionasse nos primeiros meses; PET-CT mostrou função no adulto (sobe com o frio), perdida na obesidade",
  "Adulto exposto ao frio ativa o marrom; o obeso tem menos marrom ativo")
L(55, "B6", "T1", "Irisina, miocina do músculo em exercício (via PGC-1α), induz no branco um adipócito semelhante ao marrom, com UCP-1 (bege, 'browning')",
  "O exercício acende a termogênese no próprio tecido branco")
L(56, "B7", "T3", "Diferenciação: marrom vem de célula-tronco mesodérmica Myf5-positiva (mesma de onde vem o músculo; PRDM16, PGC-1α); branco de célula Myf5-negativa (PPARγ, C/EBP); o bege surge do pré-adipócito branco",
  "As duas linhagens têm programas próprios: o marrom é parente do músculo")
L(57, "B7", "T4", "Tabela: branco (subcutâneo, mama, omento, mesentério, retroperitônio, órbita, medula; reserva, isolamento, hormônios; unilocular, 15–150 µm; PPARγ; sem UCP-1; pouca inervação) × marrom (recém-nascido e restos no adulto; calor; multilocular, 10–25 µm; PRDM16/PGC-1; UCP-1; muita inervação simpática)",
  "Cada linha da tabela deriva de uma célula que guarda × outra que queima")
L(58, "B7", "T3", "Questões V/F: é conjuntivo especializado na homeostase energética (V); é órgão endócrino (V); o pardo não tem função no adulto (F); produz hormônios mas não fatores de crescimento (F); branco e marrom de células diferentes (F); gotícula com membrana (F); mobilização influenciada por fatores neurais e hormonais (V); termogênese pela UCP (V); pardo induzível na termogênese adaptativa (V)",
  "As falsas negam funções que a aula ensinou (marrom no adulto, fatores de crescimento) ou inventam membrana na gotícula")

# provas
it("F8p1", "prova", "P2 composta 108, p. 1", "B6", "T3", "P2: correta = o metabolismo dos lipídios no tecido adiposo gera calor por termogênese; erradas: não importante na homeostase; branco e marrom de origens diferentes; marrom sem função no adulto; gotícula com membrana",
   "A gotícula não tem membrana e o marrom funciona no adulto", arquivo="F8", paginas=[1])
it("F8p5", "prova", "P2 composta 108, p. 5", "B6", "T6", "P2: figura A × B: A = adiposo branco, B = adiposo marrom; o tecido importante para a termogênese adaptativa é B (o marrom)",
   "Reconhecer pelo número de gotículas e pela posição do núcleo", arquivo="F8", paginas=[5])

# resumo de veterano P2 (aula 7, p. 23-25)
it("F5p23", "resumo", "RESUMO_UC02_P2, p. 23", "B2", "T1", "Resumo P2: unilocular é amarelo pelos carotenos dissolvidos na gordura; forma o panículo, que muda com idade e hormônios; maior depósito de energia",
   "O pigmento vem da dieta e se dissolve no lipídio", arquivo="F5", paginas=[23])
it("F5p24", "resumo", "RESUMO_UC02_P2, p. 24", "B6", "T1", "Resumo P2: unilocular com lâmina basal, septos com fibras de colágeno III, grande vascularização, leptina e lipase lipoproteica; lipoblasto com gotículas que se fundem; multilocular pardo pela vascularização e mitocôndrias, sem crescimento no adulto, células poligonais com cristas longas",
   "A cor parda vem dos citocromos das mitocôndrias e do sangue", arquivo="F5", paginas=[24])
it("F5p25", "resumo", "RESUMO_UC02_P2, p. 25", "B6", "T2", "Resumo P2: termogenina/UCP1 deixa os prótons voltarem sem ATP sintase; na histogênese do multilocular as células mesenquimais ficam epitelioides, como glândula endócrina cordonal, antes de acumular gordura",
   "O arranjo epitelioide junto a capilares lembra glândula endócrina", arquivo="F5", paginas=[25])

# monitoria de adiposo (F19)
MO = {1: ("B1", "T2", "Monitoria: adiposo como conjuntivo especializado; célula-tronco mesenquimal → fibroblasto ou lipoblasto → adipócito; adipócito com núcleo periférico, lâmina basal, entre conjuntivo frouxo com vasos e nervos; multilocular com núcleos redondos e mais vasos, unilocular com núcleo achatado", "A gotícula única empurra o núcleo"),
      2: ("B3", "T2", "Monitoria: reserva compacta por ser hidrofóbica; quilomícrons da dieta; LPL aderida ao endotélio hidrolisa e o adipócito reesterifica; VLDL do fígado; insulina estimula lipogênese; glucagon, adrenalina, cortisol e β-adrenérgicos estimulam a lipólise", "Insulina armazena; os sinais de jejum e estresse mobilizam"),
      3: ("B4", "T4", "Monitoria: funções (isolamento, preenchimento na medula amarela, endócrina com leptina e resistência à leptina no obeso, imunológica, proteção mecânica, coxins, modelação corporal: visceral no homem, subcutânea na mulher)", "Cada função vem do lugar onde o depósito está e do que o adipócito secreta"),
      4: ("B6", "T1", "Monitoria: marrom no recém-nascido, UCP1 dissipa energia como calor; involução com a idade; irisina do exercício forma tecido bege; obesidade hipertrófica × hiperplásica (até cerca de 5 anos)", "O exercício induz UCP-1 no branco"),
      5: ("B1", "T3", "Monitoria Q1–Q4: há mais de um tipo de adiposo e ele tem outras funções (Q1 D incorreta); histogênese em lacunas; branco é bem vascularizado (falsa a afirmativa de pouca vascularização); três origens dos TAG, LPL e reesterificação", "A reserva precisa de vasos para depositar e retirar"),
      6: ("B4", "T3", "Monitoria Q4–Q7: lipólise por norepinefrina e lipase sensível a hormônio; leptina proporcional à massa de gordura (b incorreta); mobilização diferente por depósito (d incorreta); hiperplásica tem efeito por toda a vida", "Cada depósito tem prioridade própria na mobilização"),
      7: ("B6", "T3", "Monitoria Q8–Q9 e gabarito: marrom não está só no recém-nascido (b incorreta); termogênese em lacunas: norepinefrina, lipólise, oxidação, UCP-1, gradiente de prótons, H+, calor no lugar de ATP, rede capilar", "A sequência do estímulo ao calor"),
      8: ("B6", "T6", "Monitoria prática: caracterizar células adiposas e classificar o tecido (figuras A–E)", ""),
      9: ("B6", "T6", "Gabarito prático: A–C unilocular (tecido adiposo branco), D–F multilocular (tecido adiposo marrom)", "")}
for p, (b, t, s, q) in MO.items():
    it(f"F19p{p}", "monitoria", f"Monitoria Adiposo, p. {p}", b, t, s, q, arquivo="F19", paginas=[p])

# simulado de tecido adiposo (F32)
SI = {1: ("B2", "T6", "Simulado 1–3: reconhecer adiposo branco (gotícula central, núcleo periférico, citoplasma fino) e marrom (eosinófilo pelas mitocôndrias, várias gotículas, núcleo central)", ""),
      2: ("B6", "T6", "Simulado 4: branco com marrom ao redor, no mesmo campo", ""),
      3: ("B6", "T6", "Simulado 5–6: branco e marrom", ""),
      4: ("B6", "T6", "Simulado 7–9: marrom em volta de células brancas; branco com septo; marrom", ""),
      5: ("B2", "T6", "Simulado 10: reconhecer adiposo branco pela gotícula única e núcleo periférico", ""),
      6: ("B6", "T3", "Gabarito: critérios de identificação; o marrom é eosinofílico por causa das mitocôndrias", "Muitas mitocôndrias dão citoplasma rosa e granular")}
for p, (b, t, s, q) in SI.items():
    it(f"F32p{p}", "exercicio", f"Questões de Histologia VI (simulado de adiposo), p. {p}", b, t, s, q, arquivo="F32", paginas=[p])

# laminário (F17)
it("F17p3", "apostila", "Laminário UC2, p. 3", "B2", "T6", "Laminário: tecido adiposo unilocular com gotículas (G) e vasos (VS)", arquivo="F17", paginas=[3])
it("F17p4", "apostila", "Laminário UC2, p. 4", "B6", "T6", "Laminário: tecido adiposo multilocular, núcleos centrais e várias gotículas", arquivo="F17", paginas=[4])

# Liao (F18)
LI = {82: ("B1", "T5", "Liao: título da seção de tecido adiposo", ""),
      83: ("B1", "T2", "Liao: células-tronco mesenquimais multipotentes originam lipoblastos e fibroblastos; cada adipócito revestido individualmente por lâmina (basal)", "Origem mesenquimal comum ao fibroblasto"),
      84: ("B1", "T4", "Liao: amarelo (unilocular, adulto) × marrom (multilocular, recém-nascido, cor pelas mitocôndrias)", "A cor parda vem das muitas mitocôndrias com citocromos e da rede de capilares"),
      85: ("B2", "T1", "Liao: unilocular poliédrico por compactação; gotículas menores ao ME; a gotícula não tem bicamada (não é vesícula), só envoltório proteico", "Sem membrana, a lipase chega direto ao lipídio"),
      86: ("B4", "T4", "Liao: funções do unilocular (reserva sem água, três vias do TAG, isolamento, proteção, coxins, preenchimento da medula amarela, regulação endócrina e imune)", "O lipídio sem água é reserva compacta, e a posição do depósito dá a função mecânica"),
      87: ("B4", "T2", "Liao: depósitos subcutâneo e visceral; mobilização por norepinefrina, lipase sensível a hormônio, ácidos graxos na albumina", "A visceral prejudica mais os órgãos"),
      88: ("B6", "T1", "Liao: multilocular com núcleo visível não achatado, muitas gotículas e mitocôndrias, muito vascularizado e inervado; encolhe com a idade", "A inervação simpática direta liga o forno quando o corpo esfria"),
      89: ("B6", "T1", "Liao: UCP-1 desacopla o gradiente e gera calor no lugar de ATP; a vascularização distribui o calor", "Prótons que voltam sem passar pela ATP sintase liberam a energia como calor"),
      90: ("B6", "T1", "Liao: o marrom também funciona no adulto (peso e glicemia), com perda de função na obesidade", "O marrom ativo gasta ácido graxo e glicose; o obeso perde essa via de gasto"),
      91: ("B6", "T1", "Liao: irisina do exercício induz UCP-1 no branco (browning), formando o bege", "Uma miocina do exercício liga o programa termogênico no próprio branco")}
for p, (b, t, s, q) in LI.items():
    if p == 82:
        continue
    it(f"F18p{p}", "apostila", f"Liao - Histologia, p. {p}", b, t, s, q, arquivo="F18", paginas=[p])

# Junqueira cap. 6 (F38, pdf 140-144)
J = {140: ("B2", "T1", "Junqueira: adiposo é 20–25% do peso na mulher e 15–20% no homem; triglicerídeo rende 9,3 kcal/g × 4,1 do glicogênio; unilocular amarelo pelos carotenos da dieta; poliédrico por compressão; anel de citoplasma após os solventes; Sudan III em congelação; gotículas sem membrana; lâmina basal e vesículas de pinocitose; septos com fibras reticulares; vascularização muito abundante para o pouco citoplasma; ordem de mobilização dos depósitos", "Mais capilar por volume de citoplasma que o músculo: a reserva precisa entrar e sair rápido"),
     141: ("B3", "T2", "Junqueira: deposição e mobilização (quilomícron até 3 µm, 90% triglicerídeo; LPL produzida pelo adipócito e ligada ao endotélio; insulina acelera a síntese e a entrada de glicose; norepinefrina ativa a lipase sensível a hormônio; ácidos graxos na albumina, glicerol ao fígado); inervação simpática: no unilocular só nos vasos, no multilocular direto nas células; leptina (164 aminoácidos) age no hipotálamo diminuindo a ingestão e aumentando o gasto; lipoblasto parecido com fibroblasto, gotículas que se fundem", "A inervação direta explica por que o marrom responde ao frio"),
     142: ("B5", "T1", "Junqueira: obesidade do adulto por mais triglicerídeo em cada adipócito, sem aumento de número; IMC; obesidade abdominal ligada a doenças; o multilocular é pardo pela vascularização e mitocôndrias ricas em citocromos", "Mitocôndrias com citocromos têm cor avermelhada"),
     143: ("B6", "T1", "Junqueira: multilocular em local definido no feto e recém-nascido, não cresce, pouco no adulto; células menores, poligonais, muitas mitocôndrias de cristas longas; arranjo epitelioide junto a capilares; norepinefrina acelera lipólise e oxidação; termogenina (UCP1) dissipa o gradiente como calor; lipoma e lipossarcoma", "Cristas longas = mais cadeia respiratória para oxidar"),
     144: ("B6", "T2", "Junqueira: o calor aquece o sangue da rede capilar; despertar da hibernação; no humano a função se restringe aos primeiros meses; histogênese do multilocular por células mesenquimais epitelioides; não há neoformação após o nascimento nem transformação de um tipo no outro", "O livro nega a transformação entre os tipos; a aula e a monitoria trazem o bege induzido pela irisina, achado mais recente")}
for p, (b, t, s, q) in J.items():
    it(f"F38p{p}", "livro", f"Junqueira cap. 6, pdf {p}", b, t, s, q, arquivo="F38", paginas=[p])

lista = {
    "versao": 2,
    "revisao_feedback": 1,
    "o_que_a_aula_ensina": "O tecido adiposo como conjuntivo especializado em que o adipócito domina: de onde vem (célula mesenquimal → lipoblasto), os dois tipos e como reconhecê-los na lâmina (unilocular de gotícula única e núcleo achatado; multilocular de várias gotículas, núcleo central e muitas mitocôndrias); como o unilocular guarda e libera gordura (três origens do triglicerídeo, lipase lipoproteica no capilar, insulina × norepinefrina e lipase sensível a hormônio), suas funções e a função endócrina (leptina); obesidade hipertrófica × hiperplásica; e como o multilocular produz calor pela UCP-1, onde está e que ele existe no adulto.",
    "onde_se_encaixa": "Terceira aula de histologia da UC02 (P2), logo depois do conjuntivo propriamente dito, de que é forma especializada; liga-se à bioquímica do metabolismo de lipídios e da cadeia respiratória, e à medula óssea amarela (hematopoese).",
    "o_que_lembrar": "Unilocular × multilocular na lâmina e por quê; gotícula sem membrana e removida pelos solventes; lâmina basal e septos; três origens do triglicerídeo e LPL no capilar; insulina armazena, norepinefrina mobiliza; funções e ordem de mobilização; leptina; hipertrófica × hiperplásica; UCP-1 e calor; marrom no recém-nascido e no adulto; Myf5 e bege.",
    "clinica_e_tema": False, "motivo_clinica": "",
    "blocos": blocos, "itens": itens, "laminas_sem_conteudo": SEM,
    "paginas_sem_conteudo": {
        "F8": {"2": "outra aula: questões de epitélio", "3": "outra aula: questões de epitélio", "4": "outra aula: questões de epitélio", "6": "outra aula: conjuntivo", "7": "outra aula: conjuntivo"},
        "F5": {"23": "a primeira metade é do conjuntivo (tendões), o resto entra no item F5p23"},
        "F32": {"7": "continuação do gabarito (itens 8–10), coberta por F32p6"},
        "F18": {"82": "título de seção (Tecido Adiposo)"},
        "F19": {},
    },
    "trechos": {"F5": "23-25", "F8": "1-7", "F17": "3-4", "F18": "82-91", "F19": "1-9", "F32": "1-7", "F38": "140-144"},
}
(R / "lista.json").write_text(json.dumps(lista, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "itens")
