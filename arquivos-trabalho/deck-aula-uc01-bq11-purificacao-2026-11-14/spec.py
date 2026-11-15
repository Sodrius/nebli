# Especificação — Purificação de proteínas (UC01 P1, Bioquímica; 13 lâminas em 4 folhetos). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {}
STRIP_IMG = {"gelfilt-primeiro": ["b68a6c13314174e2fa65f073d6f956b0.jpg"], "troca-carga": ["560c10a12d8bc1e0710675bf468c09f5.jpg"], "ief": ["2ee2e00bd215e10f959bb44c57c0153f.jpg"]}  # figuras MCAT pequenas (< 85% a 390 px); a figura da lâmina mostra o mesmo
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bq11-20261114a"
SHORT = "bq11"
LESSON = "2026-uc01-bioquimica-11-purificacao"
DECK = "NEBLI::UC01::P1::Bioquímica::11 Purificação de proteínas"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 14/11/2026"
_FIG = ("1d", "2b", "2c", "2d", "3a", "3b", "3d", "4")
MEDIA = {f"bq11-s{n}.png": f"img/bq11-s{n}.png" for n in _FIG}
IMG = lambda n: f'<img src="bq11-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (14/11/2026): palavra-chave em AnKing, AnKing-MCAT e Referências Externas (busca/anking.txt, 18 termos); "
         "significado em todos os acervos (busca/semantica.jsonl); notas NEBLI vivas da Aminoácidos 06 (pI, migração, eletroforese do soro). ")
EXCLUIDOS = [
 (1560312888394, "fase estacionária polar (MCAT): cromatografia de adsorção/TLC, não é a coluna de proteínas da aula"),
 (1560313308673, "fase móvel apolar (MCAT): TLC, fora da aula"),
 (1560313344912, "TLC (MCAT): fora da aula"),
 (1560313672336, "cromatografia líquida com sílica e tolueno (MCAT): química orgânica, fora da aula"),
 (1560314156853, "cromatografia gasosa (MCAT): fora da aula"),
 (1560390931139, "TLC com sílica (MCAT): fora da aula"),
 (1560391323042, "fator de retenção da TLC (MCAT): fora da aula"),
 (1560436273598, "Native-PAGE (MCAT): a aula não dá eletroforese nativa"),
 (1560440009197, "blotting (MCAT): a aula não dá transferência para membrana"),
 (1560441755267, "Western blot (MCAT): técnica não dada na aula; o uso diagnóstico é clínica (F-09)"),
 (1481335848197, "pico M no mieloma (AnKing): clínica fora da UC01 (F-04/09)"),
 (1478916107230, "diagnóstico de falciforme por eletroforese (AnKing): clínica (F-09)"),
 (1489973170226, "ordem de migração das Hb na eletroforese clínica (AnKing): hemoglobinopatia é da Hemoglobina 12/13 e clínica"),
 (1468549222931, "eletroforese separa fragmentos por tamanho (AnKing): de ácidos nucleicos, Biologia Molecular"),
 (1554074168499, "fórmulas do pI de aminoácido (MCAT): da Aminoácidos 06"),
 (1560312588076, "definição de cromatografia (MCAT): lacuna longa (how fast each component travels); a ideia entra no organizador propriedades"),
 (1560341980432, "afinidade por ligante (MCAT): lacuna longa; o princípio entra em propriedades e afinidade-eluicao"),
 (1560437916469, "SDS dá carga negativa (MCAT): lacuna longa (nome por extenso); o mecanismo entra em sds-porque e sds-massa"),
]
FORA_DO_RECORTE = []
A_ = "A-bq11"
LAC_ = ("busquei em AnKing, AnKing-MCAT e Referências Externas por palavra (salting out, ammonium sulfate, chromatography, gel filtration, size exclusion, ion exchange, affinity chromatography, "
        "electrophoresis, SDS, polyacrylamide, isoelectric focusing, isoelectric point, two-dimensional, dialysis, specific activity, western blot, centrifugation, protein purification; busca/anking.txt) "
        "e por significado (busca/semantica.jsonl); o AnKing-MCAT de cromatografia e SDS-PAGE entrou como cópia e as notas NEBLI da Aminoácidos 06 como associadas; nenhum card cobra esta relação do item")

