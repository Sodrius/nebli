# Especificação — <AULA> (<UC> <Pn>, <componente>; <N> lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
_MOT = ("Extra: créditos de imagem/fonte tirados do fim (MEMORY §5); figura com largura fixa < 500 px passa a responsiva (F-20261103-CODEX-03); "
        "quando há extra_add, uma linha da aula acrescentada sem apagar o original")
REESCRITA_MOTIVOS = {**{f"sh-{n}": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"} for n in (1791664580289, 1791664580537, 1791576676015, 1791557941506, 1792170502380, 1791576675592, 1791631342915, 1791631343467, 1791631343342, 1791631343090)}, **{k: {"Extra": _MOT} for k in ("nucleosideo", "nucleotideo", "antiparalela",
                     "pontes-h", "trna-trevo", "trna-cca", "trna-anticodon", "octamero", "gc-tm")}, "trna-cca": {"Extra": _MOT, "Text": "negrito/sublinhado tirado de dentro da lacuna (MODELOS-AUTORAL C1); texto igual"}, "trna-anticodon": {"Extra": _MOT, "Text": "negrito/sublinhado tirado de dentro da lacuna (MODELOS-AUTORAL C1); texto igual"}, "octamero": {"Extra": _MOT, "Text": "lacuna movida de nucleosome para twice: nucleosome já é a resposta da nota associada 1791631342915 (conferência final F-12)"}}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-bm20-20261112a"
SHORT = "bm20"
LESSON = "2026-uc01-biologia-molecular-20-acidos-nucleicos"
DECK = "NEBLI::UC01::P3::Biologia Molecular::20 Estrutura dos ácidos nucleicos"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 12/11/2026"
MEDIA = {f"bm20-s{n}.png": f"img/bm20-s{n}.png" for n in (5, 6, 8, 12, 14, 17, 24, 29, 31, 36, 38, 49, 52, 54, 56, 57, 58)}
IMG = lambda n: f'<img src="bm20-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (12/11/2026): seções de recurso do AnKing (busca/secoes: FirstAid Nucleotides e Chromatin, B&B DNA_Structure, Bootcamp DNA structure e tRNA, OME Nucleic acids, Sketchy chromatin e RNA); "
         "palavra-chave em AnKing e Referências Externas (busca/anking.txt); significado em todos os acervos, inclusive NEBLI vivo (busca/semantica.jsonl). ")
EXCLUIDOS = [
 (1467683857613, "aminoácidos da purina: lacuna de 4 palavras; vai como linha do verso do organizador de bases (lâminas 8 e 50)"),
 (1467683698106, "purinas A e G: entra no organizador de bases (lâminas 7-10)"),
 (1467683705831, "pirimidinas: lacuna de 4 palavras (gate de forma); entra no organizador de bases"),
 (1467683671375, "purina dois anéis: o organizador de bases traz o critério de anéis com a figura da lâmina 8"),
 (1467683773187, "T × U: lacuna de frase inteira; autoral timina-metila"),
 (1557177031658, "PPi (MCAT): negrito dentro da lacuna; autoral ntp-entra"),
 (1554350352186, "Chargaff (MCAT): lacuna de frase inteira; autoral chargaff"),
 (1467683685406, "pirimidina um anel: vai como linha do verso do card de purina dois anéis (custo-efetividade)"),
 (1467682119151, "pares de histonas: 1467682132293 já diz as quatro em dupla e as quase duas voltas"),
 (1467683837488, "extremidade 5' com fosfato: coberta pelo autoral da ligação fosfodiéster 3'-5'"),
 (1467683840789, "extremidade 3'-OH: idem"),
 (1554349961188, "fosfodiéster no esqueleto (MCAT): o autoral cobra o nome e os carbonos 3' e 5'"),
 (1554354494537, "ribose e uracila no RNA (MCAT): coberto pelo organizador DNA × RNA"),
 (1554349580528, "lista de bases (MCAT): coberto pelos cards de purina e pirimidina"),
 (1467927169487, "rRNA o mais abundante: vai como linha do verso do organizador de RNAs"),
 (1467927222859, "braço T do tRNA: a aula só nomeia as alças, não dá a função"),
 (1467927236628, "braço D do tRNA: idem"),
 (1793199683431, "PCR (NEBLI UC03 60): técnica de outra aula; a desnaturação aqui é por calor/pH"),
]
FORA_DO_RECORTE = []
A_ = "A-bm20"
LAC_ = ("busquei em AnKing e AnKing-MCAT (palavra: purine, pyrimidine, nucleoside, glycosidic, phosphodiester, antiparallel, hydrogen bonds, Chargaff, B-DNA, major groove, "
        "melting temperature, hyperchromic, denaturation, histone, nucleosome, chromatin, tRNA, rRNA, ribosome, polycistronic, snRNA, thymine uracil, purine ring, CCA, hydroxyl RNA), "
        "nas seções FirstAid/B&B/Bootcamp/OME/Sketchy do tema, nos acervos externos e no NEBLI vivo por significado; nenhum card cobra esta relação do item")

