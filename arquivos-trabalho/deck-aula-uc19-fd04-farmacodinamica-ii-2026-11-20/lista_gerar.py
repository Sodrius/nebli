# Gera lista.json (versão 2) da UC19 04 Farmacodinâmica II, a partir da leitura integral das fontes (20/11/2026).
import json, pathlib
H = pathlib.Path(__file__).parent
old = json.loads((H / "lista.json").read_text(encoding="utf-8"))

BLOCOS = [
 {"id": "B1", "titulo": "Do fármaco ao efeito: alvo e interação fármaco-alvo", "laminas": "1-4", "papel": "principio"},
 {"id": "B2", "titulo": "Retomada da aula 01: sítios ortostérico e alostérico, potência × eficácia, agonismo inverso", "laminas": "5-9", "papel": "repeticao"},
 {"id": "B3", "titulo": "Índice terapêutico e janela terapêutica", "laminas": "10-13", "papel": "principio"},
 {"id": "B4", "titulo": "Regulação da atividade dos receptores e respostas aumentadas", "laminas": "14-16", "papel": "principio"},
 {"id": "B5", "titulo": "Respostas diminuídas: dessensibilização, down-regulation, taquifilaxia, tolerância, refratariedade", "laminas": "17-21, 42", "papel": "principio"},
 {"id": "B6", "titulo": "Estados patológicos: ganho e perda de função do receptor (casos clínicos 1 e 2)", "laminas": "22-24", "papel": "exemplo", "ilustra": "B4"},
 {"id": "B7", "titulo": "Resistência (caso clínico 3)", "laminas": "25", "papel": "principio"},
 {"id": "B8", "titulo": "Farmacogenética: polimorfismos de metabolismo, transportadores e receptores", "laminas": "26-36, 39-40, 43", "papel": "principio"},
 {"id": "B9", "titulo": "Atividade intrínseca (básico) × eficácia (clínico)", "laminas": "41", "papel": "principio"},
]

def I(id, fonte, ref, bloco, tipo, saber, porque="", fora="", arquivo=None, paginas=None):
    d = {"id": id, "fonte": fonte, "ref": ref, "bloco": bloco, "saber": saber, "tipo": tipo, "fora": fora, "porque": porque}
    if arquivo: d["arquivo"] = arquivo
    if paginas: d["paginas"] = paginas
    return d