CARDS = [
 # B1 O problema, propriedades e solubilidade (folheto 1)
 au('abundante', 'A purification is easier when it starts from a <b>tissue</b> in which the protein is {{c1::abundant}}, such as red blood cells for hemoglobin', 'A-aula', A_, 'começar por material rico na proteína', 1, "lâmina 1",
    extra='A cell or plasma holds thousands of different proteins packed together.<br>The richer the starting material, the fewer steps are needed.', itens=['L1a'], lacuna=LAC_),
 au('extrato', '<b>Purification</b> begins by breaking the cells in an isotonic medium and separating the {{c1::crude extract}} from debris by centrifugation', 'A-aula', A_, 'homogeneizar e centrifugar', 1, "lâmina 1; resumo de veterano P1; Lehninger 3.3",
    extra='Differential centrifugation can also isolate a single organelle before the protein steps.', itens=['F10-1'], lacuna=LAC_),
 au('propriedades', ORG('<b>Purification</b>: each property of a protein and the method that exploits it:<br><br>- solubility in salt: {{c1::salting out}}<br>- size: {{c1::gel filtration}}<br>- net charge: {{c1::ion exchange}}<br>- binding to a specific ligand: {{c1::affinity chromatography}}'), 'V-pilar', A_, 'propriedade → técnica', 1, "lâmina 1 e 2; Lehninger 3.3",
    extra='Every method turns one physical difference between proteins into a separation.<br>A real protocol chains several, each using a different property.', itens=['L1b', 'L2a'], lacuna=LAC_, organizador=True),
 au('salting-out', 'At <b>high salt</b> concentration, the ions take the water that hydrates the protein, so its molecules aggregate and precipitate, which is called {{c1::salting out}}', 'V-pilar', A_, 'salting out: por que precipita', 1, "lâmina 1; resumo de veterano P1; Liao; Marzzoco cap. 2",
    extra='Each protein precipitates at its own salt concentration, which is what makes this a separation.<br><br>' + IMG('1d'), itens=['L1c', 'F10-3'], lacuna=LAC_),
 au('salting-in', 'At <b>low salt</b> concentration, protein solubility {{c1::increases}}, because the ions shield the attractions between protein molecules', 'A-aula', A_, 'salting in', 1, "lâmina 1; Marzzoco cap. 2",
    extra='This is the rising left part of the solubility curve, before salting out begins.', itens=['L1c'], lacuna=LAC_),
 au('sulfato-primeira', '<b>Ammonium sulfate</b> precipitation is often the {{c1::first}} step of a purification, because it is cheap and handles large volumes', 'A-aula', A_, 'sulfato de amônio na 1ª etapa', 1, "lâmina 1; Lehninger 3.3; IQUSP lab",
    extra='Columns are used later, when the sample is already smaller.', itens=['L1d', 'F4-1', 'F70-1'], lacuna=LAC_),
 au('ordem-etapas', 'Cheap, high-capacity steps come first in a <b>purification</b> and expensive, high-resolution {{c1::columns}} come last, when the sample is already small', 'A-aula', A_, 'ordem das etapas', 1, "lâmina 1; Lehninger 3.3",
    extra='The amount of column material grows with the size of the sample.<br>A crude extract would also saturate and clog an affinity column.', itens=['F69-2'], lacuna=LAC_),
 au('pi-solubilidade', 'A protein is least soluble at its <b>isoelectric point</b>, because with no net charge its molecules do not {{c1::repel}} each other', 'A-aula', A_, 'solubilidade mínima no pI', 1, "lâmina 1; resumo de veterano P1; Marzzoco cap. 2",
    extra='Away from the pI all molecules carry the same sign of charge and stay apart in solution.', itens=['F10-2'], lacuna=LAC_),
 au('solventes', '<b>Ethanol</b> or acetone also precipitate proteins, and they are used ice-cold so that they do not {{c1::denature}} them', 'R-detalhe', A_, 'solventes orgânicos precipitam', 1, "lâmina 1; Marzzoco cap. 2",
    extra='They lower the dielectric constant of the water, so charged proteins attract each other more.', itens=['F70-2'], lacuna=LAC_),
 au('dialise', '<b>Dialysis</b> removes ammonium sulfate from a protein sample, because the membrane lets {{c1::small solutes}} through and retains the protein', 'A-aula', A_, 'diálise tira o sal', 1, "lâmina 1; Lehninger 3.3; Marzzoco cap. 2",
    extra='The bag is placed in a large volume of buffer, and salt leaves until it is equal inside and outside.', itens=['F69-1', 'F10-4'], lacuna=LAC_),
 # B2 Cromatografia (folheto 2)
 ak('gelfilt-tamanho', 1560340246706, 'A-aula', A_, 'filtração em gel separa por tamanho', 2, "lâmina 2", itens=['L2b']),
 ak('gelfilt-primeiro', 1560340452633, 'A-aula', A_, 'grandes saem primeiro', 2, "lâmina 2; P1 2020 Q14", itens=['L2b', 'F13-2']),
 au('gelfilt-porque', 'In <b>gel filtration</b>, small proteins leave the column last because they {{c1::enter the pores}} of the beads and take a longer path', 'V-prova', A_, 'por que a pequena sai depois', 2, "lâmina 2; P1 2020 Q14; compostas Q2",
    extra='Large proteins cannot enter, so they flow around the beads and come out first.<br>Charge and pI play no part, so in an exam only the mass decides the order.<br><br>' + IMG('2b'), itens=['L2b', 'F13-2', 'F16-1'], lacuna=LAC_),
 ak('troca-carga', 1560340506414, 'A-aula', A_, 'troca iônica separa por carga', 2, "lâmina 2", itens=['L2c']),
 ak('troca-anionica', 1560341468578, 'A-aula', A_, 'troca aniônica: esferas positivas', 2, "lâmina 2; P1 2020 Q15", itens=['L2c', 'F13-3']),
 ak('troca-cationica', 1560341591474, 'A-aula', A_, 'troca catiônica: esferas negativas', 2, "lâmina 2; Lehninger problema 3-1", itens=['L2c', 'F69-5']),
 au('troca-pi', 'On a <b>negatively charged</b> (cation-exchange) resin, a protein is retained only when the buffer pH is {{c1::below}} its pI, because then it is positive', 'V-prova', A_, 'pH × pI decide quem fica', 2, "lâmina 2; compostas Q2; banco q-0344",
    extra='At pH 6, proteins with pI 4 are negative and pass straight through, while those with pI 7 and 9 bind.<br>On a positive resin the rule is reversed.<br><br>' + IMG('2c'), itens=['F16-1', 'F17-1', 'L2c'], lacuna=LAC_),
 au('troca-eluicao', 'Proteins bound to an <b>ion-exchange resin</b> are released by raising the {{c1::salt}} concentration, whose ions compete for the charged groups of the resin', 'A-aula', A_, 'sal solta a proteína retida', 2, "lâmina 2; Liao; Lehninger 3.3",
    extra='Changing the pH also works, because it changes the charge of the protein itself.', itens=['L2c', 'F63-1'], lacuna=LAC_),
 au('troca-ordem-sal', 'In <b>ion exchange</b> with a rising salt gradient, the bound protein that comes out last is the one with the {{c1::strongest charge}} opposite to the resin', 'V-prova', A_, 'ordem de eluição pelo sal', 2, "lâmina 2; P1 2020 Q15; compilado 2023 Q1",
    extra='On a positive (anion-exchange) resin at pH 6, the last protein out is the most negative, so it has the lowest pI.<br>Weakly charged proteins need little salt and come out first.', itens=['F13-3', 'F14-1', 'F6-1', 'F35-1'], lacuna=LAC_),
 au('resinas', '<b>DEAE</b>-cellulose carries positive amino groups, so it binds {{c1::negatively}} charged proteins', 'R-detalhe', A_, 'DEAE e CM', 2, "lâmina 2; Marzzoco cap. 2; IQUSP lab",
    extra='CM (carboxymethyl) cellulose carries negative carboxylates and binds positive proteins.<br>So DEAE is an anion exchanger and CM a cation exchanger.', itens=['F4-1'], lacuna=LAC_),
 au('afinidade-eluicao', 'In <b>affinity chromatography</b>, the bound protein is released by adding the {{c1::free ligand}}, which competes with the ligand attached to the beads', 'A-aula', A_, 'afinidade: eluição com ligante livre', 2, "lâmina 2; Liao; Lehninger 3.3",
    extra='Only the target protein binds, so one affinity step can enrich it thousands of times.<br>High salt can also weaken the binding.<br><br>' + IMG('2d'), itens=['L2d', 'F63-1'], lacuna=LAC_),
 au('afinidade-ligantes', 'The ligand on an <b>affinity column</b> for an enzyme can be its substrate, a product or a {{c1::competitive inhibitor}}', 'R-detalhe', A_, 'que ligante usar', 2, "lâmina 2; Marzzoco cap. 2",
    extra='For an antibody, the ligand is its antigen.<br>The ligand only has to bind the target specifically and reversibly.', itens=['F70-3'], lacuna=LAC_),
 ak('hplc', 1560313918423, 'R-detalhe', A_, 'HPLC com bombas e pressão', 2, "lâmina 2; Lehninger 3.3", itens=['F69-7']),
 # B3 Eletroforese (folhetos 3 e 4)
 ak('eletroforese', 1560394911447, 'A-aula', A_, 'eletroforese: tamanho e carga', 3, "lâmina 3", itens=['L3a']),
 sh(1794534477782, 'azul', A_, 'acima do pI migra para o ânodo', 3, "nota NEBLI viva (Aminoácidos 06): a regra de carga da lâmina 3", itens=['L3a', 'F15-1', 'F5-1']),
 sh(1794534478608, 'azul', A_, 'eletroforese do soro por carga', 3, "nota NEBLI viva (Aminoácidos 06): a eletroforese do soro da lâmina 3", itens=['L3a']),
 au('soro-albumina', 'In <b>serum protein electrophoresis</b> at alkaline pH, {{c1::albumin}} runs farthest toward the anode, because it has the lowest pI of the serum proteins', 'A-aula', A_, 'albumina corre mais', 3, "lâmina 3; Exercícios I q2",
    extra='The bands follow from albumin through the α1, α2 and β globulins to the γ globulins, which barely move.<br>A disease that changes one fraction changes the tracing.<br><br>' + IMG('3a'), itens=['L3a'], lacuna=LAC_),
 ak('ief', 1560439636770, 'A-aula', A_, 'focalização isoelétrica: gradiente de pH', 3, "lâmina 3", itens=['L3b']),
 au('ief-para', 'In <b>isoelectric focusing</b>, a protein stops where the pH equals its pI because its {{c1::net charge}} is zero there', 'A-aula', A_, 'por que para no pI', 3, "lâmina 3; compilado 2023 Q2; Lehninger 3.3",
    extra='If it drifts away it picks up charge of the opposite sign and is pulled back, so it focuses into a sharp band.<br>The pI comes from the balance of acidic and basic residues.<br><br>' + IMG('3b'), itens=['L3b', 'F6-2'], lacuna=LAC_),
 au('ief-mutante', 'Replacing one <b>Asp</b> with Asn changes neither the size nor the activity of an enzyme, but removes a negative charge, so the mutant is separated by {{c1::isoelectric focusing}}', 'V-prova', A_, 'mutação de carga → IEF', 3, "lâmina 3; P1 2020 Q13 (gabarito c)",
    extra='SDS-PAGE and gel filtration see the same mass, and an affinity column sees the same binding.<br>Only a method based on charge or pI tells them apart.', itens=['F13-1'], lacuna=LAC_),
 au('variante-pi', 'An amino acid <b>substitution</b> shifts the pI of a protein only if it changes a {{c1::charge}}, as Glu to Val does in sickle hemoglobin', 'V-prova', A_, 'troca com carga muda o pI', 3, "lâmina 3; compilado 2023 Q8b; lista P1 3",
    extra='Val to Glu adds a negative charge and Lys to Asn removes a positive one, so both shift the pI.<br>Replacing a neutral residue with another neutral one leaves it unchanged.', itens=['F6-3', 'F21-1', 'F5-2'], lacuna=LAC_),
 ak('pequena-rapida', 1560434370076, 'A-aula', A_, 'pequenas migram mais rápido', 3, "lâmina 3", itens=['L3c']),
 ak('poliacrilamida', 1560434958406, 'R-detalhe', A_, 'poliacrilamida para proteínas', 3, "lâmina 3", itens=['L3c']),
 ak('sds-massa', 1560438361231, 'A-aula', A_, 'SDS-PAGE separa só pela massa', 3, "lâmina 3", itens=['L3d']),
 au('sds-porque', '<b>SDS</b> binds along the polypeptide in proportion to its length, so every protein gets the same {{c1::charge-to-mass ratio}} and only size decides how far it runs', 'V-pilar', A_, 'por que o SDS iguala a carga', 3, "lâmina 3; Lehninger 3.3; Marzzoco cap. 2",
    extra='About one SDS per one or two residues swamps the protein’s own charge.<br>SDS also unfolds the chain into a rod, so shape no longer matters.<br><br>' + IMG('3d'), itens=['L3d'], lacuna=LAC_),
 ak('mercaptoetanol', 1560438690776, 'A-aula', A_, 'redutor quebra dissulfetos', 3, "lâmina 3; banco q-0350", itens=['Q0350']),
 au('sds-dtt', '<b>SDS</b> alone does not break {{c1::disulfide}} bonds, so chains linked by them run as a single band until a reducing agent such as DTT is added', 'V-prova', A_, 'SDS com e sem redutor', 3, "lâmina 3; banco q-0350; compostas respostas",
    extra='A 180 kDa band without DTT that becomes 90 kDa with DTT is two 90 kDa chains joined by a disulfide.<br>Bands that do not change are separate chains with no disulfide.', itens=['Q0350', 'F12-1', 'F17-1'], lacuna=LAC_),
 au('nativa-cadeia', '<b>Gel filtration</b> gives the mass of the native protein, while <b>SDS-PAGE</b> gives the mass of each {{c1::polypeptide chain}}', 'V-prova', A_, 'massa nativa × massa da cadeia', 3, "lâmina 3; banco q-0350; apostila; Lehninger 3.3",
    extra='A 240 kDa enzyme that gives one 60 kDa band is a tetramer of identical chains.<br>A 400 kDa protein giving 160, 90 and 60 kDa with DTT is 160 + 90 + 90 + 60.', itens=['F2-1', 'Q0350', 'F69-6'], lacuna=LAC_),
 au('opostos', 'Small proteins come out last in <b>gel filtration</b> but run {{c1::farthest}} in <b>SDS-PAGE</b>', 'A-aula', A_, 'tamanho ordena em sentidos opostos', 3, "lâmina 3; Alberts Problems 8-31",
    extra='In the column, small proteins are delayed inside the beads.<br>In the gel, the mesh holds back the large ones, and every protein has to pass through it.', itens=['AL-1'], lacuna=LAC_),
 au('log-massa', 'In <b>SDS-PAGE</b>, the logarithm of the molecular mass falls on a {{c1::straight line}} against the distance migrated, so marker proteins give the mass of an unknown', 'R-detalhe', A_, 'régua de massa do SDS-PAGE', 3, "lâmina 3; Lehninger 3.3; Alberts Problems 8-42",
    extra='The positive pole is at the bottom of the gel, because the SDS-coated proteins are negative.', itens=['AL-2'], lacuna=LAC_),
 au('analitica', '<b>Electrophoresis</b> is mostly used to check {{c1::purity}} and estimate mass and pI, not to purify, because it tends to damage the protein', 'A-aula', A_, 'eletroforese é analítica', 3, "lâmina 3; Lehninger 3.3",
    extra='After each purification step, fewer bands on the gel show that contaminants were removed.', itens=['F69-4'], lacuna=LAC_),
 au('bidimensional', ORG('<b>Two-dimensional electrophoresis</b>, in order:<br><br>- first, separating by isoelectric point: {{c1::isoelectric focusing}}<br>- then, at right angles, separating by mass: {{c1::SDS-PAGE}}'), 'V-pilar', A_, 'as duas dimensões em ordem', 4, "lâmina 4; Lehninger 3.3; Liao",
    extra='Focusing must come first, because SDS would mask the charge.<br>Each protein ends up as one spot with its own pI and mass.<br><br>' + IMG('4'), itens=['L4'], lacuna=LAC_, organizador=True),
 au('bidim-resolve', 'A <b>two-dimensional gel</b> separates proteins of the same mass that differ in {{c1::isoelectric point}}, which a single SDS gel cannot', 'A-aula', A_, 'por que 2D resolve mais', 4, "lâmina 4; Lehninger 3.3",
    extra='Thousands of cell proteins can be resolved on one gel.<br>Spots can then be cut out and identified by mass spectrometry.', itens=['F69-8'], lacuna=LAC_),
 au('atividade-especifica', '<b>Specific activity</b> is the number of enzyme units per milligram of {{c1::total protein}}, and it rises at each successful purification step', 'V-pilar', A_, 'atividade específica', 4, "lâmina 4; Lehninger 3.3; Marzzoco cap. 5",
    extra='One unit converts 1 µmol of substrate per minute.<br>The fold purification is the final specific activity divided by that of the crude extract.', itens=['F69-3'], lacuna=LAC_),
 au('pura', 'An enzyme is considered <b>pure</b> when another purification step no longer {{c1::increases}} its specific activity', 'A-aula', A_, 'quando está pura', 4, "lâmina 4; Lehninger 3.3; Marzzoco cap. 5",
    extra='A single band on an SDS gel confirms it.<br>Then every milligram of protein in the sample is the enzyme itself.', itens=['F69-3'], lacuna=LAC_),
 au('rendimento', 'During a purification, <b>total activity</b> and yield {{c1::fall}} at every step, even as specific activity rises', 'A-aula', A_, 'rendimento cai', 4, "lâmina 4; apostila; Lehninger 3.3",
    extra='Some enzyme is always lost or inactivated.<br>A good step removes much more contaminating protein than enzyme activity.', itens=['F2-2', 'F69-3'], lacuna=LAC_),
 au('rev-fases', 'In <b>column chromatography</b>, the sample moves down in a buffer, the {{c1::mobile phase}}, and is held back to different degrees by the beads of the matrix, the {{c1::stationary phase}}', 'A-aula', A_, 'fase móvel e estacionária', 2, "lâmina 2; Lehninger 3.3",
    extra='The matrix decides the criterion: pores for size, charged groups for charge, a fixed ligand for affinity.<br>Each protein comes out at a different time, so the fractions are collected and tested.', itens=['L2a'], lacuna=LAC_),
 au('rev-q14', 'Urease (483 kDa), catalase (248 kDa), hemoglobin (65 kDa) and lactoglobulin (37 kDa), with different pI values, run through a <b>gel-permeation</b> column at pH 6.5. They come out in order of decreasing {{c1::mass}}', 'V-prova', A_, 'P1 2020 Q14 aplicada', 2, "lâmina 2; P1 2020 Q14",
    extra='So urease comes out first and lactoglobulin last.<br>The large ones cannot enter the pores and leave first.<br>The pI values and the pH of the buffer are distractors.', itens=['F13-2'], lacuna=LAC_),
 au('rev-q15', 'Four proteins come off an <b>anion-exchange</b> column at pH 6 one after another as KCl rises. The last one, which needs the most salt, has the {{c1::lowest}} pI', 'V-prova', A_, 'P1 2020 Q15 aplicada', 2, "lâmina 2; P1 2020 Q15; compilado 2023 Q1",
    extra='A positive resin holds negative proteins, and the more negative one binds harder.<br>At pH 6 every bound protein is negative, so its pI is below 6.<br>So the pI falls from the first protein out to the last (P1 2020 Q15: pI of A above B, C and D).', itens=['F13-3', 'F14-1', 'F6-1', 'F35-1'], lacuna=LAC_),
 au('rev-q2', 'On a <b>negatively charged</b> resin at pH 6, a protein with pI 4 is not retained, and a protein with pI 9 needs the {{c1::most salt}} to come off', 'V-prova', A_, 'compostas Q2 aplicada', 2, "lâmina 2; compostas Q2",
    extra='The two pI 4 proteins are negative and pass straight through, pI 7 is weakly positive and needs little salt, pI 9 is strongly positive.<br>In gel filtration the order would be 300, 200, then the two of 120 together.', itens=['F16-1', 'F17-1'], lacuna=LAC_),
 au('rev-ief-polos', 'In an <b>isoelectric focusing</b> gel the acidic end of the pH gradient is at the {{c1::anode}}, so proteins with a low pI stop closest to it', 'A-aula', A_, 'polos da IEF', 3, "lâmina 3",
    extra='The cathode end is basic (pH 10 in the slide) and the anode end is acidic (pH 3).<br>A protein starting anywhere moves until the pH equals its pI.', itens=['L3b'], lacuna=LAC_),
 au('rev-glu-lys', 'At pH 8.6 a protein is negative and runs toward the anode. If one <b>Glu</b> is replaced by Lys, the protein is less negative and runs {{c1::more slowly}}', 'A-aula', A_, 'troca de carga muda a mobilidade', 3, "lâmina 3; lista P1 3",
    extra='Losing a negative charge and gaining a positive one bring the net charge closer to zero, so the mobility falls.<br>Glu in place of Val would make it more negative and faster.', itens=['F5-2'], lacuna=LAC_),
 au('rev-fator', 'The <b>purification factor</b> is the final specific activity divided by the specific activity of the {{c1::crude extract}}', 'A-aula', A_, 'fator de purificação', 4, "lâmina 4; apostila; Lehninger 3.3",
    extra='A step series that takes the specific activity from 5 to 1,800 U/mg gives a 360-fold purification, even if only 27% of the starting activity remains.<br>The most effective step is the one with the largest jump in specific activity.', itens=['F2-2'], lacuna=LAC_),
]

