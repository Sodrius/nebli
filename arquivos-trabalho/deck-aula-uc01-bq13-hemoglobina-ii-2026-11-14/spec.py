# Especificação — Hemoglobina II (UC01 P1, Bioquímica; lâminas em folhetos, Hb II = páginas 6 a 9). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
STRIP_IMG = {}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bq13-20261114a"
SHORT = "bq13"
LESSON = "2026-uc01-bioquimica-13-hemoglobina-ii"
DECK = "NEBLI::UC01::P1::Bioquímica::13 Hemoglobina II"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 14/11/2026"
_FIG = ("6b", "6c", "7a", "7b", "7d", "8a", "8b", "8c", "8d")
MEDIA = {f"bq13-s{n}.png": f"img/bq13-s{n}.png" for n in _FIG}
IMG = lambda n: f'<img src="bq13-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (14/11/2026): palavra-chave em AnKing, AnKing-MCAT e Referências Externas (busca/anking.txt, 14 termos); "
         "significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = [
 (1609476914950, "curva da HbF à esquerda (Ankisthesia): repete hbf-afinidade; o porquê placentário está no verso de hbf-serina"),
 (1473375657305, "por que HbF precisa de mais afinidade (AnKing): lacuna longa; entra pelo verso de hbf-serina"),
 (1473388346421, "maior parte do CO2 como bicarbonato (AnKing): lacuna longa; entra pelo organizador co2-formas"),
 (1715807805615, "o que desloca a curva à esquerda (MCAT): enumeração de 4 fatores numa frase; os fatores entram um a um pelo AnKing e no organizador desloca"),
 (1478915969327, "três condições que precipitam a falcização (AnKing): clínica (F-09)"),
 (1478915948370, "doença falciforme > 90% HbS (AnKing): clínica e genética de doença"),
 (1478916072876, "traço falciforme < 50% HbS (AnKing): clínica"),
 (1489975054095, "deficiência de piruvato quinase (AnKing): doença, fora da aula"),
 (1473466743100, "mal das montanhas e alcalose respiratória (AnKing): fisiologia e clínica da altitude, fora"),
 (1473466761107, "eritropoietina na altitude (AnKing): fisiologia renal, fora da aula"),
 (1473388343171, "carbamino-Hb 25% (AnKing): lacuna longa e porcentagem diferente da lâmina (13%); a relação entra no autoral carbamato"),
 (1473388382342, "anidrase carbônica com 4 lacunas (AnKing): lacunas demais; entra pelo AnKing 1475178061443 e pelo autoral anidrase"),
 (1555817823633, "Glu (E) por Val (V) (MCAT): letras soltas nas lacunas; o AnKing 1478915927092 cobre"),
 (1558584507987, "HbF sem β (MCAT): repete o AnKing 1473375660370 com lacuna menos precisa"),
 (1554058350661, "HbF maior afinidade (MCAT): repete o AnKing 1473375653665"),
 (1558582531249, "HbF maior afinidade (MCAT): repete o AnKing 1473375653665"),
 (1473385124486, "BPG sobe na altitude (AnKing): repete 1473385132024"),
]
FORA_DO_RECORTE = []
A_ = "A-bq13"
LAC_ = ("busquei em AnKing, AnKing-MCAT e Referências Externas por palavra (Bohr, BPG, dissociation curve, carbamino, bicarbonate, carbonic anhydrase, chloride shift, fetal hemoglobin, sickle, HbS, "
        "temperature hemoglobin, Haldane, deoxyhemoglobin, altitude; busca/anking.txt) e por significado (busca/semantica.jsonl); o que existe entrou como AnKing; nenhum card cobra esta relação do item")

