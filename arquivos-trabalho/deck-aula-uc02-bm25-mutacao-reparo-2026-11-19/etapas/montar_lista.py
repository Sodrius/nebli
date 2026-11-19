import json, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
d = json.loads((R / "lista.json").read_text())
d["o_que_a_aula_ensina"] = ("O que é mutação (substituição, deleção, inserção; silenciosa, de sentido errado, sem sentido, mudança de fase), por que é rara (fidelidade e revisão das DNA polimerases), "
  "o que a causa (erro de replicação e elementos móveis; agentes induzidos: análogos de base como o 5-bromouracil, desaminação, alquilação da guanina, radiação UV que forma dímeros de timina), "
  "como a célula repara (excisão de nucleotídeos pela UvrABC com DNA polimerase I e ligase; fotoliase que desfaz o dímero com luz; metil-transferase suicida da O6-metilguanina; resposta SOS por RecA e proteólise do LexA; reparo por recombinação), "
  "o xeroderma pigmentoso como exemplo de reparo que falha, e o DNA móvel (plasmídeos replicons com resistência e conjugação pelo fator F; transposons IS e Tn que saltam por transposase; fago lambda lítico × lisogênico integrado em attB).")
d["onde_se_encaixa"] = "Usa replicação e polimerases da UC01; prepara DNA recombinante (plasmídeos e fagos como vetores), genética, oncologia (carcinógenos e reparo) e microbiologia (resistência a antibióticos)."
d["o_que_lembrar"] = "Deleção/inserção mudam a fase de leitura; pol III revisa (exonuclease 3'→5'); UV forma dímero de timina; UvrABC corta 12 nt (8 no 5', 4 no 3'), pol I preenche, ligase sela; fotoliase usa luz; metil-transferase se inativa; RecA cliva LexA e liga o SOS; plasmídeo = replicon; transposase corta e cola; lisogenia por attP × attB."
d["clinica_e_tema"] = False
d["blocos"] = [
 {"id": "B1", "papel": "principio", "titulo": "Mutação: tipos, efeito na proteína, por que é rara e o que a causa"},
 {"id": "B2", "papel": "principio", "titulo": "Lesões por UV e alquilação e os sistemas de reparo"},
 {"id": "B3", "papel": "exemplo", "ilustra": "B2", "titulo": "Câncer de pele e xeroderma pigmentoso: o reparo por excisão que falha"},
 {"id": "B4", "papel": "principio", "titulo": "DNA móvel e recombinação: plasmídeos, conjugação, transposons, fago lambda"},
]
def L(n, b, t, s, p=""): return {"id": f"L{n}", "fonte": "lamina", "ref": str(n), "bloco": b, "saber": s, "tipo": t, "fora": "", "porque": p}
def M(i, f, ref, arq, pg, b, t, s, p="", fora=""): return {"id": i, "fonte": f, "ref": ref, "arquivo": arq, "paginas": pg, "bloco": b, "saber": s, "tipo": t, "fora": fora, "porque": p}
I = [
 L(2, "B1", "T4", "Mutações são trocas na sequência de bases: substituição de uma base, deleção de uma ou mais bases, inserção de bases na nova cópia", "cada tipo muda a mensagem lida pelo ribossomo de um jeito diferente"),
 L(3, "B1", "T1", "Uma substituição pode criar um códon de parada prematuro e gerar proteína truncada", "o ribossomo para de traduzir no códon de parada"),
 L(4, "B1", "T1", "A deleção de uma base desloca a fase de leitura e muda todos os aminoácidos seguintes", "os códons são lidos de três em três a partir do início"),
 L(5, "B1", "T1", "A inserção de bases também desloca a fase de leitura a partir do ponto inserido", "o grupo de três bases seguinte deixa de ser o original"),
 L(6, "B1", "T1", "Mutações espontâneas são raras pela fidelidade da DNA polimerase III na replicação e pela edição da DNA polimerase I", "a polimerase revisa e corrige o nucleotídeo errado antes de seguir"),
 L(7, "B1", "T5", "Em Drosophila e E. coli ocorre cerca de 1 mutação a cada bilhão de bases replicadas", "a revisão das polimerases reduz o erro a esse nível"),
 L(8, "B1", "T1", "Mutações são muito raras (taxa de 1/10⁹) e a maioria é deletéria, eliminada pela seleção natural", "a maior parte das trocas atinge regiões que importam para a função"),
 L(9, "B1", "T7", "Anemia falciforme: uma substituição (GAG→GTG) troca glutamato por valina na globina β", "um só aminoácido trocado altera a solubilidade da hemoglobina"),
 L(10, "B1", "T3", "Espontâneas vêm de erros de replicação e elementos móveis; induzidas vêm de agentes mutagênicos, como a radiação ionizante", "o agente externo eleva a taxa acima do nível basal"),
 L(11, "B1", "T1", "Análogos de base (5-bromouracil, 2-aminopurina, hipoxantina) incorporados por engano induzem mutações; a desaminação oxidativa também", "a base errada pareia com a parceira errada na replicação seguinte"),
 L(12, "B1", "T1", "O 5-bromouracil, análogo da timina, pelo bromo e pelo deslocamento eletrônico pareia com G em vez de A", "na replicação seguinte o par A-T vira G-C"),
 L(13, "B2", "T5", "A radiação ultravioleta é causa importante de mutação no DNA", "as bases absorvem a energia da UV"),
 L(14, "B2", "T5", "Chegam à superfície a UV-B (280-315 nm) e a UV-A (315-400 nm); a UV-C fica na camada de ozônio", "o ozônio absorve os comprimentos de onda mais curtos"),
 L(15, "B2", "T1", "A UV é absorvida diretamente pelas bases nitrogenadas e modifica sua estrutura", "a energia absorvida forma ligações novas entre bases vizinhas"),
 L(16, "B2", "T3", "A UV penetra a pele com profundidade diferente: a UV-B fica na epiderme e a UV-A chega à derme", "comprimento de onda maior penetra mais fundo"),
 L(17, "B2", "T1", "Em excesso a UV forma dímeros de timina, cuja presença induz a expressão de enzimas de reparo", "o dímero distorce a hélice e bloqueia replicação e transcrição"),
 L(18, "B2", "T2", "O complexo dos genes uvrABC é induzido, reconhece o dímero e corta 12 nucleotídeos: 8 do lado 5' e 4 do lado 3'", "o corte dos dois lados retira o trecho com a lesão"),
 L(19, "B2", "T2", "Depois do corte, a DNA polimerase I sintetiza o trecho retirado usando a fita oposta e a DNA ligase une as pontas", "a fita intacta serve de molde para refazer a lesada"),
 L(20, "B2", "T2", "Esquema: excisão de 12 bases pela excinuclease UvrABC, síntese pela DNA polimerase I, união pela ligase", "três enzimas em sequência restauram a fita"),
 L(21, "B2", "T5", "Em humanos a excinuclease retira um fragmento de 29 nucleotídeos, com ajuda da DNA helicase", "o sistema eucariótico corta mais longe da lesão"),
 L(23, "B3", "T7", "Excesso de UV sem mecanismo de reparo leva ao câncer de pele (carcinoma)", "dímeros não reparados viram mutações em genes que controlam a divisão"),
 L(24, "B3", "T7", "O xeroderma pigmentoso, doença rara de pele, mostra que o câncer de pele está ligado ao sistema de reparo de DNA", "sem reparo cada exposição ao sol acumula mutações"),
 L(25, "B3", "T7", "No xeroderma pigmentoso (autossômico recessivo) falta a enzima que corta o DNA perto dos dímeros, e o câncer de pele surge cedo em várias áreas", "a excisão de nucleotídeos não começa sem esse corte"),
 L(26, "B2", "T2", "Dano no DNA dispara a resposta SOS: a proteólise do repressor LexA libera a expressão dos genes SOS de reparo", "sem o repressor ligado, os genes são muito transcritos"),
 L(27, "B2", "T4", "Genes induzidos na resposta SOS: recA, uvrA e uvrB, umuC e umuD, sulA, polB (DNA polimerase II)", "o mesmo sinal liga várias vias de reparo ao mesmo tempo"),
 L(28, "B2", "T1", "A DNA fotoliase desfaz o dímero de ciclobutano usando a energia da luz absorvida e regenera as duas pirimidinas", "reverte a lesão diretamente, sem cortar o DNA"),
 L(29, "B2", "T5", "A fotoliase tem cofatores que absorvem luz (cromóforos), um deles derivado do ácido fólico", "o cromóforo capta a energia que quebra o anel"),
 L(30, "B2", "T1", "A O6-metilguanina é lesão altamente carcinogênica, corrigida por reparo direto", "a guanina metilada pareia com timina"),
 L(31, "B2", "T1", "A metil-guanina metil-transferase transfere o metil para uma cisteína própria e fica inativada", "cada enzima corrige uma só lesão, é gasta no processo"),
 L(33, "B4", "T4", "DNA móvel: fitas que se movem e se incorporam a genomas, como plasmídeos, transposons e partículas virais", "os três trocam genes entre genomas ou posições"),
 L(34, "B4", "T1", "Plasmídeos e outros elementos móveis dão a novas linhagens bacterianas capacidades que as células-mãe não tinham, formando intermediários quiméricos", "o gene novo entra pronto, sem precisar surgir por mutação"),
 L(35, "B4", "T5", "Plasmídeos são DNA circular extracromossômico de 2 a 100 kb", "replicam fora do cromossomo"),
 L(36, "B4", "T1", "Plasmídeos são replicons (origem de replicação própria), podem ser dispensados, carregam resistência a antibióticos, e o plasmídeo F passa por conjugação", "com origem própria se copiam e se espalham independentemente do cromossomo"),
 L(37, "B4", "T2", "Na conjugação o fator F passa da bactéria doadora para a receptora", "a receptora recebe o plasmídeo inteiro e vira doadora"),
 L(38, "B4", "T1", "A conjugação é troca de material genético entre dois organismos bacterianos", "bactérias trocam genes sem reprodução sexuada"),
 L(39, "B4", "T5", "Barbara McClintock mostrou nos anos 1950, no milho, que genes se movem no genoma; foi rejeitada e depois premiada com o Nobel", "a ideia só foi aceita quando a biologia molecular a confirmou"),
 L(40, "B4", "T3", "Transposons (jumping genes) podem ser inserções simples (IS) ou complexos (Tn3, Tn5); só cerca de 1,1-1,4% do genoma codifica proteína", "o Tn carrega genes além dos de transposição"),
 L(41, "B4", "T4", "Tn3 confere resistência à ampicilina, Tn5 à canamicina e Tn2571 a vários antibióticos", "o transposon leva o gene de resistência para outro DNA"),
 L(42, "B4", "T2", "Na inserção o transposon com repetições invertidas nas pontas entra num corte escalonado do sítio alvo; o preenchimento das falhas gera repetições diretas do alvo", "o corte desencontrado deixa trechos simples que são copiados"),
 L(43, "B4", "T1", "A transposase codificada pelo transposon o recorta e insere em novo local, podendo interromper um gene", "inserir no meio de um gene destrói sua sequência"),
 L(44, "B4", "T1", "O vírus só se reproduz quando seu material genético (DNA ou RNA) está dentro da célula hospedeira", "não tem maquinaria própria de síntese"),
 L(45, "B4", "T3", "No ciclo lítico o vírus se multiplica e rompe a célula; no lisogênico se incorpora ao cromossomo como profago", "integrado ele é copiado junto com a bactéria"),
 L(46, "B4", "T1", "O fago lambda se integra ao cromossomo em local específico (attB), perto do gene da galactose, por recombinação sítio-específica", "a integrase reconhece sequências próprias do fago e da bactéria"),
 L(47, "B4", "T2", "A lisogenia se dá pela recombinação entre attP do fago e attB da bactéria", "sequências curtas e específicas bastam para a troca"),
 L(48, "B4", "T2", "O DNA do lambda circulariza e se recombina com attB, ficando como profago entre os genes gal e bio", "a forma circular permite uma única troca integrar o genoma inteiro"),
 L(49, "B4", "T2", "Radiação UV induz o profago a sair e entrar no ciclo lítico, com síntese de proteínas virais e lise", "o dano ao DNA da bactéria sinaliza ao fago que deve escapar"),
]
M_ = [
 M("M1", "resumo", "RESUMO UC02 P1 p. 15", "F4", [15], "B1", "T3", "Mutação espontânea (erro de replicação, elementos móveis, nível basal) × induzida (agente mutagênico, acima do basal); pol I edita e pol III revisa", "as polimerases mantêm a taxa basal baixa"),
 M("M2", "resumo", "RESUMO UC02 P1 p. 16", "F4", [16], "B2", "T1", "A DNA polimerase III revisa a própria síntese pela exonuclease 3'→5', e o reparo de mal pareamentos percorre o DNA novo retirando nucleotídeos errados", "a informação está nas duas fitas, então a errada pode ser refeita pela outra"),
 M("M3", "resumo", "RESUMO UC02 P1 p. 16", "F4", [16], "B2", "T1", "Fotorreativação: a fotoliase liga o dímero e, com luz, quebra o anel ciclobutano; metil-transferase da O6-metilguanina não é reutilizada; RecA liga DNA fita simples e estimula a degradação do LexA, ligando os genes SOS", "cada sistema reconhece um tipo de lesão"),
 M("M4", "resumo", "RESUMO UC02 P1 p. 17", "F4", [17], "B2", "T2", "Excisão: uvrABC reconhece o dímero, corta 12 bases (8 no 5', 4 no 3'), pol I preenche e ligase une; xeroderma por mutação de genes XP de reparo por excisão", "sem o corte o dímero bloqueia replicação e expressão"),
 M("M5", "resumo", "RESUMO UC02 P1 p. 17-18", "F4", [17, 18], "B4", "T1", "Recombinação homóloga troca segmentos de DNA homólogos por quebra e religação; a RecA pareia as fitas e catalisa a troca formando heterodúplex, com hidrólise de ATP", "a RecA usa a fita simples para achar a sequência igual"),
 M("M6", "resumo", "RESUMO UC02 P1 p. 18-19", "F4", [18, 19], "B4", "T1", "Plasmídeos são epissomos ou replicons; conjugativos têm genes tra; bactérias F+ (doadoras) passam o plasmídeo F às F- (receptoras), que viram doadoras", "os genes tra constroem a ponte de transferência"),
 M("M7", "resumo", "RESUMO UC02 P1 p. 19", "F4", [19], "B4", "T2", "Fagos: no ciclo lítico a bactéria transcreve genes iniciais, intermediários e tardios do fago até a lise; no lisogênico o genoma se integra", "cada grupo de genes ativa o seguinte"),
 M("M8", "resumo", "RESUMO UC02 P1 p. 20", "F4", [20], "B4", "T3", "Transposons de DNA saltam por transposase; de RNA (retrotransposons) por transcriptase reversa; IS só com o necessário à transposição, Tn com outros genes; repetições terminais invertidas", "o intermediário define a enzima que faz o salto"),
 M("M9", "prova", "P1 composta 2022 p. 2", "F5", [2], "B2", "T2", "Questão: esquematize a UvrABC retirando dímeros de timina e cite outro mecanismo que os repara (fotoliase)", "o examinador cobra as etapas da excisão e a reversão direta"),
 M("M10", "prova", "q-0355", "F24", [], "B2", "T2", "UvrA reconhece a distorção, UvrBC cortam dos dois lados, UvrD retira o oligonucleotídeo, pol I preenche e ligase sela; a fotoliase reverte o dímero sem incisão", "a excisão remove a lesão e a fotoliase a desfaz no lugar"),
 M("M11", "exercicio", "Exercícios de Biologia Molecular II p. 1", "F19", [1], "B2", "T2", "O dímero não se encaixa na hélice e bloqueia replicação e expressão até ser removido; nos eucariotos saem 29 nucleotídeos com ajuda da helicase", "a distorção da hélice é o sinal que a UvrABC reconhece"),
 M("M12", "exercicio", "Exercícios de Biologia Molecular II p. 2", "F19", [2], "B4", "T1", "Mobiloma: conjunto de elementos móveis; plasmídeos com replicação autônoma carregam resistência; o vírus depende da maquinaria celular", "o vírus não tem ribossomo próprio"),
 M("M13", "exercicio", "Exercícios de Biologia Molecular II p. 3", "F19", [3], "B4", "T1", "No lisogênico o genoma do fago se integra por recombinação sítio-específica como profago, que impede outros fagos pela região de imunidade e depois pode entrar no lítico", "o repressor do profago bloqueia fagos iguais"),
 M("M14", "exercicio", "Simulado UC02 p. 1 (Q1)", "F20", [1], "B1", "T1", "Mutações são a matéria-prima da evolução, base da variabilidade genética", "sem troca de bases não há variação para a seleção"),
 M("M15", "exercicio", "Simulado UC02 p. 2 (Q2-5)", "F20", [2], "B1", "T1", "Taxa baixa pela pol III e edição da pol I; três tipos de troca, anemia falciforme por substituição; 5-bromouracil pareia com G por bromo e deslocamento eletrônico", "o análogo de base engana a polimerase na replicação"),
 M("M16", "exercicio", "Simulado UC02 p. 3 (Q6-9)", "F20", [3], "B2", "T1", "UV forma dímeros de timina e induz enzimas de reparo; fotoliase não é excinuclease, liga o dímero no escuro e usa a luz para desfazê-lo", "a ligação não depende de luz, só a quebra do anel"),
 M("M17", "exercicio", "Simulado UC02 p. 4 (Q10-12)", "F20", [4], "B2", "T4", "Os três grandes mecanismos de reparo são reversão direta, excisão de base ou nucleotídeo e reparo de quebra de dupla fita; mutante polA1 (DNA polimerase I) é mais sensível à UV", "sem a polimerase I a falha deixada pela excisão não é preenchida"),
 M("M18", "exercicio", "Simulado UC02 p. 5 (Q13-17)", "F20", [5], "B2", "T1", "A desaminação transforma C em U, e a uracila-DNA-glicosilase do reparo por excisão de base a remove; o DNA usa T para que esse U seja reconhecível como erro; quebra dupla por união homóloga ou não homóloga; RecA central na recombinação", "uma base que não deveria existir no DNA denuncia a lesão"),
 M("M19", "exercicio", "Simulado UC02 p. 6 (Q18-20)", "F20", [6], "B4", "T1", "V/F: replicons carregam resistência; bactérias trocam genes por conjugação; transposons replicam passivamente com o cromossomo; integração do fago no ciclo lisogênico entre attP e attB; plasmídeos têm replicação autônoma", "o transposon não tem origem de replicação própria"),
 M("M20", "livro", "Liao p. 3", "F21", [3], "B1", "T4", "Substituição silenciosa (mesmo aminoácido), de sentido errado (troca o aminoácido) ou sem sentido (códon de parada)", "o código genético é degenerado"),
 M("M21", "livro", "Liao p. 4", "F21", [4], "B2", "T3", "Chegam UVA e UVB (UVC retida pelo ozônio); UVB só na epiderme, UVA até a derme; mutações raras pela precisão da pol III e exonuclease 3'→5' da pol I", "comprimento de onda decide a profundidade"),
 M("M22", "livro", "Liao p. 5", "F21", [5], "B2", "T1", "Agente alquilante põe metil no oxigênio do carbono 6 da guanina; a O6-metilguanina passa a parear com timina", "a mudança de pareamento vira transição G→A"),
 M("M23", "livro", "Liao p. 6", "F21", [6], "B2", "T1", "A metil-transferase leva o metil para sua cisteína, fica inativa, é degradada e precisa ser sintetizada de novo", "o sítio ativo não é regenerado"),
 M("M24", "livro", "Liao p. 7", "F21", [7], "B2", "T1", "Fotoliases com cofatores cromóforos usam a energia da luz para regenerar as timinas", "a luz fornece a energia para quebrar o anel"),
 M("M25", "livro", "Liao p. 8", "F21", [8], "B2", "T2", "Excisão de nucleotídeos em cinco etapas: reconhecimento (UvrA2B), incisão (UvrBC, 8 nt no 5' e 4 no 3'), excisão (~12 nt; 29 em humanos), síntese pela pol I, ligação", "cada etapa prepara o substrato da etapa seguinte"),
 M("M26", "livro", "Liao p. 9", "F21", [9], "B2", "T1", "Reparo por recombinação pós-replicação: a polimerase salta a lesão, deixa uma lacuna, e a RecA a preenche por recombinação com a cromátide-irmã", "não há molde intacto na própria molécula"),
 M("M27", "livro", "Liao p. 10", "F21", [10], "B2", "T2", "SOS: a polimerase salta o dímero, a RecA se liga à lacuna e ativa a proteólise do LexA, o repressor ligado ao box SOS, e os genes SOS (incluindo uvrABC) são expressos", "o repressor removido libera muitos genes de uma vez"),
 M("M28", "livro", "Liao p. 11", "F21", [11], "B4", "T1", "Plasmídeos trazem adaptações ao ambiente, passam por conjugação e frequentemente carregam resistência a antibióticos", "a resistência se espalha entre bactérias"),
 M("M29", "livro", "Liao p. 12", "F21", [12], "B4", "T1", "Transposons pulam por recortar e colar; as pontas têm repetições terminais invertidas (TIR); estão em quase todos os organismos, mais nos eucariotos", "a transposase reconhece as repetições das pontas"),
 M("M30", "livro", "Liao p. 13", "F21", [13], "B4", "T3", "Ciclo lítico (reproduz e lisa) × lisogênico (integra e fica silente como profago); lambda recombina nos sítios att (attP × attB)", "o profago passa às células-filhas até ser induzido"),
 M("M31", "livro", "Zaha cap. 7, resumo (PDF 170)", "F23", [170], "B2", "T4", "Revisão da polimerase e mal pareamento corrigem erros de replicação; UV por fotorreativação, excisão de nucleotídeos ou recombinação; bases modificadas por excisão de bases; alquiladas por metil-transferase; SOS induz polimerases translesão sujeitas a erro; quebra dupla por recombinação ou união não homóloga", "cada lesão tem uma via de reparo própria"),
 M("M32", "livro", "Zaha cap. 8 (PDF 190)", "F23", [190], "B4", "T1", "A integrase do lambda recombina attP e attB e integra o profago; a excisão pede uma excisionase junto com a integrase", "a mesma recombinase faz a reação de ida e de volta com uma proteína a mais"),
 M("M33", "livro", "Zaha cap. 8, resumo (PDF 191)", "F23", [191], "B4", "T3", "Recombinação homóloga usa RecA (Rad51 em eucariotos) para achar a molécula homóloga; a sítio-específica dispensa homologia extensa e usa recombinases em sequências curtas", "a homologia longa ou a sequência específica decide a via"),
 M("M34", "livro", "Zaha cap. 9, resumo (PDF 210)", "F23", [210], "B4", "T3", "Retrotransposons e alguns elementos de DNA copiam e colam (replicativa); transposons recortam e colam (não replicativa); a transposição causa mutações e gera variabilidade, e o genoma a silencia por metilação, histonas e RNAi", "o mecanismo decide se o elemento se multiplica"),
]
for x in I:
    if x["id"] in ("L8", "L9", "L10", "L14", "L21", "L27", "L42", "L43", "L47", "L48", "L49"):
        x["arquivo"] = "F17"  # texto vindo do OCR do PDF da turma
d["itens"] = I + M_
d["laminas_sem_conteudo"] = {"1": "capa", "22": "propaganda de câmara de bronzeamento que ilustra a exposição à UV da L23", "32": "título do bloco de DNA móvel"}
d["paginas_sem_conteudo"] = {"F20": {str(p): "gabarito das questões já em M14-M19" for p in (7, 8, 9, 10, 11, 12)}, "F21": {"2": "capa da seção"}, "F17": {str(n): f"mesma lâmina {n} do slide pessoal, coberta pelo item L{n} ou pelo motivo de laminas_sem_conteudo" for n in range(1, 50)}}
d["trechos"] = {"F4": "15-20", "F5": "2", "F19": "1-3", "F20": "1-12", "F21": "2-13", "F23": "170,190,191,210"}
(R / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(len(d["itens"]))
