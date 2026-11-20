# Lista (versão 2) da UC19 05 Farmacocinética III — desenvolvimento, outras vias, ensaios clínicos (lida inteira em 20/11/2026).
import json, pathlib
H = pathlib.Path(__file__).parent
BLOCOS = [
 {"id": "B1", "titulo": "Etapas de desenvolvimento: não clínico, fases 0 a IV", "laminas": "1-11, 34, 41, 46", "papel": "principio"},
 {"id": "B2", "titulo": "Exemplos de fase I a IV (dapaconazol, lodenafil, RSD921, RC-3095, FAAH, heparina)", "laminas": "3-4, 12-33, 35-40, 42-45, 47-52", "papel": "exemplo", "ilustra": "B1"},
 {"id": "B3", "titulo": "Vias de administração: vantagens e desvantagens de cada uma", "laminas": "53-80", "papel": "principio"},
 {"id": "B4", "titulo": "Via pulmonar e dispositivos inalatórios", "laminas": "81-96", "papel": "principio"},
 {"id": "B5", "titulo": "Via transdérmica: barreira e tecnologias", "laminas": "97-110", "papel": "principio"},
 {"id": "B6", "titulo": "Ensaios clínicos: classificação e desenho", "laminas": "111-113, 117-119, 127", "papel": "principio"},
 {"id": "B7", "titulo": "Armadilhas de interpretação: comparações múltiplas, patrocínio, Simpson, meta-análise", "laminas": "114-116, 120-126, 128-138, 148-149, 174", "papel": "principio"},
 {"id": "B8", "titulo": "Efeito placebo: cirurgia placebo, placebo aberto, meta-análise", "laminas": "139-147, 150-173", "papel": "exemplo", "ilustra": "B6"},
]
def I(id, fonte, ref, bloco, tipo, saber, porque="", fora="", arquivo=None, paginas=None):
    d = {"id": id, "fonte": fonte, "ref": ref, "bloco": bloco, "saber": saber, "tipo": tipo, "fora": fora, "porque": porque}
    if arquivo: d["arquivo"] = arquivo
    if paginas: d["paginas"] = paginas
    return d
