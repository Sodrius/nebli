"""Lista v2 do Caso 05 (UC21, Insuficiência metabólica: DM1 com cetoacidose), escrita a partir das fontes lidas (21/11, Claude).
Prioridade de Davi (F-20261121-CLAUDE-01): visão geral do mecanismo e cards comparativos em cada eixo."""
import json
from pathlib import Path

R = Path(__file__).parent
BLOCOS = [
    {"id": "B1", "titulo": "O caso: adolescente com DM1 que abandona a insulina e descompensa em cetoacidose após abscesso", "papel": "exemplo", "ilustra": "B4"},
    {"id": "B2", "titulo": "A insulina normal: secreção pela célula beta, receptor, GLUT, ações anabólicas e anticatabólicas, contrarreguladores", "papel": "principio"},
    {"id": "B3", "titulo": "Diabetes melito: definição, DM1 × DM2 e diagnóstico", "papel": "principio"},
    {"id": "B4", "titulo": "Deficiência de insulina: hiperglicemia, glicosúria, diurese osmótica, catabolismo e cetogênese", "papel": "principio"},
    {"id": "B5", "titulo": "Água, potássio, rim e ácido-base na cetoacidose", "papel": "principio"},
    {"id": "B6", "titulo": "Cetoacidose (DM1) × estado hiperosmolar (DM2)", "papel": "principio"},
    {"id": "B7", "titulo": "Gatilhos (infecção, contrarreguladores), autoimunidade e complicações crônicas", "papel": "principio"},
    {"id": "B8", "titulo": "Comunicação, ética e adesão do adolescente", "papel": "principio"},
]
L, A, LV = "lamina", "apostila", "livro"
F2 = "Caso 05 - relatório do grupo 11.pdf"
F3 = "Caso 05 - slides do grupo 11.pdf"

