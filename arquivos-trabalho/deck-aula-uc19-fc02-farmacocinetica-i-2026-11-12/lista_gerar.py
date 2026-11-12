"""Gera lista.json da UC19 02 Farmacocinética I (v20) a partir da leitura das 184 lâminas, do catálogo e das fontes."""
import json, re
from pathlib import Path
R = Path("/Users/davisousa/NEBLI/arquivos-trabalho/deck-aula-uc19-fc02-farmacocinetica-i-2026-11-12")

BLOCOS = [
 ("B-bolus", 2, 17, "principio", "Bôlus EV: queda exponencial C = C0·e^-kt, ln C linear com inclinação -k, t½ = 0,693/k", None),
 ("B-fases", 18, 19, "principio", "Fase de distribuição e de eliminação; modelo de quatro compartimentos (sangue → VRG → músculo → gordura)", None),
 ("B-formul", 20, 37, "exemplo", "Formulações que mudam a absorção ou a eliminação: morfina de liberação estendida, PEGilação, insulinas, cabotegravir", "B-bolus"),
 ("B-vd", 38, 47, "principio", "Volume aparente de distribuição: C = Q/V, coeficiente de partição, Vd = Dose/C0", None),
 ("B-vdex", 48, 51, "exemplo", "Exemplos de distribuição em locais específicos (touca de resfriamento, implante no glioblastoma, anticorpo anti-CD20)", "B-vd"),
 ("B-ataque", 52, 59, "principio", "Dose de ataque pelo Vd (aminofilina) e fração da dose que resta: e^-kt = (½)^n", None),
 ("B-repet", 60, 74, "principio", "Doses repetidas: r = e^-kτ, acúmulo até o platô, Qmax = Dose/(1-r), Qmin = Qmax·r", None),
 ("B-cl", 76, 91, "principio", "Clearance: balanço de massas, E = (Ca-Cv)/Ca, Cl = Fx·E, alta extração fluxo-dependente", None),
 ("B-transp", 92, 92, "principio", "Transportadores e CYP3A no enterócito e no hepatócito (P-gp, OATP, MRP)", None),
 ("B-infusao", 93, 108, "principio", "Infusão R0 = Cl·Css, tabela de extração, taxa de eliminação = Cl·C, aditividade dos clearances, Cl renal", None),
 ("B-renal", 109, 120, "principio", "Excreção urinária: filtração, secreção, reabsorção; inulina e creatinina; meia-vida e função renal", None),
 ("B-irc", 121, 127, "principio", "Insuficiência renal: ajuste de dose/intervalo, queda do clearance não renal e da ligação proteica", None),
 ("B-perm", 128, 129, "principio", "Peso molecular e lipofilicidade determinam a permeabilidade (pele, barreira hematoencefálica)", None),
 ("B-ph", 130, 135, "principio", "Cl renal = quantidade excretada/AUC; pH urinário e ionização; fluxo urinário; probenecida", None),
 ("B-pop", 136, 138, "principio", "Clearance varia com doença hepática (Child-Pugh), idade e tabagismo; regime posológico e flutuação", None),
 ("B-gen", 140, 145, "principio", "Variabilidade interindividual do metabolismo: genética (nortriptilina, gêmeos, CYP2C9 e varfarina)", None),
 ("B-ind", 146, 152, "principio", "Indução e inibição do metabolismo: rifampicina, barbitúricos, dissulfiram; fenilbutazona; cilastatina", None),
 ("B-cyp", 153, 153, "principio", "Proporção de fármacos metabolizados por isoforma do CYP450 (CYP3A4/5 ~36%)", None),
 ("B-clopi", 154, 164, "exemplo", "Clopidogrel: pró-fármaco ativado por CYP2C19; polimorfismo e IBP reduzem o efeito", "B-ind"),
 ("B-inib", 165, 173, "principio", "Inibição do CYP3A4 e CYP2D6: terfenadina e cetoconazol, tabelas de inibidores e indutores, grapefruit, claritromicina", None),
 ("B-poli", 174, 176, "principio", "Polimorfismos: CYP2C19 (mefenitoína) e NAT2 (isoniazida, acetiladores lentos)", None),
 ("B-oral", 177, 177, "exemplo", "Morfina oral × IV: primeira passagem de fármaco de alta extração", "B-cl"),
 ("B-idade", 178, 184, "principio", "Doença hepática e idade mudam o clearance: Child-Pugh e AUC, CYP3A4 neonatal, diazepam, crianças, cirrose", None),
]
SEM = {"1": "capa e contato do professor (bôlus)", "75": "capa e contato do professor (Clearance I)", "139": "capa e contato do professor (Clearance II)"}

S = {}  # saber por lâmina: (saber, tipo)
def put(a, b, saber, tipo):
    for n in range(a, b + 1): S[n] = (saber, tipo)
