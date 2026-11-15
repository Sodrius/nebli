# Especificação — Proteínas II: membrana, fibrosas, desnaturação, dobramento e agregação (UC01 P1, Bioquímica; 34 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {}
STRIP_IMG = {"colageno-lisil": ["595fba0c864742339a831db010ce00c8.jpg"]}  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
SECOES_MOTIVO = ""  # v20: opcional; a seção do recurso só serve para achar candidatos
SECOES_DA_AULA = []  # v20: opcional (o AnKing entra porque serve a um item da lista, não por estar na seção)
AUTORAL_EXCECAO = ""  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bq09-20261114a"
SHORT = "bq09"
LESSON = "2026-uc01-bioquimica-09-proteinas-ii"
DECK = "NEBLI::UC01::P1::Bioquímica::09 Proteínas II"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 14/11/2026"
MEDIA = {f"bq09-s{n}.png": f"img/bq09-s{n}.png" for n in ("2b", 5, 6, 10, 16, 19, 29)}
IMG = lambda n: f'<img src="bq09-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (14/11/2026): seções de recurso do AnKing (busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt); "
         "significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = [
 (1481857739085, "corte β da APP gera Aβ (AnKing): a resposta aparece na frente (amyloid beta); o corte entra no autoral abeta-conformacao"),
 (1481857733251, "APP normalmente cortada por α (AnKing): sem o par β fica solto; detalhe"),
 (1481857869104, "corpos de Lewy (AnKing): lacuna longa e foco histológico; o mecanismo entra no autoral sinucleina"),
 (1554076667219, "desnaturação perde 4ª, 3ª e 2ª (MCAT): lacuna longa; o conceito entra pelo autoral desnaturacao"),
 (1468250405805, "doenças de ligação cruzada (Ehlers-Danlos, Menkes): clínica fora da aula (F-09)"),
 (1468250408492, "doenças da tripla hélice (osteogênese imperfeita, escorbuto como lista de doenças): clínica; o escorbuto entra pelo mecanismo da hidroxilação"),
 (1468250231270, "tipos de colágeno: a aula não dá tipos (histologia, UC02)"),
 (1481857726436, "APP no cromossomo 21: genética clínica fora da aula"),
 (1481857742032, "angiopatia amiloide: clínica fora da aula"),
 (1478915979069, "HbF protege da falcização: clínica/hemoglobina (12/13)"),
 (1478916067605, "crise de vaso-oclusão: clínica fora da aula"),
 (1487550527095, "biópsia na amiloidose: diagnóstico, fora"),
 (1475364152379, "vermelho Congo: diagnóstico, fora"),
 (1481934300762, "príon resistente a protease: detalhe sem lâmina; o mecanismo entra pelos cards de conversão"),
]  # (nid, motivo) de candidatos lidos e recusados
FORA_DO_RECORTE = []
A_ = "A-bq09"
LAC_ = ("busquei em AnKing, AnKing-MCAT e Referências Externas por palavra (collagen, hydroxyproline, scurvy, keratin, coiled coil, denaturation, chaperone, prion, amyloid, sickle, "
        "glycophorin, aquaporin, beta barrel, transmembrane, Alzheimer, synuclein; busca/anking.txt), por significado em 21 consultas (busca/semantica.jsonl) e nas seções AnKing do tema "
        "(First Aid Collagen synthesis, Bootcamp Collagen, First Aid Amyloidosis e Chaperone); o que existe entrou como AnKing ou nota NEBLI viva; nenhum card cobra esta relação do item")

