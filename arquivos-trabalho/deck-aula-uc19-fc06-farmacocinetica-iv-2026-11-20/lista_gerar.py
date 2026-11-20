# Lista (versão 2) da UC19 06 Farmacocinética IV — farmacoeconomia, anticorpos monoclonais, tirosina quinase (lida inteira em 20/11/2026).
import json, pathlib, re as _re
H = pathlib.Path(__file__).parent
BLOCOS = [
 {"id": "B1", "titulo": "Farmacoeconomia: custo-benefício, custo por cura, impacto orçamentário e QALY", "laminas": "2-23", "papel": "principio"},
 {"id": "B2", "titulo": "Nomenclatura INN: o que é e como se monta o nome (prefixo, infixo, sufixo)", "laminas": "25-31", "papel": "principio"},
 {"id": "B3", "titulo": "Anticorpo monoclonal: estrutura, origem (murino, quimérico, humanizado, humano) e formatos", "laminas": "32-39", "papel": "principio"},
 {"id": "B4", "titulo": "Infixos de alvo e exemplos de anticorpos por alvo", "laminas": "40-45, 50-52", "papel": "exemplo", "ilustra": "B2"},
 {"id": "B5", "titulo": "Biespecíficos, triespecíficos e os sufixos novos de 2023 (-tug, -bart, -ment, -mig)", "laminas": "46-49, 53-66", "papel": "principio"},
 {"id": "B6", "titulo": "Bloqueio de checkpoint: CTLA-4 no priming, PD-1/PD-L1 na fase efetora", "laminas": "67-69", "papel": "principio"},
 {"id": "B7", "titulo": "Fatores de crescimento e receptores tirosina quinase: estrutura, ativação e ativação oncogênica", "laminas": "72-86, 90-91", "papel": "principio"},
 {"id": "B8", "titulo": "Inibidores de tirosina quinase: tipos, BCR-ABL, imatinibe e gerações", "laminas": "87-89, 92-98", "papel": "principio"},
]
def I(id, fonte, ref, bloco, tipo, saber, porque="", fora="", arquivo=None, paginas=None):
    d = {"id": id, "fonte": fonte, "ref": ref, "bloco": bloco, "saber": saber, "tipo": tipo, "fora": fora, "porque": porque}
    if arquivo: d["arquivo"] = arquivo
    if paginas: d["paginas"] = paginas
    return d