put(2, 3, "Após bôlus EV a concentração plasmática cai de forma exponencial com o tempo (tabela e curva linear da dose de 200 mg)", "T6")
put(4, 9, "A curva do bôlus segue C = C0·e^-kt: C0 é a concentração extrapolada ao tempo zero e k a constante de eliminação", "T1")
put(10, 12, "Em escala log a queda vira reta (ln C = ln C0 - kt): o intercepto é C0 e a inclinação é -k", "T6")
put(13, 13, "No gráfico semilog a meia-vida é o tempo para a concentração cair à metade (de 10 para 5 mg/L)", "T6")
put(14, 17, "Fazendo C = C0/2 em ln C = ln C0 - kt sai t½ = 0,693/k (ln 0,5 = -0,693); t½ constante na primeira ordem", "T1")
put(18, 18, "Após bôlus EV há uma queda inicial rápida (fase de distribuição) seguida da reta da fase de eliminação", "T6")
put(19, 19, "No modelo de quatro compartimentos o fármaco lipofílico chega primeiro ao VRG, depois ao músculo e por último à gordura", "T2")
put(20, 22, "Liberação estendida (SODAS) muda só a velocidade de absorção: menos picos e vales sem mudar a meia-vida de eliminação", "T1")
put(23, 24, "PEGilação cria uma nuvem de hidratação que reduz o clearance e prolonga a meia-vida (interferon: 6-9 h para 72-96 h)", "T1")
put(25, 30, "Insulina regular forma hexâmeros que demoram a se dissociar; análogos rápidos (lispro, aspart, glulisina) ficam monoméricos e sobem antes", "T1")
put(31, 32, "Glargina muda o ponto isoelétrico e precipita no pH neutro do subcutâneo, liberando-se devagar e sem pico", "T1")
put(33, 33, "Detemir tem ácido mirístico que se liga à albumina e prolonga a ação", "T1")
put(34, 34, "Perfis de ação das insulinas: rápidas (lispro, aspart) curtas, NPH intermediária, glargina e degludeca longas", "T6")
put(35, 36, "Icodec liga ácido graxo C20 à albumina e permite dose semanal, atingindo o platô após doses repetidas", "T1")
put(37, 37, "Suspensão injetável de liberação prolongada (cabotegravir) é exemplo de formulação depósito de ação longa", "T5")
put(38, 38, "O volume aparente de distribuição varia muito entre fármacos (de poucos litros a milhares de litros por 70 kg)", "T6")
put(39, 42, "Concentração = quantidade/volume; o volume em que o fármaco parece dissolvido é quantidade dividida pela concentração medida", "T1")
put(43, 45, "Com coeficiente de partição óleo/água alto o fármaco sai da água e o volume aparente medido na água fica enorme", "T1")
put(46, 47, "Vd = Dose (EV)/C0 e se expressa em L/kg; é um volume aparente, sem correspondência anatômica obrigatória", "T5")
put(48, 51, "Exemplos de levar o fármaco a um local (implante no tumor, anticorpo anti-CD20) ou de reduzir a chegada (resfriamento do couro cabeludo)", "T5")
put(52, 52, "Vd = Dose/C0 é a base do cálculo da dose de ataque", "T5")
put(53, 54, "Dose de ataque de aminofilina = concentração-alvo × Vd (15 mg/L × 0,5 L/kg × 70 kg); faixa terapêutica estreita", "T1")
put(55, 59, "Multiplicando C = C0·e^-kt por V: Q = D·e^-kt; a fração que resta é e^-kt = (½)^n, com n = número de meias-vidas", "T1")
put(60, 61, "τ é o intervalo entre doses; e^-kτ é a fração de uma dose que resta ao fim do intervalo", "T5")
put(62, 65, "Em doses repetidas cada dose soma ao que resta das anteriores (Dose·r, Dose·r², …), com r = e^-kτ", "T2")
put(66, 71, "A soma das doses é série geométrica: Qmax após N doses = Dose(1-r^N)/(1-r) → no platô Dose/(1-e^-kτ)", "T1")
put(72, 74, "Após N doses: Q(t) = Qmax·e^-kt, Qmin = Qmax·r e no platô Qmin = Qmax - Dose", "T1")
put(76, 77, "Clearance é o parâmetro farmacocinético mais importante: é dele que sai a dose de manutenção", "T5")
put(78, 78, "Balanço de massas no órgão: entra Ca pela artéria, sai Cv pela veia, a diferença Ca-Cv foi extraída", "T1")
put(79, 80, "Fração de extração E = (Ca - Cv)/Ca, entre 0 e 1", "T5")
put(81, 82, "Cv = 0 dá E = 1 (órgão extrai todo o fármaco); Cv = Ca dá E = 0 (não extrai nada)", "T3")
put(83, 88, "Clearance do órgão = fluxo sanguíneo × fração de extração (Cl = Fx·E)", "T1")
put(89, 89, "Com E próximo de zero o clearance hepático independe do fluxo e depende da atividade enzimática e da fração livre", "T3")
put(90, 90, "β-bloqueadores reduzem o débito e o fluxo hepático e por isso reduzem o clearance da lidocaína (alta extração)", "T1")
put(91, 91, "Com E próximo de 1 o clearance hepático depende do fluxo sanguíneo (fluxo-dependente)", "T3")
put(92, 92, "P-gp no enterócito e no hepatócito faz efluxo do fármaco e CYP3A o metaboliza; OATP faz a captação hepática", "T4")
put(93, 95, "Taxa de infusão para manter a concentração: R0 = Cl × Css (aminofilina, Cl 48 mL/min, alvo 15 mg/L)", "T1")
put(96, 96, "Exemplos de alta extração hepática (lidocaína, morfina, propranolol, verapamil) e baixa (diazepam, varfarina)", "T4")
put(97, 98, "Clearance mede a capacidade do organismo de eliminar o fármaco; Cl sanguíneo de um órgão = fluxo × extração", "T5")
put(99, 99, "Infusão sozinha leva cerca de 4-5 meias-vidas para o platô; um bôlus de ataque do tamanho certo atinge o platô já", "T6")
put(100, 101, "Taxa de eliminação = Cl × C (mL/min × mg/mL = mg/min)", "T1")
put(102, 104, "Taxas e clearances das vias se somam: Cl sistêmico = Cl hepático + Cl renal + Cl outros", "T1")
put(105, 108, "Clearance renal = taxa de excreção renal/C; taxa renal é a quantidade eliminada na urina por tempo", "T1")
put(109, 110, "A quantidade excretada na urina = concentração urinária × volume urinário", "T5")
put(111, 111, "Clearance renal é o volume de plasma que o rim limpa por tempo", "T6")
put(112, 112, "Inulina é filtrada e não é secretada nem reabsorvida: seu clearance mede a filtração glomerular", "T1")
put(113, 113, "Excreção renal = filtração glomerular + secreção tubular - reabsorção tubular", "T4")
put(114, 116, "Clearance de creatinina = creatinina excretada em 24 h/concentração plasmática ≈ 120 mL/min", "T1")
put(117, 117, "Estágios da doença renal crônica pela TFG (≥90, 60-89, 30-59, 15-29, <15)", "T5")
put(118, 120, "Meia-vida de fármaco eliminado pelo rim sobe quando cai a função renal (tetraciclina); a de fármaco não renal não muda (doxiciclina)", "T6")
put(121, 122, "Na insuficiência renal mantém-se a concentração reduzindo a dose ou aumentando o intervalo", "T6")
put(123, 125, "Doença renal terminal também reduz o clearance não renal (fexofenadina), não de todos (midazolam)", "T6")
put(126, 127, "Doença renal crônica reduz a ligação proteica de fármacos ácidos e muda o clearance não renal", "T5")
put(128, 128, "Menor peso molecular e maior lipofilicidade aumentam a permeabilidade através da pele", "T6")
put(129, 129, "Atravessa a barreira hematoencefálica quem tem coeficiente de partição octanol/água alto", "T6")
put(130, 130, "Clearance renal = quantidade total excretada na urina/AUC de 0 a infinito", "T1")
put(131, 131, "Base fraca (metanfetamina) é mais excretada em urina ácida: ionizada não é reabsorvida", "T1")
put(132, 134, "Ácido fraco (salicilato, fenobarbital) é mais excretado em urina alcalina e com maior fluxo urinário", "T1")
put(135, 135, "Probenecida inibe a secreção tubular de ânions e reduz o clearance renal da amoxicilina", "T1")
put(136, 136, "Escala de Child-Pugh: bilirrubina, albumina, tempo de protrombina, ascite e encefalopatia", "T4")
put(137, 137, "Clearance de teofilina é maior em crianças e fumantes e menor em idosos, IC, cor pulmonale e cirrose", "T4")
put(138, 138, "Com o mesmo total diário, dose 24/24 h flutua mais que 8/8 h, e a infusão contínua não flutua", "T6")
put(140, 142, "A concentração de nortriptilina varia muito entre pacientes com a mesma dose; gêmeos idênticos mostram que é genético (CYP2D6)", "T1")
put(143, 145, "A dose de varfarina varia muito entre pacientes; variantes do CYP2C9 reduzem o clearance de S-varfarina e a dose necessária", "T1")
put(146, 146, "Rifampicina induz CYPs, reduz a concentração de varfarina e o tempo de protrombina", "T1")
put(147, 147, "Metabolizador pobre de CYP2D6 tem concentração de metoprolol muito maior (menos primeira passagem)", "T1")
put(148, 148, "Dissulfiram inibe o CYP2E1 e reduz o clearance da clorzoxazona", "T1")
put(149, 150, "Barbitúricos induzem o metabolismo (alprenolol, dicumarol); o curso da indução segue a cinética do indutor", "T1")
put(151, 151, "Fenilbutazona aumenta a fração livre da varfarina (deslocamento da ligação proteica)", "T1")
put(152, 152, "Cilastatina inibe a desidropeptidase renal e aumenta a recuperação urinária de imipenem intacto", "T1")
put(153, 153, "CYP3A4/5 metaboliza cerca de 36% dos fármacos, seguido de CYP2D6 (21%) e CYP2C8/9 (17%)", "T5")
put(154, 156, "Clopidogrel é pró-fármaco: precisa de oxidação por CYP (sobretudo CYP2C19) para gerar o metabólito tiol ativo", "T1")
put(157, 157, "Portadores do alelo CYP2C19*2 têm menor inibição plaquetária pelo clopidogrel", "T1")
put(158, 158, "Inibidores por isoforma do CYP450 (ex.: omeprazol e fluoxetina inibem CYP2C19; cetoconazol e claritromicina, CYP3A4)", "T4")
put(159, 162, "Omeprazol e outros IBP inibem o CYP2C19, reduzem a ativação do clopidogrel e aumentam a reinternação por infarto", "T7")
put(163, 164, "Prasugrel e ticagrelor dão resposta mais previsível que o clopidogrel por não dependerem do CYP2C19", "T3")
put(165, 165, "Cetoconazol inibe o CYP3A4, acumula terfenadina e causa QT longo e torsades de pointes", "T7")
put(166, 168, "Tabelas de substratos, inibidores e indutores por isoforma (rifampicina, carbamazepina e fenitoína induzem CYP3A4)", "T4")
put(169, 169, "Grapefruit e outros fitoterápicos são inibidores do CYP3A4 baseados em mecanismo", "T1")
put(170, 170, "Antidepressivos como fluoxetina e paroxetina inibem o CYP2D6", "T5")
put(171, 171, "Claritromicina inativa o CYP3A de forma irreversível e aumenta a exposição ao midazolam", "T1")
put(172, 172, "Fluoxetina inibe o CYP2D6 e eleva muito a concentração de desipramina", "T1")
put(173, 173, "Rifampicina IV inibe o transportador OATP1B1 e aumenta a exposição à atorvastatina oral", "T1")
put(174, 174, "Mefenitoína: o S-enantiômero é hidroxilado pelo CYP2C19 (t½ 2 h); no mutante as duas curvas ficam lentas", "T6")
put(175, 176, "A acetilação da isoniazida pela NAT2 é bimodal; acetiladores lentos acumulam o fármaco e têm hepatotoxicidade", "T1")
put(177, 177, "Morfina oral tem biodisponibilidade baixa (≈20%) por primeira passagem, mas forma o mesmo metabólito glicuronídeo", "T1")
put(178, 178, "A AUC do amprenavir sobe com o Child-Pugh: a cirrose reduz o clearance metabólico", "T6")
put(179, 179, "A atividade de CYP3A4 intestinal é baixa no feto e no recém-nascido e sobe com a idade", "T6")
put(180, 180, "A meia-vida do diazepam é mais longa no recém-nascido e no idoso e mais curta no lactente", "T6")
put(181, 181, "Crianças pequenas têm clearance por kg maior (razão C/dose menor) de carbamazepina e valproato", "T6")
put(182, 182, "Na cirrose fármaco de alta extração (verapamil, meptazinol) tem biodisponibilidade oral e meia-vida maiores", "T1")
put(183, 184, "A cirrose reduz a atividade das enzimas de conjugação e o clearance do clordiazepóxido, prolongando a meia-vida", "T6")