CARDS = [
 # B1 moduladores e Bohr (folhetos 6 e 8)
 au('moduladores', ORG('<b>Hemoglobin</b>: molecules other than O2 that lower its O2 affinity by stabilizing the tense state:<br><br>- protons, in the Bohr effect: {{c1::H+}}<br>- glycolytic by-product bound between the β chains: {{c1::2,3-BPG}}<br>- gas bound to the amino ends of the chains: {{c1::CO2}}'), 'V-pilar', A_, 'moduladores heterotrópicos', 6, "lâmina 6; Liao; Lehninger 5.1",
    extra='They are heterotropic allosteric modulators, because each is a molecule different from O2.<br>None of them binds the heme iron.', itens=['L6a', 'F64-1'], lacuna=LAC_, organizador=True),
 au('fimuc-no', 'Besides H+, 2,3-BPG and CO2, a minor <b>heterotropic modulator</b> of hemoglobin listed on the slide is {{c1::nitric oxide}}', 'R-detalhe', A_, 'NO como modulador', 6, "lâmina 6",
    extra='It is listed in gray on the slide, as a modulator of smaller weight.<br>Like the others, it is a molecule different from O2.', itens=['L6a'], lacuna=LAC_),
 ak('bohr', 1473385014843, 'A-aula', A_, 'efeito Bohr', 6, "lâmina 6", itens=['L6b']),
 ak('direita-afinidade', 1473385001562, 'V-pilar', A_, 'direita = menos afinidade', 6, "lâmina 6", itens=['L6b', 'F16-1']),
 ak('direita-entrega', 1473385008578, 'A-aula', A_, 'direita = mais entrega', 6, "lâmina 6", itens=['L6b']),
 ak('ph-esquerda', 1473385207458, 'A-aula', A_, 'pH alto desloca à esquerda', 6, "lâmina 6; compilado 2023 Q7", itens=['F23-1', 'F16-1']),
 au('bohr-sitio', 'In the <b>Bohr effect</b>, H+ lowers the O2 affinity of hemoglobin without competing for the heme, because it binds {{c1::other residues}} and stabilizes the tense state', 'V-prova', A_, 'H+ e O2 não competem', 6, "lâmina 6; P1 bioquímica 2021",
    extra='The equation HbO2 + H+ ⇌ HHb + O2 does not mean a shared site.<br>H+ binds histidines and the amino ends of the chains, and the ion pairs it forms hold the tense state.<br><br>' + IMG('6b'), itens=['L6b', 'L6c', 'F12-1'], lacuna=LAC_),
 au('ph-curvas', 'At fixed pO2, a <b>hemoglobin</b> curve to the left of the pH 7.4 curve, with more O2 bound, represents hemoglobin at pH {{c1::7.6}}', 'V-prova', A_, 'curvas em pH 7,2 e 7,6', 6, "lâmina 6; P1 2020/2021/2024 Q14; lista P1 q5",
    extra='Fewer protons favor the relaxed state, so affinity rises.<br>The curve to the right, with less O2 bound, is pH 7.2, as in active tissues.', itens=['F16-1', 'F6-1', 'F71-1'], lacuna=LAC_),
 au('alcalose', 'In <b>alkalosis</b> from hyperventilation, hemoglobin O2 affinity rises and its P50 {{c1::decreases}}', 'A-aula', A_, 'alcalose: P50 cai', 6, "lâmina 6; compilado 2023 Q7",
    extra='A higher pH means fewer protons on hemoglobin, so the relaxed state is favored and the curve moves left.<br>A lower P50 means half saturation at a lower pO2.', itens=['F23-1'], lacuna=LAC_),
 au('his146', 'The main residue of the <b>Bohr effect</b> is His146 of the β chain, whose pKa is about 8 in the tense state and about 6.5 in the relaxed state, so the tense state binds more {{c1::protons}}', 'V-pilar', A_, 'His146 muda de pKa', 8, "lâmina 8; Lehninger 5.1",
    extra='Protonated His146 forms an ion pair with Asp94 that holds the tense state.<br>So H+ lowers O2 affinity, and O2 lowers H+ affinity.<br><br>' + IMG('8c'), itens=['L8c', 'F70-1', 'L6c'], lacuna=LAC_),
 au('oxi-acido', '<b>Oxyhemoglobin</b> is a stronger acid than deoxyhemoglobin, so hemoglobin {{c1::releases protons}} when it binds O2 in the lungs', 'V-prova', A_, 'oxi-Hb é ácido mais forte', 8, "lâmina 8; P1 2021 Q16; banco q-0040",
    extra='Deoxyhemoglobin, in the tense state, is the stronger base and takes up H+ in the tissues.<br>This is the reverse reading of the Bohr effect.', itens=['Q0040', 'F15-1', 'L8c'], lacuna=LAC_),
 ak('desoxi-tampao', 1475178204508, 'A-aula', A_, 'desoxi-Hb é o principal tampão intracelular', 8, "lâmina 8", itens=['L8c', 'F63-3']),
 au('cowtown', 'Replacing His146 of the β chain, as in <b>Hb Cowtown</b>, removes an ion pair that holds the tense state, so O2 affinity {{c1::rises}} and the Bohr effect is smaller', 'A-aula', A_, 'Hb Cowtown', 8, "lâmina 8; P1 2024 Q19",
    extra='Without that ion pair, the relaxed state is favored.<br>Protons also have one fewer site to act through.', itens=['F16-2'], lacuna=LAC_),
 # B2 BPG (folhetos 6 e 7)
 ak('bpg-mutase', 1474164900485, 'A-aula', A_, 'BPG vem do 1,3-BPG na hemácia', 6, "lâmina 6", itens=['L6d']),
 ak('bpg-libera', 1555816032943, 'A-aula', A_, 'BPG faz liberar O2', 6, "lâmina 6", itens=['L6d']),
 ak('bpg-direita', 1473385107205, 'A-aula', A_, 'BPG desloca à direita', 7, "lâmina 7", itens=['L7b']),
 ak('bpg-beta', 1473385120151, 'A-aula', A_, 'BPG liga as cadeias β', 7, "lâmina 7", itens=['L7a']),
 au('bpg-cavidade', '<b>2,3-BPG</b> binds the cavity between the β chains of the tense state, lined with {{c1::positive}} residues that attract its negative phosphates', 'V-pilar', A_, 'onde e como o BPG liga', 7, "lâmina 7; compostas respostas; Lehninger 5.1",
    extra='The cavity is lined by His and Lys of both β chains.<br>In the relaxed state the cavity narrows and BPG cannot fit, so BPG stabilizes the tense state.<br><br>' + IMG('7a'), itens=['L7a', 'F18-1', 'F1-1'], lacuna=LAC_),
 au('bpg-um', 'Only {{c1::one}} molecule of <b>2,3-BPG</b> binds each hemoglobin tetramer, unlike O2, which binds four', 'A-aula', A_, 'um BPG por tetrâmero', 7, "lâmina 7; Lehninger 5.1",
    extra='There is a single central cavity between the two β chains.<br>BPG binds far from the hemes, so it acts allosterically.', itens=['F70-3'], lacuna=LAC_),
 au('sem-bpg', 'Without <b>2,3-BPG</b>, hemoglobin binds O2 so tightly that its curve looks almost {{c1::hyperbolic}} and it releases little O2 in the tissues', 'V-prova', A_, 'sem BPG', 7, "lâmina 7; compostas q1; resumo da turma",
    extra='This is why stored blood, which loses BPG, delivers less O2 at first.<br>Normal blood has about 5 mM BPG.<br><br>' + IMG('7b'), itens=['L7b', 'F17-1', 'F63-2'], lacuna=LAC_),
 ak('rpe-altitude-direita', 1473385135804, 'A-aula', A_, 'altitude desloca à direita', 7, "lâmina 7 (seção First Aid curva)", itens=['L7c']),
 ak('bpg-hipoxia', 1473385132024, 'A-aula', A_, 'BPG sobe na hipóxia', 7, "lâmina 7", itens=['L7c', 'F63-1', 'F5-1']),
 ak('bpg-mais-o2', 1555816149006, 'A-aula', A_, 'precisa de mais O2: BPG sobe', 7, "lâmina 7", itens=['L7c']),
 au('altitude', 'At <b>high altitude</b>, O2 delivery to the tissues first falls, and after a few hours the rise in 2,3-BPG lowers hemoglobin affinity and restores the delivered fraction to about {{c1::40%}}', 'A-aula', A_, 'altitude e BPG', 7, "lâmina 7; Lehninger 5.1; Marzzoco",
    extra='BPG barely changes loading in the lungs, where the curve is flat, but increases unloading in the tissues.<br>Lowering affinity can help when O2 is scarce.', itens=['L7c', 'F70-4'], lacuna=LAC_),
 # B3 CO2, temperatura e transporte (folhetos 7 e 8)
 au('carbamato', '<b>CO2</b> binds the amino ends of the globin chains as a {{c1::carbamate}}, which adds a negative charge, releases a proton and stabilizes the tense state', 'A-aula', A_, 'CO2 como carbamato', 7, "lâmina 7; Lehninger 5.1",
    extra='This is carbaminohemoglobin, a covalent but reversible bond.<br>About 13% of blood CO2 travels this way, and the released H+ adds to the Bohr effect.<br><br>' + IMG('7d'), itens=['L7d', 'F70-2'], lacuna=LAC_),
 ak('co2-globina', 1473388363119, 'A-aula', A_, 'CO2 liga a globina', 7, "lâmina 7", itens=['L7d']),
 ak('temp-direita', 1473385100104, 'A-aula', A_, 'temperatura alta desloca à direita', 8, "lâmina 8", itens=['L8a']),
 au('pulmao-tecido', ORG('<b>Hemoglobin</b> exchanges in each place:<br><br>- lungs, with high pO2 and high pH: binds O2 and {{c1::releases H+}}<br>- tissues, with low pO2 and high CO2: releases O2 and {{c1::takes up H+}}'), 'A-aula', A_, 'pulmão × tecido', 8, "lâmina 8; Lehninger 5.1; resumo da turma",
    extra='About 30% of the protons made by metabolism are taken up by hemoglobin.<br>So hemoglobin carries O2 one way and H+ and CO2 the other.<br><br>' + IMG('8b'), itens=['L8b', 'F63-3'], lacuna=LAC_, organizador=False),
 ak('anidrase', 1475178061443, 'A-aula', A_, 'anidrase carbônica forma H2CO3', 8, "lâmina 8", itens=['L8d', 'F70-6']),
 au('cloreto', 'In the tissues, the <b>bicarbonate</b> made inside the red cell leaves into the plasma in exchange for {{c1::chloride}}, and in the lungs the exchange runs the other way', 'A-aula', A_, 'troca HCO3-/Cl-', 8, "lâmina 8",
    extra='Carbonic anhydrase in the red cell turns CO2 and water into H+ and bicarbonate.<br>The H+ stays on deoxyhemoglobin while the bicarbonate travels in the plasma.<br><br>' + IMG('8d'), itens=['L8d', 'F70-6'], lacuna=LAC_),
 au('co2-formas', ORG('<b>CO2 in blood</b> by form:<br><br>- most of it, in the plasma: {{c1::bicarbonate}}<br>- a smaller part, bound to globin amino ends: {{c1::carbaminohemoglobin}}<br>- the least, free in solution: {{c1::dissolved CO2}}'), 'V-pilar', A_, 'formas do CO2 no sangue', 8, "lâmina 8; P1 2021; Lehninger 5.1",
    extra='Carbonic acid itself is not a transport form, because it quickly splits into H+ and bicarbonate.<br>The slide gives about 13% bound to hemoglobin.', itens=['F15-2', 'F14-1', 'F2-1', 'L8d'], lacuna=LAC_, organizador=True),
 ak('rpe-haldane-desoxi', 1473388366794, 'R-detalhe', A_, 'Haldane: desoxi-Hb liga mais CO2 e H+', 8, "lâmina 8 (seção Bootcamp Hemoglobin)", itens=['L8b']),
 ak('rpe-h-desoxi', 1473388394383, 'A-aula', A_, 'H+ da hemácia tamponado pela desoxi-Hb', 8, "lâmina 8 (seção Bootcamp Hemoglobin)", itens=['L8d']),
 ak('haldane', 1473388374224, 'R-detalhe', A_, 'efeito Haldane', 8, "lâmina 8", itens=['L8b']),
 # B4 Variantes (folheto 9)
 ak('hbf-a2g2', 1478834430466, 'A-aula', A_, 'HbF = α2γ2', 9, "lâmina 9", itens=['L9a']),
 ak('hbf-afinidade', 1473375653665, 'A-aula', A_, 'HbF tem mais afinidade', 9, "lâmina 9", itens=['L9a', 'F17-1']),
 ak('rpe-hbf-esquerda', 1473385231162, 'A-aula', A_, 'mais HbF desloca à esquerda', 9, "lâmina 9 (seção First Aid curva)", itens=['L9a']),
 ak('hbf-bpg', 1473375660370, 'A-aula', A_, 'HbF liga menos BPG', 9, "lâmina 9; banco q-0343", itens=['Q0343', 'F11-1']),
 au('hbf-serina', '<b>Fetal hemoglobin</b> binds less 2,3-BPG because its γ chains carry a neutral {{c1::serine}} where the β chains have a positive histidine (143) in the BPG cavity', 'V-prova', A_, 'Ser143 da γ', 9, "lâmina 9; banco q-0343; Aoyama",
    extra='Fewer positive charges hold the negative BPG less well.<br>Higher affinity lets the fetus take O2 across the placenta.<br>So the tense state is less stabilized and fetal hemoglobin takes O2 from maternal hemoglobin.', itens=['Q0343', 'F11-1'], lacuna=LAC_),
 au('altitude-hbf', 'After a day at <b>altitude</b>, BPG has risen. Of fetal hemoglobin and the adult form, the one whose O2 affinity is now lowest is {{c1::HbA}}', 'V-prova', A_, 'altitude × HbF (2023 Q5)', 9, "lâmina 9; compilado 2023 Q5",
    extra='After a day at altitude the BPG level is higher.<br>Adult hemoglobin binds BPG well, while fetal hemoglobin binds it poorly, so the adult form loses the most affinity.', itens=['F39-1'], lacuna=LAC_),
 ak('hbs-glu-val', 1478915927092, 'A-aula', A_, 'HbS: Glu por Val', 9, "lâmina 9", itens=['L9b']),
 sh(1794629474535, 'azul', A_, 'HbS polimeriza desoxigenada', 9, "nota NEBLI viva (Bioquímica 09): a agregação da lâmina 9", itens=['L9c', 'F1-2', 'F70-5']),
 sh(1794629474887, 'azul', A_, 'Val6 encaixa no bolso hidrofóbico', 9, "nota NEBLI viva (Bioquímica 09): por que a HbS polimeriza", itens=['L9c']),
 sh(1794629474284, 'azul', A_, 'mutação na cadeia β', 9, "nota NEBLI viva (Bioquímica 09): a cadeia da lâmina 9", itens=['L9b']),
 au('variantes', 'A <b>hemoglobin variant</b> changes little when the swap is on the {{c1::surface}} and keeps size and charge, but changes function when it breaks a helix, buries a polar residue or removes an ion pair', 'A-aula', A_, 'que troca altera a Hb', 9, "lâmina 9; compilado 2023 Q8; Marzzoco",
    extra='Pro in a helix (Hb Bibba) breaks it.<br>Losing a His that binds BPG raises O2 affinity.<br>HbS is a surface swap, but it adds a hydrophobic patch.', itens=['F7-1', 'F71-2'], lacuna=LAC_),
 au('rev-hbs-relaxed', 'Because only deoxygenated <b>HbS</b> polymerizes, conditions that favor the relaxed state, like high pO2, a higher pH and {{c1::less 2,3-BPG}}, reduce its aggregation', 'A-aula', A_, 'o que reduz a polimerização da HbS', 9, "lâmina 9; P1 2024 Q11",
    extra='The relaxed state lacks the pocket that receives Val6 of another molecule.<br>This is why the fibers need deoxygenation.', itens=['L9c', 'F70-5'], lacuna=LAC_),
 au('rev-hbs-amiloide', '<b>HbS</b> fibers form by a hydrophobic patch fitting into a pocket of another molecule, whereas {{c1::amyloid}} fibers form by β sheets between molecules', 'A-aula', A_, 'fibra de HbS não é amiloide', 9, "lâmina 9; P1 2024 Q18",
    extra='Both are protein aggregates, but held in different ways.<br>The HbS fiber is one patch fitting one pocket, repeated along the strand.', itens=['L9c'], lacuna=LAC_),
 au('rev-hbf-fibra', '<b>Fetal hemoglobin</b> does not join HbS fibers, because its γ chains lack the {{c1::valine}} at position 6 that the mutated β chains carry', 'A-aula', A_, 'HbF não entra na fibra', 9, "lâmina 9; extras",
    extra='HbF is α2γ2, so it has no sticky patch and does not add to the polymer.', itens=['L9a', 'L9c'], lacuna=LAC_),
 au('rev-hbs-cargas', 'Valine replaces glutamate in each β chain of <b>HbS</b>, so the tetramer has {{c1::two}} fewer negative charges and migrates differently in electrophoresis', 'V-prova', A_, 'HbS: duas cargas a menos', 9, "lâmina 9; compilado 2023 Q8b",
    extra='Glu is negative and Val is neutral.<br>Charge changes shift the isoelectric point, as in HbS, Hb Milwaukee and Hb Providence.', itens=['F7-1', 'L9b'], lacuna=LAC_),
 au('rev-providence', 'In <b>Hb Providence</b>, an Asn replaces a Lys that points into the central cavity, so it binds {{c1::2,3-BPG}} less and has a higher O2 affinity', 'A-aula', A_, 'Hb Providence', 9, "lâmina 9; compilado 2023 Q8",
    extra='Losing a positive charge in the cavity weakens BPG binding, so the relaxed state is favored.<br>Hb Cowtown has high affinity for another reason: it loses the ion pair of His146.', itens=['F7-1'], lacuna=LAC_),
 au('rev-cowtown-ph', '<b>Hb Cowtown</b>, with His146 replaced by Leu, separates from HbA at pH 6.0 but not at pH 8.6, because only at pH 6.0 the His is {{c1::protonated}}', 'V-prova', A_, 'Cowtown na eletroforese', 8, "lâmina 8; P1 2024 Q19B",
    extra='His has a pKa near 6, so it carries a positive charge at pH 6.0 and none at pH 8.6.<br>Leu is neutral at any pH, so the charge difference appears only in acid.', itens=['F16-2'], lacuna=LAC_),
 au('rev-cowtown-epo', 'A hemoglobin with very high O2 affinity, such as <b>Hb Cowtown</b>, delivers less O2 to the tissues, and the relative hypoxia raises {{c1::erythropoietin}}', 'R-detalhe', A_, 'afinidade alta e eritropoetina', 8, "lâmina 8; P1 2024 Q19C",
    extra='Higher affinity means less unloading in the tissues.<br>More erythropoietin makes more red cells.', itens=['F16-2'], lacuna=LAC_),
 ak('rpe-frio-esquerda', 1473385216220, 'A-aula', A_, 'frio desloca à esquerda', 8, "lâmina 8 (seção First Aid curva)", itens=['L8a']),
 au('rev-musculo', 'In <b>working muscle</b>, lactic acid acts on hemoglobin through the {{c1::Bohr}} effect and the high CO2 through {{c2::carbamate}} formation, so the curve moves to the right', 'A-aula', A_, 'músculo em exercício', 8, "lâmina 8; Marzzoco; lista P1",
    extra='Both stabilize the tense state, and heat adds to the shift.<br>So the muscle gets more O2 where demand is highest.', itens=['F71-1', 'L8a'], lacuna=LAC_),
 au('rev-estocado', '<b>Stored blood</b> loses {{c1::2,3-BPG}}, so its hemoglobin binds O2 too tightly and delivers less of it to the tissues at first', 'A-aula', A_, 'sangue estocado', 7, "lâmina 7; resumo da turma",
    extra='Without BPG the curve moves left, because the relaxed state is favored.<br>It is the same effect as stripped hemoglobin, with an almost hyperbolic curve.', itens=['F63-2'], lacuna=LAC_),
 au('rev-tampao-bohr', 'In the tissues, H+ binding to His146 of the β chain makes <b>hemoglobin</b> a buffer, and the same binding is the molecular basis of the {{c1::Bohr}} effect', 'A-aula', A_, 'tampão e Bohr: um mecanismo', 8, "lâmina 8; resumo da turma",
    extra='Bohr effect and buffering are one mechanism seen from the O2 side and from the H+ side.<br>About 30% of the H+ made by metabolism is taken up by hemoglobin.', itens=['L8c', 'F63-3'], lacuna=LAC_),
]