CARDS = [
 # B1 Fluxo da informação e o gene
 au('dogma', ORG('<b>Flow of genetic information</b>:<br><br>- DNA copied into new DNA: {{c1::replication}}<br>- DNA read into RNA: {{c1::transcription}}<br>- RNA decoded into protein: {{c1::translation}}'), 'V-pilar', A_, 'dogma central', 5, "lâminas 4 e 5",
    extra='A gene is the stretch of DNA whose information ends up in an RNA or a protein.<br>RNA sequence is read three bases at a time to give the amino acid sequence.', itens=['L4', 'L5'], organizador=True, lacuna=LAC_),
 au('gene-partes', 'Along a <b>gene</b>, RNA polymerase binds at the {{c1::promoter}}, the codons that follow specify the protein, and a {{c2::stop codon}} ends it', 'A-aula', A_, 'promotor, códons e parada', 6, "lâmina 6",
    extra='The promoter lies upstream of the coding sequence and is not itself translated.', itens=['L6'], lacuna=LAC_),
 # B2 Bases e pentoses
 au('bases', ORG('<b>Nitrogenous bases</b> by ring number:<br><br>- adenine and guanine, two rings: {{c1::purines}}<br>- cytosine, thymine and uracil, one ring: {{c1::pyrimidines}}'), 'V-pilar', A_, 'purinas × pirimidinas', 8, "lâminas 7-10",
    extra='', itens=['L7', 'L8', 'L9', 'L10'], organizador=True, lacuna=LAC_),
 au('timina-metila', '<b>Thymine</b> is uracil carrying an extra {{c1::methyl}} group', 'A-aula', A_, 'T = U + metila', 9, "lâmina 9; exercício 1",
    extra='That methyl is how DNA (T) and RNA (U) are told apart chemically.', itens=['L9', 'X1'], lacuna=LAC_),
 au('desoxirribose', '<b>Deoxyribose</b>, the sugar of DNA, differs from ribose, the sugar of RNA, only at carbon {{c1::2\'}}, which carries a hydrogen instead of a hydroxyl group', 'V-pilar', A_, '2\'-OH × 2\'-H', 11, "lâminas 11 e 12; exercício 1",
    extra='Both close into a five-membered furanose ring.<br>The missing 2\'-OH is what makes DNA chemically more stable.<br><br>' + IMG(12), itens=['L11', 'L12', 'X1'], lacuna=LAC_),
 # B3 Nucleosídeos e nucleotídeos
 ak('nucleosideo', 1467683788745, 'V-pilar', A_, 'nucleosídeo = base + açúcar', 13, "lâminas 13 e 15", itens=['L13', 'L15']),
 ak('nucleotideo', 1467683795991, 'V-pilar', A_, 'nucleotídeo = + fosfato', 16, "lâmina 16", itens=['L16']),
 au('glicosidica', 'In a <b>nucleoside</b>, the base joins carbon 1\' of the sugar by a β-N-{{c1::glycosidic}} bond, through N1 of pyrimidines and N{{c2::9}} of purines', 'A-aula', A_, 'ligação glicosídica C1\'–N1/N9', 14, "lâminas 13 e 14; resumo P3 p14",
    extra='The phosphate of a nucleotide is attached to carbon 5\' of the sugar.<br><br>' + IMG(14), itens=['L13', 'L14', 'R1'], lacuna=LAC_),
 au('nomenclatura', ORG('<b>Base → nucleoside</b> names:<br><br>- adenine: {{c1::adenosine}}<br>- guanine: {{c1::guanosine}}<br>- cytosine: {{c1::cytidine}}<br>- uracil: {{c1::uridine}}'), 'A-aula', A_, 'nomes dos nucleosídeos', 18, "lâminas 15 e 18",
    extra='Adding phosphate gives AMP, GMP, CMP, UMP; a "d" marks deoxyribose (dAMP).<br>Thymine forms thymidine, found almost only as dTMP in DNA.', itens=['L15', 'L18'], organizador=True, lacuna=LAC_),
 au('atp-ligacoes', 'In <b>ATP</b>, the first phosphate is joined to the ribose by an ester bond, and the second and third are joined by {{c1::phosphoanhydride}} bonds', 'A-aula', A_, 'fosfoéster × fosfoanidrido', 17, "lâmina 17; resumo P3 p14",
    extra='Cleaving the anhydride bonds releases the energy that ATP carries.<br><br>' + IMG(17), itens=['L17', 'R1'], lacuna=LAC_),
 au('transferencia-fosfato', 'An <b>NTP</b> can donate one phosphate to a metabolite, leaving an NDP, or a {{c1::pyrophosphate}}, leaving an NMP', 'R-detalhe', A_, 'transferência de fosfato ou pirofosfato', 20, "lâminas 19 e 20",
    extra='ATP itself is built by adding phosphates one at a time: AMP → ADP → ATP.', itens=['L19', 'L20'], lacuna=LAC_),
 # B4 Polinucleotídeos
 au('fosfodiester', 'A {{c1::phosphodiester}} bond links the {{c2::3\'}}-OH of one nucleotide to the 5\'-phosphate of the next, so every <b>nucleic acid chain</b> has polarity', 'V-pilar', A_, 'ligação fosfodiéster 3\'-5\'', 21, "lâminas 21 e 23; exercício 2; resumo P3 p14",
    extra='The free 5\'-phosphate end and the free 3\'-OH end make the two ends different.<br>The sugar-phosphate backbone is the same in DNA and RNA.', itens=['L21', 'L23', 'X2', 'R1'], lacuna=LAC_),
 au('ntp-entra', 'Each <b>nucleotide added</b> to a growing nucleic acid chain arrives as a nucleoside {{c1::triphosphate}}, and pyrophosphate is released', 'A-aula', A_, 'NTP entra e sai PPi', 22, "lâmina 22",
    extra='The 3\'-OH of the chain attacks the innermost phosphate, so the chain grows at its 3\' end.', itens=['L22'], lacuna=LAC_),
 au('leitura-5-3', 'By convention a <b>nucleic acid sequence</b> is written from its 5\' end, just as a protein is written from its {{c1::N}}-terminus', 'A-aula', A_, 'leitura 5\'→3\'', 24, "lâminas 21 e 24",
    extra='The partner strand runs the other way and is written 3\'→5\' underneath.<br>In RNA the same sequence uses U where DNA has T.<br><br>' + IMG(24), itens=['L21', 'L24'], lacuna=LAC_),
 # B5 Dupla hélice
 au('franklin', '<b>Rosalind Franklin</b>\'s {{c1::X-ray diffraction}} images were key evidence for Watson and Crick\'s double-helix model of DNA', 'R-detalhe', A_, 'Franklin, Watson e Crick', 26, "lâmina 26",
    extra='Crick knew DNA was helical; Watson proposed the hydrogen-bonded base pairs.', itens=['L26'], lacuna=LAC_),
 ak('antiparalela', 1554348455670, 'V-pilar', A_, 'dupla hélice antiparalela', 27, "lâminas 27 e 28: dupla hélice antiparalela", origin='MCAT', itens=['L27', 'L28']),
 ak('pontes-h', 1554350082068, 'V-pilar', A_, 'A=T duas, G≡C três pontes', 29, "lâminas 26 e 29", origin='MCAT', itens=['L26', 'L29'],
    extra_add=IMG(29)),
 au('dentro-fora', 'In the <b>double helix</b>, the bases pair and stack inside, while the {{c1::sugar-phosphate}} backbones face the water outside', 'V-pilar', A_, 'bases dentro, esqueleto fora', 30, "lâmina 30; Alberts cap. 4",
    extra='Each purine-pyrimidine pair has the same width, so the two backbones stay a constant distance apart.', itens=['L30', 'BL1', 'AP1'], lacuna=LAC_),
 au('estabilizacao', 'Besides <b>hydrogen bonds</b> between pairs, the double helix is held together by {{c1::base stacking}} and by cations that shield the repulsion between {{c2::phosphates}}', 'A-aula', A_, 'forças que estabilizam a hélice', 30, "resumo P3 p15; exercício 3",
    extra='Stacking adds van der Waals and hydrophobic contacts between neighboring bases.<br>That is why more salt raises the melting temperature.', itens=['R3', 'X3'], lacuna=LAC_),
 au('bdna', '<b>B-DNA</b> is a right-handed helix with about {{c1::10}} base pairs per turn: 0.34 nm between bases and {{c2::3.4}} nm per turn', 'A-aula', A_, 'B-DNA: 10 pb, 0,34 e 3,4 nm', 31, "lâminas 27 e 31; Alberts cap. 4",
    extra='Its diameter is about 2 nm.', itens=['L31', 'L27', 'BL1'], lacuna=LAC_),
 au('chargaff', '<b>Chargaff\'s rule</b>: in double-stranded DNA the amount of adenine equals that of {{c1::thymine}}, and guanine equals {{c1::cytosine}}', 'A-aula', A_, 'regra de Chargaff', 27, "resumo P3 p14; exercício 3",
    extra='So purines equal pyrimidines, because every pair joins one of each.', itens=['R2', 'X3'], lacuna=LAC_),
 au('fita-simples', 'A <b>nucleic acid</b> whose base composition has adenine ≠ thymine and guanine ≠ cytosine is {{c1::single-stranded}}', 'A-aula', A_, 'Chargaff violada = fita simples', 27, "exercício 4; Alberts cap. 4",
    extra='In a double helix each strand is the exact complement of the other, so A must equal T and G must equal C.', itens=['X4', 'BL3'], lacuna=LAC_),
 au('genoma', 'The <b>haploid genome</b> holds about {{c1::4 million}} base pairs in E. coli and about {{c2::3 billion}} in humans', 'R-detalhe', A_, 'tamanho do genoma', 27, "lâmina 27; exercício 7",
    extra='Stretched out, the DNA of one human cell is over a meter long.', itens=['L27', 'X7'], lacuna=LAC_),
 # B6 RNAs
 au('classes-rna', ORG('<b>Cellular RNAs</b> by role:<br><br>- carries the message to ribosomes: {{c1::mRNA}}<br>- brings activated amino acids: {{c1::tRNA}}<br>- main structural and catalytic part of ribosomes: {{c1::rRNA}}<br>- splicing of eukaryotic gene transcripts: {{c2::snRNA}}<br>- maturation of the other non-coding RNAs in the nucleolus: {{c2::snoRNA}}'), 'V-pilar', A_, 'tipos de RNA', 32, "lâminas 25 e 32; exercício 12",
    extra='rRNA is the most abundant RNA; tRNA the smallest.<br>Small RNAs such as siRNA control mRNA translation and stability.', itens=['L25', 'L32', 'X12'], organizador=True, organizacao_preferencia_davi="MODELOS-AUTORAL C4: conjunto maior se divide em grupos c1/c2 que a aula reconhece (1793199677933, 1792753605841)", lacuna=LAC_),
 sh(1791664580289, 'azul', A_, 'mRNA policistrônico em bactérias', 33, "lâmina 33; exercício 9 (NEBLI UC03 29)", itens=['L33', 'X9']),
 sh(1791664580537, 'azul', A_, 'mRNA monocistrônico em eucariotos', 33, "lâmina 33 (NEBLI UC03 29)", itens=['L33']),
 au('introns', 'A <b>eukaryotic gene</b> contains {{c1::introns}} that are transcribed but spliced out before the mRNA leaves the nucleus, whereas bacterial genes are continuous', 'A-aula', A_, 'gene eucariótico × bacteriano', 34, "lâmina 34; exercício 9",
    extra='The mature eukaryotic mRNA also gets a 5\' cap and a poly-A tail.', itens=['L34', 'X9'], lacuna=LAC_),
 ak('trna-trevo', 1467927195193, 'A-aula', A_, 'tRNA pequeno em trevo', 36, "lâminas 35 e 36", itens=['L35', 'L36'],
    extra_add='Its loops: acceptor stem (CCA end), D loop (dihydrouridine), TΨC loop (ribothymidine, pseudouridine, cytidine) and anticodon loop.<br><br>' + IMG(36)),
 ak('trna-cca', 1467927212415, 'A-aula', A_, 'aminoácido no CCA 3\'', 37, "lâmina 37: o aminoácido liga na adenosina 3' terminal", itens=['L37']),
 ak('trna-anticodon', 1467927201468, 'A-aula', A_, 'alça do anticódon', 38, "lâminas 36 e 38", itens=['L38', 'L36']),
 au('trna-modificadas', '<b>Unusual bases</b> such as pseudouridine, dihydrouridine and inosine are a hallmark of {{c1::tRNA}}', 'R-detalhe', A_, 'bases modificadas do tRNA', 38, "lâminas 35 e 38",
    extra='A tRNA has 73 to 94 nucleotides, and every amino acid has at least one tRNA.<br><br>' + IMG(38), itens=['L35', 'L38'], lacuna=LAC_),
 au('ribossomo-massa', 'By mass, the <b>ribosome</b> is about {{c1::two-thirds}} rRNA and one-third protein', 'A-aula', A_, 'ribossomo 2/3 RNA', 39, "lâmina 39",
    extra='It has two subunits, and its rRNAs are encoded in DNA like any other RNA.', itens=['L39'], lacuna=LAC_),
 sh(1791576676015, 'azul', A_, 'ribossomo procariótico 70S', 40, "lâmina 40 (NEBLI UC03 26)", itens=['L40']),
 sh(1791557941506, 'azul', A_, 'ribossomo eucariótico 80S', 40, "lâmina 40 (NEBLI UC03 43)", itens=['L40']),
 au('rna-grampos', 'Although <b>RNA</b> is single-stranded, it folds back on itself by internal base pairing into {{c1::hairpins}}, giving tRNA and rRNA their shapes', 'A-aula', A_, 'estrutura secundária do RNA', 41, "lâminas 33 e 41; resumo P3 p16",
    extra='In RNA, G pairs with C and A pairs with U.', itens=['L41', 'R6'], lacuna=LAC_),
 # B7 Cromatina
 sh(1792170502380, 'azul', A_, 'procarioto: DNA no nucleoide', 43, "lâmina 43 (NEBLI UC03 43)", itens=['L43']),
 sh(1791576675592, 'azul', A_, 'DNA eucariótico linear', 44, "exercício 8 (NEBLI UC03 26)", itens=['X8']),
 au('nucleo-1m', 'A human <b>nucleus</b> about 5 µm wide holds about {{c1::1.2 m}} of DNA, split among 46 chromosomes', 'A-aula', A_, '1,2 m de DNA no núcleo', 44, "lâmina 44; exercício 10",
    extra='This needs about 100,000-fold packing, done by histones and other chromatin proteins.<br>Counting the whole diploid genome (6 billion base pairs) in a larger nucleus of about 10 µm gives about 2 m.', itens=['L44', 'X10'], lacuna=LAC_),
 au('cromatina', '<b>Chromatin</b>, DNA bound to histone and non-histone proteins, packs DNA into the nucleus and, by controlling access, regulates gene {{c1::expression}} and replication', 'A-aula', A_, 'cromatina e suas funções', 45, "lâmina 45",
    extra='It also strengthens DNA for cell division and protects it from damage.', itens=['L45'], lacuna=LAC_),
 sh(1791631342915, 'verde', A_, 'nucleossomo: DNA negativo em histonas positivas', 46, "lâminas 46-48 (NEBLI UC03 52)", itens=['L46', 'L47', 'L48']),
 sh(1791631343467, 'azul', A_, 'histonas ricas em Lys e Arg', 46, "lâmina 46; q-0302; exercício 11 (NEBLI UC03 52)", itens=['L46', 'X11', 'Q0302']),
 ak('octamero', 1467682132293, 'V-pilar', A_, 'octâmero H2A, H2B, H3, H4', 47, "lâmina 47; q-0302; exercício 11", itens=['L47', 'Q0302', 'X11', 'R9', 'R10', 'R11', 'R12'], fields_override={'Text': '<div>A(n) <b>nucleosome</b> is made up of a <b>strand of DNA</b> wrapped nearly {{c1::twice}} around <i>two</i> copies of H2A, H2B, H3, and H4</div>'}),
 au('nucleossomo-147', 'Each <b>nucleosome core</b> wraps {{c1::147}} base pairs of DNA around the histone octamer, and linker DNA joins it to the next', 'A-aula', A_, '147 pb e DNA de ligação', 47, "q-0302; Alberts cap. 4",
    extra='Nucleosomes repeat about every 200 base pairs and shorten DNA to about a third.', itens=['Q0302', 'BL2'], lacuna=LAC_),
 sh(1791631343342, 'azul', A_, 'H1 fora do nucleossomo', 48, "resumo P2 p49 / P3 p27 (NEBLI UC03 52)", itens=['R7']),
 sh(1791631343090, 'azul', A_, 'H1: fibra de 30 nm', 48, "lâminas 48 e 49 (NEBLI UC03 52)", itens=['L48', 'L49', 'R7']),
 au('niveis', ORG('<b>DNA packing</b> levels, from thinnest to thickest:<br><br>- double helix: 2 nm<br>- nucleosomes as beads on a string: {{c1::11}} nm<br>- fiber compacted with histone H1: {{c1::30}} nm<br>- loops on a protein scaffold, then the {{c1::condensed chromosome}}'), 'A-aula', A_, 'níveis de compactação', 49, "lâminas 48 e 49; exercício 10",
    extra='The negative charge of DNA is neutralized by the positive histones, so it takes less space.<br><br>' + IMG(49), itens=['L49', 'L48', 'X10'], organizador=True, lacuna=LAC_),
 # B8 Propriedades e funções
 au('uv-260', '<b>Purine and pyrimidine</b> rings absorb ultraviolet light strongly, with a peak near {{c1::260}} nm', 'A-aula', A_, 'absorção UV 260 nm', 51, "lâminas 51 e 52",
    extra='The spectrum shifts with pH because protonation changes the rings.<br>This absorbance is used to measure and follow DNA.<br><br>' + IMG(52), itens=['L51', 'L52'], lacuna=LAC_),
 au('funcoes-ntp', ORG('<b>Nucleotide roles</b> in metabolism:<br><br>- central energy carrier: {{c1::ATP}}<br>- protein synthesis: {{c1::GTP}}<br>- lipid synthesis: {{c1::CTP}}<br>- carbohydrate metabolism: {{c1::UTP}}'), 'A-aula', A_, 'funções dos nucleotídeos', 53, "lâmina 53",
    extra='Cyclic nucleotides such as cAMP and cGMP act as intracellular signals.', itens=['L53'], organizador=True, lacuna=LAC_),
 # B9 Sulcos, desnaturação e renaturação
 au('sulco-maior', '<b>Transcription factors</b> read the base sequence in the DNA {{c1::major groove}}, where the edges of the bases are exposed without opening the helix', 'V-pilar', A_, 'sulco maior', 54, "lâmina 54; resumo P3 p15 e p17",
    extra='The major groove is wide enough to fit a protein α-helix.<br>The minor groove offers fewer contacts.', itens=['L54', 'R4'], lacuna=LAC_),
 au('desnatura', 'Heat or extreme pH <b>denature DNA</b> by breaking the {{c1::hydrogen bonds}} between bases, while the covalent backbone stays intact', 'V-pilar', A_, 'desnaturação: pontes de H', 55, "exercício 5; tabela físico-química",
    extra='pH changes the protonation of the bases, so they can no longer pair.', itens=['X5', 'X14'], lacuna=LAC_),
 au('hipercromico', 'When <b>DNA denatures</b>, its absorbance at 260 nm rises by 30–40%, the {{c1::hyperchromic}} effect, because unstacked bases absorb more', 'A-aula', A_, 'efeito hipercrômico', 55, "lâmina 55; exercício 6",
    extra='So single-stranded DNA absorbs more UV than double-stranded DNA.<br><br>' + IMG(57), itens=['L55', 'X6', 'X14'], lacuna=LAC_),
 ak('gc-tm', 1467683854499, 'V-pilar', A_, 'mais G+C, maior Tm', 56, "lâminas 30, 56 e 57; exercício 6", itens=['L30', 'L56', 'L57', 'X6'],
    extra_add='G≡C pairs have three hydrogen bonds and stack more strongly than A=T pairs.<br><br>' + IMG(56)),
 au('tm', 'The <b>melting temperature (Tm)</b> of DNA is the temperature at which {{c1::half}} of the double helix is denatured', 'A-aula', A_, 'definição de Tm', 57, "lâminas 56 e 57; resumo P3 p16",
    extra='Tm rises with G+C content and with salt concentration.<br><br>' + IMG(57), itens=['R5', 'L57'], lacuna=LAC_),
 au('renaturacao', 'When heated DNA is cooled {{c1::slowly}}, complementary strands find each other and <b>renature</b>: slow nucleation, then fast zippering', 'A-aula', A_, 'renaturação', 58, "lâmina 58; exercício 5",
    extra='Rapid cooling leaves strands separated because they pair locally at random.<br><br>' + IMG(58), itens=['L58', 'X5'], lacuna=LAC_),
 # B10 DNA × RNA
 au('rna-2oh', 'Because ribose has a <b>2\'-OH</b> next to the 3\' bond, RNA is easily {{c1::hydrolyzed}}, while DNA is stable enough to store genetic information', 'V-pilar', A_, '2\'-OH torna o RNA lábil', 59, "lâmina 59; tabela físico-química; q-0402",
    extra='Mild alkali cleaves RNA but only denatures double-stranded DNA.<br>RNA is made to be used and then discarded.', itens=['L59', 'X14', 'Q0402'], lacuna=LAC_),
 au('dna-x-rna', ORG('<b>DNA × RNA</b>:<br><br>- sugar: deoxyribose × {{c1::ribose}}<br>- pyrimidine: thymine × {{c1::uracil}}<br>- usual form: double helix × {{c1::single strand}}'), 'V-pilar', A_, 'DNA × RNA', 59, "q-0402; exercício 1; lâminas 11 e 23",
    extra='DNA is the stable archive; RNA is the working copy.', itens=['Q0402', 'X1', 'L23', 'L11'], organizador=True, lacuna=LAC_),
]