def bloco_de(n):
    return next(b[0] for b in BLOCOS if b[1] <= n <= b[2])

# conceitos para questões/objetivos/exercícios
C = {
 "infusao": ("Css de infusão = R0/Cl, logo R0 = Cl × concentração-alvo; tempo para o platô ≈ 4-5 meias-vidas", "T1", "B-infusao"),
 "vd": ("Vd = Dose/C0 (EV); multiplicar Vd em L/kg pelo peso dá o volume aparente do paciente", "T1", "B-vd"),
 "vdalto": ("Vd maior que a água corporal indica fármaco acumulado em tecidos (lipofílico, ligado a tecido)", "T1", "B-vd"),
 "ataque": ("Dose de ataque = concentração-alvo × Vd", "T1", "B-ataque"),
 "tmeia": ("t½ = 0,693/k: a meia-vida sai da constante de eliminação ou do gráfico", "T1", "B-bolus"),
 "fracao": ("Fração que resta após n meias-vidas = (½)^n; após ~5 meias-vidas o fármaco está praticamente eliminado", "T1", "B-ataque"),
 "kpct": ("k = 0,693/t½ indica a fração eliminada por unidade de tempo (ex.: t½ 2 h → k 0,35/h)", "T1", "B-bolus"),
 "equacao": ("Monocompartimental após bôlus: C = C0·e^-kt e ln C = ln C0 - kt, com inclinação -k", "T1", "B-bolus"),
 "distrib": ("Queda inicial rápida após bôlus é a fase de distribuição; VRG antes de músculo e gordura", "T2", "B-fases"),
 "repet": ("Doses repetidas acumulam até o platô em ~5 meias-vidas; Qmax = Dose/(1-r), Qmin = Qmax - Dose", "T1", "B-repet"),
 "clconc": ("Clearance é o volume de plasma depurado por tempo; taxa de eliminação = Cl × C", "T5", "B-infusao"),
 "extracao": ("E = (Ca - Cv)/Ca; Cv = 0 → E = 1; Cv = Ca → E = 0; Cl = Fx × E", "T1", "B-cl"),
 "fluxo": ("Alta extração: clearance fluxo-dependente; baixa extração: depende da atividade enzimática e da fração livre", "T3", "B-cl"),
 "aditivo": ("Clearance sistêmico = soma dos clearances hepático, renal e outros", "T1", "B-infusao"),
 "renal": ("Cl renal = Cu × V/C; filtração, secreção e reabsorção; inulina mede a TFG; creatinina ≈ 120 mL/min", "T1", "B-renal"),
 "ph": ("Urina alcalina aumenta a excreção de ácido fraco; urina ácida, a de base fraca (ionizado não é reabsorvido)", "T1", "B-ph"),
 "renaldose": ("Na insuficiência renal o fármaco de eliminação renal tem t½ maior: reduzir dose ou aumentar intervalo", "T1", "B-irc"),
 "proteina": ("Só o fármaco livre age e se distribui; mudança da ligação proteica muda a fração livre e o Vd", "T1", "B-vd"),
 "inducao": ("Indutor (rifampicina, barbitúricos, fumo) aumenta a síntese de CYP e o clearance, reduzindo a concentração e o efeito", "T1", "B-ind"),
 "inibicao": ("Inibidor de CYP (cetoconazol, claritromicina, dissulfiram, fluoxetina) reduz o clearance e eleva a concentração do substrato", "T1", "B-inib"),
 "clopi": ("Clopidogrel é pró-fármaco ativado pelo CYP2C19; omeprazol inibe a enzima e reduz o efeito antiplaquetário", "T1", "B-clopi"),
 "poli": ("Polimorfismos (CYP2D6, CYP2C19, NAT2) mudam o clearance: metabolizador lento acumula o fármaco", "T1", "B-poli"),
 "idade": ("Idoso e recém-nascido têm menos metabolismo de fase I; criança tem clearance por kg maior", "T1", "B-idade"),
 "cirrose": ("Cirrose reduz o clearance hepático: AUC, biodisponibilidade oral e meia-vida sobem", "T1", "B-idade"),
 "biotransf": ("Biotransformação torna o fármaco mais polar para ser excretado; fase I (CYP) e fase II (conjugação); pró-fármaco é ativado", "T2", "B-ind"),
 "cyp3a4": ("CYP3A4/5 metaboliza a maior parte dos fármacos (~36%)", "T5", "B-cyp"),
 "formul": ("Formulação de liberação estendida muda a absorção, não a meia-vida; PEGilação reduz o clearance", "T1", "B-formul"),
 "insulina": ("Glargina precipita no pH do subcutâneo e libera devagar; análogos rápidos ficam monoméricos", "T1", "B-formul"),
 "excrecao": ("Excreção é a saída do fármaco (renal, biliar, pulmonar, leite); eliminação = metabolismo + excreção", "T4", "B-renal"),
 "pgp": ("P-gp faz efluxo de fármacos no intestino e na barreira hematoencefálica; inibi-la aumenta a entrada no SNC", "T1", "B-transp"),
 "mrt": ("Tempo médio de residência MRT = 1/ke em modelo monocompartimental", "T5", "B-bolus"),
 "auc": ("AUC é a exposição total; Cl = Dose/AUC e Cl renal = quantidade excretada/AUC", "T1", "B-ph"),
 "fk": ("Farmacocinética descreve absorção, distribuição, metabolismo e excreção; mecanismo de ação é farmacodinâmica", "T5", "B-bolus"),
 "cilast": ("Cilastatina inibe a desidropeptidase renal que degrada o imipenem e aumenta sua excreção urinária intacta", "T1", "B-ind"),
 "clvd": ("Cl = k × Vd = 0,693 × Vd/t½: o clearance sai do volume de distribuição e da meia-vida", "T1", "B-infusao"),
 "perm": ("Lipofílico e de baixo peso molecular atravessa membranas e a barreira hematoencefálica", "T1", "B-perm"),
}
REGRAS = [
 (r"Ro\b|R0|taxa de infus|infusão contínua|infusão endovenosa contínua|estado de equilíbrio|Css|estado estacion", "infusao"),
 (r"PEG|SODAS|liberação estendida", "formul"),
 (r"glargina|insulina", "insulina"),
 (r"clopidogrel", "clopi"),
 (r"terfenadina|cetoconazol|claritromicina|dissulfiram|fluvoxamina|inibidor|grapefruit|toranja|desipramina|midazolam", "inibicao"),
 (r"rifampicina|indu[çt]|tabag|fumo|fenobarbital.*varfarina", "inducao"),
 (r"isoniazida|NAT2|mefenitoína|CYP2D6|metabolizador|polimorf|acetilador", "poli"),
 (r"Child|cirr", "cirrose"),
 (r"idos|recém|criança|pediátric|diazepam", "idade"),
 (r"3A4/5|36", "cyp3a4"),
 (r"alcaliniz|pH urin|diurese|metanfetamina|pKa", "ph"),
 (r"inulina|creatinina|clearance renal|Clr|depuração renal|filtração|nefropata", "renal"),
 (r"cilastatina|imipenem", "inibicao"),
 (r"Fração de Extração|fração de extração|Cv\b|extração hepática|Ca\)|concentração arterial", "extracao"),
 (r"fluxo", "fluxo"),
 (r"Clsist|soma|aditiv|rim e fígado", "aditivo"),
 (r"biotransforma|conjuga|Fase I|pró-?fármaco|metabólito", "biotransf"),
 (r"prote[íi]na|ligad|albumina|glicoproteína", "proteina"),
 (r"tempo médio de resid|MRT", "mrt"),
 (r"área sob a curva|ASC|AUC", "auc"),
 (r"distribuição.*fase|tricompart|quadricompart|VRG|queda inicial", "distrib"),
 (r"ln C|linearizar|exponencial|e-k|C0\.e", "equacao"),
 (r"dose mínima|dose de ataque|faixa terapêutica.*dose|dose.*atingir a faixa|calcule a dose", "ataque"),
 (r"volume de distribuição|Vd|volume aparente", "vd"),
 (r"intervalo|sucessão de doses|repetidamente|outra dose|doses", "repet"),
 (r"porcentagem|constante de elimina|\bk\b|Ke", "kpct"),
 (r"meia[- ]vida|t1/2|T1/2", "tmeia"),
 (r"eliminad|meias vidas|elimina", "fracao"),
 (r"[Cc]learance|CLEARENCE|depuração", "clconc"),
 (r"excreção|excretad", "excrecao"),
 (r"P-?gp|glicoproteína P", "pgp"),
 (r"farmacocinética|ADME", "fk"),
]
FORA = {  # questões de outra aula
 "Banco p3q1": "outra aula: 03 (vias de administração)", "Banco p20q3": "outra aula: 03 (via oral e barreiras de absorção)",
 "Banco p21q5": "outra aula: 03 (curvas oral × subcutânea × EV)", "Banco p40q3b3": "outra aula: 03 (curvas por via de administração)",
 "Banco p14q5": "outra aula: 03 (biodisponibilidade oral e primeira passagem da morfina)", "Banco p40q5b2": "outra aula: 03 (biodisponibilidade oral e primeira passagem da morfina)",
 "Banco p47q11": "outra aula: 03 (trajeto do fármaco oral)", "Banco p55q22": "outra aula: 03 (vias de administração)",
 "Banco p86q2": "outra aula: 03 (vias de administração, sublingual)", "Banco p91q5": "outra aula: 03 (vantagens e desvantagens das vias)",
 "Banco p64q14": "outra aula: 03 (tipos de medicamentos, liofilização)", "Banco p4q6": "outra aula: 01 (vasoconstritor reduz a absorção do anestésico local)",
 "Banco p28q5": "outra aula: 03 (biodisponibilidade oral da ranitidina)", "Banco p81q10": "outra aula: 03 (vias de bôlus e absorção)",
 "Banco p76q42": "outra aula: 03 (fatores de absorção gastrointestinal)",
}
OVR = {"Orientadoras-FC1 q9": "cilast", "Orientadoras-FC1 q11": "clconc", "Orientadoras-FC1 q13": "extracao", "Orientadoras-FC1 q16": "fluxo", "Orientadoras-FC1 q17": "fluxo", "Orientadoras-FC1 q18": "aditivo", "Orientadoras-FC1 q19": "clconc", "Orientadoras-FC1 q20": "fluxo", "Orientadoras-FC1 q22": "cyp3a4", "Orientadoras-FC1 q25": "inducao", "Orientadoras-FC1 q28": "idade", "Orientadoras-FC1 q31": "distrib", "Orientadoras-FC1 q34": "tmeia", "Orientadoras-FC1 q35": "distrib", "Orientadoras-FC1 q36": "renal", "Orientadoras-ClearanceII q3": "poli", "Orientadoras-ClearanceII q4": "inducao", "Orientadoras-ClearanceII q8": "clvd", "Orientadoras-ClearanceII q9": "fluxo", "Objetivo-FC s3iii": "perm", "Objetivo-FC s3v": "pgp", "Objetivo-FC s4iv": "cyp3a4", "Objetivo-FC s4vi": "inibicao", "Objetivo-FC s5i": "excrecao", "Objetivo-FC s5iii": "renal", "Objetivo-FC s5iv": "excrecao", "Objetivo-FC s5v": "idade", "Objetivo-FC s5vi": "excrecao", "Objetivo-FC s5vii": "extracao", "Objetivo-FC s6i": "equacao", "Exemplo-Gilberto e1": "renaldose", "Exemplo-Gilberto e5": "kpct", "Banco p2q4": "kpct", "Banco p5q4": "fracao", "Banco p7q2": "fracao", "Banco p7q3": "vd", "Banco p8q4": "vdalto", "Banco p9q2": "ataque", "Banco p11q2": "tmeia", "Banco p13q2": "vdalto", "Banco p27q1": "ataque", "Banco p27q4": "repet", "Banco p29q2": "auc", "Banco p32q1": "biotransf", "Banco p35q4": "excrecao", "Banco p36q6": "extracao", "Banco p38q4": "repet", "Banco p39q1": "distrib", "Banco p40q4b2": "clvd", "Banco p47q10": "renaldose", "Banco p47q1": "renal", "Banco p47q2": "renaldose", "Banco p47q3": "renal", "Banco p47q5": "renaldose", "Banco p54q21": "ataque", "Banco p55q23": "renaldose", "Banco p65q18": "renaldose", "Banco p66q20": "clvd", "Banco p67q22": "vd", "Banco p68q24": "biotransf", "Banco p72q32": "infusao", "Banco p73q34": "proteina", "Banco p75q39": "fk", "Banco p75q40": "clvd", "Banco p77q43": "fracao", "Banco p80q5": "ataque", "Banco p81q8": "tmeia", "Banco p84q1": "distrib", "Orientadoras-FC1 q8": "vd", "Objetivo-FC s3ii": "distrib", "Objetivo-FC s3iv": "distrib", "Objetivo-FC s3vi": "vd",
 "Objetivo-FC s3vii": "idade", "Objetivo-FC s4vii": "idade", "Banco p11q1": "extracao", "Banco p39q2b2": "fracao", "Banco p39q4b2": "proteina",
 "Banco p40q2": "vdalto", "Banco p40q4b2": "clconc", "Banco p41q4": "repet", "Banco p41q4b2": "ataque", "Banco p41q5b2": "vd",
 "Banco p41q6": "vd", "Banco p42q6": "kpct", "Banco p47q5": "infusao"}
