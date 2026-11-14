# Especificação — Proteínas I: estrutura de proteínas (UC01 P1, Bioquímica; 34 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {}
  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
SECOES_MOTIVO = ""  # v20: opcional; a seção do recurso só serve para achar candidatos
SECOES_DA_AULA = []  # v20: opcional (o AnKing entra porque serve a um item da lista, não por estar na seção)
AUTORAL_EXCECAO = ""  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bq08-20261114a"
SHORT = "bq08"
LESSON = "2026-uc01-bioquimica-08-proteinas-i"
DECK = "NEBLI::UC01::P1::Bioquímica::08 Proteínas I"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 14/11/2026"
MEDIA = {f"bq08-s{n}.png": f"img/bq08-s{n}.png" for n in (8, 11, 24, 26, 30, 32)}
IMG = lambda n: f'<img src="bq08-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (14/11/2026): seções de recurso do AnKing (busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt); "
         "significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = [
 (1554075809387, "3ª = forma 3D de uma cadeia (MCAT): lacuna longa; a 3ª entra por terciaria-radicais e pela nota da Biologia Celular 18"),
 (1554075719141, "2ª = dobra local (MCAT): lacuna longa; a 2ª entra pelos cards de pontes H do esqueleto"),
 (1554075414733, "1ª = sequência linear (MCAT): lacuna longa demais; a 1ª entra por 1558227746143 e pelo card forma-nativa"),
 (1555766943798, "ligação peptídica por ataque nucleofílico (MCAT): química orgânica, a aula dá condensação; já coberta por 1554077765117 e pela nota NEBLI 1794562118735"),
 (1558227425089, "carga da extremidade amino: é da Aminoácidos 06 (pI)"),
 (1553885479602, "van der Waals como termo geral de química (dipolo-dipolo e London): não diz o que a lâmina 19 ensina"),
 (1558581904517, "hemoglobina com quatro cadeias e heme: é da Hemoglobina 12/13; a quaternária fica com 1554075861903"),
 (1560438690776, "2-mercaptoetanol no SDS-PAGE: é da Purificação 11"),
 (1476660978476, "cistina = duas cisteínas: já na Aminoácidos 06"),
]  # (nid, motivo) de candidatos lidos e recusados
FORA_DO_RECORTE = []
A_ = "A-bq08"
LAC_ = ("busquei em AnKing, AnKing-MCAT e Referências Externas por palavra (peptide bond, polypeptide, primary/secondary/tertiary/quaternary structure, alpha helix, beta sheet, "
        "disulfide, hydrophobic, salt bridge, van der Waals, proline, native, domain; busca/anking.txt), por significado em 24 consultas (busca/semantica.jsonl) e nas seções AnKing de proteína "
        "(o Step 1 quase não cobre estrutura); o que existe entrou como AnKing-MCAT ou nota NEBLI viva; nenhum card cobra esta relação do item")