CARDS += [
 au('ligacoes', ORG('<b>Bonds in nucleotides</b>:<br><br>- base to sugar: {{c1::glycosidic}}<br>- sugar to phosphate: {{c1::phosphoester}}<br>- phosphate to phosphate: {{c1::phosphoanhydride}}<br>- nucleotide to nucleotide: {{c1::phosphodiester}}'), 'A-aula', A_, 'as quatro ligações', 17, "resumo P3 p14; lâminas 13, 17 e 21",
    extra='Phosphodiester joins the 3\'-OH of one nucleotide to the phosphate of the next.<br>Phosphoanhydride bonds are the ones that carry energy in ATP.<br><br>' + IMG(17), itens=['R1', 'L13', 'L17', 'L21'], organizador=True, lacuna=LAC_,
    duplicacao_ok="ganho: organizador do conjunto que o resumo cobra; os avulsos ensinam o mecanismo de cada ligação (MODELOS C4)"),
 au('fita-complementar', 'The strand that pairs with <b>5\'-TTAGC-3\'</b> is written 5\'-{{c1::GCTAA}}-3\', because the partner strand runs <u>antiparallel</u>', 'A-aula', A_, 'escrever a fita complementar', 24, "exercício 3; lâmina 24",
    extra='Pair each base (A with T, G with C) and read the partner backward: 3\'-AATCG-5\' is 5\'-GCTAA-3\'.<br>In RNA, T is replaced by U.<br><br>' + IMG(24), itens=['X3', 'L24'], lacuna=LAC_),
 au('anel-purina', ORG('<b>Purine ring</b> atoms by source:<br><br>- C4, C5 and N7: {{c1::glycine}}<br>- N1: {{c1::aspartate}}<br>- N3 and N9: {{c1::glutamine}}'), 'R-detalhe', A_, 'origem do anel de purina', 50, "lâminas 8 e 50",
    extra='CO2 and formate (via tetrahydrofolate) supply the remaining carbons.<br><br>' + IMG(8), itens=['L50', 'L8'], organizador=True, lacuna=LAC_),
 au('cromossomo-100mb', 'Each <b>eukaryotic chromosome</b> holds one linear, unbranched DNA molecule that can exceed {{c1::100 million}} base pairs', 'A-aula', A_, 'uma molécula por cromossomo', 44, "exercício 8; lâmina 44",
    extra='Such a long molecule is fragile and breaks easily during extraction.<br>A bacterial chromosome is usually a single circular molecule.', itens=['X8', 'L44'], lacuna=LAC_),
 au('tm-reta', '<b>DNA melting temperature</b> rises about {{c1::0.4}} degrees Celsius for each 1% of guanine plus cytosine, starting near 70 degrees when the DNA has no guanine or cytosine', 'R-detalhe', A_, 'Tm pela % G+C', 56, "resumo P3 p16; lâmina 56",
    extra='Tm is about 69.3 + 0.41 × (%G+C), so a DNA with 50% G+C melts near 90 degrees.<br><br>' + IMG(56), itens=['R5', 'L56'], lacuna=LAC_),
]
CORRECOES = {"dogma": ["<div data-nebli-organizacao=\"true\"><b>Flow of genetic information</b>:<br><br>- DNA copied into new DNA: {{c1::replication}}<br>- DNA read into RNA: {{c1::transcription}}<br>- RNA decoded into protein: {{c1::translation}}</div>", "A gene is the stretch of DNA whose information ends up in an RNA or a protein.<br>RNA sequence is read three bases at a time to give the amino acid sequence.<br><br><img src=\"bm20-s5.png\" style=\"width:100%;max-width:700px;height:auto\">"], "gene-partes": ["Along a <b>gene</b>, RNA polymerase binds at the {{c1::promoter}}, the codons that follow specify the protein, and a {{c2::stop codon}} ends it", "The promoter lies upstream of the coding sequence and is not itself translated.<br><br><img src=\"bm20-s6.png\" style=\"width:100%;max-width:700px;height:auto\">"], "bases": ["<div data-nebli-organizacao=\"true\"><b>Nitrogenous bases</b> by ring number:<br><br>- adenine and guanine, two rings: {{c1::purines}}<br>- cytosine, thymine and uracil, one ring: {{c1::pyrimidines}}</div>", "Mnemonic from the lecture: CUT for the pyrimidines (cytosine, uracil, thymine) and GA for the purines (guanine, adenine).<br>Thymine occurs only in DNA and uracil only in RNA.<br><br><img src=\"bm20-s8.png\" style=\"width:100%;max-width:700px;height:auto\">"], "timina-metila": ["<b>Thymine</b> is uracil carrying an extra {{c1::methyl}} group", "The methyl sits on carbon 5 of the ring.<br>It is how T (DNA) and U (RNA) are told apart chemically."], "atp-ligacoes": ["In <b>ATP</b>, the first phosphate is joined to the ribose by an ester bond, whereas the phosphates are joined to each other by {{c1::phosphoanhydride}} bonds", "Cleaving the anhydride bonds releases the energy that ATP carries.<br><br><img src=\"bm20-s17.png\" style=\"width:100%;max-width:700px;height:auto\">"], "fosfodiester": ["A {{c1::phosphodiester}} bond links the 3'-OH of one nucleotide to the 5'-phosphate of the next, so every <b>nucleic acid chain</b> has polarity", "One phosphate forms two ester bonds, one to each sugar, hence 'di-ester'.<br>The chain keeps a free 5'-phosphate at one end and a free 3'-OH at the other.<br>The backbone is the same in DNA and RNA."], "ntp-entra": ["A growing <b>nucleic acid chain</b> adds each new nucleoside triphosphate at its {{c1::3'}} end, releasing pyrophosphate", "The chain's 3'-OH attacks the innermost (alpha) phosphate of the incoming NTP.<br>That is why nucleic acids are synthesized 5' to 3'."], "leitura-5-3": ["By convention a <b>nucleic acid sequence</b> is written from its 5' end, just as a protein is written from its {{c1::amino}}-terminus (N)", "The partner strand runs the other way and is written 3'→5' underneath.<br>In RNA the same sequence uses U where DNA has T.<br><br><img src=\"bm20-s24.png\" style=\"width:100%;max-width:700px;height:auto\">"], "genoma": ["<div data-nebli-organizacao=\"true\"><b>Haploid genome</b> size in base pairs:<br><br>- E. coli: {{c1::4 million}}<br>- yeast: {{c1::14 million}}<br>- fruit fly: {{c1::170 million}}<br>- human: {{c1::3 billion}}</div>", "The E. coli chromosome is about 1.6 mm long and the human genome about 1.2 m.<br>Both must fold to fit inside a cell."], "estabilizacao": ["Besides <b>hydrogen bonds</b> between pairs, the double helix is held together by {{c1::base stacking}} and by cations that shield the repulsion between {{c2::phosphates}}", "Stacking adds van der Waals and hydrophobic contacts between neighboring bases.<br>More salt means more cations shielding the phosphates, so the melting temperature rises."], "bdna": ["<b>B-DNA</b> is a right-handed helix with about 10 base pairs per turn: {{c1::0.34}} nm between bases and {{c1::3.4}} nm per turn", "Its diameter is about 2 nm.<br>10 pairs × 0.34 nm = 3.4 nm per turn.<br><br><img src=\"bm20-s31.png\" style=\"width:100%;max-width:700px;height:auto\">"], "classes-rna": ["<div data-nebli-organizacao=\"true\"><b>Cellular RNAs</b> by role:<br><br>- carries the message to ribosomes: {{c1::mRNA}}<br>- brings activated amino acids: {{c1::tRNA}}<br>- main structural part of ribosomes: {{c1::rRNA}}<br>- splicing of eukaryotic gene transcripts: {{c2::snRNA}}<br>- chemical modification of ribosomal and transfer RNAs in the nucleolus: {{c2::snoRNA}}</div>", "Messenger (mRNA), transfer (tRNA), ribosomal (rRNA), small nuclear (snRNA), small nucleolar (snoRNA).<br>rRNA is the most abundant RNA and tRNA the smallest.<br>Small RNAs such as siRNA control mRNA translation and stability."], "trna-modificadas": ["<b>Unusual bases</b> such as pseudouridine, dihydrouridine and inosine are a hallmark of {{c1::tRNA}}", "tRNA (transfer RNA) has 73 to 94 nucleotides, and every amino acid has at least one tRNA.<br><br><img src=\"bm20-s38.png\" style=\"width:100%;max-width:700px;height:auto\">"], "ribossomo-massa": ["By mass, the <b>ribosome</b> is about {{c1::two-thirds}} rRNA, and the rest is protein", "That makes the ribosome mostly RNA.<br>Ribosomal RNA (rRNA) is encoded in DNA like any other RNA, and the ribosome has two subunits."], "funcoes-ntp": ["<div data-nebli-organizacao=\"true\"><b>Nucleotide roles</b> in metabolism:<br><br>- central energy carrier: {{c1::ATP}}<br>- protein synthesis: {{c1::GTP}}<br>- lipid synthesis: {{c1::CTP}}<br>- carbohydrate metabolism: {{c1::UTP}}</div>", "All nucleoside triphosphates carry energy, and ATP is the central one.<br>Cyclic nucleotides such as cAMP and cGMP act as intracellular signals."], "sulco-maior": ["<b>Transcription factors</b> read the base sequence in the DNA {{c1::major groove}}, where the edges of the bases are exposed without opening the helix", "The major groove is wide enough to fit a protein α-helix.<br>The minor groove offers fewer contacts.<br><br><img src=\"bm20-s54.png\" style=\"width:100%;max-width:700px;height:auto\">"], "hipercromico": ["When <b>DNA denatures</b>, its absorbance at 260 nm changes by 30-40%: the {{c1::hyperchromic}} effect", "It rises because unstacked bases absorb more UV.<br>So single-stranded DNA absorbs more UV than double-stranded DNA.<br><br><img src=\"bm20-s57.png\" style=\"width:100%;max-width:700px;height:auto\">"], "renaturacao": ["When heated DNA is cooled slowly, complementary strands <b>renature</b> in two steps: slow {{c1::nucleation}}, then fast {{c2::zippering}}", "Rapid cooling leaves strands separated because they pair locally at random.<br><br><img src=\"bm20-s58.png\" style=\"width:100%;max-width:700px;height:auto\">"], "rna-2oh": ["<b>RNA</b> is easily hydrolyzed because its ribose carries a {{c1::2'-OH}} beside the 3' bond, whereas DNA lacks it and is stable enough to store genetic information", "Mild alkali cleaves RNA but only denatures double-stranded DNA.<br>RNA is made to be used and then discarded."], "transferencia-fosfato": ["An <b>NTP</b> (nucleoside triphosphate) can donate one phosphate to a metabolite, leaving an NDP (diphosphate), or a {{c1::pyrophosphate}}, leaving an NMP (monophosphate)", "ATP itself is built by adding phosphates one at a time: AMP → ADP → ATP."], "nomenclatura": ["<div data-nebli-organizacao=\"true\"><b>Base → nucleoside</b> names:<br><br>- adenine: {{c1::adenosine}}<br>- guanine: {{c1::guanosine}}<br>- cytosine: {{c1::cytidine}}<br>- uracil: {{c1::uridine}}</div>", "Adding one phosphate gives the monophosphates AMP, GMP, CMP and UMP; a \"d\" marks deoxyribose (dAMP).<br>Thymine forms thymidine, found almost only as dTMP in DNA."]}
for _c in CARDS:
    if _c["key"] in CORRECOES:
        _c["text"], _c["extra"] = CORRECOES[_c["key"]]
        _c["cores"] = {}

# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05): auditoria de completude independente
RPE_ = "revisão pós-entrega: " + LAC_ + ". Busca de 13/11 nas seções FirstAid/B&B/Bootcamp/OME do tema (busca/secoes), por palavra (busca/anking.txt, AnKing e MCAT) e nos decks NEBLI vivos (BC 38, BM 22, BM 23): nenhum card diz esta relação"
ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
MEDIA["bm20-s40.png"] = "img/bm20-s40.png"
# deixam de ser excluídos: a auditoria pede a relação na frente (alças do tRNA, extremidades 5'/3', rRNA mais abundante)
EXCLUIDOS[:] = [e for e in EXCLUIDOS if e[0] not in (1467927222859, 1467927236628, 1467683837488, 1467683840789, 1467927169487)]
CARDS += [
 # B3 nucleotídeos
 au('rpe-fosfato-c5', "In a <b>nucleotide</b>, the phosphate is joined by an ester bond to carbon {{c1::5'}} of the sugar", 'A-aula', A_, "fosfato no C5'", 16, "lâmina 16; resumo P3 p14",
    extra="The base sits on carbon 1' and the chain continues through the 3'-OH.<br>One, two or three phosphates there give the NMP, NDP and NTP.", itens=['L16', 'R1'], lacuna=RPE_),
 au('rpe-dtmp', "<b>Thymine</b> occurs only in DNA, so its nucleotide exists only as {{c1::dTMP}}, while uracil, found only in RNA, forms UMP", 'A-aula', A_, 'dTMP × UMP e o prefixo d', 18, "lâmina 18 (tabela de nomenclatura)",
    extra="The lowercase d marks deoxyribose, as in dAMP, dGMP and dCMP.<br>The nucleotides are also named as acids: adenylic, guanylic, cytidylic, thymidylic and uridylic acid.", itens=['L18'], lacuna=RPE_),
 au('rpe-atp-fosforilacao', "<b>ATP</b> is built from AMP by two successive {{c1::phosphorylations}}, the first one giving ADP", 'R-detalhe', A_, 'AMP → ADP → ATP', 19, "lâmina 19",
    extra="Each step adds one phosphate through a phosphoanhydride bond.<br>Those bonds are the ones that store the energy ATP carries.", itens=['L19'], lacuna=RPE_),
 # B4 polinucleotídeos
 ak('rpe-5p', 1467683837488, 'A-aula', A_, "extremidade 5' com fosfato", 21, "lâminas 21 e 24: extremidades 5'-P e 3'-OH", itens=['L21', 'L24']),
 ak('rpe-3oh', 1467683840789, 'A-aula', A_, "extremidade 3' com hidroxila", 21, "lâminas 21 e 24: extremidades 5'-P e 3'-OH", itens=['L21', 'L24']),
 sh(1794542260875, 'azul', A_, 'fita molde (antissenso)', 24, "q-0304 a); Exercícios 1 q13; resumo P3 p15 (NEBLI UC01 22)", itens=['L24', 'X3']),
 sh(1794542261125, 'azul', A_, 'fita codificadora (senso)', 24, "q-0304 a); Exercícios 1 q13; resumo P3 p15 (NEBLI UC01 22)", itens=['L24', 'X3']),
 # B5 dupla hélice
 au('rpe-autores', ORGD("<b>Double helix of DNA</b>, who contributed what:<br><br>- X-ray diffraction data: {{c1::Rosalind Franklin}}<br>- knew DNA was a helix: {{c1::Crick}}<br>- proposed hydrogen-bonded base pairs: {{c1::Watson}}"), 'R-detalhe', A_, 'Franklin, Crick e Watson', 26, "lâmina 26",
    extra="Base pairing by hydrogen bonds explains how the two strands hold together and how each can serve as a template for the other.", itens=['L26'], organizador=True, lacuna=RPE_),
 au('rpe-chargaff-conta', "In double-stranded DNA with <b>20% adenine</b>, thymine is also 20%, so guanine and cytosine split the remaining 60% and each is {{c1::30%}}", 'A-aula', A_, 'conta de Chargaff', 27, "Exercícios 1 q3 e q4; resumo P3 p14",
    extra="A = T and G = C, so purines always equal pyrimidines.<br>The rule holds only for double-stranded DNA.", itens=['X3', 'R2', 'X4'], lacuna=RPE_),
 au('rpe-pareamento', "Apart from one bond between ring nitrogens, the hydrogen bonds of a <b>base pair</b> join a {{c1::carbonyl}} group on one base to an {{c1::amino}} group on the other", 'A-aula', A_, 'C=O com NH2 no pareamento', 29, "lâminas 10 e 29; resumo P3 p14-15",
    extra="Adenine carries only an amino group, while guanine has both a carbonyl and an amino group.<br>This complementarity fixes adenine with thymine and guanine with cytosine.", itens=['L10', 'L29'], lacuna=RPE_),
 # B6 RNAs
 au('rpe-ncrna', "Among cellular RNAs only {{c1::mRNA}} codes for protein, so tRNA, rRNA, snRNA, snoRNA and small RNAs such as siRNA are grouped as <b>non-coding RNAs</b>", 'A-aula', A_, 'codificador × não codificadores', 32, "lâmina 32; Exercícios 1 q12; resumo P3 p16",
    extra="siRNA (small interfering RNA) and other small RNAs regulate the translation and stability of mRNAs.<br>snRNA (small nuclear) works in splicing, and snoRNA (small nucleolar) in rRNA and tRNA maturation.", itens=['L32', 'X12'], lacuna=RPE_,
    duplicacao_ok="ganho: divisão codificador × não codificadores da lâmina 32; classes-rna pede a função de cada RNA"),
 ak('rpe-rrna-abundante', 1467927169487, 'A-aula', A_, 'rRNA o mais abundante', 39, "Exercícios 1 q12 (abundância dos RNAs); lâmina 39", itens=['X12', 'L39']),
 au('rpe-mrna-escasso', "Of the three main cellular RNAs, <b>mRNA</b> is the {{c1::least abundant}}, and its length varies with the gene it copies", 'A-aula', A_, 'mRNA pouco abundante e variado', 33, "Exercícios 1 q12; lâmina 33",
    extra="rRNA is the most abundant and tRNA the smallest.<br>Each mRNA is a short-lived copy, made and degraded as the cell needs the protein.", itens=['X12', 'L33'], lacuna=RPE_),
 sh(1794542264775, 'azul', A_, 'pré-mRNA → splicing, cap e poli-A → mRNA', 34, "lâmina 34 (hnRNA, splicing por snRNPs, poli-A) (NEBLI UC01 22)", itens=['L34', 'X9']),
 au('rpe-trna-tamanho', "<b>tRNA</b> molecules are short chains of only {{c1::73 to 94}} nucleotides, and every amino acid has at least one tRNA of its own", 'R-detalhe', A_, 'tRNA de 73-94 nucleotídeos', 35, "lâmina 35",
    extra="Many of its bases are methylated or otherwise modified.<br>Like rRNA, tRNAs are encoded in DNA.", itens=['L35'], lacuna=RPE_),
 ak('rpe-braco-d', 1467927236628, 'A-aula', A_, 'alça D com di-hidrouridina', 36, "lâminas 35 e 36: alças do tRNA", itens=['L36', 'L35'],
    fields_override={'Text': '<div><div>The {{c1::D-arm}} of <b>tRNA</b> contains <u>dihydrouridine</u> residues necessary for tRNA recognition by the correct aminoacyl-tRNA synthetase</div></div>',
                     'Extra': '<b>D</b>-arm allows <b>D</b>etection of the tRNA by aminoacyl-tRNA synthetase<br>The tRNA folds into four short double helices: three end in loops (D, anticodon and TΨC) and the acceptor stem stays open.<br><br><img src="b9eb3177fed9ce0a729ca2905983c837.webp">'}),
 ak('rpe-braco-t', 1467927222859, 'A-aula', A_, 'alça TΨC', 36, "lâminas 36 e 38: alças do tRNA", itens=['L36', 'L38'],
    fields_override={'Text': '<div><div>The {{c1::T-arm}} of <b>tRNA</b> contains the <u><b>TΨC</b> </u><u><b>sequence</b></u> (<b>ribothymidine</b>, <b>pseudouridine</b>, <b>cytidine</b>) necessary for tRNA-ribosome binding</div></div>',
                     'Extra': '<img src="b9eb3177fed9ce0a729ca2905983c837.webp">'}),
 au('rpe-rrna', ORGD("<b>rRNAs</b> of each ribosomal subunit:<br><br>- bacterial 30S: {{c1::16S}}<br>- bacterial 50S: {{c1::23S}} and 5S<br>- eukaryotic 40S: {{c1::18S}}<br>- eukaryotic 60S: {{c1::28S}}, 5.8S and 5S"), 'A-aula', A_, 'rRNA de cada subunidade', 40, "lâmina 40 (tabela dos ribossomos)",
    extra="Each subunit also carries proteins: 21 and 31 in bacteria, 33 and 49 in eukaryotes.<br>Svedberg (S) values do not add up, because sedimentation depends on shape as well as mass.<br><br>" + IMG(40), itens=['L40', 'L39'], organizador=True, lacuna=RPE_,
    duplicacao_ok="ganho: composição de rRNA de cada subunidade (tabela da lâmina 40); os cards da aula 23 cobram a função do 16S e do 23S"),
 # B7 cromatina, núcleo
 au('rpe-cromatina-funcoes', "The four functions of <b>chromatin</b> are to pack DNA into the nucleus, to {{c1::strengthen}} DNA for cell division, to {{c1::protect}} it from damage, and to control gene expression and replication", 'A-aula', A_, 'quatro funções da cromatina', 45, "lâmina 45",
    extra="Chromatin is DNA with histone and non-histone proteins.<br>Packing also hides DNA until a gene is needed.", itens=['L45'], lacuna=RPE_),
 au('rpe-histona-conservada', "The <b>core histones</b>, especially H3 and H4, are among the most highly {{c1::conserved}} proteins known, because nearly all their residues are needed to bind DNA and each other", 'A-aula', A_, 'histonas muito conservadas', 46, "Exercícios 1 q11; lâmina 46; Alberts cap. 4",
    extra="Histones are also small and basic, rich in lysine and arginine.<br>Histone H4 from peas and cows differs at only 2 of its 102 amino acids.", itens=['X11', 'L46'], lacuna=RPE_),
 sh(1791631343217, 'azul', A_, 'octâmero: H2A, H2B, H3, H4 em pares', 47, "lâmina 47; q-0302; Exercícios 1 q11 (NEBLI UC03 52)", itens=['L47', 'Q0302', 'X11']),
 au('rpe-fatores', "<b>Nucleosomes</b> as beads on a string shorten DNA about {{c1::6}}-fold, and coiling them into the 30 nm solenoid brings it to about {{c2::40}}-fold", 'A-aula', A_, 'fatores 6 e 40', 48, "lâmina 48; Exercícios 1 q10",
    extra="Loops on a protein scaffold and further folding bring the total to about 100,000-fold in the condensed chromosome.<br><br>" + IMG(49), itens=['L48', 'X10'], lacuna=RPE_),
 sh(1791631345867, 'azul', A_, 'heterocromatina escura na ME', 46, "q-0293 (micrografia: heterocromatina, eucromatina, nucléolo); q-0302 C/D (NEBLI UC01 BC 38)", itens=['Q0302', 'L45']),
 sh(1791631345990, 'azul', A_, 'eucromatina clara na ME', 46, "q-0293 (micrografia) (NEBLI UC01 BC 38)", itens=['Q0302', 'L45']),
 sh(1791627547178, 'azul', A_, 'heterocromatina inativa e inacessível', 46, "q-0293; q-0302 C/D; resumo P2 p48 (NEBLI UC01 BC 14)", itens=['Q0302', 'L45']),
 sh(1794533836532, 'azul', A_, 'nucléolo: síntese de rRNA', 46, "q-0293 (nucléolo na micrografia); rRNA codificado no DNA (NEBLI UC01 BC 38)", itens=['L39']),
 sh(1794533837032, 'azul', A_, 'nucléolo maior em célula ativa', 46, "q-0293; rRNA e ribossomos (NEBLI UC01 BC 38)", itens=['L39']),
 # B8 funções dos nucleotídeos
 au('rpe-ciclicos', "<b>Cyclic nucleotides</b>, whose single phosphate bridges the 3' and 5' carbons of the ribose, act as intracellular {{c1::signals::role}} that regulate metabolism", 'A-aula', A_, 'nucleotídeos cíclicos sinalizam', 53, "lâmina 53",
    extra="Examples are cAMP and cGMP (cyclic AMP and GMP).<br>Nucleoside triphosphates, by contrast, are the energy carriers, with ATP central.", itens=['L53'], lacuna=RPE_),
 # B9 sulcos, desnaturação
 au('rpe-proteinas-dna', "<b>DNA-binding proteins</b> that recognize a particular base sequence mostly control {{c1::transcription}}, while those that bind any sequence, such as histones, mainly stabilize DNA", 'A-aula', A_, 'proteínas inespecíficas × sequência-específicas', 54, "resumo P3 p16-17; lâmina 54",
    extra="Both contact the bases through hydrogen bonds in the grooves, without opening the helix.", itens=['R4', 'L54'], lacuna=RPE_,
    duplicacao_ok="ganho: proteínas sequência-específicas × inespecíficas (resumo P3 p16-17); dogma pede o nome da etapa do fluxo"),
 au('rpe-ph', "In <b>acid</b>, the rings of adenine, guanine and cytosine become {{c1::protonated}}, putting charges inside the double helix so the bases can no longer pair", 'A-aula', A_, 'desnaturação por pH', 55, "resumo P3 p15; Exercícios 1 q5",
    extra="In base, guanine and thymine lose protons instead, with the same effect.<br>Like heat, pH breaks only hydrogen bonds, never the covalent backbone.", itens=['X5'], lacuna=RPE_),
 au('rpe-at-abre', "When <b>DNA is heated</b>, the segments that open first are those rich in {{c1::A-T}} pairs", 'A-aula', A_, 'regiões A-T abrem primeiro', 56, "Exercícios 1 q6; lâminas 30 e 56",
    extra="Each A-T pair has two hydrogen bonds and stacks more weakly than G-C.<br>So the segment that denatures last is the one richest in G-C.<br><br>" + IMG(56), itens=['X6', 'L30', 'L56'], lacuna=RPE_),
 au('rpe-uv-gc', "When different DNAs are heated, at any one temperature the DNA richer in <b>guanine and cytosine</b> shows the {{c1::lower}} absorbance at 260 nm", 'A-aula', A_, 'mais G+C, menor absorção', 57, "lâmina 57",
    extra="More of it is still double-stranded, and stacked bases absorb less UV.<br>Its melting curve sits at higher temperatures.<br><br>" + IMG(57), itens=['L57', 'X6'], lacuna=RPE_),
 # B10 DNA × RNA
 au('rpe-hidrolise', "In <b>alkali</b>, the 2'-OH of RNA attacks the neighboring phosphate, closing a {{c1::2',3'-cyclic}} phosphate that breaks the chain", 'A-aula', A_, "mecanismo da hidrólise pelo 2'-OH", 59, "lâmina 59; q-0402; apostila Etapas 1-3 p13-14",
    extra="DNA has no 2'-OH, so alkali only separates its strands.<br>That is why DNA stores information and RNA is the disposable copy.", itens=['L59', 'X14', 'Q0402'], lacuna=RPE_),
]
REESCRITA_MOTIVOS.update({k: {"Extra": "revisão pós-entrega: linha da aula acrescentada ao Extra sem apagar o original; figura tirada do recuo (blockquote) para ocupar a largura; crédito fora do card (MEMORY §5)", "Text": "negrito tirado de dentro da lacuna (MODELOS-AUTORAL C1); texto igual"} for k in ('rpe-braco-d', 'rpe-braco-t')})
REESCRITA_MOTIVOS.update({k: {"Extra": _MOT} for k in ('rpe-5p', 'rpe-3oh')})
REESCRITA_MOTIVOS.update({f"sh-{n}": {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"} for n in (1794542260875, 1794542261125, 1794542264775, 1791631343217, 1791631345867, 1791631345990, 1791627547178, 1794533836532, 1794533837032)})

finalizar(CARDS, HERE, BUSCA)

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "estrutura química dos ácidos nucleicos explicando sua função", "centrais": [["fluxo da informação", "dogma"], ["bases e pentoses", "bases", "desoxirribose"], ["nucleosídeo e nucleotídeo", "nucleosideo", "nucleotideo"], ["polinucleotídeo", "fosfodiester"], ["dupla hélice", "antiparalela", "pontes-h", "dentro-fora"], ["tipos de RNA", "classes-rna"], ["nucleossomo", "octamero"], ["leitura pelo sulco", "sulco-maior"], ["desnaturação e Tm", "desnatura", "gc-tm"], ["DNA × RNA", "rna-2oh", "dna-x-rna"]], "exemplos": ["tRNA de alanina"], "outras_aulas": ["22 Transcrição (q-0304)", "Biologia Celular · Núcleo interfásico (q-0293)"]}
FORMATACAO_FINAL_14 = {"rpe-fosfato-c5": ["In a <b>nucleotide</b>, the phosphate is joined by an ester bond to carbon {{c1::5'}} of the sugar", "The base sits on carbon 1' and the chain continues through the 3'-OH.<br>One, two or three phosphates there give nucleoside mono-, di- and triphosphates (NMP, NDP and NTP)."], "rpe-dtmp": ["<b>Thymine</b> occurs only in DNA, so its nucleotide exists only as {{c1::dTMP}}, while uracil, found only in RNA, forms UMP", "dTMP is deoxythymidine monophosphate and UMP is uridine monophosphate.<br>The lowercase d marks deoxyribose, as in dAMP, dGMP and dCMP.<br>They are also named as acids: adenylic, guanylic, cytidylic, thymidylic and uridylic acid."], "rpe-autores": ["<div data-nebli-organizacao=\"true\"><b>Double helix of DNA</b>, who contributed what:<br><br>- X-ray diffraction data: {{c1::Rosalind Franklin}}<br>- model of the helix with hydrogen-bonded base pairs: {{c1::Watson}} and {{c1::Crick}}</div>", "Base pairing by hydrogen bonds explains how the two strands hold together and how each can serve as a template for the other."], "rpe-ncrna": ["Among cellular RNAs only {{c1::mRNA}} codes for protein, and all the others are grouped as <b>non-coding RNAs</b>", "They include tRNA, rRNA and small RNAs.<br>snRNA (small nuclear) works in splicing and snoRNA (small nucleolar) in rRNA and tRNA maturation.<br>siRNA (small interfering) and other small RNAs regulate mRNA translation and stability."], "rpe-rrna": ["<div data-nebli-organizacao=\"true\"><b>rRNAs</b> of each ribosomal subunit:<br><br>- bacterial 30S: {{c1::16S}}<br>- bacterial 50S: {{c1::23S}} and 5S<br>- eukaryotic 40S: {{c1::18S}}<br>- eukaryotic 60S: {{c1::28S}}, 5.8S and 5S</div>", "Each subunit also carries proteins: 21 and 31 in bacteria, 33 and 49 in eukaryotes.<br>Svedberg (S) values do not add up, because sedimentation depends on shape as well as mass.<br><br>"], "rpe-histona-conservada": ["The <b>core histones</b>, especially H3 and H4, are among the most highly {{c1::conserved}} proteins known", "Nearly all their residues are needed to bind DNA and each other.<br>Histone H4 from peas and cows differs at only 2 of its 102 amino acids.<br>Histones are also small and basic, rich in lysine and arginine."], "rpe-ciclicos": ["<b>Cyclic nucleotides</b>, whose single phosphate bridges the 3' and 5' carbons of the ribose, act as intracellular {{c1::second messengers}} that regulate metabolism", "Examples are cAMP and cGMP (cyclic AMP and GMP).<br>Nucleoside triphosphates, by contrast, are the energy carriers, with ATP central."], "rpe-ph": ["In <b>acid</b>, the rings of adenine, guanine and {{c1::cytosine}} gain protons, putting charges inside the double helix so the bases can no longer pair", "In base, guanine and thymine lose protons instead, with the same effect.<br>Like heat, pH breaks only hydrogen bonds, never the covalent backbone."]}
for _c in CARDS:  # formatação final independente (14/11) prevalece
    if _c["key"] in FORMATACAO_FINAL_14:
        _c["text"], _c["extra"] = FORMATACAO_FINAL_14[_c["key"]]

CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# ── Conferência de fim de UC01 (bq16/conferencia-uc01-nebli34.json, 14/11/2026): contradição e clínica (F-20261113-CLAUDE-04/09)
UC1F_RETIRAR = {
 "sh-1791557941506": "clínica: verso diz que os antibacterianos poupam os fungos (fármaco); associada de outra aula, sai só deste deck",
}
# Contradição 10 × 11 nm: a lâmina 49 dá 11 nm; as duas associadas da UC03 (1791631342915, 1791631343090) dizem 10 nm e não são
# editáveis por esta corrida, então o verso de niveis concilia os dois números.
UC1F_TEXTO = {
 "niveis": ['<div data-nebli-organizacao="true"><b>DNA packing</b> levels, from thinnest to thickest:<br><br>- double helix: 2 nm<br>- nucleosomes as beads on a string: {{c1::11}} nm<br>- fiber compacted with histone H1: {{c1::30}} nm<br>- loops on a protein scaffold, then the {{c1::condensed chromosome}}</div>',
            'The negative charge of DNA is neutralized by the positive histones, so it takes less space.<br>The beads-on-a-string fiber is often called the 10-nm fiber, but its measured width is about 11 nm.<br><br><img src="bm20-s49.png" style="width:100%;max-width:700px;height:auto">'],
}
for _c in CARDS:
    if _c["key"] in UC1F_TEXTO:
        _c["text"], _c["extra"] = UC1F_TEXTO[_c["key"]]
        _f = next(iter(_c["flags"].values()))
        _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _c["text"]))}
CARDS[:] = [c for c in CARDS if c["key"] not in UC1F_RETIRAR]
for _v in ESCOPO.values():
    for _g in (_v if isinstance(_v, list) else []):
        if isinstance(_g, list): _g[:] = [x for x in _g if x not in UC1F_RETIRAR]