KEY = {}
itens = [{"id": f"L{n}", "fonte": "lamina", "ref": str(n), "bloco": bloco_de(n), "saber": S[n][0], "tipo": S[n][1], "fora": ""} for n in sorted(S)]
txt = (R / "fontes/provas-uc19.txt").read_text()
arq = {"Orientadoras-FC1": "F5", "Orientadoras-ClearanceII": "F19", "Objetivo-FC": "F12", "Banco": "F8", "Exemplo-Gilberto": "F19"}
sem_regra = []
for b in re.split(r"\n(?=── \[)", txt):
    m = re.match(r"── \[([^\]]+)\] (\S+)", b)
    if not m: continue
    src, qid = m.groups(); ref = f"{src} {qid}"
    body = b.split("\n", 1)[1]
    q = body.split("GABARITO:")[0]
    it = {"id": f"P-{src}-{qid}", "fonte": "prova", "ref": ref, "arquivo": arq[src], "bloco": "", "saber": "", "tipo": "", "fora": ""}
    if ref in FORA:
        it.update(fora=FORA[ref], saber="Questão de outra aula: " + FORA[ref][len("outra aula: "):])
    else:
        k = OVR.get(ref) or next((k for p, k in REGRAS if re.search(p, q)), None)
        if not k: sem_regra.append(ref); k = "clconc"
        s, t, bl = C[k]; it.update(saber=s, tipo=t, bloco=bl); KEY[ref] = k
    itens.append(it)
