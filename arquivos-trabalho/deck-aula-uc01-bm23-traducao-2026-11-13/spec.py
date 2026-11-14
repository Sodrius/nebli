# Especificação — <AULA> (<UC> <Pn>, <componente>; <N> lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20
_MOT = ("Extra: créditos de imagem/fonte tirados do fim (MEMORY §5); figura com largura fixa < 500 px passa a responsiva (F-20261103-CODEX-03); "
        "quando há extra_add, uma linha da aula acrescentada sem apagar o original")
_SH = {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc01-bm23-20261113a"
SHORT = "bm23"
LESSON = "2026-uc01-biologia-molecular-23-traducao"
DECK = "NEBLI::UC01::P3::Biologia Molecular::23 Tradução e código genético"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 13/11/2026"
MEDIA = {f"bm23-s{n}.png": f"img/bm23-s{n}.png" for n in (3, 5, 11, 20, 22, 26, 29, 31, 37)}
IMG = lambda n: f'<img src="bm23-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (13/11/2026): seções de recurso do AnKing (busca/secoes: B&B Translation, Bootcamp DNA translation); palavra-chave em AnKing e Referências Externas (busca/anking.txt); "
         "significado e palavra no NEBLI vivo. ")
EXCLUIDOS = [
 (1468090061426, "GTP na translocação: figura do Extra mostra o término; eftu-efg já diz que EF-G gasta GTP"),
 (1467927310137, "acurácia: excesso de negrito no original; chapeville cobre a fidelidade"),
 (1467771738865, "fMet: lacuna de 5 palavras; autoral fmet"),
 (1467771708980, "61 códons: lacuna de 4 palavras; organizador codons"),
 (1467771753315, "códons de parada: três códons numa lacuna; organizador codons"),
 (1467771704662, "64 combinações: o autoral por-que-trinca cobra o porquê das trincas com o 64"),
 (1467771713745, "20 aminoácidos: dado visível no card por-que-trinca"),
 (1467927284412, "tRNA mal carregado: coberto pelo autoral chapeville (q-0307)"),
 (1468090032393, "30S liga Shine-Dalgarno: coberto por 1467833432548 e sd-rrna"),
 (1468090145602, "release factor: autorais rf e rf-hidrolase dão os dois RFs e a hidrólise"),
 (1403560526372, "cloranfenicol: antibiótico, clínica de outra aula (UC03 32)"),
]
FORA_DO_RECORTE = []
A_ = "A-bm23"
LAC_ = ("busquei em AnKing e AnKing-MCAT (palavra: codon, degenerate, wobble, stop codon, AUG, aminoacyl-tRNA synthetase, anticodon, Shine-Dalgarno, formylmethionine, EF-Tu, EF-G, peptidyl transferase, release factor, A site, polysome, "
        "signal recognition particle, signal sequence, post-translational, phosphorylation, glycosylation, proinsulin, frameshift, missense), nas seções B&B/Bootcamp de tradução e no NEBLI vivo por palavra; nenhum card cobra esta relação do item")

