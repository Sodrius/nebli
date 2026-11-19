import json, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
d = json.loads((R / "lista.json").read_text())
d["o_que_a_aula_ensina"] = ("Por que precisamos repor aminoácidos (não há estoque de proteína, parte se oxida, 11 dos 20 são sintetizados), como se mede pelo balanço de nitrogênio, "
  "como a proteína da dieta é digerida e a endógena degradada (proteassomo, catepsinas), e para onde vão o grupo amino e o esqueleto de carbono: transaminação "
  "ao α-cetoglutarato (PLP), glutamato desidrogenase liberando NH4+, glutamina e alanina levando a amônia ao fígado, ciclo da ureia (CPS-I, OTC, argininossuccinato, "
  "arginase), seu custo e a bicicleta de Krebs, regulação por N-acetilglutamato, aminoácidos glicogênicos e cetogênicos, ALT/AST como sinal de lesão e doenças por enzima faltante (fenilcetonúria).")
d["onde_se_encaixa"] = "Usa Krebs e gliconeogênese da UC01 e lipídios (cetogênicos); prepara depuração (ureia, amônia) e glicogênio/jejum; a ureia é o que o rim depura."
d["o_que_lembrar"] = "Transaminação com PLP; glutamato desidrogenase; glutamina (2N) e alanina; ureia com um N do NH4+ e outro do aspartato; CPS-I ativada por NAG; 4 ATP e bicicleta de Krebs; glicogênico × cetogênico."
d["clinica_e_tema"] = False
d["blocos"] = [
 {"id": "B1", "papel": "principio", "titulo": "Por que repor aminoácidos: essenciais, balanço de nitrogênio"},
 {"id": "B2", "papel": "principio", "titulo": "Digestão e degradação de proteínas"},
 {"id": "B3", "papel": "principio", "titulo": "Destino do grupo amino: transaminação, glutamato, glutamina e alanina"},
 {"id": "B4", "papel": "principio", "titulo": "Ciclo da ureia, custo e regulação"},
 {"id": "B5", "papel": "principio", "titulo": "Destino do esqueleto de carbono: glicogênicos e cetogênicos"},
 {"id": "B6", "papel": "exemplo", "ilustra": "B4", "titulo": "Doenças e ALT/AST como exemplos de enzima faltante ou que vaza"},
]
def L(n, b, t, s, p=""): return {"id": f"L{n}", "fonte": "lamina", "ref": str(n), "bloco": b, "saber": s, "tipo": t, "fora": "", "porque": p}
def M(i, f, ref, arq, pg, b, t, s, p="", fora=""): return {"id": i, "fonte": f, "ref": ref, "arquivo": arq, "paginas": pg, "bloco": b, "saber": s, "tipo": t, "fora": fora, "porque": p}
I = [
 L(2, "B1", "T1", "Mesmo com síntese e degradação contínuas de proteína é preciso repor aminoácidos pela dieta", "nem tudo o que é degradado é reaproveitado"),
 L(3, "B1", "T1", "Os aminoácidos nunca são reaproveitados totalmente: parte é oxidada, a gliconeogênese usa os glicogênicos e há perdas", "por isso a dieta repõe a fração perdida"),
 L(4, "B1", "T5", "Cerca de 400 g/dia de proteína são degradados e 300-350 g reciclados; a ingestão recomendada é ~100 g/dia (ex.: 400 g de carne ou 8 ovos)", "50-100 g/dia não se reciclam e saem"),
 L(5, "B1", "T2", "Dois ciclos endógenos do nitrogênio (ingestão/excreção e degradação/síntese proteica) passam pelo pool de aminoácidos livres", "o pool é a ponte entre entrada, saída e reciclagem"),
 L(6, "B1", "T1", "Balanço de nitrogênio = N ingerido − N excretado; a maior parte sai como ureia na urina (~90%)", "a ureia carrega quase todo o nitrogênio excretado"),
 L(7, "B1", "T3", "Balanço zero na dieta adequada; positivo no crescimento, gestação e recuperação; negativo em jejum, doença, dieta pobre ou falta de essencial; excesso de proteína vira gordura", "não há estoque de proteína"),
 L(8, "B1", "T4", "Pool de aminoácidos livres: entra da dieta e da proteína corporal, sai para proteínas, compostos nitrogenados, energia, glicose, gordura e ureia", "esqueleto e nitrogênio seguem caminhos separados"),
 L(9, "B1", "T5", "Conteúdo proteico varia por alimento (carnes e ovos mais que vegetais)", "vegetal exige mais volume para a mesma proteína"),
 L(10, "B1", "T5", "A necessidade de aminoácidos por kg é maior no lactente que no adulto", "crescimento consome mais"),
 L(11, "B1", "T4", "Essenciais: fenilalanina, histidina, isoleucina, leucina, lisina, metionina, treonina, triptofano, valina; os demais o corpo sintetiza", "não temos vias para sintetizar os essenciais"),
 L(12, "B1", "T1", "Humanos sintetizam só 11 dos 20 aminoácidos e não têm reserva de aminoácidos, por isso precisam dos exógenos", "sem estoque nem via de síntese, só a dieta repõe"),
 L(13, "B1", "T1", "Efeito complementar: combinar numa refeição proteínas com falta de essenciais diferentes (arroz e feijão), importante em dietas vegetarianas", "cada proteína supre o que falta na outra"),
 L(14, "B1", "T3", "Kwashiorkor: falta de proteína, edema por albumina baixa; marasmo: falta de calorias e proteína", "sem albumina a pressão oncótica cai"),
 L(15, "B5", "T4", "Mapa: o esqueleto dos aminoácidos entra no metabolismo como piruvato, acetil-CoA ou intermediários do Krebs", "cada esqueleto entra num ponto diferente"),
 L(16, "B5", "T3", "Aminoácidos glicogênicos dão piruvato ou intermediários do Krebs e podem virar glicose; cetogênicos dão acetil-CoA ou acetoacetil-CoA", "acetil-CoA não volta a oxaloacetato"),
 L(17, "B3", "T2", "Oxidação de aminoácidos: o grupo amino sai como amônia → ureia, e o α-cetoácido vira CO2 + H2O, glicose ou corpos cetônicos", "nitrogênio e carbono se separam primeiro"),
 L(19, "B2", "T1", "A degradação de proteínas endógenas é regulada, cada proteína tem meia-vida própria", "controla a quantidade de enzimas"),
 L(20, "B2", "T4", "Endopeptidases (pepsina, tripsina, quimotripsina, elastase) cortam dentro da cadeia; exopeptidases (carboxipeptidases A e B, aminopeptidase) cortam as pontas", "a ação combinada reduz a proteína a aminoácidos"),
 L(21, "B2", "T5", "Proteases hidrolisam a ligação peptídica, consumindo água", "a ligação peptídica é uma amida"),
 L(22, "B2", "T5", "Proteínas são digeridas no estômago e no intestino, com enzimas do estômago, do pâncreas e do intestino", "várias fontes de protease"),
 L(24, "B2", "T1", "Aminoácidos são absorvidos por transporte ativo seletivo por grupo (neutros, ácidos, básicos)", "transportadores acoplados ao Na+"),
 L(25, "B2", "T4", "Quimotripsina corta após aromáticos; carboxipeptidase pela ponta C-terminal; aminopeptidase da borda em escova pela N-terminal; di e tripeptidases no enterócito", "especificidade de cada protease"),
 L(27, "B3", "T4", "Destinos dos aminoácidos absorvidos: síntese de proteínas, de compostos nitrogenados (purinas), de outros aminoácidos (transaminação) e catabolismo (desaminação)", "o mesmo aminoácido pode construir ou ser queimado"),
 L(28, "B3", "T1", "No período absortivo o excesso de aminoácidos vai ao fígado, vira proteína, glicose, glicogênio ou gordura", "insulina favorece síntese e armazenamento"),
 L(29, "B3", "T1", "No jejum as proteínas musculares são mobilizadas e saem como alanina e glutamina para o fígado fazer glicose", "glucagon e cortisol estimulam a proteólise"),
 L(30, "B2", "T5", "Meias-vidas variam de minutos (ornitina descarboxilase) a meses (hemoglobina 120 dias)", "enzimas reguladoras duram pouco"),
 L(31, "B2", "T3", "Proteínas endógenas (3/4 dos aminoácidos) são degradadas por catepsinas lisossomais e pelo sistema ubiquitina-proteassomo; as da dieta (1/4) no tubo digestivo", "duas vias intracelulares"),
 L(32, "B2", "T2", "O proteassomo reconhece a ubiquitina ligada à proteína e a quebra em peptídeos curtos", "a ubiquitina é a etiqueta de destruição"),
 L(34, "B3", "T1", "O grupo amino da maioria dos aminoácidos é coletado como glutamato, passando ao α-cetoglutarato", "concentrar o N num só aminoácido facilita o descarte"),
 L(36, "B3", "T2", "Transaminases: aspartato aminotransferase troca o amino do glutamato com o oxaloacetato, formando aspartato e α-cetoglutarato", "a reação é reversível e só troca o grupo de lugar"),
 L(37, "B3", "T1", "Transaminases atuam no citosol e na mitocôndria com a coenzima piridoxal-fosfato (vitamina B6)", "o PLP carrega o grupo amino temporariamente"),
 L(38, "B3", "T5", "A vitamina B6 está em cereais, nozes, gema e carnes", "deficiência é rara"),
 L(39, "B3", "T2", "O glutamato vira aspartato (transaminação) ou amônia (desaminação no fígado), os dois precursores da ureia", "um nitrogênio da ureia vem de cada um"),
 L(40, "B3", "T1", "A glutaminase libera NH4+ da glutamina no fígado, rim e astrócitos; a glutamato desidrogenase libera NH4+ do glutamato na mitocôndria hepática", "são as duas fontes de amônio livre"),
 L(41, "B3", "T2", "Ciclo glicose-alanina: o músculo transamina piruvato a alanina, o fígado a devolve como glicose", "leva nitrogênio e carbono ao fígado sem amônia livre"),
 L(42, "B3", "T1", "A amônia é tóxica, então vai ao fígado como glutamina (glutamina sintetase, gasta ATP) ou alanina; no rim a glutaminase ajuda o equilíbrio ácido-base", "glutamina e alanina são atóxicas e atravessam membranas"),
 L(44, "B3", "T2", "O grupo amino passa indiretamente ao glutamato ou ao NH4+, conforme o aminoácido", "convergência para o glutamato"),
 L(45, "B3", "T2", "Glutamato desidrogenase: glutamato + NAD(P)+ + H2O → α-cetoglutarato + NH4+ + NAD(P)H", "desaminação oxidativa regenera o aceptor"),
 L(46, "B4", "T2", "Ciclo da ureia: CPS-I faz carbamoil-fosfato (mitocôndria), OTC dá citrulina, argininossuccinato sintetase junta aspartato (citosol), liase libera fumarato e arginina, arginase dá ureia; gasta 4 ATP", "um N vem do NH4+, outro do aspartato"),
 L(47, "B4", "T2", "Bicicleta de Krebs: o fumarato volta a malato e oxaloacetato no ciclo de Krebs, refazendo aspartato", "liga os dois ciclos"),
 L(48, "B4", "T1", "A volta do fumarato a oxaloacetato gera NADH (~3 ATP), que compensa parte dos 4 ATP da ureia", "o custo líquido fica menor"),
 L(49, "B5", "T4", "Pontos de entrada: piruvato (Ala, Gly, Ser, Cys, Thr, Trp), acetil-CoA (Leu, Lys, Phe, Tyr, Trp, Ile, Thr), α-cetoglutarato (Glu, Gln, Arg, Pro, His), succinil-CoA (Ile, Met, Thr, Val), fumarato (Phe, Tyr, Asp), oxaloacetato (Asp, Asn)", "seis produtos levam os 20 esqueletos ao Krebs"),
 L(50, "B6", "T4", "Tabela de doenças hereditárias do catabolismo de aminoácidos (acidemias, fenilcetonúria, alcaptonúria) com a enzima defeituosa", "cada uma é uma enzima faltante"),
 L(51, "B6", "T7", "Fenilcetonúria: autossômica recessiva, falta a fenilalanina hidroxilase, que converte fenilalanina em tirosina", "a via principal da fenilalanina fica bloqueada"),
 L(52, "B6", "T2", "Via da fenilalanina: fenilalanina → tirosina → homogentisato → fumarato e acetoacetato", "fenilalanina é glicogênica e cetogênica"),
 L(53, "B6", "T1", "Consequência metabólica da PKU: fenilalanina e fenilpiruvato acumulam", "a via alternativa produz fenilcetonas"),
 L(54, "B6", "T7", "Deficiência de carbamoil-fosfato sintetase ou de ornitina transcarbamoilase acumula amônia", "o ciclo para no começo e o NH4+ não é fixado"),
 L(55, "B6", "T1", "Na PKU a fenilalanina e o fenilpiruvato cruzam a barreira hematoencefálica e causam retardo mental; a tirosina fica deficiente", "excesso tóxico e falta do produto"),
 L(56, "B6", "T3", "PKU bloqueia fenilalanina hidroxilase (com tetra-hidrobiopterina); alcaptonúria bloqueia homogentisato dioxigenase, mais adiante", "cada bloqueio acumula o substrato anterior"),
 L(57, "B6", "T5", "PKU: fenilalanina sérica alta", "marca laboratorial"),
 L(58, "B6", "T4", "Doenças do ciclo da ureia por enzima (hiperamonemia tipo I e II, citrulinemia, acidúria argininossuccínica, argininemia)", "cada bloqueio acumula o substrato anterior e amônia"),
 L(59, "B6", "T1", "ALT (citosólica, GPT) e AST (mitocondrial, GOT) no sangue indicam lesão do tecido que as contém (fígado, músculo, coração)", "são enzimas intracelulares que vazam quando a célula se rompe"),
 L(60, "B4", "T1", "N-acetilglutamato ativa alostericamente a CPS-I; a arginina ativa a N-acetilglutamato sintase", "muito aminoácido degradado → mais arginina → mais ureia"),
]
M_ = [
 M("M1", "monitoria", "Monitoria A p. 1", "F25", [1], "B1", "T1", "Não há estoque de proteína: o excesso de aminoácidos é desaminado e o esqueleto vira gordura ou energia; proteína extra não vira músculo sem estímulo", "toda proteína tem função; não existe proteína de reserva"),
 M("M2", "monitoria", "Monitoria A p. 1-2", "F25", [1, 2], "B3", "T2", "No jejum, glucagon e TNF ativam ubiquitinação e proteassomo no músculo; os aminoácidos saem como alanina (1 N) e glutamina (2 N)", "transportes atóxicos de nitrogênio ao fígado"),
 M("M3", "monitoria", "Monitoria A p. 2", "F25", [2], "B3", "T2", "Glutamina sintetase junta NH3 ao glutamato gastando ATP; o NH3 vem de outro glutamato pela glutamato desidrogenase", "a glutamina leva dois nitrogênios"),
 M("M4", "monitoria", "Monitoria A p. 2-3", "F25", [2, 3], "B6", "T1", "ALT forma alanina do piruvato com PLP; ALT e AST no sangue indicam lesão hepática ou muscular", "enzimas intracelulares vazam com a lesão"),
 M("M5", "monitoria", "Monitoria A p. 3-4", "F25", [3, 4], "B4", "T2", "Ureia: um N do amônio livre (glutaminase ou glutamato desidrogenase), outro do aspartato; carbamoil-fosfato → citrulina → argininossuccinato → arginina → ureia + ornitina", "a ornitina é reciclada"),
 M("M6", "monitoria", "Monitoria A p. 4", "F25", [4], "B4", "T5", "Saldo: 4 ATP gastos e 2 NADH (glutamato desidrogenase e malato) devolvem ~6 ATP, saldo positivo de 2 ATP por ureia", "a bicicleta de Krebs paga o ciclo"),
 M("M7", "monitoria", "Monitoria A p. 5", "F25", [5], "B6", "T7", "PKU detectada no teste do pezinho; dieta sem fenilalanina permite desenvolvimento normal", "", fora="não dado na aula: diagnóstico e conduta da PKU (bioquímica sem clínica); o mecanismo fica em L51-L55"),
 M("M8", "monitoria", "Monitoria A p. 6", "F25", [6], "B4", "T1", "Arginina estimula a N-acetilglutamato sintase; dieta rica em proteína aumenta a ureia, pobre diminui", "o ciclo acompanha o fluxo de aminoácidos"),
 M("M9", "monitoria", "Monitoria A p. 6-7", "F25", [6, 7], "B1", "T3", "Balanço positivo no crescimento e gestação, negativo no jejum e doença; 50-100 g/dia de proteína não são reciclados", "explica a necessidade diária"),
 M("M10", "monitoria", "Monitoria B p. 1-2", "F26", [1, 2], "B3", "T2", "3-4 g de proteína/kg/dia degradados, 80-90% reciclados; glutamina sintetase gasta 1 ATP; glutamato desidrogenase reduz NAD+ ou NADP+", "o resto do N vira ureia"),
 M("M11", "monitoria", "Monitoria B p. 3-4", "F26", [3, 4], "B4", "T2", "CPS-I (2 ATP) na mitocôndria, OTC, argininossuccinato sintase (ATP → AMP), liase, arginase; saldo +2 ATP por ureia, 1 ATP por aminoácido", "conta do ciclo com a bicicleta"),
 M("M12", "monitoria", "Monitoria B p. 5-8", "F26", [5, 6, 7, 8], "B3", "T1", "Questões: jejum leva alanina e glutamina do músculo ao fígado; glutamina sintetase não usa B6; ureia começa na mitocôndria e termina no citosol do hepatócito; deficiência do ciclo dá hiperamonemia", "gabarito da monitoria"),
 M("M13", "exercicio", "Gabarito exercícios p. 1-2", "F21", [1, 2], "B4", "T1", "Glucagon inibe glicólise (F2,6BP baixa), ativa gliconeogênese; alanina inibe piruvato quinase; glucagon aumenta NAG e o ciclo da ureia; diabético perde proteína muscular", "jejum hormonal acelera proteólise e ureia"),
 M("M14", "exercicio", "Exercícios de Bioquímica II p. 1-3", "F19", [1, 2, 3], "B3", "T1", "Alanina e glutamina são os mais abundantes no sangue e levam o N ao fígado; alanina é glicogênica; ALT/AST indicam lesão; os 2 N da ureia vêm do NH4+ e do aspartato", "respostas da lista"),
 M("M15", "apostila", "Apostila p. 8", "F3", [8], "B1", "T1", "Exercícios de aminoácidos da apostila (ingestão diária, dietas e balanço, glucagon, diabetes, ALT/AST)", "respondidos no gabarito da monitoria"),
 M("M16", "prova", "P3 composta p. 11", "F13", [11], "B4", "T1", "Bicicleta de Krebs compensa o ATP da ureia porque o fumarato vira malato e oxaloacetato gerando NADH; deficiência de CPS-I dá amônia alta e ureia baixa", "o NADH volta como ATP; sem CPS-I o NH4+ não é fixado"),
 M("M17", "prova", "P3 composta p. 12-15", "F13", [12, 13, 14, 15], "B3", "T1", "V/F: alanina e glutamina são os mais abundantes e levam aminas ao fígado; alanina leva amina e carbono (como lactato) do músculo; transaminases são reversíveis; ALT/AST no sangue indicam lesão; os 2 N da ureia vêm do amônio e do aspartato", "gabarito da prova"),
 M("M18", "exercicio", "Liao p. 24-31", "F20", [24, 25, 26, 27, 28, 29, 30, 31], "B3", "T2", "Degradação de aminoácidos no Liao: glutamina sintetase, ALT com PLP, transaminases no sangue como lesão, reversão da transaminação no fígado", "mesma sequência da aula"),
 M("M19", "livro", "Lehninger resumo 18.1 (PDF 734)", "F33", [734], "B3", "T1", "Grupo amino transferido ao α-cetoglutarato (PLP); glutamato desidrogenase libera NH4+ na mitocôndria hepática; glutamina e alanina levam a amônia ao fígado; ciclo glicose-alanina", "resumo do capítulo"),
 M("M20", "livro", "Lehninger resumo 18.2 (PDF 740)", "F33", [740], "B4", "T1", "Ciclo da ureia converte oxaloacetato em fumarato e é regulado pela síntese das enzimas e pela regulação alostérica da CPS-I", "liga ureia e Krebs"),
 M("M21", "livro", "Lehninger resumo 18.3 (PDF 755)", "F33", [755], "B5", "T4", "Esqueletos entram no Krebs por acetil-CoA, α-cetoglutarato, succinil-CoA, fumarato e oxaloacetato; piruvato vem de Ala, Cys, Gly, Ser, Thr, Trp; fenilalanina hidroxilase usa tetra-hidrobiopterina", "seis produtos de entrada"),
]
PQ = {"L7": "sem estoque de proteína, o balanço segue o que o corpo constrói ou perde",
 "L31": "duas maquinarias intracelulares: lisossomo e proteassomo marcado por ubiquitina",
 "L44": "todos os grupos amino convergem para o glutamato antes de virar ureia",
 "L47": "o fumarato do ciclo da ureia volta ao Krebs e refaz o oxaloacetato do aspartato",
 "L48": "o NADH gerado na volta do fumarato vira ATP na cadeia respiratória",
 "M5": "um nitrogênio vem do amônio livre e o outro do aspartato, e a ornitina é reciclada",
 "M9": "sem estoque de proteína, o balanço reflete construir ou perder tecido",
 "M10": "a maior parte é reciclada e o nitrogênio restante sai como ureia",
 "M12": "as respostas da monitoria reforçam transporte, enzimas e compartimentos",
 "M14": "alanina e glutamina carregam o nitrogênio de forma atóxica ao fígado",
 "M17": "cada afirmativa testa transporte de amina, reversibilidade e origem do N da ureia",
 "M18": "a sequência do Liao repete a da aula com transaminases e ureia",
 "M19": "o grupo amino é coletado no glutamato e liberado como amônio no fígado",
 "M20": "o ciclo da ureia e o Krebs dividem oxaloacetato e fumarato",
 "M21": "os vinte esqueletos convergem em seis intermediários do Krebs"}
for x in I + M_:
    if x["id"] in PQ: x["porque"] = PQ[x["id"]]
d["itens"] = I + M_
d["laminas_sem_conteudo"] = {"1": "capa", "18": "título 'degradação de proteínas' com figura repetida da L17", "23": "figura da mucosa, repete L22", "26": "link para capítulo de pancreatite",
  "33": "repete a L17", "35": "repete a L34", "43": "link para figura do ciclo glutamato-GABA-glutamina", "61": "link de artigo", "62": "link de vídeo"}
d["paginas_sem_conteudo"] = {"F20": {}, "F25": {"8": "referências"}}
d["trechos"] = {"F3": "8", "F13": "11-15", "F19": "1-3", "F20": "24-31", "F21": "1-2", "F25": "1-8", "F26": "1-8", "F33": "734,740,755"}
(R / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(len(d["itens"]))