EX = [("AP1", "infusao"), ("AP2", "vd"), ("AP3", None), ("AP4", None), ("AP5", "infusao"), ("AP6", None), ("AP7", "pgp"), ("AP8", None), ("AP9", "vdalto"), ("AP10", "tmeia")]
FEX = {"AP3": "outra aula: 03 (absorção de ácido fraco pelo pH)", "AP4": "outra aula: 03 (biodisponibilidade oral)",
       "AP6": "outra aula: 03 (vias de administração)", "AP8": "outra aula: 01 (vasoconstritor com anestésico local)"}
for e, k in EX:
    it = {"id": f"EX-{e}", "fonte": "exercicio", "ref": f"apostila guia, exercício {e[2:]}", "arquivo": "F6", "bloco": "", "saber": "", "tipo": "", "fora": ""}
    if k: s, t, bl = C[k]; it.update(saber=s, tipo=t, bloco=bl)
    else: it.update(fora=FEX[e], saber="Exercício de outra aula: " + FEX[e][12:])
    itens.append(it)
AP = [("AP-dist", "Vd próximo do plasma (4 L) para fármaco grande ou muito ligado; do extracelular (14 L) para hidrofílico pequeno; da água total (42 L) para lipofílico", "T4", "B-vd"),
      ("AP-vdt", "Vd alto deixa o fármaco fora do plasma e longe dos órgãos eliminadores, prolongando a meia-vida", "T1", "B-vd"),
      ("AP-k", "k = 0,231/h significa 23,1% eliminados por hora; em 3 h sai 50% (não 69%), porque a concentração cai continuamente", "T1", "B-bolus"),
      ("AP-mrt", "MRT = 1/ke: com ke 0,1/h as moléculas ficam em média 10 h no corpo", "T5", "B-bolus"),
      ("AP-renal", "Secreção tubular proximal tem dois transportadores ativos, de ânions e de cátions, pouco específicos: fármacos competem entre si", "T1", "B-ph"),
      ("AP-biot", "Fármaco lipofílico é reabsorvido no túbulo; o fígado o torna polar (fase I oxidação/hidrólise, fase II conjugação) para ser excretado", "T2", "B-ind")]
