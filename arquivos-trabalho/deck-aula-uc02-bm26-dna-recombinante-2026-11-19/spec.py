# Especificação — 22 DNA recombinante (UC02 P3, Biologia Molecular; 55 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys, json as _json
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

PIPELINE_VERSAO = 20
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-bm02-20261119a"
SHORT = "u2bm02"
LESSON = "2026-uc02-biologia-molecular-02-dna-recombinante"
DECK = "NEBLI::UC02::P3::Biologia Molecular::22 DNA recombinante"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 19/11/2026"
_FIG = ("s16", "s20", "s25", "s25-tabela", "s29", "s34", "s38", "s40", "s42", "s47", "s48", "s48-recorte", "s51")
MEDIA = {f"u2bm02-{k}.png": f"img/u2bm02-{k}.png" for k in _FIG}
IMG = lambda k: f'<br><br><img src="u2bm02-{k}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (19/11/2026): seções do recurso do tema lidas inteiras (B&B Laboratory Techniques PCR; Bootcamp Genetics 05 PCR; First Aid Laboratory Techniques PCR, Molecular cloning, Transgenic; busca/secoes); palavra no NEBLI vivo (PCR, Taq, restriction enzyme, sticky ends, ligase, cloning vector, ddNTP, electrophoresis, ethidium, transformation); significado. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
A_ = "A-u2bm02"
LAC_ = ("busquei nas seções de técnicas de laboratório do AnKing (B&B, First Aid, Bootcamp, Physeo, Sketchy), em Referências Externas e no NEBLI vivo (UC03 Microbiologia 34 e Virologia prática, UC01 Replicação); nenhum card cobra esta relação do item")
M_ = "AnKing-MCAT"