L = []
L += [
 I("L2", "lamina", "2", "B1", "T2", "Sequência do desenvolvimento: testes não clínicos (in vitro e em animais, PK/PD e toxicologia) → fase I (voluntários sadios) → fase II (poucos pacientes) → fase III (muitos pacientes) → fase IV (população, pós-mercado).",
   "Cada etapa só começa quando a anterior mostrou segurança suficiente; o número de pessoas expostas cresce à medida que o risco desconhecido diminui."),
 I("L3", "lamina", "3", "B1", "T5", "Dezenas de milhares de roedores são usados por ano em testes de toxicidade de fármacos."),
 I("L4", "lamina", "4", "B1", "T1", "Desde 2022 o FDA não exige mais teste em animais para aprovar fármaco novo (alternativas sem animal valem); aprovação acelerada aceita desfecho substituto (lecanemab: remoção de placa amiloide).",
   "Desfecho substituto é medida biológica que se supõe prever benefício clínico; aprovar por ela é mais rápido, mas o benefício real pode não vir."),
 I("L5", "lamina", "5", "B1", "T1", "Fase 0: microdose em poucos voluntários sadios antes da fase I, para ver farmacocinética humana cedo, sem efeito farmacológico.",
   "Como a dose é subterapêutica, o risco é mínimo, e a fase 0 descarta cedo moléculas com PK humana ruim."),
 I("L6", "lamina", "6-10", "B1", "T4", "A fase I avalia quatro coisas: segurança (toxicidade em órgãos), tolerabilidade (sintomas desagradáveis), farmacocinética (biodisponibilidade, curva no tempo, acúmulo, linearidade) e efeitos farmacodinâmicos.",
   "É a primeira exposição humana: antes de saber se trata, é preciso saber se é seguro, tolerável e como o corpo lida com o fármaco."),
 I("L11", "lamina", "11", "B1", "T5", "Fase I é feita geralmente em poucos voluntários sadios (20 a 80)."),
 I("L34", "lamina", "34", "B1", "T1", "Fase II: poucos pacientes (60 a 120), estudo de prova de conceito (o fármaco funciona na doença?) e seleção de dose.",
   "Só depois de segura em sadios faz sentido testar o efeito em quem tem a doença; o número pequeno limita o risco antes do grande ensaio."),
 I("L41", "lamina", "41", "B1", "T1", "Fase III: multicêntrica, com grande número de pacientes, essencial para o registro na agência regulatória; avalia efeito terapêutico, dose e toxicidade.",
   "Muitos pacientes e vários centros dão poder estatístico e generalização para provar eficácia e achar efeitos adversos menos frequentes."),
 I("L46", "lamina", "46", "B1", "T1", "Fase IV: após o registro, com o medicamento já comercializado; descobre novas indicações, ajusta dose e identifica reações adversas raras.",
   "Reação rara (1 em 10.000) só aparece quando muitas pessoas usam o fármaco, número que nenhuma fase III alcança."),
]
L += [
 I("L12", "lamina", "12-14", "B2", "T1", "Exemplo de fase I tópica (dapaconazol): o fármaco é aplicado na pele de um lado e placebo do outro, avaliando irritação local e nível plasmático.",
   "O controle no mesmo voluntário separa o efeito do fármaco do efeito do veículo ou da pele de cada pessoa."),
 I("L16", "lamina", "16-20", "B2", "T2", "Fase I com dose progressiva (lodenafil): cada voluntário recebe doses crescentes em períodos separados por washout, um voluntário por dia, com coleta de sangue e monitorização da pressão arterial.",
   "Escalar a dose aos poucos permite parar antes da dose tóxica; o washout impede que a dose anterior contamine a seguinte."),
 I("L21", "lamina", "21-23", "B2", "T6", "Exemplo de fase I para farmacocinética (RSD921): curva de concentração plasmática média após infusão IV curta em voluntários sadios, em escala log.",
   "A curva descreve como o corpo lida com o fármaco (queda multiexponencial), o objetivo farmacocinético da fase I."),
 I("L24", "lamina", "24-28", "B2", "T1", "Em oncologia a fase I é feita em pacientes com câncer avançado (RC-3095), não em voluntários sadios, porque o fármaco é tóxico demais para expor sadios.",
   "O risco só se justifica em quem pode ter benefício; por isso a regra 'fase I em sadios' tem exceção nos citotóxicos."),
 I("L29", "lamina", "29-31", "B2", "T1", "Exemplo de primeira dose em humanos (inibidor de FAAH V158866): bem tolerado, PK previsível e aumento de endocanabinoides dependente da dose.",
   "Mostra os resultados típicos que uma fase I precisa produzir antes da fase II: tolerabilidade, PK e um marcador farmacodinâmico."),
 I("L32", "lamina", "32-33", "B2", "T1", "Acidente de fase I (BIA 10-2474, inibidor de FAAH): doses únicas sem problema, mas doses múltiplas da maior dose causaram lesão neurológica grave e uma morte; efeito limiar.",
   "Efeito tóxico pode só surgir acima de um limiar ou com acúmulo em doses repetidas; por isso a escalada é cautelosa e a dose múltipla é etapa própria."),
 I("L35", "lamina", "35-40", "B2", "T1", "Ensaio de não inferioridade (dapaconazol × cetoconazol): o novo fármaco é aceito se o intervalo de confiança da diferença não ultrapassa a margem de não inferioridade pré-definida.",
   "Quando já existe tratamento eficaz, não é ético usar placebo; a pergunta passa a ser se o novo não é pior além de uma margem aceitável."),
 I("L37", "lamina", "37, 42", "B2", "T3", "Conjuntos de análise: por intenção de tratar (todos os randomizados, no grupo sorteado) × por protocolo (só quem seguiu o protocolo); não inferioridade precisa ser vista nos dois.",
   "A análise por intenção de tratar preserva a randomização e é conservadora; a por protocolo mostra o efeito em quem tomou certo; concordância entre elas fortalece o resultado."),
 I("L43", "lamina", "43-45", "B2", "T6", "Curva de probabilidade até a cura (Kaplan-Meier) e desfecho primário com margem de não inferioridade (-16,8%) no ensaio de fase III do dapaconazol.",
   "O desfecho primário é definido antes do estudo e responde a pergunta principal; a figura mostra estimativa e intervalo contra a margem."),
 I("L47", "lamina", "47-52", "B2", "T1", "Exemplo de estudo piloto randomizado e de meta-trial (heparina inalada na COVID-19): resultado promissor do piloto confirmado depois em análise conjunta de vários ensaios.",
   "Piloto pequeno gera hipótese; só ensaios maiores ou combinados dão a resposta com poder suficiente."),
]
L += [
 I("L54", "lamina", "54-55", "B3", "T3", "Via oral: conveniente e aceita socialmente, mas o fármaco passa pelo estômago, intestino e fígado (primeira passagem), sofre efeito do alimento, pode não ser absorvido ou ser metabolizado pelas bactérias intestinais.",
   "Tudo o que fica entre o lúmen e a circulação sistêmica pode destruir ou reter fármaco, reduzindo a biodisponibilidade."),
 I("L56", "lamina", "56-57", "B3", "T1", "Via sublingual: absorção rápida e sem primeira passagem (a drenagem vai direto à circulação sistêmica); inconveniente no uso crônico, irrita a mucosa e a salivação faz engolir.",
   "A veia da mucosa oral drena para a cava, não para a porta; se o paciente engole, o fármaco vira oral e perde a vantagem."),
 I("L58", "lamina", "58-60", "B3", "T1", "Via subcutânea: autoadministrável, absorção mais lenta (capilares e linfáticos), melhor adesão e menor custo; absorção prejudicada na falência circulatória periférica e irregular com lipodistrofia do uso crônico.",
   "A absorção depende do fluxo do tecido: com fluxo baixo (choque) quase não absorve; tecido alterado pelo uso repetido absorve de modo irregular."),
 I("L61", "lamina", "61-63", "B3", "T3", "Via intramuscular: confiável, serve para fármaco irritante e para formulação de depósito, absorção mais rápida que a subcutânea; não é autoadministrável, dói e o veículo importa.",
   "O músculo tem mais fluxo que o subcutâneo (absorção mais rápida); veículo oleoso libera devagar (depósito)."),
 I("L62", "lamina", "62", "B3", "T6", "Curva do meloxicam IM × IV: pela via IV o pico é imediato; pela IM a concentração sobe até um pico e depois as duas curvas se sobrepõem.",
   "Na IM há uma fase de absorção antes de igualar a IV; depois de absorvido, o fármaco é eliminado igual."),
 I("L64", "lamina", "64-65", "B3", "T3", "Via endovenosa: absorção imediata, concentração calculável, dose ajustável e interrupção imediata; desvantagens: picos altos rápidos, efeito no tempo braço-língua (~15 s), trombose local e infecção.",
   "Sem fase de absorção, o controle é total, mas o erro de dose também chega inteiro e imediatamente ao sangue."),
 I("L66", "lamina", "66-68", "B3", "T1", "Via arterial: útil em tumor (quimioterapia regional), mas o ganho depende da fração de extração pelo tumor e do fluxo; associada a embolização e usada em trombólise.",
   "Só fármaco muito extraído na primeira passagem pelo tumor fica nele; o resto vai à circulação sistêmica e o ganho desaparece."),
 I("L69", "lamina", "69", "B3", "T5", "Via intracavernosa: eficaz na disfunção erétil grave, exige treinamento e aumenta o risco de priapismo."),
 I("L70", "lamina", "70-71", "B3", "T1", "Via epidural: confiável, aceita fármaco irritante e depósito; a morfina epidural chega ao plasma com curva semelhante independentemente do volume injetado.",
   "Do espaço epidural o fármaco passa ao plasma pelos vasos locais; parte age localmente na medula."),
 I("L72", "lamina", "72", "B3", "T1", "Via intradural (raquianestesia): abaixo de L2, para procedimentos obstétricos, ginecológicos, geniturinários e ortopédicos abaixo da bacia.",
   "A medula termina em L1-L2; punção abaixo dela atinge o líquor sem lesar a medula."),
 I("L73", "lamina", "73-75", "B3", "T1", "Baricidade da solução intradural: hiperbárica (mais densa que o líquor) desce para o lado de baixo; hipobárica sobe; isobárica fica no lugar, o que define o lado e o nível do bloqueio.",
   "A solução se move pela gravidade conforme a densidade relativa ao líquor; com o paciente deitado de lado, ela vai para o lado mais baixo (hiper) ou mais alto (hipo)."),
 I("L76", "lamina", "76", "B3", "T5", "Via intraóssea: usada em emergência pediátrica (acesso venoso difícil)."),
 I("L77", "lamina", "77", "B3", "T1", "Via intraperitoneal: área de 1 a 2 m², apropriada na diálise peritoneal; absorção por difusão, ultrafiltração e reabsorção de líquido.",
   "A grande superfície do peritônio troca com o sangue dos seus vasos, o que serve à diálise e à absorção."),
 I("L78", "lamina", "78-79", "B3", "T1", "Via retal: evita parte da primeira passagem (parte da drenagem retal não vai à porta), útil com náusea/vômito, dificuldade de engolir, sedação e em crianças; absorção irregular, inflamação local, rejeição social.",
   "Só a veia retal superior drena para a porta; as médias e inferiores vão à cava, então parte do fármaco escapa do fígado."),
 I("L80", "lamina", "80", "B3", "T6", "Via nasal: morfina nasal (com quitosana) dá pico rápido e alto, semelhante à infusão IV curta.",
   "A mucosa nasal é muito vascularizada e permeável, e a absorção vai direto à circulação sistêmica."),
]
L += [
 I("L81", "lamina", "81", "B4", "T1", "Via pulmonar: área enorme (alvéolos e vias aéreas, 80-100 m²), altamente vascularizada e permeável até a produtos biológicos; absorção rápida, de primeira ordem.",
   "Área grande, parede fina e muito fluxo fazem a absorção ser rápida, como a troca de gases."),
 I("L82", "lamina", "82-83", "B4", "T4", "Benefícios da via aérea: deposição direta, ação rápida, pouca primeira passagem, dose muito reduzida, permite fármacos pouco solúveis, não invasiva; usada em asma, antibióticos, vacinas e peptídeos (insulina).",
   "O fármaco chega direto ao alvo pulmonar, então basta dose pequena e o efeito sistêmico diminui."),
 I("L84", "lamina", "84-86", "B4", "T6", "Insulina inalada (Exubera, Technosphere): perfil de ação comparado com a insulina subcutânea; o gráfico 'normalizado' do fabricante distorcia a comparação.",
   "Normalizar curvas pelo máximo esconde diferenças de intensidade; leitura crítica de figura de fabricante."),
 I("L87", "lamina", "87-88", "B4", "T1", "Tamanho da partícula decide onde ela deposita: partículas maiores (~10 µm) ficam nas vias aéreas altas; partículas de 1-3 µm alcançam bronquíolos e alvéolos.",
   "Partícula grande tem inércia e se choca nas bifurcações altas; só a pequena segue o fluxo até o alvéolo."),
 I("L89", "lamina", "89-93", "B4", "T4", "Tipos de inalação: nebulizador (gás pressurizado; jato ou ultrassom), inalador dosimetrado (propelente líquido) e inalador de pó seco (partículas < 5 µm).",
   "Cada dispositivo gera aerossol por um mecanismo diferente, e isso define coordenação exigida e perda na garganta."),
 I("L94", "lamina", "94-96", "B4", "T1", "No inalador dosimetrado, o propelente vira gás ao sair e aerossoliza o fármaco; o espaçador retém as partículas grandes na câmara e deixa só as pequenas irem às vias aéreas finas.",
   "Sem espaçador as partículas grandes batem na orofaringe (e são engolidas); com ele, menos deposição oral e mais pulmonar."),
]
L += [
 I("L97", "lamina", "97-98", "B5", "T1", "A barreira da pele é o estrato córneo (15-20 µm): corneócitos mortos numa matriz lipídica ('tijolos e argamassa'); o fármaco atravessa pelos lipídios intercelulares ou através das células.",
   "Só molécula pequena e lipossolúvel cruza essa matriz; por isso a via transdérmica serve a poucos fármacos e precisa de tecnologia."),
 I("L99", "lamina", "99-110", "B5", "T4", "Tecnologias transdérmicas: sonoforese (ultrassom, cavitação), microagulhas (furam o estrato córneo sem atingir nervos, indolores), iontoforese (corrente empurra fármaco ionizado), eletroporação (poros por pulsos de alta voltagem) e adesivos.",
   "Todas abrem ou contornam o estrato córneo por um mecanismo físico diferente."),
 I("L105", "lamina", "105", "B5", "T1", "Na iontoforese, a molécula carregada positivamente é colocada sob o eletrodo positivo, que a repele em direção à pele (eletromigração e eletrosmose).",
   "Cargas iguais se repelem: o eletrodo do mesmo sinal empurra o íon para dentro da pele."),
 I("L102", "lamina", "102-103", "B5", "T1", "Microagulhas atravessam o estrato córneo e entregam o fármaco à epiderme viva sem chegar aos vasos e nervos da derme, por isso são indolores.",
   "O comprimento em micrômetros basta para vencer a barreira, mas não alcança as terminações nervosas."),
]
L += [
 I("L112", "lamina", "112", "B6", "T4", "Classificação dos ensaios: randomizado ou não; aberto, mono, duplo ou triplo-cego; superioridade ou não inferioridade; paralelo ou cruzado; controlado ou não.",
   "Cada eixo combate uma fonte de viés ou responde uma pergunta diferente."),
 I("L112b", "lamina", "112", "B6", "T3", "Cegamento: simples-cego (só o participante não sabe), duplo-cego (participante e investigador), triplo-cego (também quem analisa os dados).",
   "Quem sabe o grupo pode influenciar o resultado (expectativa, avaliação, análise); cegar cada um remove uma fonte de viés."),
 I("L113", "lamina", "113", "B6", "T5", "O livro de Daniel descreve um 'ensaio' comparativo antigo: jovens com dieta de legumes e água × dieta do rei, comparados após dez dias."),
 I("L117", "lamina", "117-118", "B6", "T1", "Ensaio de Lind (1753) com escorbuto: frutas cítricas foram as melhores; mas o xarope fervido que ele propôs falhou porque o calor destruiu a vitamina C.",
   "O resultado do ensaio depende da intervenção realmente testada: o xarope fervido não era a mesma coisa que a fruta."),
 I("L119", "lamina", "119", "B6", "T1", "O ensaio randomizado cego é o padrão-ouro, mas não está acima de crítica: pode ter erro sistemático.",
   "Randomização e cegamento controlam alguns vieses, não todos (desenho, desfecho, análise, publicação)."),
 I("L122", "lamina", "122-123", "B6", "T6", "Curva de Kaplan-Meier: proporção sem evento ao longo do tempo; sujeitos 'censurados' são os que saíram sem ter tido o evento; comparação por log-rank.",
   "Permite usar a informação de quem ficou pouco tempo no estudo sem contar como evento."),
 I("L127", "lamina", "127", "B6", "T1", "Medicina baseada em evidência só vale se a evidência for completa (estudos negativos e não publicados incluídos).",
   "Se só o positivo é publicado, a soma das evidências fica enviesada a favor do tratamento."),
]
L += [
 I("L114", "lamina", "114-116", "B7", "T1", "Testar muitas hipóteses gera associações falsas: com 223 diagnósticos e 12 signos, cada signo teve doenças com p < 0,05 (comparações múltiplas).",
   "Com p < 0,05, 1 em cada 20 testes dá 'significativo' por acaso; testar muitas coisas garante achados espúrios."),
 I("L120", "lamina", "120-121, 124-126", "B7", "T1", "Em ensaios patrocinados de antipsicóticos comparados entre si, o fármaco do patrocinador quase sempre vence (olanzapina vence risperidona, risperidona vence quetiapina, quetiapina vence olanzapina).",
   "Escolha de dose, desfecho e população favorece quem paga; por isso o patrocínio é fonte de viés."),
 I("L128", "lamina", "128-131", "B7", "T1", "Paradoxo de Simpson (cálculos renais): o tratamento A é melhor em cálculos pequenos e em grandes, mas pior no total, porque A foi usado mais nos casos difíceis.",
   "Um fator de confusão (gravidade) desigual entre os grupos inverte o resultado agregado; comparar dentro dos estratos resolve."),
 I("L132", "lamina", "132-134", "B7", "T1", "Meta-análise combina estudos: cinco ensaios com p > 0,20 cada podem dar efeito sumário com p < 0,02.",
   "Somar estudos aumenta o número de pacientes e o poder, revelando efeito pequeno que cada estudo sozinho não detecta."),
 I("L137", "lamina", "137-138", "B7", "T1", "Meta-análise feita juntando os dados brutos de estudos diferentes (circuncisão e HIV) deu efeito oposto ao da análise estratificada por estudo.",
   "Misturar dados de estudos diferentes sem estratificar cria confusão entre estudos (paradoxo de Simpson); a heterogeneidade tem de ser analisada."),
 I("L135", "lamina", "135-136", "B7", "T1", "Estudos de mundo real (efetividade) são comparados com meta-análises de ensaios randomizados (eficácia) para ver se os resultados se mantêm.",
   "O ensaio controlado mostra efeito em condições ideais; o mundo real testa se ele resiste à adesão e à população comum."),
 I("L148", "lamina", "148-149", "B7", "T5", "A indústria gasta bilhões em propaganda de medicamentos e em pagamentos a médicos (conflito de interesse)."),
 I("L174", "lamina", "174", "B7", "T1", "Ioannidis: a maioria dos achados publicados pode ser falsa, mais ainda com estudos pequenos, efeitos pequenos, muitas relações testadas, flexibilidade de desenho e interesse financeiro.",
   "Cada um desses fatores aumenta a chance de um resultado positivo ser falso positivo ou viés."),
]
L += [
 I("L139", "lamina", "139-147", "B8", "T1", "Artroscopia para osteoartrite do joelho não foi melhor que cirurgia placebo (incisões sem procedimento) na dor e na função.",
   "Sem grupo placebo, a melhora após a cirurgia seria atribuída a ela; o controle mostra que vinha do efeito placebo e da história natural."),
 I("L150", "lamina", "150-160", "B8", "T1", "Meniscectomia parcial artroscópica para lesão degenerativa não foi superior à cirurgia placebo em 2 e 5 anos (ensaio FIDELITY).",
   "Repete o princípio: procedimento que alivia sintomas precisa de controle placebo para provar que é ele que alivia."),
 I("L161", "lamina", "161-164", "B8", "T1", "Meta-análise de osteoartrite: placebo alivia dor (efeito moderado), muito mais que nenhum tratamento, e mais quando dado por injeção ou agulha.",
   "O ritual e a via do placebo mudam a expectativa e, com ela, o efeito percebido."),
 I("L165", "lamina", "165-168", "B8", "T1", "Diclofenaco não foi melhor que paracetamol na dor da osteoartrite do joelho em atenção primária, com mais efeitos adversos.",
   "Comparar com um ativo responde se o tratamento novo ou mais forte vale o risco a mais."),
 I("L169", "lamina", "169-173", "B8", "T1", "Placebo aberto (o paciente sabe que é placebo) melhorou dor e incapacidade na lombalgia crônica.",
   "O efeito placebo não depende só de enganar: o ritual do tratamento e a expectativa agem mesmo sem engano."),
]
# livro, apostila, objetivos
L += [
 I("R1", "livro", "Rang cap. 8, administração sublingual e retal", "B3", "T1", "Rang: fármaco absorvido na boca entra na circulação sistêmica sem passar pela porta, escapando da primeira passagem (nitroglicerina, buprenorfina); a via retal serve a diazepam em criança em estado de mal epiléptico.",
   "A drenagem venosa decide se há primeira passagem; sem acesso venoso, a mucosa retal é alternativa rápida."),
 I("R2", "livro", "Rang cap. 8, injeção subcutânea e intramuscular", "B3", "T1", "Rang: a velocidade de absorção SC e IM depende do fluxo sanguíneo local e da difusão no tecido; cai no choque e aumenta com mais fluxo ou hialuronidase.",
   "O fármaco injetado só sai do local se o sangue o levar; menos perfusão, menos absorção."),
 I("R3", "livro", "Rang cap. 8, métodos para retardar a absorção", "B3", "T1", "Rang: absorção pode ser retardada de propósito: epinefrina com anestésico local, insulina com protamina/zinco, penicilina benzatina/procaína, ésteres em óleo, implantes subcutâneos.",
   "Reduzir fluxo local ou solubilidade faz o fármaco sair do depósito devagar, prolongando a ação."),
 I("R4", "livro", "Rang cap. 8, aplicação cutânea e transdérmica", "B5", "T1", "Rang: adesivos transdérmicos liberam o fármaco em taxa estável e evitam o metabolismo pré-sistêmico, mas só servem para fármacos lipossolúveis.",
   "A pele intacta só deixa passar molécula lipossolúvel; o adesivo é reservatório que libera aos poucos."),
 I("R5", "livro", "Rang cap. 8, inalação", "B4", "T1", "Rang: fármacos inalados para efeito pulmonar (corticoides, broncodilatadores) atingem alta concentração local com pouco efeito sistêmico; ipratrópio é amônio quaternário pouco absorvido.",
   "Molécula carregada (quaternária) não atravessa membranas, então fica no pulmão e quase não vai ao sangue."),
 I("R6", "livro", "Rang cap. 8, injeção intratecal", "B3", "T1", "Rang: injeção intratecal no espaço subaracnoide é usada para anestesia regional, opioides, metotrexato e baclofeno, porque põe o fármaco direto no líquor.",
   "A via evita a barreira hematoencefálica e permite dose pequena com efeito no SNC."),
 I("A5a", "resumo", "Apostila guia, p. 11", "B3", "T1", "Apostila: vias parenterais têm maior biodisponibilidade e não sofrem primeira passagem; são usadas para fármaco instável no trato GI (insulina, heparina), paciente inconsciente ou ação rápida.",
   "Sem passar pelo trato e pelo fígado, nada destrói o fármaco antes de chegar ao sangue.", arquivo="F5", paginas=[11]),
 I("A5b", "resumo", "Apostila guia, p. 12", "B3", "T1", "Apostila: na via retal, metade da drenagem não passa pela circulação portal, o que reduz a biotransformação hepática.",
   "Explica por que a via retal evita só parcialmente a primeira passagem.", arquivo="F5", paginas=[12]),
 I("A5c", "resumo", "Apostila guia, p. 19, exercício 6", "B3", "T1", "Exercício da apostila: é incorreto dizer que a IM é apropriada para autoadministração (a SC é que é).",
   "A IM dói e exige técnica; a SC é a via injetável autoadministrável.", arquivo="F5", paginas=[19]),
 I("U9", "resumo", "Objetivos cognitivos, p. 4 e 8", "B3", "T4", "Objetivos de absorção: locais especiais (bucal, pulmonar, retal, transcutânea), adesivo transdérmico, absorção sistêmica de aplicação local (intraocular, intranasal) e a questão de primeira passagem.",
   "São os pontos que a avaliação pode cobrar desta aula.", arquivo="F9", paginas=[4, 8]),
 I("U15", "resumo", "De Nucci cap. 1, p. 3", "B3", "T1", "De Nucci: as formas farmacêuticas adequam o medicamento a uma via específica (oral, inalatória, injetável) ou a um fim (prolongar a ação).",
   "A forma farmacêutica é a ponte entre o fármaco e a via escolhida.", arquivo="F15", paginas=[3]),
 I("U7", "resumo", "Ementa, p. 1", "B6", "T1", "A ementa inclui ensaios biológicos, clínicos e de toxicidade como tema da UC.",
   "Confirma que desenho e leitura de ensaio clínico é conteúdo avaliado.", arquivo="F7", paginas=[1]),
 I("U13", "resumo", "Cronograma, p. 1", "", "", "Aula de 16/11 (TB), Prof. Gilberto.", fora="cronograma: datas, sem conteúdo para card", arquivo="F13", paginas=[1]),
 I("U17", "prova", "Prova UC19 2021, p. 1-16", "", "", "Nenhuma questão de via, desenvolvimento ou ensaio clínico.", fora="outra aula: as questões da prova 2021 são das aulas 01-04 (farmacodinâmica, Vd, CL, meia-vida, genéricos)", arquivo="F17", paginas=list(range(1, 17))),
 I("U6", "prova", "Todas as questões, p. 9, 12, 14, 30, 34, 38, 40, 41", "B3", "T1", "Questões do banco sobre vias e cegamento estão no catálogo da aula (itens Q-*).",
   "Cada questão de prova desta aula tem item e card.", arquivo="F6", paginas=[9, 12, 14, 30, 34, 38, 40, 41]),
]
Q = "F19"
L += [
 I("Q-e2", "prova", "[Exemplo-Gilberto] e2", "B3", "T1", "Exemplo do professor: das vias listadas, a oral é a que tem efeito de primeira passagem.", "O que é absorvido no intestino vai pela porta ao fígado antes da circulação sistêmica.", arquivo=Q),
 I("Q-s2ii", "prova", "[Objetivo-FC] s2ii", "B3", "T1", "Objetivo: relação entre lipossolubilidade, fluxo sanguíneo e local de aplicação na absorção.", "Lipossolubilidade decide se atravessa a membrana; o fluxo do local decide quão rápido o fármaco é levado.", arquivo=Q),
 I("Q-p9q3", "prova", "[Banco] p9q3", "B3", "T1", "Fratura de bacia com bloqueio a partir de T12: solução hipobárica (resposta lembrada por veteranos, p40q3b2).", "Com o paciente deitado sobre o lado são, a solução hipobárica sobe para o lado operado, que fica em cima.", arquivo=Q),
 I("Q-p40q3b2", "prova", "[Banco] p40q3b2", "B3", "T1", "Mesma questão da fratura de bacia: resposta hipobárica.", "A densidade menor que a do líquor faz a solução ir para cima.", arquivo=Q),
 I("Q-p12q5", "prova", "[Banco] p12q5", "B3", "T1", "Vantagem da via sublingual sobre a bucal: mucosa sublingual mais fina, absorção mais rápida.", "Mucosa fina e muito vascularizada deixa o fármaco chegar mais rápido aos capilares.", arquivo=Q),
 I("Q-p14q3", "prova", "[Banco] p14q3", "B3", "T6", "Gráfico de curvas por via (oral, SC, IV, IM): a IV tem absorção imediata (pico no tempo zero); a oral tem pico mais baixo e mais tardio.", "A curva começa no máximo só quando não há fase de absorção.", arquivo=Q),
 I("Q-p30q4", "prova", "[Banco] p30q4", "B3", "T1", "Paciente inconsciente: vias endovenosa, subcutânea e intramuscular (não oral).", "Sem deglutição segura, a via oral é contraindicada; as injetáveis não dependem da colaboração.", arquivo=Q),
 I("Q-p41q4b3", "prova", "[Banco] p41q4b3", "B3", "T1", "Mesma questão do inconsciente: endovenosa, subcutânea e intramuscular.", "Paciente inconsciente não engole com segurança.", arquivo=Q),
 I("Q-p34q1", "prova", "[Banco] p34q1", "B6", "T3", "Cegamento: triplo-cego é quando nem participante, nem médico, nem a equipe de estatística sabem o grupo.", "Cada nível de cegamento remove a influência de mais um participante do estudo.", arquivo=Q),
 I("Q-p38q2", "prova", "[Banco] p38q2", "B3", "T1", "Sobre vias: a sublingual evita o metabolismo de primeira passagem.", "Drenagem direta à cava, sem passar pela porta.", arquivo=Q),
 I("Q-p40q3", "prova", "[Banco] p40q3", "B3", "T1", "Via subcutânea: o fármaco pode ser absorvido por capilares e por linfáticos.", "Moléculas grandes (proteínas) entram pelos linfáticos, as pequenas pelos capilares.", arquivo=Q),
]
sem = {"1": "capa do bloco (contato do professor)", "15": "capa do artigo do lodenafil (exemplo detalhado em L16)", "53": "capa do bloco de vias", "111": "capa do bloco de ensaios clínicos",
       "88": "figura de deposição sem texto (mesma do item L87)", "90": "título 'Nebulizer' (detalhe no L89)",
       "108": "imagem sem texto (eletroporação, mesma do L99)", "110": "figura de adesivo sem texto (L99)",
       "107": "simulação de eletroporação (figura do artigo; princípio no L99)", "100": "texto da sonoforese (princípio no L99)",
       "101": "repete a lista de tecnologias (L99)", "104": "repete a lista de tecnologias (L99)", "106": "repete a lista de tecnologias (L99)", "109": "repete a lista de tecnologias (L99)",
       "95": "figura do MDI (detalhe no L94)", "96": "espaçador (detalhe no L94)", "91": "nebulizador: detalhe do L89", "92": "nebulizador a jato e ultrassônico: L89", "93": "desvantagens do nebulizador: L89",
       "67": "curva de captação tumoral (L66)", "68": "tabela de redução de AUC por via arterial (L66)", "71": "curva da morfina epidural (L70)",
       "74": "figura do bloqueio por baricidade (L73)", "75": "figura do bloqueio motor (L73)", "63": "desvantagens da IM (L61)", "65": "desvantagens da IV (L64)",
       "57": "desvantagens da sublingual (L56)", "59": "vantagens da SC (L58)", "60": "desvantagens da SC (L58)", "55": "desvantagens da oral (L54)", "79": "desvantagens da retal (L78)",
       "83": "tipos de fármaco por via pulmonar (L82)", "85": "insulina inalada (L84)", "86": "insulina inalada Technosphere (L84)",
       "98": "modelo tijolos e argamassa (L97)", "103": "esquema das microagulhas (L102)"}