L = []
# ── B1
L += [
 I("L3", "lamina", "3", "B1", "T2", "A ação de um fármaco é uma cadeia: fármaco liga-se ao alvo farmacológico, que gera uma resposta celular, que produz o efeito terapêutico.",
   "O efeito clínico depende de cada elo; a aula inteira trata do que muda esses elos (dose, receptor, genética) e por isso a resposta varia."),
 I("L3b", "lamina", "3", "B1", "T5", "A maior parte dos alvos dos fármacos registrados são enzimas (~47%) e receptores acoplados à proteína G (~30%)."),
 I("L4", "lamina", "4", "B1", "T1", "O fármaco se liga ao alvo por forças químicas fracas e complementares (eletrostática, dipolo, van der Waals, hidrofóbica), o que explica ligação reversível e específica.",
   "Como as forças são fracas e dependem do encaixe de grupos complementares, a ligação é reversível e só ocorre em alvos de forma compatível: daí especificidade e desenho racional."),
 I("L4b", "lamina", "4", "B1", "T5", "Desenho racional de fármacos: o zanamivir foi o primeiro inibidor de neuraminidase do vírus da gripe, desenhado a partir da estrutura da enzima."),
]
# ── B2 (retomada da aula 01: associadas)
L += [
 I("L5", "lamina", "5", "B2", "T3", "Sítio ortostérico é o do agonista endógeno; sítio alostérico é outro sítio do alvo, e ligantes nos dois podem modificar a resposta quando dados juntos.",
   "O modulador alostérico não compete pelo sítio do agonista: muda a conformação e, assim, a afinidade ou a eficácia do agonista no sítio ortostérico."),
 I("L6", "lamina", "6", "B2", "T6", "Na figura de modulação, o ativador alostérico desloca a curva do agonista para a esquerda e o inibidor alostérico a rebaixa ou desloca para a direita; o inibidor competitivo desloca para a direita.",
   "O modulador positivo aumenta a resposta do agonista à mesma concentração (mais potência), sem ocupar o sítio do agonista; o competitivo ocupa o sítio e precisa ser vencido por mais agonista."),
 I("L7", "lamina", "7", "B2", "T6", "Potência é lida no eixo horizontal (EC50: concentração para metade do efeito) e eficácia na altura do platô (efeito máximo).",
   "Curva mais à esquerda alcança o mesmo efeito com menos fármaco (mais potente); platô mais alto produz mais efeito máximo (mais eficaz); são propriedades independentes."),
 I("L8", "lamina", "8", "B2", "T6", "Nas curvas X, Y e Z: X e Z têm o mesmo platô (mesma eficácia, maior que Y); Y é mais potente que Z por estar à esquerda.",
   "A pergunta da lâmina e da questão separa os dois eixos: altura do platô decide eficácia; posição horizontal decide potência, mesmo entre fármacos de eficácia diferente."),
 I("L9", "lamina", "9", "B2", "T1", "Agonista inverso liga-se ao receptor com atividade constitutiva e o estabiliza no estado inativo (atividade intrínseca negativa), reduzindo a resposta basal; antagonista neutro não muda o basal.",
   "Só há efeito inverso quando o receptor já sinaliza sem ligante; por isso a curva do agonista inverso cai abaixo do basal, enquanto o antagonista neutro fica na linha de base."),
 I("L9b", "lamina", "9", "B2", "T5", "Agonistas inversos foram descritos em vários receptores 7TM; entre canais iônicos, só no canal GABA-A."),
]
# ── B3
L += [
 I("L10", "lamina", "10", "B3", "T1", "Índice terapêutico = TD50/ED50: quanto maior, maior a janela terapêutica de segurança entre a dose que trata e a que intoxica.",
   "Como TD50 e ED50 vêm da mesma população, a razão diz quantas vezes a dose eficaz pode subir antes de intoxicar metade das pessoas; razão grande = margem grande."),
 I("L10b", "lamina", "10", "B3", "T6", "Janela terapêutica: faixa de concentração plasmática entre a mínima eficaz e a mínima tóxica (resposta terapêutica × efeitos adversos na figura).",
   "Concentrações abaixo da janela não tratam e acima dela causam efeito adverso; o objetivo da posologia é manter a concentração dentro dela."),
 I("L11", "lamina", "11", "B3", "T6", "As curvas de porcentagem de indivíduos que respondem (quantais) dão ED50, TD50 e LD50: a dose que produz efeito terapêutico, tóxico ou letal em 50% da população.",
   "O IT é populacional: compara a dose que trata metade das pessoas com a que intoxica metade; curvas afastadas = IT amplo, curvas próximas = IT estreito."),
 I("L12", "lamina", "12", "B3", "T3", "Diante de tolerância, fármaco de IT amplo permite subir a dose gradualmente; fármaco de IT estreito não, porque pequeno aumento causa toxicidade grave: busca-se a causa da tolerância.",
   "Com IT estreito a dose tóxica está perto da eficaz; subir a dose para vencer a tolerância leva à faixa tóxica (arritmia, hemorragia, depressão respiratória)."),
 I("L13", "lamina", "13", "B3", "T4", "Exemplos de IT estreito (digoxina, varfarina, lítio, opioides fortes) exigem monitorar concentração ou efeito (nível plasmático, INR); IT amplo (aspirina, ibuprofeno) tem margem grande.",
   "Quando a dose eficaz e a tóxica estão próximas, variações de depuração ou interações empurram a concentração para a faixa tóxica; por isso se mede o nível ou o efeito."),
]
# ── B4
L += [
 I("L14", "lamina", "14", "B4", "T4", "O número e a atividade dos receptores são regulados: por controle intrínseco (homeostase contra superestímulo), por estados patológicos (polimorfismo, doença) e por fármacos (agonistas, antagonistas, moduladores).",
   "Como o receptor não é fixo, a mesma dose pode dar respostas diferentes conforme a história de exposição, a doença e o genótipo: é o fio da aula."),
 I("L15", "lamina", "15", "B4", "T1", "Supersensibilidade: resposta amplificada ao agonista por falta de uma proteína inibitória da sinalização ou por mais fosforilação/atividade da cascata.",
   "Se o freio da transdução falta ou a cascata está mais ativa, cada receptor ocupado gera mais sinal e a resposta ao mesmo agonista aumenta."),
 I("L15b", "lamina", "15", "B4", "T1", "Up-regulation: aumento real do número de receptores na membrana após privação crônica do agonista (denervação ou uso prolongado de antagonista).",
   "A célula compensa a falta de estímulo expressando mais receptores; ao retirar o antagonista, há mais receptores para o agonista endógeno e a resposta fica exagerada (rebote)."),
 I("L15c", "lamina", "15", "B4", "T1", "Sinergismo: dois receptores ativados juntos dão efeito maior que a soma dos efeitos isolados (GR + PPARα: anti-inflamatório maior com menos corticoide).",
   "Como as vias convergem e se potencializam, combinar os dois estímulos permite usar doses menores de cada fármaco para o mesmo efeito, reduzindo toxicidade."),
 I("L16", "lamina", "16", "B4", "T1", "Amplificação: uma molécula sinalizadora ativa um GPCR que ativa várias proteínas G e adenilato ciclases, gerando muito AMPc e muitas quinases ativadas.",
   "Cada etapa da cascata multiplica o sinal, por isso poucos receptores ocupados bastam para resposta grande, e mudanças na cascata alteram muito a resposta."),
]
# ── B5
L += [
 I("L17", "lamina", "17", "B5", "T3", "Dessensibilização reduz a resposta por perda de acoplamento do receptor à proteína G sem mudar o número de receptores; down-regulation reduz o número total de receptores após ativação prolongada.",
   "A dessensibilização é rápida e reversível porque o receptor continua lá, só desacoplado; na down-regulation o receptor é internalizado e degradado, e a recuperação exige síntese nova."),
 I("L17b", "lamina", "17", "B5", "T3", "Taquifilaxia é queda rápida da resposta após doses repetidas em curto intervalo; tolerância é queda gradual em período prolongado e pode ser superada aumentando a dose (opioides).",
   "A escala de tempo separa os dois: na taquifilaxia o mecanismo (dessensibilização, depleção de mediador) instala-se em minutos; na tolerância, em dias a semanas, deslocando a curva para a direita."),
 I("L18", "lamina", "18", "B5", "T2", "A GRK fosforila o receptor ativo; a fosforilação atrai a β-arrestina, que se acopla à face interna e impede fisicamente a ligação da proteína G: dessensibilização (tolerância aos opioides).",
   "A β-arrestina ocupa o mesmo lugar onde a proteína G se ligaria; sem acoplamento não há segundo mensageiro, mesmo com o agonista ligado."),
 I("L19", "lamina", "19", "B5", "T2", "O receptor internalizado em endossomo pode ser reciclado à membrana (ressensibilização) ou degradado no lisossomo (down-regulation).",
   "O destino no endossomo decide se a perda de resposta é transitória (receptor volta) ou duradoura (receptor destruído precisa ser sintetizado de novo)."),
 I("L19b", "lamina", "19", "B5", "T6", "Nos gráficos, taquifilaxia aparece como picos que diminuem a cada dose repetida; tolerância como queda lenta da resposta com doses contínuas ao longo do tempo.",
   "A forma da curva no tempo é o que a prova pede para nomear (registro de respostas que caem a cada aplicação = taquifilaxia)."),
 I("L20", "lamina", "20", "B5", "T3", "Refratariedade: o sistema biológico do paciente torna-se incapaz de responder mesmo a doses altas (hipertensão que não cede a 3–4 classes); difere da resistência, ligada a patógeno ou célula tumoral.",
   "Na refratariedade falha o próprio paciente (sinalização desconectada, tecido responsivo perdido, doença avançada), por isso aumentar a dose ou trocar de classe não restaura a resposta."),
 I("L21", "lamina", "21", "B5", "T2", "Sequência: receptor ativo → fosforilação pela GRK → β-arrestina desacopla (dessensibilização) → internalização em vesícula → degradação lisossomal (down-regulation) → refratariedade crônica sem receptores.",
   "Cada etapa remove mais capacidade de resposta: a dessensibilização aguda, mantida, progride para a destruição do receptor, e sem receptor nenhuma dose funciona."),
 I("L42", "lamina", "42", "B5", "T4", "Quadro da perda de resposta por escala de tempo e contexto: taquifilaxia (aguda, minutos), tolerância (dias a semanas), resistência e refratariedade (perda de eficácia de antimicrobianos/antineoplásicos ou do sistema do paciente).",
   "Os termos descrevem a mesma consequência (menos resposta) com mecanismos e tempos diferentes; distingui-los aponta a conduta (subir dose, trocar fármaco, investigar causa)."),
]
# ── B6
L += [
 I("L22", "lamina", "22", "B6", "T1", "Ganho de função: variante que aumenta a expressão do receptor α2A (GPCR acoplado a Gi) na célula beta inibe a secreção de insulina e causa hiperglicemia (subtipo de DM2).",
   "Gi inibe a adenilato ciclase, baixa o AMPc e reduz a exocitose de insulina; com receptor em excesso, o freio fica sempre forte mesmo com glicose alta."),
 I("L23", "lamina", "23", "B6", "T6", "Na célula beta, agonistas α2 (adrenalina) agem por Gi e reduzem AMPc e secreção de insulina, enquanto incretinas agem por Gs e aumentam AMPc.",
   "As duas vias convergem no AMPc da célula beta: o mesmo nível de glicose libera mais ou menos insulina conforme o tônus Gs × Gi."),
 I("L24", "lamina", "24", "B6", "T1", "Perda de receptores: na miastenia gravis, autoanticorpos destroem os receptores nicotínicos da placa motora, causando fraqueza e fadiga; inibidores da acetilcolinesterase aumentam a ACh para os receptores restantes.",
   "Com menos receptores a mesma ACh produz menos despolarização; inibir a degradação da ACh compensa aumentando a ocupação dos receptores que sobraram."),
 I("L24b", "lamina", "24", "B6", "T1", "Perda de função do receptor androgênico (insensibilidade parcial ou completa aos andrógenos): trata-se preferencialmente com DHT, porque a aromatase não a converte em estrogênio; testosterona em excesso viraria estrogênio (ginecomastia).",
   "Quando o receptor responde mal, dar mais testosterona aumenta o substrato da aromatase e o estrogênio passa a predominar; a DHT ativa o receptor sem gerar estrogênio."),
 I("C1", "apostila", "Casos clínicos_aula 3, p. 1-2", "B6", "T1", "Caso 1: DM2 em jovem magro com insulina e peptídeo C normais por ganho de função do α2A; a hiperglicemia vem da secreção inibida na fonte, sem autoimunidade nem resistência periférica.",
   "O receptor Gi hiperativo inibe a adenilato ciclase da célula beta; por isso o quadro difere do DM1 (destruição) e do DM2 clássico (resistência).", arquivo="F2", paginas=[1, 2]),
 I("C2", "apostila", "Casos clínicos_aula 3, p. 3-6", "B6", "T1", "Caso 2: o receptor androgênico é receptor nuclear (fator de transcrição ativado por ligante) codificado no X (Xq11-q12); mutação no domínio de ligação reduz a afinidade por testosterona e DHT; herança recessiva ligada ao X.",
   "Sem afinidade o complexo não vai ao núcleo nem transcreve os genes da diferenciação masculina; por estar no X, o pai não transmite e tias maternas portadoras podem ser afetadas.", arquivo="F2", paginas=[3, 5, 6]),
 I("C2b", "apostila", "Casos clínicos_aula 3, p. 4 e 6", "B6", "T1", "Paradoxo hormonal da insensibilidade aos andrógenos: testosterona e LH altos, porque o eixo hipotálamo-hipófise não sente a testosterona pelo receptor defeituoso; o excesso é aromatizado em estrogênio.",
   "O retrocontrole negativo depende do mesmo receptor; sem ele o LH sobe, a testosterona sobe e a aromatase a converte em estradiol, gerando ginecomastia.", arquivo="F2", paginas=[4, 6]),
 I("C2c", "apostila", "Casos clínicos_aula 3, p. 6", "B6", "T1", "Expansão de repetições CAG no éxon 1 do gene AR reduz a atividade transcricional do receptor (perda de função) e causa a doença de Kennedy (atrofia muscular espinobulbar), não virilização precoce.",
   "A cauda de poliglutamina longa prejudica a transativação do receptor; por isso a alternativa de 'ganho de função' do caso 2 está errada.", arquivo="F2", paginas=[6]),
]
# ── B7
L += [
 I("L25", "lamina", "25", "B7", "T4", "Resistência: perda de eficácia por mudança genética ou adaptativa do alvo (micro-organismo ou célula tumoral): mutação estrutural do alvo, superexpressão de bombas de efluxo ou enzimas inativadoras (β-lactamase).",
   "Cada mecanismo reduz o fármaco ativo no alvo ou o encaixe no alvo; por isso a curva desloca-se para a direita (menos potência) e muitas vezes o platô cai (menos eficácia)."),
 I("L25b", "lamina", "25", "B7", "T6", "Na curva dose-resposta, resistência desloca a curva para a direita (perda de potência) e frequentemente achata o efeito máximo (perda de eficácia).",
   "Menos fármaco chega ao alvo ou o alvo liga pior (precisa de mais dose); se parte das células já não responde a nenhuma dose, o teto cai."),
 I("C3", "apostila", "Caso Clínico_3, p. 3-4", "B7", "T1", "Caso 3: adenocarcinoma pulmonar melhora com cisplatina (liga-se ao DNA, inibe replicação e transcrição, induz apoptose) e meses depois progride: resistência adquirida das células tumorais.",
   "Sob o fármaco, sobrevivem e crescem células que acumulam menos cisplatina, reparam mais o DNA ou falham em entrar em apoptose; a mesma dose perde efeito.", arquivo="F1", paginas=[3, 4]),
]
# ── B8
L += [
 I("L26", "lamina", "26", "B8", "T1", "Na prescrição, fármacos concomitantes e diferenças genéticas individuais podem mudar o efeito, porque polimorfismos alteram a farmacocinética (concentração) ou a farmacodinâmica (alvo).",
   "Um polimorfismo em enzima ou transportador muda quanto fármaco chega ao alvo; um polimorfismo no receptor muda o que a mesma concentração produz."),
 I("L28", "lamina", "28", "B8", "T4", "Os polimorfismos de interesse farmacológico afetam três grupos: enzimas do metabolismo, transportadores de fármacos e receptores.",
   "Os dois primeiros alteram a concentração (farmacocinética) e o terceiro a resposta à concentração (farmacodinâmica); a aula e o artigo seguem essa divisão."),
 I("L29", "lamina", "29", "B8", "T5", "As enzimas do citocromo P450 são as que mais contribuem para o metabolismo de fármacos; ficam na membrana do retículo endoplasmático liso (e na interna da mitocôndria), sobretudo no fígado (57 genes CYP)."),
 I("L29b", "lamina", "29", "B8", "T3", "Reações de fase I (oxidação, redução, hidrólise) e de fase II (conjugação: glicuronidação, sulfatação, acetilação, metilação, glutationa) podem ser alteradas por polimorfismos.",
   "Polimorfismo na enzima de uma fase muda a velocidade daquela etapa e, assim, quanto fármaco ativo ou metabólito se acumula."),
 I("L30", "lamina", "30", "B8", "T4", "Fenótipos metabolizadores: rápido (duplicação do gene, mais enzima, sem efeito), intermediário (normal, a maioria) e lento (enzima reduzida ou ausente por deleção ou mRNA instável, toxicidade).",
   "Para fármaco ativo inativado pela enzima, mais enzima baixa a concentração abaixo da janela e menos enzima a eleva acima dela."),
 I("L30b", "lamina", "30", "B8", "T1", "Metabolizador ultrarrápido resulta de cópias múltiplas (duplicação) do gene da enzima, que aumentam a quantidade de enzima e baixam a exposição ao fármaco ativo.",
   "Mais cópias do gene → mais enzima → depuração maior → concentração cai abaixo da janela e o tratamento falha na dose padrão."),
 I("L32", "lamina", "32", "B8", "T1", "Transportadores de fármacos (intestino, fígado, epitélio renal) determinam absorção, biodisponibilidade e eliminação; polimorfismos mudam sua expressão ou conformação e a afinidade pelo substrato.",
   "Se o transportador expressa menos ou liga pior, muda quanto fármaco entra no sangue, no hepatócito ou sai na urina, e a concentração sistêmica muda."),
 I("L32b", "lamina", "32", "B8", "T1", "Superexpressão da glicoproteína P (bomba de efluxo ABC) aumenta a saída do paclitaxel da célula tumoral e é um mecanismo de resistência ao quimioterápico.",
   "A bomba usa ATP para expulsar o fármaco; menos fármaco intracelular significa menos efeito no alvo dentro da célula."),
 I("L32c", "lamina", "32", "B8", "T3", "Resistência intrínseca: células tumorais com alterações que as tornam insensíveis ao fármaco já existem antes do tratamento, comum pela heterogeneidade do tumor (difere da adquirida, que surge sob tratamento).",
   "Como o tumor é heterogêneo, um subgrupo resistente pode estar presente desde o início e ser selecionado pelo tratamento."),
 I("L34", "lamina", "34", "B8", "T1", "O polimorfismo A118G do receptor μ-opioide (OPRM1) troca Asn40 por Asp, perde um sítio de N-glicosilação e cria sítio de metilação CpG: menos receptor expresso e resposta fraca à morfina.",
   "A analgesia opioide depende da densidade de receptores μ; com metade do mRNA e menos receptor na membrana, a mesma dose ocupa menos receptores e analgesia menos."),
 I("L35", "lamina", "35", "B8", "T5", "Em painel genético, variante de significado incerto (VUS) é a que não tem dados suficientes para definir efeito; resultado negativo não descarta a condição."),
 I("L36", "lamina", "36", "B8", "T1", "Teste de expressão de 21 genes do tumor de mama (Oncotype DX) gera um escore de recorrência que prevê quem se beneficia de quimioterapia.",
   "A biologia tumoral individual (proliferação, receptor hormonal, HER2) prediz a resposta; escore alto indica benefício, escore baixo poupa a paciente de quimioterapia inútil."),
 I("L39", "lamina", "39", "B8", "T1", "Cada indivíduo tem variantes gênicas próprias que influenciam como o organismo processa e responde ao fármaco, afetando eficácia e segurança.",
   "Variação no gene muda a proteína (enzima, transportador, receptor) e, por ela, a concentração ou a resposta ao fármaco."),
 I("L40", "lamina", "40", "B8", "T4", "Tipos de variante: SNP (mais comum; codificante não sinônimo como TPMT*3A, sinônimo, não codificante como CYP3A5*3), pequenas inserções/deleções (repetição TA no UGT1A1) e variação de número de cópias (CYP2D6 até 13 cópias; deleção de GSTM1).",
   "O tipo de variante decide o efeito: SNP codificante troca aminoácido, não codificante muda expressão, CNV muda a quantidade de enzima."),
 I("L43", "lamina", "43", "B8", "T5", "Vias comuns do metabolismo de fármacos: fase I (oxidação, redução, hidrólise) e fase II (glicuronidação, sulfatação, acetilação, metilação, conjugação com glutationa e aminoácidos)."),
]
# ── B9
L += [
 I("L41", "lamina", "41", "B9", "T3", "Atividade intrínseca é a capacidade da molécula de ativar o receptor, medida in vitro de 0 (antagonista) a 1 (agonista pleno) em milissegundos a minutos; eficácia clínica é o benefício do tratamento medido no paciente em semanas a anos.",
   "Uma descreve o complexo fármaco-receptor e a outra o desfecho do paciente; um agonista pleno pode não ter eficácia clínica se o alvo não muda a doença."),
]
# ── artigo (F3)
A = "F3"; N = "Farmacogenética (Metzger, Souza-Costa, Tanus-Santos 2006)"
L += [
 I("A1", "apostila", f"{N}, p. 1", "B8", "T1", "Pacientes com a mesma dose padrão variam entre não responder, responder parcialmente e ter reação adversa, por doença, diferenças de farmacocinética e farmacodinâmica, ambiente e genética.",
   "Esses fatores mudam a concentração no alvo ou a resposta do alvo; a farmacogenética estuda a parte genética dessa variabilidade.", arquivo=A, paginas=[1]),
 I("A2", "apostila", f"{N}, p. 2", "B8", "T3", "Farmacogenética estuda o efeito de genes isolados na resposta a fármacos; farmacogenômica estuda vários genes e suas interações ao mesmo tempo.",
   "A diferença é de escala (um gene × o genoma), mas o objetivo é o mesmo: individualizar a terapia pelo genótipo.", arquivo=A, paginas=[2]),
 I("A3", "apostila", f"{N}, p. 2", "B8", "T5", "Polimorfismo genético é a variação de sequência estável na população com frequência de 1% ou mais (SNP, deleções, repetições em número variável).", arquivo=A, paginas=[2]),
 I("A4", "apostila", f"{N}, p. 2", "B8", "T1", "Polimorfismos alteram a resposta ao mudar a expressão (estabilidade do mRNA) ou a conformação da proteína, aumentando ou reduzindo sua atividade.",
   "Menos mRNA estável dá menos proteína; conformação alterada muda afinidade ou catálise; em ambos os casos a atividade da enzima, transportador ou receptor muda.", arquivo=A, paginas=[2]),
 I("A5", "apostila", f"{N}, p. 3", "B8", "T1", "A varfarina é inativada por hidroxilação pela CYP2C9; os alelos *2 e *3 reduzem a atividade enzimática, e portadores precisam de dose de manutenção menor ou sangram.",
   "Menos atividade da enzima que inativa → varfarina ativa acumula → anticoagulação excessiva na dose padrão; IT estreito torna isso perigoso.", arquivo=A, paginas=[3]),
 I("A6", "apostila", f"{N}, p. 4", "B8", "T1", "Inibidores da bomba de prótons são metabolizados pela CYP2C19: metabolizadores lentos têm maior exposição, pH gástrico mais alto e melhor erradicação do H. pylori; metabolizadores extensivos precisariam de doses 2–4× maiores.",
   "Metabolizar menos o IBP mantém concentração mais alta e por mais tempo, então a supressão ácida é maior com a mesma dose.", arquivo=A, paginas=[4]),
 I("A7", "apostila", f"{N}, p. 4-5", "B8", "T1", "A CYP2D6 metaboliza 20–25% dos fármacos (antidepressivos tricíclicos); cópias múltiplas ativas tornam o paciente ultrarrápido e não responsivo (nortriptilina); falta de alelos funcionais aumenta efeitos adversos.",
   "Mais cópias → mais enzima → concentração baixa → falta de resposta; sem alelos funcionais → acúmulo → efeito adverso; a dose varia de 28–60% (lento) a 140–180% (ultrarrápido) da padrão.", arquivo=A, paginas=[4, 5]),
 I("A8", "apostila", f"{N}, p. 5", "B8", "T1", "A TPMT inativa tiopurinas (mercaptopurina, azatioprina) por S-metilação; deficiência genética acumula nucleotídeos de tioguanina e causa toxicidade hematológica grave na dose padrão.",
   "Sem a via principal de inativação no tecido hematopoiético, o fármaco ativo acumula na medula; homozigotos deficientes recebem 6–10% da dose.", arquivo=A, paginas=[5]),
 I("A9", "apostila", f"{N}, p. 5", "B8", "T1", "Polimorfismos do gene ABCB1 da glicoproteína P (C3435T, G2677T) mudam sua expressão e alteram em 25–35% a biodisponibilidade e a depuração renal da digoxina.",
   "A P-gp expulsa a digoxina no intestino e no túbulo renal; mais ou menos bomba muda quanto entra e quanto sai, e a digoxina tem IT estreito.", arquivo=A, paginas=[5]),
 I("A10", "apostila", f"{N}, p. 5", "B8", "T1", "O alelo *5 do OATP-C (SLCO1B1) reduz a captação hepática de estatinas (pravastatina): nível plasmático alto e menos fármaco no hepatócito, onde ele age.",
   "O transportador leva a estatina do sangue para o hepatócito; com ele defeituoso, ela sobra no plasma e falta no alvo hepático.", arquivo=A, paginas=[5]),
 I("A11", "apostila", f"{N}, p. 6", "B8", "T1", "Polimorfismos de receptores também mudam a resposta: homozigotos Arg16 do receptor β2-adrenérgico dessensibilizam mais com isoproterenol e respondem diferente ao albuterol; polimorfismos do canal SCN1 mudam a resposta à carbamazepina.",
   "A variante altera o acoplamento ou a regulação do receptor; por isso a mesma concentração do agonista dá resposta diferente (farmacodinâmica).", arquivo=A, paginas=[6]),
 I("A12", "apostila", f"{N}, p. 6", "B8", "T1", "Perspectiva: testes com populações geneticamente caracterizadas podem facilitar a aprovação de fármacos e resgatar fármacos rejeitados para subgrupos que respondem; validar marcadores é o limite atual.",
   "Se o genótipo prevê quem responde ou intoxica, o ensaio pode selecionar quem se beneficia, aumentando o sucesso e reduzindo risco.", arquivo=A, paginas=[6]),
]
# ── caso 3 (F1) páginas de anamnese
# ── livro (Rang & Dale)
R = "Rang & Dale, cap. 2-3 (dessensibilização)"
L += [
 I("R1", "livro", f"{R}, cap. 2 Dessensibilização e taquifilaxia", "B5", "T4", "Mecanismos de perda de efeito com uso repetido: alteração do receptor, translocação (internalização), depleção de mediadores, aumento da degradação metabólica do fármaco, adaptação fisiológica e extrusão ativa do fármaco.",
   "Cada mecanismo age em um elo da cadeia fármaco-alvo-resposta (receptor, sinal, concentração, homeostase), por isso há perda de efeito sem que o fármaco mude."),
 I("R2", "livro", f"{R}, cap. 2 depleção de mediadores", "B5", "T1", "Fármacos que agem liberando aminas das terminações (anfetamina) têm taquifilaxia acentuada porque esgotam os estoques de aminas.",
   "O efeito depende de um mediador armazenado; doses repetidas em curto intervalo esvaziam o estoque, e a dose seguinte não tem o que liberar."),
 I("R3", "livro", f"{R}, cap. 2 adaptação fisiológica", "B5", "T1", "Adaptação fisiológica: o efeito anti-hipertensivo dos diuréticos tiazídicos é limitado pela ativação gradual do sistema renina-angiotensina, que gera tolerância.",
   "A homeostase reage ao efeito do fármaco com uma resposta contrária; quando ela se instala lentamente, o efeito vai diminuindo (tolerância)."),
 I("R4", "livro", f"{R}, cap. 3 dessensibilização dos GPCRs", "B5", "T3", "Dessensibilização homóloga: a GRK fosforila só o receptor ativado pelo agonista; heteróloga: PKA/PKC ativadas por um receptor fosforilam também outros receptores, que perdem resposta.",
   "A GRK reconhece o receptor no estado ativo (específica do agonista); PKA e PKC são pouco seletivas e fosforilam receptores vizinhos, por isso um agonista pode dessensibilizar outro receptor."),
 I("R5", "livro", f"{R}, cap. 2 translocação de receptores", "B5", "T1", "Uso terapêutico da down-regulation: o GnRH dado de forma contínua (e não pulsátil) inibe paradoxalmente a liberação de gonadotrofinas (endometriose, câncer de próstata).",
   "O estímulo contínuo internaliza os receptores de GnRH da hipófise; sem receptores, a secreção de LH e FSH cai, o oposto do efeito pulsátil fisiológico."),
 I("R6", "livro", f"{R}, cap. 2 alteração no metabolismo", "B5", "T1", "Tolerância por aumento do metabolismo: doses repetidas de barbitúricos e etanol induzem a própria degradação e a concentração plasmática cai.",
   "A indução enzimática acelera a depuração; a mesma dose gera concentração menor, o que é tolerância farmacocinética, distinta da farmacodinâmica no receptor."),
]
# ── questões e objetivos (F19 = catálogo da aula)
Q = "F19"
L += [
 I("Q-o9", "prova", "[Objetivo-FD] o9", "B5", "T4", "Responder o objetivo 9: a perda de resposta terapêutica relaciona-se a dessensibilização, taquifilaxia, tolerância, refratariedade e resistência, cada uma com mecanismo e tempo próprios.",
   "Distinguir os cinco termos pelo mecanismo (desacoplamento, perda de receptor, adaptação, falha do sistema, mudança do alvo) e pela escala de tempo é o que o objetivo pede.", arquivo=Q),
 I("Q-o4", "prova", "[Objetivo-FD] o4", "B3", "T1", "Responder o objetivo 4: um mesmo fármaco tem curvas de efeito terapêutico, tóxico e letal; janela terapêutica é a faixa entre efeito e toxicidade e orienta escolha e dose.",
   "A distância entre as curvas (IT) diz quanta margem há; fármaco com janela estreita exige monitorar e não aumentar a dose às cegas.", arquivo=Q),
 I("Q-q40", "prova", "[Orientadoras-FD] q40", "B3", "T1", "Questão 40 (gabarito E): com IT estreito, cuidado na seleção da dose e acompanhamento, porque a margem entre efeito e toxicidade é pequena.",
   "Pequena variação de dose ou exposição atravessa a fronteira para a faixa tóxica.", arquivo=Q),
 I("Q-fc1q4", "prova", "[Orientadoras-FC1] q4", "B8", "T1", "Questão FC1 q4 (gabarito B): acetilador lento da NAT2 acumula isoniazida e tem hepatotoxicidade na dose padrão.",
   "Acetilação lenta reduz o clearance metabólico, então a concentração do fármaco nativo sobe na dose padrão.", arquivo=Q),
 I("Q-cl2q10", "prova", "[Orientadoras-ClearanceII] q10", "B8", "T1", "Questão Clearance II q10 (gabarito B): metabolizador pobre da CYP2D6 tem metoprolol plasmático alto e mais efeito adverso (bradicardia) que o ultrarrápido.",
   "Sem enzima funcional o clearance metabólico do fármaco ativo cai e a curva de concentração fica muito acima.", arquivo=Q),
 I("Q-p5q1", "prova", "[QuestoesUC19] p5q1", "B2", "T6", "Questão das curvas X, Y, Z (gabarito A): X mais potente que Y, Y mais potente que Z; X e Z com eficácia igual e maior que Y; deslocamento horizontal é potência, platô é eficácia.",
   "Ler os dois eixos da curva separadamente evita a pegadinha da alternativa E, que troca potência por eficácia.", arquivo=Q),
 I("Q-p6q2", "prova", "[QuestoesUC19] p6q2", "B3", "T1", "Questão da digoxina (gabarito B): IT estreito + depuração renal reduzida + dose dobrada levam à faixa tóxica; avaliar função renal, interações e nível antes de reajustar; tolerância não autoriza subir a dose.",
   "Com IT estreito, qualquer aumento de exposição (menos depuração ou mais dose) cruza o limiar tóxico.", arquivo=Q),
 I("Q-p7q3", "prova", "[QuestoesUC19] p7q3", "B7", "T1", "Questão da cisplatina (gabarito B): resistência adquirida do tumor por menor acúmulo intracelular, maior reparo de DNA ou falha da apoptose; curva para a direita e com efeito máximo menor.",
   "As adaptações reduzem o fármaco no alvo ou a consequência da lesão do DNA; as alternativas de taquifilaxia e refratariedade descrevem outros fenômenos.", arquivo=Q),
 I("Q-p8q4", "prova", "[QuestoesUC19] p8q4", "B8", "T1", "Questão dos fenótipos (gabarito B): para fármaco ativo inativado pela enzima, metabolizador lento tem mais exposição, meia-vida maior e toxicidade; rápido tem menos exposição e falha; para pró-fármaco é o contrário.",
   "A enzima reduz o fármaco ativo; menos enzima mantém mais fármaco ativo, mais enzima remove mais rápido. Se a enzima ativa um pró-fármaco, a lógica se inverte.", arquivo=Q),
 I("Q-dessens", "prova", "[Prova2021] dessens", "B5", "T1", "Prova 2021 (gabarito: nenhuma incorreta): dessensibilização é defesa contra superestímulo, é reversível, pode ser heteróloga (ativar B dessensibiliza A) e é mediada por mudança no receptor ou na sinalização.",
   "As quatro afirmações vêm do mecanismo: fosforilação reversível, quinases pouco seletivas (heteróloga) e proteção da célula contra estímulo excessivo.", arquivo=Q),
 I("Q-janela", "prova", "[Prova2021] janela", "B3", "T6", "Prova 2021 (gabarito B): o fármaco mais adequado é aquele cuja faixa de concentração que produz efeito cai dentro da janela terapêutica.",
   "Fármaco que só atinge efeito acima da janela causaria toxicidade antes de tratar; o que atinge efeito abaixo dela tem margem para dose ajustada.", arquivo=Q),
 I("Q-taqui", "prova", "[Prova2021] taquifilaxia", "B5", "T6", "Prova 2021 (gabarito: taquifilaxia): respostas iônicas que diminuem a cada incubação repetida de olvanil ou glicerilnonivamida em curto intervalo indicam taquifilaxia.",
   "Queda rápida da resposta entre aplicações próximas é a definição de taquifilaxia; tolerância seria queda lenta ao longo de dias.", arquivo=Q),
 I("Q-alost", "prova", "[Prova2021] alosterico", "B2", "T6", "Prova 2021 (gabarito a): modulador alostérico positivo desloca a curva do agonista para a esquerda, aumentando a potência sem mudar o efeito máximo.",
   "O modulador muda a conformação e aumenta a afinidade do agonista no sítio ortostérico; menos agonista atinge o mesmo efeito.", arquivo=Q),
 I("Q-c1", "prova", "[Caso] c1", "B6", "T1", "Caso 1 (gabarito B): ganho de função do α2A (Gi) inibe a secreção de insulina pela célula beta.",
   "Gi inibe a adenilato ciclase e reduz AMPc; menos AMPc, menos exocitose de insulina, hiperglicemia sem autoimunidade nem resistência.", arquivo=Q),
 I("Q-c2", "prova", "[Caso] c2", "B6", "T1", "Caso 2 (gabarito C): gene AR no cromossomo X; mutação no domínio de ligação reduz a afinidade por testosterona e DHT.",
   "A perda de afinidade impede o receptor nuclear de transcrever os genes de virilização; Y, tirosina-quinase e CAG com ganho de função são distratores.", arquivo=Q),
 I("Q-c3", "prova", "[Caso] c3", "B7", "T1", "Caso 3: a ineficácia da cisplatina após melhora inicial é resistência adquirida das células tumorais.",
   "O tratamento seleciona clones com menos acúmulo do fármaco, mais reparo de DNA ou apoptose falha, e a dose antes eficaz perde efeito.", arquivo=Q),
]
# ── trechos de arquivos da UC/provas lidos
L += [
 I("U14", "resumo", "Questões UC19, p. 5-8", "B3", "T1", "Questões 1-4 de farmacodinâmica (curvas X/Y/Z, IT da digoxina, resistência à cisplatina, fenótipos metabolizadores): cada uma tem item próprio Q-p5q1 a Q-p8q4.",
   "O arquivo novo de questões da UC (18/11) cobra esta aula em quatro questões; o card de cada item deixa resolvê-las.", arquivo="F14", paginas=[5, 6, 7, 8]),
 I("U14b", "resumo", "Questões UC19, p. 1-4", "", "", "Questões de farmacoeconomia, anticorpos monoclonais, receptor tirosina-quinase e BCR-ABL.", fora="outra aula: 06 Farmacocinética IV (farmacoeconomia, monoclonais, tirosina quinase)", arquivo="F14", paginas=[1, 2, 3, 4]),
 I("U17", "prova", "Prova UC19 2021, p. 1, 5, 7", "B5", "T1", "Prova 2021: dessensibilização, janela terapêutica, taquifilaxia e modulação alostérica são cobradas (itens Q-dessens, Q-janela, Q-taqui, Q-alost).",
   "Cada questão da prova dessa aula tem item e card que permite resolvê-la.", arquivo="F17", paginas=[1, 5, 7, 8, 9]),
 I("U17b", "prova", "Prova UC19 2021, p. 2-4, 6, 10-12, 14-16", "", "", "Questões de Vd, depuração renal, primeira passagem, ADME, biodisponibilidade, meia-vida, CYP, EC50, agonista parcial, genéricos.", fora="outra aula: 01 (EC50, agonista parcial, reações adversas) e 02/03 (Vd, CL, primeira passagem, F, meia-vida, CYP, genéricos)", arquivo="F17", paginas=[2, 3, 4, 6, 10, 11, 12, 14, 15, 16]),
 I("U6", "prova", "Todas as questões, p. 3, 27, 41", "", "", "Digoxina e bioequivalência (p. 3) e cálculo com IT de 1,2 (p. 27, 41).", fora="outra aula: 03 (bioequivalência da digoxina) e 02 (conta de dose com IT 1,2, conta de papel)", arquivo="F6", paginas=[3, 27, 41]),
 I("U9", "resumo", "Objetivos cognitivos, p. 1-2", "B5", "T4", "Objetivos de farmacodinâmica 4 (janela terapêutica) e 9 (perda de resposta) são desta aula (itens Q-o4 e Q-o9); 1-3 e 5-8 são da aula 01.",
   "Os objetivos são a lista oficial do que a avaliação de 30/11 pode cobrar desta aula.", arquivo="F9", paginas=[1, 2]),
 I("U7", "resumo", "Ementa UC19, p. 1", "B8", "T1", "A ementa lista farmacogenética como tema da UC, junto com ensaios biológicos e de toxicidade.",
   "Confirma que a farmacogenética da aula é conteúdo avaliado, não extra opcional.", arquivo="F7", paginas=[1]),
 I("U13", "resumo", "Cronograma UC19, p. 1", "", "", "Datas: farmacodinâmica com Emer; avaliação em 30/11 (TB) e 24/11 (TA).", fora="cronograma: só datas e professores, sem conteúdo para card", arquivo="F13", paginas=[1]),
 I("U15", "resumo", "De Nucci cap. 1, p. 13", "B8", "T1", "De Nucci: o metabolismo depende do número de cópias funcionais do gene e das isoformas; a varfarina, de IT estreito, varia muito conforme o polimorfismo.",
   "Confirma o artigo: cópias e isoformas mudam a atividade da enzima, e IT estreito torna a variação clinicamente perigosa.", arquivo="F15", paginas=[13]),
]

