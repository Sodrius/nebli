"""Decisão card a card dos HY 1–3 das seções do tema (busca/hy-tema.txt, 181 notas lidas em 20/11) → busca/varredura-anking.json
e tabela AK usada pelo spec: nid → (código, bloco, lâmina de evidência, alvo, itens)."""
import json
from pathlib import Path

R = Path(__file__).parent

# entra: nid → (cod, bloco, lâmina, alvo em PT, itens)
AK = {
 "1470945336792": ('V-pilar', 'B4', 12, 'HY3 B&B/First Aid normal ECG, QRS e despolarização ventricular da Q8.', ['L12a']),
 "1470945344201": ('V-pilar', 'B4', 12, 'HY3 First Aid, onda T e repolarização ventricular da Q8.', ['L12a']),
 "1470945292566": ('V-pilar', 'B4', 12, 'AnKing Step 1, QRS mascara a repolarização atrial. O item II–III da orientadora 8 fica sem esse complemento.', ['L12a']),
 # B2 — o que é IC, sistólica × diastólica, compensações (lâminas 1–2 = objetivos do caso)
 "1471911062062": ("V-pilar", "B2", 1, "IC é síndrome de falha da bomba com congestão e baixa perfusão", ["LV1"]),
 "1471914909206": ("V-prova", "B7", 1, "na disfunção sistólica a FE cai", ["F2p3b", "F6p13"]),
 "1471914912128": ("V-pilar", "B7", 1, "na disfunção sistólica o volume diastólico final sobe", ["F6p14", "PRp7b"]),
 "1471914914774": ("V-pilar", "B7", 1, "disfunção sistólica = contratilidade baixa por infarto ou miocardiopatia dilatada", ["F6p14", "F6p12"]),
 "1576639009562": ("A-aula", "B7", 1, "causas de IC sistólica: SCA, miocardiopatia dilatada, insuficiência valvar, shunt", ["F6p14"]),
 "1527171461084": ("V-pilar", "B2", 2, "sobrecarga de volume causa hipertrofia excêntrica", ["L2b", "F2p15"]),
 "1471914917436": ("V-prova", "B7", 1, "na disfunção diastólica a FE fica preservada", ["F6p15", "F2p3b"]),
 "1471914919931": ("A-aula", "B7", 1, "no começo da disfunção diastólica o volume diastólico final é normal", ["F6p15"]),
 "1471914922825": ("V-pilar", "B7", 1, "disfunção diastólica = complacência baixa, em geral por hipertrofia concêntrica", ["F6p15"]),
 "1505841995982": ("A-aula", "B7", 1, "hipertrofia concêntrica é típica da IC diastólica", ["F6p15", "L10c"]),
 "1576685673761": ("V-pilar", "B2", 2, "SRAA e ADH compensam e pioram o edema", ["PRp13", "LV11"]),  # cópia viva (UC03 23)
 # Frank-Starling, pré e pós-carga, contratilidade, demanda de O2 (lâminas 13–14)
 "1471224780838": ("V-pilar", "B2", 13, "força de contração proporcional ao comprimento diastólico da fibra", ["L13a"]),
 "1471224807904": ("A-aula", "B2", 13, "contratilidade maior desloca a curva de Starling para cima", ["L13b"]),
 "1471224820932": ("V-prova", "B2", 13, "na IC a curva de Starling desloca-se para baixo", ["L13b", "F2p13", "PRp12"]),
 "1471274319093": ("V-pilar", "B2", 14, "pré-carga ≈ volume diastólico final", ["L15a", "F3p38"]),
 "1471274322460": ("A-aula", "B2", 14, "retorno venoso maior aumenta a pré-carga", ["F3p38"]),
 "1471274325193": ("V-pilar", "B2", 14, "pós-carga ≈ pressão arterial média", ["L15a", "F3p38"]),
 "1471274352443": ("A-aula", "B2", 13, "pré-carga maior aumenta o volume sistólico", ["L13a", "F3p34"]),
 "1471274390554": ("A-aula", "B2", 13, "pré-carga maior aumenta a fração de ejeção", ["L13a"]),
 "1471224508109": ("A-aula", "B2", 13, "inotrópico positivo aumenta a contratilidade", ["L13b"]),
 "1471224512101": ("A-aula", "B2", 13, "inotrópico negativo reduz a contratilidade", ["L13b"]),
 "1471224515467": ("V-pilar", "B4", 11, "contratilidade sobe com o Ca²⁺ intracelular", ["L11c"]),
 "1471224519538": ("A-aula", "B2", 2, "simpático aumenta a contratilidade via β1", ["F7p3", "LV2"]),
 "1471224536944": ("A-aula", "B4", 11, "simpático acelera a SERCA ao inibir a fosfolambana", ["F2p8"]),
 "1472147075502": ("A-aula", "B8", 6, "acidose reduz a contratilidade", ["L6a"]),
 "1472147158498": ("A-aula", "B7", 1, "miocardiopatia dilatada reduz a contratilidade", ["F6p21"]),
 "1471276934361": ("V-pilar", "B2", 14, "consumo de O₂ do coração acompanha a tensão desenvolvida", ["L14a", "PRp13"]),
 "1521260672999": ("A-aula", "B3", 3, "o coração é o órgão que mais extrai O₂", ["LV12"]),
 "1521260945563": ("A-aula", "B3", 3, "demanda maior de O₂ só se atende com mais fluxo coronário", ["LV12", "F6p17"]),
 "1521681348591": ("A-aula", "B3", 3, "o VE quase não recebe fluxo coronário na sístole", ["LV12"]),
 "1471224766592": ("V-pilar", "B7", 10, "FE = volume sistólico / volume diastólico final", ["L10a"]),
 # B3 — aterosclerose e infarto (lâminas 3–4)
 "1471809055703": ("A-aula", "B3", 3, "arteriosclerose = endurecimento com espessamento e perda de elasticidade", ["F2p4"]),
 "1471811875076": ("V-pilar", "B3", 3, "aterosclerose = placas de colesterol em artérias grandes e médias", ["F2p4"]),
 "1471811878742": ("V-pilar", "B3", 3, "a aterosclerose acomete a íntima", ["F2p4"]),
 "1471811944476": ("V-pilar", "B3", 3, "placa = núcleo lipídico necrótico com capa fibromuscular", ["F6p23"]),
 "1471811960008": ("V-prova", "B3", 3, "fatores modificáveis: HAS, dislipidemia, tabaco, DM2", ["L3b", "F7p4", "PRp4", "PRp14"]),
 "1471811965337": ("A-aula", "B3", 3, "fatores não modificáveis: idade, sexo e genética", ["F7p4"]),
 "1471819317034": ("R-detalhe", "B3", 3, "risco maior em homens e mulheres pós-menopausa", ["F7p4"]),
 "1471811968814": ("V-pilar", "B3", 3, "a aterosclerose começa com disfunção endotelial que deixa o lipídeo entrar", ["F2p4", "PRp11b"]),
 "1471811989477": ("A-aula", "B3", 3, "macrófago com LDL oxidado vira célula espumosa e estria gordurosa", ["F2p4"]),
 "1471811997810": ("A-aula", "B3", 3, "estria gordurosa recruta músculo liso e matriz", ["F2p4"]),
 "1471812008532": ("A-aula", "B3", 3, "proliferação de músculo liso e matriz forma placa fibrosa e ateroma complexo", ["F2p4"]),
 "1567712799565": ("R-detalhe", "B3", 3, "estria gordurosa aparece já na segunda década", ["F2p4"]),
 "1471812024737": ("A-aula", "B3", 3, "sintoma aparece com estenose > 70%", ["F6p23"]),
 "1471812048776": ("A-aula", "B3", 3, "estenose coronária causa angina", ["F6p23"]),
 "1471812058036": ("R-detalhe", "B3", 3, "ruptura de placa com trombose na cerebral média causa AVC", ["PRp11b"]),
 "1521421780709": ("V-prova", "B3", 4, "SCA vem da ruptura da placa por excesso de metaloproteinase", ["F6p24", "F2p4"]),
 "1521425420243": ("A-aula", "B3", 4, "o que decide a lesão isquêmica é a velocidade da oclusão", ["F6p24", "LV12"]),
 "1471898896955": ("A-aula", "B5", 4, "infarto pode dar dispneia por congestão pulmonar", ["F2p5"]),
 "1471898912568": ("A-aula", "B3", 4, "o VE é a câmara mais infartada", ["F6p25"]),
 "1471898932776": ("V-prova", "B3", 10, "a descendente anterior é a artéria mais infartada", ["L10b", "F6p8"]),
 # B4 — troponina, CK-MB, ECG (lâminas 4, 6, 11, 12)
 "1471899057863": ("A-aula", "B4", 4, "na suspeita de infarto dosam-se enzimas cardíacas", ["L4a", "F2p9"]),
 "1471899140737": ("A-aula", "B4", 4, "infarto maior, troponina e CK-MB mais altas", ["L4a"]),
 "1471899075220": ("V-prova", "B4", 4, "troponina I sobe em 2–4 h e pico em 24 h", ["L4a", "L5j"]),
 "1471899082910": ("V-prova", "B4", 5, "troponina I volta ao normal em 7–10 dias", ["L5j"]),
 "1471899134297": ("A-aula", "B4", 5, "CK-MB normaliza em 2–3 dias", ["L5j"]),
 "1471899048022": ("V-prova", "B4", 12, "infarto transmural: supra de ST e ondas Q", ["L6b", "F2p12"]),
 "1471899068548": ("A-aula", "B4", 6, "nas primeiras 6 h o ECG é o padrão-ouro", ["L6b"]),
 "1472160976855": ("A-aula", "B4", 6, "ondas Q patológicas marcam infarto atual ou antigo", ["L6b"]),
 "1471224401820": ("A-aula", "B4", 11, "o retículo sarcoplasmático guarda e libera o Ca²⁺", ["L11c"]),
 "1471224415440": ("V-pilar", "B4", 11, "Ca²⁺ que entra no potencial de ação libera mais Ca²⁺ pelo receptor de rianodina", ["L11c"]),
 "1471224426438": ("V-prova", "B4", 11, "Ca²⁺ na troponina C afasta a tropomiosina e libera actina-miosina", ["L11c", "PRp9"]),
 "1471224467806": ("V-pilar", "B4", 11, "relaxamento: SERCA e trocador Na⁺/Ca²⁺ retiram o Ca²⁺", ["F2p8"]),
 "1471294048001": ("A-aula", "B4", 12, "a onda P marca a despolarização atrial", ["F2p11"]),
 # B5 — IC esquerda × direita e achados (lâminas 4–5, 7–9)
 "1471914938644": ("V-pilar", "B5", 4, "IC esquerda: perfusão anterógrada baixa e congestão pulmonar", ["L10d", "LV4"]),  # cópia viva
 "1471914942128": ("V-prova", "B5", 4, "IC esquerda: ortopneia", ["L4g"]),
 "1471914954685": ("V-prova", "B5", 4, "IC esquerda: dispneia paroxística noturna", ["L4e"]),
 "1471914969111": ("V-pilar", "B5", 4, "IC esquerda: edema pulmonar e hipertensão pulmonar por pressão venosa pulmonar alta", ["F2p5", "L5k"]),  # cópia viva
 "1471914979068": ("A-aula", "B5", 4, "IC esquerda: macrófagos com hemossiderina (células da IC)", ["F6p16"]),
 "1471914992993": ("V-prova", "B5", 4, "IC esquerda ativa o SRAA pela perfusão renal baixa", ["L11b", "PRp10"]),  # cópia viva
 "1471915155178": ("V-prova", "B5", 5, "estertores na ausculta da IC", ["L5h"]),
 "1522350837813": ("A-aula", "B5", 4, "infarto com falência aguda do VE dá edema pulmonar agudo", ["LV13"]),  # cópia viva
 "1567711702034": ("A-aula", "B8", 9, "radiografia da IC esquerda descompensada", ["L9b", "F3p41"]),
 "1576687724771": ("A-aula", "B5", 2, "IC esquerda dilata o átrio e causa fibrilação atrial", ["L2c"]),
 "1576691167062": ("A-aula", "B8", 9, "radiografia da IC esquerda: broncograma aéreo e cardiomegalia", ["L9b", "F3p41"]),
 "1521770300052": ("A-aula", "B5", 4, "IC descompensada: dispneia progressiva, ortopneia, edema e asma cardíaca", ["L4d", "PRp2", "L4h"]),
 "1521770596044": ("A-aula", "B8", 9, "radiografia da IC descompensada: cefalização, edema peri-hilar, seios velados", ["L9b", "F3p41"]),
 "1521770693590": ("V-prova", "B8", 9, "linhas B de Kerley na radiografia da IC", ["LV5", "L9b"]),
 "1583382067220": ("A-aula", "B6", 9, "B3/B4 e estase jugular separam ICC de SDRA", ["PRp5"]),
 "1471914925586": ("V-prova", "B5", 10, "a causa mais comum de IC direita é a IC esquerda", ["L10e"]),
 "1471914931976": ("A-aula", "B5", 10, "cor pulmonale = IC direita isolada por doença pulmonar", ["LV8"]),
 "1471914999950": ("V-pilar", "B5", 5, "IC direita: congestão sistêmica", ["L10d"]),  # cópia viva
 "1471915003682": ("V-prova", "B5", 5, "IC direita: estase jugular por pressão venosa sistêmica", ["L5e", "L7a"]),
 "1471915008286": ("A-aula", "B5", 5, "IC direita: hepatoesplenomegalia dolorosa e cirrose cardíaca", ["L5i"]),
 "1471915047213": ("V-prova", "B5", 9, "IC direita: edema periférico por transudação", ["L9a"]),
 "1471915101703": ("A-aula", "B6", 9, "edema depressível dependente por pressão hidrostática", ["L9a", "PRp3"]),  # cópia viva
 "1576690099969": ("A-aula", "B5", 5, "IC direita: derrames pericárdico e pleural", ["L8b"]),
 "1576690231792": ("A-aula", "B5", 8, "IC direita: ascite por hipertensão porta", ["L8b"]),
 # bulhas (lâmina 5 = B3 do paciente; 11 = pergunta 7)
 "1471289939766": ("V-pilar", "B5", 11, "B1 = fechamento mitral e tricúspide", ["F2p10"]),
 "1471294040253": ("V-pilar", "B5", 11, "B2 = fechamento aórtico e pulmonar", ["F2p10"]),
 "1471294113945": ("A-aula", "B5", 11, "B1 na contração isovolumétrica", ["F2p10"]),
 "1471294272870": ("A-aula", "B5", 11, "B2 no relaxamento isovolumétrico", ["F2p10"]),
 "1471294355563": ("V-prova", "B5", 5, "B3 no enchimento rápido (início da diástole)", ["L5f", "PRp11"]),
 "1471294366999": ("V-prova", "B5", 5, "B3 em adulto de meia-idade indica sobrecarga de volume", ["L5f", "F2p2"]),
 "1471294075331": ("A-aula", "B5", 5, "B4 = ventrículo pouco complacente", ["PRp11"]),
 "1471294084533": ("V-prova", "B5", 5, "B4 na sístole atrial (fim da diástole)", ["PRp11"]),
 "1471294080868": ("R-detalhe", "B5", 5, "B3 e B4 se ouvem no ápice em decúbito lateral esquerdo", ["L5f"]),
 # B6 — Starling capilar e edema (lâminas 9 e 11)
 "1471466751292": ("V-pilar", "B6", 11, "equação de Starling da troca capilar", ["L2a", "F2p7"]),
 "1471466759963": ("A-aula", "B6", 11, "Jv positivo = filtração", ["F2p7"]),
 "1471466769282": ("A-aula", "B6", 11, "Jv negativo = absorção", ["F2p7"]),
 "1471466790491": ("A-aula", "B6", 11, "Kf (permeabilidade à água) define a magnitude do fluxo", ["PRp8"]),
 "1471466881536": ("V-prova", "B6", 9, "edema aparece quando a filtração supera a drenagem linfática", ["F2p6"]),
 "1471466884199": ("V-prova", "B6", 9, "edema por pressão hidrostática capilar alta", ["F2p7", "L11b"]),
 "1471466893190": ("A-aula", "B6", 9, "edema por proteínas plasmáticas baixas", ["F2p7"]),
 "1471466916768": ("A-aula", "B6", 9, "lesão capilar aumenta Kf (edema inflamatório)", ["PRp5", "PRp8"]),
}