CARDS = [
 # B1 Proteínas de membrana
 au('membrana-modos', ORG('<b>Membrane proteins</b> cross the bilayer as:<br><br>- a single segment, as in glycophorin: {{c1::α-helix}}<br>- several segments packed side by side: {{c1::helical bundle}}<br>- a closed sheet, as in porins: {{c1::β-barrel}}'), 'A-aula', A_, 'modos de atravessar a membrana', 2, "lâmina 2; Marzzoco cap. 2",
    extra='Most are α-helical, and β-barrels occur mainly in porins of bacteria and mitochondria.<br>In every case the surface facing the lipid tails is nonpolar.<br><br>' + IMG('2b'), itens=['L2', 'L1'], lacuna=LAC_, organizador=True),
 sh(1794524867762, 'azul', A_, 'a cadeia cruza como α-hélice', 2, "nota NEBLI viva (Biologia Celular 03): por que o segmento transmembrana é hélice", itens=['L2']),
 au('glicoforina', '<b>Red cell membrane</b> protein that crosses the bilayer once, as a single α-helix, so it forms no pore: {{c1::glycophorin}}', 'A-aula', A_, 'glicoforina: uma passagem', 3, "lâmina 3; Lehninger 11; Alberts 10-39",
    extra='Its helix is about 20 mostly nonpolar residues.<br>A pore needs several segments lined up around a channel.', itens=['L3'], lacuna=LAC_),
 sh(1794602619729, 'azul', A_, 'hélice transmembrana com radicais apolares', 3, "nota NEBLI viva (Biologia Celular 03): o segmento da glicoforina", itens=['L3']),
 au('aquaporina-faces', 'In <b>aquaporin</b>, the residues facing the lipid tails are {{c1::nonpolar}}, the opposite of the surface of a soluble protein', 'A-aula', A_, 'aquaporina: apolares fora, polares no canal', 4, "lâmina 4; Lehninger 11",
    extra='Polar residues line the central water channel, so water crosses single file.<br>The rule of a soluble protein is turned inside out only where the protein touches lipid.', itens=['L4'], lacuna=LAC_),
 sh(1794524868113, 'azul', A_, 'hélices anfipáticas formam o poro', 4, "nota NEBLI viva (Biologia Celular 03): o princípio da lâmina 4", itens=['L4']),
 # B2 Fibrosas
 au('globular-fibrosa', '<b>Fibrous</b> proteins are long, built from one repeated secondary structure and {{c1::insoluble}}, whereas <b>globular</b> proteins are compact and {{c1::soluble}}', 'A-aula', A_, 'globular × fibrosa', 5, "resumo de veterano P1; Lehninger 4.2",
    extra='Fibrous proteins carry many hydrophobic residues on their surface, which pack them into cables.', itens=['F10-3'], lacuna=LAC_),
 au('queratina-coiled', '<b>Keratin</b> is a fibrous protein in which two α-helices pair up into a {{c1::coiled coil}}, touching along their <u>hydrophobic</u> faces', 'A-aula', A_, 'queratina: coiled coil', 5, "lâmina 5; Liao; Lehninger 4.2",
    extra='Each helix has a nonpolar residue every 3 to 4 positions, so one stripe runs along it.<br><br>' + IMG(5), itens=['L5', 'F64-1'], lacuna=LAC_),
 au('queratina-dissulfeto', '<b>Keratin</b> is reinforced by {{c1::disulfide}} bonds between its chains, most numerous in hard structures such as nails and horns', 'R-detalhe', A_, 'dissulfetos da queratina', 5, "Marzzoco cap. 2; Lehninger 4.2",
    extra='A permanent wave reduces these bonds, reshapes the hair and then oxidizes them in new positions.', itens=['F71-1'], lacuna=LAC_),
 ak('colageno-gxy', 1468250287632, 'A-aula', A_, 'colágeno Gly-X-Y', 6, "lâmina 6", itens=['L6', 'F13-2']),
 ak('colageno-glicina-terco', 1468250298127, 'A-aula', A_, 'um terço é glicina', 6, "lâminas 6-7", itens=['L6', 'L7']),
 au('colageno-glicina-centro', 'Glycine sits at every third position of <b>collagen</b> because only its tiny side chain fits in the {{c1::center}} of the triple helix, so a larger residue in its place distorts the helix', 'V-prova', A_, 'por que glicina a cada três', 7, "lâmina 7; P1 2024 Q13; Lehninger 4.2",
    extra='Such replacements almost always cause defective collagen.<br>The three chains cross at the center, where there is no room for a bulkier side chain.', itens=['L7', 'F15-1'], lacuna=LAC_),
 au('colageno-helice', 'Each chain of <b>collagen</b> forms a left-handed helix, not an α-helix, with {{c1::3}} residues per turn, and the three chains wind together like a braid', 'A-aula', A_, 'hélice do colágeno ≠ α-hélice', 6, "lâmina 6; Lehninger 4.2",
    extra='The α-helix is right-handed with 3.6 residues per turn.<br>Hydrogen bonds between chains hold the three strands in the triple helix.<br><br>' + IMG(6), itens=['L6', 'F75-1'], lacuna=LAC_),
 ak('colageno-hidroxilacao', 1468250310013, 'A-aula', A_, 'hidroxilação de Pro e Lys', 8, "lâmina 8", itens=['L8']),
 sh(1793875230349, 'azul', A_, 'hidroxilação precisa de vitamina C', 8, "nota NEBLI viva (UC03 Patologia 65): a base do escorbuto da lâmina 8", itens=['L8']),
 au('escorbuto', '<b>Prolyl hydroxylase</b> needs {{c1::vitamin C}} to keep its iron reduced, so without it collagen lacks hydroxyproline and its triple helix is unstable', 'V-prova', A_, 'base molecular do escorbuto', 8, "lâmina 8; Lehninger 4.2; Marzzoco",
    extra='The enzyme also uses O2 and 2-oxoglutarate, which becomes succinate.<br>Hydroxyproline stabilizes the helix, so collagen made without it is weak, which is the molecular basis of scurvy.', itens=['L8'], lacuna=LAC_),
 ak('colageno-tripla', 1468250335702, 'A-aula', A_, 'pontes H e dissulfeto formam o procolágeno', 8, "lâmina 8 (síntese)", itens=['L8']),
 ak('colageno-re', 1468250370572, 'A-aula', A_, 'síntese e hidroxilação no RE rugoso', 8, "lâmina 8 (síntese)", itens=['L8']),
 ak('colageno-exocitose', 1468250346923, 'A-aula', A_, 'procolágeno exocitado', 8, "lâmina 8 (síntese)", itens=['L8']),
 ak('colageno-peptidase', 1468250377043, 'A-aula', A_, 'peptidase forma o tropocolágeno', 8, "lâmina 8 (síntese)", itens=['L8']),
 ak('colageno-ligacoes', 1468250383192, 'A-aula', A_, 'ligações cruzadas Lys-hidroxilisina', 8, "lâmina 8; Lehninger 4.2", itens=['L8', 'F75-2']),
 ak('colageno-lisil', 1468250390306, 'R-detalhe', A_, 'lisil oxidase com cobre', 8, "lâmina 8; Lehninger 4.2", itens=['F75-2']),
 au('fibroina', '<b>Silk fibroin</b> is not elastic because its chains already lie in a fully extended {{c1::β-sheet}} conformation, and flexible because the sheets are held by weak interactions', 'R-detalhe', A_, 'seda: folhas β', 5, "Lehninger 4.2",
    extra='Small Gly and Ala side chains let the sheets stack tightly.<br>Keratin, by contrast, is reinforced by covalent disulfide bonds.', itens=['F75-4'], lacuna=LAC_),
 # B3 Desnaturação
 au('desnaturacao', '<b>Denaturation</b> is the loss of the tertiary structure, and with it the function, while the {{c1::peptide bonds}} stay intact', 'V-pilar', A_, 'o que é desnaturar', 9, "lâmina 9; resumo de veterano P1; apostila",
    extra='Only noncovalent interactions break, so the chain opens up.<br>Boiling an egg unfolds albumin without cutting it.', itens=['L9', 'F10-1', 'F1-1'], lacuna=LAC_),
 au('agentes', ORG('<b>Denaturing agents</b> and what they break:<br><br>- heat: {{c1::molecular motion}} breaks weak bonds<br>- extreme pH: {{c1::charge repulsion}}<br>- high salt: shielding of {{c1::ionic interactions}}<br>- detergent: binding to {{c1::hydrophobic regions}}'), 'A-aula', A_, 'como cada agente desnatura', 9, "lâmina 9 (como agem?); Marzzoco cap. 2",
    extra='All four act on noncovalent interactions, never on the peptide bond.', itens=['L9', 'F71-2', 'F63-1'], lacuna=LAC_, organizador=True),
 au('agregacao-irreversivel', '<b>Denaturation</b> becomes {{c1::irreversible}} when unfolded chains aggregate through their exposed hydrophobic residues, as in a cooked egg white', 'V-pilar', A_, 'agregação torna irreversível', 10, "lâmina 10",
    extra='Unfolding brings buried nonpolar residues to the surface.<br>Chains then stick to each other instead of refolding.<br><br>' + IMG(10), itens=['L10'], lacuna=LAC_),
 au('ph-acido', 'In <b>strong acid</b>, carboxylate groups are {{c1::protonated}}, so the salt bridges break and the protein opens up', 'A-aula', A_, 'desnaturação por pH ácido', 11, "lâminas 11-12",
    extra='Protonated carboxylates lose their negative charge, and the protein is left with many positive charges that repel each other.<br>Extreme base does the same with negative charges.', itens=['L11', 'L12'], lacuna=LAC_),
 au('espuma', 'Shaking a <b>globular protein</b> into foam denatures it, because the {{c1::air-water interface}} pulls its buried hydrophobic residues outward', 'A-aula', A_, 'espuma desnatura', 10, "lista P1 (gabarito); lista IQUSP",
    extra='The nonpolar side chains prefer air to water, so the core unfolds at the surface of each bubble.', itens=['F5-1', 'F4-1'], lacuna=LAC_),
 au('dissulfeto-nao-desnatura', 'Breaking only the <b>disulfide bonds</b> of a protein, for example with iodoacetic acid, usually does {{c1::not denature}} it', 'V-prova', A_, 'romper só dissulfeto não desnatura', 9, "P1 2020 Q10 (gabarito C: ácido iodoacético)",
    extra='The fold rests mainly on many weak interactions.<br>SDS, heat and urea attack these directly, so they do denature.', itens=['F13-1'], lacuna=LAC_),
 au('cooperativa', '<b>Heat</b> unfolds a protein in an abrupt, all-or-nothing transition, which is called {{c1::cooperative}} unfolding', 'R-detalhe', A_, 'desdobramento cooperativo', 9, "Lehninger 4.4; Alberts 3-35",
    extra='Once part of the structure gives way, the rest is destabilized.<br>So a protein has a sharp melting temperature instead of unfolding gradually.', itens=['F75-5'], lacuna=LAC_),
 # B4 Dobramento
 au('anfinsen', '<b>Anfinsen</b> showed that ribonuclease unfolded by urea and a reducing agent refolds by itself when they are removed, proving that the {{c1::amino acid sequence}} encodes the fold', 'V-pilar', A_, 'Anfinsen: a sequência basta', 13, "lâmina 13; Lehninger 4.4",
    extra='It even rebuilt its four disulfides in the right pairs, out of 105 possible combinations.', itens=['L13', 'F75-3'], lacuna=LAC_),
 au('levinthal', 'By <b>Levinthal’s paradox</b>, a random search through all conformations would take longer than the age of the universe, so folding must follow a {{c1::defined pathway}}', 'A-aula', A_, 'paradoxo de Levinthal', 14, "lâmina 14; Alberts 3-23",
    extra='A chain of 101 residues with three choices per bond has about 5 × 10^47 shapes, yet proteins fold in milliseconds.', itens=['L14'], lacuna=LAC_),
 au('molten-globule', 'Folding starts with a fast <b>hydrophobic collapse</b> into a compact intermediate, the {{c1::molten globule}}, which then slowly rearranges into the native protein', 'A-aula', A_, 'molten globule', 16, "lâmina 16; Liao; Lehninger 4.4",
    extra='The collapse buries nonpolar residues first, which limits the search to compact shapes.<br><br>' + IMG(16), itens=['L16'], lacuna=LAC_),
 au('predicao', 'From the <b>sequence</b> alone, {{c1::secondary}} structure is predicted well, but {{c1::tertiary}} structure only with difficulty', 'R-detalhe', A_, 'prever a estrutura', 13, "lista P1 (gabarito)",
    extra='Local patterns follow simple rules.<br>The tertiary fold depends on contacts between distant residues, and the number of possible conformations is huge.', itens=['F5-2'], lacuna=LAC_),
 au('problemas-dobramento', ORG('<b>Folding errors</b> that chaperones help avoid:<br><br>- unfolded chains sticking together: {{c1::aggregates}}<br>- wrong cysteine pairs: {{c1::incorrect disulfides}}<br>- wrong form of a peptide bond: {{c1::peptide isomers}}'), 'A-aula', A_, 'problemas no dobramento', 17, "lâmina 17",
    extra='Each error traps the chain in a non-native shape.<br>An incorrect isomer is a wrong cis or trans form of a peptide bond, typically before a proline.', itens=['L17'], lacuna=LAC_, organizador=True),
 sh(1794622457738, 'azul', A_, 'chaperona liga trechos hidrofóbicos expostos', 18, "nota NEBLI viva (Biologia Celular 18): o mecanismo da lâmina 18", itens=['L18', 'F74-1']),
 sh(1794535360853, 'azul', A_, 'chaperona não é molde', 18, "nota NEBLI viva (Biologia Celular 18): a sequência decide a forma", itens=['L18', 'F14-1']),
 au('chaperona-evita', '<b>Chaperones</b> recognize unfolded or partly folded proteins, bind them and prevent their {{c1::aggregation}}', 'V-pilar', A_, 'para que servem as chaperonas', 18, "lâmina 18",
    extra='They give the chain time to fold, so folding in the cell is faster than renaturation in a test tube.', itens=['L18', 'F10-2'], lacuna=LAC_),
 sh(1794535361103, 'azul', A_, 'famílias Hsp por quando agem', 19, "nota NEBLI viva (Biologia Celular 18): as duas famílias da lâmina 19", itens=['L19']),
 au('groel', '<b>Chaperone families</b>:<br><br>- takes the chain as it leaves the ribosome, using ATP: {{c1::Hsp70}}<br>- encloses a partly folded protein in a chamber with a lid: {{c1::GroEL}}', 'A-aula', A_, 'câmara do GroEL', 19, "lâmina 19; Lehninger 4.4",
    extra='GroEL is a barrel closed by the lid GroES, where the protein finishes folding away from other chains.<br>Hsp70 holds the chain while it is still being made.<br>Both use ATP.<br><br>' + IMG(19), itens=['L19'], lacuna=LAC_),
 # B5 Doenças por agregação (mecanismo)
 au('patologias', ORG('<b>Diseases of protein aggregation</b> and the protein involved:<br><br>- Alzheimer, extracellular plaques: {{c1::β-amyloid}}<br>- Parkinson, intracellular inclusions: {{c1::α-synuclein}}<br>- scrapie, mad cow disease, kuru and Creutzfeldt-Jakob: {{c1::PrP}}'), 'A-aula', A_, 'doenças por alteração de estrutura', 20, "lâminas 20 e 32",
    extra='In each case a protein loses its native shape and sticks to itself.<br>Most form β-sheet fibrils called amyloid.', itens=['L20', 'L32'], lacuna=LAC_),
 sh(1794621412385, 'azul', A_, 'HbS: Glu negativo por Val hidrofóbica', 21, "nota NEBLI viva (Biologia Molecular 23): a troca da lâmina 21", itens=['L21']),
 ak('hbs-cadeia-beta', 1478915921340, 'A-aula', A_, 'mutação na cadeia β', 21, "lâmina 21", itens=['L21']),
 ak('hbs-desoxi', 1478915952795, 'A-aula', A_, 'HbS polimeriza desoxigenada', 21, "lâmina 21; P1 2024 Q11", itens=['L21', 'F15-2']),
 au('hbs-bolso', 'Deoxygenated <b>HbS</b> polymerizes because the valine at position 6 of one molecule fits into a {{c1::hydrophobic pocket}} of another', 'A-aula', A_, 'por que a HbS polimeriza', 21, "P1 2024 Q11; Marzzoco",
    extra='The pocket is exposed only in the deoxygenated form, so low oxygen favors the fibers.', itens=['F15-2', 'L21'], lacuna=LAC_),
 ak('prion-c', 1481934292871, 'A-aula', A_, 'PrP normal em α-hélice', 23, "lâminas 22-24", itens=['L22', 'L23', 'L24']),
 ak('prion-sc', 1481934295557, 'A-aula', A_, 'PrP patológica em folha β', 24, "lâmina 24", itens=['L24']),
 au('prion-replica', 'A <b>prion</b> replicates without nucleic acid: the abnormal form binds normal PrP and converts its α-helices into {{c1::β-sheet}}', 'V-pilar', A_, 'como o príon se replica', 25, "lâmina 25; Alberts 3-13; Marzzoco",
    extra='Each converted molecule converts others, so the abnormal form grows as fibers.<br>Only the abnormal protein is transmitted, not the gene.', itens=['L25', 'F74-2'], lacuna=LAC_),
 au('incubacao', 'The long <b>incubation</b> of prion diseases reflects the time needed to form {{c1::fibers}} of the abnormal protein', 'R-detalhe', A_, 'incubação = tempo das fibras', 26, "lâmina 26",
    extra='Conversion starts slowly from few seeds and accelerates as fibers grow.', itens=['L26'], lacuna=LAC_),
 ak('amiloide-beta-pregueada', 1487550474201, 'A-aula', A_, 'amiloide = folha β pregueada', 28, "lâminas 28-29; P1 2024 Q18", itens=['L28', 'F15-3']),
 au('amiloide-organizado', 'An <b>amyloid fiber</b> is an organized aggregate that grows by adding non-native chains at its {{c1::ends}}', 'V-pilar', A_, 'fibra amiloide: agregado organizado', 29, "lâminas 28-29; Lehninger 4.4",
    extra='The chains stack through interactions like those of β-sheets.<br>An amorphous clump, like cooked egg white, has no such order.<br><br>' + IMG(29), itens=['L28', 'L29', 'F15-3'], lacuna=LAC_),
 au('abeta-conformacao', 'In Alzheimer disease, proteases called {{c1::secretases}} cut the amyloid precursor protein (APP) and release the <b>β-amyloid peptide</b>, which then takes a β-sheet shape', 'A-aula', A_, 'Aβ vira folha β depois de clivado', 30, "lâmina 30; Lehninger 4.4",
    extra='Inside APP the segment is an α-helix in the membrane.<br>Released, it aggregates into plaques.', itens=['L30', 'L34'], lacuna=LAC_),
 sh(1792240578270, 'azul', A_, 'Aβ forma placas', 30, "nota NEBLI viva (UC03 Patologia 11): placas de Aβ das lâminas 30 e 34", itens=['L30', 'F14-2']),
 au('placas-emaranhados', 'In Alzheimer disease, <b>β-amyloid</b> forms plaques {{c1::outside}} neurons and <b>tau</b> forms tangles {{c1::inside}} them, and amyloid begins to accumulate before cognitive symptoms', 'V-prova', A_, 'placas × emaranhados', 30, "P1 2021 e 2024 Q10; caso clínico",
    extra='Hyperphosphorylated tau is the form that aggregates.<br>Tau normally stabilizes microtubules, and aggregated it disrupts axonal transport.', itens=['F14-2'], lacuna=LAC_),
 au('sinucleina', 'In <b>Parkinson disease</b> the protein that aggregates inside neurons is {{c1::α-synuclein}}', 'A-aula', A_, 'α-sinucleína agrega em Parkinson', 33, "lâminas 32-33",
    extra='Its aggregates form round inclusions called Lewy bodies.<br>Like amyloid, the misfolded protein stacks into β-rich fibrils.', itens=['L33', 'L32'], lacuna=LAC_),
 au('renaturacao', 'In a test tube, a <b>denatured protein</b> refolds much more slowly than in the cell, because in the cell {{c1::chaperones}} prevent and reverse wrong interactions', 'A-aula', A_, 'renaturação lenta in vitro', 18, "resumo de veterano P1", extra='Wrong hydrophobic contacts trap the chain in non-native shapes.<br>Chaperones give it time to try again.', itens=['F10-2'], lacuna=LAC_),
 au('tm-pontes', '<b>Transmembrane segments</b> are α-helices or β-barrels, never a disordered chain, because both satisfy all backbone {{c1::hydrogen bonds}} internally', 'A-aula', A_, 'por que hélice ou barril na membrana', 2, "Alberts 10-41; banco q-0005", extra='A disordered chain in the lipid core would leave its C=O and N-H groups without partners, since there is no water to bond with.<br>β-sheets cross the membrane only as closed barrels, as in porins.', itens=['L2'], lacuna=LAC_),
 au('tm-20', 'A <b>transmembrane α-helix</b> of about {{c1::20}} residues is just long enough to cross the lipid core and is made mostly of nonpolar residues such as Val, Ile and Phe', 'A-aula', A_, 'segmento de ~20 apolares', 3, "Alberts 10-39; P1 composta (domínio transmembrana)", extra='20 residues times 1.5 Å per residue is about 30 Å, the thickness of the lipid core.<br>Charged residues such as Asp and Arg, and Pro, are rare there and sit in the loops outside.', itens=['L3'], lacuna=LAC_),
 au('sintese-colageno', ORG('<b>Collagen synthesis</b> in order:<br><br>- Pro and Lys hydroxylated, inside the cell, in the: {{c1::rough ER}}<br>- triple-helix procollagen leaves the cell by: {{c1::exocytosis}}<br>- ends cut to make tropocollagen by: {{c1::procollagen peptidase}}<br>- molecules cross-linked into fibrils by: {{c1::lysyl oxidase}}'), 'V-pilar', A_, 'síntese do colágeno em ordem', 8, "lâmina 8; Lehninger 4.2", extra='Hydroxylation needs vitamin C, and sugars are added in the ER and Golgi.<br>The cross-links need copper.', itens=['L8'], lacuna=LAC_, organizador=True),
 au('secundaria-ph', '<b>Secondary structure</b> depends little on pH because it is held mainly by {{c1::backbone}} hydrogen bonds', 'A-aula', A_, '2ª depende pouco do pH', 11, "P1 2021", extra='The tertiary fold also uses side-chain charges, such as salt bridges, so pH changes open it first.', itens=['F14-1'], lacuna=LAC_),
 au('agregacao-naocovalente', '<b>Denaturation</b> does not always cause aggregation: unfolded chains stick together through {{c1::noncovalent}} hydrophobic contacts, mostly at high concentration', 'A-aula', A_, 'agregação não covalente', 10, "lâmina 10; P1 2024 Q18", extra='Aggregates form when exposed hydrophobic patches of different chains meet.<br>No covalent bond is needed, yet the clump does not come apart.', itens=['L10'], lacuna=LAC_),
 au('fibrosas-estrutura', ORG('<b>Fibrous proteins</b> by structure:<br><br>- two α-helices wound into a coiled coil: {{c1::α-keratin}}<br>- three chains braided into a triple helix: {{c1::collagen}}<br>- extended chains packed in β-sheets: {{c1::silk fibroin}}'), 'A-aula', A_, 'fibrosas por estrutura', 5, "Lehninger Tab. 4-3; banco q-0347", extra='Each is built from one repeated secondary structure.<br>That is why all fibrous proteins are insoluble.', itens=['F10-3', 'L5', 'L6'], lacuna=LAC_, organizador=True),
]

# Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01): propostas em arquivos-trabalho/revisao-bioquimica-uc01-2026-11-14/bq09.json,
# decisões em aplicado-bq09.json. Retirar = sair do spec (o instalador suspende com NEBLI::retirado::<retirado-motivos.json>);
# associada de outra aula só perde o sh() daqui (1793875230349 vitamina C da UC03; 1794621412385 HbS da BM23, trocada pela cópia da 13, aula dona).
BQR_ = "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): " + LAC_
ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
BQR_RETIRAR = {"desnaturacao", "tm-pontes", "tm-20", "chaperona-evita", "sinucleina", "sh-1793875230349", "sh-1794621412385"}
CARDS = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
CARDS += [
 ak('bqr-desnaturacao', 1554076667219, 'V-pilar', A_, 'desnaturar = perder 4ª, 3ª e 2ª sem romper a peptídica', 9, "lâmina 9; resumo de veterano P1 (só as não covalentes caem, as peptídicas ficam); apostila", origin='AnKing-MCAT', itens=['L9', 'F10-1', 'F1-1'],
    text='{{c1::Denaturation}} is when a protein (or nucleic acid) <b>loses</b> its 4°, 3° and 2° structures due to breaking of {{c2::non-covalent}} interactions.',
    extra_add='Peptide bonds stay intact, so the primary structure is kept.<br>Boiling an egg unfolds albumin without cutting it.'),
 au('bqr-org-agregados', ORGD('<b>Protein aggregates</b> by how the chains stick:<br><br>- unfolded chains stuck by exposed hydrophobic patches (cooked egg white): {{c1::amorphous}} aggregate<br>- non-native chains stacked as <i>β-sheets</i>, growing at the ends: {{c1::amyloid}} fiber<br>- Val6 of one deoxygenated molecule in a pocket of the next: {{c1::HbS}} fiber'),
    'A-aula', A_, 'tipos de agregado: amorfo × amiloide × HbS', 29, "lâminas 10, 21 e 28-29; P1 2024 Q18 (a agregação da HbS não forma fibra amiloide)",
    extra='All three are noncovalent, yet hard to undo.<br>Only amyloid is a β-sheet fiber, so sickle hemoglobin fibers are not amyloid.',
    itens=['L10', 'L29', 'L21', 'F15-2'], organizador=True, lacuna=BQR_),
 ak('bqr-colageno-glicosilacao', 1468250327871, 'A-aula', A_, 'glicosilação da hidroxilisina', 8, "lâmina 8 (figura da síntese: O-Gal-Glc no RE e Golgi); única etapa da via sem card", itens=['L8'],
    text='<u>Collagen Synthesis</u>: Following hydroxylation of proline and lysine, there is {{c1::glycosylation}} of pro-α-chain {{c2::hydroxylysine}} residues'),
 sh(1794631767182, 'azul', A_, 'HbS: Glu hidrofílico por Val hidrofóbica', 21, "nota NEBLI viva (Bioquímica 13 Hemoglobina II, aula dona da HbS): a troca da lâmina 21", itens=['L21']),
]
_BQR_EXTRA = {
 'colageno-helice': 'The α-helix is right-handed with 3.6 residues per turn.<br>Hydrogen bonds between chains hold the three strands in the triple helix.<br>Heating breaks the triple helix, and the loose chains form gelatin.<br><br>' + IMG(6),
 'agentes': 'All four act on noncovalent interactions, never on the peptide bond.<br>Ethanol and other organic solvents also denature, by lowering the dielectric constant and disturbing the hydrophobic core.',
 'patologias': 'In each case a protein loses its native shape and sticks to itself.<br>Most form β-sheet fibrils called amyloid.<br>In Parkinson disease the α-synuclein inclusions are called Lewy bodies.',
}
_BQR_ITENS = {'patologias': ['L33']}  # item do card retirado sinucleina
for _c in CARDS:
    if _c["key"] in _BQR_EXTRA:
        _c["extra"] = _BQR_EXTRA[_c["key"]]
    if _c["key"] in _BQR_ITENS:
        _c["itens"] = list(_c.get("itens", [])) + [i for i in _BQR_ITENS[_c["key"]] if i not in _c.get("itens", [])]
