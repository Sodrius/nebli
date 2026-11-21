# Especificação — 12 DNA mutação, lesão e reparo (UC02 P2, Biologia Molecular; 49 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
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
RUN_ID = "uc02-bm01-20261119a"
SHORT = "u2bm01"
LESSON = "2026-uc02-biologia-molecular-01-mutacao-lesao-reparo"
DECK = "NEBLI::UC02::P2::Biologia Molecular::12 DNA mutação, lesão e reparo"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 19/11/2026"
_FIG = ("s4", "s16", "s21", "s28", "s29", "s31", "s37", "s42", "s43", "s48")
MEDIA = {f"u2bm01-{k}.png": f"img/u2bm01-{k}.png" for k in _FIG}
IMG = lambda k: f'<br><br><img src="u2bm01-{k}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (19/11/2026): seções do recurso do tema lidas inteiras (B&B DNA Repair e DNA Mutations; First Aid DNA repair e Bacterial genetics; Bootcamp Genetics 03 e Bacterial Genetics 03-05; busca/secoes); palavra no NEBLI vivo (photolyase, thymine dimer, UvrABC, LexA, RecA, transposon, plasmid, lysogenic, bromouracil, frameshift); significado. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
A_ = "A-u2bm01"
LAC_ = ("busquei nas seções de reparo, mutação e genética bacteriana do AnKing (B&B, First Aid, Bootcamp, Physeo, Pixorize, Sketchy, NinjaNerd), em Referências Externas e no NEBLI vivo (UC01 Replicação e Tradução, UC03 Biologia molecular 18 e Microbiologia 26/30/32/34/35); nenhum card cobra esta relação do item")
M_ = "AnKing-MCAT"

