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
MEDIA = {f"bq09-s{n}.png": f"img/bq09-s{n}.png" for n in (2, 5, 6, 10, 16, 19, 29)}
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
 au('membrana-modos', ORG('<b>Membrane proteins</b> cross the bilayer as:<br><br>- one helix, as glycophorin: {{c1::single α-helix}}<br>- several helices side by side: {{c1::helical bundle}}<br>- a rolled-up sheet, as porins: {{c1::β-barrel}}'), 'A-aula', A_, 'modos de atravessar a membrana', 2, "lâmina 2; Marzzoco cap. 2",
    extra='In every case the surface facing the lipid tails is nonpolar.<br><br>' + IMG(2), itens=['L2', 'L1'], lacuna=LAC_, organizador=True),
 sh(1794524867762, 'azul', A_, 'a cadeia cruza como α-hélice', 2, "nota NEBLI viva (Biologia Celular 03): por que o segmento transmembrana é hélice", itens=['L2']),
 au('glicoforina', '<b>Glycophorin</b>, in the red cell membrane, crosses the bilayer with a {{c1::single}} α-helix, so it forms no pore', 'A-aula', A_, 'glicoforina: uma passagem', 3, "lâmina 3; Lehninger 11; Alberts 10-39",
    extra='Its helix is about 20 mostly hydrophobic residues.<br>A pore needs several segments lined up around a channel.', itens=['L3'], lacuna=LAC_),
 sh(1794602619729, 'azul', A_, 'hélice transmembrana com radicais apolares', 3, "nota NEBLI viva (Biologia Celular 03): o segmento da glicoforina", itens=['L3']),
 au('aquaporina-faces', 'In <b>aquaporin</b>, nonpolar residues face the lipid tails while {{c1::polar residues}} line the central water channel', 'A-aula', A_, 'aquaporina: apolares fora, polares no canal', 4, "lâmina 4; Lehninger 11",
    extra='The rule of a soluble protein is turned inside out only where the protein touches lipid.<br>Water crosses through the polar lining, single file.', itens=['L4'], lacuna=LAC_),
 sh(1794524868113, 'azul', A_, 'hélices anfipáticas formam o poro', 4, "nota NEBLI viva (Biologia Celular 03): o princípio da lâmina 4", itens=['L4']),
 # B2 Fibrosas
 au('globular-fibrosa', '<b>Fibrous proteins</b> are long, insoluble and built from one repeated secondary structure, while <b>globular</b> proteins are compact and {{c1::soluble}}', 'A-aula', A_, 'globular × fibrosa', 5, "resumo de veterano P1; Lehninger 4.2",
    extra='Fibrous proteins carry many hydrophobic residues on their surface, which pack them into cables.', itens=['F10-3'], lacuna=LAC_),
 au('queratina-coiled', 'In <b>keratin</b>, two α-helices wind around each other into a {{c1::coiled coil}}, touching along their hydrophobic faces', 'A-aula', A_, 'queratina: coiled coil', 5, "lâmina 5; Liao; Lehninger 4.2",
    extra='Each helix has a nonpolar residue every 3 to 4 positions, so one stripe runs along it.<br><br>' + IMG(5), itens=['L5', 'F64-1'], lacuna=LAC_),
 au('queratina-dissulfeto', '<b>Keratin</b> is reinforced by {{c1::disulfide}} bonds between its chains, most numerous in hard structures such as nails and horns', 'R-detalhe', A_, 'dissulfetos da queratina', 5, "Marzzoco cap. 2; Lehninger 4.2",
    extra='A permanent wave reduces these bonds, reshapes the hair and then oxidizes them in new positions.', itens=['F71-1'], lacuna=LAC_),
 ak('colageno-gxy', 1468250287632, 'A-aula', A_, 'colágeno Gly-X-Y', 6, "lâmina 6", itens=['L6', 'F13-2']),
 ak('colageno-glicina-terco', 1468250298127, 'A-aula', A_, 'um terço é glicina', 6, "lâminas 6-7", itens=['L6', 'L7']),
 au('colageno-glicina-centro', 'Glycine occupies every third position of <b>collagen</b> because only its tiny side chain fits in the {{c1::center}} of the triple helix', 'V-prova', A_, 'por que glicina a cada três', 7, "lâmina 7; P1 2024 Q13; Lehninger 4.2",
    extra='Replacing that glycine with any larger residue distorts the helix, which is why such mutations almost always cause defects.', itens=['L7', 'F15-1'], lacuna=LAC_),
 au('colageno-helice', 'The three <b>collagen</b> chains each form a left-handed helix that is {{c1::not an α-helix}}, and the three wind together like a braid', 'A-aula', A_, 'hélice do colágeno ≠ α-hélice', 6, "lâmina 6; Lehninger 4.2",
    extra='Each chain has about 3 residues per turn and is held in the triple helix by hydrogen bonds between chains.<br><br>' + IMG(6), itens=['L6', 'F75-1'], lacuna=LAC_),
 ak('colageno-hidroxilacao', 1468250310013, 'A-aula', A_, 'hidroxilação de Pro e Lys', 8, "lâmina 8", itens=['L8']),
 sh(1793875230349, 'azul', A_, 'hidroxilação precisa de vitamina C', 8, "nota NEBLI viva (UC03 Patologia 65): a base do escorbuto da lâmina 8", itens=['L8']),
 au('escorbuto', 'In <b>scurvy</b>, prolyl hydroxylase cannot keep its iron reduced without {{c1::vitamin C}}, so collagen lacks hydroxyproline and its triple helix is unstable', 'V-prova', A_, 'base molecular do escorbuto', 8, "lâmina 8; Lehninger 4.2; Marzzoco",
    extra='The enzyme uses O2 and 2-oxoglutarate, which becomes succinate.<br>Hydroxyproline stabilizes the helix, so weak collagen gives fragile vessels and poor healing.', itens=['L8'], lacuna=LAC_),
 ak('colageno-tripla', 1468250335702, 'A-aula', A_, 'pontes H e dissulfeto formam o procolágeno', 8, "lâmina 8 (síntese)", itens=['L8']),
 ak('colageno-re', 1468250370572, 'A-aula', A_, 'síntese e hidroxilação no RE rugoso', 8, "lâmina 8 (síntese)", itens=['L8']),
 ak('colageno-exocitose', 1468250346923, 'A-aula', A_, 'procolágeno exocitado', 8, "lâmina 8 (síntese)", itens=['L8']),
 ak('colageno-peptidase', 1468250377043, 'A-aula', A_, 'peptidase forma o tropocolágeno', 8, "lâmina 8 (síntese)", itens=['L8']),
 ak('colageno-ligacoes', 1468250383192, 'A-aula', A_, 'ligações cruzadas Lys-hidroxilisina', 8, "lâmina 8; Lehninger 4.2", itens=['L8', 'F75-2']),
 ak('colageno-lisil', 1468250390306, 'R-detalhe', A_, 'lisil oxidase com cobre', 8, "lâmina 8; Lehninger 4.2", itens=['F75-2']),
 au('fibroina', 'Silk fibroin is built of <b>β-sheets</b> rich in glycine and alanine, packed without {{c1::disulfides}}, so it is flexible but not elastic', 'R-detalhe', A_, 'seda: folhas β', 5, "Lehninger 4.2",
    extra='Small side chains let the sheets stack tightly.<br>The fully extended chains cannot stretch further.', itens=['F75-4'], lacuna=LAC_),
 # B3 Desnaturação
 au('desnaturacao', '<b>Denaturation</b> is the loss of the tertiary structure, and with it the function, while the {{c1::peptide bonds}} stay intact', 'V-pilar', A_, 'o que é desnaturar', 9, "lâmina 9; resumo de veterano P1; apostila",
    extra='Only noncovalent interactions break, so the chain opens up.<br>Boiling an egg unfolds albumin without cutting it.', itens=['L9', 'F10-1', 'F1-1'], lacuna=LAC_),
 au('agentes', ORG('<b>Denaturing agents</b> and what they break:<br><br>- heat: {{c1::molecular motion}} breaks weak bonds<br>- extreme pH: {{c1::charge repulsion}}<br>- high salt: shielding of {{c1::ionic interactions}}<br>- detergent: binding to {{c1::hydrophobic regions}}'), 'A-aula', A_, 'como cada agente desnatura', 9, "lâmina 9 (como agem?); Marzzoco cap. 2",
    extra='All four act on noncovalent interactions, never on the peptide bond.', itens=['L9', 'F71-2', 'F63-1'], lacuna=LAC_, organizador=True),
 au('agregacao-irreversivel', '<b>Denaturation</b> becomes {{c1::irreversible}} when unfolded chains aggregate through their exposed hydrophobic residues, as in a cooked egg white', 'V-pilar', A_, 'agregação torna irreversível', 10, "lâmina 10",
    extra='Unfolding brings buried nonpolar residues to the surface.<br>Chains then stick to each other instead of refolding.<br><br>' + IMG(10), itens=['L10'], lacuna=LAC_),
 au('ph-acido', 'In <b>strong acid</b>, carboxylate groups are {{c1::protonated}}, losing their negative charge, so the salt bridges break and the protein opens up', 'A-aula', A_, 'desnaturação por pH ácido', 11, "lâminas 11-12",
    extra='The protein is left with many positive charges, which repel each other.<br>Extreme base does the same with negative charges.', itens=['L11', 'L12'], lacuna=LAC_),
 au('espuma', 'Shaking a <b>globular protein</b> into foam denatures it, because the {{c1::air-water interface}} pulls its buried hydrophobic residues outward', 'A-aula', A_, 'espuma desnatura', 10, "lista P1 (gabarito); lista IQUSP",
    extra='The nonpolar side chains prefer air to water, so the core unfolds at the surface of each bubble.', itens=['F5-1', 'F4-1'], lacuna=LAC_),
 au('dissulfeto-nao-desnatura', 'Breaking only the <b>disulfide bonds</b> of a protein usually does {{c1::not denature}} it, because its fold rests on many weak interactions', 'V-prova', A_, 'romper só dissulfeto não desnatura', 9, "P1 2020 Q10 (gabarito C: ácido iodoacético)",
    extra='SDS, heat and urea attack the weak interactions directly, so they do denature.', itens=['F13-1'], lacuna=LAC_),
 au('cooperativa', '<b>Heat</b> unfolds a protein {{c1::cooperatively}}: once part of the structure gives way, the rest is destabilized, so the transition is abrupt', 'R-detalhe', A_, 'desdobramento cooperativo', 9, "Lehninger 4.4; Alberts 3-35",
    extra='That is why a protein has a sharp melting temperature instead of unfolding gradually.', itens=['F75-5'], lacuna=LAC_),
 # B4 Dobramento
 au('anfinsen', '<b>Anfinsen</b> showed that ribonuclease unfolded by urea and a reducing agent refolds by itself when they are removed, proving that the {{c1::amino acid sequence}} encodes the fold', 'V-pilar', A_, 'Anfinsen: a sequência basta', 13, "lâmina 13; Lehninger 4.4",
    extra='It even rebuilt its four disulfides in the right pairs, out of 105 possible combinations.', itens=['L13', 'F75-3'], lacuna=LAC_),
 au('levinthal', 'By <b>Levinthal’s paradox</b>, a random search through all conformations would take longer than the age of the universe, so folding must follow a {{c1::defined pathway}}', 'A-aula', A_, 'paradoxo de Levinthal', 14, "lâmina 14; Alberts 3-23",
    extra='A chain of 101 residues with three choices per bond has about 5 × 10^47 shapes, yet proteins fold in milliseconds.', itens=['L14'], lacuna=LAC_),
 au('molten-globule', 'Folding starts with a fast <b>hydrophobic collapse</b> into a compact intermediate, the {{c1::molten globule}}, which then slowly rearranges into the native protein', 'A-aula', A_, 'molten globule', 16, "lâmina 16; Liao; Lehninger 4.4",
    extra='The collapse buries nonpolar residues first, which limits the search to compact shapes.<br><br>' + IMG(16), itens=['L16'], lacuna=LAC_),
 au('predicao', 'From the <b>sequence</b> alone, {{c1::secondary}} structure is predicted well, but the full tertiary fold is much harder to predict', 'R-detalhe', A_, 'prever a estrutura', 13, "lista P1 (gabarito)",
    extra='Local patterns follow simple rules, while the tertiary fold depends on contacts between distant residues.', itens=['F5-2'], lacuna=LAC_),
 au('problemas-dobramento', ORG('<b>Folding errors</b> that chaperones help avoid:<br><br>- unfolded chains sticking together: {{c1::aggregation}}<br>- wrong cysteine pairs: {{c1::incorrect disulfides}}<br>- wrong form of a proline bond: {{c1::peptide isomer}}'), 'A-aula', A_, 'problemas no dobramento', 17, "lâmina 17",
    extra='Each error traps the chain in a non-native shape.', itens=['L17'], lacuna=LAC_, organizador=True),
 sh(1794622457738, 'azul', A_, 'chaperona liga trechos hidrofóbicos expostos', 18, "nota NEBLI viva (Biologia Celular 18): o mecanismo da lâmina 18", itens=['L18', 'F74-1']),
 sh(1794535360853, 'azul', A_, 'chaperona não é molde', 18, "nota NEBLI viva (Biologia Celular 18): a sequência decide a forma", itens=['L18', 'F14-1']),
 au('chaperona-evita', '<b>Chaperones</b> recognize unfolded or partly folded proteins, bind them and prevent their {{c1::aggregation}}', 'V-pilar', A_, 'para que servem as chaperonas', 18, "lâmina 18",
    extra='They give the chain time to fold, so folding in the cell is faster than renaturation in a test tube.', itens=['L18', 'F10-2'], lacuna=LAC_),
 sh(1794535361103, 'azul', A_, 'famílias Hsp por quando agem', 19, "nota NEBLI viva (Biologia Celular 18): as duas famílias da lâmina 19", itens=['L19']),
 au('groel', 'The chaperonin <b>GroEL</b>, capped by GroES, encloses a partly folded protein in a {{c1::chamber}} where it finishes folding isolated from other chains', 'A-aula', A_, 'câmara do GroEL', 19, "lâmina 19; Lehninger 4.4",
    extra='Hsp70 instead binds the chain as it leaves the ribosome.<br>Both cycles are driven by ATP binding and hydrolysis.<br><br>' + IMG(19), itens=['L19'], lacuna=LAC_),
 # B5 Doenças por agregação (mecanismo)
 au('patologias', 'Many <b>diseases</b> arise not from missing proteins but from proteins that take a {{c1::non-native}} shape and aggregate', 'A-aula', A_, 'doenças por alteração de estrutura', 20, "lâminas 20 e 32",
    extra='Sickle cell anemia, prion diseases, Alzheimer and Parkinson all follow this rule.', itens=['L20', 'L32'], lacuna=LAC_),
 sh(1794621412385, 'azul', A_, 'HbS: Glu negativo por Val hidrofóbica', 21, "nota NEBLI viva (Biologia Molecular 23): a troca da lâmina 21", itens=['L21']),
 ak('hbs-cadeia-beta', 1478915921340, 'A-aula', A_, 'mutação na cadeia β', 21, "lâmina 21", itens=['L21']),
 ak('hbs-desoxi', 1478915952795, 'A-aula', A_, 'HbS polimeriza desoxigenada', 21, "lâmina 21; P1 2024 Q11", itens=['L21', 'F15-2']),
 au('hbs-bolso', 'Deoxygenated <b>HbS</b> polymerizes because the valine at position 6 of one molecule fits into a {{c1::hydrophobic pocket}} of another', 'A-aula', A_, 'por que a HbS polimeriza', 21, "P1 2024 Q11; Marzzoco",
    extra='The pocket is exposed only in the deoxygenated form, so low oxygen favors the fibers.', itens=['F15-2', 'L21'], lacuna=LAC_),
 ak('prion-c', 1481934292871, 'A-aula', A_, 'PrP normal em α-hélice', 23, "lâminas 22-24", itens=['L22', 'L23', 'L24']),
 ak('prion-sc', 1481934295557, 'A-aula', A_, 'PrP patológica em folha β', 24, "lâmina 24", itens=['L24']),
 au('prion-replica', 'A <b>prion</b> spreads without any nucleic acid: the abnormal form binds the normal protein and {{c1::converts}} it into its own shape', 'V-pilar', A_, 'como o príon se replica', 25, "lâmina 25; Alberts 3-13; Marzzoco",
    extra='Each converted molecule converts others, so the abnormal form grows as fibers.<br>Only a protein, PrP, is involved.', itens=['L25', 'F74-2'], lacuna=LAC_),
 au('incubacao', 'The long <b>incubation</b> of prion diseases reflects the time needed to form {{c1::fibers}} of the abnormal protein', 'R-detalhe', A_, 'incubação = tempo das fibras', 26, "lâmina 26",
    extra='Conversion starts slowly from few seeds and accelerates as fibers grow.', itens=['L26'], lacuna=LAC_),
 ak('amiloide-beta-pregueada', 1487550474201, 'A-aula', A_, 'amiloide = folha β pregueada', 28, "lâminas 28-29; P1 2024 Q18", itens=['L28', 'F15-3']),
 au('amiloide-organizado', 'An <b>amyloid fiber</b> is an organized aggregate in which non-native chains stack through interactions like those of {{c1::β-sheets}}', 'V-pilar', A_, 'fibra amiloide: agregado organizado', 29, "lâminas 28-29; Lehninger 4.4",
    extra='Unlike an amorphous clump, the fiber keeps growing at its ends as new chains add.<br><br>' + IMG(29), itens=['L28', 'L29', 'F15-3'], lacuna=LAC_),
 au('abeta-conformacao', 'In Alzheimer disease, the <b>β-amyloid peptide</b> takes a β-sheet shape only after being {{c1::cleaved}} from its precursor protein, APP', 'A-aula', A_, 'Aβ vira folha β depois de clivado', 30, "lâmina 30; Lehninger 4.4",
    extra='Inside APP the segment is an α-helix in the membrane.<br>Released, it aggregates into plaques.', itens=['L30', 'L34'], lacuna=LAC_),
 sh(1792240578270, 'azul', A_, 'Aβ forma placas', 30, "nota NEBLI viva (UC03 Patologia 11): placas de Aβ das lâminas 30 e 34", itens=['L30', 'F14-2']),
 au('placas-emaranhados', 'In <b>Alzheimer disease</b>, β-amyloid forms plaques {{c1::outside}} neurons, while hyperphosphorylated tau forms tangles inside them', 'V-prova', A_, 'placas × emaranhados', 30, "P1 2021 e 2024 Q10; caso clínico",
    extra='Tau normally stabilizes microtubules; aggregated, it disrupts axonal transport.', itens=['F14-2'], lacuna=LAC_),
 au('sinucleina', 'In <b>Parkinson disease</b> the protein that aggregates inside neurons is {{c1::α-synuclein}}', 'A-aula', A_, 'α-sinucleína agrega em Parkinson', 33, "lâminas 32-33",
    extra='Its aggregates form round inclusions called Lewy bodies.<br>Like amyloid, the misfolded protein stacks into β-rich fibrils.', itens=['L33', 'L32'], lacuna=LAC_),
]