L = []
# B1 Farmacoeconomia
L += [
 I("L2", "lamina", "2-7", "B1", "T5", "Hepatite A no Paraná (Zahdi): estudo epidemiológico 2000-2003 que comparou o custo da doença com o da vacinação; incidência de 37,5/100.000/ano, 82% dos doentes com 15 anos ou menos, 20 óbitos (hepatite fulminante a principal causa).",
   "O peso da doença em crianças é o que justifica pensar em vacinar cedo; o estudo é o exemplo de análise custo-benefício da aula."),
 I("L8", "lamina", "8-9", "B1", "T1", "O custo da doença foi estimado por um modelo hipotético: uma coorte do nascimento aos 50 anos e a probabilidade de infecção sintomática por idade (soroprevalência de São Paulo).",
   "Sem dados de toda a vida da coorte, o modelo projeta quantos adoeceriam e quanto custariam; é assim que se compara prevenir com tratar."),
 I("L10", "lamina", "10-12", "B1", "T1", "Estratégia 1 (não vacinar): 98.339 casos; o maior custo são os exames laboratoriais de rotina (US$ 4,69 milhões), acima de transplantes (US$ 1,35 milhão), consultas e IgM; total US$ 8,08 milhões.",
   "Custo unitário baixo multiplicado por muitos casos e repetições pesa mais que procedimento caro e raro; é por isso que o volume decide a conta."),
 I("L13", "lamina", "13", "B1", "T5", "Estratégia 2 (vacinar): coorte de 177.635 nascidos, duas doses de US$ 10, mais consultas por evento adverso (3%); total US$ 3,57 milhões."),
 I("L14", "lamina", "14", "B1", "T1", "Resultado: cada US$ 1,00 investido na vacina economiza US$ 2,26 com a doença; custos de profilaxia pós-exposição, imunossupressores pós-transplante, problemas sociais e óbitos não entraram no cálculo.",
   "Razão benefício/custo > 1 favorece a prevenção; como os custos omitidos só aumentariam o benefício, a estimativa é conservadora."),
 I("L15", "lamina", "15-19", "B1", "T2", "Hepatite C (Vernaz): cinco etapas de tratamento em 25 anos (interferon-α → + ribavirina → peginterferon + ribavirina → primeiros DAAs → novos DAAs); a taxa de resposta virológica sustentada (SVR, cura) subiu de ~12% para ~96%, e o custo por tratamento subiu junto.",
   "Mostra que o preço acompanhou o ganho de cura: o critério para julgar o preço é o custo por paciente curado, não o custo por tratamento."),
 I("L20", "lamina", "20-21", "B1", "T6", "Gráficos: o custo por tratamento sobe com a SVR (Fig. 2), mas o custo por SVR fica quase estável ao longo das cinco etapas (Fig. 3).",
   "Custo por SVR = custo do tratamento ÷ proporção curada; se o preço sobe na mesma proporção da cura, a razão não muda."),
 I("L22", "lamina", "22", "B1", "T1", "Conclusão: precificação baseada em valor (value-based pricing) — o preço por cura foi ancorado no que se pagava por uma SVR 25 anos antes; por isso o impacto orçamentário de tratar todos os infectados ficou insustentável até para Suíça e EUA.",
   "Quando o fármaco cura quase todos e a doença é prevalente, o mesmo preço por cura multiplicado por muitos pacientes estoura o orçamento."),
 I("L23", "lamina", "23", "B1", "T1", "QALY: anos de vida ajustados por qualidade = soma do tempo em cada estado de saúde × valor daquele estado, numa escala de 0 (morte) a 1 (saúde plena).",
   "Ponderar o tempo pela qualidade permite comparar intervenções que prolongam a vida com as que só melhoram a vida, na mesma unidade."),
]
# B2 INN
L += [
 I("L25", "lamina", "25", "B2", "T5", "INN (International Nonproprietary Names): nome genérico global dado pela OMS (programa de 1953), depois que a substância foi administrada em humanos."),
 I("L26", "lamina", "26", "B2", "T1", "O nome INN = prefixo fantasia + sufixo (stem) que indica a relação farmacológica; o objetivo é agrupar substâncias de ação semelhante e evitar uso simultâneo de fármacos similares (mais efeito adverso ou terapia ineficaz).",
   "Quem lê o sufixo reconhece a classe e evita somar dois fármacos da mesma classe sem perceber."),
 I("L27", "lamina", "27", "B2", "T1", "Produtos biológicos (imunoglobulinas) a princípio ficavam sem INN por microheterogeneidade; hoje recebem INN quando bem caracterizados, mesmo com algum grau de microheterogeneidade.",
   "O INN pressupõe estrutura definida; proteínas produzidas em células variam um pouco de lote a lote."),
 I("L28", "lamina", "28-29", "B2", "T4", "Sufixos de proteínas: -mab para anticorpo monoclonal (infliximab, adalimumab), -cept para receptor de fusão (aflibercept), -tide para peptídeo (linaclotide).",
   "O sufixo diz a classe estrutural da molécula, e daí o tipo de alvo e de farmacocinética."),
 I("L30", "lamina", "30-31", "B2", "T2", "Exemplos de leitura do nome por partes: filgrastim = fil (prefixo) + gra (granulócito) + stim (fator estimulador de colônia); romiplostim = ro + mi (mimético) + plo (receptor de trombopoetina) + stim.",
   "Cada sílaba tem função: o prefixo é livre, o infixo diz o alvo e o sufixo a classe."),
]
# B3 Estrutura e origem
L += [
 I("L32", "lamina", "32", "B3", "T4", "Formatos terapêuticos de anticorpo: nu (naked), imunoconjugado (radionuclídeo, fármaco = ADC, pró-fármaco/ADEPT) e alvo em várias etapas (imunolipossomo).",
   "Conjugar ao anticorpo leva o fármaco ou o radionuclídeo só às células com o antígeno, poupando as outras."),
 I("L33", "lamina", "33-35", "B3", "T4", "Infixo de origem (sistema tradicional): -mo- murino (muromonab), -xi- quimérico (infliximab), -zu- humanizado (trastuzumab), -u- humano (adalimumab); figura das cadeias pesada e leve, regiões variável e constante.",
   "Quanto mais sequência de camundongo, mais o paciente forma anticorpos contra o fármaco; o infixo diz quanto da molécula é humana."),
 I("L36", "lamina", "36-37", "B3", "T5", "Tabelas de identidade humana das cadeias VH/VL: humanizados e humanos aprovados têm ~85-100% de identidade; na regra nova vários humanizados viram 'misturados'."),
 I("L38", "lamina", "38-39", "B3", "T5", "Ado-trastuzumab emtansina é o trastuzumab conjugado a fármaco (ADC); trastuzumab tem biossimilares aprovados (não intercambiáveis), de uso intravenoso."),
]
# B4 Infixos de alvo
L += [
 I("L40", "lamina", "40", "B4", "T4", "Infixos de alvo: -ci- sistema circulatório (bevacizumab), -li(m)- imune (golimumab), -tu- tumor (rituximab), -vi- viral (palivizumab), -os- osso (denosumab), -bac- bactéria (raxibacumab), -ki- interleucina (ustekinumab).",
   "O infixo de alvo diz contra o que o anticorpo é dirigido, e daí a indicação, sem decorar cada fármaco."),
 I("L41", "lamina", "41-42", "B4", "T1", "Antivirais: palivizumab tem como alvo a proteína de fusão (F) do vírus sincicial respiratório, prevenindo doença grave em bebês de alto risco; ansuvimab liga a glicoproteína do Ebola.",
   "Bloquear a proteína de fusão impede o vírus de entrar na célula."),
 I("L43", "lamina", "43-44", "B4", "T1", "Antibacterianos: raxibacumab (IgG1 humano) trata e previne o antraz inalatório; bezlotoxumab (humano) neutraliza a toxina B do C. difficile, prevenindo a recorrência.",
   "Neutralizar a toxina impede que ela se fixe ao epitélio do cólon, evitando a lesão e a inflamação que trazem a recorrência."),
 I("L45", "lamina", "45", "B4", "T1", "Denosumab: IgG2 humano contra o RANKL, inibe a reabsorção óssea.",
   "RANKL ativa o osteoclasto; sem RANKL livre, o osteoclasto não se forma nem reabsorve osso."),
 I("L50", "lamina", "50", "B4", "T3", "Anti-TNF-α: infliximab (quimérico), adalimumab (humano) e etanercept (proteína de fusão receptor de TNF + Fc de IgG, não é anticorpo: sufixo -cept).",
   "Mesmo alvo, três origens: o nome distingue anticorpo quimérico, humano e receptor solúvel de fusão."),
 I("L51", "lamina", "51-52", "B4", "T5", "Outros: rituximab (quimérico anti-CD20 do linfócito B), tocilizumab (humanizado anti-IL-6), mepolizumab (humanizado anti-IL-5, eosinófilo), omalizumab (humanizado anti-IgE), abatacept (fusão que inibe linfócito T)."),
]
# B5 Biespecíficos e sufixos novos
L += [
 I("L46", "lamina", "46-49", "B5", "T1", "Anticorpos biespecíficos ligam dois antígenos diferentes ou dois epítopos do mesmo antígeno; triespecíficos, três; um uso é ligar a célula T (CD3) à célula tumoral para matá-la.",
   "Aproximar fisicamente a célula T do tumor faz a célula T matar uma célula que ela não reconheceria sozinha."),
 I("L47", "lamina", "47", "B5", "T1", "Faricimab: biespecífico anti-VEGF-A e anti-Ang-2, com Fc modificado para reduzir a exposição sistêmica e a inflamação.",
   "Bloquear dois fatores de permeabilidade vascular reduz o vazamento na retina; o Fc modificado diminui o que passa para o sangue."),
 I("L55", "lamina", "53-56", "B5", "T4", "Regra de 2023 da OMS: o sufixo -mab é substituído por quatro, conforme a estrutura: -tug, -bart, -ment, -mig; prefixo de duas sílabas escolhido pela empresa; desde 2017 o infixo -tu- (tumor) virou -ta-.",
   "O sufixo novo diz o formato da molécula (inteira sem mudança, modificada, fragmento ou multiespecífica), que define função e farmacocinética."),
 I("L57", "lamina", "57-58", "B5", "T1", "-tug: alvo único, anticorpo de extensão completa de qualquer classe, sem alterações significativas na estrutura (a maioria dos monoclonais tradicionais; ex. raxibacumab).",
   "Sem engenharia, o anticorpo conserva a estrutura natural, o que o grupo -tug reúne."),
 I("L59", "lamina", "59-60", "B5", "T1", "-bart: alvo único, monoespecífico, com engenharia de aminoácidos para melhorar função, estabilidade ou farmacocinética (ex. asedebart, anti-ACTH).",
   "A troca de aminoácidos muda o comportamento da molécula, e o nome sinaliza essa modificação."),
 I("L61", "lamina", "61-62", "B5", "T1", "-ment: fragmentos que mantêm o sítio de ligação ao antígeno, podendo não ter Fc (Fab, scFv, VHH); ex. idarucizumab, Fab humanizado que reverte a dabigatrana.",
   "Sem Fc, o fragmento liga o alvo sem ativar complemento nem células, e é eliminado mais depressa."),
 I("L63", "lamina", "63-66", "B5", "T1", "-mig: anticorpos (inteiros ou fragmentos) desenhados para dois ou mais alvos ao mesmo tempo (biespecíficos/multiespecíficos); ex. faricimab e alveltamig (dois epítopos de DLL3 + CD3).",
   "Domínios variáveis diferentes dão sítios distintos; ligar dois epítopos do tumor dá ligação forte mesmo com pouco antígeno, e o braço anti-CD3 recruta a célula T."),
]
# B6 Checkpoint
L += [
 I("L67", "lamina", "67-69", "B6", "T3", "CTLA-4 sobe na célula T ativada no linfonodo (fase de priming, 2-3 dias) e compete com o CD28 pelo B7 da célula apresentadora; PD-1 da célula T liga PD-L1 (do tumor) na fase efetora, dentro do tumor; anticorpos bloqueadores retiram o freio e restauram a função efetora.",
   "São dois freios em momentos e lugares diferentes: bloquear CTLA-4 deixa o CD28 coestimular na iniciação; bloquear PD-1/PD-L1 reativa a célula T que já chegou ao tumor."),
]
# B7 RTK
L += [
 I("L72", "lamina", "72-74", "B7", "T5", "Fatores de crescimento: Rita Levi-Montalcini identificou o NGF (fator de crescimento neural); Stanley Cohen isolou o EGF (proliferação epitelial, abertura precoce de pálpebra e erupção dentária em camundongo); Nobel em 1986."),
 I("L73", "lamina", "73", "B7", "T1", "O receptor de EGF (170 kDa) se fosforila em tirosina ao ligar o EGF; o mesmo vale para o receptor de insulina e o de PDGF: sinalização por fosforilação de tirosina.",
   "A ligação do fator ativa a própria quinase do receptor, que marca tirosinas com fosfato; isso é o sinal que a célula lê."),
 I("L75", "lamina", "75", "B7", "T1", "Família do EGFR: EGFR, HER2 (neu/ERBB2), HER3 e HER4; superexpressão do EGFR em tumores epiteliais liga a via ao câncer.",
   "Receptor demais na membrana dá sinal de proliferação demais, mesmo com pouco ligante."),
 I("L76", "lamina", "76-77", "B7", "T2", "Estrutura do RTK: domínio extracelular N-terminal glicosilado (liga o ligante), hélice transmembrana única, domínio citoplasmático com a tirosina quinase (lobos N e C, fenda do ATP, alça de ativação); ligante → dimerização → ativação da quinase → autofosforilação de tirosinas → recrutamento de proteínas de sinalização.",
   "As tirosinas fosforiladas viram plataforma de encaixe para as proteínas que levam o sinal adiante."),
 I("L78", "lamina", "78", "B7", "T1", "O genoma humano tem 90 genes de tirosina quinase: 58 receptoras e 32 não receptoras; a quinase transfere o fosfato γ do ATP para a hidroxila da tirosina.",
   "É o fosfato terminal do ATP que vai para a tirosina, por isso inibir o sítio do ATP desliga a quinase."),
 I("L79", "lamina", "79-81", "B7", "T1", "Todo RTK é ativado por dimerização, mas por estratégias diferentes: ligante bivalente que liga dois receptores (GH, EPO, 1:2), ligante homodímero (VEGF, PDGF), ou molécula acessória (FGF precisa de heparan sulfato).",
   "A dimerização aproxima as duas quinases, que se fosforilam uma à outra; cada ligante tem seu jeito de juntar dois receptores."),
 I("L82", "lamina", "82-83", "B7", "T5", "RTKs controlam ciclo celular, migração, metabolismo, proliferação e diferenciação; são nomeados pelo ligante natural."),
 I("L84", "lamina", "84", "B7", "T3", "A maioria dos RTKs é monômero que dimeriza ao ligar o agonista; a família do receptor de insulina já é dímero ligado por pontes dissulfeto (heterotetrâmero α2β2), e a insulina causa rearranjo que aumenta a autofosforilação.",
   "Nos dois casos a forma ativa é dimérica; muda só se o dímero se forma com o ligante ou já existe antes."),
 I("L85", "lamina", "85-86", "B7", "T4", "Ativação oncogênica (constitutiva, 'ON') dos RTKs: mutação de ganho de função, amplificação/superexpressão, rearranjo cromossômico (fusão), duplicação do domínio quinase e ativação autócrina; tirosina fosfatases desligam o sinal.",
   "Em todos, a quinase fica ligada sem depender do ligante normal, e a célula prolifera sem controle."),
 I("L90", "lamina", "90-91", "B7", "T5", "Tabelas: RTKs (EGFR, PDGFR, FGFR...) e tirosina quinases não receptoras (família ABL na LMC) associadas a cânceres."),
]
# B8 Inibidores
L += [
 I("L87", "lamina", "87", "B8", "T3", "Inibidores de quinase são pequenas moléculas sintéticas (small molecules), em contraposição aos biológicos de alto peso molecular (anticorpos); o maior sucesso foi o mesilato de imatinib contra BCR-ABL.",
   "Molécula pequena entra na célula e alcança a quinase citoplasmática; o anticorpo grande age fora, no receptor ou no ligante."),
 I("L88", "lamina", "88-89", "B8", "T4", "Tipos de inibidor de tirosina quinase: tipo I reconhece a conformação ativa e liga onde liga o ATP; tipo II reconhece a conformação inativa e liga sítio adjacente ao do ATP (região hidrofóbica); covalentes ligam cisteínas específicas da quinase.",
   "Prender a enzima na forma inativa (tipo II) ou ocupar o sítio do ATP (tipo I) impede a transferência do fosfato."),
 I("L92", "lamina", "92-93", "B8", "T1", "Cromossomo Filadélfia: t(9;22) funde BCR (cromossomo 22) com ABL (cromossomo 9), gerando tirosina quinase desregulada (p190, p210); presente em 95% das LMC e 15-30% das LLA; competição do TKI com o ATP impede a fosforilação do substrato.",
   "A fusão deixa a ABL sempre ativa: mais proliferação e menos apoptose das células-tronco mieloides."),
 I("L94", "lamina", "94", "B8", "T1", "Imatinib: BCR-ABL é o alvo ideal porque só existe nas células leucêmicas, em nível alto, e sua atividade é essencial para a leucemia; por isso mata as células BCR-ABL+ com toxicidade mínima para as normais (LMC Ph+ e LLA BCR-ABL+); liga a conformação inativa (tipo II).",
   "Seletividade vem de o alvo existir só no tumor e de o tumor depender dele."),
 I("L95", "lamina", "95", "B8", "T1", "Dasatinib: segunda geração, desenhado para a resistência ao imatinib; cerca de 325 vezes mais potente; respostas mais completas e duradouras; usado na LMC recém-diagnosticada ou resistente ao imatinib.",
   "Mutações no domínio quinase impedem o imatinib de ligar; o de segunda geração ainda liga a maioria delas."),
 I("L96", "lamina", "96-97", "B8", "T1", "Nilotinib: liga a conformação inativa e mantém atividade nas 32 mutações mais comuns de resistência ao imatinib; mas a mutação T315I resiste ao imatinib e aos de segunda geração (nilotinib, dasatinib, bosutinib); figura: resposta citogenética completa maior com dasatinib e nilotinib que com imatinib.",
   "T315I troca o aminoácido 'porteiro' do bolso do ATP e bloqueia o encaixe de todos esses inibidores."),
 I("L98", "lamina", "98", "B8", "T1", "Ponatinib: terceira geração, supera a resistência da T315I (~16% dos resistentes ao imatinib); só para adultos com LMC ou LLA Ph+ que tenham a T315I.",
   "Foi desenhado para encaixar mesmo com o porteiro mutado; por ser reservado à T315I, não é primeira linha."),
]
# Livro (Rang)
L += [
 I("R1", "livro", "Rang cap. 59, anticorpos monoclonais", "B3", "T1", "Rang: monoclonais de primeira geração eram murinos e provocavam resposta imune em 50-75% dos receptores, tinham meia-vida curta e não ativavam o complemento humano; o quimérico (Fab murino + Fc humano) estende a meia-vida em ~5 vezes; o humanizado mantém do rato só as regiões hipervariáveis.",
   "Cada passo de humanização reduz a imunogenicidade e, com o Fc humano, melhora a meia-vida e a ativação das defesas."),
 I("R2", "livro", "Rang cap. 59, hibridoma", "B3", "T1", "Rang: Milstein e Köhler (1975) criaram o hibridoma — fusão de um clone de linfócito B com célula tumoral imortal — que produz um único anticorpo definido em grande quantidade.",
   "A célula tumoral dá imortalidade e o linfócito dá a especificidade, por isso o produto é monoclonal e constante."),
 I("R3", "livro", "Rang cap. 55, Fig. 55.8", "B8", "T3", "Rang: anticorpos bloqueiam o receptor (trastuzumab no HER2, cetuximab no EGFR) ou neutralizam o ligante (bevacizumab no VEGF); inibidores de quinase bloqueiam a sinalização por dentro (imatinib na Bcr-Abl, erlotinib no EGFR).",
   "Anticorpo age fora da célula; pequena molécula alcança a quinase no citoplasma."),
 I("R4", "livro", "Rang cap. 55, imatinibe", "B8", "T5", "Rang: imatinib é oral, meia-vida ~18 h, metabolizado no fígado; também inibe o receptor de PDGF; efeitos adversos gastrintestinais, fadiga, cefaleia, exantema; resistência por mutação no gene da quinase."),
]
L += [
 I("B11", "prova", "Banco UC19 p. 11 q3", "B3", "T1", "Banco: anticorpo monoclonal é molécula grande e polar, por isso fica no plasma e no líquido extracelular e tem volume de distribuição aparente baixo (o maior é o da molécula lipofílica).",
   "Molécula grande não atravessa membranas nem sai bem dos capilares, então quase toda a dose fica no compartimento vascular.", arquivo="F6", paginas=[11]),
]
# Questões da aula
Q = "F19"
L += [
 I("Q-o1", "prova", "[Orientadoras-FC4] q1", "B1", "T5", "Orientadora 1: hepatite A no Paraná — 82,4% dos casos entre 0 e 15 anos, duas doses de US$ 10, US$ 2,26 economizados por US$ 1,00; custos omitidos não entraram.", "Mais casos em crianças e US$ 2,26 poupados por US$ 1 mostram por que vacinar cedo compensa.", arquivo="F3", paginas=[1]),
 I("Q-o2", "prova", "[Orientadoras-FC4] q2", "B1", "T1", "Orientadora 2: na estratégia 'não vacinar', exames laboratoriais de rotina foram o maior custo, acima dos transplantes.", "Volume de exames baratos supera procedimento caro e raro.", arquivo="F3", paginas=[1, 2]),
 I("Q-o3", "prova", "[Orientadoras-FC4] q3", "B1", "T1", "Orientadora 3: custo por tratamento subiu, custo por SVR ficou estável porque a cura subiu na mesma proporção (value-based pricing).", "Custo por cura = custo ÷ taxa de cura.", arquivo="F3", paginas=[2]),
 I("Q-o4", "prova", "[Orientadoras-FC4] q4", "B1", "T1", "Orientadora 4: com cura de quase 100% e preço por cura ancorado no passado, o impacto orçamentário de tratar todos ficou insustentável.", "Preço por cura × muitos pacientes curáveis.", arquivo="F3", paginas=[2]),
 I("Q-o5", "prova", "[Orientadoras-FC4] q5", "B1", "T1", "Orientadora 5: QALY pondera o tempo em cada estado pela qualidade, de 0 (morte) a 1 (saúde plena).", "Mesma unidade para quantidade e qualidade de vida.", arquivo="F3", paginas=[2, 3]),
 I("Q-o6", "prova", "[Orientadoras-FC4] q6", "B7", "T5", "Orientadora 6: NGF (Levi-Montalcini) e EGF (Cohen); EGFR 170 kDa, receptor de insulina e PDGFR sinalizam por fosforilação de tirosina com o fosfato γ do ATP; 90 genes (58 RTKs e 32 não receptoras).", "O EGFR, o receptor de insulina e o PDGFR se ativam fosforilando tirosinas com o fosfato γ do ATP.", arquivo="F3", paginas=[3]),
 I("Q-o7", "prova", "[Orientadoras-FC4] q7", "B7", "T3", "Orientadora 7: a maioria dos RTKs é monômero que dimeriza com o agonista; a família da insulina já é dímero (α2β2) por pontes dissulfeto e se rearranja com a insulina.", "Forma ativa é sempre dimérica.", arquivo="F3", paginas=[3]),
 I("Q-o8", "prova", "[Orientadoras-FC4] q8", "B7", "T4", "Orientadora 8: tirosina fosfatases desligam o sinal; ativação oncogênica por ganho de função, amplificação, rearranjo (fusão) e autócrina.", "Fosfatase tira o fosfato e desliga; as alterações oncogênicas deixam a quinase ligada sem ligante.", arquivo="F3", paginas=[4]),
 I("Q-o9", "prova", "[Orientadoras-FC4] q9", "B8", "T1", "Orientadora 9: t(9;22) funde BCR a ABL (p190/p210); imatinib é small molecule tipo II que liga a conformação inativa e mata seletivamente as células leucêmicas.", "A fusão deixa a ABL sempre ativa; o imatinib prende a forma inativa e só o tumor depende dela.", arquivo="F3", paginas=[4]),
 I("Q-o10", "prova", "[Orientadoras-FC4] q10", "B8", "T1", "Orientadora 10: T315I resiste ao imatinib e aos de segunda geração (dasatinib, nilotinib, bosutinib); só o ponatinib a supera, reservado aos que a têm.", "A T315I troca o porteiro do bolso do ATP e só o ponatinib ainda encaixa.", arquivo="F3", paginas=[4, 5]),
 I("Q-o11", "prova", "[Orientadoras-FC4] q11", "B3", "T4", "Orientadora 11: infliximab quimérico (-xi-), trastuzumab humanizado (-zu-), adalimumab humano (-u-).", "O infixo de origem diz quanto da molécula vem do camundongo, e daí a imunogenicidade.", arquivo="F3", paginas=[5]),
 I("Q-o12", "prova", "[Orientadoras-FC4] q12", "B5", "T4", "Orientadora 12: -ment designa fragmentos (Fab, scFv, VHH) que mantêm o sítio de ligação.", "Sem Fc, o fragmento só liga o antígeno; o sufixo -ment marca esse formato.", arquivo="F3", paginas=[5]),
 I("Q-o13", "prova", "[Orientadoras-FC4] q13", "B5", "T3", "Orientadora 13: -bart = monoespecífico com engenharia de aminoácidos; -mig = biespecífico ou multiespecífico (faricimab, alveltamig).", "O sufixo novo diz o formato: modificado por engenharia (-bart) ou com dois ou mais alvos (-mig).", arquivo="F3", paginas=[5, 6]),
 I("Q-o14", "prova", "[Orientadoras-FC4] q14", "B4", "T4", "Orientadora 14: bevacizumab (-ci-) é humanizado anti-VEGF; quem neutraliza a toxina B do C. difficile é o bezlotoxumab.", "O infixo de alvo diz contra o que o anticorpo age; -ci- é sistema circulatório (VEGF).", arquivo="F3", paginas=[6]),
 I("Q-o15", "prova", "[Orientadoras-FC4] q15", "B6", "T3", "Orientadora 15: CTLA-4 no priming linfonodal (compete com CD28 pelo B7); PD-1/PD-L1 na fase efetora dentro do tumor.", "São dois freios em tempos e lugares diferentes: iniciação no linfonodo e fase efetora no tumor.", arquivo="F3", paginas=[6, 7]),
 I("Q-u1", "prova", "[QuestoesUC19] p1q1", "B1", "T1", "Questões UC19 p1: custo por tratamento subiu, custo por SVR estável (precificação por valor).", "Custo por cura = custo ÷ taxa de cura; subindo na mesma proporção, a razão fica estável.", arquivo="F14", paginas=[1]),
 I("Q-u2", "prova", "[QuestoesUC19] p2q2", "B3", "T1", "Questões UC19 p2: infliximab quimérico × adalimumab humano; mais sequência não humana contribui para imunogenicidade.", "Mais sequência de camundongo no quimérico é mais alvo para anticorpos do paciente.", arquivo="F14", paginas=[2]),
 I("Q-u3", "prova", "[QuestoesUC19] p3q3", "B7", "T2", "Questões UC19 p3: ativação típica do RTK — ligante, dimerização/rearranjo, autofosforilação cruzada, recrutamento.", "A dimerização aproxima as quinases, que se fosforilam e viram plataforma de sinalização.", arquivo="F14", paginas=[3]),
 I("Q-u4", "prova", "[QuestoesUC19] p4q4", "B8", "T1", "Questões UC19 p4: LMC que progride com T315I — resistência ao imatinib e aos de segunda geração; ponatinib mantém atividade.", "A mutação T315I impede o encaixe do imatinib e dos de segunda geração; o ponatinib foi desenhado para ela.", arquivo="F14", paginas=[4]),
]
sem = {"1": "capa da apresentação de farmacoeconomia", "24": "capa da apresentação de anticorpos", "70": "cartum (dinossauros × neurônios) sem conteúdo",
       "71": "capa da apresentação de tirosina quinase"}