CARDS = [
 # B1 — mutação: tipos, efeito, por que é rara, causas
 sh(1791730468311, 'azul', A_, 'substituição que cria códon de parada', 3, "lâmina 3 (NEBLI UC01 Tradução)", itens=['L3', 'L2']),
 sh(1794621410416, 'verde', A_, 'deleção ou inserção muda a fase', 4, "lâminas 4 e 5 (NEBLI UC01 Tradução)", itens=['L4', 'L5', 'L2']),
 au('fase-leitura', 'A single-base <b>deletion</b> leaves the codons before it intact but, because codons are read three at a time from the start, changes {{c1::every codon}} after it',
    'A-aula', A_, 'deleção altera tudo depois', 4, "lâminas 4 e 5; Liao p. 3",
    extra='Glu His Leu Trp Gly becomes Glu His His Gly Glu after one base is lost.<br>An insertion shifts the frame the same way.' + IMG('s4'), itens=['L4', 'L5'], lacuna=LAC_),
 sh(1791730468558, 'azul', A_, 'mudança de fase é a mais grave', 4, "lâmina 4 (NEBLI UC03 Microbiologia 34)", itens=['L4']),
 sh(1791730468183, 'rosa', A_, 'silenciosa é a menos grave', 3, "Liao p. 3 (NEBLI UC01 Tradução)", itens=['M20']),
 sh(1791730468435, 'azul', A_, 'mutação de sentido errado', 3, "Liao p. 3 (NEBLI UC01 Tradução)", itens=['M20']),
 au('rara', '<b>Spontaneous mutations</b> occur only about once per {{c1::billion}} bases replicated, because DNA polymerase III proofreads as it copies and DNA polymerase I edits behind it',
    'V-pilar', A_, 'mutação espontânea é rara', 6, "lâminas 6, 7 e 8; simulado Q2; RESUMO P1 p. 15",
    extra='Proofreading is the 3\'→5\' exonuclease that removes a wrong nucleotide before synthesis goes on.', itens=['L6', 'L7', 'L8', 'M1', 'M15'], lacuna=LAC_),
 sh(1791730467335, 'verde', A_, 'pol III revisa pela exonuclease 3→5', 6, "lâmina 6; RESUMO P1 p. 16 (NEBLI UC01 Replicação)", itens=['L6', 'M2']),
 au('selecao', 'Most new mutations hit sequences that matter and are removed by {{c1::natural selection}}, while the rare neutral or useful ones supply the variability on which <b>evolution</b> acts',
    'A-aula', A_, 'deletérias e matéria-prima da evolução', 8, "lâmina 8; simulado Q1",
    extra='That is why the mutation rate is kept low but never zero.', itens=['L8', 'M14'], lacuna=LAC_),
 sh(1794631767182, 'azul', A_, 'anemia falciforme: Glu → Val', 9, "lâmina 9 (NEBLI)", itens=['L9', 'M15']),
 au('espontanea-induzida', 'Mutations from replication errors or mobile elements occur at a basal rate and are called {{c1::spontaneous}}, whereas agents such as <b>ionizing radiation</b> raise the rate above it',
    'A-aula', A_, 'espontânea × induzida', 10, "lâmina 10; RESUMO P1 p. 15; Liao p. 4; simulado Q4",
    extra='Mutations above the basal rate caused by an agent are called induced.', itens=['L10', 'M1', 'M21'], lacuna=LAC_),
 sh(1791730468009, 'rosa', A_, 'erros espontâneos por tautomeria', 10, "Zaha cap. 7 (NEBLI UC03 Microbiologia 34)", itens=['L10', 'M31']),
 au('5bu', '<b>5-Bromouracil</b> is built into DNA in place of thymine, but its bromine shifts its electrons so that it later pairs with {{c1::guanine}}, turning an A-T pair into G-C',
    'V-prova', A_, '5-bromouracil pareia com G', 12, "lâminas 11 e 12; simulado Q5",
    extra='2-aminopurine and hypoxanthine are other base analogs that mispair the same way.', itens=['L12', 'L11', 'M15'], lacuna=LAC_),
 sh(1792241905673, 'azul', A_, 'desaminação C → U', 11, "lâmina 11; simulado Q13 (NEBLI UC03 Biologia molecular 18)", itens=['L11', 'M18']),
 au('timina-uracila', 'Because cytosine spontaneously deaminates to uracil, DNA uses <b>thymine</b> instead, so any uracil found in DNA is recognized as damage and removed by {{c1::uracil-DNA glycosylase}}',
    'V-prova', A_, 'por que T e não U no DNA', 11, "simulado Q11, Q13 e Q14; Zaha cap. 7",
    extra='The glycosylase starts base excision repair, and the gap is then filled and sealed.', itens=['M18', 'L11'], lacuna=LAC_),
 sh(1792241905921, 'azul', A_, 'excisão de base repara desaminação', 11, "simulado Q14 (NEBLI UC03 Biologia molecular 18)", itens=['M18', 'M31']),
 # B2 — UV, lesões e reparo
 au('uv-pele', 'Of the <b>UV</b> that reaches the ground, the shorter-wavelength {{c1::UV-B}} stops in the epidermis while UV-A reaches the dermis, and UV-C is held back by the ozone layer',
    'A-aula', A_, 'UV-A × UV-B na pele', 16, "lâminas 13, 14 e 16; Liao p. 4",
    extra='UV-B is 280 to 315 nm and UV-A 315 to 400 nm.' + IMG('s16'), itens=['L16', 'L14', 'L13', 'M21'], lacuna=LAC_),
 sh(1791666344741, 'azul', A_, 'UV forma dímeros de timina', 15, "lâminas 15 e 17 (NEBLI UC03 Microbiologia 30)", itens=['L15', 'L17']),
 sh(1791730469059, 'verde', A_, 'dímero distorce a fita e bloqueia a replicação', 17, "lâmina 17; Exercícios II p. 1 (NEBLI UC03 Microbiologia 34)", itens=['L17', 'M11']),
 sh(1791730470233, 'verde', A_, 'excisão de nucleotídeos repara lesão por UV', 17, "lâmina 17; simulado Q12 (NEBLI UC03 Biologia molecular 18)", itens=['L17', 'M17', 'M31']),
 sh(1791730470358, 'azul', A_, 'excinuclease reconhece e corta o dímero', 18, "lâmina 18 (NEBLI UC03 Microbiologia 34)", itens=['L18']),
 au('uvr-corte', 'To remove a thymine dimer, E. coli <b>UvrABC</b> cuts the damaged strand {{c1::8}} nucleotides on the 5\' side and 4 on the 3\' side, releasing a 12-nucleotide piece',
    'V-prova', A_, 'UvrABC corta 12 nucleotídeos', 18, "lâminas 18 e 20; RESUMO P1 p. 17; Liao p. 8; Exercícios II p. 1; P1 2022 p. 2; banco q-0355",
    extra='UvrA recognizes the distortion, UvrB and UvrC make the two cuts and a helicase removes the piece.<br>The intact strand then serves as template.', itens=['L18', 'L20', 'M4', 'M9', 'M10', 'M25', 'M11'], lacuna=LAC_),
 ak('pol-ligase', 1467819708854, 'A-aula', A_, 'polimerase e ligase completam o reparo', 19, "lâminas 19 e 20; Liao p. 8", itens=['L19', 'L20', 'M25']),
 au('humano-29', 'Human excision repair removes a longer piece, about {{c1::29}} nucleotides, unwound by a <b>helicase</b>, than the 12 cut out by E. coli UvrABC',
    'R-detalhe', A_, 'humanos retiram 29 nucleotídeos', 21, "lâmina 21; Exercícios II p. 1; Liao p. 8",
    extra='DNA polymerase then fills the gap and DNA ligase seals it, as in bacteria.' + IMG('s21'), itens=['L21', 'M11'], lacuna=LAC_),
 au('pola1', 'E. coli <b>polA1</b> mutants are hypersensitive to UV because, after a thymine dimer is cut out, the enzyme that should fill the gap has lost its {{c1::polymerase}} activity',
    'A-aula', A_, 'polA1 sensível à UV', 19, "simulado Q10; Zaha cap. 7",
    extra='polA1 is a mutation in DNA polymerase I.<br>These mutants keep its 5\'→3\' exonuclease, which sits in a separate domain.', itens=['M17', 'L19'], lacuna=LAC_),
 sh(1794534571458, 'rosa', A_, 'mutantes de pol I sem atividade polimerase', 19, "simulado Q10 (NEBLI UC01 Replicação)", itens=['M17']),
 sh(1791730469935, 'verde', A_, 'RecA cliva LexA e liga o SOS', 26, "lâmina 26; RESUMO P1 p. 16; Liao p. 10 (NEBLI UC03 Microbiologia 34)", itens=['L26', 'M3', 'M27']),
 au('sos-genes', ORG('<b>SOS response</b>, genes switched on once LexA is cleaved:<br><br>Cut out thymine dimers: {{c1::uvrA}} and uvrB<br>Pairs DNA strands and triggers LexA cleavage: {{c1::recA}}<br>Error-prone polymerase that copies past lesions: {{c1::umuC}} and umuD'),
    'A-aula', A_, 'genes SOS', 27, "lâminas 26 e 27; Liao p. 10; Zaha cap. 7",
    extra='All share an operator bound by LexA, so one signal raises them together.<br>The bypass polymerase keeps replication going at the cost of new mutations.' , itens=['L27', 'L26', 'M27', 'M31'], organizador=True, lacuna=LAC_),
 sh(1791730469810, 'rosa', A_, 'tolerância à lesão gera mutação', 27, "Zaha cap. 7 (NEBLI UC03 Microbiologia 34)", itens=['M31']),
 au('fotoliase', 'Instead of cutting DNA, {{c1::photolyase}} binds a thymine dimer in the dark and uses light absorbed by its <b>folate-derived chromophore</b> to split it back into two thymines',
    'V-prova', A_, 'fotoliase reverte o dímero', 28, "lâminas 28 e 29; RESUMO P1 p. 16; Liao p. 7; simulado Q9; P1 2022 p. 2; banco q-0355",
    extra='This is direct reversal, with no excision.<br>Placental mammals, humans included, have lost photolyase.' + IMG('s28'), itens=['L28', 'L29', 'M3', 'M16', 'M24', 'M9', 'M10'], lacuna=LAC_),
 sh(1791730470106, 'azul', A_, 'fotoliase ativada por luz visível', 28, "lâmina 28 (NEBLI UC03 Microbiologia 34)", itens=['L28']),
 au('mgmt', '<b>O6-methylguanine</b> pairs with thymine, so it is reversed directly by a methyltransferase that moves the methyl group onto its own {{c1::cysteine}} and is thereby inactivated',
    'A-aula', A_, 'metil-transferase suicida', 31, "lâminas 30 e 31; RESUMO P1 p. 16; Liao p. 5 e 6",
    extra='Each enzyme fixes a single lesion and is then degraded, so the cell must keep making new ones.' + IMG('s31'), itens=['L31', 'L30', 'M3', 'M22', 'M23'], lacuna=LAC_),
 sh(1795087767266, 'azul', A_, 'MGMT reverte O6-alquilguanina', 30, "lâmina 30 (NEBLI UC03 Biologia molecular 18)", itens=['L30']),
 sh(1795087768370, 'azul', A_, 'reparo de mal pareamento', 6, "RESUMO P1 p. 16; Zaha cap. 7 (NEBLI UC03 Biologia molecular 18)", itens=['M2', 'M31']),
 sh(1792241903896, 'azul', A_, 'quebra de dupla fita: NHEJ e recombinação homóloga', 31, "simulado Q12 e Q15 (NEBLI UC03 Biologia molecular 18)", itens=['M17', 'M18', 'M31']),
 sh(1791730471358, 'verde', A_, 'RecA na recombinação homóloga', 31, "RESUMO P1 p. 17-18; simulado Q16; Liao p. 9 (NEBLI UC03 Microbiologia 34)", itens=['M5', 'M18', 'M26', 'M33']),
 # B3 — exemplo
 sh(1791730470611, 'azul', A_, 'xeroderma: excisão de nucleotídeos defeituosa', 24, "lâminas 24 e 25; RESUMO P1 p. 17 (NEBLI UC03 Microbiologia 34)", itens=['L24', 'L25', 'M4']),
 au('xp', 'In <b>xeroderma pigmentosum</b> the enzymes that cut DNA next to thymine dimers are missing, so every sun exposure leaves unrepaired dimers that become mutations and early {{c1::skin cancer}}',
    'A-aula', A_, 'xeroderma: reparo que falha', 25, "lâminas 23, 24 e 25",
    extra='It is autosomal recessive.<br>It shows that skin cancer from UV depends on how well excision repair works.', itens=['L23', 'L24', 'L25'], lacuna=LAC_),
 # B4 — DNA móvel e recombinação
 au('dna-movel', ORG('<b>Mobile DNA</b>, elements that move between or within genomes:<br><br>Circular, copied from its own origin outside the chromosome: {{c1::plasmid}}<br>Jumps to a new site using its own transposase: {{c1::transposon}}<br>Viral genome that can integrate into the host chromosome: {{c1::prophage}}'),
    'V-pilar', A_, 'tipos de DNA móvel', 33, "lâminas 33 e 34; Exercícios II p. 2; simulado Q17; RESUMO P1 p. 18",
    extra='Together they are the mobilome of a genome.<br>They let bacteria gain new genes without waiting for mutation.', itens=['L33', 'L34', 'M12', 'M19', 'RP6'], organizador=True, lacuna=LAC_),
 sh(1791746128225, 'azul', A_, 'transferência horizontal de genes', 34, "lâmina 34 (NEBLI UC03 Microbiologia 35)", itens=['L34']),
 sh(1791163035024, 'azul', A_, 'plasmídeo replica independente', 35, "lâmina 35 (NEBLI UC03 Microbiologia 26)", itens=['L35']),
 sh(1791730465284, 'verde', A_, 'plasmídeo é replicon', 36, "lâmina 36; RESUMO P1 p. 18; simulado Q18 (NEBLI UC03 Microbiologia 34)", itens=['L36', 'M6', 'M19']),
 sh(1791576667593, 'rosa', A_, 'plasmídeo é dispensável', 36, "lâmina 36 (NEBLI UC03 Microbiologia 26)", itens=['L36']),
 sh(1791668525265, 'azul', A_, 'resistência em plasmídeo se espalha por conjugação', 36, "lâmina 36; Liao p. 11 (NEBLI UC03 Microbiologia 32)", itens=['L36', 'M28']),
 sh(1791730475484, 'azul', A_, 'plasmídeo F codifica a própria transferência', 37, "lâmina 37; RESUMO P1 p. 19 (NEBLI UC03 Microbiologia 34)", itens=['L37', 'M6']),
 au('f-receptora', 'After conjugation the <b>recipient cell</b>, which lacked the fertility (F) plasmid, holds its own copy, so it becomes a {{c1::donor}} that can pass the plasmid on',
    'A-aula', A_, 'receptora vira doadora', 37, "lâminas 37 e 38; RESUMO P1 p. 19",
    extra='Only one strand crosses the pilus, and both cells rebuild the complementary strand.' + IMG('s37'), itens=['L37', 'L38', 'M6'], lacuna=LAC_),
 sh(1791576677366, 'azul', A_, 'conjugação pelo pilus sexual', 38, "lâmina 38; simulado Q18 (NEBLI UC03 Microbiologia 26)", itens=['L38', 'M19']),
 au('mcclintock', 'In the 1950s Barbara {{c1::McClintock}} showed in <b>maize</b> that genes can move within the genome, an idea rejected until molecular biology confirmed it decades later',
    'R-detalhe', A_, 'McClintock', 39, "lâmina 39",
    extra='She received the Nobel Prize in 1983 for the discovery of transposable elements.', itens=['L39'], lacuna=LAC_),
 au('genoma-45', 'Transposon-derived sequences make up about {{c1::45}}% of the <b>human genome</b>, far more than the 1 to 1.5% that codes for protein',
    'R-detalhe', A_, 'transposons no genoma humano', 40, "lâmina 40; RESUMO P1 p. 20",
    extra='Most are inactive remnants that can no longer jump.', itens=['L40', 'M8'], lacuna=LAC_),
 ak('jumping', 1500740499801, 'V-hy', A_, 'transposon salta', 40, "lâmina 40; simulado Q18", itens=['L40', 'M19']),
 ak('resistencia-transposicao', 1500740845951, 'A-aula', A_, 'transposição espalha resistência', 41, "lâmina 41", itens=['L41']),
 sh(1791730472583, 'azul', A_, 'transposon composto com duas IS', 40, "lâmina 40; RESUMO P1 p. 20 (NEBLI UC03 Microbiologia 34)", itens=['L40', 'M8']),
 sh(1791730472958, 'azul', A_, 'Tn3: ampicilina', 41, "lâmina 41 (NEBLI UC03 Microbiologia 34)", itens=['L41']),
 sh(1791730473084, 'rosa', A_, 'Tn5: canamicina', 41, "lâmina 41 (NEBLI UC03 Microbiologia 34)", itens=['L41']),
 sh(1791730473335, 'azul', A_, 'transposon pula para plasmídeo e é conjugado', 41, "lâmina 41 (NEBLI UC03 Microbiologia 34)", itens=['L41']),
 sh(1791730472458, 'verde', A_, 'transposase e repetições invertidas', 42, "lâminas 42 e 43; Liao p. 12 (NEBLI UC03 Microbiologia 34)", itens=['L42', 'L43', 'M29', 'M8']),
 au('repeticoes-diretas', 'A transposon enters a <b>staggered cut</b> at the target site, and filling the single-stranded gaps on both sides creates short {{c1::direct repeats}} of the target sequence',
    'A-aula', A_, 'repetições diretas do alvo', 42, "lâmina 42",
    extra='Each end of the transposon itself carries inverted repeats, which the transposase recognizes.' + IMG('s42'), itens=['L42'], lacuna=LAC_),
 au('retro', 'DNA transposons are cut out and pasted elsewhere, whereas <b>retrotransposons</b> are copied through an RNA intermediate turned back into DNA by {{c1::reverse transcriptase}}, so they multiply',
    'A-aula', A_, 'corta e cola × copia e cola', 43, "lâmina 43; RESUMO P1 p. 20; Zaha cap. 9",
    extra='Landing inside a gene, either kind can disrupt it and cause a mutation.' + IMG('s43'), itens=['L43', 'M8', 'M34'], lacuna=LAC_),
 ak('litico', 1500739563441, 'A-aula', A_, 'ciclo lítico', 44, "lâminas 44 e 45; RESUMO P1 p. 19", itens=['L44', 'L45', 'M7']),
 sh(1791730474857, 'verde', A_, 'ciclo lisogênico', 45, "lâmina 45; Exercícios II p. 3; Liao p. 13 (NEBLI UC03 Microbiologia 34)", itens=['L45', 'M13', 'M30']),
 au('lambda-att', 'Phage λ always integrates next to the E. coli <b>gal</b> genes because its integrase recombines the phage attP site with the bacterial {{c1::attB}} site',
    'V-prova', A_, 'λ: attP × attB', 46, "lâminas 46, 47 e 48; simulado Q18; Liao p. 13; Zaha cap. 8",
    extra='Leaving the chromosome needs a second protein, an excisionase, working with the integrase.' + IMG('s48'), itens=['L46', 'L47', 'L48', 'M30', 'M32', 'M19'], lacuna=LAC_),
 au('imunidade', 'A λ <b>prophage</b> keeps its own lytic genes repressed, and the same repressor blocks a new infection by the same phage: lysogenic {{c1::immunity}}',
    'A-aula', A_, 'imunidade do profago', 45, "Exercícios II p. 3",
    extra='The prophage is copied with the bacterial chromosome at every division.', itens=['M13'], lacuna=LAC_),
 au('profago-uv', '<b>UV damage</b> to the host DNA activates {{c1::RecA}}, which promotes cleavage of the λ repressor, so the prophage leaves the chromosome and the phage turns lytic',
    'A-aula', A_, 'UV induz o profago', 49, "lâmina 49",
    extra='The phage escapes a cell whose DNA is failing.<br>The same RecA signal switches on the SOS response.', itens=['L49'], lacuna=LAC_),
 au('sitio-especifico', '<b>Homologous recombination</b> needs long matching sequences found by RecA, whereas {{c1::site-specific}} recombination joins short specific sequences through a recombinase, as in phage λ integration',
    'A-aula', A_, 'homóloga × sítio-específica', 47, "Zaha cap. 8; RESUMO P1 p. 17",
    extra='Site-specific recombination needs no extensive homology.', itens=['M33', 'M5'], lacuna=LAC_),
 au('tipos-mutacao', "<div data-nebli-organizacao=\"true\"><b>Mutations</b> change the base sequence in three ways:<br><br>One base is swapped for another: {{c1::substitution}}<br>One or more bases are lost: {{c1::deletion}}<br>Bases are added to the new copy: {{c1::insertion}}</div>",
    'V-pilar', A_, 'três tipos de mutação', 2, "lâmina 2; simulado Q3 (falta do revisor)", extra="Sickle cell anemia is a substitution, GAG to GTG, that swaps glutamate for valine.<br>A one-base deletion or insertion shifts the reading frame.", itens=['L2', 'M15'], organizador=True, lacuna=LAC_),
 au('transposon-passivo', "Unlike a plasmid, a <b>transposon</b> has no {{c1::origin of replication}} of its own, so it is copied passively whenever the DNA it sits in is replicated",
    'A-aula', A_, 'transposon sem origem própria', 40, "lâmina 40; simulado Q18; RESUMO P1 p. 20 (falta do revisor)", extra="Plasmids are replicons because they carry their own origin.<br>Slide 40 calls transposons the simplest molecular parasites.", itens=['L40', 'M19', 'M8'], lacuna=LAC_),
 au('genes-liticos', "<div data-nebli-organizacao=\"true\"><b>Phage lytic cycle</b>, what each gene group codes:<br><br>Early genes: {{c1::regulatory}} proteins<br>Intermediate genes: phage DNA {{c1::replication}} proteins<br>Late genes: {{c1::capsid}} proteins and cell lysis</div>",
    'A-aula', A_, 'genes iniciais, intermediários e tardios', 44, "RESUMO P1 p. 19; Exercícios II p. 2-3 (falta do revisor)", extra="Each group switches on the next, so the cycle runs one way until the cell lyses.<br>The host machinery transcribes the early genes right after the phage genome enters.", itens=['M7', 'L44'], organizador=True, lacuna=LAC_),
 au('tres-reparos', "<div data-nebli-organizacao=\"true\"><b>DNA repair</b> works in three main ways:<br><br>Photolyase and the O6-methylguanine methyltransferase: {{c1::direct reversal}}<br>UvrABC excinuclease and DNA glycosylases: {{c1::excision}} repair<br>RecA-driven recombination and end joining: {{c1::double-strand break}} repair</div>",
    'V-pilar', A_, 'três grandes mecanismos de reparo', 28, "simulado Q12; Zaha cap. 7 (falta do revisor)", extra="Direct reversal undoes the lesion in place without cutting the DNA.<br>Excision cuts out the damage and refills the gap from the intact strand.<br>Double-strand breaks have no intact partner strand, so they need recombination or end joining.", itens=['M17', 'M31'], organizador=True, lacuna=LAC_),
 au('mal-pareamento', "In E. coli, <b>mismatch repair</b> proteins travel along the DNA behind the replication fork and cut out wrong nucleotides from the {{c1::newly synthesized}} strand",
    'A-aula', A_, 'reparo de mal pareamento na fita nova', 6, "RESUMO P1 p. 16; Zaha cap. 7 (falta do revisor)", extra="The older strand is the template, so the information to correct the error is still in the DNA.<br>In E. coli the new strand is not yet methylated at GATC sites, which marks it for cutting.", itens=['M2', 'M31'], lacuna=LAC_),
 au('silenciamento', "Genomes limit the mutations caused by <b>transposition</b> by silencing transposable elements through histone modification, RNA interference and {{c1::DNA methylation}}",
    'R-detalhe', A_, 'silenciamento de transposons', 43, "Zaha cap. 9 (falta do revisor)", extra="Methylation and histone marks keep the element's DNA closed, so no transposase or reverse transcriptase is made.<br>RNA interference degrades the transcripts that escape.", itens=['M34'], lacuna=LAC_),
 ak('uv-carcinogenese', 1496159950271, 'A-aula', A_, 'radiação não ionizante forma dímeros', 23, "lâmina 23 (falta do revisor)", itens=['L23', 'L15']),
 # 20/11 — revisão profunda (F-20261120-CLAUDE-11): faltas da auditoria das fontes, cópias vivas e AnKing primeiro
 ak('rp-silenciosa', 1467771968226, 'R-detalhe', A_, 'mutação silenciosa', 3, "lâmina 3 (revisão profunda 20/11)", itens=['L3']),
 ak('rp-deslize-insercao', 1547940537506, 'R-detalhe', A_, 'deslize na fita nova: inserção', 5, "lâminas 4-5; Zaha p. 136 (revisão profunda 20/11)", itens=['L5', 'L4']),
 ak('rp-deslize-delecao', 1547940439819, 'R-detalhe', A_, 'deslize na fita-molde: deleção', 5, "lâminas 4-5; Zaha p. 136 (revisão profunda 20/11)", itens=['L5', 'L4']),
 ak('rp-depurinacao', 1547940805273, 'A-aula', A_, 'depurinação espontânea', 9, "lâmina 9; Alberts p. 267-268; PAE Ex.3 Q1 (revisão profunda 20/11)", itens=['L9', 'RP1']),
 ak('rp-5mc-timina', 1548203728170, 'A-aula', A_, '5-metilcitosina desaminada vira timina', 9, "lâmina 9; Alberts p. 267-268 (revisão profunda 20/11)", itens=['L9', 'RP1']),
 sh(1792117369568, 'azul', A_, 'radicais livres oxidam o DNA', 9, "PAE Ex.3 Q1 (NEBLI UC03; revisão profunda 20/11)", itens=['RP1']),
 sh(1792238914224, 'azul', A_, 'radiação ionizante lesa o DNA', 9, "PAE Ex.3 Q1 (NEBLI UC03; revisão profunda 20/11)", itens=['RP1']),
 au('rp-hipoxantina', '<b>Deamination of adenine</b> gives {{c1::hypoxanthine}}, a base that pairs with <u>cytosine</u> instead of thymine',
    'R-detalhe', A_, 'adenina desaminada vira hipoxantina', 11, "lâmina 11; Zaha p. 138; Alberts p. 272 (revisão profunda 20/11)",
    extra='<b>Em português</b><br>hypoxanthine = hipoxantina<br><br>At the next replication an A-T pair becomes G-C', itens=['L11'], lacuna=LAC_),
 sh(1792241906173, 'azul', A_, 'glicosilase cria o sítio AP', 14, "PAE Ex.3 Q4; simulado Q14 (NEBLI; revisão profunda 20/11)", itens=['RP2', 'M18']),
 ak('rp-ap-endonuclease', 1467819801792, 'A-aula', A_, 'AP-endonuclease corta 5\' do sítio AP', 14, "Alberts p. 269; Zaha p. 148; PAE Ex.3 Q4 (revisão profunda 20/11)", itens=['RP2', 'M18']),
 ak('rp-ap-liase', 1467819810778, 'R-detalhe', A_, 'liase corta 3\' do sítio AP', 14, "Alberts p. 269 (revisão profunda 20/11)", itens=['RP2']),
 ak('rp-ner-ber', 1554351978294, 'A-aula', A_, 'NER para lesão que deforma a hélice', 14, "Alberts p. 269-270 (revisão profunda 20/11)", itens=['M18'], origin=M_,
    fields_override={'Extra': '<div>A cut-and-patch process. Excision Endonuclease<br><br><u>Thymine dimers</u> → 2 thymines accidentally covalently bonding together, caused by <u>UV radiation in sunlight</u> and <u>smoking</u>.</div><br><div>Different for deamination of cytosine, which leads to a base repair. This a deletion of a whole nucleotide.&nbsp;</div>Thymine dimers come from UV light. Bulky adducts from tobacco smoke are also repaired by NER, but they are not dimers<br><br><div><img style="width:100%;max-width:700px;height:auto" src="03aded2ea37428c3969cac824d951437.png"></div>'}),
 ak('rp-ber-ner', 1554352281811, 'A-aula', A_, 'BER para lesão que não deforma', 14, "Alberts p. 269-270 (revisão profunda 20/11)", itens=['M18'], origin=M_,
    fields_override={'Text': '<div>{{c1::Base excision repair::... repair}} fixes {{c2::nondeforming lesions::type of lesions}}&nbsp;of the DNA helix such as {{c3::cytosine deamination}}&nbsp;by {{c3::removing the base}}, leaving an apurinic/apyrimidinic (AP) site.</div>'}),
 ak('rp-mmr-metilacao', 1467682225986, 'V-pilar', A_, 'MMR distingue a fita nova pela metilação', 16, "Zaha p. 146-147; Lehninger p. 1029; PAE Ex.3 Q6 (revisão profunda 20/11)", itens=['M2', 'M31', 'RP3'],
    fields_override={'Extra': 'In E. coli the methylated base is adenine in GATC sites, and right after the fork passes only the template strand is methylated<br><br>Template strand <b>cytosine</b> and <b>adenine</b> are methylated for this very purpose'}),
 au('rp-uvr-papeis', ORG('<b>E. coli excision repair</b>:<br><br><u>Scans, then leaves</u>: {{c1::UvrA}}<br><u>Removes the cut piece</u>: {{c1::UvrD}}'),
    'A-aula', A_, 'papel de cada proteína Uvr', 19, "lâminas 18-20; Zaha p. 149-150 (revisão profunda 20/11)",
    extra='<b>Em português</b><br>excision repair = reparo por excisão<br><br>Uvr stands for UV resistance<br>UvrB stays on the DNA and UvrC joins it for the two cuts<br>DNA polymerase I then refills the gap',
    itens=['M9', 'M10', 'L19'], organizador=True, lacuna=LAC_),
 au('rp-recomb-pos-rep', 'In E. coli, the <b>gap</b> left when the polymerase skips a thymine dimer is repaired by {{c1::RecA}}, which <u>pairs it with an intact copy</u> and swaps strands',
    'A-aula', A_, 'reparo por recombinação pós-replicação', 21, "Zaha p. 153-154; Liao p. 9 (revisão profunda 20/11)",
    extra='<b>Em português</b><br>postreplication repair = reparo pós-replicação<br><br>Used when excision repair has no intact opposite strand to copy',
    itens=['M26', 'L21'], lacuna=LAC_),
 au('rp-dsb-molde', ORG('<b>Double-strand break repair</b>:<br><br><u>Sister chromatid</u>: {{c1::homologous recombination}}<br><u>No template</u>: {{c1::nonhomologous end joining}}'),
    'A-aula', A_, 'recombinação homóloga × junção de extremidades', 23, "Alberts p. 273-275; Zaha p. 156-158; simulado Q15 (revisão profunda 20/11)",
    extra='<b>Em português</b><br>homologous recombination = recombinação homóloga<br>nonhomologous end joining = união de extremidades não homólogas<br><br>A break in both strands leaves no intact strand to copy<br>Recombination restores the sequence, end joining often loses a few nucleotides',
    itens=['M18', 'L23'], organizador=True, lacuna=LAC_),
 sh(1792241904246, 'azul', A_, 'recombinação homóloga usa a cromátide-irmã', 23, "simulado Q15 (NEBLI; revisão profunda 20/11)", itens=['M18']),
 sh(1792786398382, 'azul', A_, 'NHEJ junta pontas com perda', 23, "simulado Q15 (NEBLI; revisão profunda 20/11)", itens=['M18']),
 sh(1792241904671, 'azul', A_, 'quebra dupla de fita', 23, "simulado Q15 (NEBLI; revisão profunda 20/11)", itens=['M18']),
 sh(1795205209626, 'azul', A_, 'Lynch: defeito herdado do reparo de pareamento', 16, "PAE Ex.3 Q7 (NEBLI UC03; revisão profunda 20/11)", itens=['RP4']),
 sh(1795185236707, 'azul', A_, 'dois acertos', 16, "PAE Ex.3 Q7 (NEBLI UC03; revisão profunda 20/11)", itens=['RP4']),
 sh(1795185235447, 'azul', A_, 'BRCA1/2 e recombinação homóloga', 23, "PAE Ex.3 Q7 (NEBLI UC03; revisão profunda 20/11)", itens=['RP4']),
 au('rp-ames', 'In the <b>Ames test</b>, a mutagen <u>reverses</u> the defect of a Salmonella strain that cannot make {{c1::histidine}}, so it grows without it',
    'A-aula', A_, 'teste de Ames', 27, "Lehninger p. 1027-1028; Alberts p. 1128; PAE Ex.3 Q8 (revisão profunda 20/11)",
    extra='<b>Em português</b><br>histidine = histidina<br><br>Rat liver extract is added because many chemicals turn mutagenic only after being metabolized<br>Most carcinogens score as mutagens',
    itens=['RP5'], lacuna=LAC_),
 sh(1791730475735, 'rosa', A_, 'conjugação normal transfere só o plasmídeo', 37, "lâmina 37 (NEBLI; revisão profunda 20/11)", itens=['L37']),
 sh(1791743759736, 'rosa', A_, 'Hfr transfere o cromossomo', 37, "lâmina 37 (NEBLI; revisão profunda 20/11)", itens=['L37']),
]