for i, s, t, bl in AP:
    itens.append({"id": i, "fonte": "apostila", "ref": "apostila guia de farmacocinética, aulas 2-4", "arquivo": "F6", "bloco": bl, "saber": s, "tipo": t, "fora": ""})
LV = [("LV-newton", "C = C0·e^-kt veio da lei de resfriamento de Newton; C0 é concentração ideal, não medida", "T5", "B-bolus"),
      ("LV-ss", "Dando a dose a cada meia-vida, após ~5 meias-vidas a quantidade no corpo oscila entre 1 e 2 doses: é o platô", "T2", "B-repet"),
      ("LV-lento", "Aminofilina deve ser injetada em 1-2 min para dar tempo à distribuição; bôlus rápido gera pico tóxico", "T1", "B-ataque"),
      ("LV-fu", "Com ligação de 99,9% a fração livre é 0,1%; deslocar 0,1% dobra a fração livre (risco em índice terapêutico estreito)", "T1", "B-vd"),
      ("LV-alfa1", "Fármacos ácidos ligam-se à albumina e básicos à glicoproteína ácida α1; mais fração livre de propranolol dá Vd maior", "T1", "B-vd"),
      ("LV-pgp", "P-gp limita a absorção intestinal, a entrada no SNC e facilita a eliminação na bile e na urina; fenitoína e fenobarbital são substratos na barreira", "T1", "B-transp"),
      ("LV-infusao", "dC/dt = R0 - Cl·C; no platô dC/dt = 0, então R0 = Cl × Css (é assim que se mede o Cl)", "T1", "B-infusao"),
      ("LV-cg", "Clearance de creatinina estimado por Cockcroft-Gault: (140 - idade) × peso/creatinina plasmática", "T5", "B-renal"),
      ("LV-renal25", "Fármaco é de eliminação renal quando ≥ 25% da dose sai inalterada na urina (32% dos mais prescritos)", "T5", "B-renal"),
      ("LV-codeina", "Codeína é pró-fármaco convertido em morfina pelo CYP2D6; quem não tem a enzima não tem analgesia", "T1", "B-poli"),
      ("LV-enalapril", "Enalapril é pró-fármaco esterificado que se absorve melhor e é convertido em enalaprilato", "T1", "B-ind"),
      ("LV-ugt", "UDP-glicuronosiltransferase faz a conjugação com ácido glicurônico (fase II) de muitos fármacos", "T5", "B-ind")]