CORRECOES = {"moduladores": ["<div data-nebli-organizacao=\"true\"><b>Hemoglobin</b>: non-O2 ligands that lower its O2 affinity by stabilizing the tense state:<br><br>- H+, binding histidines of the globin: the {{c1::Bohr}} effect<br>- glycolytic by-product bound between the β chains: {{c1::2,3-BPG}}<br>- gas bound to the amino ends of the chains: {{c1::CO2}}</div>", "They are heterotropic allosteric modulators, because each is a molecule different from O2.<br>None of the three binds the heme iron.<br>A fourth, minor modulator is nitric oxide (NO)."], "bohr-sitio": ["In the <b>Bohr effect</b>, H+ does <u>not compete with O2 for the heme</u>: it protonates {{c1::histidine}} side chains of the globin and stabilizes the tense state", "The equation HbO2 + H+ ⇌ HHb + O2 does not mean a shared site.<br>Protonated His146 of the β chain pairs with Asp94, and the amino ends also take H+, so these ion pairs hold the tense state.<br><br><img src=\"bq13-s6b.png\" style=\"width:100%;max-width:700px;height:auto\">"], "bpg-cavidade": ["<b>2,3-BPG</b> binds the cavity between the β chains of the tense state, where {{c1::His and Lys}} residues attract its negative phosphates", "Positive charges from both β chains line the cavity.<br>In the relaxed state the cavity narrows and BPG cannot fit, so BPG stabilizes the tense state.<br><br><img src=\"bq13-s7a.png\" style=\"width:100%;max-width:700px;height:auto\">"], "bpg-um": ["Each hemoglobin tetramer binds four O2, one per heme, but {{c1::one}} <b>2,3-BPG</b>, which sits far from the hemes in the central cavity between the β chains", "There is a single central cavity between the two β chains.<br>BPG binds far from the hemes, so it acts allosterically."], "altitude": ["At <b>high altitude</b>, O2 delivery to the tissues first falls, but after a few hours the rise in {{c1::2,3-BPG}} lowers hemoglobin affinity and the delivery recovers", "BPG barely changes loading in the lungs, where the curve is flat, but increases unloading in the tissues.<br>Lowering affinity can help when O2 is scarce."], "his146": ["In the <b>Bohr effect</b>, His146 of the β chain has a pKa of about 6.5 in the relaxed state but about {{c1::8}} in the tense state, where it pairs with Asp94", "A higher pKa means the tense state holds H+ better, so H+ lowers O2 affinity and O2 lowers H+ affinity.<br>Bohr effect and buffering by hemoglobin are one mechanism seen from two sides.<br><br><img src=\"bq13-s8c.png\" style=\"width:100%;max-width:700px;height:auto\">"], "oxi-acido": ["<b>Oxyhemoglobin</b> gives off H+ when it binds O2, so it is a weaker {{c1::base}} than deoxyhemoglobin", "Deoxyhemoglobin, in the tense state, is the stronger base and takes up H+ in the tissues.<br>It is the Bohr effect read from the H+ side."], "pulmao-tecido": ["In the tissues, where pO2 is low and CO2 is high, <b>hemoglobin</b> releases O2 and takes up about {{c1::30%}} of the protons made by metabolism", "In the lungs, with high pO2 and high pH, it binds O2 and releases those protons.<br>This is the Bohr effect seen from the H+ side.<br>So hemoglobin carries O2 one way and H+ and CO2 the other.<br><br><img src=\"bq13-s8b.png\" style=\"width:100%;max-width:700px;height:auto\">"], "cloreto": ["In the tissues, <b>carbonic anhydrase</b> turns the CO2 that enters the red cell into H+ and bicarbonate, and the bicarbonate leaves into the plasma in exchange for {{c1::chloride}}", "The H+ stays inside, buffered by deoxyhemoglobin.<br>In the lungs the path reverses: bicarbonate enters, joins the H+ released by hemoglobin and leaves as CO2.<br><br><img src=\"bq13-s8d.png\" style=\"width:100%;max-width:700px;height:auto\">"], "co2-formas": ["<div data-nebli-organizacao=\"true\"><b>CO2</b> is carried in the blood as:<br><br>- the largest part, in the plasma: {{c1::bicarbonate}}<br>- a smaller part, bound to hemoglobin: {{c1::carbaminohemoglobin}}</div>", "The least part travels as dissolved CO2.<br>Carbonic acid itself is not a transport form, because it quickly splits into H+ and bicarbonate.<br>The slide gives about 13% bound to hemoglobin."], "altitude-hbf": ["After a day at <b>altitude</b>, 2,3-BPG has risen. The hemoglobin whose O2 affinity then falls most is the one that binds BPG better: {{c1::HbA}}", "After a day at altitude the BPG level is higher.<br>Adult hemoglobin binds BPG well, while fetal hemoglobin binds it poorly, so the adult form loses the most affinity."], "variantes": ["A <b>hemoglobin variant</b> changes little when the swap is on the surface and keeps size and charge, but changes function when it breaks a helix, buries a polar residue or removes an {{c1::ion pair}}", "Pro in a helix (Hb Bibba) breaks it.<br>Losing a His that binds BPG raises O2 affinity.<br>HbS is a surface swap, but it adds a hydrophobic patch."]}
for _c in CARDS:
    if _c['key'] in CORRECOES:
        _f, _v = CORRECOES[_c['key']]
        _org = 'data-nebli-organizacao' in _f
        _f = _re.sub(r'^<div data-nebli-organizacao="true">(.*)</div>$', r'\1', _f)
        _c['text'] = ORG(_f) if _org else _f
        _c['extra'] = _v
        if _org: _c['organizador'] = True

# Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01; revisao-bioquimica-uc01-2026-11-14/aplicado-bq13.json): chaves bqr-
BQR_RETIRAR = {"cloreto", "bpg-libera", "rpe-altitude-direita", "bpg-mais-o2", "rev-estocado", "rpe-haldane-desoxi", "rpe-h-desoxi",
               "rpe-frio-esquerda", "rev-tampao-bohr", "rpe-hbf-esquerda"}  # motivos em retirado-motivos.json
_it = {c["key"]: c.get("itens", []) for c in CARDS}
_orfaos = [i for k in BQR_RETIRAR for i in _it.get(k, [])]
CARDS[:] = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
CARDS += [
 ak('bqr-cloreto', 1473388399336, 'A-aula', A_, 'troca HCO3-/Cl- (chloride shift)', 8, "lâmina 8; compilado 2023 q.3", itens=_it["cloreto"],
    extra_add="The H+ left inside is buffered by deoxyhemoglobin.<br>In the lungs the path reverses and bicarbonate leaves as CO2.<br><br>" + IMG('8d')),
 ak('bqr-desvio-direita', 1715807990149, 'A-aula', A_, 'os quatro fatores do desvio à direita', 8, "lâminas 6-8; P1 2020 q.17; P1 2024 q.14", origin='AnKing-MCAT',
    itens=list(dict.fromkeys(_it["rpe-frio-esquerda"] + _it["rpe-altitude-direita"])), extra_add="All four mark a working tissue, where O2 must be released.",
    duplicacao_ok="ganho: os quatro fatores do desvio numa frente (quadro), não um fator por card"),
]
_vivos = {i for c in CARDS for i in c.get("itens", [])}
print("BQR itens sem card depois da retirada:", [i for i in dict.fromkeys(_orfaos) if i not in _vivos])
for _c in CARDS:
    if _c["key"] == "haldane":
        _c["extra_add"] = "Oxygenation also lowers the affinity for H+, so hemoglobin releases protons in the lungs."