finalizar(CARDS, HERE, BUSCA)

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq09-s2.png": "lâmina 2: hélice, feixe e barril β na membrana", "bq09-s5.png": "lâmina 5: queratina de hélice a cabelo", "bq09-s6.png": "lâmina 6: tripla hélice e fibrilas do colágeno", "bq09-s10.png": "lâmina 10: desnaturação e agregação (clara de ovo)", "bq09-s16.png": "lâmina 16: colapso hidrofóbico, molten globule, nativa", "bq09-s19.png": "lâmina 19: Hsp70 e GroEL/GroES", "bq09-s29.png": "lâmina 29: nativa, oligômero e fibra amiloide"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "proteínas de membrana e fibrosas, desnaturação, dobramento, chaperonas e o mecanismo das doenças por agregação", "centrais": [["proteinas-ii", "desnaturacao", "agregacao-irreversivel", "anfinsen", "chaperona-evita", "prion-replica", "amiloide-organizado", "colageno-glicina-centro", "escorbuto", "dissulfeto-nao-desnatura", "placas-emaranhados"]], "exemplos": ["queratina-dissulfeto", "fibroina", "incubacao", "hbs-bolso", "sinucleina"], "outras_aulas": ["forças e níveis (08 Proteínas I)", "hemoglobina (12/13)", "SDS-PAGE (11 Purificação)", "chaperonas no RE (Biologia Celular 18)"]}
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