for i, s, t, bl in LV:
    itens.append({"id": i, "fonte": "livro", "ref": "De Nucci, Farmacocinética Básica, cap. 1", "arquivo": "F18", "bloco": bl, "saber": s, "tipo": t, "fora": ""})
d = {"o_que_a_aula_ensina": ("Como a concentração do fármaco no corpo muda no tempo depois de uma dose EV: a queda exponencial (k, t½), o volume aparente "
                             "de distribuição e a dose de ataque, as doses repetidas até o platô, e o clearance como capacidade de eliminar (extração, fluxo, "
                             "vias somadas, renal e metabólico), com o que muda o clearance: pH urinário, função renal e hepática, idade, genética e interações por CYP."),
     "onde_se_encaixa": "Primeira aula de farmacocinética do De Nucci (UC19 P1), depois da farmacodinâmica da aula 01 e antes da via oral e biodisponibilidade (aula 03).",
     "o_que_lembrar": ("C = C0·e^-kt e t½ = 0,693/k; Vd = Dose/C0 e dose de ataque = C·Vd; R0 = Cl·Css; Cl = Fx·E e alta extração depende do fluxo; "
                       "indutor baixa e inibidor sobe a concentração; polimorfismo e pró-fármaco."),
     "clinica_e_tema": False, "motivo_clinica": "",
     "blocos": [{"id": b, "laminas": [a, z], "papel": p, "titulo": t, **({"ilustra": il} if il else {})} for b, a, z, p, t, il in BLOCOS],
     "itens": itens, "laminas_sem_conteudo": SEM}
(R / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(len(itens), "itens;", sum(1 for i in itens if i["fora"]), "fora; sem regra:", sem_regra)

import sys
if "--ver" in sys.argv:
    for b in re.split(r"\n(?=── \[)", txt):
        m = re.match(r"── \[([^\]]+)\] (\S+)", b)
        if not m: continue
        ref = " ".join(m.groups()); q = re.sub(r"\s+", " ", b.split("\n",1)[1].split("GABARITO:")[0])[:110]
        print(f"{KEY.get(ref, 'FORA'):10} {ref:28} {q}")