REESCRITA_MOTIVOS['bqr-desnaturacao'] = {"Text": "negrito tirado de dentro da lacuna e lacunas longas reduzidas: os níveis 4ª, 3ª e 2ª ficam visíveis e “breaking of non-covalent interactions” vira “non-covalent” (MODELOS B4, C1); sentido igual",
                                         "Extra": "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): o porquê do autoral substituído (peptídicas intactas, ovo cozido) acrescentado ao Extra sem apagar o original"}
REESCRITA_MOTIVOS['bqr-colageno-glicosilacao'] = {"Text": "negrito tirado de dentro das lacunas (MODELOS C1); sentido igual"}
REESCRITA_MOTIVOS_BQR = {k: REESCRITA_MOTIVOS[k]['Text'] for k in ('bqr-desnaturacao', 'bqr-colageno-glicosilacao')}
for _c in CARDS:
    if _c['key'] in REESCRITA_MOTIVOS_BQR: _c['_bqr_text'] = _c['text']

finalizar(CARDS, HERE, BUSCA)

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"prion-replica": "ganho: a conversão da PrP normal pela patológica, não a seda", "fibroina": "ganho: por que a seda não estica, não o príon"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next((c for c in CARDS if c["key"] == _k), {})["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq09-s2b.png": "lâmina 2: hélice, feixe e barril β na membrana (crédito do canto apagado na conferência de fim de UC)", "bq09-s5.png": "lâmina 5: queratina de hélice a cabelo", "bq09-s6.png": "lâmina 6: tripla hélice e fibrilas do colágeno", "bq09-s10.png": "lâmina 10: desnaturação e agregação (clara de ovo)", "bq09-s16.png": "lâmina 16: colapso hidrofóbico, molten globule, nativa", "bq09-s19.png": "lâmina 19: Hsp70 e GroEL/GroES", "bq09-s29.png": "lâmina 29: nativa, oligômero e fibra amiloide"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "proteínas de membrana e fibrosas, desnaturação, dobramento, chaperonas e o mecanismo das doenças por agregação", "centrais": [["proteinas-ii", "sintese-colageno", "bqr-desnaturacao", "agregacao-irreversivel", "anfinsen", "prion-replica", "amiloide-organizado", "colageno-glicina-centro", "escorbuto", "dissulfeto-nao-desnatura", "placas-emaranhados"]], "exemplos": ["queratina-dissulfeto", "fibroina", "incubacao", "hbs-bolso", "sinucleina"], "outras_aulas": ["forças e níveis (08 Proteínas I)", "hemoglobina (12/13)", "SDS-PAGE (11 Purificação)", "chaperonas no RE (Biologia Celular 18)"]}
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
FIMUC = {"agregacao-naocovalente": ["<b>Denatured</b> chains that aggregate, mostly at high concentration, are held by {{c1::noncovalent}} contacts between their exposed hydrophobic patches", "Aggregates form when exposed hydrophobic patches of different chains meet.<br>No covalent bond is needed, yet the clump does not come apart."], "groel": ["ORG:<b>Chaperone families</b>:<br><br>- takes the chain as it leaves the ribosome, using ATP: {{c1::Hsp70}}<br>- encloses a partly folded protein in a chamber with a lid: {{c1::GroEL}}", None]}
for _c in CARDS:
    if _c["key"] in FIMUC:
        _t, _x = FIMUC[_c["key"]]
        if _t:
            _c["text"] = ORG(_t[4:]) if _t.startswith("ORG:") else _t
            if _t.startswith("ORG:"): _c["organizador"] = True
        if _x is not None: _c["extra"] = _x