REESCRITA_MOTIVOS.update({k: {"Extra": "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): linha da aula acrescentada ao Extra sem apagar o original"} for k in ("bqr-cloreto", "bqr-desvio-direita", "haldane")})

finalizar(CARDS, HERE, BUSCA)

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"rpe-hbf-esquerda": "ganho: HbF desloca a curva, não o pH", "altitude": "ganho: BPG sobe na altitude e devolve a entrega, não a origem do BPG", "rev-estocado": "ganho: sangue estocado perde BPG, não a origem do BPG", "rev-providence": "ganho: variante que liga menos BPG", "rev-tampao-bohr": "ganho: Bohr e tampão são o mesmo mecanismo da His146", "temp-direita": "ganho: o calor desloca a curva, não o BPG"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    if _k in BQR_RETIRAR: continue
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq13-s6b.png": "lâmina 6: curvas em pH 7,2, 7,4 e 7,6 e a pergunta se H+ e O2 competem", "bq13-s6c.png": "lâmina 6: interações iônicas (His HC3, Asp FG1, Lys C5) que estabilizam T", "bq13-s7a.png": "lâmina 7: BPG na cavidade entre as β em T, que fecha em R", "bq13-s7b.png": "lâmina 7: curvas com BPG 0, 5 e 8 mM", "bq13-s7d.png": "lâmina 7: CO2 vira carbamato no amino terminal, nova carga negativa", "bq13-s8a.png": "lâmina 8: curvas a 37 e 41 graus", "bq13-s8b.png": "lâmina 8: pulmão × tecido, troca de O2 e H+ pela Hb", "bq13-s8c.png": "lâmina 8: His146 em T e R, pKa 8,0 × 6,5", "bq13-s8d.png": "lâmina 8: hemácia nos tecidos e no pulmão, anidrase carbônica e troca HCO3-/Cl-"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "moduladores heterotrópicos da Hb (H+, BPG, CO2, temperatura), transporte de O2, H+ e CO2 e as variantes HbF e HbS como mecanismo", "centrais": [["hemoglobina-ii", "moduladores", "direita-afinidade", "bohr-sitio", "ph-curvas", "alcalose", "his146", "oxi-acido", "cowtown", "rev-hbs-cargas", "rev-cowtown-ph", "bpg-cavidade", "sem-bpg", "carbamato", "pulmao-tecido", "co2-bicarbonato", "co2-formas", "hbf-bpg", "hbf-serina", "altitude-hbf"]], "exemplos": ["variantes", "haldane", "altitude"], "outras_aulas": ["estrutura, heme, Kd, T e R e cooperatividade (12 Hemoglobina I)", "pKa e tampões (04, 06)", "glicólise (28)", "HbS como agregação (09)"]}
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