def _exp(r):
    out = []
    for a, b in _re.findall(r"(\d+)(?:-(\d+))?", r):
        out += list(range(int(a), int(b or a) + 1))
    return out
for it in L:
    if it["fonte"] == "lamina":
        ns = _exp(it["ref"])
        it["paginas"] = ns
        for n in ns[1:]:
            sem.setdefault(str(n), f"conteúdo no item {it['id']} (lâminas {it['ref']})")
        it["ref"] = str(ns[0])
d = {"versao": 2, "revisao_feedback": 1,
 "o_que_a_aula_ensina": "Três assuntos do Prof. Gilberto: (1) farmacoeconomia — custo-benefício (vacina da hepatite A), custo por cura e precificação por valor (hepatite C), impacto orçamentário e QALY; (2) anticorpos monoclonais — como ler o nome INN (origem, alvo, sufixo e a regra nova de 2023), formatos (fragmento, conjugado, biespecífico) e bloqueio de checkpoint; (3) tirosina quinases — estrutura e ativação dos receptores, ativação oncogênica e os inibidores (tipos, BCR-ABL, imatinib e gerações até a T315I).",
 "onde_se_encaixa": "Última aula de farmacocinética do Prof. Gilberto, depois das fases do desenvolvimento e ensaios (aula 05): do preço e do valor do fármaco aprovado aos biológicos e às pequenas moléculas de alvo molecular. Conversa com Imunologia (checkpoint, UC03) e Oncologia (oncogenes, UC03 76/79).",
 "o_que_lembrar": "Custo por cura = custo ÷ taxa de cura; QALY = tempo × qualidade (0-1); infixos -mo-/-xi-/-zu-/-u- e o porquê (imunogenicidade); sufixos -mab/-cept/-tide e -tug/-bart/-ment/-mig; CTLA-4 no priming × PD-1 na fase efetora; RTK monômero que dimeriza × receptor de insulina pré-dimerizado; tipos I e II de inibidor; t(9;22) e T315I → ponatinib.",
 "clinica_e_tema": True, "motivo_clinica": "a aula é sobre fármacos de alvo (anticorpos e inibidores de quinase) e suas indicações aparecem como consequência do alvo; LMC, antraz e VSR são o alvo que o nome e o mecanismo cobram, não conduta",
 "blocos": BLOCOS, "itens": L, "laminas_sem_conteudo": sem, "paginas_sem_conteudo": {"F3": {"8": "fim do gabarito (q9-q15), coberto pelos itens Q-o"}},
 "trechos": {"F14": "1-4", "F6": "11"},
}
(H / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(L), "itens")
