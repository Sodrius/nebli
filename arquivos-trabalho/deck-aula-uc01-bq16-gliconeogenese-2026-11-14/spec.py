# Especificação — 16 Gliconeogênese (UC01 P3, Bioquímica; 51 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
# Integração básico-clínica (deficiência de G6Pase): só o mecanismo bioquímico; nenhum card clínico (F-20261113-CLAUDE-09).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-bq16g-20261114a"
SHORT = "bq16g"  # "bq16" já é prefixo de ordem da UC03 Bioquímica 16
LESSON = "2026-uc01-bioquimica-16-gliconeogenese"
DECK = "NEBLI::UC01::P3::Bioquímica::16 Gliconeogênese"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 14/11/2026"
_FIG = (5, 8, 9, 12, 14, 15, 16, 18, 20, 23, 29, 30, 31, 33, 36, 37, 38, 39, 40, 43, 44, 45)
MEDIA = {f"bq16g-s{n}.png": f"img/bq16g-s{n}.png" for n in _FIG}
IMG = lambda n: f'<img src="bq16g-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (14/11/2026): seções inteiras do tema (busca/secoes: First Aid Gluconeogenesis irreversible enzymes, Pyruvate metabolism, "
         "Glycolysis regulation, Fasting and starvation, Ethanol metabolism; B&B Gluconeogenesis e Ethanol; Bootcamp Gluconeogenesis pathway e substrates; "
         "Physeo; Sketchy; NinjaNerd; OME; DirtyMedicine; Pixorize; Cahill/Cori); palavra-chave em AnKing e Referências Externas (busca/anking.txt, 27 consultas, "
         "MCAT incluído); significado em todos os acervos e no NEBLI vivo (busca/semantica.jsonl, 10 consultas). ")
_CLIN = 'clínica (doença, deficiência, sinal, intoxicação ou tratamento): Bioquímica sem clínica por enquanto (F-20261113-CLAUDE-09)'
_BQ17 = 'a corrida UC01 BQ17 Krebs (plano pronto, ainda não instalada) copia esta nota; associar por sh() à cópia viva quando a 17 for instalada'
EXCLUIDOS = ([(n, _CLIN) for n in (1474253780893, 1474253784387, 1474253789802, 1474253793186, 1474253802907, 1474253806097, 1474253809471, 1474253899159,
                                   1488248231852, 1474254065682, 1476154196909, 1474254074858, 1545316079738, 1581190590300, 1462061181462, 1462913162803,
                                   1462913170662, 1462913225002, 1462913238244, 1476583663367, 1476583668245, 1476583672286, 1474165469658, 1474165495183,
                                   1476660917270, 1476660930924, 1568310379729, 1568310562584, 1568310607895, 1568310653748, 1486522822101, 1486522828840,
                                   1524164649491, 1539448229431, 1474253845687, 1474253842437)]
             + [(1474253918609, 'cópia NEBLI viva da BQ17 (1794625916624) entra por sh'), (1474253924220, 'cópia NEBLI viva da BQ17 (1794625916974) entra por sh'), (1476502597826, 'cópia NEBLI viva da BQ17 (1794625915102) entra por sh'),
                (1474253931216, 'acetil-CoA ativador obrigatório da PC: cópia NEBLI viva da UC03 (1791729318263) entra por sh'),
                (1474253934255, 'mesmo fato da nota viva 1791729318263 (acetil-CoA ativa a PC)'),
                (1556648136981, 'mesmo fato da nota viva 1791729318263 (acetil-CoA ativa a conversão de piruvato a PEP)'),
                (1474253942408, 'lâmina 16 mostra só a rota do malato; "lançadeira malato-aspartato" é da 18 e o fato está no autoral malato-sai'),
                (1556644847505, 'mesma enzima e reação do 1474253964425 (FBPase-1)'), (1556647257519, 'mesma enzima e reação do 1474253990056 (G6Pase), e o verso diz "só no fígado" (rim também tem)'),
                (1556644640648, 'só "requer H2O": a hidrólise já está nos autorais fbpase-hidrolise e g6pase-figado'),
                (1556644102293, 'definição sem processo (pyruvic acid → glucose), coberta pelo organizador de precursores'), (1556896805842, 'idem 1556644102293'),
                (1556561447404, 'glicólise × gliconeogênese só por nome do processo, sem critério'),
                (1556897784779, 'lacuna longa ("existing glucose and glycogen stores are depleted"); o fato está no autoral glicogenio-8h'),
                (1556897124149, 'mesmo fato da nota viva 1791647353070 (fígado, rim, intestino)'),
                (1474253912958, 'cópia NEBLI viva da UC03 (1791647348245) entra por sh'), (1474253910254, 'cópia NEBLI viva da UC03 (1791647353070) entra por sh'),
                (1474253975760, 'cópia viva 1791647348120 entra por sh'), (1474253994282, 'cópia viva 1791647348371 entra por sh'),
                (1476660981762, 'cópia viva 1791647351570 entra por sh'), (1476660990515, 'cópia viva 1791647351746 entra por sh'),
                (1476660996263, 'mesmo fato da nota viva 1791647351746 (Cori regenera NAD+)'),
                (1474253990056, 'resposta visível na frente (glucose); a G6Pase está em desvios e g6pase-figado'), (1474253997005, 'lacuna de 4 palavras (β-oxidation of fatty acids); o fato está no verso de pc-jejum'),
                (1476652222871, 'verso clínico (cetoacidose e esteatose); o NADH alto da lâmina 49 está em etanol-substrato e oaa-malato'),
                (1472426425105, 'alternativas "ketogenic or glucogenic" na frente entregam a resposta (MODELOS B5)'),
                (1474253936950, 'fundido no organizador compartimentos (PC na matriz)'), (1474253959401, 'fundido no organizador compartimentos (PEPCK no citosol)'),
                (1474253982086, 'fundido no organizador compartimentos (FBPase-1 no citosol)'), (1474254009294, 'compartimento da ADH no verso de adh (mesma resposta "Cytosol" de outro card)'),
                (1474254018701, 'compartimento da ALDH no verso de adh'), (1502927648775, 'fonte só Step 2 (Only_Step_2); a alanina como principal aminoácido está no organizador precursores e no glicose-alanina'),
                (1476502582683, 'diverge da aula: lâmina 4 e Marzzoco dão ~8 h para o glicogênio deixar de bastar (o AnKing diz 12–18 h para esgotar); os dois números ficam no verso de glicogenio-8h'),
                (1476241270228, 'lado muscular do ciclo já na nota viva 1791647348620 e no autoral glicose-alanina'),
                (1476241362175, 'mesmo fato da nota viva 1791729321990 (alanina leva NH3 do músculo)'),
                (1476241303279, 'glutamato → ciclo da ureia: outra aula (aminoácidos); a ureia está no verso de glicose-alanina'),
                (1474254057768, 'não dado na aula: isoformas de aldeído desidrogenase (Fred Q10 fora)'),
                (1474254001079, 'fígado como órgão do etanol: dito nos cards das duas desidrogenases; trivial'),
                (1474254023183, 'outra via do etanol (catalase do peroxissomo) não dada na aula'), (1474254027249, 'CYP2E1 não dado na aula'),
                (1474254039590, 'cinética de ordem zero da ADH: aula 20 Enzimas I (nota viva 1794621332213)'),
                (1476651936610, 'DHAP → glicerol 3-fosfato e esteatose pelo etanol: lâmina não fala de triglicerídios'),
                (1476312266989, 'ativadores obrigatórios incluindo CPS I (ciclo da ureia): só a parte da PC é da aula, já na nota viva 1791729318263'),
                (1476312271043, 'idem 1476312266989 (gliconeogênese e ciclo da ureia)'),
                (1474164778388, 'PFK-2 ativada por insulina: já na nota viva 1791729318014'), (1474164781489, 'PFK-2 inibida por glucagon: já na nota viva 1791647347621'),
                (1462131831506, 'cópia viva 1791729320636 (glucagon e lipólise) não entra: a aula não trata síntese de ácidos graxos'),
                (1475982732554, 'lipase hormônio-sensível: aula de lipídios; o glicerol do triglicerídio está no organizador precursores'),
                (1476328373332, 'VOMIT/propionil-CoA a partir de aminoácidos: aula de aminoácidos; o ácido graxo ímpar está no 1476502597826'),
                (1476328373333, 'idem 1476328373332'), (1476328378328, 'propionil-CoA carboxilase: aula de aminoácidos/lipídios'),
                (1560053187128, 'corpos cetônicos e lacunas com "..."; o fato leucina/lisina está na nota viva 1791729322363')])
FORA_DO_RECORTE = []
A_ = "A-bq16g"
LAC_ = ("busquei nas seções inteiras do tema (First Aid Gluconeogenesis irreversible enzymes, Pyruvate metabolism, Glycolysis regulation, Fasting; B&B Gluconeogenesis; "
        "Bootcamp Gluconeogenesis pathway e substrates; Physeo; Sketchy; NinjaNerd; OME; DirtyMedicine; Pixorize; Cahill/Cori; Ethanol), por palavra (gluconeogenesis, "
        "pyruvate carboxylase, carboxykinase, PEPCK, fructose-1,6-bisphosphatase, glucose-6-phosphatase, fructose 2,6, PFK-2, Cori, Cahill, alanine aminotransferase, glycerol "
        "kinase, glucogenic, malate dehydrogenase, futile, ethanol NADH, biotin, pyruvate kinase, oxaloacetate; MCAT incluído), por significado e no NEBLI vivo; "
        "nenhum card cobra esta relação do item")
M = 'AnKing-MCAT'