# negrito de frase inteira tirado do AnKing (gate 7: negrito só em palavras discriminantes); texto igual
_ids = [_c["src"] for _c in CARDS if _c["kind"] == "text"]
for _n in _ac("notesInfo", notes=_ids):
    _c = _srcs[_n["noteId"]]
    _t = _c.get("text") or _n["fields"]["Text"]["value"]
    _novo = _re.sub(r"<b>(O<sub>2</sub>[ -]*(?:Hb|hemoglobin) dissociation curve)</b>", r"\1", _t)
    if _novo != _t:
        _c["text"] = _novo
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = "negrito da frase 'curva de dissociação' retirado (gate 7: negrito só em palavra discriminante); texto igual"

# conferência de fim de UC (14/11): correções de formatação do revisor independente e limpeza de clínica
FIMUC = {"fimuc-no": ["A minor <b>heterotropic modulator</b> of hemoglobin is the vasodilator gas {{c1::nitric oxide}}", "Like H+, 2,3-BPG and CO2, it is a molecule different from O2 that changes hemoglobin affinity.<br>Its effect is smaller than that of the other three."], "variantes": ["A <b>hemoglobin variant</b> changes little when the swap is on the surface and keeps size and charge, but changes function when it breaks a helix, buries a polar residue or removes a bond between opposite charges, an {{c1::ion pair}}", None], "cloreto": [None, "The H+ stays inside, buffered by deoxyhemoglobin.<br>In the lungs the path reverses: bicarbonate enters, joins the H+ released by hemoglobin and leaves as CO2."]}
for _c in CARDS:
    if _c["key"] in FIMUC:
        _t, _x = FIMUC[_c["key"]]
        if _t:
            _c["text"] = ORG(_t[4:]) if _t.startswith("ORG:") else _t
            if _t.startswith("ORG:"): _c["organizador"] = True
        if _x is not None: _c["extra"] = _x