CORRECOES = {"abundante": ["<div data-nebli-organizacao=\"true\"><b>Purification</b> starts from the tissue where the protein is most abundant:<br><br>- hemoglobin: {{c1::red blood cells}}<br>- myoglobin: {{c1::muscle}}<br>- albumin: {{c1::serum}}</div>", "A cell or plasma holds thousands of different proteins.<br>The richer the starting material, the fewer steps are needed."], "extrato": ["<b>Purification</b> begins by breaking the cells in an isotonic medium and separating the {{c1::crude extract}} from debris by centrifugation", "Isotonic medium keeps the organelles from bursting.<br>Differential centrifugation can also isolate a single organelle before the protein steps."], "salting-in": ["A little <b>salt</b> raises protein solubility because its ions shield the attractions between protein molecules, which is called {{c1::salting in}}", "This is the rising left part of the solubility curve, before salting out begins."], "sulfato-primeira": ["The salt most used to precipitate proteins in the <b>first</b> step of a purification is {{c1::ammonium sulfate}}", "It is cheap and very soluble, so it handles large volumes.<br>It also stabilizes the native structure, so the precipitate redissolves with its activity.<br>Columns come later, when the sample is already smaller."], "pi-solubilidade": ["A protein's <b>solubility</b> is lowest at the pH where its molecules stop <u>repelling</u> each other, the {{c1::isoelectric point}}", "At the pI the net charge is zero.<br>Away from it all molecules carry the same sign of charge and stay apart in solution."], "solventes": ["<b>Ethanol</b> and acetone precipitate proteins by lowering the {{c1::dielectric constant}} of the water, and are used ice-cold", "Charged proteins then attract each other more and aggregate.<br>The cold keeps them from denaturing."], "dialise": ["<div data-nebli-organizacao=\"true\">Removing <b>ammonium sulfate</b> from a protein sample:<br><br>- semipermeable bag in a large volume of buffer: {{c1::dialysis}}<br>- column of beads whose pores exclude the protein: {{c1::gel filtration}}</div>", "In dialysis, salt leaves the bag until it is equal inside and outside, and the protein stays.<br>In gel filtration, the protein comes out first and the small ions much later."], "resinas": ["<div data-nebli-organizacao=\"true\"><b>Ion-exchange</b> resins made of cellulose:<br><br>- DEAE, with positive amino groups: {{c1::anion}} exchanger<br>- CM, with negative carboxylate groups: {{c1::cation}} exchanger</div>", "DEAE is diethylaminoethyl and CM is carboxymethyl.<br>The name follows the ion that is exchanged, so an anion exchanger holds negative proteins."], "afinidade-eluicao": ["In <b>affinity chromatography</b>, only the target protein binds the beads, and it is released by adding a high concentration of {{c1::free ligand}}", "The free ligand competes with the ligand fixed on the beads.<br>High salt can also weaken the binding.<br>One affinity step can enrich the target thousands of times.<br><br><img src=\"bq11-s2d.png\" style=\"width:100%;max-width:700px;height:auto\">"], "afinidade-ligantes": ["On an <b>affinity column</b> for an antibody, the ligand fixed to the beads is its {{c1::antigen}}", "For an enzyme, the ligand can be its substrate, a product or a competitive inhibitor.<br>The ligand only has to bind the target specifically and reversibly."], "soro-albumina": ["In <b>serum protein electrophoresis</b> at alkaline pH, the bands run from albumin at the anode through the α1, α2 and β globulins to the {{c1::γ globulins}}, which barely move", "Albumin runs farthest because it has the lowest pI of the serum proteins.<br>A disease that changes one fraction changes the pattern.<br><br><img src=\"bq11-s3a.png\" style=\"width:100%;max-width:700px;height:auto\">"], "ief-para": ["<b>Isoelectric focusing</b> separates proteins by their pI, which comes from the balance of {{c1::acidic and basic}} amino acids", "A protein stops where the pH equals its pI because its net charge is zero.<br>If it drifts away it gains the opposite charge and is pulled back, so it focuses into a sharp band.<br><br><img src=\"bq11-s3b.png\" style=\"width:100%;max-width:700px;height:auto\">"], "ief-mutante": ["Which method separates an enzyme from its <b>Asp to Asn mutant</b>, which has the same mass and the same substrate affinity but a different pI? {{c1::Isoelectric focusing}}", "Asp to Asn removes a negative charge, so the pI rises.<br>SDS-PAGE and gel filtration read mass, and affinity reads the active site.<br>Ion exchange would also work, but the question did not offer it."], "variante-pi": ["<b>Glu to Val</b>, Val to Glu and Lys to Asn all shift the pI of a protein, because each one adds or removes a {{c1::charge}}", "Glu to Val removes a negative charge, Val to Glu adds one, and Lys to Asn removes a positive one.<br>A neutral residue replaced by another neutral one leaves the pI unchanged."], "sds-dtt": ["<b>SDS</b> does not break covalent cross-links. A 180 kDa band without DTT that becomes 90 kDa with DTT is two chains joined by {{c1::disulfide}} bonds", "DTT reduces the S-S bonds, so SDS alone leaves them intact.<br>A band that does not change with DTT is a chain with no disulfide to a neighbor."], "nativa-cadeia": ["<b>Gel filtration</b> gives 400 kDa for a protein, and SDS-PAGE with DTT gives bands of 160, 90 and 60 kDa. The 90 kDa band was 180 kDa without DTT, so the protein has {{c1::four}} chains", "Gel filtration gives the native mass, SDS-PAGE the mass of each chain.<br>The 180 band is two 90 chains joined by S-S, so 160 + 90 + 90 + 60 = 400.<br>A 240 kDa enzyme with one 60 kDa band is a tetramer."], "opostos": ["<div data-nebli-organizacao=\"true\"><b>Small proteins</b> in two methods that separate by size:<br><br>- gel filtration, where they enter the bead pores: come out {{c1::last}}<br>- SDS-PAGE, where they cross the gel mesh easily: run {{c1::farthest}}</div>", "Size orders both methods, in opposite directions.<br>In the column the beads delay the small ones, and in the gel the mesh holds back the large ones."], "analitica": ["<b>Electrophoresis</b> is {{c1::analytical}}: it shows purity, mass and pI, but it is not used to purify because it can damage the protein", "After each purification step, fewer bands on the gel show that contaminants were removed.<br>Electrophoretic methods can alter the protein structure, and simpler preparative methods exist."], "bidimensional": ["<div data-nebli-organizacao=\"true\"><b>Two-dimensional electrophoresis</b>, in order:<br><br>- first, in a strip with a pH gradient: {{c1::isoelectric focusing}}<br>- then, at right angles, in a gel with detergent: {{c1::SDS-PAGE}}</div>", "Focusing must come first, because SDS would mask the charge.<br>Each protein ends up as one spot with its own pI and mass.<br><br><img src=\"bq11-s4.png\" style=\"width:100%;max-width:700px;height:auto\">"], "pura": ["An enzyme is considered <b>pure</b> when another purification step no longer raises its {{c1::specific activity}}", "A single band on an SDS gel confirms it.<br>Then every milligram of protein in the sample is the enzyme itself."], "rendimento": ["In a <b>purification</b>, the percentage of the starting activity that remains is the {{c1::yield}}, and it falls at every step while the specific activity rises", "Some enzyme is always lost or inactivated.<br>A good step removes much more contaminating protein than enzyme activity."]}
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _f, _v = CORRECOES[_c['key']]
        _org = 'data-nebli-organizacao' in _f
        _f = _re.sub(r'^<div data-nebli-organizacao="true">(.*)</div>$', r'\1', _f)
        _c['text'] = ORG(_f) if _org else _f
        _c['extra'] = _v
        if _org: _c['organizador'] = True

# Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01; revisao-bioquimica-uc01-2026-11-14/aplicado-bq11.json): chaves bqr-
BQR_RETIRAR = {"gelfilt-porque", "rev-q2", "pequena-rapida", "sds-dtt", "rev-fator"}  # motivos em retirado-motivos.json
CARDS[:] = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
RPE_ = "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): " + LAC_
ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
CARDS += [
 au('bqr-sai-primeiro', ORGD('<b>Purification columns</b>: which protein comes out <u>first</u><br><br>- gel filtration: the {{c1::largest}} one<br>- ion exchange with rising salt: the {{c1::least charged}} bound protein<br>- affinity chromatography: the proteins that {{c1::do not bind}} the ligand'), 'A-aula', A_, 'quem sai primeiro em cada coluna', 2, "lâmina 2; P1 2020 Q14 e Q15; caderno P1 q.108; compilado 2023 Q1",
    extra='Proteins with the same charge as the resin are not retained and pass straight through.<br>The target leaves the affinity column last, displaced by free ligand.', itens=['L2b', 'L2c', 'L2d', 'F13-2', 'F13-3'], lacuna=RPE_, organizador=True),
]
for _c in CARDS:
    if _c["key"] == "gelfilt-primeiro":
        _c["extra_add"] = "Charge and pI do not matter here, so only the mass sets the order.<br><br>" + IMG('2b')
    if _c["key"] == "nativa-cadeia":
        _c["itens"] = list(dict.fromkeys(_c["itens"] + ['F12-1', 'F17-1']))
    if _c["key"] == "troca-pi":
        _c["extra"] = 'At pH 6, proteins with pI 4 are negative and pass straight through, while those with pI 7 and 9 bind.<br>On a positive resin the rule is reversed.<br>Gel filtration would order these proteins by mass instead, largest first.<br><br>' + IMG('2c')
        _c["itens"] = list(dict.fromkeys(_c["itens"] + ['F16-1', 'F17-1']))
    if _c["key"] == "resinas":
        _c["extra"] += "<br>Q-Sepharose (positive) and S-Sepharose (negative) are newer resins that work the same way."
    if _c["key"] == "abundante":
        _c["extra"] += "<br>Today many proteins are made from their cloned gene in fast-growing cells, which gives a rich starting material."
    if _c["key"] == "rev-ief-polos":
        _c["extra"] = "The cathode end is basic (about pH 10) and the anode end acidic (about pH 3).<br>A protein starting anywhere moves until the pH equals its pI."