CARDS = [
 # B1 — por que manter a glicemia
 sh(1794623082678, 'azul', A_, 'cérebro sem reserva queima glicose do sangue', 2, "lâmina 2 (NEBLI UC01 BQ27)", itens=['L2', 'F3-11']),
 au('cerebro-120g', 'The <b>brain</b> burns about {{c1::120}} g of glucose a day, more than half of all the glucose stored as glycogen in liver and muscle',
    'A-aula', A_, 'cérebro 120 g/dia', 2, "lâmina 2; Marzzoco 14.1",
    extra='Red blood cells add about 30 g a day.<br>So between meals, in fasting or after hard exercise, glycogen soon runs out and glucose must be made.', itens=['L2', 'LIV-1'], lacuna=LAC_),
 sh(1791647354920, 'verde', A_, 'prioridade: glicose para cérebro e hemácias', 3, "lâmina 3 (NEBLI UC03 Integração I)", itens=['L3', 'F3-11']),
 sh(1791729320888, 'azul', A_, 'tecidos que dependem de glicose', 3, "lâmina 3 (NEBLI UC03 Integração II)", itens=['L3']),
 sh(1791647353420, 'azul', A_, 'hemácia sem mitocôndria faz lactato', 3, "lâminas 3 e 9 (NEBLI UC03 Integração I)", itens=['L3', 'L9']),
 au('rim-cortex', 'In the <b>kidney</b>, gluconeogenesis takes place only in the {{c1::cortex}} (proximal tubules)',
    'R-detalhe', A_, 'córtex renal faz, medula consome', 4, "lâmina 4; Marzzoco 14.1 nota",
    extra='The renal medulla burns glucose to lactate, so it is on the list of glucose-dependent tissues.<br>The liver makes most of the glucose; the kidney adds more in long fasting.', itens=['LIV-3', 'L4', 'L3'], lacuna=LAC_),
 sh(1791647345743, 'azul', A_, 'glicogênio hepático mantém a glicemia', 4, "lâmina 4 (NEBLI UC03 Integração I)", itens=['L4']),
 sh(1791647354421, 'verde', A_, 'entre refeições: glicogenólise hepática', 4, "lâmina 4; Exercícios III (NEBLI UC03/BQ27)", itens=['L4', 'F65-1']),
 au('glicogenio-8h', '<b>Liver glycogen</b> keeps blood glucose up between meals but is not enough beyond about {{c1::8}} hours of fasting, when gluconeogenesis takes over',
    'V-prova', A_, 'glicogênio basta ~8 h', 4, "lâmina 4; resumo P2; Marzzoco 14.1",
    extra='Its share falls after about 8 h, and it is fully used up in 12 to 18 h.<br>Gluconeogenesis also covers the overnight fast.', itens=['L4', 'LIV-1', 'F43-1', 'F65-1'], lacuna=LAC_),
 sh(1791647354671, 'verde', A_, 'jejum de 1–3 dias: gliconeogênese hepática', 5, "lâminas 5 e 6; Exercícios III (NEBLI UC03/BQ27)", itens=['L5', 'L6', 'F65-1']),
 au('fases-glicose', 'After a meal, <b>blood glucose</b> comes first from the gut, then from liver glycogen, and from about the second day mainly from {{c1::gluconeogenesis}}',
    'A-aula', A_, 'fases da origem da glicose', 5, "lâminas 5 e 6",
    extra='Glycogen peaks in the first hours and fades within a day.<br>In long fasting the brain shifts part of its fuel to ketone bodies.<br><br>' + IMG(5), itens=['L5', 'L6', 'F65-1'], lacuna=LAC_),
 sh(1791647352896, 'azul', A_, 'após 3 dias o cérebro usa corpos cetônicos', 6, "lâmina 6 (NEBLI UC03 Integração I)", itens=['L6']),
 sh(1791647353070, 'azul', A_, 'fígado, rim e intestino', 7, "lâminas 4 e 7 (NEBLI UC03 Integração I)", itens=['L7', 'L4']),
 au('precursores', ORG('<b>Gluconeogenic precursors</b> reaching the liver, by origin:<br><br>- muscle in intense effort and red blood cells: {{c1::lactate}}<br>- muscle protein in fasting: {{c1::alanine}}<br>- triglycerides of adipose tissue: {{c1::glycerol}}'),
    'V-pilar', A_, 'três precursores e origem', 8, "lâminas 8–10; resumo P2; Fred Q2",
    extra='None of them is a carbohydrate, which defines gluconeogenesis.<br>Glutamine is the other amino acid carrier.<br><br>' + IMG(9), itens=['L8', 'L9', 'L10', 'L11', 'F43-1', 'F3-2'], organizador=True, lacuna=LAC_),
 sh(1791647345871, 'azul', A_, 'proteína muscular → aminoácidos → glicose', 8, "lâmina 8; Marzzoco 14.4 (NEBLI UC03 Integração I)", itens=['L8', 'LIV-5']),
 sh(1791647350421, 'azul', A_, 'glicerol do triglicerídio → glicose', 8, "lâminas 8 e 10 (NEBLI UC03/BQ27)", itens=['L8', 'L10']),
 sh(1791054011246, 'verde', A_, 'glucagon aumenta glicogenólise e gliconeogênese', 9, "lâmina 9; resumo P2 (NEBLI UC03 Ação hormonal)", itens=['L9', 'F44-4']),
 # B2 — definição, glicerol, os três passos irreversíveis
 au('glicerol-dhap', '<b>Glycerol</b> enters gluconeogenesis as {{c1::dihydroxyacetone phosphate}}: glycerol kinase makes glycerol 3-phosphate, which glycerol 3-phosphate dehydrogenase oxidizes',
    'A-aula', A_, 'glicerol entra como triose', 11, "lâmina 11; resumo P2 completo; Marzzoco 14.2",
    extra='So glycerol skips pyruvate carboxylase and PEPCK and needs only the last two bypasses.', itens=['F44-1', 'L11', 'L10'], lacuna=LAC_),
 sh(1791729321388, 'azul', A_, 'glicerol quinase', 11, "lâmina 11; q-0313 (NEBLI UC03 Integração II)", itens=['F44-1', 'Q0313', 'Q0389']),
 au('desvios', ORG('<b>Gluconeogenesis</b> bypasses the irreversible steps of glycolysis:<br><br>- pyruvate kinase: {{c1::pyruvate carboxylase}}, then {{c1::PEP carboxykinase}}<br>- phosphofructokinase-1: {{c1::fructose 1,6-bisphosphatase}}<br>- hexokinase: {{c1::glucose 6-phosphatase}}'),
    'V-pilar', A_, 'os quatro desvios', 12, "lâminas 12, 13, 25, 28; q-0310; resumo P2",
    extra='The other seven reactions run backward with the same glycolytic enzymes.<br>PEP is phosphoenolpyruvate.<br><br>' + IMG(12),
    itens=['L12', 'L13', 'L25', 'L28', 'L7', 'Q0310', 'Q0386', 'F43-2', 'F62-1'], organizador=True, lacuna=LAC_),
 au('reversiveis', ORG('<b>Gluconeogenesis</b> from PEP to glucose 6-phosphate runs these glycolytic enzymes backward:<br><br>- PEP to 2-phosphoglycerate: {{c1::enolase}}<br>- 3-phosphoglycerate to 1,3-bisphosphoglycerate, spending ATP: {{c1::phosphoglycerate kinase}}<br>- two trioses to fructose 1,6-bisphosphate: {{c1::aldolase}}<br>- fructose 6-phosphate to glucose 6-phosphate: {{c1::phosphoglucose isomerase}}'),
    'V-pilar', A_, 'reações reversíveis na ordem', 12, "lâminas 12 e 30; q-0310, q-0386",
    extra='Phosphoglycerate mutase, glyceraldehyde 3-phosphate dehydrogenase (spending NADH) and triose phosphate isomerase also run backward.<br>Only the bypasses are specific to gluconeogenesis.<br><br>' + IMG(12), itens=['Q0310', 'Q0386', 'L12', 'L30'], organizador=True, lacuna=LAC_),
 sh(1794624645002, 'azul', A_, 'três passos irreversíveis da glicólise', 13, "lâmina 13 (NEBLI UC01 BQ28)", itens=['L13']),
 ak('pc-pepck-pk', 1556648653751, 'A-aula', A_, 'PC + PEPCK contornam a piruvato quinase', 13, "lâminas 13 e 15", origin=M, itens=['L13', 'L15']),
 sh(1794624640503, 'azul', A_, 'piruvato precisa virar oxaloacetato antes do PEP', 15, "lâmina 15 (NEBLI UC01 BQ28)", itens=['L15', 'L13']),
 au('deltag', '<b>Gluconeogenesis</b> reuses the glycolytic steps whose actual ΔG in the cell is near {{c1::zero}} and replaces the three with large negative ΔG',
    'A-aula', A_, 'por que trocar só três reações', 14, "lâmina 14",
    extra='In red blood cells they are −33 (hexokinase), −22 (phosphofructokinase-1) and −17 kJ/mol (pyruvate kinase).<br>Run backward they would be just as unfavorable.<br><br>' + IMG(14),
    itens=['L14', 'L12'], lacuna=LAC_),
 # B3 — desvio 1: piruvato → PEP
 au('compartimentos', ORG('<b>Gluconeogenic enzymes</b> by compartment:<br><br>- pyruvate carboxylase: {{c1::mitochondrial matrix}}<br>- PEPCK and fructose 1,6-bisphosphatase: {{c1::cytosol}}<br>- glucose 6-phosphatase: {{c1::endoplasmic reticulum}}'),
    'A-aula', A_, 'onde fica cada enzima', 16, "lâminas 15, 16 e 29; Fred Q1 resolvida (Exercícios V)",
    extra='So pyruvate must enter the mitochondrion, and oxaloacetate must leave it, before PEP is made.<br>Humans also have a mitochondrial PEPCK, used when lactate is the precursor.', itens=['F3-1', 'L16', 'L15'], organizador=True, lacuna=LAC_),
 au('malato-sai', 'When <b>pyruvate</b> comes from alanine, oxaloacetate made in the matrix leaves the mitochondrion as {{c1::malate}}, which is oxidized back to oxaloacetate in the cytosol',
    'V-pilar', A_, 'oxaloacetato sai como malato', 16, "lâminas 16, 21, 22; q-0310; resumo P2",
    extra='The inner membrane has no oxaloacetate carrier.<br>Malate dehydrogenase is reversible, so it serves the Krebs cycle and gluconeogenesis.<br><br>' + IMG(16),
    itens=['L16', 'L21', 'L22', 'Q0310', 'F43-2'], lacuna=LAC_),
 sh(1794625916624, 'verde', A_, 'PC: piruvato → oxaloacetato', 17, "lâmina 17 (NEBLI UC01 BQ17)", itens=['L17']),
 sh(1794625916974, 'azul', A_, 'PC requer ATP, biotina e CO2', 18, "lâmina 18 (NEBLI UC01 BQ17)", itens=['L18', 'F44-6']),
 sh(1794625912927, 'azul', A_, 'MDH com ΔG°\' +29,7 corre se o produto é retirado', 22, "lâmina 22 (NEBLI UC01 BQ17)", itens=['L22']),
 ak('pc-pepck', 1556644103611, 'V-pilar', A_, 'as duas enzimas do desvio 1', 17, "lâminas 17 e 18", origin=M, itens=['L17', 'L18', 'L16']),
 ak('pc-biotina', 1476583642059, 'A-aula', A_, 'biotina da PC', 18, "lâmina 18; resumo P2 completo; Fred Q1", itens=['L18', 'F44-6', 'F67-1', 'F3-1']),
 au('pc-reacao', '<b>Pyruvate carboxylase</b> spends one ATP to carboxylate its bound {{c1::biotin}}, which then hands the CO2 to pyruvate, giving oxaloacetate',
    'A-aula', A_, 'mecanismo da PC', 18, "lâminas 17 e 18; Marzzoco 14.2",
    extra='Pyruvate + HCO3- + ATP → oxaloacetate + ADP + Pi.<br>NAD+, from niacin, is the other vitamin coenzyme the pathway uses.<br><br>' + IMG(18),
    itens=['L17', 'L18', 'LIV-9', 'F3-1', 'F67-1'], lacuna=LAC_),
 sh(1794621309143, 'azul', A_, 'biotina carrega CO2', 18, "lâmina 18; Marzzoco 14.2 (NEBLI UC01 BQ20)", itens=['LIV-9']),
 sh(1791729318263, 'verde', A_, 'acetil-CoA ativador obrigatório da PC', 18, "P2 turma 93 Q2; caderno P2 Q124 (NEBLI UC03 Integração II)", itens=['F45-1', 'F12-3', 'L17']),
 au('pc-jejum', '<b>Pyruvate</b> in the liver has two fates: {{c1::pyruvate dehydrogenase}} makes acetyl-CoA for oxidation, whereas pyruvate carboxylase makes oxaloacetate for gluconeogenesis',
    'V-prova', A_, 'dois destinos do piruvato (PDH × PC)', 18, "P2 turma 93 Q2; resumo P2 completo; P1 2020; Liao",
    extra='In fasting, acetyl-CoA from fatty acid oxidation inhibits the dehydrogenase and activates the carboxylase, so pyruvate goes to glucose.<br>Acetyl-CoA itself cannot become glucose.', itens=['F45-1', 'F44-7', 'F12-3', 'F62-3', 'LIV-4'], lacuna=LAC_),
 sh(1791729321263, 'azul', A_, 'acetil-CoA da β-oxidação inibe a PDH', 18, "resumo P2 completo (NEBLI UC03 Integração II)", itens=['F44-7']),
 ak('pepck', 1474253948494, 'V-pilar', A_, 'PEPCK: oxaloacetato → PEP', 19, "lâminas 18 e 19", itens=['L18', 'L19']),
 ak('pepck-gtp', 1474253953162, 'A-aula', A_, 'PEPCK usa GTP', 19, "lâminas 19 e 24", itens=['L19', 'L18']),
 au('pepck-descarboxila', 'In <b>PEP carboxykinase</b>, the {{c1::decarboxylation}} of oxaloacetate leaves an enolate whose oxygen attacks the phosphate of GTP, so GTP pays for the high-energy PEP',
    'A-aula', A_, 'mecanismo da PEPCK', 20, "lâminas 19 e 20",
    extra='The CO2 that leaves is the one pyruvate carboxylase added, so no carbon is kept.<br><br>' + IMG(20), itens=['L20', 'L19'], lacuna=LAC_),
 au('nadh-citosol', '<b>Oxaloacetate</b> leaves the matrix as malate because the cytosol is poor in reducing power, and reoxidizing that malate supplies the cytosolic reductant used by {{c1::glyceraldehyde 3-phosphate dehydrogenase}}',
    'A-aula', A_, 'lógica da rota do malato', 23, "lâminas 22 e 23",
    extra='Cytosolic NADH/NAD+ is about 8 × 10⁻⁴, five times lower than in the matrix.<br>That dehydrogenase runs backward in gluconeogenesis and spends NADH.<br><br>' + IMG(23),
    itens=['L23', 'L22', 'L16'], lacuna=LAC_),
 au('lactato-curto', 'From <b>lactate</b> the route to PEP is shorter: the lactate dehydrogenase step already supplies cytosolic NADH, so oxaloacetate becomes PEP right inside the {{c1::mitochondrion}} and does not leave as malate',
    'A-aula', A_, 'rota do lactato', 24, "lâminas 15 e 24",
    extra='A mitochondrial PEPCK makes the PEP, which is then exported.<br><br>' + IMG(15), itens=['L24', 'L15', 'Q0316'], lacuna=LAC_),
 # B4 — desvios 2 e 3, soma e custo
 ak('fbpase', 1474253964425, 'V-pilar', A_, 'FBPase-1: frutose 1,6-bisfosfato → frutose 6-fosfato', 26, "lâminas 25 e 26", itens=['L26', 'L25']),
 au('fbpase-hidrolise', '<b>Phosphofructokinase-1</b> adds the C1 phosphate using ATP, while fructose 1,6-bisphosphatase removes it by {{c1::hydrolysis}}, releasing Pi instead of remaking ATP',
    'A-aula', A_, 'FBPase-1 hidrolisa', 27, "lâminas 26 e 27; resumo P2",
    extra='The same holds for glucose 6-phosphatase opposite hexokinase.<br>Hydrolysis is strongly exergonic, so the bypass is irreversible too.', itens=['L27', 'L26', 'F43-2'], lacuna=LAC_),
 ak('fbpase-limitante', 1474253986881, 'A-aula', A_, 'FBPase-1 limitante', 26, "lâminas 26 e 34", itens=['L26', 'L34']),
 ak('reguladoras-gng', 1556647293474, 'A-aula', A_, 'PC e FBPase-1 reguladoras', 26, "lâminas 13, 26 e 36", origin=M, itens=['L13', 'L26', 'L36']),
 sh(1791647348371, 'azul', A_, 'G6Pase no retículo endoplasmático', 29, "lâmina 29; Fred Q1; resumo P2 completo; Liao (NEBLI UC03 Integração I)", itens=['L29', 'F44-2', 'F62-2', 'F3-1']),
 au('g6pase-figado', 'Only <b>liver and kidney</b> can export the glucose they make, because glycogenolysis and gluconeogenesis both end in glucose 6-phosphate and only they have {{c1::glucose 6-phosphatase}}',
    'V-pilar', A_, 'G6Pase só fígado e rim', 29, "lâmina 29; caderno P2 Q3; resumo P2 completo; Marzzoco 14.2",
    extra='Glucose 6-phosphate cannot cross the plasma membrane; free glucose leaves by GLUT2.<br><br>' + IMG(29), itens=['L29', 'F47-1', 'F44-2', 'F12-2'], lacuna=LAC_),
 sh(1791647348245, 'verde', A_, 'músculo sem G6Pase', 29, "P1 2020; P2 turma 93 Q6c; Fred Q6 (NEBLI UC03 Integração I)", itens=['F12-1', 'F44-3', 'F45-2', 'F67-3', 'F3-6']),
 au('g6pase-translocase', '<b>Glucose 6-phosphatase</b> has its active site inside the {{c1::lumen}} of the endoplasmic reticulum, so glucose 6-phosphate must first enter through a translocase',
    'R-detalhe', A_, 'translocase de G6P', 29, "caso G6Pase (tipos Ia e Ib); resumo P2 completo",
    extra='So either the enzyme or the carrier missing blocks the last step.<br>Glucose and Pi then return to the cytosol.', itens=['F73-4'], lacuna=LAC_),
 au('g6p-acumula', 'Without <b>glucose 6-phosphatase</b>, glucose 6-phosphate from glycogen and gluconeogenesis cannot leave the liver, so it spills into glycolysis, ending as {{c1::lactate}}, and into the {{c2::pentose phosphate}} pathway',
    'A-aula', A_, 'destino da G6P sem G6Pase', 29, "integração básico-clínica (só mecanismo); P1 2020 Ex8",
    extra='Lactate cannot be turned back into glucose, since every route ends at the missing step.<br>The extra ribose 5-phosphate feeds purine synthesis.', itens=['F73-1', 'F73-2', 'F73-3', 'F12-2'], lacuna=LAC_),
 au('soma-piruvato', 'From <b>two pyruvates</b>, gluconeogenesis spends {{c1::6}} ATP equivalents and {{c2::2}} NADH per glucose',
    'V-prova', A_, 'custo a partir de piruvato', 30, "lâmina 30; q-0319, q-0393, q-0403; resumo P2",
    extra='2 ATP at pyruvate carboxylase, 2 GTP at PEPCK, 2 ATP at phosphoglycerate kinase.<br>The NADH is spent by glyceraldehyde 3-phosphate dehydrogenase.<br>Glycolysis gained only 2 ATP.<br><br>' + IMG(30),
    itens=['L30', 'Q0319', 'Q0393', 'Q0403', 'F43-3', 'Q0310', 'F59-1'], lacuna=LAC_),
 au('soma-lactato', 'From <b>two lactates</b>, gluconeogenesis spends {{c2::6}} ATP equivalents but a net {{c1::zero}} NADH',
    'V-prova', A_, 'custo a partir de lactato', 30, "q-0316, q-0391, q-0396; Fred Q3",
    extra='Lactate dehydrogenase makes the 2 NADH that glyceraldehyde 3-phosphate dehydrogenase spends.<br>Overall: 2 lactate + 4 ATP + 2 GTP → glucose.', itens=['Q0316', 'Q0391', 'Q0396', 'F3-3', 'L24', 'F59-1'], lacuna=LAC_),
 au('soma-glicerol', 'From <b>glycerol</b>, gluconeogenesis spends only {{c1::1}} ATP per glycerol, at glycerol kinase, because glycerol enters as a triose phosphate',
    'V-prova', A_, 'custo a partir de glicerol', 30, "q-0313, q-0389; resumo P2; Marzzoco 14.3",
    extra='Two glycerols make one glucose, so 2 ATP per glucose, and 4 glycerols spend 4 ATP.<br>Its oxidation to dihydroxyacetone phosphate even yields NADH.', itens=['Q0313', 'Q0389', 'F43-3', 'F44-1', 'F59-1'], lacuna=LAC_),
 sh(1794547301056, 'azul', A_, 'hemácia: 19 glicoses', 30, "q-0394 (NEBLI UC01 BQ18)", itens=['Q0394']),
 # B5 — aminoácidos glicogênicos, acetil-CoA
 au('aa-piruvato-akg', ORG('<b>Glucogenic amino acids</b> that enter as:<br><br>- alanine, serine, glycine, cysteine, tryptophan: {{c1::pyruvate}}<br>- glutamate, glutamine, proline, arginine, histidine: {{c1::α-ketoglutarate}}'),
    'A-aula', A_, 'entradas dos aminoácidos glicogênicos', 31, "lâmina 31; Marzzoco 14.1",
    extra='The others enter as succinyl-CoA, fumarate or oxaloacetate.<br>Every route reaches glucose through oxaloacetate.<br>Tryptophan is also ketogenic.' + '<br><br>' + IMG(31), itens=['L31', 'LIV-2'], organizador=True, lacuna=LAC_),
 sh(1791729322363, 'verde', A_, 'só leucina e lisina são só cetogênicos', 31, "lâmina 31; Marzzoco 14.1 (NEBLI UC03 Integração II)", itens=['L31', 'LIV-2']),
 ak('aa-ambos', 1472426435478, 'R-detalhe', A_, 'Phe, Ile, Thr, Trp, Tyr glicogênicos e cetogênicos', 31, "lâmina 31", itens=['L31']),
 ak('aa-glicog-def', 1560052963203, 'R-detalhe', A_, 'definição de aminoácido glicogênico', 31, "lâmina 31; Fred Q2", origin=M, itens=['L31', 'F3-2']),
 au('oaa-convergencia', '<b>Lactate</b>, pyruvate and the Krebs intermediates made from amino acids all reach glucose through {{c1::oxaloacetate}}',
    'V-pilar', A_, 'tudo converge no oxaloacetato', 32, "lâminas 15 e 32",
    extra='Oxaloacetate is the substrate of PEP carboxykinase.<br>Glutamine, for example, becomes α-ketoglutarate and then oxaloacetate.<br>Glycerol is the exception: it enters later, as a triose.' + '<br><br>' + IMG(33), itens=['L32', 'L15', 'L11', 'LIV-2'], lacuna=LAC_),
 sh(1794623062852, 'verde', A_, 'acetil-CoA sem oxaloacetato líquido', 33, "lâmina 33; q-0287, q-0314 (NEBLI UC01 BQ27)", itens=['L33', 'Q0287', 'Q0314', 'Q0390', 'F3-2', 'LIV-5']),
 sh(1794623063977, 'azul', A_, 'PDH irreversível: ácido graxo não volta a piruvato', 33, "lâmina 33; q-0287 (NEBLI UC01 BQ27)", itens=['L33', 'Q0287', 'F3-2']),
 sh(1794623063778, 'azul', A_, 'de aminoácidos faz glicose e ácido graxo', 33, "q-0287 (NEBLI UC01 BQ27)", itens=['Q0287']),
 au('marcacao-14c', 'In a <b>14C</b> feeding test, oxaloacetate, pyruvate and glycerol give labeled glucose, but compounds that give only {{c1::acetyl-CoA}} (acetate, even-chain fatty acids) do not',
    'V-prova', A_, 'quais precursores dão glicose', 33, "q-0314, q-0390; Fred Q2",
    extra='The Krebs cycle releases the 2 carbons of acetyl-CoA as 2 CO2, with no net oxaloacetate.<br>Odd-chain fatty acids are a small exception, through propionyl-CoA.', itens=['Q0314', 'Q0390', 'F3-2', 'L33'], lacuna=LAC_),
 sh(1794625915102, 'rosa', A_, 'propionil-CoA: único carbono de ácido graxo que dá glicose', 33, "Exercícios V Q2; Marzzoco 14.4 (NEBLI UC01 BQ17)", itens=['F67-2', 'LIV-5']),
 sh(1794625915351, 'azul', A_, 'aminoácidos que entram como fumarato, succinil-CoA, oxaloacetato', 31, "lâmina 31 (NEBLI UC01 BQ17)", itens=['L31', 'LIV-2']),
 # B6 — regulação recíproca
 sh(1791647347245, 'azul', A_, 'controle nas enzimas irreversíveis', 34, "lâmina 34 (NEBLI UC03 Integração I)", itens=['L34', 'F62-1']),
 au('ciclo-futil', 'If <b>glycolysis and gluconeogenesis</b> ran at once in a cell, phosphofructokinase-1 and fructose 1,6-bisphosphatase would just hydrolyze ATP in a {{c1::futile}} cycle, so the two pathways are regulated reciprocally',
    'V-pilar', A_, 'ciclo fútil e regulação recíproca', 34, "lâminas 34 e 35; Liao",
    extra='Both pathways are exergonic, so only regulation keeps them apart.<br>The same applies to pyruvate kinase versus pyruvate carboxylase and PEPCK.', itens=['L34', 'L35', 'F62-1'], lacuna=LAC_),
 au('amp-reciproco', '<b>AMP</b>, the signal of low energy, activates {{c1::phosphofructokinase-1}} and inhibits {{c1::fructose 1,6-bisphosphatase}}, turning glycolysis on and gluconeogenesis off',
    'V-pilar', A_, 'AMP regula o par ao contrário', 36, "lâminas 34, 36, 37; Fred Q4; resumo P2 completo",
    extra='High ATP does the opposite: it inhibits phosphofructokinase-1, and with citrate favors fructose 1,6-bisphosphatase.<br>So a high ATP/ADP ratio favors gluconeogenesis.<br><br>' + IMG(36),
    itens=['L34', 'L36', 'L35', 'F3-4', 'F44-5'], lacuna=LAC_),
 sh(1791647347871, 'azul', A_, 'PFK-1 inibida por ATP e citrato', 36, "lâmina 36 (NEBLI UC03/BQ28)", itens=['L36']),
 sh(1791647347996, 'azul', A_, 'PFK-1 ativada por AMP e F2,6BP', 36, "lâmina 36 (NEBLI UC03/BQ28)", itens=['L36']),
 sh(1791647348120, 'verde', A_, 'FBPase-1 inibida por F2,6BP e AMP', 36, "lâminas 36 e 37 (NEBLI UC03/BQ28)", itens=['L36', 'L37']),
 ak('fbpase-ativadores', 1474253969171, 'V-hy', A_, 'FBPase-1 ativada por citrato e ATP', 36, "lâmina 36; Fred Q4", itens=['L36', 'F3-4', 'F44-5']),
 sh(1792241690195, 'azul', A_, 'PFK-2 faz F2,6BP', 37, "lâmina 37 (NEBLI UC03/BQ28)", itens=['L37']),
 sh(1794624648803, 'azul', A_, 'F2,6BP ativa PFK-1 e inibe FBPase-1', 37, "lâmina 37; caderno P2 Q132 (NEBLI UC01 BQ28)", itens=['L37', 'F47-2', 'F66-2']),
 sh(1791647347495, 'verde', A_, 'enzima bifuncional fosforilada pela PKA', 38, "lâmina 38 (NEBLI UC03/BQ28)", itens=['L38']),
 sh(1791647347621, 'verde', A_, 'glucagon → FBPase-2 ativa, PFK-2 inativa', 38, "lâmina 38 (NEBLI UC03/BQ28)", itens=['L38', 'F44-4']),
 sh(1791729318014, 'azul', A_, 'insulina → PFK-2 ativa', 38, "lâmina 38 (NEBLI UC03/BQ28)", itens=['L38', 'F44-4']),
 ak('pepck-hormonios', 1474253956755, 'R-detalhe', A_, 'PEPCK induzida por glucagon e cortisol', 38, "Liao p. 148; Marzzoco 20.2", itens=['F62-4', 'LIV-8']),
 au('genes-gng', '<b>Glucagon</b> in fasting induces the genes of pyruvate carboxylase, PEPCK, {{c1::fructose 1,6-bisphosphatase}} and {{c1::glucose 6-phosphatase}}, and insulin represses them',
    'A-aula', A_, 'controle por quantidade de enzima', 38, "Marzzoco 20.2; Liao",
    extra='This is slower than allosteric control.<br>Glucose 6-phosphatase has no allosteric regulator: its rate simply follows the glucose 6-phosphate supplied.', itens=['LIV-8', 'LIV-6', 'F62-2', 'F62-4'], lacuna=LAC_),
 au('pfk1-curva', 'On the <b>phosphofructokinase-1</b> activity curve, fructose 2,6-bisphosphate shifts the curve far to the left, so the enzyme works at much lower {{c1::fructose 6-phosphate}} levels',
    'A-aula', A_, 'gráfico da PFK-1 com F2,6BP', 39, "lâmina 39; P2 turma 95 Q4.4",
    extra='Half-maximal activity drops from about 2 mM to under 0.1 mM, and the sigmoid becomes almost hyperbolic.<br>This overrides inhibition by ATP.<br><br>' + IMG(39), itens=['L39', 'F46-1'], lacuna=LAC_),
 sh(1794624648207, 'azul', A_, 'F2,6BP supera a inibição por ATP', 39, "P2 turma 95 Q4.4 (NEBLI UC01 BQ28)", itens=['F46-1', 'L39']),
 au('fbpase1-curva', 'On the <b>fructose 1,6-bisphosphatase</b> activity curve, fructose 2,6-bisphosphate makes the enzyme far less active and {{c1::sigmoid}}, needing much more substrate',
    'A-aula', A_, 'gráfico da FBPase-1 com F2,6BP', 40, "lâmina 40",
    extra='Without it the enzyme is near full speed at a few μM of substrate.<br>So one molecule turns glycolysis on and gluconeogenesis off at the same step.<br><br>' + IMG(40), itens=['L40'], lacuna=LAC_),
 sh(1794624648601, 'azul', A_, 'F2,6BP não é intermediário', 41, "lâmina 41; Exercícios IV (NEBLI UC01 BQ28)", itens=['L41', 'F66-2']),
 sh(1791729320461, 'verde', A_, 'glucagon ↑ gliconeogênese via ↓F2,6BP', 42, "lâmina 42 (NEBLI UC03/BQ28)", itens=['L42', 'F66-2', 'L38']),
 sh(1794624649401, 'azul', A_, 'insulina ↓ gliconeogênese via ↑F2,6BP', 42, "lâmina 42 (NEBLI UC01 BQ28)", itens=['L42']),
 sh(1791647347746, 'azul', A_, 'PFK-2 ↑ estimula glicólise e inibe gliconeogênese', 42, "lâmina 42; P3 V/F inibidor de PFK-2 (NEBLI UC03/BQ28)", itens=['L42', 'F58-1']),
 au('pfk2-inibida', 'Blocking <b>phosphofructokinase-2</b> in hepatocytes lowers fructose 2,6-bisphosphate, so they use less glucose and their gluconeogenesis is {{c1::stimulated}}',
    'V-prova', A_, 'inibidor de PFK-2 (prova)', 42, "P3 bioquímica V/F",
    extra='Phosphofructokinase-1 loses its activator, and fructose 1,6-bisphosphatase loses its inhibitor.<br>This is what glucagon does through protein kinase A.', itens=['F58-1', 'L42'], lacuna=LAC_),
 au('glicogenio-nao-oxidado', 'Under <b>glucagon</b>, glucose 6-phosphate from liver glycogen is not burned by the hepatocyte, because low fructose 2,6-bisphosphate keeps {{c1::phosphofructokinase-1}} off, so it leaves as glucose',
    'A-aula', A_, 'glicogênio hepático não é oxidado no fígado', 42, "caderno P2 Q130d; Marzzoco 20.2",
    extra='In the heart the same signal raises fructose 2,6-bisphosphate, so muscle burns its own glycogen.', itens=['F47-3', 'L42'], lacuna=LAC_),
 au('glucagon-pk', 'In the <b>fasting liver</b>, glucagon makes protein kinase A phosphorylate {{c1::pyruvate kinase}}, inactivating it so the PEP made by gluconeogenesis is not turned back into pyruvate',
    'A-aula', A_, 'glucagon inativa a piruvato quinase', 42, "Exercícios IV; Marzzoco 20.2; Fred Q5",
    extra='Alanine arriving from muscle also inhibits hepatic pyruvate kinase.<br>Insulin dephosphorylates and reactivates it.', itens=['F66-1', 'LIV-7', 'F3-5', 'F43-5', 'F44-4'], lacuna=LAC_),
 sh(1794624650579, 'azul', A_, 'piruvato quinase inibida por ATP e alanina', 42, "resumo P2; Fred Q5 (NEBLI UC01 BQ28)", itens=['F43-5', 'F3-5', 'LIV-7']),
 # B7 — Cori e glicose-alanina
 au('cori', 'In the <b>Cori cycle</b>, muscle makes lactate from glucose and gains {{c1::2}} ATP, and the liver spends {{c1::6}} ATP turning that lactate back into glucose',
    'V-pilar', A_, 'ciclo de Cori e seu custo', 43, "lâminas 43 e 45; Fred Q6 e Q7",
    extra='Muscle cannot do it alone: it lacks glucose 6-phosphatase and needs its ATP.<br>The liver burns fuel with O2 to make that ATP, which keeps breathing high after intense exercise.<br><br>' + IMG(43),
    itens=['L43', 'L45', 'F3-6', 'F3-7', 'F67-3', 'F44-3'], lacuna=LAC_, duplicacao_ok='ganho: mesmos números da soma (6 e 2), mas aqui é o balanço músculo × fígado do ciclo de Cori; na soma, ATP e NADH por glicose'),
 sh(1791647351570, 'azul', A_, 'LDH: piruvato ↔ lactato (Cori)', 43, "lâminas 10 e 43 (NEBLI UC03/BQ28)", itens=['L43', 'L10']),
 sh(1791647351746, 'azul', A_, 'Cori regenera NAD+', 43, "Fred Q6 (NEBLI UC03/BQ28)", itens=['F3-6', 'L43']),
 au('glicose-alanina', 'In the <b>glucose-alanine cycle</b>, muscle hands amino groups from glutamate to pyruvate and ships them to the liver, where the nitrogen goes to {{c1::urea}} and the carbon to glucose',
    'V-pilar', A_, 'ciclo glicose-alanina', 44, "lâminas 44 e 45; resumo P2",
    extra='Alanine is the carrier, so ammonia reaches the liver without free NH3 in the blood.<br>Muscle sends lactate in intense effort and alanine in fasting.<br><br>' + IMG(44), itens=['L44', 'L45', 'L46'], lacuna=LAC_),
 sh(1791729321990, 'azul', A_, 'NH3 do músculo sai como alanina', 44, "lâmina 44 (NEBLI UC03 Integração II)", itens=['L44']),
 sh(1791647348620, 'azul', A_, 'piruvato → alanina pela ALT (Cahill)', 44, "lâmina 44 (NEBLI UC03 Integração I)", itens=['L44']),
 ak('cahill-nad', 1476661005707, 'R-detalhe', A_, 'Cahill não regenera NAD+', 45, "lâmina 45", itens=['L45']),
 ak('alt-figado', 1476241294748, 'A-aula', A_, 'no fígado a alanina dá piruvato e glutamato', 46, "lâmina 46", itens=['L46']),
 ak('alt-gng', 1502928885651, 'A-aula', A_, 'ALT: alanina → piruvato na gliconeogênese', 46, "lâmina 46; Fred Q5", itens=['L46', 'F3-5']),
 # B8 — etanol: NADH alto tira o substrato (exemplo do desvio 1)
 ak('adh', 1474254005138, 'A-aula', A_, 'álcool desidrogenase', 47, "lâmina 47", itens=['L47'],
    extra_add='It works in the cytosol, and acetaldehyde dehydrogenase in mitochondria; both reduce NAD+ to NADH.'),
 ak('aldh', 1474254014407, 'A-aula', A_, 'aldeído desidrogenase', 47, "lâminas 47 e 48", itens=['L47', 'L48'],
    extra_add='Acetate is then activated to acetyl-CoA by acyl-CoA synthetase, which spends ATP → AMP.'),
 sh(1792240576817, 'azul', A_, 'etanol aumenta NADH/NAD+', 47, "lâmina 47 (NEBLI UC03 Patologia 11)", itens=['L47', 'L49']),
 ak('nad-limitante', 1474254035323, 'A-aula', A_, 'NAD+ limita o metabolismo do etanol', 49, "lâmina 49", itens=['L49']),
 sh(1794624641202, 'azul', A_, 'NADH acumulado → lactato', 50, "lâmina 50 (NEBLI UC01 BQ28)", itens=['L50', 'F58-2']),
 ak('oaa-malato', 1474254071028, 'V-hy', A_, 'NADH alto: oxaloacetato → malato, sem gliconeogênese', 50, "lâmina 50; q-0280", itens=['L50', 'L49', 'Q0280']),
 au('etanol-substrato', '<b>Ethanol</b> stops gluconeogenesis without inhibiting its enzymes: the excess {{c1::NADH}} turns pyruvate into lactate and oxaloacetate into malate, leaving pyruvate carboxylase and PEPCK without substrate',
    'A-aula', A_, 'etanol: falta de substrato, não inibição', 50, "lâminas 49 e 50; q-0280; Fred Q9; resumos P2",
    extra='Lactate and malate dehydrogenases need NAD+ to run toward gluconeogenesis.<br>So glucose output falls once liver glycogen is gone.', itens=['Q0280', 'L50', 'L49', 'F3-9', 'F43-4', 'F58-2'], lacuna=LAC_),
]
REESCRITA_MOTIVOS.update({c["key"]: {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"} for c in CARDS if c["kind"] == "compartilhado"})
REESCRITA_MOTIVOS.update({c["key"]: {"Text": "negrito/sublinhado tirado de dentro da lacuna quando havia (MODELOS-AUTORAL C1); texto igual",
    "Extra": "créditos de imagem tirados do fim e largura responsiva (MEMORY §5); quando há, uma linha da aula (lâmina ou Marzzoco) acrescentada ao Extra sem apagar o original"}
    for c in CARDS if c["kind"] == "text"})
finalizar(CARDS, HERE, BUSCA)

DUPLICACAO = {
 "soma-lactato": "ganho: zero é o saldo de NADH a partir de lactato (q-0316); em deltag, zero é o ΔG das reações reutilizadas; fatos diferentes",
 "cori": "ganho: mesmos números da soma (6 e 2), mas aqui é o balanço músculo × fígado do ciclo de Cori; na soma, ATP e NADH por glicose",
}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "bq16g-s5.png": "curva da origem da glicose usada: exógena, glicogênio, gliconeogênese (lâmina 5)",
 "bq16g-s9.png": "relações entre órgãos no jejum inicial: alanina e lactato do músculo, lactato das hemácias, glucagon (lâmina 9)",
 "bq16g-s12.png": "via da gliconeogênese com os desvios em vermelho e ΔG (lâmina 12)",
 "bq16g-s14.png": "tabela 20-1 de ΔG das reações glicolíticas em hemácias (lâmina 14)",
 "bq16g-s15.png": "duas rotas de piruvato a PEP: alanina pela rota do malato, lactato pela PEPCK mitocondrial (lâmina 15)",
 "bq16g-s16.png": "rota piruvato → oxaloacetato → malato → oxaloacetato → PEP (lâmina 16)",
 "bq16g-s18.png": "piruvato carboxilase com bicarbonato, biotina e ATP (lâmina 18)",
 "bq16g-s20.png": "mecanismo da PEPCK: descarboxilação e ataque ao GTP (lâmina 20)",
 "bq16g-s23.png": "rota do malato e PEPCK mitocondrial do lactato (lâmina 23)",
 "bq16g-s29.png": "hexoquinase × glicose 6-fosfatase (lâmina 29)",
 "bq16g-s30.png": "tabela 20-2: reações sequenciais e soma da gliconeogênese a partir de piruvato (lâmina 30)",
 "bq16g-s31.png": "tabela 20-3: aminoácidos glicogênicos por ponto de entrada (lâmina 31)",
 "bq16g-s33.png": "acetil-CoA entra no ciclo e sai como 2 CO2; só oxaloacetato vai a glicose (lâmina 33)",
 "bq16g-s36.png": "efetores de PFK-1 e FBPase-1 (lâmina 36)",
 "bq16g-s39.png": "curva da PFK-1 com e sem F2,6BP (lâmina 39)",
 "bq16g-s40.png": "curva da FBPase-1 com e sem F2,6BP (lâmina 40)",
 "bq16g-s43.png": "ciclo de Cori entre músculo e fígado (lâmina 43)",
 "bq16g-s44.png": "ciclo glicose-alanina com ALT e ureia (lâmina 44)",
}
for _k in ("bq16g-s8.png", "bq16g-s37.png", "bq16g-s38.png", "bq16g-s45.png"):
    MEDIA.pop(_k, None)
REVISAO = {}
ESCOPO = {"objetivo": "como o fígado (e o córtex renal) faz glicose de lactato, aminoácidos e glicerol contornando os três passos irreversíveis da glicólise, quanto custa e como é regulada reciprocamente com a glicólise",
          "centrais": [["por que e quando", "cerebro-120g", "glicogenio-8h", "fases-glicose", "precursores"],
                       ["desvios", "desvios", "reversiveis", "pc-pepck", "pepck", "fbpase", "deltag", "pc-reacao", "malato-sai", "nadh-citosol", "lactato-curto", "pepck-descarboxila", "fbpase-hidrolise", "g6pase-figado"],
                       ["custo", "soma-piruvato", "soma-lactato", "soma-glicerol"],
                       ["precursores e acetil-CoA", "aa-piruvato-akg", "oaa-convergencia", "marcacao-14c"],
                       ["regulação", "ciclo-futil", "amp-reciproco", "pfk1-curva", "fbpase1-curva", "pfk2-inibida", "glucagon-pk", "genes-gng", "pc-jejum"],
                       ["ciclos entre órgãos", "cori", "glicose-alanina"]],
          "exemplos": ["etanol-substrato", "g6p-acumula"],
          "outras_aulas": ["18 Cadeia respiratória (lançadeiras; q-0394 por sh)", "17 Krebs (PC: notas AnKing 1474253918609 e 1474253924220 associar quando instalada)",
                           "clínica fora: von Gierke, hipoglicemia, intoxicação alcoólica, acidose, metformina (F-09)"]}
FORMATACAO_FINAL_14 = {"rim-cortex": ["In the <b>kidney</b>, gluconeogenesis takes place only in the {{c1::cortex}} (proximal tubules)", "The renal medulla burns glucose to lactate, so it is on the list of glucose-dependent tissues.<br>The liver makes most of the glucose, and the kidney adds more in long fasting."], "glicerol-dhap": ["<b>Glycerol</b> enters gluconeogenesis as {{c1::dihydroxyacetone phosphate}}: glycerol kinase makes glycerol 3-phosphate, which glycerol 3-phosphate dehydrogenase oxidizes", "So glycerol skips pyruvate carboxylase and phosphoenolpyruvate carboxykinase and needs only the last two bypasses."], "reversiveis": ["<div data-nebli-organizacao=\"true\"><b>Gluconeogenesis</b> from phosphoenolpyruvate to glucose 6-phosphate runs these glycolytic enzymes backward:<br><br>- phosphoenolpyruvate to 2-phosphoglycerate: {{c1::enolase}}<br>- 3-phosphoglycerate to 1,3-bisphosphoglycerate, spending ATP: {{c1::phosphoglycerate kinase}}<br>- two trioses to fructose 1,6-bisphosphate: {{c1::aldolase}}<br>- fructose 6-phosphate to glucose 6-phosphate: {{c1::phosphoglucose isomerase}}</div>", "Phosphoglycerate mutase, glyceraldehyde 3-phosphate dehydrogenase (spending NADH) and triose phosphate isomerase also run backward.<br>Only the bypasses are specific to gluconeogenesis.<br><br><img src=\"bq16g-s12.png\" style=\"width:100%;max-width:700px;height:auto\">"], "deltag": ["<b>Gluconeogenesis</b> reuses the glycolytic steps whose actual ΔG (free-energy change) in the cell is near zero and replaces the {{c1::three}} steps with large negative ΔG", "In red blood cells they are −33 (hexokinase), −22 (phosphofructokinase-1) and −17 kJ/mol (pyruvate kinase).<br>Run backward they would be just as unfavorable.<br><br>"], "compartimentos": ["<div data-nebli-organizacao=\"true\"><b>Gluconeogenic enzymes</b> by compartment:<br><br>- pyruvate carboxylase: {{c1::mitochondrial matrix}}<br>- phosphoenolpyruvate carboxykinase and fructose 1,6-bisphosphatase: {{c1::cytosol}}<br>- glucose 6-phosphatase: {{c1::endoplasmic reticulum}}</div>", "So pyruvate must enter the mitochondrion, and oxaloacetate must leave it, before phosphoenolpyruvate is made.<br>Humans also have a mitochondrial form of the carboxykinase, used when lactate is the precursor."], "pepck-descarboxila": ["In <b>phosphoenolpyruvate (PEP) carboxykinase</b>, the {{c1::decarboxylation}} of oxaloacetate leaves an enolate whose oxygen attacks the phosphate of GTP, so GTP pays for the high-energy PEP", "The CO2 that leaves is the one pyruvate carboxylase added, so no carbon is kept.<br><br>"], "nadh-citosol": ["<b>Oxaloacetate</b> leaves the matrix as malate because the cytosol is poor in reducing power, and reoxidizing that malate supplies the cytosolic reductant used by {{c1::glyceraldehyde 3-phosphate dehydrogenase}}", "Cytosolic NADH/NAD+ is about 8 × 10⁻⁴, far lower than in the matrix.<br>That dehydrogenase runs backward in gluconeogenesis and spends NADH.<br><br><img src=\"bq16g-s23.png\" style=\"width:100%;max-width:700px;height:auto\">"], "lactato-curto": ["From <b>lactate</b> the route to phosphoenolpyruvate (PEP) is shorter: the lactate dehydrogenase step already supplies cytosolic NADH, so oxaloacetate becomes PEP right inside the {{c1::mitochondrion}} and does not leave as malate", "A mitochondrial form of PEP carboxykinase makes the PEP, which is then exported.<br><br>"], "fbpase-hidrolise": ["<b>Phosphofructokinase-1</b> adds the C1 phosphate using ATP, while {{c1::fructose 1,6-bisphosphatase}} removes it by hydrolysis, releasing Pi instead of remaking ATP", "The same holds for glucose 6-phosphatase opposite hexokinase.<br>Hydrolysis is strongly exergonic, so the bypass is irreversible too."], "g6pase-figado": ["<b>Liver and kidney</b> can release free glucose into the blood because only they express {{c1::glucose 6-phosphatase}}, the last step of glycogenolysis and gluconeogenesis", "Glucose 6-phosphate cannot cross the plasma membrane, so free glucose leaves by GLUT2.<br><br>"], "soma-piruvato": ["From <b>two pyruvates</b>, gluconeogenesis spends {{c1::6}} ATP equivalents and {{c2::2}} NADH per glucose", "2 ATP at pyruvate carboxylase, 2 GTP at phosphoenolpyruvate carboxykinase, 2 ATP at phosphoglycerate kinase.<br>The NADH is spent by glyceraldehyde 3-phosphate dehydrogenase.<br>Glycolysis gained only 2 ATP.<br><br>"], "ciclo-futil": ["If <b>glycolysis and gluconeogenesis</b> ran at once in a cell, phosphofructokinase-1 and fructose 1,6-bisphosphatase would just hydrolyze ATP in a {{c1::futile}} cycle, so the two pathways are regulated reciprocally", "Both pathways are exergonic, so only regulation keeps them apart.<br>The same applies to pyruvate kinase versus pyruvate carboxylase and phosphoenolpyruvate carboxykinase."], "amp-reciproco": ["<b>AMP</b>, the signal of low energy, activates {{c1::phosphofructokinase-1}} and inhibits {{c1::fructose 1,6-bisphosphatase}}, turning glycolysis on and gluconeogenesis off", "High ATP does the opposite: it inhibits phosphofructokinase-1, and with citrate favors fructose 1,6-bisphosphatase.<br>So a high ATP/ADP ratio favors gluconeogenesis.<br><br>"], "genes-gng": ["<b>Glucagon</b> in fasting induces the genes of pyruvate carboxylase, phosphoenolpyruvate carboxykinase, {{c1::fructose 1,6-bisphosphatase}} and {{c1::glucose 6-phosphatase}}, and insulin represses them", "This is slower than allosteric control.<br>Glucose 6-phosphatase has no allosteric regulator: its rate simply follows the glucose 6-phosphate supplied."], "pfk2-inibida": ["Blocking <b>phosphofructokinase-2</b> in hepatocytes lowers fructose 2,6-bisphosphate, which removes the inhibition of {{c1::fructose 1,6-bisphosphatase}} and so stimulates gluconeogenesis", "Phosphofructokinase-1 also loses its activator, so hepatocytes use less glucose.<br>This is what glucagon does through protein kinase A."], "glucagon-pk": ["In the <b>fasting liver</b>, glucagon makes protein kinase A phosphorylate and inactivate {{c1::pyruvate kinase}}", "So the phosphoenolpyruvate (PEP) made by gluconeogenesis is not turned back into pyruvate.<br>Alanine arriving from muscle also inhibits hepatic pyruvate kinase.<br>Insulin dephosphorylates and reactivates it."], "etanol-substrato": ["<b>Ethanol</b> stops gluconeogenesis without inhibiting its enzymes: the excess {{c1::NADH}} turns pyruvate into lactate and oxaloacetate into malate, leaving pyruvate carboxylase and phosphoenolpyruvate carboxykinase without substrate", "Lactate and malate dehydrogenases need NAD+ to run toward gluconeogenesis.<br>So glucose output falls once liver glycogen is gone."]}
for _c in CARDS:  # formatação final independente (14/11) prevalece
    if _c["key"] in FORMATACAO_FINAL_14:
        _c["text"], _c["extra"] = FORMATACAO_FINAL_14[_c["key"]]

for _c in CARDS:
    if _c['key'] == 'pfk2-inibida': _c['duplicacao_ok'] = 'ganho: resposta igual em eixo diferente (PFK-2 inibida por fosforilação × FBPase hidrolisa)'

CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# ── Conferência de fim de UC01 (conferencia-uc01-nebli34.json, 14/11/2026): faltas, sobreposições, contradições e clínica
# (F-20261113-CLAUDE-04/09). Retirar = sair do plano: o instalador suspende com tag de retirado, sem apagar; sh() sai só deste deck.
# Convenção de ATP: os números de ATP deste deck (6 equivalentes, 2 do Cori, 1 do glicerol) são fosforilação no substrato e não
# dependem da conta de NADH; a associada da hemácia (1794547301056, 19 glicoses) é corrigida na corrida dona (BQ18).
UC1F_ = "conferência de fim de UC01: " + LAC_
UC1F_RETIRAR = {
 "oaa-malato": "sobreposição: AnKing curto com duas lacunas c2 iguais; etanol-substrato (1794626753598) explica o mecanismo inteiro (q-0280, L49, L50)",
 "sh-1794623062852": "sobreposição: o mesmo fato (acetil-CoA sem oxaloacetato líquido) mora no BQ17 (1794625914087); ficam aqui marcacao-14c e a PDH irreversível do BQ17",
 "sh-1794623063977": "sobreposição: PDH irreversível já no BQ17 (1794625900566), com ΔG°' e a PDH como porta",
 "sh-1791054011246": "clínica: verso fala do diabetes (glucagon sem oposição); associada de outra aula, sai só deste deck",
 "sh-1794624649401": "clínica: verso fala de resistência à insulina; associada de outra aula, sai só deste deck",
 "sh-1792240576817": "clínica: verso fala de acúmulo de gordura (esteatose pelo etanol); associada de outra aula, sai só deste deck",
}
UC1F_TEXTO = {
 "g6p-acumula": ['<b>Glucose 6-phosphate</b> that is not dephosphorylated cannot leave the hepatocyte, so it goes into glycolysis, ending as {{c1::lactate}}, and into the {{c2::pentose phosphate}} pathway',
                 'Only free glucose crosses the plasma membrane, by GLUT2.<br>The extra ribose 5-phosphate feeds purine synthesis.'],
 "g6pase-translocase": ['<b>Glucose 6-phosphatase</b> has its active site inside the {{c1::lumen}} of the endoplasmic reticulum, so glucose 6-phosphate must first enter through a translocase',
                        'So the last step needs both the carrier and the enzyme.<br>Glucose and Pi then return to the cytosol.'],
}
UC1F_NOVOS = [
 au('uc1f-equacao-global', '<b>Gluconeogenesis</b> overall: 2 pyruvate + {{c1::4}} ATP + {{c1::2}} GTP + 2 NADH + 4 H2O → glucose',
    'A-aula', A_, 'equação global a partir de piruvato', 30, "lâmina 30 (tabela 20-2)",
    extra='ATP is spent at pyruvate carboxylase and phosphoglycerate kinase, GTP at phosphoenolpyruvate carboxykinase, two of each because two 3-carbon precursors make one glucose.<br>The products also include 4 ADP, 2 GDP, 6 Pi and 2 NAD+.',
    itens=['L30', 'F43-3'], lacuna=UC1F_, duplicacao_ok='ganho: equação global da lâmina 30 com ATP e GTP separados; soma-piruvato dá só o total (6 equivalentes e 2 NADH)'),
 au('uc1f-atp-acidos-graxos', 'The ATP that <b>liver and kidney</b> spend on gluconeogenesis comes mainly from the oxidation of {{c1::fatty acids}}',
    'A-aula', A_, 'o ATP da gliconeogênese vem dos ácidos graxos', 30, "Marzzoco 14.3 (lista LIV-4)",
    extra='In fasting, lipolysis supplies this fuel to the liver.<br>Its acetyl-CoA also activates pyruvate carboxylase and inhibits pyruvate dehydrogenase.',
    itens=['LIV-4'], lacuna=UC1F_),
 au('uc1f-jejum-cetonicos', 'In <b>prolonged fasting</b> the liver drains oxaloacetate into gluconeogenesis, so acetyl-CoA from fatty acids cannot enter the Krebs cycle and becomes {{c1::ketone bodies}}',
    'A-aula', A_, 'jejum: oxaloacetato para a gliconeogênese, acetil-CoA para corpos cetônicos', 6, "lâmina 6 (fases da glicose) e lista bq17 F1-3; Davi confirmou que a aula 16 ensina (14/11)",
    extra='Acetyl-CoA needs oxaloacetate to form citrate.<br>The brain then uses ketone bodies and spares glucose, as in the last phases of glucose homeostasis.<br><br>' + IMG(6),
    itens=['L6'], lacuna=UC1F_),
]
for _c in CARDS:
    if _c["key"] in UC1F_TEXTO:
        _c["text"], _c["extra"] = UC1F_TEXTO[_c["key"]]
        _f = next(iter(_c["flags"].values()))
        _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _c["text"]))}