# bloco anexado ao spec: tira do Extra de cópias AnKing as linhas clínicas/erradas apontadas na conferência de fim de UC (F-09)
LIMPA_EXTRA = {"bpg-direita": [["- <b>Local acidosis</b> \\(e\\.g\\., hypoxic tissue\\) <u>stimulates</u> <b>bisphosphoglycerate mutase</b>, which pulls 1,3-BPG from glycolysis to make 2,3-BPG<br><br>"], "afirmação errada retirada na conferência de fim de UC: acidose INIBE a BPG mutase; o resto igual"], "bpg-hipoxia": [["This is because hypoxic conditions will lead to acidosis which stimulates bisphosphoglycerate mutase<br><br>"], "afirmação errada retirada na conferência de fim de UC: acidose INIBE a BPG mutase; o resto igual"]}
for _c in CARDS:
    if _c["key"] in LIMPA_EXTRA and _c["kind"] == "text":
        _base = _ac("notesInfo", notes=[_c["src"]])[0]["fields"].get("Extra", {}).get("value", "")
        _novo = _base
        for _pad in LIMPA_EXTRA[_c["key"]][0]:
            _novo = _re.sub(_pad, "", _novo, flags=_re.S | _re.I)
        if _novo != _base:
            _novo = _re.sub(r"(?:<br>\s*)*<(?:i|em)[^>]*>(?:(?!</(?:i|em)>).)*?(?:licensed|[Cc]redit)(?:(?!</(?:i|em)>).)*?</(?:i|em)>(?:</span>|</i>)*", "", _novo, flags=_re.S)
            for _f in STRIP_IMG.get(_c["key"], []):
                _novo = _re.sub(r'<img[^>]*src="%s"[^>]*>' % _re.escape(_f), "", _novo)
            _c["extra"] = _novo
            REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Extra"] = LIMPA_EXTRA[_c["key"]][1]

# Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01): Extras e escopo depois das correções acima
for _c in CARDS:
    if _c["key"] == "variantes":
        _c["extra"] += "<br>Hb Philly breaks a hydrogen bond at the α1β1 contact and tends to fall apart into dimers."
    if _c["key"] == "co2-formas":
        _c["extra"] = _c["extra"].replace("The slide gives about 13% bound to hemoglobin.", "About 13% travels bound to hemoglobin.")
for _g in ESCOPO["centrais"]:
    _g[:] = [k for k in _g if k not in BQR_RETIRAR]