REESCRITA_MOTIVOS.update({k: {"Extra": "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): linha da aula acrescentada ao Extra sem apagar o original"} for k in ("gelfilt-primeiro",)})

finalizar(CARDS, HERE, BUSCA)

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"sds-massa": "ganho: regra do SDS-PAGE (AnKing), não a ordem da permeação em gel da Q14", "rev-q14": "ganho: aplicação da Q14 com as quatro proteínas, não a regra geral do SDS-PAGE", "ief": "ganho: AnKing da focalização (para no pI), não a solubilidade mínima", "troca-eluicao": "ganho: o sal solta a proteína da resina de troca iônica, não tira sal da amostra", "bidim-resolve": "ganho: por que o gel 2D separa mais que um SDS sozinho", "pura": "ganho: critério de pureza pela atividade específica, não solubilidade"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq11-s1d.png": "lâmina 1: curva de solubilidade × sal (salting in e out) e agregação pelo sulfato de amônio", "bq11-s2b.png": "lâmina 2: coluna de filtração em gel, esferas porosas e grandes saindo primeiro", "bq11-s2c.png": "lâmina 2: coluna de troca iônica com esferas negativas e proteínas por carga", "bq11-s2d.png": "lâmina 2: coluna de afinidade, ligante na esfera e eluição", "bq11-s3a.png": "lâmina 3: eletroforese do soro, frações e traçado normal × patológico", "bq11-s3b.png": "lâmina 3: focalização isoelétrica, proteínas parando no seu pI ao longo do tempo", "bq11-s3d.png": "lâmina 3: SDS cobre a cadeia com carga negativa e as pequenas correm mais", "bq11-s4.png": "lâmina 4: gel 2D, focalização na fita e SDS-PAGE perpendicular"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "purificar uma proteína explorando solubilidade, tamanho, carga e afinidade; analisar por eletroforese (carga, pI, massa, 2D) e acompanhar pela atividade específica", "centrais": [["purificacao", "rev-q14", "rev-q15", "propriedades", "salting-out", "troca-pi", "troca-ordem-sal", "ief-mutante", "variante-pi", "sds-porque", "nativa-cadeia", "bidimensional", "atividade-especifica"]], "exemplos": ["abundante", "resinas", "afinidade-ligantes", "solventes"], "outras_aulas": ["pI e carga dos aminoácidos (06 Aminoácidos, 08 Proteínas I)", "desnaturação por detergente (09 Proteínas II)", "variantes de hemoglobina (12/13)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
from nebli.spec_lib import _call as _ac
_srcs = {c["src"]: c for c in CARDS if c["kind"] == "text"}
for _n in _ac("notesInfo", notes=list(_srcs)):
    _t = _n["fields"]["Text"]["value"]
    _novo = _re.sub(r"\{\{c(\d+)::(.*?)\}\}", lambda m: "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|strong|em)>", "", m.group(2)) + "}}", _t, flags=_re.S)
    if _novo != _t:
        _c = _srcs[_n["noteId"]]
        _c["text"] = _novo
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = "formatação tirada de dentro da lacuna (gate 7); texto igual"
for _c in CARDS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"})
for _c in CARDS:
    if _c["kind"] == "text":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).setdefault("Extra", "crédito ou figura pequena retirados de baixo da figura (MODELOS C5, gate 8); conteúdo igual")
        REESCRITA_MOTIVOS[_c["key"]].setdefault("Text", "formatação tirada de dentro da lacuna (gate 7); texto igual")