CARDS[:] = [c for c in CARDS if c["key"] not in UC1F_RETIRAR]
CARDS += finalizar(UC1F_NOVOS, HERE, BUSCA)
for _v in ESCOPO.values():
    for _g in (_v if isinstance(_v, list) else []):
        if isinstance(_g, list): _g[:] = [x for x in _g if x not in UC1F_RETIRAR]

# ── Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01; revisao-bioquimica-uc01-2026-11-14/APLICAR.md e aplicado-bq16.json).
# Critérios: um card por fato (AnKing equivalente fica, o porquê do autoral vai ao Extra da cópia); repetição entre aulas fica
# na aula dona e entra associada na outra; organizador só onde há comparação; Extra de abrangência curto; erros corrigidos.
# F2,6BP (bq16 × bq28, decidido uma vez): a glicólise (bq28) é dona da ativação da PFK-1 e do F2,6BP como sinal; aqui ficam o
# lado da gliconeogênese (FBPase-1, curvas das lâminas 39-40, inibidor de PFK-2 da prova) e as AnKing da UC03 do interruptor
# hormonal. Saem só as associações que repetiam outro card deste deck. Hemácia 19 glicoses: dona é a bq28 (P2).
BQR_ = "revisão da Bioquímica UC01 (F-20261114-CLAUDE-01): " + LAC_
BQR_RETIRAR = {  # chave: (motivo da tag NEBLI::retirado, por quê); sh: só sai a associação deste deck
 "uc1f-atp-acidos-graxos": ("substituido-anking-uc01", "AnKing 1474253997005 diz o mesmo (β-oxidação paga a gliconeogênese); o verso passa ao Extra da cópia"),
 "amp-reciproco": ("substituido-anking-uc01", "as AnKing associadas 1791647347996 e 1791647348120 cobram AMP e F2,6BP nas duas enzimas; a carga energética vai ao Extra de fbpase-ativadores"),
 "reguladoras-gng": ("organizador-uc01", "o quadro bqr-controle-gng diz como cada enzima da via é controlada"),
 "alt-gng": ("repeticao-bq-uc01", "terceiro card de ALT: alt-figado (alanina → piruvato + glutamato no fígado) e a associada 1791647348620 cobrem"),
 "pc-biotina": ("repeticao-bq-uc01", "biotina da piruvato carboxilase já na associada 1794625916974 (BQ17) e no mecanismo pc-reacao"),
 "aa-glicog-def": ("repeticao-bq-uc01", "definição com lacuna dedutível; aa-piruvato-akg, aa-ambos e 1791729322363 ensinam os aminoácidos glicogênicos"),
 "pepck-hormonios": ("erro-uc01", "chama de 'positive feedback' a indução gênica; a PEPCK não tem efetor alostérico (Marzzoco 20.2); genes-gng e o quadro cobrem certo"),
 "sh-1791729320461": (None, "glucagon ↑ gliconeogênese via ↓F2,6BP: lacuna óbvia; pfk2-inibida, 1791647347621 e glicogenio-nao-oxidado cobrem"),
 "sh-1794624645002": (None, "três passos irreversíveis da glicólise (dona BQ28): aqui 1791647347245 já diz o controle nas enzimas irreversíveis das duas vias"),
 "sh-1794624648803": (None, "F2,6BP ativa PFK-1 e inibe FBPase-1 (dona BQ28): repete o par AnKing 1791647347996/1791647348120 deste deck"),
 "sh-1794624648601": (None, "F2,6BP não é intermediário (dona BQ28): lado da glicólise; aqui 1792241690195 diz que a PFK-2 o faz"),
 "sh-1791647347746": (None, "PFK-2 ↑ estimula a glicólise: espelho de pfk2-inibida (V/F da prova), que fica"),
 "sh-1794624648207": (None, "F2,6BP supera a inibição da PFK-1 por ATP (dona BQ28): pfk1-curva traz a mesma relação no gráfico da lâmina 39"),
 "sh-1794547301056": (None, "hemácia 19 glicoses: a BQ18 retira a dela; associa-se a da BQ28 (1794624642703), dona da questão da P2"),
}
BQR_TEXTO = {  # autoral: [frente, verso] (None = mantém)
 "fases-glicose": ['After a meal, <b>blood glucose</b> comes first from the gut, then from liver glycogen, and from about 16 hours of fasting mainly from {{c1::gluconeogenesis}}',
                   'From the second day of fasting gluconeogenesis is the only source.<br>In long fasting the brain shifts part of its fuel to ketone bodies.<br><br>' + IMG(5)],
 "g6pase-figado": ['<b>Liver and kidney</b> release free glucose into the blood because they express {{c1::glucose 6-phosphatase}}, the last step of glycogenolysis and gluconeogenesis',
                   'Glucose 6-phosphate cannot cross the plasma membrane, so free glucose leaves by GLUT2.<br>Small-intestine epithelium also has the enzyme, while muscle and brain do not.'],
 "glicogenio-nao-oxidado": [None, 'In the heart, adrenaline acting through cAMP raises fructose 2,6-bisphosphate instead, so cardiac muscle burns its own glycogen.'],
}
BQR_EXTRA_ADD = {  # cópia AnKing: linha acrescentada ao Extra, sem apagar o original
 "fbpase-ativadores": 'So a high ATP/ADP ratio (little AMP) favors gluconeogenesis, and a low ratio favors glycolysis.',
 "pepck-gtp": 'With the ATP spent by pyruvate carboxylase, making one phosphoenolpyruvate from pyruvate costs 2 high-energy phosphates, while pyruvate kinase makes only 1 ATP.',
 "fbpase-limitante": 'It mirrors phosphofructokinase-1, the rate-limiting step of glycolysis, and fructose 2,6-bisphosphate sets both in opposite directions.',
 "nad-limitante": 'So the liver oxidizes ethanol only as fast as it reoxidizes NADH, and that high NADH/NAD+ ratio is what blocks gluconeogenesis.',
 "aa-ambos": 'Their carbon skeletons split into a glucogenic part (pyruvate or a Krebs intermediate) and a ketogenic part (acetyl-CoA or acetoacetate).',
}
BQR_ITENS = {"fbpase-ativadores": ['L34', 'L35'], "pc-pepck-pk": ['L13'], "sh-1791647348120": ['F47-2', 'F66-2', 'L41', 'L42'],
             "sh-1792241690195": ['L41', 'F66-2'], "pfk2-inibida": ['L38'], "pfk1-curva": ['F46-1', 'L39']}