for _k, (_f, _v) in _json.loads((HERE / "etapas" / "correcoes-revisor.json").read_text()).items():  # correções do revisor único, texto pronto
    _c = next(c for c in CARDS if c["key"] == _k)
    _c["text"], _c["extra"] = _f, _v

finalizar(CARDS, HERE, BUSCA)

# sem figura repetida: cada figura do acervo num card só (preenchido após o build, se houver repetição)
STRIP_IMG = {'rp-silenciosa': ['ed1155779fa9c89d2c8b3d4c248072fc.png']}
REESCRITA_MOTIVOS_RP = {'rp-silenciosa': {'Extra': 'figura retirada: traduzia UCG como Ala e CAG como Glu (Lehninger, tabela do código) e tinha marca de site dentro (revisão profunda 20/11)'}, 'rp-mmr-metilacao': {'Extra': 'linha acrescentada acima da figura: em E. coli a base metilada é a adenina de GATC (Zaha p. 147; revisão profunda 20/11)'}, 'rp-ner-ber': {'Extra': 'linha acrescentada acima da figura corrigindo o Extra original: fumo dá adutos volumosos, não dímeros de timina (Alberts p. 270; revisão profunda 20/11)'}, 'rp-ber-ner': {'Text': 'lacuna reduzida a removing the base; o sítio AP fica visível (MODELOS-AUTORAL B4; revisão profunda 20/11)'}}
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
DUPLICACAO = {"silenciamento": "ganho: metilação marca a fita-molde no reparo de pareamento; silenciamento cobra a metilação que cala transposons", "profago-uv": "ganho: o dano por UV induz a saída do profago; litico define o ciclo"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"u2bm01-s4.png": "lâmina 4: alelo normal e deleção de uma base mudando Glu His Leu Trp Gly para Glu His His Gly Glu", "u2bm01-s16.png": "lâmina 16: UV-A até a derme e UV-B na epiderme", "u2bm01-s21.png": "lâmina 21: excinuclease humana, helicase retirando 29-mer, polimerase e ligase", "u2bm01-s28.png": "lâmina 28: timinas adjacentes formando dímero de ciclobutano e fotoproduto 6-4", "u2bm01-s29.png": "lâmina 29: fotoliase liga-se ao dímero, absorve luz azul, cliva as ligações e se libera", "u2bm01-s31.png": "lâmina 31: metiltransferase leva o metil da O6-metilguanina para sua cisteína e fica inativa", "u2bm01-s37.png": "lâmina 37: conjugação, F+ passa uma fita do fator F à F- e as duas viram F+", "u2bm01-s42.png": "lâmina 42: transposon com repetições invertidas entra em corte escalonado e gera repetições diretas do alvo (molduras vermelhas do slide apagadas)", "u2bm01-s43.png": "lâmina 43: transposase recorta o transposon e o insere em novo local, interrompendo um gene", "u2bm01-s48.png": "lâmina 48: λ circular com attP recombinando com attB entre gal e bio, profago integrado"}
REVISAO = {}
_V = [c["key"] for c in CARDS if c["kind"] != "compartilhado" and str(c.get("motivo", "")).split(":")[0] in ("V-pilar", "V-prova", "V-hy")]
ESCOPO = {"objetivo": "por que o DNA muda, como a célula repara e como o DNA móvel muda genomas", "centrais": [["núcleo: tipos e causas de mutação, UV e reparos, SOS, DNA móvel"] + _V], "exemplos": ["anemia falciforme", "xeroderma pigmentoso"], "outras_aulas": ["replicação e tradução (UC01)", "genética bacteriana e antibióticos (UC03)", "DNA recombinante (UC02)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