CARDS = [
 # B1 Ligação peptídica e peptídeos
 sh(1794562118735, 'azul', A_, 'condensação com saída de água', 3, "nota NEBLI viva (Aminoácidos 06): a condensação das lâminas 3 e 10", itens=['L3', 'L10']),
 sh(1794534479106, 'azul', A_, 'o que sobra é o resíduo', 3, "nota NEBLI viva (Aminoácidos 06): o resíduo da lâmina 3", itens=['L3']),
 sh(1794534478859, 'azul', A_, 'carboxila α com amina α', 3, "nota NEBLI viva (Aminoácidos 06, AnKing-MCAT): quais grupos se ligam", itens=['L3', 'L10']),
 sh(1794534479856, 'rosa', A_, 'glutationa: ligação γ, não peptídica típica', 3, "nota NEBLI viva (Aminoácidos 06): resposta da composta (glutationa)", itens=['F17-1']),
 ak('n-para-c', 1558227370120, 'A-aula', A_, 'escrita da amina para a carboxila', 4, "lâmina 4; P1 2021 item 15 (Ile-Glu-Asn)", itens=['L4', 'F14-4'], origin='AnKing-MCAT'),
 au('peptideo-proteina', 'A chain of up to about {{c1::50}} amino acids is called a <b>peptide</b>, while longer chains are <b>proteins</b>', 'A-aula', A_, 'peptídeo × proteína', 4, "lâmina 4",
    extra='The cutoff is a convention: older slides and Marzzoco use other limits.<br>Size does not change the chemistry, since every link is the same peptide bond.<br><br>', itens=['L4'], lacuna=LAC_),
 au('hormonios-peptidicos', ORG('<b>Peptide hormones</b>, by chain length (examples):<br><br>- 5 residues, analgesia: {{c1::enkephalins}}<br>- 9 residues, raises blood pressure: {{c1::vasopressin}}<br>- 9 residues, uterine contraction: {{c1::oxytocin}}<br>- 29 residues, raises glucose in fasting: {{c1::glucagon}}'), 'R-detalhe', A_, 'hormônios peptídicos', 5, "lâminas 5-6",
    extra='Short chains are enough to act as signals, because each binds a specific receptor.<br><br>', itens=['L5', 'L6'], lacuna=LAC_, organizador=True),
 au('oxitocina-vasopressina', '<b>Oxytocin</b> and <b>vasopressin</b> are nonapeptides whose ring is closed by a Cys1 to Cys6 disulfide, so a {{c1::reducing}} agent opens the ring and inactivates them', 'R-detalhe', A_, 'oxitocina e vasopressina', 5, "lâmina 5; respostas das P1 compostas",
    extra='Without the ring the peptide loses its shape, and so its activity.<br>The two hormones differ at only two positions, enough to change which receptor each binds.<br><br>', itens=['F17-2', 'L5'], lacuna=LAC_),
 au('tamanho-proteinas', '<b>Proteins</b> range from about 100 residues, as in cytochrome c, to nearly 27,000 residues in {{c1::titin}}, the largest known', 'R-detalhe', A_, 'tamanho das proteínas', 7, "lâmina 7 (Lehninger Tab. 3-2)",
    extra='Many proteins have several chains: hemoglobin has four and glutamine synthetase twelve.<br>Size alone says nothing about function.<br><br>', itens=['L7'], lacuna=LAC_),
 # B2 Forma nativa
 ak('primaria-peptidica', 1558227746143, 'A-aula', A_, '1ª mantida por ligações peptídicas', 8, "lâmina 8 (níveis)", itens=['L8'], origin='AnKing-MCAT'),
 au('forma-nativa', 'Each <b>protein</b> folds into one characteristic 3D shape, its {{c1::native}} form, because a given <b>amino acid sequence</b> always folds the same way', 'V-pilar', A_, 'a sequência dita a forma nativa', 8, "lâmina 8; Liao",
    extra='Folding is guided by the sequence itself, so the information for the shape is already in the primary structure.<br><br>' + IMG(8), itens=['L8', 'F63-1', 'L2'], lacuna=LAC_),
 au('ativa-nativa', 'A protein works only in its <b>native form</b>, because its function depends on residues that {{c1::folding}} brings together', 'A-aula', A_, 'só a forma nativa é ativa', 8, "Liao pp. 36-55; lâmina 8",
    extra='An active site is often made of residues far apart in the chain.<br>Lose the fold and those residues drift apart.', itens=['F63-1'], lacuna=LAC_),
 au('compactacao', 'Stretched out in a β conformation, the 585-residue chain of <b>serum albumin</b> would be about 2,000 Å long, but its native globular form measures only about {{c1::100 × 60}} Å', 'R-detalhe', A_, 'quanto a cadeia se dobra', 9, "lâmina 9",
    extra='An α-helix of the same chain would be about 900 Å long.<br>Only extensive folding makes the protein compact.<br><br>', itens=['L9'], lacuna=LAC_),
 au('estabilidade-marginal', '<b>Native proteins</b> are only marginally stable: the folded form is more stable than the unfolded by just {{c1::20 to 65}} kJ/mol, because stability is the sum of many weak interactions', 'A-aula', A_, 'estabilidade marginal', 9, "Lehninger 4.1",
    extra='That is less than a single covalent bond (348 kJ/mol for C to C), so no one interaction holds the fold.<br>The small margin lets proteins change shape when they work.<br><br>', itens=['LV1'], lacuna=LAC_),
 # ligação peptídica: geometria
 au('trans', 'Nearly all <b>peptide bonds</b> in proteins are {{c1::trans}}, since the other isomer would put neighboring side chains in <u>steric clash</u>', 'A-aula', A_, 'peptídica quase sempre trans', 11, "lâmina 11",
    extra='In trans the two α carbons lie on opposite sides of the bond.<br>Bonds before proline are the usual exception, because the ring makes cis less costly.<br><br>' + IMG(11), itens=['L11'], lacuna=LAC_),
 sh(1794534479357, 'azul', A_, 'peptídica não gira: caráter de dupla', 12, "nota NEBLI viva (Aminoácidos 06): o grupo peptídico rígido e planar", itens=['L12', 'LV3', 'F10-1', 'F5-1']),
 au('esqueleto', 'The protein <b>backbone</b> is the repeating chain of amide nitrogen, α carbon and {{c1::carbonyl carbon}}, without the side chains', 'V-prova', A_, 'esqueleto', 12, "lâmina 12; P1 2020 e 2021 (gabarito A)",
    extra='The side chains hang off the α carbons.<br>The peptide bond joins each carbonyl carbon to the next amide nitrogen, so the pattern N, Cα, C repeats along the chain.<br><br>', itens=['L12', 'F13-1'], lacuna=LAC_),
 au('phi-psi', 'The <b>backbone</b> folds by rotating around the two single bonds of each α carbon: the bond to the amide nitrogen turns by angle {{c1::phi}} and the bond to the carbonyl carbon by angle {{c2::psi}}', 'A-aula', A_, 'rotação φ e ψ', 12, "lâmina 12; Lehninger 4.1",
    extra='The peptide bond itself is planar and does not turn.<br>So the whole fold is a choice of these two angles for every residue.<br><br>', itens=['L12', 'LV3'], lacuna=LAC_),
 au('ramachandran', 'A <b>Ramachandran plot</b> shows which phi and psi pairs avoid steric clash: glycine has the widest allowed region and {{c1::proline}} the narrowest', 'R-detalhe', A_, 'Ramachandran', 12, "Lehninger 4.2; lista P1",
    extra='Glycine has only H as its side chain, so little collides.<br>Proline locks phi in its ring.', itens=['LV4', 'F5-1'], lacuna=LAC_),
 au('dobramento', 'The <b>backbone</b> folds by rotation until the chain reaches the shape of lowest {{c1::free energy}}, the one that makes the most favorable interactions among its residues', 'A-aula', A_, 'o que é dobrar', 13, "lâmina 13",
    extra='Folding is the same as enovelamento.<br>Rotating the backbone bonds is what compacts the chain.<br><br>', itens=['L13'], lacuna=LAC_),
 # B3 Forças
 au('forcas', ORG('<b>Forces</b> that hold protein shape:<br><br>- partial charges between polar groups: {{c1::hydrogen bond}}<br>- opposite full charges: {{c1::ionic interaction}}<br>- nonpolar groups avoiding water: {{c1::hydrophobic effect}}<br>- transient dipoles in contact: {{c1::van der Waals}}'), 'V-pilar', A_, 'as quatro forças não covalentes', 14, "lâmina 14",
    extra='All four are noncovalent and weak: a hydrogen bond is about 20 kJ/mol against 348 for a carbon-carbon bond.<br>Only the disulfide is covalent.', itens=['L14'], lacuna=LAC_, organizador=True),
 au('ponte-h', 'A <b>hydrogen bond</b> forms between a hydrogen on oxygen or nitrogen and another oxygen or nitrogen, but a hydrogen bonded to {{c1::carbon}} cannot form one', 'A-aula', A_, 'quem faz ponte H', 15, "lâminas 15-16; lâminas antigas p. 9",
    extra='A carbon-hydrogen bond is nearly nonpolar, so its H has no partial positive charge.<br>The bond is strongest when the three atoms line up.', itens=['L15', 'F62-2'], lacuna=LAC_),
 au('salina', 'An <b>ionic interaction</b> links side chains of <u>opposite charge</u>, such as Lys and Glu, and is also called an electrostatic interaction or a {{c1::salt}} bridge', 'A-aula', A_, 'ponte salina', 17, "lâmina 17; resumo de veterano P1",
    extra='Most charged groups sit on the surface, bonded to water.<br>A salt bridge buried inside is stronger, because water no longer screens it.<br><br>', itens=['L17', 'F10-2'], lacuna=LAC_),
 sh(1794562115924, 'azul', A_, 'efeito hidrofóbico aumenta a entropia da água', 18, "nota NEBLI viva (Aminoácidos 06, AnKing-MCAT): o porquê do efeito hidrofóbico", itens=['L18', 'LV2', 'F70-2']),
 au('hidrofobico-principal', 'The main force behind the <b>compact folding</b> of a protein, driven by the entropy of water, is the {{c1::hydrophobic}} effect', 'V-prova', A_, 'efeito hidrofóbico é a força principal', 21, "lâminas 18 e 21; P1 2020 (q-0148, gabarito E); Lehninger 4.1",
    extra='Nonpolar residues cluster in the core, which frees ordered water and raises its entropy.<br>It is a consequence of the aqueous medium, not an attraction between nonpolar groups.<br>Polar and charged residues stay on the surface.<br><br>', itens=['L21', 'L18', 'Q0148', 'LV2', 'F70-2'], lacuna=LAC_),
 au('van-der-waals', '<b>Van der Waals</b> interactions are attractions between {{c1::transient dipoles}} of nonpolar atoms in close contact', 'A-aula', A_, 'van der Waals', 19, "lâmina 19; apostila antiga",
    extra='Each is tiny, about 1 kJ/mol.<br>Only in the tightly packed core, with thousands of contacts, do they add up.', itens=['L19', 'F1-1'], lacuna=LAC_),
 ak('dissulfeto-oxida', 1554077239974, 'A-aula', A_, 'dissulfeto por oxidação de duas Cys', 20, "lâmina 20; resumo de veterano P1", itens=['L20', 'F10-3'], origin='AnKing-MCAT'),
 au('dissulfeto-covalente', 'A <b>disulfide bond</b> between two cysteines is a {{c1::covalent}} link, yet it is optional: many proteins have none', 'V-prova', A_, 'dissulfeto covalente e opcional', 20, "lâmina 20; P1 2021 item 12",
    extra='Proteins still fold without it, because the many weak interactions carry most of the stability.<br>It is the only one of the forces that holds shape that is covalent.<br><br>', itens=['L20', 'F14-2', 'F10-3'], lacuna=LAC_),
 au('pares-residuos', ORG('<b>Side-chain pairs</b> and their interaction:<br><br>- Leu and Val: {{c1::hydrophobic}}<br>- Tyr and Thr: {{c1::hydrogen bond}}<br>- Asp and Arg: {{c1::ionic}}<br>- Cys and Cys: {{c1::disulfide}}'), 'A-aula', A_, 'pares de resíduos', 21, "P1 2021 item 16; lista P1 (Ala-Lys-Ser)",
    extra='The type of interaction follows from the side chain: nonpolar, polar with OH, charged or thiol.', itens=['F14-3', 'F5-2'], lacuna=LAC_, organizador=True),
 au('mutacao-conservadora', 'A <b>substitution</b> that swaps a residue for one of <u>similar chemistry</u>, as Leu for Val in a hydrophobic contact, is called {{c1::conservative}} and disturbs the fold least', 'A-aula', A_, 'troca conservadora', 21, "P1 2024 q.17 (resposta valina)",
    extra='The contact depends on the nonpolar character, not on the exact residue.<br>A charged residue there would pull water into the core.<br><br>', itens=['F15-2'], lacuna=LAC_),
 # B5 Terciária (exemplo)
 au('raios-x', 'The 3D structure of <b>globular proteins</b> such as chymotrypsin was solved by {{c1::X-ray diffraction}}', 'R-detalhe', A_, 'difração de raios X', 22, "lâmina 22; lâminas antigas p. 8",
    extra='Wireframe and space-filling models of the same data show how compact the folded chain is.', itens=['L22', 'F62-1'], lacuna=LAC_),
 # B4 Secundária
 ak('secundaria-pontes', 1558227869399, 'A-aula', A_, '2ª mantida por pontes H', 23, "lâmina 23", itens=['L23'], origin='AnKing-MCAT'),
 au('secundaria-esqueleto', '<b>Secondary structure</b> is held by hydrogen bonds between the carbonyl oxygen of one peptide group and the {{c1::amide hydrogen}} of another, not by side chains', 'V-prova', A_, 'pontes H do esqueleto', 23, "lâminas 16 e 23; P1 2021 (q-0039, gabarito A)",
    extra='That is why it is regular and repetitive: every residue has the same backbone groups.<br>Side chains matter later, in the tertiary structure.', itens=['L23', 'L16', 'Q0039'], lacuna=LAC_),
 ak('helice-36', 1724534048264, 'A-aula', A_, '3,6 resíduos por volta', 24, "lâmina 24", itens=['L24'], origin='AnKing-MCAT'),
 ak('helice-destra', 1554075911320, 'A-aula', A_, 'hélice destra', 24, "lâmina 24", itens=['L24'], origin='AnKing-MCAT'),
 au('helice-n4', 'In an <b>α-helix</b>, the carbonyl of residue n bonds to the amide of residue {{c1::n + 4}}, along the helix axis', 'V-prova', A_, 'ponte H n → n+4', 24, "lâmina 24; P1 2021 item 8",
    extra='With 3.6 residues per turn, residue n + 4 sits right above n on the next turn.<br><br>' + IMG(24), itens=['L24', 'F14-1'], lacuna=LAC_),
 au('helice-r-fora', 'In an <b>α-helix</b> the side chains of all residues point {{c1::outward}} from the axis of the coil', 'V-prova', A_, 'R para fora na hélice', 24, "lâmina 24; P1 2020 e 2021 (gabarito B)",
    extra='The backbone is packed so tightly along the axis that no room is left inside.<br>So the side chains decide how the helix touches water, membranes or other helices.<br><br>', itens=['L24', 'L25', 'F13-2'], lacuna=LAC_),
 au('helice-cargas', '<b>Polylysine</b> cannot form an α-helix at pH 7, because every side chain is {{c1::positively charged}} and neighbors repel', 'R-detalhe', A_, 'cargas iguais impedem a hélice', 24, "Marzzoco cap. 2",
    extra='At pH 12 Lys loses its charge and the chain coils into a helix.<br>Any run of same-charge residues, such as many Glu, blocks the helix for the same reason.<br><br>', itens=['F70-1'], lacuna=LAC_),
 ak('folha-paralela', 1554076248129, 'A-aula', A_, 'folha β paralela ou antiparalela', 26, "lâminas 26-27", itens=['L26'], origin='AnKing-MCAT'),
 au('folha-r', 'In a <b>β-sheet</b> the backbone is {{c1::extended}}, and the side chains point alternately above and below the sheet', 'A-aula', A_, 'folha β estendida, R acima e abaixo', 26, "lâminas 26-27",
    extra='The hydrogen bonds link neighboring strands, which can be far apart in the sequence.<br><br>' + IMG(26), itens=['L26', 'L27'], lacuna=LAC_),
 au('helice-folha', ORG('<b>Backbone hydrogen bonds</b> join:<br><br>- residues n and n + 4 of one stretch: {{c1::α-helix}}<br>- neighboring strands, often far apart in the sequence: {{c1::β-sheet}}'), 'A-aula', A_, 'hélice × folha: entre quem é a ponte H', 26, "lâminas 24 e 26",
    extra='In the helix each bond runs from n to n + 4.<br>In the sheet it runs across from one strand to the next.<br><br>', itens=['L26', 'L24'], lacuna=LAC_),
 au('fita-anfipatica', 'A segment that alternates <b>polar and nonpolar</b> residues forms an amphipathic {{c1::β-strand}}, with one face of each kind', 'V-prova', A_, 'segmento alternado = fita β anfipática', 26, "P1 2020, 2021 e 2024 (KAELTLREYFDM, gabarito C)",
    extra='Side chains alternate sides along a strand, so every other residue faces the same way.<br>In an α-helix one face repeats only every 3 to 4 residues.', itens=['F13-3'], lacuna=LAC_),
 ak('prolina-interrompe', 1554076389838, 'A-aula', A_, 'prolina interrompe a 2ª', 28, "lâmina 28", itens=['L28'], origin='AnKing-MCAT'),
 au('prolina-porque', '<b>Proline</b> breaks an α-helix because its nitrogen, locked in a ring, has no {{c1::amide hydrogen}} for the helix hydrogen bonds and cannot rotate', 'A-aula', A_, 'por que a prolina quebra', 28, "lâmina 28; Lehninger 4.2; lista P1",
    extra='The same rigidity makes proline common in turns, where the chain must bend.<br><br>', itens=['L28', 'F5-3'], lacuna=LAC_),
 au('volta-beta', 'A <b>β turn</b> reverses the chain by 180° over {{c1::four}} residues, and it often contains {{c2::glycine}}, the most flexible residue', 'A-aula', A_, 'volta β', 28, "Lehninger 4.2; lâminas antigas p. 15",
    extra='A hydrogen bond links the first residue to the fourth.<br>Glycine is small and flexible, and proline takes the cis form easily, so both fit the tight bend.<br>Turns connect antiparallel strands.<br><br>', itens=['LV5', 'F5-3'], lacuna=LAC_),
 # B5 Terciária
 ak('terciaria-hidrofobica', 1558228025477, 'A-aula', A_, '3ª mantida sobretudo por hidrofóbicas', 29, "lâminas 21 e 29", itens=['L29', 'L21'], origin='AnKing-MCAT'),
 sh(1794535359503, 'azul', A_, 'resíduos distantes se aproximam na 3ª', 30, "nota NEBLI viva (Biologia Celular 18): o que a lâmina 30 ensina", itens=['L30', 'F15-1']),
 au('terciaria-radicais', '<b>Tertiary structure</b> is held mainly by interactions between the {{c1::side chains}} of residues that can be far apart in the sequence', 'V-pilar', A_, '3ª = radicais × 2ª = esqueleto', 30, "lâmina 30; P1 2024 q.15",
    extra='Secondary structure, in contrast, uses hydrogen bonds of the backbone.<br>Hydrophobic contacts, hydrogen bonds, salt bridges and disulfides all join side chains.<br><br>' + IMG(30), itens=['L30', 'F15-1', 'L29'], lacuna=LAC_),
 au('dominio', 'A <b>domain</b> is a part of one chain that folds {{c1::independently}} of the rest, as the catalytic and regulatory domains of phosphofructokinase, and belongs to the {{c2::tertiary}} level', 'A-aula', A_, 'domínio', 31, "lâmina 31; P1 2021 item 12 (domínio é da 3ª)",
    extra='Domains can move relative to each other, as in the cleft between the two domains of an enzyme.<br><br>', itens=['L31', 'F14-2'], lacuna=LAC_),
 au('motivo', 'A recurring arrangement of <b>secondary elements</b>, such as β-α-β, is called a {{c1::motif}}, or supersecondary structure', 'R-detalhe', A_, 'motivo', 31, "Lehninger 4.3",
    extra='Motifs sit between the secondary and tertiary levels.<br>Different proteins reuse the same motifs.', itens=['LV6'], lacuna=LAC_),
 # B6 Quaternária
 ak('quaternaria', 1554075861903, 'A-aula', A_, 'estrutura 4ª = várias cadeias', 32, "lâmina 32", itens=['L32'], origin='AnKing-MCAT'),
 au('quaternaria-ligacoes', 'The subunits of a <b>quaternary structure</b>, alike or different, are held together by {{c1::noncovalent}} interactions, like those of the tertiary', 'A-aula', A_, 'o que une as subunidades', 32, "lâmina 32; resumo de veterano P1",
    extra='Deoxyhemoglobin is a tetramer of two α and two β globins.<br><br>' + IMG(32), itens=['L32', 'F10-4'], lacuna=LAC_),
 au('dobramento-duas-regras', 'In water, a <b>protein</b> folds into the shape that forms the maximum number of {{c1::hydrogen}} bonds and places its {{c2::hydrophobic}} residues in the interior', 'V-prova', A_, 'regra dupla do dobramento em água', 13, "P1 2020 (q-0148, gabarito E); Lehninger 4.1", extra='A buried polar group left without a partner destabilizes the fold, so each one is matched by a hydrogen bond or an ionic pair.', itens=['Q0148', 'L13'], lacuna=LAC_),
 au('niveis', ORG('<b>Levels of protein structure</b> and what holds them:<br><br>- Primary, the amino acid sequence: {{c1::peptide}} bonds<br>- Secondary: hydrogen bonds of the {{c1::backbone}}<br>- Tertiary: contacts between {{c1::side chains}}<br>- Quaternary, several chains: {{c1::noncovalent}} bonds'), 'V-pilar', A_, 'níveis e o que mantém cada um', 8, "lâminas 2 e 8 (roteiro item 4)", extra='Only the primary level is built of covalent bonds.<br>Disulfides are the covalent exception that can also reinforce the tertiary and quaternary levels.', itens=['L2', 'L8'], lacuna=LAC_, organizador=True),
 au('superficie-carregados', 'In a <b>globular protein</b>, charged residues such as Asp and Lys face the {{c1::surface}}, where water solvates them', 'A-aula', A_, 'carregados na superfície', 21, "resumo de veterano P1; lista P1", extra='Nonpolar residues such as Ile and Ala are buried instead.<br>A charged group buried without a partner is unstable.', itens=['F10-2'], lacuna=LAC_),
 au('dissulfeto-onde', '<b>Disulfide bonds</b> are rare in cytosolic proteins, because the cytosol is {{c1::reducing}}, but common in secreted and cell-surface proteins', 'A-aula', A_, 'dissulfeto: citosol redutor × secretadas', 20, "resumo de veterano P1; Lehninger", extra='Outside the cell the environment is oxidizing, so two Cys can be oxidized into a disulfide.<br>A reducing agent such as DTT breaks the bond again.', itens=['F10-3'], lacuna=LAC_),
 au('helice-100', 'In an <b>α-helix</b> each residue advances the turn by about {{c1::100}}° from the previous one', 'R-detalhe', A_, '100° por resíduo', 24, "lâmina 24", extra='360° divided by 100° gives 3.6 residues per turn.<br>Each turn rises about 5.4 Å along the axis.', itens=['L24'], lacuna=LAC_),
]

# Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01): propostas em arquivos-trabalho/revisao-bioquimica-uc01-2026-11-14/bq08.json,
# decisões em aplicado-bq08.json. Retirar = sair do spec (o instalador suspende com NEBLI::retirado::<retirado-motivos.json>);
# associada de outra aula retirada lá (1794562118735, condensação, dona: 06) só perde o sh() daqui.
BQR_RETIRAR = {"hidrofobico-principal", "compactacao", "quaternaria-ligacoes", "sh-1794562118735"}
CARDS = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
_BQR_EXTRA_ADD = {'quaternaria': 'Deoxyhemoglobin is a tetramer of two α and two β globins held together by noncovalent contacts.<br><br>' + IMG(32)}
_BQR_EXTRA = {
 'forma-nativa': 'Folding is guided by the sequence itself, so the information for the shape is already in the primary structure.<br>Stretched out, the 585 residues of serum albumin would span about 2,000 Å, yet the folded protein measures about 100 × 60 Å.<br><br>' + IMG(8),
 'volta-beta': 'A hydrogen bond links the first residue to the fourth.<br>Glycine is small and flexible, and proline takes the cis form easily, so both fit the tight bend.<br>Turns connect antiparallel strands, but longer irregular loops can join strands too.<br><br>',
 'dominio': 'Domains can move relative to each other, as in the cleft between the two domains of an enzyme.<br>Each domain often has its own job, such as binding the substrate or a regulator.<br><br>',
}
_BQR_ITENS = {'forma-nativa': ['L9'], 'quaternaria': ['F10-4']}  # itens dos cards retirados (compactacao, quaternaria-ligacoes)
for _c in CARDS:
    if _c["key"] in _BQR_EXTRA_ADD:
        _c["extra_add"] = (_c["extra_add"] + "<br>" if _c.get("extra_add") else "") + _BQR_EXTRA_ADD[_c["key"]]
    if _c["key"] in _BQR_EXTRA:
        _c["extra"] = _BQR_EXTRA[_c["key"]]
    if _c["key"] in _BQR_ITENS:
        _c["itens"] = list(_c.get("itens", [])) + [i for i in _BQR_ITENS[_c["key"]] if i not in _c.get("itens", [])]