# bloco anexado ao spec: tira do Extra de cópias AnKing as linhas clínicas/erradas apontadas na conferência de fim de UC (F-09)
LIMPA_EXTRA = {"colageno-tripla": [["- Problems forming the triple helix may be indicative of <b>osteogenesis imperfecta</b><br><br>"], "linha clínica do verso retirada na conferência de fim de UC (F-20261113-CLAUDE-09: sem clínica na UC01); resto igual"], "colageno-peptidase": [["<br><div>- Problems with cleavage of procollagen to tropocollagen due to defects in procollagen peptidase result in <b>Ehlers-Danlos</b></div>"], "linha clínica do verso retirada na conferência de fim de UC (F-20261113-CLAUDE-09: sem clínica na UC01); resto igual"], "colageno-ligacoes": [[" and is <b>deficient in Menkes disease</b>"], "linha clínica do verso retirada na conferência de fim de UC (F-20261113-CLAUDE-09: sem clínica na UC01); resto igual"], "colageno-lisil": [["Copper deficiency leads to <b>Menkes</b> <b>disease</b><br><br>"], "linha clínica do verso retirada na conferência de fim de UC (F-20261113-CLAUDE-09: sem clínica na UC01); resto igual"], "hbs-desoxi": [["- e\\.g\\., deoxygenation, high altitude, acidosis, infection; dehydration does as well; these are conditions that favor <b>oxygen unloading</b><br><br>"], "linha clínica do verso retirada na conferência de fim de UC (F-20261113-CLAUDE-09: sem clínica na UC01); resto igual"]}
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

