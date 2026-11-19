import json, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
d = json.loads((R / "lista.json").read_text())
d["o_que_a_aula_ensina"] = ("O que é DNA recombinante e clonagem molecular (inserto + vetor → transformação → clone de células idênticas), para que serve (insulina, hormônio de crescimento, vacinas, forense, diagnóstico), "
  "como a PCR amplifica uma sequência conhecida nas bordas (molde, primers, dNTPs, Taq termoestável sem revisão; desnaturação, anelamento, extensão; 2^n cópias), "
  "como as enzimas de restrição (defesa bacteriana com metilação do próprio DNA; tipo II corta no sítio palindrômico; corte reto ou coesivo; nomenclatura) e a ligase constroem o DNA rec, "
  "como os fragmentos são vistos na eletroforese em agarose com brometo de etídio, que vetores existem (plasmídeo com origem e resistência, fago lambda com sítio cos, cosmídeo, BAC, YAC) e como a bactéria é transformada (CaCl2 e choque térmico, eletroporação, biobalística); "
  "e o sequenciamento de Sanger por ddNTP.")
d["onde_se_encaixa"] = "Usa replicação, polimerases, plasmídeos e fagos (aula de mutação e DNA móvel); prepara diagnóstico molecular, farmacologia de biológicos e genética."
d["o_que_lembrar"] = "Mesma enzima de restrição = mesmas pontas coesivas; ligase sela; vetor tem origem e marcador de resistência; PCR precisa conhecer as bordas e de Taq termoestável; 2^n; ddNTP sem 3'-OH para a síntese; menores migram mais no gel."
d["clinica_e_tema"] = False
d["blocos"] = [
 {"id": "B1", "papel": "principio", "titulo": "DNA recombinante e clonagem molecular: o que é e para que serve"},
 {"id": "B2", "papel": "principio", "titulo": "PCR: componentes, Taq, ciclos e amplificação exponencial"},
 {"id": "B3", "papel": "principio", "titulo": "Enzimas de restrição, eletroforese e construção do DNA rec"},
 {"id": "B4", "papel": "principio", "titulo": "Vetores, transformação e sequenciamento"},
]
def L(n, b, t, s, p=""): return {"id": f"L{n}", "fonte": "lamina", "ref": str(n), "bloco": b, "saber": s, "tipo": t, "fora": "", "porque": p}
def M(i, f, ref, arq, pg, b, t, s, p="", fora=""): return {"id": i, "fonte": f, "ref": ref, "arquivo": arq, "paginas": pg, "bloco": b, "saber": s, "tipo": t, "fora": fora, "porque": p}
I = [
 L(3, "B1", "T1", "Clone vem da colônia bacteriana de células idênticas à inicial; a clonagem molecular isola e propaga moléculas de DNA idênticas", "cada célula transformada se divide e copia o mesmo DNA"),
 L(4, "B1", "T5", "O DNA é fácil de analisar: regiões específicas podem ser isoladas, obtidas em grande quantidade e sequenciadas a milhares de nucleotídeos por hora", "as técnicas usam as próprias enzimas da célula"),
 L(5, "B1", "T4", "Usos do DNA rec: estudar replicação e expressão, culturas microbianas que produzem insulina humana, hormônio de crescimento, vacinas e enzimas industriais", "a bactéria expressa o gene humano que recebeu"),
 L(6, "B1", "T4", "Também serve para sequenciar genes, investigação forense e de paternidade e diagnóstico de doenças genéticas e infecciosas pela análise direta do DNA", "a sequência do DNA identifica pessoas e patógenos"),
 L(7, "B1", "T1", "DNA rec pode gerar organismo quimérico, com material genético de outro organismo", "o gene de uma espécie passa a funcionar em outra"),
 L(8, "B1", "T2", "Clonagem em 2 estágios: o inserto é ligado a um vetor formando o DNA rec, que é introduzido numa célula hospedeira por transformação (célula transformante)", "o vetor leva o inserto para dentro e faz a célula copiá-lo"),
 L(10, "B2", "T1", "A PCR (Kary Mullis, 1983) é um método in vitro rápido e sensível que amplifica seletivamente uma sequência definida de DNA de uma amostra complexa", "só a região entre os primers é copiada"),
 L(11, "B2", "T5", "Kary Mullis recebeu o Nobel de Química de 1993 por inventar a PCR", "a técnica revolucionou a biologia molecular"),
 L(12, "B2", "T4", "A síntese na PCR precisa de molde, iniciador (primer), nucleotídeos e polimerase, que adiciona ao 3'-OH do primer", "a polimerase só alonga uma ponta já pareada"),
 L(14, "B2", "T1", "A eficiência da PCR aumentou com a DNA polimerase termoestável de bactérias de gêiseres: a Taq polimerase de Thermus aquaticus", "a enzima sobrevive à desnaturação a 95 °C de cada ciclo"),
 L(15, "B2", "T3", "A Taq não tem exonuclease 3'→5' de revisão e erra cerca de 1 em 2×10⁴ bases; Pwo e Pfu de arqueias têm revisão e erram muito menos", "sem revisão o nucleotídeo errado fica"),
 L(16, "B2", "T3", "A DNA pol I tem atividade máxima perto de 38 °C e a Taq perto de 72 °C", "cada enzima é adaptada à temperatura do seu organismo"),
 L(17, "B2", "T1", "A PCR exige conhecer as sequências que flanqueiam o alvo, porque os primers pareiam com elas, e a DNA pol copia a região entre eles", "sem sequência conhecida não há primer"),
 L(18, "B2", "T2", "A PCR é replicação in vitro com alternância de temperatura a cada ciclo: desnaturação, anelamento e polimerização", "cada temperatura favorece uma etapa"),
 L(19, "B2", "T4", "A mistura da PCR tem dsDNA molde, um par de primers de fita simples, os 4 dNTPs e uma DNA polimerase", "cada componente cumpre uma função da replicação"),
 L(20, "B2", "T2", "Ciclo: desnaturação 93-95 °C, anelamento 37-65 °C, extensão 72 °C, repetido 25-35 vezes", "a temperatura muda para separar, parear e alongar"),
 L(21, "B2", "T2", "Desnaturação 30 s a 1 min; anelamento depende da Tm do primer; extensão 1 min mais 30 s por 500 pb", "o tempo de extensão segue o tamanho do produto"),
 L(22, "B2", "T2", "Esquema: amostra de DNA, desnaturação a 95 °C, primers e polimerase na região alvo", "a figura mostra o primeiro ciclo sobre o alvo"),
 L(23, "B2", "T2", "Primeiro ciclo: 95 °C desnatura, 60 °C anela os primers, 72 °C polimeriza, gerando 2 cópias do alvo", "cada fita separada serve de molde para uma nova"),
 L(24, "B2", "T1", "O número de cópias dobra a cada ciclo: 2ⁿ", "cada cópia nova vira molde no ciclo seguinte"),
 L(25, "B2", "T5", "Partindo de uma molécula, após 30 ciclos há cerca de 10⁹ moléculas", "2³⁰ é cerca de um bilhão"),
 L(26, "B3", "T4", "Ferramentas da clonagem de genes: enzimas de restrição, vetores e DNA ligases", "cortar o DNA, carregar o inserto e colar as pontas"),
 L(27, "B3", "T1", "Enzimas de restrição foram descobertas porque certos fagos não crescem em algumas linhagens bacterianas: nucleases da bactéria clivam o DNA viral", "a restrição limita quais fagos infectam"),
 L(28, "B3", "T1", "Restrição é defesa bacteriana que degrada DNA estranho; a bactéria protege o próprio DNA metilando bases específicas (modificação)", "a enzima não corta o sítio metilado"),
 L(29, "B3", "T1", "A metilação de bases no sítio impede o reconhecimento e a clivagem, protegendo o DNA do hospedeiro", "o grupo metil altera o sítio que a enzima lê"),
 L(30, "B3", "T1", "Enzimas de restrição são endonucleases bacterianas que reconhecem sequências específicas e cortam as duas fitas (hidrólise da fosfodiéster); há mais de 1000", "cada enzima tem seu próprio sítio"),
 L(31, "B3", "T1", "As do tipo II, as mais usadas no DNA rec, cortam no próprio sítio de reconhecimento, que é palindrômico", "cortar sempre no mesmo lugar dá fragmentos previsíveis"),
 L(32, "B3", "T3", "HaeIII e EcoRV fazem corte reto; EcoRI e HhaI fazem corte desalinhado", "o lugar do corte em cada fita define o tipo de ponta"),
 L(33, "B3", "T1", "O corte desalinhado deixa pontas de fita simples complementares", "as pontas soltas podem parear de novo"),
 L(34, "B3", "T1", "Sequência palindrômica: as duas fitas lidas no sentido 5'→3' são iguais, com eixo de simetria entre os pontos de clivagem", "a enzima dimérica reconhece as duas metades iguais"),
 L(35, "B3", "T1", "Nomenclatura: gênero (1 letra) + espécie (2 letras) + linhagem e ordem de descoberta; EcoRI de E. coli com fator RI, HindIII de Haemophilus influenzae d", "o nome conta de que bactéria a enzima veio"),
 L(36, "B3", "T4", "Exemplos: BamHI (Bacillus amyloliquefaciens), EcoRI (E. coli), HaeIII (Haemophilus aegyptius), HhaI (H. haemolyticus), XhoI (Xanthomonas holcicola)", "cada nome aponta o organismo de origem"),
 L(37, "B3", "T1", "Fragmentos de restrição são separados por eletroforese em agarose: migram pelo tamanho e pela carga, os menores mais longe", "o gel retarda mais as moléculas grandes"),
 L(38, "B3", "T2", "Na eletroforese em gel de agarose o DNA aplicado no poço migra em direção ao polo positivo", "o fosfato dá carga negativa ao DNA"),
 L(39, "B3", "T2", "Preparação do gel, corrida no campo elétrico e coloração revelam as bandas de DNA", "as bandas mostram o tamanho dos fragmentos"),
 L(40, "B3", "T1", "O brometo de etídio se intercala entre as bases do DNA e o torna visível", "fluoresce quando ligado ao DNA"),
 L(41, "B3", "T1", "O gel corado com brometo de etídio é fotografado no transiluminador de luz UV", "a UV excita o corante intercalado"),
 L(42, "B3", "T6", "Gel do plasmídeo pUC19 cortado com EcoRI, HindIII e combinações, comparado com escada de 1 kb: cada enzima gera um padrão de bandas", "o número de bandas revela quantos sítios a enzima tem"),
 L(43, "B3", "T1", "Uma enzima de restrição reconhece uma só sequência, então DNAs de origens diferentes cortados por ela têm as mesmas pontas de fita simples", "a ponta depende só do sítio, não do organismo"),
 L(44, "B3", "T2", "Fragmentos de dois organismos (bactéria e homem) pareiam pelas pontas e, selados pela DNA ligase, ficam ligados permanentemente", "a ligase refaz a fosfodiéster entre eles"),
 L(45, "B4", "T4", "Vetores de clonagem: plasmídeo, bacteriófago, cosmídeo, cromossomo artificial de bactéria (BAC) e de levedura (YAC); a ligase une fragmento e vetor", "vetores diferentes carregam insertos de tamanhos diferentes"),
 L(46, "B3", "T1", "A DNA ligase une fragmentos ao vetor cortado e requer um 3'-OH livre numa fita e um 5'-fosfato na outra", "a ligação fosfodiéster junta esses dois grupos"),
 L(47, "B4", "T4", "Plasmídeo pBR322: origem de replicação (Ori), resistência a ampicilina e a tetraciclina, sítios EcoRI, PstI, SalI", "o inserto num gene de resistência o inativa e marca o clone"),
 L(48, "B4", "T2", "Clonagem em bactérias: inserto ligado ao plasmídeo, introdução na célula e seleção das que cresceram no antibiótico", "só a bactéria com o plasmídeo resiste"),
 L(49, "B4", "T3", "Plasmídeo: DNA dupla fita pequeno com o necessário para replicar e pelo menos um gene de resistência; fago lambda é vetor muito usado", "replicar e ser selecionado são as duas exigências do vetor"),
 L(50, "B4", "T3", "Fago: no estado lítico o DNA fica independente; no lisogênico integra como profago; meio rico favorece o lítico e meio pobre o lisogênico", "o fago escolhe pela condição do hospedeiro"),
 L(51, "B4", "T1", "O fago lambda tem DNA linear dupla fita de ~48.500 pb com pontas de fita simples de ~12 nt complementares (sítio cos) que o circularizam na célula", "as pontas complementares pareiam ao entrar na célula"),
 L(52, "B4", "T1", "E. coli fica competente para transformação em CaCl2 1 mM gelado com choque térmico a 42 °C, que aumenta os poros da membrana", "a membrana fica permeável ao DNA"),
 L(53, "B4", "T5", "O CaCl2 dá eficiência de 10⁵ a 10⁷ transformantes por µg de plasmídeo", "eficiência é contada por micrograma de DNA"),
 L(54, "B4", "T1", "A eletroporação induz poros por descargas elétricas de baixa intensidade e aumenta o rendimento da transformação", "o campo elétrico abre a membrana por instantes"),
 L(55, "B4", "T1", "Na biobalística (DNA shooting), plasmídeos ligados a partículas de ouro são disparados contra as células", "a partícula atravessa a membrana carregando o DNA"),
]
M_ = [
 M("M1", "resumo", "RESUMO UC02 P1 p. 21", "F4", [21], "B3", "T1", "Clonagem: inserto + vetor = DNA rec, transformação, transformante; ferramentas restrição, vetor e ligase; restrição descoberta por fagos que não sobreviviam, DNA próprio protegido por metilação", "a bactéria marca o próprio DNA para não cortá-lo"),
 M("M2", "resumo", "RESUMO UC02 P1 p. 22", "F4", [22], "B3", "T1", "Corte reto dá pontas abruptas e desalinhado dá coesivas; o sítio usado não pode comprometer a origem nem a resistência; a ligase usa ATP (AMP + 2 P); mapa de restrição localiza os sítios no plasmídeo", "o vetor precisa continuar replicando e sendo selecionado"),
 M("M3", "resumo", "RESUMO UC02 P1 p. 23", "F4", [23], "B4", "T1", "Sanger: o ddNTP sem OH em 3' impede a próxima ligação fosfodiéster e interrompe a síntese; o automático usa um fluoróforo por ddNTP, laser e programa", "sem 3'-OH a polimerase não tem onde ligar o próximo nucleotídeo"),
 M("M4", "resumo", "RESUMO UC02 P1 p. 24", "F4", [24], "B2", "T1", "PCR: Taq termoestável sem exonuclease erra mais; primers exigem as sequências adjacentes; 2ⁿ cópias; as primeiras cópias puras do alvo surgem no ciclo 3", "só a partir do terceiro ciclo há fitas com as duas pontas definidas pelos primers"),
 M("M5", "prova", "P1 composta 2022 p. 2", "F5", [2], "B3", "T2", "Questão: esquematizar a produção de insulina recombinante com o gene (2,3 kb) de pontas coesivas para EcoRI: cortar o vetor com EcoRI, ligar, transformar, selecionar e expressar", "a mesma enzima gera pontas complementares no gene e no vetor"),
 M("M6", "exercicio", "estudo dirigido p. 1", "F18", [1], "B1", "T4", "Aplicações: insulina, hormônio de crescimento, vacinas, diagnóstico (PCR detecta patógenos cedo), forense e paternidade, transgênicos, sequenciamento e DNA antigo; enzimas de restrição reconhecem palíndromos de 4 a 8 pb", "o reconhecimento curto e simétrico permite cortes previsíveis"),
 M("M7", "exercicio", "estudo dirigido p. 2", "F18", [2], "B3", "T1", "Inserto e vetor cortados pela mesma enzima ficam com pontas complementares que pareiam e a ligase sela; a Taq é ideal por ser termoestável e continuar ativa após cada desnaturação a 95 °C", "a enzima não precisa ser reposta a cada ciclo"),
 M("M8", "livro", "Liao p. 15", "F21", [15], "B2", "T1", "A PCR é a reação de uma DNA polimerase alongando o 3'-OH a partir de um primer específico da região flanqueadora; usa a Taq, ótima perto de 72 °C e sem edição 3'→5'", "o primer define onde começa a cópia"),
 M("M9", "livro", "Liao p. 16", "F21", [16], "B2", "T2", "Etapas: desnaturação (alta temperatura separa as fitas), anelamento (temperatura cai e os primers pareiam), extensão (temperatura ótima da Taq)", "cada mudança de temperatura liga uma etapa"),
 M("M10", "livro", "Liao p. 17", "F21", [17], "B2", "T1", "A quantidade cresce exponencialmente (2ⁿ); no 4º ciclo metade das cópias já é só o alvo; amplificação seguida de gel identifica se a sequência está na amostra", "só há banda se os primers acharam o alvo"),
 M("M11", "livro", "Liao p. 18", "F21", [18], "B1", "T1", "Identificação forense pelo CODIS usa 13 loci STR (repetições curtas muito polimórficas) amplificados por PCR multiplex e separados em gel", "cada pessoa tem um conjunto próprio de tamanhos de repetição"),
 M("M12", "livro", "Liao p. 19-20", "F21", [19, 20], "B4", "T2", "Sanger manual: primer marcado, quatro tubos com os 4 dNTPs e um ddNTP diferente em cada; os fragmentos param em pontos variados e o gel lado a lado lê a sequência dos mais curtos aos mais longos", "cada tubo revela as posições de uma base"),
 M("M13", "livro", "Liao p. 21", "F21", [21], "B4", "T1", "Sequenciamento automático: um fluoróforo de cor diferente em cada ddNTP, um único tubo, leitura das cores por fotocélulas", "a cor identifica a base em que cada fragmento terminou"),
 M("M14", "livro", "Liao p. 22-23", "F21", [22, 23], "B1", "T2", "DNA rec produz organismos quiméricos; clonagem em dois estágios (inserto ligado ao vetor, vetor introduzido na hospedeira) e precisa de restrição, vetor e ligase", "o vetor é o que replica o inserto na célula"),
 M("M15", "livro", "Liao p. 24", "F21", [24], "B3", "T3", "Corte reto no eixo de simetria dá pontas abruptas, desfavoráveis à ligação; corte desalinhado fora do eixo dá pontas coesivas, propícias ao DNA rec", "pontas que pareiam facilitam a ligase"),
 M("M16", "livro", "Liao p. 25", "F21", [25], "B4", "T3", "Fagos carregam insertos longos e plasmídeos fragmentos pequenos, inseridos sem danificar a origem nem o gene de resistência", "o vetor tem de continuar replicando e selecionável"),
 M("M17", "livro", "Liao p. 26", "F21", [26], "B4", "T3", "Transformação: CaCl2 e choque térmico, eletroporação (mais cara) e biobalística com ouro", "todos abrem poros para o DNA entrar"),
 M("M18", "livro", "Zaha cap. 16, resumo (PDF 367)", "F23", [367], "B4", "T1", "Clonagem usa restrição, ligase e polimerase; vetores (plasmídeos, fagos, cosmídeos, cromossomos artificiais) servem a clonar, selecionar e expressar; bibliotecas genômica e de cDNA; PCR; hibridização e sequenciamento", "cada vetor cabe num tamanho de inserto e num hospedeiro"),
]
d["itens"] = I + M_
d["laminas_sem_conteudo"] = {"1": "capa com sumário da aula (cada tópico vira item próprio)", "2": "repete o sumário da L1", "9": "link de vídeo", "13": "repete a figura da L12 com a ligação formada"}
d["paginas_sem_conteudo"] = {"F21": {"14": "capa da seção"}}
d["trechos"] = {"F4": "21-24", "F5": "2", "F18": "1-2", "F21": "14-26", "F23": "367"}
(R / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(len(d["itens"]))