CARDS = [
 # B1 código
 au('por-que-trinca', 'With 4 bases, pairs give only 16 combinations, so to encode 20 amino acids the <b>genetic code</b> must use {{c1::triplets}}', 'V-pilar', A_, 'por que trincas', 1, "lâminas 1 e 2",
    extra='Triplets give 4³ = 64 codons, more than enough.<br>The base sequence of the mRNA is colinear with the amino acid sequence of the protein.', itens=['L1', 'L2', 'T1'], lacuna=LAC_),
 au('propriedades', '<div data-nebli-organizacao="true"><b>Genetic code</b> properties:<br><br>- each base belongs to only one codon: {{c1::non-overlapping}}<br>- no gaps between codons: {{c1::commaless}}<br>- several codons for most amino acids: {{c1::degenerate}}</div>', 'V-pilar', A_, 'propriedades do código', 3, "lâmina 3",
    extra='Commaless means the code is continuous, read without punctuation.<br><br>' + IMG(3), itens=['L3'], organizador=True, lacuna=LAC_),
 au('codons', '<div data-nebli-organizacao="true"><b>The 64 codons</b>:<br><br>- stop translation: {{c1::UAA}}, {{c1::UAG}} and {{c1::UGA}}<br>- specify amino acids: {{c1::61}}</div>', 'V-pilar', A_, '61 de aminoácido, 3 de parada', 4, "lâminas 4 e 6", extra='Stop codons are also called nonsense codons; no tRNA reads them.', itens=['L4', 'L6'], organizador=True, lacuna=LAC_),
 au('unico', 'Each of the 61 sense codons specifies {{c1::only one}} amino acid, so the <b>genetic code</b> is degenerate but never ambiguous', 'A-aula', A_, 'cada códon um só aminoácido', 4, "lâmina 4; Exercícios 1 q16",
    extra='Degenerate means one amino acid can have several codons; the reverse never happens.', itens=['L4', 'E1-16'], lacuna=LAC_),
 ak('aug', 1467771721122, 'V-pilar', A_, 'AUG inicia', 5, "lâminas 5 e 6", itens=['L5', 'L6']),
 ak('wobble', 1467927301604, 'A-aula', A_, 'oscilação na 3ª base', 5, "lâmina 5 (degeneração na terceira base); Exercícios 1 q16", itens=['L5', 'E1-16'], extra_add=IMG(5)),
 au('ler-mrna', 'Read in triplets from its 5\' end, the <b>RNA</b> 5\'-UUUGUUUUUGUU-3\' encodes the peptide {{c1::Phe-Val-Phe-Val}}', 'A-aula', A_, 'ler um peptídeo', 6, "Exercícios 1 q14c e q15",
    extra='UUU is Phe and GUU is Val.<br>The 5\' end of the mRNA gives the N-terminal amino acid.<br>Shifting the reading frame by one base would change every amino acid after it.<br><br>' + IMG(5), itens=['E1-15', 'E1-14c', 'BL3'], lacuna=LAC_),
 sh(1791730468435, 'azul', A_, 'mutação missense', 6, "Exercícios 1 q16–q17 (NEBLI UC03 34)", itens=['E1-16', 'E1-17']),
 sh(1791730468311, 'azul', A_, 'mutação nonsense', 6, "Exercícios 1 q17 (NEBLI UC03 34)", itens=['E1-17']),
 sh(1791730468183, 'azul', A_, 'mutação silenciosa', 6, "Exercícios 1 q16 (NEBLI UC03 34)", itens=['E1-16']),
 # B2
 sh(1794532899114, 'verde', A_, 'anticódon pareia com o códon', 7, "lâmina 7 (NEBLI UC01 20)", itens=['L7']),
 ak('sintetase', 1467927248193, 'V-pilar', A_, 'aminoacil-tRNA sintetase', 8, "lâminas 8 e 9", itens=['L8', 'L9', 'BL1']),
 ak('sintetase-atp', 1467927251462, 'A-aula', A_, 'sintetase usa ATP', 8, "lâmina 8", itens=['L8']),
 au('chapeville', 'If the Cys on a charged tRNA<sup>Cys</sup> is chemically changed to Ala, the <b>ribosome</b> inserts {{c1::alanine}} wherever the mRNA codes for Cys', 'V-pilar', A_, 'fidelidade vem da sintetase', 8, "q-0111, q-0307; Alberts cap. 6",
    extra='The ribosome checks only codon against anticodon, never the amino acid.<br>So accuracy depends on each aminoacyl-tRNA synthetase picking the right amino acid.', itens=['Q0111', 'Q0307', 'R1', 'R2', 'BL1'], lacuna=LAC_),
 au('polissomo', 'Several <b>ribosomes</b> translating the same mRNA at once form a {{c1::polysome}}', 'A-aula', A_, 'polirribossomo', 10, "lâminas 9 e 10",
    extra='Each ribosome reads the mRNA 5\'→3\' and builds its protein from the N- to the C-terminus.', itens=['L10', 'L9'], lacuna=LAC_),
 au('sitios', '<div data-nebli-organizacao="true"><b>Ribosome sites</b>:<br><br>- receives each new aminoacyl-tRNA: {{c1::aminoacyl (A)}} site<br>- holds the tRNA carrying the growing chain: {{c1::peptidyl (P)}} site<br>- lets the empty tRNA leave: {{c1::exit (E)}} site</div>', 'V-pilar', A_, 'sítios A, P, E', 11, "lâminas 11 e 18; q-0307",
    extra=IMG(11), itens=['L11', 'L18'], organizador=True, lacuna=LAC_),
 # B3
 ak('shine', 1467833432548, 'A-aula', A_, 'Shine-Dalgarno', 14, "lâmina 14; q-0307 b", itens=['L14', 'Q0307']),
 au('sd-rrna', 'The <b>Shine-Dalgarno sequence</b>, 6 to 8 bases before the start AUG of a bacterial mRNA, pairs with the {{c1::16S rRNA}} of the small subunit', 'A-aula', A_, 'SD pareia com o rRNA 16S', 14, "lâmina 14; q-0307 b",
    extra='Its consensus is AGGAGG; this pairing places the AUG in the P site.', itens=['L14', 'Q0307'], lacuna=LAC_),
 ak('cap-40s', 1468090024288, 'A-aula', A_, 'eucariotos: 40S no cap', 14, "q-0307 b", itens=['Q0307']),
 au('fmet', 'In <b>bacteria</b>, the first amino acid of every new protein is {{c1::N-formylmethionine}}, carried by a special initiator tRNA', 'A-aula', A_, 'fMet em procariotos', 16, "lâmina 16", extra='Only the initiator tRNA carries it; internal AUG codons bring ordinary methionine.<br>Eukaryotes start with plain methionine.', itens=['L16'], lacuna=LAC_),
 au('if2', 'In <b>bacteria</b>, {{c1::IF-2}} brings the initiator fMet-tRNA to the 30S subunit, while IF-1 and IF-3 bind the ribosome', 'A-aula', A_, 'fatores de iniciação', 15, "lâminas 12, 13 e 15",
    extra='IF = initiation factor.<br>The mRNA and initiator tRNA join the small subunit first; the large subunit comes last.', itens=['L15', 'L13', 'L12', 'AP1'], lacuna=LAC_),
 au('formil', 'The formyl group of the <b>bacterial initiator methionine</b> is added, already on the tRNA, by {{c1::formyl transferase}}', 'R-detalhe', A_, 'formil transferase', 17, "lâmina 17",
    extra='Only the first methionine of each bacterial protein is formylated.', itens=['L17'], lacuna=LAC_),
 # B4
 au('eftu-efg', '<div data-nebli-organizacao="true"><b>Bacterial elongation factors</b>:<br><br>- delivers each aminoacyl-tRNA to the A site, spending GTP: {{c1::EF-Tu}}<br>- moves the ribosome one codon toward the 3\' end, spending GTP: {{c1::EF-G}}</div>', 'V-pilar', A_, 'EF-Tu × EF-G', 19, "lâminas 19–21; q-0307 c",
    extra='EF-Ts recycles EF-Tu; in eukaryotes the factors are eEF1 and eEF2.<br><br>' + IMG(20), itens=['L19', 'L20', 'L21', 'L18'], organizador=True, contraste_complementar=True, lacuna=LAC_),
 ak('peptidil-transferase', 1467927337792, 'V-pilar', A_, 'peptidil transferase ribozima', 22, "lâminas 20 e 22; Alberts", itens=['L22', 'BL2']),
 au('descarregado', 'Forming a <b>peptide bond</b> moves the growing chain from the P-site tRNA to the amino acid on the A-site tRNA, leaving the P-site tRNA {{c1::uncharged}}', 'A-aula', A_, 'transferência do peptídeo', 22, "lâminas 21 e 22; q-0307 c",
    extra='The carboxyl of the chain joins the amino group of the new amino acid.<br>EF-G then shifts the empty tRNA to the E site and the peptidyl-tRNA to the P site.<br><br>' + IMG(22), itens=['L21', 'L22', 'Q0307'], lacuna=LAC_),
 # B5
 au('rf', '<div data-nebli-organizacao="true"><b>Bacterial release factors</b>:<br><br>- read UAA and UAG: {{c1::RF1}}<br>- read UAA and UGA: {{c1::RF2}}</div>', 'A-aula', A_, 'RF1 × RF2', 23, "lâmina 23",
    extra='RF = release factor; it enters the A site at a stop codon.', itens=['L23'], organizador=True, contraste_complementar=True, lacuna=LAC_),
 au('rf-hidrolase', 'A release factor in the A site turns <b>peptidyl transferase</b> into a {{c1::hydrolase}} that frees the finished chain from its tRNA', 'V-pilar', A_, 'término por hidrólise', 23, "lâmina 23",
    extra='No tRNA reads stop codons, so water takes the place of an amino acid.', itens=['L23', 'L12'], lacuna=LAC_),
 # B6
 au('mod-quando', '<b>Phosphates and methyl groups</b> are added to a protein {{c1::after}} its synthesis, while organic or metal cofactors are built in during synthesis', 'A-aula', A_, 'quando ocorrem as modificações', 34, "lâminas 24, 25, 26, 29 e 34",
    extra='Such post-translational modifications make many proteins functional.<br><br>' + IMG(26) + '<br>' + IMG(29), itens=['L34', 'L24', 'L25', 'L26', 'L29'], lacuna=LAC_),
 au('fosforilacao', 'Protein {{c1::phosphorylation}} on <b>serine, threonine or tyrosine</b> switches many metabolic enzymes on or off', 'A-aula', A_, 'fosforilação', 27, "lâmina 27",
    extra='A kinase adds the phosphate and a phosphatase removes it.', itens=['L27', 'L25'], lacuna=LAC_),
 au('alvos', '<div data-nebli-organizacao="true"><b>Post-translational modifications</b> and their main target residue:<br><br>- methylation: {{c1::arginine}}<br>- nitration: {{c1::tyrosine}}<br>- glutathionylation, on its free SH: {{c1::cysteine}}</div>', 'A-aula', A_, 'resíduo-alvo de cada modificação', 28, "lâminas 28, 31, 32 e 33",
    extra='Glutathione is the tripeptide Glu-Cys-Gly.<br><br>' + IMG(31), itens=['L28', 'L31', 'L32', 'L33'], organizador=True, lacuna=LAC_),
 sh(1794524869116, 'azul', A_, 'N-glicosilação no RER', 26, "lâmina 26 (NEBLI UC01 BC03/18)", itens=['L26']),
 sh(1794535365403, 'azul', A_, 'processamento da insulina', 30, "lâmina 30 (NEBLI UC01 BC18)", itens=['L30']),
 sh(1792240366169, 'azul', A_, 'peptídeo C clivado', 30, "lâmina 30 (NEBLI UC03 BQ10)", itens=['L30']),
 # B7
 sh(1794534365534, 'verde', A_, 'ribossomo vai ao RE pela sequência-sinal', 35, "lâmina 35 (NEBLI UC01 BC16)", itens=['L35']),
 sh(1794534365884, 'verde', A_, 'SRP e importação ao RE', 36, "lâminas 36 e 37 (NEBLI UC01 BC16)", itens=['L36', 'L37']),
 au('sinal-tamanho', 'An <b>ER signal sequence</b> has 16 to 26 amino acids, {{c1::7 to 13}} of them hydrophobic', 'R-detalhe', A_, 'tamanho do peptídeo sinal', 36, "lâmina 36",
    extra='The protein is first made as a pre-protein; a signal peptidase in the ER removes the signal.<br><br>' + IMG(37), itens=['L36', 'L37'], lacuna=LAC_),
]
REESCRITA_MOTIVOS = {**{c["key"]: dict(_SH) for c in CARDS if c["kind"] == "compartilhado"}, **{c["key"]: {"Extra": _MOT} for c in CARDS if c["kind"] == "text"}, **{k: {"Extra": _MOT, "Text": "negrito/sublinhado tirado de dentro da lacuna (MODELOS-AUTORAL C1); texto igual"} for k in ("sintetase", "peptidil-transferase")}}