# associadas (cópias NEBLI vivas de HY do tema)
SH = {
 "1471466733838": ("B6", 11, "pressão oncótica é a pressão osmótica das proteínas", ["F2p7"]),
 "1471466778315": ("B6", 11, "filtração = saída do capilar para o interstício", ["F2p7"]),
 "1471466782113": ("B6", 11, "absorção = entrada do interstício no capilar", ["F2p7"]),
 "1471466831564": ("B6", 11, "pressão hidrostática capilar maior na ponta arteriolar", ["F2p7"]),
 "1471466870844": ("B6", 11, "o filtrado em excesso volta pela linfa", ["F2p6"]),
 "1471466900946": ("B6", 9, "edema por permeabilidade capilar aumentada", ["PRp5"]),
 "1520719709530": ("B6", 11, "σ = coeficiente de reflexão", ["F2p7"]),
 "1521169448163": ("B6", 11, "edema por retenção de sódio e água", ["L11a", "L5b"]),
 "1521170206006": ("B6", 9, "edema por obstrução linfática", ["F2p6"]),
 "1471898867686": ("B3", 4, "infarto = ruptura de placa, trombo e oclusão coronária", ["F6p24", "L4b"]),
 "1471899071838": ("B4", 4, "troponina I é o marcador mais específico de infarto", ["L11d", "L4a"]),
 "1471811979298": ("B3", 3, "lipídeo oxidado na íntima é captado por macrófagos via receptor scavenger", ["F2p4"]),
 "1475966877989": ("B3", 3, "macrófagos carregados de colesterol viram células espumosas", ["F2p4"]),
}
COPIA = json.loads((R / "busca" / "copias-nebli.json").read_text())