for n in list(range(3, 53)):
    pass
import re as _re
def _exp(r):
    out=[]
    for a,b in _re.findall(r"(\d+)(?:-(\d+))?", r):
        out += list(range(int(a), int(b or a)+1))
    return out
for it in L:
    if it["fonte"] == "lamina":
        ns = _exp(it["ref"])
        it["paginas"] = ns
        for n in ns[1:]:
            sem.setdefault(str(n), f"conteúdo no item {it['id']} (lâminas {it['ref']})")
        it["ref"] = str(ns[0])
d = {"versao": 2, "revisao_feedback": 1,
 "o_que_a_aula_ensina": "Como um fármaco chega ao paciente e como se prova que ele funciona: as fases do desenvolvimento (não clínico, 0 a IV) e o que cada uma pergunta; as vias de administração além da oral, com o porquê das vantagens e desvantagens de cada uma (sublingual, SC, IM, IV, arterial, epidural, intradural com baricidade, intraóssea, intraperitoneal, retal, nasal, pulmonar com tamanho de partícula e dispositivos, transdérmica com o estrato córneo e as tecnologias); e como ler um ensaio clínico (randomização, cegamento, não inferioridade, intenção de tratar × por protocolo, comparações múltiplas, patrocínio, paradoxo de Simpson, meta-análise e efeito placebo).",
 "onde_se_encaixa": "Terceira aula de farmacocinética do Prof. Gilberto: depois da via oral e dos tipos de medicamento (aula 03), completa as vias; e abre a parte de desenvolvimento e avaliação de medicamentos que a aula 06 (farmacoeconomia, anticorpos) continua.",
 "o_que_lembrar": "O objetivo e o tamanho de cada fase; por que cada via tem as vantagens que tem (drenagem venosa, fluxo local, primeira passagem); baricidade da raquianestesia; partícula de 1-5 µm chega ao alvéolo; estrato córneo como barreira; tipos de cegamento, não inferioridade, ITT × PP; e as armadilhas de leitura (comparações múltiplas, Simpson, meta-análise mal feita, patrocínio, placebo).",
 "clinica_e_tema": False, "motivo_clinica": "",
 "blocos": BLOCOS, "itens": L, "laminas_sem_conteudo": sem, "paginas_sem_conteudo": {},
 "trechos": {"F5": "11-12, 19", "F9": "4, 8", "F6": "9, 12, 14, 30, 34, 38, 40, 41", "F15": "3", "F7": "1", "F13": "1", "F17": "1-16"},
}
(H / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(L), "itens")