# páginas sem conteúdo
sem_lam = {"1": "capa (título da aula, professor)", "2": "pergunta de abertura sem conteúdo ('como os fármacos exercem suas ações? só que não')",
           "27": "capa do artigo de farmacogenética (lido inteiro como F3, itens A1-A12)", "31": "título de seção (polimorfismos de transportadores)",
           "33": "título de seção (polimorfismos de receptores)", "37": "referências bibliográficas (Goodman, Rang)", "38": "título 'Extras'"}
pag_sem = {
 "F1": {"1": "anamnese do caso 3 (identificação, tabagismo, hemoptise), sem conteúdo farmacológico; o que importa está na p. 3-4 (item C3)",
        "2": "exame físico e exames do caso 3, sem conteúdo farmacológico; item C3"},
 "F3": {"7": "referências bibliográficas do artigo"},
 "F17": {}, "F14": {},
}
trechos = {"F14": "1-8", "F17": "1-16", "F6": "3, 27, 41", "F9": "1-2", "F7": "1", "F13": "1", "F15": "13"}
d = {"versao": 2, "revisao_feedback": 1,
 "o_que_a_aula_ensina": "Por que a resposta ao mesmo fármaco varia e se perde. A aula parte da cadeia fármaco → alvo → resposta → efeito e de três medidas dela (potência, eficácia, índice terapêutico), e então mostra o que muda esses elos: a regulação do próprio receptor (supersensibilidade, up-regulation, sinergismo; dessensibilização, down-regulation, taquifilaxia, tolerância, refratariedade), doenças que ganham ou perdem função do receptor, a resistência de micro-organismos e tumores e a farmacogenética (polimorfismos de enzimas, transportadores e receptores).",
 "onde_se_encaixa": "Segunda aula de farmacodinâmica da Prof. Emer, depois da aula 01 (alvos, agonismo, antagonismo, alosterismo) e das três de farmacocinética do Prof. Gilberto: liga a farmacodinâmica à farmacocinética pela variabilidade individual (fenótipo metabolizador, transportadores) e prepara o deck extra de mecanismos (07).",
 "o_que_lembrar": "IT = TD50/ED50 e a conduta diante de IT estreito; a sequência GRK → β-arrestina → internalização → degradação e os cinco termos de perda de resposta com mecanismo e tempo; up-regulation e supersensibilidade; ganho e perda de função do receptor (α2A/Gi, nAChR na miastenia, receptor androgênico); resistência e seu efeito na curva; fenótipos metabolizadores e exemplos clássicos (CYP2D6, CYP2C9, CYP2C19, TPMT, NAT2, P-gp, OATP1B1, OPRM1).",
 "clinica_e_tema": False, "motivo_clinica": "",
 "blocos": BLOCOS, "itens": L, "laminas_sem_conteudo": sem_lam, "paginas_sem_conteudo": pag_sem, "trechos": trechos,
 "divergencias": ["Lâmina 17: taquifilaxia não revertida por aumento de dose; lâmina 42: aumento de dose 'pode ser capaz de restaurar'. Rang trata taquifilaxia como sinônimo de dessensibilização rápida (minutos). Os cards separam taquifilaxia e tolerância pelo tempo e só afirmam a reversão pela dose na tolerância (lâmina 17, sem contradição)."],
}
(H / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(L), "itens")