I = [
 ("L1a", L, "1", None, "B4", "T4", "Visão geral: sem insulina a célula beta deixa de controlar o fluxo de glicose e o corpo inteiro passa a catabolismo",
  "a insulina é o hormônio do estado alimentado; sem ela músculo e gordura não captam glicose e fígado e tecido adiposo liberam combustível"),
 ("L2a", L, "2", None, "B4", "T4", "A falta de insulina desarranja ao mesmo tempo glicose, água e eletrólitos e ácido-base",
  "a glicose alta puxa água pela urina, e a gordura queimada sem controle vira corpos cetônicos ácidos"),
 ("L3a", L, "3", None, "B4", "T2", "Poliúria, polidipsia e perda de peso: glicosúria → diurese osmótica → sede; catabolismo de gordura e músculo",
  "a glicose acima do limiar renal arrasta água, e sem insulina o corpo queima as reservas"),
 ("L3b", L, "3", None, "B3", "T1", "Fitas reagentes medem glicemia, glicosúria e cetonúria na hora, na UBS",
  "glicose e cetonas na urina mostram hiperglicemia acima do limiar e queima de gordura"),
 ("L3c", L, "3", None, "B8", "T1", "O adolescente abandona a insulina por vergonha diante dos amigos",
  "a doença ameaça a identidade do adolescente; sem tratar isso a adesão cai"),
 ("L3d", L, "3", None, "B7", "T1", "Impetigo que evolui para abscesso desencadeia a descompensação",
  "infecção libera hormônios de estresse que se opõem à insulina e aumentam a necessidade dela"),
 ("L3e", L, "3", None, "B4", "T1", "Náuseas, vômitos, dor abdominal, sonolência e respiração forte: cetoacidose",
  "as cetonas irritam o trato digestivo e a acidose estimula a ventilação"),
 ("L4a", L, "4", None, "B7", "T1", "Familiares com doenças autoimunes (tireoide, articulações) apontam para DM1 autoimune",
  "genes HLA de classe II que predispõem à autoimunidade são compartilhados na família"),
 ("L4b", L, "4", None, "B5", "T1", "Desidratação grave, PA 80 × 40, FC 128 e enchimento capilar lento: hipovolemia por diurese osmótica e vômitos",
  "a glicose na urina leva água e sódio, e o volume circulante cai até o choque"),
 ("L4c", L, "4", None, "B5", "T1", "Respiração de Kussmaul: compensação respiratória da acidose metabólica",
  "o H+ estimula quimiorreceptores e a ventilação profunda elimina CO2 para subir o pH"),
 ("L4d", L, "4", None, "B5", "T1", "Sonolência com Glasgow 13 na cetoacidose: acidose e hiperosmolaridade deprimem o sistema nervoso",
  "o neurônio perde água para o plasma hiperosmolar e funciona mal em pH baixo"),
 ("L4e", L, "4", None, "B8", "T1", "O médico culpa a mãe pela gravidade: falta de civilidade e consideração",
  "comunicar gravidade não exige culpar; a culpa assusta e afasta a família"),
 ("L5a", L, "5", None, "B4", "T1", "Glicemia 298, glicosúria e cetonúria no PS: cetoacidose diabética",
  "a tríade hiperglicemia, cetose e acidose define a cetoacidose"),
 ("L5b", L, "5", None, "B5", "T1", "Gasometria pH 7,01, HCO3 9, PaCO2 24, BE −15: acidose metabólica com compensação respiratória",
  "o bicarbonato foi consumido tamponando cetoácidos, e a PaCO2 baixa é a compensação"),
 ("L5c", L, "5", None, "B5", "T3", "Potássio sérico 6,5 com potássio corporal total baixo",
  "sem insulina e com acidose o K+ sai das células, enquanto a diurese osmótica o perde pela urina"),
 ("L5d", L, "5", None, "B5", "T1", "Creatinina 2,3 por lesão renal aguda pré-renal da desidratação",
  "a hipovolemia reduz a perfusão e a filtração; o rim está íntegro e recupera ao hidratar"),
 ("L5e", L, "5", None, "B7", "T1", "Leucocitose com 33% de bastões e PCR 82: infecção bacteriana",
  "desvio à esquerda indica medula liberando neutrófilos jovens contra bactéria"),
 ("L5f", L, "5", None, "B5", "T1", "Sódio 146: perdeu-se mais água que sódio",
  "a diurese osmótica elimina urina com menos sódio que o plasma"),
 ("L6a", L, "6", None, "B7", "T1", "A cultura do abscesso cresceu Streptococcus pyogenes",
  "o mesmo agente do impetigo invadiu mais fundo na pele"),
 ("L6b", L, "6", None, "B7", "T3", "Cegueira, amputação e diálise: complicações crônicas micro e macrovasculares",
  "anos de hiperglicemia lesam pequenos vasos de retina, rim e nervo e aceleram a aterosclerose"),
 ("L6c", L, "6", None, "B8", "T1", "Silêncio do adolescente diante das ameaças: negação e fechamento",
  "medo somado à vergonha faz o paciente fugir do tratamento"),
 ("L7a", L, "7", None, "B3", "T3", "DM1: destruição autoimune da célula beta e falta absoluta de insulina × DM2: resistência à insulina com falha relativa de secreção",
  "no DM1 não há hormônio; no DM2 há hormônio que age mal e uma célula beta que não compensa"),
 ("L7b", L, "7", None, "B3", "T5", "Diagnóstico: jejum ≥ 126 duas vezes, TOTG ≥ 200 em 2 h, casual ≥ 200 com sintomas, HbA1c ≥ 6,5%",
  "valores acima dos quais o risco de complicação sobe"),
 ("L7c", L, "7", None, "B3", "T1", "Diagnóstico precoce importa porque a hiperglicemia lesa vasos em silêncio",
  "a lesão microvascular avança antes dos sintomas"),
 ("L7d", L, "7", None, "B2", "T2", "Secreção de insulina: glicose entra por GLUT2, gera ATP, fecha canal de K-ATP, despolariza, abre Ca2+ e libera vesículas",
  "a célula beta mede a glicemia pelo próprio metabolismo da glicose"),
 ("L7e", L, "7", None, "B2", "T4", "Insulina anabólica (glicogênio, lipogênese, proteína) e anticatabólica (inibe lipólise, glicogenólise, gliconeogênese, proteólise)",
  "é o sinal de abundância: guarda e impede que se gaste reserva"),
 ("L7f", L, "7", None, "B2", "T4", "Contrarreguladores glucagon, adrenalina, cortisol e GH sobem a glicemia",
  "agem contra a insulina; sem ela, agem sem oposição"),
 ("L7g", L, "7", None, "B2", "T3", "Insulina endócrina (tecidos distantes) e parácrina na ilhota (inibe a célula alfa)",
  "a insulina local freia o glucagon, e sem ela o glucagon sobe"),
 ("L7h", L, "7", None, "B2", "T2", "Receptor de insulina tirosina-quinase → IRS → PI3K → Akt → GLUT4 na membrana",
  "a cascata leva os transportadores do estoque para a superfície"),
 ("L7i", L, "7", None, "B2", "T3", "Músculo e tecido adiposo dependem da insulina para captar glicose; cérebro, hemácia e fígado não",
  "os dependentes usam GLUT4 regulado; os independentes têm GLUT1, 2 e 3 sempre na membrana"),
 ("L7j", L, "7", None, "B3", "T1", "Diagnóstico de DM1 correto na UBS e no PS; células beta destruídas",
  "jovem, início abrupto, cetose e família autoimune"),
 ("L8a", L, "8", None, "B2", "T1", "GLUT4 em músculo, coração e adiposo, guardado em vesículas e levado à membrana pela insulina",
  "é por isso que esses tecidos param de captar glicose sem insulina"),
 ("L8b", L, "8", None, "B2", "T1", "GLUT2 de Km alto no fígado capta glicose em proporção à glicemia e não rouba glicose do cérebro no jejum",
  "baixa afinidade faz o fígado captar só quando a glicose está alta"),
 ("L8c", L, "8", None, "B4", "T1", "Glicosúria aparece quando a carga filtrada supera a reabsorção pelo SGLT2 (limiar ~180 mg/dL)",
  "os transportadores saturam e o excesso fica na urina"),
 ("L8d", L, "8", None, "B4", "T2", "Cetogênese: sem insulina, lipólise → ácidos graxos ao fígado → beta-oxidação com glucagon → acetoacetato e beta-hidroxibutirato",
  "a falta de insulina libera a gordura e o glucagon dirige o fígado à cetogênese"),
 ("L8e", L, "8", None, "B5", "T1", "Lesão renal pré-renal do caso: desidratação, não lesão do néfron",
  "a perfusão volta com a hidratação e a filtração se normaliza"),
 ("L8f", L, "8", None, "B5", "T1", "Urina clara e abundante apesar da desidratação: diurese osmótica pela glicosúria; plasma hiperosmolar",
  "a glicose no túbulo segura água na luz, mesmo com ADH alto"),
 ("L8g", L, "8", None, "B6", "T3", "DM2 não faz cetoacidose: insulina portal basta para frear a cetogênese; faz estado hiperosmolar",
  "pouca insulina freia a gordura, mas não segura a glicose"),
 ("L8h", L, "8", None, "B6", "T3", "Insulina plasmática: DM1 quase zero × DM2 alta no início e normal ou baixa depois",
  "no DM2 a célula beta compensa a resistência até se esgotar"),
 ("L9a", L, "9", None, "B7", "T1", "DM1 se associa a outras doenças autoimunes na família por HLA DR3/DR4",
  "os mesmos alelos de apresentação de antígeno predispõem a várias autoimunidades"),
 ("L9b", L, "9", None, "B7", "T1", "Infecção descompensa o diabetes: hormônios de estresse sobem glicose e cetonas; hiperglicemia piora a defesa",
  "ciclo vicioso entre infecção e descontrole metabólico"),
 ("L9c", L, "9", None, "B7", "T3", "Complicações microvasculares (retina, rim, nervo) × macrovasculares (coronária, cérebro, pés)",
  "pequenos vasos espessam a membrana basal; grandes vasos fazem aterosclerose"),
 ("L9d", L, "9", None, "B7", "T4", "Mecanismos moleculares: glicação (AGE), via do poliol, PKC e hexosamina",
  "o excesso de glicose dentro da célula gera estresse oxidativo e altera vasos"),
 ("L9e", L, "9", None, "B8", "T1", "Adesão pela medicina centrada na pessoa: explorar a experiência do adolescente e decidir junto",
  "o plano que considera a vida dele é o que ele segue"),
 ("L9f", L, "9", None, "B8", "T1", "Cuidados não farmacológicos: contagem de carboidratos e atividade física com atenção à hipoglicemia",
  "a dose de insulina acompanha o que se come e o exercício aumenta captação"),
 ("L9g", L, "9", None, "B8", "T1", "Artigo 23 do CEM: vedado tratar sem civilidade ou consideração",
  "a conduta do médico com a mãe fere esse artigo"),
 # relatório do grupo
 ("F2p2", A, F2 + ", p. 2", "F2", "B3", "T1", "Acantose nigricans e obesidade central são sinais de resistência à insulina no DM2",
  "insulina alta estimula crescimento da pele nas dobras"),
 ("F2p3", A, F2 + ", p. 3", "F2", "B3", "T1", "HbA1c reflete 2–3 meses de glicemia por glicação não enzimática da hemoglobina",
  "a hemácia vive cerca de 120 dias e acumula glicose ligada"),
 ("F2p6", A, F2 + ", p. 6", "F2", "B2", "T1", "Na ilhota a insulina age também de forma autócrina e parácrina, freando a célula alfa",
  "células vizinhas recebem a insulina antes da circulação"),
 ("F2p9", A, F2 + ", p. 9", "F2", "B2", "T1", "Akt leva as vesículas de GLUT4 à membrana",
  "é o elo entre o receptor e a captação de glicose"),
 ("F2p10", A, F2 + ", p. 10", "F2", "B4", "T1", "O limiar renal (glicose na urina) vem antes do transporte máximo porque os néfrons saturam em tempos diferentes",
  "alguns néfrons perdem glicose antes de outros"),
 ("F2p12", A, F2 + ", p. 12", "F2", "B5", "T1", "Proteinúria discreta funcional na hipovolemia",
  "a hipoperfusão altera a barreira sem doença glomerular"),
 ("F2p13", A, F2 + ", p. 13", "F2", "B5", "T1", "Correção do relatório: a urina clara do caso é diurese osmótica, não diabetes insípido",
  "no caso há glicosúria +4 e o ADH está alto pela desidratação"),
 ("F2p14", A, F2 + ", p. 14", "F2", "B6", "T1", "No DM2 a insulina na veia porta é alta o bastante para frear a oxidação de ácidos graxos no fígado",
  "a insulina chega primeiro ao fígado em concentração maior"),
 ("F2p15", A, F2 + ", p. 15", "F2", "B7", "T1", "HLA classe II e falha de tolerância a antígenos da célula beta no DM1",
  "linfócitos T destroem a célula beta"),
 ("F2p16", A, F2 + ", p. 16", "F2", "B7", "T1", "Abandono da insulina somado ao abscesso: lipólise e cetogênese sem freio",
  "sem insulina exógena e com hormônios de estresse, nada freia a lipólise"),
 ("F2p17", A, F2 + ", p. 17", "F2", "B7", "T1", "Retinopatia, nefropatia, neuropatia, pé diabético e infecções",
  "lista as complicações que o médico citou"),
 ("F2p18", A, F2 + ", p. 18", "F2", "B7", "T1", "PKC e hexosamina aumentam permeabilidade e fibrose; todas geram espécies reativas de oxigênio",
  "estresse oxidativo é o denominador comum"),
 ("F2p19", A, F2 + ", p. 19", "F2", "B8", "T1", "Contagem de carboidratos e exercício com risco de hipoglicemia",
  "autonomia do paciente no controle"),
 ("F2p20", A, F2 + ", p. 20", "F2", "B8", "T1", "Culpar a mãe fere o Art. 23 do CEM",
  "informar a gravidade é dever, mas sem julgar nem culpar a família"),
 # slides do grupo (figuras)
 ("F3p3", A, F3 + ", p. 3", "F3", "B3", "T6", "Tabela DM1 × DM2 e foto de acantose nigricans",
  "resume o contraste dos dois tipos"),
 ("F3p4", A, F3 + ", p. 4", "F3", "B2", "T6", "Ilhota de Langerhans: beta (insulina), alfa (glucagon), delta (somatostatina)",
  "a ilhota é o órgão que mede a glicemia"),
 ("F3p5", A, F3 + ", p. 5", "F3", "B7", "T6", "DM1: linfócitos e citocinas destroem a célula beta",
  "esquema da destruição autoimune"),
 ("F3p6", A, F3 + ", p. 6", "F3", "B3", "T6", "Obesidade → inflamação do adiposo → resistência à insulina no músculo (Lehninger)",
  "explica a origem da resistência no DM2"),
]
LIVRO = [
 ("LV1", LV, "Robbins p. 1151", None, "B4", "T4", "Tríade poliúria, polidipsia e polifagia: diurese osmótica, sede por hiperosmolaridade e balanço energético negativo",
  "cada sinal clássico é consequência direta da falta de insulina"),
 ("LV2", LV, "Robbins p. 1151", None, "B4", "T1", "Corpos cetônicos acetoacetato e beta-hidroxibutirato; a desidratação impede excretá-los e precipita a acidose",
  "a oliguria da hipovolemia retém os cetoácidos"),
 ("LV3", LV, "Robbins p. 1152", None, "B4", "T6", "Esquema das consequências metabólicas da deficiência de insulina em adiposo, músculo, fígado e rim",
  "adiposo libera gordura, músculo para de captar, fígado faz glicose e cetonas, rim perde glicose"),
 ("LV4", LV, "Robbins p. 1143", None, "B3", "T3", "DM1: insulite e autoanticorpos (anti-GAD) × DM2: amiloide na ilhota, sem autoanticorpos",
  "patologia da ilhota separa os dois tipos"),
 ("LV5", LV, "Robbins p. 1147", None, "B7", "T1", "Microangiopatia diabética: espessamento difuso da membrana basal dos capilares",
  "é a lesão comum de retina, rim e nervo"),
]
itens = []
for t in I + LIVRO:
    rid, fonte, ref, arq, bloco, tipo, saber, porque = t
    it = {"id": rid, "fonte": fonte, "ref": ref, "bloco": bloco, "saber": saber, "tipo": tipo, "fora": "", "porque": porque}
    if arq:
        it["arquivo"] = arq
    itens.append(it)