# conferência de fim de UC (14/11): correções de formatação do revisor independente e limpeza de clínica
FIMUC = {"rev-q15": [None, "A positive resin holds negative proteins, and the more negative one binds harder.<br>At pH 6 every bound protein is negative, so its pI is below 6.<br>So the pI falls from the first protein out to the last."], "rev-q2": [None, "A pI 4 protein is negative at pH 6 and passes straight through.<br>A pI 7 protein is weakly positive and needs little salt, while pI 9 is strongly positive and holds on longest.<br>Gel filtration would order the same proteins by mass, not by charge."], "soro-albumina": [None, "Albumin runs farthest because it has the lowest pI of the serum proteins.<br>The γ globulins barely move."]}
for _c in CARDS:
    if _c["key"] in FIMUC:
        _t, _x = FIMUC[_c["key"]]
        if _t:
            _c["text"] = ORG(_t[4:]) if _t.startswith("ORG:") else _t
            if _t.startswith("ORG:"): _c["organizador"] = True
        if _x is not None: _c["extra"] = _x

# formatação final independente (15/11, gate 12): correções do revisor de formatação (texto, extra); None = não mexe
FMTFINAL = {"soro-albumina": ["In <b>serum protein electrophoresis</b> at alkaline pH, the bands run from albumin at the anode through the α1, α2 and β globulins to the γ globulins, which {{c1::barely move}}", "Albumin runs farthest because it has the lowest pI of the serum proteins.<br>The γ globulins are the least negative at this pH, so the anode pulls them least."]}  # γ saía pela sequência α1, α2, β e o verso repetia a frente (MODELOS B3, C3)
for _c in CARDS:
    if _c["key"] in FMTFINAL:
        _t, _x = FMTFINAL[_c["key"]]
        if _t: _c["text"] = _t
        if _x is not None: _c["extra"] = _x