CARDS = [
 # B1 — DNA recombinante e clonagem
 au('clone', 'The word clone comes from a bacterial {{c1::colony}}, whose cells all descend from one cell and are identical, which is what <b>molecular cloning</b> reproduces for one DNA molecule',
    'A-aula', A_, 'origem do termo clone', 3, "lâminas 3 e 4",
    extra='Each transformed cell copies the same recombinant DNA every time it divides.', itens=['L3', 'L4'], lacuna=LAC_),
 sh(1791730478106, 'verde', A_, 'DNA recombinante de duas fontes', 7, "lâminas 7 e 8; Liao p. 22 (NEBLI UC03 Microbiologia 34)", itens=['L7', 'M14']),
 au('usos', ORG('<b>Recombinant DNA technology</b> in practice:<br><br>Bacteria made to secrete a human hormone: {{c1::insulin}}<br>Identifying a person from a DNA sample: {{c1::forensics}}<br>Finding a pathogen or mutation directly in DNA: {{c1::diagnosis}}'),
    'A-aula', A_, 'aplicações do DNA rec', 5, "lâminas 4, 5 e 6; estudo dirigido p. 1",
    extra='Growth hormone, vaccines and industrial enzymes are also made in bacteria.<br>Paternity tests use the same DNA profiles as forensics.', itens=['L5', 'L6', 'L4', 'M6'], organizador=True, lacuna=LAC_),
 au('dois-estagios', ORG('<b>Molecular cloning</b>, in order:<br><br>Carrier molecule the insert is joined to: {{c1::vector}}<br>Getting the recombinant DNA into a host cell: {{c1::transformation}}<br>Host cell that took it up: {{c1::transformant}}'),
    'V-pilar', A_, 'dois estágios da clonagem', 8, "lâmina 8; RESUMO P1 p. 21; Liao p. 23",
    extra='The vector replicates inside the host and carries the insert with it.', itens=['L8', 'L26', 'M1', 'M14'], organizador=True, lacuna=LAC_),
 sh(1791730477384, 'azul', A_, 'plasmídeo recombinante transformado em bactéria', 8, "lâmina 8 (NEBLI UC03 Microbiologia 34)", itens=['L8']),
 # B2 — PCR
 sh(1793199683179, 'verde', A_, 'PCR amplifica um fragmento', 10, "lâmina 10 (NEBLI UC03 Virologia prática)", itens=['L10']),
 au('mullis', '<b>PCR</b>, invented by Kary {{c1::Mullis}} in 1983, amplifies a chosen DNA sequence in vitro from a complex sample such as saliva or a hair',
    'R-detalhe', A_, 'Kary Mullis', 11, "lâminas 10 e 11; RESUMO P1 p. 23-24",
    extra='He received the 1993 Nobel Prize in Chemistry for it.', itens=['L11', 'L10'], lacuna=LAC_),
 sh(1793199685307, 'azul', A_, 'PCR precisa dos 4 dNTPs', 12, "lâminas 12 e 19 (NEBLI UC03 Virologia)", itens=['L12', 'L19']),
 sh(1793199684480, 'azul', A_, 'dois primers', 19, "lâmina 19 (NEBLI UC03 Virologia)", itens=['L19']),
 sh(1793199684733, 'rosa', A_, 'primer de DNA', 12, "lâmina 12 (NEBLI UC03 Virologia)", itens=['L12']),
 au('bordas', '<b>PCR</b> can amplify only a region whose {{c1::flanking}} sequences are already known, because the two primers must pair with them for the polymerase to start',
    'V-pilar', A_, 'precisa conhecer as bordas', 17, "lâmina 17; RESUMO P1 p. 24; Liao p. 15",
    extra='The polymerase then copies only the stretch between the two primers.', itens=['L17', 'M4', 'M8'], lacuna=LAC_),
 au('taq', 'PCR became practical with a DNA polymerase from a <b>hot-spring bacterium</b>, {{c1::Taq}} polymerase, which survives the near-boiling denaturation step of every cycle',
    'V-pilar', A_, 'Taq termoestável', 14, "lâminas 14 e 16; estudo dirigido p. 2; Liao p. 15",
    extra='It comes from Thermus aquaticus and works best near 72 °C, while E. coli DNA polymerase I peaks near 38 °C.' + IMG('s16'), itens=['L14', 'L16', 'M7', 'M8'], lacuna=LAC_),
 au('taq-erro', 'Taq polymerase lacks 3\'→5\' {{c1::proofreading}}, so it errs about once in 20,000 bases, whereas <b>Pfu</b> and Pwo from archaea proofread and err far less',
    'A-aula', A_, 'Taq erra mais', 15, "lâmina 15; RESUMO P1 p. 24",
    extra='Without the exonuclease, a wrong nucleotide stays in the copy.', itens=['L15', 'M4'], lacuna=LAC_),
 sh(1793199683431, 'azul', A_, 'desnaturação pelo calor', 18, "lâminas 18 e 20; Liao p. 16 (NEBLI UC03 Virologia)", itens=['L18', 'L20', 'M9']),
 sh(1793199683781, 'azul', A_, 'anelamento dos primers', 18, "lâminas 18 e 20 (NEBLI UC03 Virologia)", itens=['L18', 'L20', 'M9']),
 sh(1793199684130, 'azul', A_, 'Taq alonga', 18, "lâmina 18 (NEBLI UC03 Virologia)", itens=['L18', 'M9']),
 au('ciclo-temp', ORG('<b>PCR cycle</b>, temperature in degrees Celsius of each step:<br><br>Strands separated: {{c1::93 to 95}}<br>Primers paired, set by their melting temperature: {{c1::37 to 65}}<br>Taq extends from the primers: {{c1::72}}'),
    'A-aula', A_, 'temperaturas do ciclo', 20, "lâminas 20, 21, 22 e 23; Liao p. 16",
    extra='The cycle is repeated 25 to 35 times.<br>Extension takes about 1 minute plus 30 seconds per 500 base pairs.' + IMG('s20'), itens=['L20', 'L21', 'L22', 'L23', 'M9'], organizador=True, lacuna=LAC_),
 au('dobra', 'Because every new copy becomes a <b>template</b> in the next cycle, the target doubles each cycle, giving {{c1::2ⁿ}} copies after n cycles',
    'V-pilar', A_, '2 elevado a n', 24, "lâminas 24 e 25; RESUMO P1 p. 24; Liao p. 17",
    extra='About 10⁹ molecules after 30 cycles.<br>Copies bounded on both ends by the primers first appear in cycle 3.', itens=['L24', 'L25', 'L23', 'M4', 'M10'], lacuna=LAC_),
 au('str', '<b>Forensic DNA profiles</b> amplify, by multiplex PCR, 13 highly polymorphic loci of {{c1::short tandem repeats}}, whose number of repeats differs between people',
    'A-aula', A_, 'STR e CODIS', 25, "Liao p. 18",
    extra='The gel shows a band pattern unique to each person (CODIS database).', itens=['M11', 'L6'], lacuna=LAC_),
 # B3 — enzimas de restrição, gel, construção
 sh(1791743763383, 'verde', A_, 'restrição-modificação', 27, "lâminas 27 e 28; RESUMO P1 p. 21 (NEBLI UC03 Microbiologia 34)", itens=['L27', 'L28', 'M1']),
 au('metilacao', 'A bacterium cuts invading <b>phage DNA</b> with its restriction enzyme but spares its own, because the same sites in its own DNA carry a {{c1::methyl}} group',
    'A-aula', A_, 'metilação protege o DNA próprio', 29, "lâminas 27, 28 e 29",
    extra='The phages that fail to grow on certain strains led to the discovery of these enzymes.' + IMG('s29'), itens=['L29', 'L27', 'L28', 'M1'], lacuna=LAC_),
 sh(1791730477635, 'azul', A_, 'endonucleases cortam no meio', 30, "lâmina 30 (NEBLI UC03 Microbiologia 34)", itens=['L30']),
 sh(1791730477510, 'verde', A_, 'palíndromo', 34, "lâminas 31 e 34; estudo dirigido p. 1 (NEBLI UC03 Microbiologia 34)", itens=['L34', 'L31', 'M6']),
 au('tipo-ii', 'The <b>restriction enzymes</b> used in cloning are {{c1::type II}}, which cut within their own palindromic recognition site, so every fragment end is predictable',
    'A-aula', A_, 'enzimas tipo II', 31, "lâminas 30 e 31; RESUMO P1 p. 21",
    extra='More than 1000 restriction enzymes are known, each with its own site.', itens=['L31', 'L30'], lacuna=LAC_),
 au('reto-coesivo', 'Cutting both strands on the <b>axis of symmetry</b> leaves blunt ends, whereas cutting off the axis leaves short single-stranded overhangs, the {{c1::sticky}} ends, that pair back easily',
    'V-pilar', A_, 'corte reto × coesivo', 32, "lâminas 32, 33 e 34; RESUMO P1 p. 22; Liao p. 24",
    extra='HaeIII and EcoRV cut blunt.<br>EcoRI and HhaI cut staggered, which favors joining recombinant DNA.' + IMG('s34'), itens=['L32', 'L33', 'M2', 'M15'], lacuna=LAC_),
 sh(1791730477934, 'azul', A_, 'EcoRI corta GAATTC', 32, "lâminas 32 e 35 (NEBLI UC03 Microbiologia 34)", itens=['L32', 'L35']),
 au('nomenclatura', 'A restriction enzyme is named after its source bacterium, so <b>HindIII</b> comes from {{c1::Haemophilus influenzae}}, strain d, as the third enzyme found there',
    'R-detalhe', A_, 'nomenclatura das enzimas', 35, "lâminas 35 e 36; RESUMO P1 p. 21-22",
    extra='Genus gives the first letter and species the next two.<br>EcoRI comes from E. coli carrying resistance factor RI.', itens=['L35', 'L36'], lacuna=LAC_),
 sh(1793199682358, 'azul', A_, 'gel separa por tamanho', 37, "lâmina 37 (NEBLI UC03 Virologia)", itens=['L37']),
 au('gel', 'In <b>agarose gel electrophoresis</b> DNA runs toward the {{c1::positive}} pole because its phosphates are negative, and smaller fragments travel farther',
    'V-pilar', A_, 'eletroforese', 38, "lâminas 37, 38, 39 e 42; RESUMO P1 p. 22",
    extra='Each enzyme gives its own band pattern, which shows how many sites it has in a plasmid such as pUC19.' + IMG('s38'), itens=['L38', 'L37', 'L39', 'L42', 'M2'], lacuna=LAC_),
 au('brometo', '<b>Ethidium bromide</b> slips between stacked bases and fluoresces under {{c1::UV}} light, which makes the DNA bands visible in the gel',
    'A-aula', A_, 'brometo de etídio', 40, "lâminas 40 e 41",
    extra='The gel is photographed on a UV transilluminator.', itens=['L40', 'L41'], lacuna=LAC_),
 sh(1791730477085, 'verde', A_, 'mesma enzima e ligase formam plasmídeo híbrido', 44, "lâminas 43 e 44; P1 2022 p. 2; estudo dirigido p. 2 (NEBLI UC03 Microbiologia 34)", itens=['L43', 'L44', 'M5', 'M7']),
 au('mesma-enzima', 'DNA from a <b>human</b> and from a bacterium can be joined only after being cut by the {{c1::same}} restriction enzyme, because the enzyme, not the organism, sets the sequence of the sticky ends',
    'V-prova', A_, 'mesma enzima, mesmas pontas', 43, "lâminas 43 e 44; P1 2022 p. 2; estudo dirigido p. 2",
    extra='For insulin, the gene with EcoRI ends goes into a vector opened with EcoRI.', itens=['L43', 'M5', 'M7'], lacuna=LAC_),
 au('ligase-grupos', 'DNA ligase seals a fragment into a cut vector only where one strand offers a free {{c1::3\'-OH}} and the other a <b>5\'-phosphate</b>, joining them into a phosphodiester bond',
    'A-aula', A_, 'ligase precisa de 3OH e 5P', 46, "lâmina 46; RESUMO P1 p. 22",
    extra='The reaction spends ATP, released as AMP and pyrophosphate.', itens=['L46', 'M2'], lacuna=LAC_),
 # B4 — vetores, transformação, sequenciamento
 au('vetores', ORG('<b>Cloning vectors</b>, from small to very large inserts:<br><br>Circular DNA that replicates in bacteria: {{c1::plasmid}}<br>Vector packaged in a phage head: {{c1::cosmid}}<br>Artificial chromosome of yeast: {{c1::YAC}}'),
    'A-aula', A_, 'tipos de vetor', 45, "lâmina 45; Liao p. 25; Zaha cap. 16",
    extra='Phage λ and bacterial artificial chromosomes (BAC) are also used.<br>Libraries of many clones can hold a whole genome or its cDNA.', itens=['L45', 'M16', 'M18'], organizador=True, lacuna=LAC_),
 au('pbr322', 'A plasmid vector such as <b>pBR322</b> must keep its origin of replication, so it is copied, and a gene for {{c1::antibiotic resistance}}, so only cells carrying it grow in the drug',
    'V-pilar', A_, 'origem e marcador do vetor', 47, "lâminas 47 e 49; RESUMO P1 p. 22; Liao p. 25",
    extra='The insert is placed at a restriction site away from both, such as EcoRI, PstI or SalI.' + IMG('s47'), itens=['L47', 'L49', 'M2', 'M16'], lacuna=LAC_),
 sh(1791730478232, 'rosa', A_, 'pUC18 com ampicilina', 47, "lâmina 47 (NEBLI UC03 Microbiologia 34)", itens=['L47']),
 au('selecao', 'After transformation, bacteria are spread on the <b>antibiotic</b> so that only those carrying the {{c1::recombinant plasmid}} grow into colonies',
    'A-aula', A_, 'seleção dos clones', 48, "lâmina 48",
    extra='Each colony is a clone of one transformed cell.' + IMG('s48'), itens=['L48'], lacuna=LAC_),
 au('lambda-meio', 'As a vector, <b>phage λ</b> favors the lytic state in a {{c1::nutrient-rich}} medium and the lysogenic state in a poor one, such as E. coli in soil',
    'R-detalhe', A_, 'fago escolhe o estado pelo meio', 50, "lâmina 50; RESUMO P1 p. 22",
    extra='In the lysogenic state its DNA is integrated as a prophage.', itens=['L50'], lacuna=LAC_),
 au('cos', '<b>Phage λ</b> DNA is linear, about 48,500 bp, but its complementary 12-nucleotide single-stranded ends, the {{c1::cos}} sites, pair after injection and circularize it',
    'A-aula', A_, 'sítio cos', 51, "lâmina 51; RESUMO P1 p. 22",
    extra='The genome encodes about 50 proteins.', itens=['L51'], lacuna=LAC_),
 sh(1791730471485, 'azul', A_, 'transformação exige estado competente', 52, "lâmina 52 (NEBLI UC03 Microbiologia 34)", itens=['L52']),
 au('cacl2', 'Chilling E. coli in <b>calcium chloride</b> and then giving a 42-degree {{c1::heat shock}} opens pores in the membrane, making the cells competent to take up plasmid DNA',
    'A-aula', A_, 'CaCl2 e choque térmico', 52, "lâminas 52 e 53; RESUMO P1 p. 23; Liao p. 26",
    extra='This yields 10⁵ to 10⁷ transformants per microgram of plasmid.', itens=['L52', 'L53', 'M17'], lacuna=LAC_),
 au('outros-metodos', ORG('Getting <b>plasmid DNA</b> into cells, other ways:<br><br>Brief electric pulses open pores in the membrane: {{c1::electroporation}}<br>Gold particles coated with DNA are fired into cells: {{c1::biolistics}}'),
    'A-aula', A_, 'eletroporação e biobalística', 54, "lâminas 54 e 55; RESUMO P1 p. 23; Liao p. 26",
    extra='Both raise transformation yield above calcium chloride.<br>Biolistics is also called DNA shooting.', itens=['L54', 'L55', 'M17'], organizador=True, lacuna=LAC_),
 au('ddntp', 'In <b>Sanger sequencing</b>, a dideoxynucleotide (ddNTP) stops DNA synthesis because it lacks the {{c1::3\'-OH}} needed for the next phosphodiester bond',
    'V-pilar', A_, 'ddNTP para a síntese', 55, "RESUMO P1 p. 23; Liao p. 19",
    extra='Fragments ending at every position are then separated by size.', itens=['M3', 'M12', 'L6'], lacuna=LAC_),
 au('sanger-auto', 'In <b>automated Sanger sequencing</b> each ddNTP carries a different {{c1::fluorescent}} dye, so the color at each fragment\'s end tells the base where synthesis stopped',
    'A-aula', A_, 'sequenciamento automático', 55, "RESUMO P1 p. 23; Liao p. 20-21",
    extra='The manual method used four tubes, one ddNTP each, read side by side on a gel.', itens=['M13', 'M12', 'M3'], lacuna=LAC_),
 au('insulina', "<div data-nebli-organizacao=\"true\"><b>Recombinant insulin in bacteria</b>, in order:<br><br>Gene and plasmid cut with the same enzyme, EcoRI, then sealed by: {{c1::DNA ligase}}<br>Recombinant plasmid enters E. coli by: {{c1::transformation}}<br>Cells with the plasmid are picked on: {{c1::antibiotic}}</div>",
    'V-pilar', A_, 'rota da insulina recombinante', 44, "P1 2022 p. 2 (falta do revisor)", extra="The selected bacteria then express the human insulin gene.<br>Gene and vector share EcoRI sticky ends, so they pair before the ligase seals them.", itens=['M5', 'L44', 'L48'], organizador=True, lacuna=LAC_),
 au('puc19', "On a gel, the number of bands from a circular plasmid such as <b>pUC19</b> cut by one or more enzymes tells how many {{c1::restriction sites}} were cut",
    'A-aula', A_, 'gel do pUC19', 42, "lâmina 42 (falta do revisor)", extra="A circular plasmid cut at n sites gives n fragments, so the number of bands reveals the number of sites.<br>EcoRI alone gives one band: it only linearizes the plasmid." + IMG('s42'), itens=['L42'], lacuna=LAC_),
 au('mapa', "Placing an insert so it spares the origin and the resistance gene of a <b>plasmid</b> requires knowing where each enzyme cuts, shown by its {{c1::restriction map}}",
    'A-aula', A_, 'mapa de restrição', 47, "RESUMO P1 p. 22 (falta do revisor)", extra="pBR322 is the example: EcoRI, PstI and SalI at known positions.", itens=['M2'], lacuna=LAC_),
 # 21/11 revisão profunda: enzimas-celula retirado (lacuna sequenced derivável; as três operações da lâmina 4 têm cards próprios)
 # 21/11 — revisão profunda (F-20261120-CLAUDE-11): faltas da auditoria (lista PAE Ex.4-5, livros), cópias vivas e AnKing primeiro
 ak('rp-microarray-1', 1468605624923, 'R-detalhe', A_, 'microarranjo de DNA', 7, "Zaha cap. 16 resumo (revisão profunda 21/11)", itens=['M18']),
 ak('rp-microarray-2', 1468605629127, 'R-detalhe', A_, 'microarranjo de DNA', 7, "Zaha cap. 16 resumo (revisão profunda 21/11)", itens=['M18']),
 ak('rp-knock-out', 1468605731516, 'R-detalhe', A_, 'animal knock-out', 7, "lâmina 7; Zaha cap. 16 (revisão profunda 21/11)", itens=['L7']),
 sh(1793199687733, 'azul', A_, 'PCR de RNA', 25, "PAE Ex.5 (NEBLI UC03; revisão profunda 21/11)", itens=['RP4']),
 sh(1793199686053, 'azul', A_, 'ensaios de ácido nucleico', 25, "PAE Ex.5 (NEBLI UC03; revisão profunda 21/11)", itens=['RP4']),
 sh(1795087764570, 'azul', A_, 'PCR em tempo real', 25, "PAE Ex.5 (NEBLI; revisão profunda 21/11)", itens=['RP4']),
 au('rp-pcr-tubo', ORG('PCR mix, besides the heat-stable polymerase:<br><br>Pairs with the <b>flanking</b> sequences: {{c1::primers}}<br><b>Copied</b> strand: {{c1::template}}<br><b>Building</b> blocks: {{c1::dNTPs}}'),
    'A-aula', A_, 'componentes da PCR', 19, "lâminas 12 e 19 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>primers = iniciadores<br>template = molde<br>dNTPs = desoxinucleosídeos trifosfato<br><br>In the polymerase chain reaction (PCR), a heat-stable polymerase extends the primers along the template', itens=['L12', 'L19'], organizador=True, lacuna=LAC_),
 au('rp-tres-ferramentas', ORG('Gene cloning uses three tools:<br><br><b>Cuts</b> at a site: {{c1::restriction enzyme}}<br><b>Carries</b> the insert, such as a plasmid: {{c1::vector}}<br><b>Seals</b> the joint: {{c1::DNA ligase}}'),
    'A-aula', A_, 'três ferramentas da clonagem', 26, "lâmina 26 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>restriction enzyme = enzima de restrição<br>vector = vetor<br><br>The same enzyme on insert and vector gives matching ends', itens=['L26', 'M1'], organizador=True, lacuna=LAC_),
 sh(1793199680111, 'azul', A_, 'Southern blot detecta DNA', 37, "PAE Ex.4 Q4 (NEBLI UC03; revisão profunda 21/11)", itens=['RP1']),
 sh(1793199680457, 'azul', A_, 'Northern blot detecta RNA', 37, "PAE Ex.4 (NEBLI UC03; revisão profunda 21/11)", itens=['RP1']),
 sh(1793199686555, 'azul', A_, 'Western blot detecta proteína', 37, "PAE Ex.4 (NEBLI UC03; revisão profunda 21/11)", itens=['RP1']),
 sh(1793199680805, 'azul', A_, 'sonda e hibridização', 37, "PAE Ex.4 (NEBLI UC03; revisão profunda 21/11)", itens=['RP1']),
 sh(1793199682607, 'azul', A_, 'sonda e hibridização', 37, "PAE Ex.4 (NEBLI UC03; revisão profunda 21/11)", itens=['RP1']),
 sh(1793199682855, 'azul', A_, 'blot e sonda', 37, "PAE Ex.4 (NEBLI UC03; revisão profunda 21/11)", itens=['RP1']),
 sh(1793199686904, 'azul', A_, 'blot e sonda', 37, "PAE Ex.4 (NEBLI UC03; revisão profunda 21/11)", itens=['RP1']),
 sh(1793199681607, 'azul', A_, 'blot e sonda', 37, "PAE Ex.4 (NEBLI UC03; revisão profunda 21/11)", itens=['RP1']),
 ak('rp-rflp', 1468597206819, 'A-aula', A_, 'RFLP', 43, "PAE Ex.4 Q4; Lehninger cap. 9 (revisão profunda 21/11)", itens=['RP1']),
 ak('rp-northern-1', 1468549263734, 'R-detalhe', A_, 'Northern blot', 37, "Lehninger cap. 9 (revisão profunda 21/11)", itens=['RP1']),
 ak('rp-northern-2', 1468549269015, 'R-detalhe', A_, 'Northern blot', 37, "Lehninger cap. 9 (revisão profunda 21/11)", itens=['RP1']),
 au('rp-mstii', 'Fetal DNA cut with <b>MstII</b> and probed for β-globin on a {{c1::Southern}} blot shows a longer band for the sickle allele, whose mutation <u>erases an MstII site</u>',
    'A-aula', A_, 'falciforme por Southern e MstII', 43, "PAE Ex.4 Q4 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>Southern blot = transferência de Southern<br><br>Normal DNA is cut at that site and gives a shorter band<br>Carriers show both bands', itens=['RP1', 'L43'], lacuna=LAC_),
 ak('rp-cdna-mrna', 1468549189226, 'A-aula', A_, 'cDNA começa pelo mRNA', 45, "Alberts p. 472; Zaha p. 343 (revisão profunda 21/11)", itens=['RP2'],
    fields_override={'Extra': 'Isolating the mRNA is the first step of a cDNA library, not of every cloning'}),
 ak('rp-cdna-rt', 1468549192518, 'A-aula', A_, 'transcriptase reversa faz cDNA sem íntrons', 45, "Alberts p. 472; Zaha p. 343 (revisão profunda 21/11)", itens=['RP2']),
 sh(1791730477209, 'azul', A_, 'cDNA no plasmídeo', 45, "PAE Ex.4 Q6 (NEBLI UC03; revisão profunda 21/11)", itens=['RP2']),
 au('rp-cdna-biblioteca', 'A clone with the <b>uninterrupted</b> coding sequence of a human gene, ready to be expressed in bacteria, comes from a {{c1::cDNA}} library',
    'A-aula', A_, 'biblioteca de cDNA × genômica', 45, "Alberts p. 472; Zaha p. 342-343; PAE Ex.4 Q6 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>cDNA = DNA complementar<br><br>Bacteria cannot splice out introns<br>A genomic library keeps the introns in overlapping pieces of chromosomal DNA', itens=['RP2', 'M18'], lacuna=LAC_),
 au('rp-pbr322-pst', 'A fragment cloned at the <b>PstI</b> site of pBR322 breaks one resistance gene, so recombinant colonies still grow on {{c1::tetracycline}} but not on the other drug',
    'A-aula', A_, 'inativação insercional no pBR322', 47, "lâmina 47; Lehninger Fig. 9-4 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>tetracycline = tetraciclina<br><br>PstI lies inside the ampicillin resistance gene<br>An empty vector resists both drugs', itens=['RP3', 'L47'], lacuna=LAC_),
 sh(1791664583846, 'azul', A_, 'β-galactosidase cliva X-gal em azul', 47, "PAE Ex.4 Q5 (NEBLI; revisão profunda 21/11)", itens=['RP3']),
 au('rp-vetor-expressao', 'A plasmid that carries a <b>bacterial</b> <u>promoter and ribosome-binding site</u> next to its cloning site is an {{c1::expression}} vector',
    'A-aula', A_, 'vetor de expressão', 48, "Zaha p. 345; P1 composta 2022 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>expression vector = vetor de expressão<br>ribosome-binding site = sítio de ligação ao ribossomo<br><br>E. coli RNA polymerase does not read human promoters, so a gene in a plain cloning vector is copied but not made into protein', itens=['M5', 'L48'], lacuna=LAC_),
]

for _k, (_f, _v) in _json.loads((HERE / "etapas" / "correcoes-revisor.json").read_text()).items():  # correções do revisor único, texto pronto
    _c = next(c for c in CARDS if c["key"] == _k)
    _c["text"], _c["extra"] = _f, _v

finalizar(CARDS, HERE, BUSCA)

# sem figura repetida: cada figura do acervo num card só (preenchido após o build, se houver repetição)
STRIP_IMG = {}
REESCRITA_MOTIVOS_RP = {'rp-cdna-mrna': {'Extra': 'linha NEBLI: isolar o mRNA é o primeiro passo da biblioteca de cDNA, não de toda clonagem (revisão profunda 21/11)'}}
for c in CARDS:
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + LAC_ + "."
REESCRITA_MOTIVOS = {c["key"]: {"Extra": "créditos de imagem tirados do fim, largura responsiva e, quando a mesma figura se repetia em outros AnKing do deck, ela fica num card só (MEMORY §5); texto da frente igual ao original",
                                 "Text": "negrito/sublinhado tirado de dentro da lacuna quando havia (MODELOS-AUTORAL C1); palavras iguais"}
                     for c in CARDS if c["kind"] == "text"}
_SH = {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}
REESCRITA_MOTIVOS.update({c["key"]: dict(_SH) for c in CARDS if c["kind"] == "compartilhado"})
for _k, _v in REESCRITA_MOTIVOS_RP.items():
    REESCRITA_MOTIVOS[_k] = {**REESCRITA_MOTIVOS.get(_k, {}), **_v}
VERSO = {}
DUPLICACAO = {"rp-vetor-expressao": "ganho: o vetor que traz promotor e sítio de ligação ao ribossomo para a bactéria fazer a proteína humana; rp-northern-2 cobra expressão gênica medida pelo RNA", "rp-cdna-biblioteca": "ganho: por que só o cDNA serve para expressar em bactéria (sem íntrons) e o contraste com a genômica; rp-cdna-rt cobra a enzima que copia o mRNA", "ligase-grupos": "ganho: grupos que a ligase exige para selar; ddntp cobra a falta do 3-OH que para a síntese", "taq": "ganho: por que a Taq viabilizou a PCR (sobrevive à desnaturação); o compartilhado só diz que ela alonga", "ddntp": "ganho: o ddNTP para a síntese por falta do 3-OH; ligase-grupos cobra o mesmo grupo como substrato da ligase", "dois-estagios": "ganho: ordem da clonagem (vetor, transformação, transformante); o compartilhado de transferência gênica compara transformação, transdução e conjugação", "mesma-enzima": "ganho: por que a mesma enzima é exigida (a enzima define as pontas); o compartilhado diz que a ligase une o híbrido"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"u2bm02-s25-tabela.png": "lâmina 25: tabela de ciclos e número de amplicons, de 1 a 30 ciclos (recorte só da tabela)", "u2bm02-s25.png": "lâmina 25: tabela de ciclos × número de amplicons até 30 ciclos", "u2bm02-s40.png": "lâmina 40: estrutura do brometo de etídio e intercalação entre as bases", "u2bm02-s42.png": "lâmina 42: gel do pUC19 cortado com EcoRI, HindIII e combinações, com mapa de sítios", "u2bm02-s48-recorte.png": "lâmina 48: ligação ao vetor, introdução na célula e seleção no antibiótico, sem a moldura", "u2bm02-s51.png": "lâmina 51: DNA do fago λ linear de 48.500 pb com sítios cos nas pontas", "u2bm02-s16.png": "lâmina 16: atividade da DNA pol I com pico em 38 °C e da Taq em 72 °C", "u2bm02-s20.png": "lâmina 20: ciclo da PCR com desnaturação 93-95 °C, anelamento 37-65 °C, extensão 72 °C, 25-35 ciclos", "u2bm02-s29.png": "lâmina 29: metilação de base no sítio GATATC impede o corte pela enzima de restrição", "u2bm02-s34.png": "lâmina 34: sequência palindrômica com eixo de simetria e pontos de clivagem desalinhados", "u2bm02-s38.png": "lâmina 38: cuba de eletroforese, fragmentos menores migram adiante dos maiores", "u2bm02-s47.png": "lâmina 47: plasmídeo pBR322 com Ori, resistência a ampicilina e tetraciclina, sítios EcoRI, PstI, SalI", "u2bm02-s48.png": "lâmina 48: DNA estranho ligado ao vetor plasmidial, introdução na célula e seleção no antibiótico"}
REVISAO = {}
_V = [c["key"] for c in CARDS if c["kind"] != "compartilhado" and str(c.get("motivo", "")).split(":")[0] in ("V-pilar", "V-prova", "V-hy")]
ESCOPO = {"objetivo": "como se isola, multiplica e lê um gene e para que serve", "centrais": [["núcleo: clonagem, PCR, enzimas de restrição, ligase, vetores, transformação, sequenciamento"] + _V], "exemplos": ["insulina recombinante", "perfil forense por STR"], "outras_aulas": ["replicação (UC01)", "mutação e DNA móvel (UC02)", "virologia prática e genética bacteriana (UC03)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