BQR_NOVOS = [
 ak('bqr-atp-beta-oxidacao', 1474253997005, 'A-aula', A_, 'o ATP da gliconeogênese vem da β-oxidação', 30, "Marzzoco 14.3 (lista LIV-4); substitui o autoral uc1f-atp-acidos-graxos (critério 1)",
    itens=['LIV-4'], extra_add='In fasting, lipolysis supplies this fuel to the liver.<br>Its acetyl-CoA also activates pyruvate carboxylase and inhibits pyruvate dehydrogenase.',
    text='<div>Where does the <u>energy</u> to <i>power</i> <b>gluconeogenesis</b> come from in a starvation state? </div><br><div>{{c1::β-oxidation}} of fatty acids</div>'),
 au('bqr-controle-gng', ORG('<b>Gluconeogenic enzymes</b> by how each is controlled:<br><br>- activated by <i>acetyl-CoA</i>: {{c1::pyruvate carboxylase}}<br>- inhibited by <i>fructose 2,6-bisphosphate</i> and AMP: {{c1::fructose 1,6-bisphosphatase}}<br>- no allosteric effector, more enzyme made under <i>glucagon</i>: {{c1::phosphoenolpyruvate carboxykinase}}<br>- no allosteric effector, rate follows <i>its substrate</i> supply: {{c1::glucose 6-phosphatase}}'),
    'A-aula', A_, 'como cada enzima da gliconeogênese é controlada', 36, "lâminas 34-42; Marzzoco 20.2.1 (LIV-6/7/8); P2 turma 93 Q2",
    extra='Glucagon and cortisol induce the genes of all four, and insulin represses them.<br>On the glycolytic side, hepatic pyruvate kinase is turned off by alanine and by protein kinase A.',
    itens=['L34', 'L36', 'L13', 'L26', 'LIV-6', 'LIV-8', 'F45-1', 'F62-4'], organizador=True,
    lacuna="quadro de comparação pedido pela revisão (F-20261114-CLAUDE-01): o AnKing traz cada efetor em card solto (1791729318263, 1791647348120, 1474253956755 com 'positive feedback' errado) e nenhum compara as quatro enzimas; " + LAC_,
    duplicacao_ok='ganho: quadro do controle das quatro enzimas; os avulsos cobram cada efetor no sentido enzima → efetor'),
 sh(1794624642703, 'azul', A_, 'hemácia: 19 glicoses', 30, "q-0394 (NEBLI UC01 BQ28, dona da questão)", itens=['Q0394']),
]
EXCLUIDOS[:] = [x for x in EXCLUIDOS if x[0] != 1474253997005]
for _k in BQR_EXTRA_ADD: REESCRITA_MOTIVOS.setdefault(_k, {})["Extra"] = "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): linha de abrangência acrescentada ao Extra, sem apagar o original"
REESCRITA_MOTIVOS["bqr-atp-beta-oxidacao"] = {"Text": "lacuna encurtada de 4 para 1 palavra (MODELOS B4: até 3 palavras); sentido igual", "Extra": "revisão Bioquímica UC01: o verso do autoral substituído (uc1f-atp-acidos-graxos) acrescentado ao Extra, sem apagar o original"}
for _c in CARDS:
    if _c["key"] in BQR_TEXTO:
        _t, _e = BQR_TEXTO[_c["key"]]
        if _t:
            _c["text"] = _t
            _f = next(iter(_c["flags"].values()))
            _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _t))}
        if _e: _c["extra"] = _e
    if _c["key"] in BQR_EXTRA_ADD:
        _c["extra_add"] = (_c["extra_add"] + "<br>" if _c.get("extra_add") else "") + BQR_EXTRA_ADD[_c["key"]]
    if _c["key"] in BQR_ITENS:
        _c["itens"] = list(dict.fromkeys(list(_c.get("itens", [])) + BQR_ITENS[_c["key"]]))
CARDS[:] = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
CARDS += finalizar(BQR_NOVOS, HERE, BUSCA)
for _v in ESCOPO.values():
    for _g in (_v if isinstance(_v, list) else []):
        if isinstance(_g, list): _g[:] = [x for x in _g if x not in BQR_RETIRAR]
MEDIA["bq16g-s6.png"] = "img/bq16g-s6.png"  # figura de uc1f-jejum-cetonicos (lâmina 6) não estava na lista de mídia: o instalador não a enviaria
IMAGENS_VISTAS["bq16g-s6.png"] = "lâmina 6 (Devlin, fases de Ruderman/Cahill): curva da origem da glicose em horas e dias e tabela da fonte de glicose e do combustível do cérebro por fase"