REP = "repete com as mesmas palavras a resposta já listada pela pergunta do caso"
F2_SEM = {"1": REP + " 1a (L7a)", "4": REP + " 2a e 2b (L7d, L7e)", "5": REP + " 2c (L7f)", "7": REP + " 2f e 3 (L7i, L7j)",
          "8": REP + " 3 e 4a (L7j, L8a)", "11": REP + " 5 e 6a (L5b, L8e)", "21": "só referências", "22": "só referências"}
F3_SEM = {str(i): "repete o relatório do grupo (F2) na mesma pergunta" for i in range(1, 45) if i not in (3, 4, 5, 6)}
for i in (10, 17, 20, 24, 26, 30, 33, 36, 39, 42, 44):
    F3_SEM[str(i)] = "só referências bibliográficas"
F3_SEM["1"] = "capa com nomes do grupo"
d = {"versao": 2, "revisao_feedback": 1,
     "o_que_a_aula_ensina": ("O caso 05 ensina a insuficiência metabólica pela falta de insulina: como a célula beta secreta insulina e o que ela faz (anabolismo, "
                             "anticatabolismo, GLUT4), o contraste DM1 × DM2, e a cetoacidose como sequência de mecanismos (hiperglicemia → glicosúria → "
                             "diurese osmótica → desidratação; lipólise → cetogênese → acidose → Kussmaul; potássio sérico alto com total baixo; lesão renal "
                             "pré-renal). Os eixos comparativos são DM1 × DM2, cetoacidose × estado hiperosmolar, tecidos dependentes × independentes de insulina, "
                             "potássio sérico × corporal e complicações micro × macrovasculares."),
     "onde_se_encaixa": "Quinto caso do módulo Grandes Insuficiências (DIC I, UC21, 1º semestre de 2026); usa metabolismo e hormônios da UC01/UC02 e o rim do Caso 03.",
     "o_que_lembrar": ("Que a falta de insulina faz o corpo agir como em jejum extremo com glicose alta: a glicose sai pela urina levando água, a gordura vira cetoácido, "
                       "e cada achado do paciente (sede, desidratação, Kussmaul, potássio alto, creatinina alta) é um elo dessa cadeia; e que o DM2 raramente faz "
                       "cetoacidose porque um pouco de insulina basta para frear a cetogênese."),
     "clinica_e_tema": True, "motivo_clinica": "UC21 é discussão de caso clínico: o diabetes descompensado é o tema; conduta só quando explica o mecanismo (F-20261120-CLAUDE-15).",
     "blocos": BLOCOS, "itens": itens,
     "laminas_sem_conteudo": {"10": "só bibliografia"},
     "paginas_sem_conteudo": {"F2": F2_SEM, "F3": F3_SEM},
     "trechos": {}}
(R / "lista.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(itens), "itens")