# Revisão Bioquímica UC01 (F-20261114-CLAUDE-01): o texto das cópias AnKing novas (bqr-) vale sobre a limpeza genérica acima
_BQR_TXT = {c["key"]: c["_bqr_text"] for c in CARDS if c.get("_bqr_text")}
for _c in CARDS:
    if _c["key"] in _BQR_TXT:
        _c["text"] = _BQR_TXT[_c["key"]]
        REESCRITA_MOTIVOS[_c["key"]]["Text"] = REESCRITA_MOTIVOS_BQR[_c["key"]]
for _c in CARDS:
    if _c["key"] == "bqr-desnaturacao":
        _c["flags"] = {n: f for n, f in _c["flags"].items() if n in (1, 2)}  # a lacuna c2 da fonte (níveis) ficou visível; c3 virou c2

# formatação final independente (15/11, gate 12): correções do revisor de formatação (texto, extra); None = não mexe
FMTFINAL = {
 "patologias": ['<div data-nebli-organizacao="true"><b>Diseases of protein aggregation</b> and the protein involved:<br><br>- Alzheimer, extracellular plaques: {{c1::β-amyloid}}<br>- Parkinson, intracellular inclusions: {{c1::α-synuclein}}<br>- scrapie, mad cow disease, kuru and Creutzfeldt-Jakob: {{c1::prion protein}}</div>', 'In each case a protein loses its native shape and sticks to itself.<br>Most form β-sheet fibrils called amyloid.<br>In Parkinson disease the α-synuclein inclusions are called Lewy bodies.<br>The prion protein is abbreviated PrP.'],  # PrP era sigla sem nome (MODELOS B7)
 "bqr-org-agregados": ['<div data-nebli-organizacao="true"><b>Protein aggregates</b> by how the chains stick:<br><br>- unfolded chains stuck by exposed hydrophobic patches (cooked egg white): {{c1::amorphous}} aggregate<br>- non-native chains stacked as <i>β-sheets</i>, growing at the ends: {{c1::amyloid}} fiber<br>- Val6 of one deoxygenated molecule in a pocket of the next: {{c1::sickle hemoglobin}} fiber</div>', 'All three are noncovalent, yet hard to undo.<br>Only amyloid is a β-sheet fiber, so sickle hemoglobin (HbS) fibers are not amyloid.'],  # HbS na lacuna era sigla sem nome (MODELOS B7)
}
for _c in CARDS:
    if _c["key"] in FMTFINAL:
        _t, _x = FMTFINAL[_c["key"]]
        if _t: _c["text"] = _t
        if _x is not None: _c["extra"] = _x
    if _c["key"] == "groel" and "heat shock" not in _c["extra"]:
        _c["extra"] = _c["extra"].replace("Hsp70 holds the chain", "Hsp70, a 70 kDa heat shock protein, holds the chain")  # sigla com nome (MODELOS B7)