CARDS += [
 au('colinear', 'The base sequence of the <b>mRNA</b> is {{c1::colinear}} with the amino acid sequence of the protein', 'A-aula', A_, 'colinear', 2, 'lâmina 2', extra='Each triplet in order specifies one amino acid, so a change in the mRNA changes the protein at the same place.', itens=['L2'], lacuna=LAC_),
 au('codon-unico', '<b>Met and Trp</b> are the only amino acids with a single codon; for Trp it is {{c1::UGG}}', 'R-detalhe', A_, 'codon-unico', 5, 'lâmina 5', extra='Met = methionine and Trp = tryptophan; Met is coded only by AUG, the start codon.<br>Leu, Ser and Arg have six codons each; most others have two to four, differing mainly in the third base.' + '<br><br>' + IMG(5), itens=['L5'], lacuna=LAC_),
 au('sentido-leitura', "A <b>ribosome</b> reads the mRNA {{c1::5' to 3'}} and builds the protein from its N-terminus to the C-terminus", 'A-aula', A_, 'sentido-leitura', 10, 'lâmina 10', extra="The 5' end of the mRNA codes the N-terminal amino acid, so the first codon read becomes the first residue.", itens=['L10'], lacuna=LAC_),
 au('fases-traducao', '<div data-nebli-organizacao="true"><b>Translation</b> in three phases:<br><br>- initiation: mRNA and initiator tRNA bind the {{c1::small}} subunit before the other<br>- elongation: aminoacyl-tRNAs enter one by one and peptide bonds form<br>- termination: a stop codon recruits a {{c1::release factor}}</div>', 'V-pilar', A_, 'fases-traducao', 12, 'lâmina 12', extra='The ribosome moves along the mRNA from start codon to stop codon, one codon per cycle.', itens=['L12', 'L13'], organizador=True, lacuna=LAC_),
 au('rrna-23s', 'The <b>bacterial ribosome</b> has a small 30S and a large 50S subunit, and the {{c1::23S}} rRNA of the large one forms the peptide bond', 'A-aula', A_, 'rrna-23s', 20, 'lâmina 20', extra='So peptidyl transferase is a ribozyme.<br>The small subunit pairs the Shine-Dalgarno sequence through its 16S rRNA.' + '<br><br>' + IMG(20), itens=['L20', 'L11'], lacuna=LAC_),
 au('ef-euk', '<div data-nebli-organizacao="true"><b>Elongation factors</b>, bacteria → eukaryotes:<br><br>- EF-Tu: {{c1::eEF1α}}<br>- EF-Ts: {{c1::eEF1βγ}}<br>- EF-G: {{c1::eEF2}}</div>', 'R-detalhe', A_, 'ef-euk', 21, 'lâmina 21', extra='EF-Tu delivers the aminoacyl-tRNA, EF-Ts recycles EF-Tu and EF-G translocates the ribosome.', itens=['L21'], organizador=True, lacuna=LAC_),
 au('glu-val', 'In the <b>β-globin</b> exercise, the template triplet 5\'-TTC-3\' mutated to 5\'-TAC-3\' turns codon 6 from GAA into GUA, replacing glutamate with {{c1::valine}}', 'A-aula', A_, 'mutação de ponto na globina', 6, 'Exercícios 1 q17', extra='The mRNA codon is complementary and antiparallel to the template triplet.<br>A charged residue becomes a hydrophobic one, which changes how the protein behaves.', itens=['E1-17'], lacuna=LAC_),
]
CORRECOES = {"unico": ["A <b>codon</b> never specifies two amino acids, but one amino acid can be read by up to {{c1::six}} codons", "So the code is degenerate but not ambiguous.<br>Leu, Ser and Arg are the amino acids with six codons."], "ler-mrna": ["The <b>mRNA</b> 5'-UUUGUUUUUGUU-3' is read from its 5' end as UUU GUU UUU GUU, so each repeat encodes {{c1::Phe-Val}}", "The full peptide is Phe-Val-Phe-Val, with Phe at the N-terminus: the 5' end gives the first residue.<br>Shifting the reading frame by one base would change every amino acid after it.<br><br><img src=\"bm23-s5.png\" style=\"width:100%;max-width:700px;height:auto\">"], "chapeville": ["An Ala-tRNA<sup>Cys</sup> still pairs with Cys codons, and the <b>ribosome</b> inserts alanine there, because it checks only {{c1::codon-anticodon}} pairing", "So translation accuracy depends on each aminoacyl-tRNA synthetase charging the right amino acid.<br>A wrong amino acid on the tRNA becomes a wrong residue in the protein."], "sitios": ["<div data-nebli-organizacao=\"true\"><b>Ribosome sites</b>:<br><br>- where each new charged tRNA arrives: {{c1::aminoacyl (A)}} site<br>- where the tRNA bound to the growing peptide sits: {{c1::peptidyl (P)}} site<br>- where the uncharged tRNA leaves: {{c1::exit (E)}} site</div>", "<img src=\"bm23-s11.png\" style=\"width:100%;max-width:700px;height:auto\">"], "if2": ["<div data-nebli-organizacao=\"true\"><b>Bacterial initiation factors</b>:<br><br>- binds the initiator fMet-tRNA: {{c1::IF-2}}<br>- bind the ribosome: {{c1::IF-1}} and {{c1::IF-3}}</div>", "They help fMet-tRNA reach the 30S subunit.<br>mRNA and initiator tRNA join the small subunit first; the large subunit joins last."], "formil": ["Methionine on the <b>bacterial initiator tRNA</b> is modified, while still attached to the tRNA, by the enzyme {{c1::formyl transferase}}", "It adds a formyl group, giving fMet-tRNA.<br>Only the first methionine of each bacterial protein is formylated."], "descarregado": ["After <b>peptide bond formation</b> the P-site tRNA is empty; the ribosome then moves one codon along the mRNA, a step called {{c1::translocation}}", "EF-G with GTP drives it: the empty tRNA goes to the E site and the peptidyl-tRNA from A to P.<br>The chain's carboxyl joined the amino group of the new amino acid.<br><br><img src=\"bm23-s22.png\" style=\"width:100%;max-width:700px;height:auto\">"], "fosforilacao": ["<b>Protein phosphorylation</b> mostly targets serine, threonine and tyrosine, the residues whose side chains carry a {{c1::hydroxyl}} group", "The phosphate attaches to that OH.<br>A kinase adds it and a phosphatase removes it, switching many metabolic enzymes on or off."], "alvos": ["<div data-nebli-organizacao=\"true\"><b>Post-translational modifications</b> and their main target residue:<br><br>- methylation: {{c1::arginine}}<br>- nitration: {{c1::tyrosine}}<br>- glutathionylation: {{c1::cysteine}}</div>", "Glutathione (GSH) is the tripeptide Glu-Cys-Gly and attaches to the free SH of cysteine.<br><br><img src=\"bm23-s31.png\" style=\"width:100%;max-width:700px;height:auto\">"], "mod-quando": ["<b>Phosphate and methyl groups</b> are added to a protein {{c1::after}} its synthesis, whereas organic or metal <b>cofactors</b> are incorporated {{c1::during}} it", "Such post-translational modifications make many proteins functional.<br>Below: glycosylation and alkylation, two other modifications from the lecture.<br><br><img src=\"bm23-s26.png\" style=\"width:100%;max-width:700px;height:auto\"><br><img src=\"bm23-s29.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:
    if _c["key"] in CORRECOES:
        _c["text"], _c["extra"] = CORRECOES[_c["key"]]
        _c["cores"] = {}

# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05): auditoria de completude independente (auditoria-completude.json, 19 itens)
RPE_ = ("revisão pós-entrega: " + LAC_ + ". Releitura de 13/11 das seções AnKing Bootcamp tRNA Structure e DNA Translation, B&B Translation, "
        "Physeo Translation e First Aid Genetic code features (busca/secoes) e da palavra-chave (busca/anking.txt): nenhum card cobra esta relação com a lacuna aqui")
ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
MEDIA["bm23-s7.png"] = "img/bm23-s7.png"
IMG7 = '<img src="bm23-s7.png" style="width:100%;max-width:500px;height:auto">'
CARDS += [
 # B2 tRNA (lâmina 7)
 sh(1794532898762, 'azul', A_, "aminoácido na ponta 3' do tRNA", 7, "nota NEBLI viva de outra aula: a haste aceptora 3' da lâmina 7, onde se liga o aminoácido", itens=['L7']),
 ak('rpe-braco-t', 1467927222859, 'R-detalhe', A_, 'bases modificadas: ribotimidina e pseudouridina', 7, "lâmina 7 (bases modificadas na figura do tRNA); seção Bootcamp tRNA Structure", itens=['L7'],
    fields_override={'Text': '<div><div>The {{c1::T-arm}} of <b>tRNA</b> contains the <u><b>TΨC</b> </u><u><b>sequence</b></u> (<b>ribothymidine</b>, <b>pseudouridine</b>, <b>cytidine</b>) necessary for tRNA-ribosome binding</div></div>', 'Extra': '<img src="b9eb3177fed9ce0a729ca2905983c837.webp" style="width:100%;max-width:700px;height:auto">'}),
 ak('rpe-braco-d', 1467927236628, 'R-detalhe', A_, 'bases modificadas: di-hidrouridina', 7, "lâmina 7 (di-hidrouridina na figura do tRNA); seção Bootcamp tRNA Structure", itens=['L7'],
    fields_override={'Text': '<div><div>The {{c1::D-arm}} of <b>tRNA</b> contains <u>dihydrouridine</u> residues necessary for tRNA recognition by the correct aminoacyl-tRNA synthetase</div></div>', 'Extra': '<b>D</b>-arm allows <b>D</b>etection of the tRNA by aminoacyl-tRNA synthetase<br><br><img src="b9eb3177fed9ce0a729ca2905983c837.webp" style="width:100%;max-width:700px;height:auto">'}),
 au('rpe-inosina', 'In the <b>anticodon</b>, the modified base at the wobble position that lets one tRNA pair with codons ending in uracil, cytosine or adenine is {{c1::inosine}}', 'R-detalhe', A_, 'inosina no anticódon', 7, "lâmina 7 (inosina no anticódon da figura); Alberts cap. 6",
    extra='Inosine comes from an adenine changed after transcription.<br>So the cell needs fewer tRNAs than the 61 sense codons.<br><br>' + IMG7, itens=['L7', 'L5'], lacuna=RPE_),
 au('rpe-ativacao-amp', 'Charging a tRNA: amino acid + tRNA + ATP → aminoacyl-tRNA + pyrophosphate + {{c1::AMP}}, catalyzed by an <b>aminoacyl-tRNA synthetase</b> specific for each amino acid', 'A-aula', A_, 'equação da ativação', 8, "lâmina 8; q-0111 a; Alberts cap. 6",
    extra='AMP is adenosine monophosphate, so two high-energy bonds of ATP are spent per amino acid.<br>Each of the at least 20 synthetases recognizes both its amino acid and its tRNA.', itens=['L8', 'Q0111', 'BL1'], lacuna=RPE_),
 # B1 código (lâminas 3, 5 e 6; Exercícios 1 q14, q16, q17)
 ak('rpe-frameshift', 1467771998020, 'A-aula', A_, 'frameshift', 3, "Alberts cap. 6 (quadro de leitura fixo); lâmina 3; tag de mutações do First Aid", itens=['BL3', 'L3'],
    fields_override={'Text': '<div>A(n) {{c1::frameshift}}<b> mutation</b> occurs when there is a <u>deletion</u> or <u>insertion</u> of a number of nucleotides <b>not divisible by </b>{{c2::3}}, resulting in misreading of all nucleotides downstream</div>'}),
 au('rpe-isoleucina', '<b>Third-base degeneracy</b>: the only amino acid read by three of the four third bases (AUU, AUC and AUA) is {{c1::isoleucine}}', 'R-detalhe', A_, 'Ile, três de quatro', 5, "lâmina 5 (quadro de degeneração da terceira base)",
    extra='The fourth, AUG, is methionine.<br>Two-codon amino acids end in two purines (A or G) or two pyrimidines (U or C), and 8 four-codon families ignore the third base.<br><br>' + IMG(5), itens=['L5'], lacuna=RPE_),
 au('rpe-serina', 'Besides the UCU, UCC, UCA and UCG block, the codons AGU and AGC, in another column of the <b>codon table</b>, also code for {{c1::serine}}', 'A-aula', A_, 'serina em dois blocos', 6, "lâminas 5 e 6; Exercícios 1 q16",
    extra='That is how this amino acid reaches six codons, like leucine and arginine.<br>AGA and AGG, right next to them, are arginine.', itens=['L6', 'E1-16'], lacuna=RPE_),
 au('rpe-q14', "The DNA strand 5'-AGGTTACCTAGTTGC-3' is the <b>coding strand</b>, so the mRNA is 5'-AGGUUACCUAGUUGC-3' and its triplets AGG UUA CCU AGU UGC give the peptide {{c1::Arg-Leu-Pro-Ser-Cys}}", 'A-aula', A_, 'ler o peptídeo a partir do DNA', 6, "Exercícios 1 q14 (PAE)",
    extra="The mRNA is copied from the template strand, so it has the coding-strand sequence with U in place of T.<br>Arg is the N-terminus because the 5' end is read first.<br><br>" + IMG(5), itens=['E1-14c', 'L2', 'L10'], lacuna=RPE_),
 au('rpe-anticodon-codon', "Pairing is <b>antiparallel</b>, so a tRNA with the <b>anticodon</b> 5'-ACU-3' reads the mRNA codon 5'-{{c1::AGU}}-3', a serine codon", 'A-aula', A_, 'códon a partir do anticódon', 7, "Exercícios 1 q16 d (PAE); lâmina 7",
    extra="Write the complement of the anticodon and reverse it to read 5' to 3'.<br>The first base of the anticodon pairs with the third base of the codon.", itens=['E1-16'], lacuna=RPE_),
 au('rpe-ser-asn', 'Changing the mRNA codon AGU to AAU, a single <b>second-base</b> change, replaces serine with {{c1::asparagine}}', 'A-aula', A_, 'Ser → Asn', 6, "Exercícios 1 q16 b e c (PAE)",
    extra='This is a missense mutation.<br>AGU to AGC would change nothing, a silent mutation, because of third-base degeneracy.', itens=['E1-16'], lacuna=RPE_),
 au('rpe-glu-asp', "In the <b>β-globin</b> exercise, changing the template triplet 5'-TTC-3' to 5'-ATC-3' turns codon GAA into GAU, so glutamate becomes {{c1::aspartate}}", 'A-aula', A_, 'Glu → Asp, troca conservativa', 6, "Exercícios 1 q17 c (PAE)",
    extra="The 5' base of the template pairs with the third base of the codon.<br>Both residues are acidic, so this conservative change probably barely alters the protein.", itens=['E1-17'], lacuna=RPE_),
 au('rpe-glu-val-carga', 'In <b>β-globin</b>, the Glu → Val change swaps a negatively charged side chain for a {{c1::hydrophobic}} one', 'A-aula', A_, 'Glu → Val muda a carga', 6, "Exercícios 1 q17 b (PAE)",
    extra='A hydrophobic residue on the protein surface changes how the protein folds and binds its neighbors.<br>So one base change can alter the behavior of the whole protein.', itens=['E1-17'], lacuna=RPE_),
 # B3 iniciação
 sh(1791576676015, 'azul', A_, 'ribossomo bacteriano 30S + 50S = 70S', 11, "nota NEBLI viva de outra aula: as subunidades bacterianas da lâmina 11", itens=['L11']),
 sh(1791557941506, 'azul', A_, 'ribossomo eucarioto 40S + 60S = 80S', 13, "nota NEBLI viva de outra aula: as subunidades eucarióticas (lâminas 10 e 13; seção B&B Translation)", itens=['L13']),
 au('rpe-gug', 'In <b>bacteria</b>, a start codon other than AUG, most often {{c1::GUG}}, still brings in the initiator fMet-tRNA', 'R-detalhe', A_, 'códon de início alternativo', 14, "lâmina 14 (AUG, raramente GUG ou UUG)",
    extra='UUG is rarer still.<br>The Shine-Dalgarno sequence just upstream marks the true start, whatever the codon.', itens=['L14'], lacuna=RPE_),
 au('rpe-inicio-pro-euc', ORGD('<b>Finding the start AUG</b>:<br><br>- <b>bacteria</b>: 16S rRNA pairs with a sequence just upstream: {{c1::Shine-Dalgarno}}<br>- <b>eukaryotes</b>: 40S binds the cap, then moves to the first AUG: {{c1::scanning}}'), 'V-pilar', A_, 'Shine-Dalgarno × cap e varredura', 14, "q-0111 b e q-0307 b (caderno P3); lâmina 14",
    extra='The 40S moves 5\' to 3\' and stops at an AUG within a Kozak sequence.<br>Bacteria use fMet-tRNA and the 30S subunit, eukaryotes Met-tRNA and the 40S, and in both the large subunit joins last.', itens=['Q0111', 'Q0307', 'R1', 'R2', 'L14'], organizador=True, contraste_complementar=True, lacuna=RPE_),
 # B4 alongamento
 ak('rpe-p-inicio', 1468090041618, 'A-aula', A_, 'iniciador no sítio P', 18, "lâminas 16 a 18 (o fMet-tRNA começa no P, os seguintes entram no A); seções B&B e Physeo Translation", itens=['L18', 'L16']),
 ak('rpe-a-alongamento', 1468090071594, 'A-aula', A_, 'aminoacil-tRNA entra no A', 18, "lâmina 18 (todos os aminoacil-tRNAs seguintes entram no sítio A); seções Bootcamp e B&B Translation", itens=['L18', 'L19']),
 au('rpe-ligacao-peptidica', 'In <b>peptide bond formation</b>, the growing chain leaves the P-site tRNA and is joined to the {{c1::amino group}} of the amino acid on the A-site tRNA', 'V-prova', A_, 'ligação peptídica: P para o amino do A', 21, "lâminas 19 e 21; q-0111 c e q-0307 c",
    extra='The carboxyl end of the chain makes the bond, so the protein grows toward its C-terminus.<br>The P-site tRNA is left empty and the chain now sits in the A site.', itens=['L19', 'L21', 'Q0111', 'Q0307'], lacuna=RPE_),
 au('rpe-translocacao-3nt', "Each <b>translocation</b> moves the ribosome {{c1::three}} nucleotides toward the 3' end of the mRNA, leaving the A site empty for the next aminoacyl-tRNA", 'A-aula', A_, 'translocação anda um códon', 19, "lâminas 18 e 19; q-0111 c e q-0307 c. AnKing 1468090100922 diz o mesmo com a lacuna em 'translocation', resposta que o card descarregado já cobra",
    extra='The peptidyl-tRNA moves from A to P and the empty tRNA from P to E.<br>The cycle repeats once per codon until a stop codon reaches the A site.', itens=['L19', 'L18', 'Q0111', 'Q0307'], lacuna=RPE_),
 # B5 término
 au('rpe-termino-sitio-a', "<b>Termination</b> starts when a stop codon reaches the ribosome's {{c1::A site}}, which no tRNA can fill", 'A-aula', A_, 'parada no sítio A', 23, "lâmina 23",
    extra='UAA, UAG and UGA have no matching tRNA.<br>A release factor binds there instead and makes peptidyl transferase use water.', itens=['L23'], lacuna=RPE_),
 # B6 e B7
 au('rpe-dissulfeto', 'Once the C-peptide is cut out of <b>proinsulin</b>, the two insulin chains stay joined by {{c1::disulfide bonds}}', 'A-aula', A_, 'cadeias A e B por pontes dissulfeto', 30, "lâmina 30",
    extra='The bonds form in the ER between cysteines of the two chains, before the cut.<br>Insulin is first made as preproinsulin, whose signal peptide is removed in the ER.', itens=['L30'], lacuna=RPE_),
 au('rpe-translocases', 'In <b>protein targeting</b>, the proteins that move a chain across a membrane, powered by ATP, GTP or ion gradients, are called {{c1::translocases}}', 'R-detalhe', A_, 'translocases', 36, "lâmina 36",
    extra='Crossing a membrane is uphill, so it needs energy.<br>At the ER the translocon is the channel the new chain passes through.', itens=['L36'], lacuna=RPE_),
]
REESCRITA_MOTIVOS.update({c["key"]: {"Extra": _MOT} for c in CARDS if c["kind"] == "text" and c["key"].startswith("rpe-")})
REESCRITA_MOTIVOS.update({k: {"Extra": _MOT + "; figura tirada do recuo (blockquote) para ocupar a largura a 390 px", "Text": "negrito tirado de dentro da lacuna (MODELOS-AUTORAL C1); texto igual"} for k in ("rpe-braco-t", "rpe-braco-d")})
REESCRITA_MOTIVOS["rpe-frameshift"] = {"Extra": _MOT, "Text": "negrito tirado de dentro da lacuna (MODELOS-AUTORAL C1); texto igual"}
REESCRITA_MOTIVOS.update({c["key"]: dict(_SH) for c in CARDS if c["kind"] == "compartilhado" and c["nid"] in (1794532898762, 1791576676015, 1791557941506)})

finalizar(CARDS, HERE, BUSCA)

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bm23-s7.png": "lâmina 7 recortada: tRNA em trevo com o aminoácido na ponta 3', as bases modificadas (di-hidrouridina, pseudouridina, ribotimidina) e a inosina no anticódon pareando com o códon"}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "como o mRNA vira proteína e o que acontece com ela depois", "centrais": [["código","por-que-trinca","propriedades","aug","codons"],["fidelidade","sintetase","chapeville"],["ribossomo","sitios","fases-traducao"],["alongamento","eftu-efg","peptidil-transferase"],["término","rf-hidrolase"],["revisão pós-entrega","rpe-inicio-pro-euc","rpe-ligacao-peptidica"]], "exemplos": [], "outras_aulas": ["22 Transcrição (exercício da lâmina 38)"]}
FORMATACAO_FINAL_14 = {"rpe-q14": ["The DNA strand 5'-AGGTTACCTAGTTGC-3' is the <b>coding strand</b>, so the mRNA is 5'-AGGUUACCUAGUUGC-3' and its triplets AGG UUA CCU AGU UGC give the peptide Arg-Leu-{{c1::Pro-Ser-Cys}}", "The mRNA is copied from the template strand, so it has the coding-strand sequence with U in place of T.<br>Arg is the N-terminus because the 5' end is read first.<br><br><img src=\"bm23-s5.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:  # formatação final independente (14/11) prevalece
    if _c["key"] in FORMATACAO_FINAL_14:
        _c["text"], _c["extra"] = FORMATACAO_FINAL_14[_c["key"]]

CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# ── Conferência de fim de UC01 (bq16/conferencia-uc01-nebli34.json, 14/11/2026): falta, sobreposições e clínica (F-20261113-CLAUDE-04/09)
UC1F_ = "conferência de fim de UC01: " + LAC_
UC1F_RETIRAR = {
 "rpe-braco-d": "sobreposição: idêntico ao braço D da aula 20 (1794624549753), dona do item da folha de trevo (lista bm20 L36)",
 "rpe-braco-t": "sobreposição: idêntico ao braço T da aula 20 (1794624550164), dona do item da folha de trevo (lista bm20 L36)",
 "sh-1791557941506": "clínica: verso diz que os antibacterianos poupam os fungos (fármaco); associada de outra aula, sai só deste deck",
}
UC1F_OVERRIDE = {  # Duchenne e Tay-Sachs tirados do verso; o resto do Extra do AnKing fica
 "rpe-frameshift": {"Extra": '<div>Protein may be shorter or longer, and its function may be disrupted or altered</div><br><div><img style="width:100%;max-width:700px;height:auto" src="bd2dc2064d3349c145f89a36cac2a610.jpg" alt="File:Frameshift mutations (13080927393).jpg"></div>'},
}
UC1F_NOVOS = [
 au('uc1f-oxidacao', 'A protein can be modified after synthesis not only by adding groups (phosphate, methyl, <b>alkyl</b>, glutathione, sugars) but also by {{c1::oxidation}} of its residues',
    'A-aula', A_, 'oxidação e alquilação entre as modificações pós-traducionais', 25, "lâminas 25 e 29",
    extra='Oxidation changes residues such as cysteine without adding a group, and it can switch protein activity like the others.<br>Proteolysis, cutting by proteases, is the other modification on this list.<br><br>' + IMG(29),
    itens=['L25', 'L29'], lacuna=UC1F_),
]
for _c in CARDS:
    if _c["key"] in UC1F_OVERRIDE:
        _c.setdefault("fields_override", {}).update(UC1F_OVERRIDE[_c["key"]]); _c.pop("extra_add", None)
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Extra"] = "F-20261113-CLAUDE-09: clínica tirada do Extra"
CARDS[:] = [c for c in CARDS if c["key"] not in UC1F_RETIRAR]
CARDS += finalizar(UC1F_NOVOS, HERE, BUSCA)
for _v in ESCOPO.values():
    for _g in (_v if isinstance(_v, list) else []):
        if isinstance(_g, list): _g[:] = [x for x in _g if x not in UC1F_RETIRAR]