FORA = {
 "1471224751845": "fora: repete a resposta (diminui) do 1471224512101; a pós-carga entra pelos cards de pré/pós-carga e de Laplace",
 "1471276948595": "fora: família paralela de “aumenta o consumo de O₂” com a resposta visível na pergunta; o princípio entra pelo 1471276934361 e pelo card de Laplace",
 "1471276945706": "fora: família paralela de “aumenta o consumo de O₂” com a resposta visível na pergunta; o princípio entra pelo 1471276934361 e pelo card de Laplace",
 "1471276943049": "fora: família paralela de “aumenta o consumo de O₂” com a resposta visível na pergunta; o princípio entra pelo 1471276934361 e pelo card de Laplace",
 "1471276938496": "fora: família paralela de “aumenta o consumo de O₂” com a resposta visível na pergunta; o princípio entra pelo 1471276934361 e pelo card de Laplace",
 "1471224440268": "fora: repete a resposta (Ca²⁺) do 1471224515467, que já liga tensão e cálcio intracelular",
 "1471466908876": "fora: repete a resposta (aumentada) do card de pressão hidrostática; o edema inflamatório entra pelo 1471466916768",
 "1472147082508": "fora: repete a resposta (diminuída) do card de edema por proteína baixa; a acidose entra pelo 1472147075502",
 "1576685257805": "fora: repete a resposta (aumentado) do card de edema por pressão hidrostática; o VDF alto entra pelo 1471914912128",
 "1474763667904": "fora: repete a resposta (aumentado) de outro card; a azotemia pré-renal entra pelo 1475353367528",
 "1497045893565": "fora: repete a resposta (B4) do 1471294084533; a rigidez do VE entra pelo 1471294075331",
 "1471294363464": "fora: resposta-lista de quatro grupos (lacuna longa); a B3 patológica do adulto entra pelo 1471294366999",
 "1471294064499": "fora: repete a resposta (não) do 1521681348591; a B4 entra pelos 1471294075331 e 1471294084533",
 "1576687529935": "fora: repete a resposta (esquerda) do 1576687724771; a dilatação do anel mitral fica sem card próprio",
 "1576691489055": "fora: repete a resposta (esquerda) do 1576687724771; a asma cardíaca entra pelo 1521770300052",
 "1471811882841": "fora: repete a resposta (aterosclerose) do 1471812008532 e do 1471811875076",
 "1521680729678": "fora: repete a resposta (coração) do 1521260672999; o fluxo do VE na sístole entra pelo 1521681348591",
 "1497308773697": "fora: fonte marcada Only_Step_2 (regra: não entra); o refluxo hepatojugular fica no verso do card de Framingham",
 "1471899090660": "fora: fonte marcada Only_Step_2 (regra: não entra); a CK-MB entra pelo 1471899134297",
 "1471899040750": "fora: fonte marcada Only_Step_2 (regra: não entra); o ST do transmural entra pelo 1471899048022",
 "1471898879429": "fora: fonte marcada Only_Step_2 (regra: não entra); o item L3a vai para autoral",
 "1521766278867": "fora: pulso alternante não aparece no caso nem nas fontes da DIC",
 "1521766730075": "fora: pulso alternante não aparece no caso nem nas fontes da DIC",
 "1471915159174": "fora: tratamento (IECA) — conduta, não fisiopatologia do caso",
 "1583381950228": "fora: BNP para separar ICC de SDRA é exame que o caso não usa; SDRA é do Caso 01",
 "1471914928516": "fora: shunt esquerda-direita (cardiopatia congênita) não é tratado no caso",
 "1568146374670": "fora: infarto de VD não é o do caso (apical, descendente anterior)",
 "1576553811905": "fora: infarto da coronária direita não é o do caso",
 "1576554964750": "fora: infarto da coronária direita não é o do caso",
 "1471898945857": "fora: coronária direita não é a do caso; a descendente anterior entra",
 "1471898887090": "fora: vasoespasmo (Prinzmetal, cocaína) é causa rara fora do caso; já é associada da UC03 69",
 "1576535052674": "fora: repete o card do infra de ST subendocárdico (1471899040750)",
 "1576535538402": "fora: onda T hiperaguda é detalhe de ECG que o caso não cobra",
 "1471899095578": "fora: números de subida da CK-MB além do caso; entra a CK-MB para reinfarto",
 "1471806043495": "fora: túnicas da artéria são histologia da UC02 (outra aula)",
 "1471806048024": "fora: túnicas da artéria são histologia da UC02 (outra aula)",
 "1471806052273": "fora: túnicas da artéria são histologia da UC02 (outra aula)",
 "1471811951779": "fora: calcificação distrófica é da UC03 11 (acúmulos), já associada lá",
 "1471809008402": "fora: hipertensão secundária por estenose de artéria renal é outro tema",
 "1471812052582": "fora: isquemia mesentérica crônica é outro território, fora do caso",
 "1471812061940": "fora: êmbolo de colesterol é complicação que o caso não traz",
 "1471812074715": "fora: aneurisma aterosclerótico não aparece no caso",
 "1472147101610": "fora: venodilatador (nitroglicerina) é tratamento",
 "1472147111730": "fora: vasodilatador arterial (hidralazina) é tratamento",
 "1472147115775": "fora: IECA/BRA é tratamento",
 "1471224590406": "fora: parassimpático M2 no átrio é fisiologia da UC02 sem papel no caso",
 "1471224663028": "fora: efeito Bowditch (frequência × contratilidade) é detalhe fisiológico fora do caso",
 "1471224677046": "fora: efeito Bowditch (frequência × contratilidade) é detalhe fisiológico fora do caso",
 "1471224689513": "fora: Na⁺ extracelular baixo × contratilidade é detalhe fora do caso",
 "1471224713065": "fora: digoxina é tratamento",
 "1471224723342": "fora: digoxina/trocador é tratamento (farmacologia)",
 "1471224741979": "fora: digoxina/trocador é tratamento (farmacologia)",
 "1472147065831": "fora: betabloqueio é tratamento",
 "1471276994963": "fora: princípio de Fick do débito é fisiologia da UC02 que o caso não usa",
 "1521681251259": "fora: fluxo do VD na sístole é detalhe; entra o do VE",
 "1471294035134": "fora: foco de ausculta de B1 é semiologia além do caso",
 "1471294044110": "fora: foco de ausculta de B2 é semiologia além do caso",
 "1471294052806": "fora: onda a do pulso venoso não é cobrada no caso",
 "1471466713144": "fora: difusão de lipossolúveis é transporte da UC01, sem papel no edema do caso",
 "1471466801870": "fora: repete o card de Kf (1471466790491)",
 "1471224396681": "fora: túbulo T é histologia da UC02 (outra aula)",
 "1471224477196": "fora: junção comunicante é histologia/fisiologia da UC02 (outra aula)",
 "1497371847593": "fora: díade é histologia da UC02 (outra aula), já associada lá",
 "1523322412847": "fora: hemossiderina por destruição vascular pulmonar é outra doença (pulmão); entra a da IC",
 "1471914969111x": "",
}
FORA.pop("1471914969111x")

if __name__ == "__main__":
    hy = [l.split(" | ")[0] for l in (R / "busca" / "hy-tema.txt").read_text().splitlines()]
    dec = {}
    for n in hy:
        if n in COPIA and (n in AK or n in SH):
            alvo = (AK.get(n) or (None, None, None) + SH.get(n, ("", "", "", "")))[3] if n in AK else SH[n][2]
            dec[n] = f"fora: a cópia NEBLI viva {COPIA[n][0][0]} desta mesma nota é que entra na aula ({alvo}), preservando histórico"
        elif n in AK or n in SH:
            dec[n] = "entra"
        elif n in FORA:
            dec[n] = FORA[n]
    falta = [n for n in hy if n not in dec]
    secoes = json.loads((R / "busca" / "_secoes_tmp.json").read_text())["secoes"]
    (R / "busca" / "varredura-anking.json").write_text(json.dumps({"secoes": secoes, "decisoes": dec}, ensure_ascii=False, indent=1))
    print(len(hy), "HY;", sum(v == "entra" for v in dec.values()), "entram;", len(falta), "sem decisão:", falta)
    print("copiados que estão em AK (deveriam ser sh):", [n for n in AK if n in COPIA])