REESCRITA_MOTIVOS.update({k: {"Extra": "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): conteúdo do card retirado quaternaria-ligacoes (Hb α2β2, ligações não covalentes, figura da lâmina 32) acrescentado ao Extra sem apagar o original"} for k in _BQR_EXTRA_ADD})

finalizar(CARDS, HERE, BUSCA)

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"dissulfeto-onde": "ganho: onde o dissulfeto existe (citosol redutor × secretadas), não o anel da oxitocina", "prolina-porque": "ganho: por que a prolina quebra a hélice, não o que mantém a 2ª"}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next((c for c in CARDS if c["key"] == _k), {})["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bq08-s8.png": "lâmina 8: níveis 1ª a 4ª, legível", "bq08-s11.png": "lâmina 11: grupo peptídico trans × cis", "bq08-s24.png": "lâmina 24: α-hélice com pontes H n→n+4 e R para fora", "bq08-s26.png": "lâmina 26: folha β antiparalela, vista de cima", "bq08-s30.png": "lâmina 30: interações da terciária entre radicais", "bq08-s32.png": "lâmina 32: desoxi-hemoglobina, quatro cadeias"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "estrutura de proteínas: ligação peptídica, forma nativa, forças, estruturas 2ª, 3ª e 4ª", "centrais": [["estrutura", "forma-nativa", "forcas", "terciaria-radicais", "esqueleto", "dissulfeto-covalente", "terciaria-hidrofobica", "secundaria-esqueleto", "helice-n4", "helice-r-fora", "fita-anfipatica", "niveis", "dobramento-duas-regras"]], "exemplos": ["hormonios-peptidicos", "oxitocina-vasopressina", "tamanho-proteinas", "raios-x"], "outras_aulas": ["colágeno, desnaturação, chaperonas (09 Proteínas II)", "pI (06 Aminoácidos)", "hemoglobina (12/13)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
for _c in CARDS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {"Text": "nota NEBLI viva de outra aula, esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula, esta corrida não a altera"})
from nebli.spec_lib import _call as _ac
_srcs = {c["src"]: c for c in CARDS if c["kind"] == "text"}
for _n in _ac("notesInfo", notes=list(_srcs)):
    _t = _n["fields"]["Text"]["value"]
    _novo = _re.sub(r"\{\{c(\d+)::(.*?)\}\}", lambda m: "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|strong|em)>", "", m.group(2)) + "}}", _t, flags=_re.S)
    if _novo != _t:
        _c = _srcs[_n["noteId"]]
        _c["text"] = _novo
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = "formatação tirada de dentro da lacuna (gate 7); texto igual"

# conferência de fim de UC (14/11): correções de formatação do revisor independente e limpeza de clínica
FIMUC = {"dobramento": [None, "Each fold is a set of rotations of the backbone bonds.<br>Rotating them is what compacts the chain, and the lowest-energy shape is the native one."], "raios-x": [None, "A crystal of the protein scatters X-rays into a pattern, and the pattern gives the position of each atom.<br>The same data can be drawn as wireframe or space-filling models, which show how compact the folded chain is."]}
for _c in CARDS:
    if _c["key"] in FIMUC:
        _t, _x = FIMUC[_c["key"]]
        if _t:
            _c["text"] = ORG(_t[4:]) if _t.startswith("ORG:") else _t
            if _t.startswith("ORG:"): _c["organizador"] = True
        if _x is not None: _c["extra"] = _x
