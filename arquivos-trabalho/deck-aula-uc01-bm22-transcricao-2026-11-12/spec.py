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
RUN_ID = "uc01-bm22-20261112a"
SHORT = "bm22"
LESSON = "2026-uc01-biologia-molecular-22-transcricao"
DECK = "NEBLI::UC01::P3::Biologia Molecular::22 Transcrição"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 12/11/2026"
MEDIA = {f"bm22-s{n}.png": f"img/bm22-s{n}.png" for n in (2, 4, 10, 14, 15, 21, 25, 26, 28, 30, 33, 37, 38, 41, 42)}
IMG = lambda n: f'<img src="bm22-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (12/11/2026): seções de recurso do AnKing (busca/secoes: B&B Transcription, Bootcamp Transcription/Organization of a gene, OME Transcription); "
         "palavra-chave em AnKing e Referências Externas (busca/anking.txt); significado em todos os acervos, inclusive NEBLI vivo (busca/semantica.jsonl). ")
EXCLUIDOS = [
 (1467927124490, "laço: o card diz que se forma em splicing alternativo (impreciso); splicing-ordem e laco-ligacao cobrem"),
 (1467927060428, "hnRNA: lacuna de 4 palavras; coberto pelo organizador gene → mRNA"),
 (1520276690428, "exemplos de splicing alternativo: mesma resposta do 1467927153960; α-tropomiosina vai no verso dele"),
 (1467833411276, "procarioto sem íntrons: coberto pela associada 1794532898263 (BM20)"),
 (1467927114300, "snRNPs: o card chama o splicing comum de 'alternativo'; autoral snrnps"),
 (1467927088995, "splicing de íntrons: coberto pela associada 1794532898263 e pelo organizador de processamento"),
 (1467927065057, "mRNA = hnRNA processado: coberto pelo organizador gene → mRNA"),
 (1467833647804, "cap e início da tradução: é da aula 23"),
]
FORA_DO_RECORTE = []
A_ = "A-bm22"
LAC_ = ("busquei em AnKing e AnKing-MCAT (palavra: RNA polymerase, sigma factor, promoter, TATA, Pribnow, rho, termination, hairpin, 7-methylguanosine, poly-A, AAUAAA, splicing, spliceosome, snRNP, lariat, intron, exon, "
        "alternative splicing, template/coding strand, hnRNA, Monod, amanitin), nas seções B&B/Bootcamp/OME de transcrição, nos acervos externos e no NEBLI vivo por significado; nenhum card cobra esta relação do item")

CARDS = [
 # B1
 au('regulacao', 'Transcription, the synthesis of any RNA from a DNA template, is the main step at which <b>gene expression</b> is {{c1::regulated}}', 'V-pilar', A_, 'transcrição e regulação', 1, "lâminas 1 e 3",
    extra='RNA polymerase is the key enzyme of the transcription complex.', itens=['L1', 'L3', 'T1'], lacuna=LAC_),
 au('acoplado', 'In <b>bacteria</b>, ribosomes start translating an mRNA while RNA polymerase is still {{c1::transcribing}} it', 'A-aula', A_, 'transcrição e tradução acopladas', 2, "lâmina 2",
    extra='There is no nucleus to separate the two processes.<br><br>' + IMG(2), itens=['L2'], lacuna=LAC_),
 sh(1792786396137, 'azul', A_, 'núcleo separa transcrição e tradução', 5, "lâmina 5; resumo P2 p45 (NEBLI UC03 54)", itens=['L5', 'R2', 'R2b']),
 au('jacob-monod', 'The existence of <b>mRNA</b> was first proposed in 1961 by {{c1::Jacob and Monod}}', 'R-detalhe', A_, 'Jacob e Monod', 6, "lâmina 6",
    extra='They predicted it would mirror DNA base composition, vary in size, bind ribosomes and be made and degraded fast.', itens=['L6'], lacuna=LAC_),
 # B2
 au('subunidades', ORG('<b>Bacterial RNA polymerase</b> subunits (α2ββ\'σ):<br><br>- binds regulatory sequences: {{c1::α}}<br>- forms the phosphodiester bonds: {{c1::β}}<br>- binds the DNA template: {{c1::β\'}}<br>- recognizes the promoter and starts synthesis: {{c1::σ}}'), 'V-pilar', A_, 'subunidades da RNA pol bacteriana', 7, "lâmina 7; Exercícios 6 q2",
    extra='The core without σ can elongate but cannot find promoters; σ leaves after initiation.<br>Bacteria have one RNA polymerase (~500 kDa); eukaryotes have three.', itens=['L7', 'E6-2'], organizador=True, lacuna=LAC_,
    duplicacao_ok="ganho: organizador das quatro subunidades da lâmina 7; a associada do σ só dá o σ"),
 sh(1792082056911, 'azul', A_, 'RNA pol I faz rRNA', 7, "lâmina 7 (NEBLI UC03 46)", itens=['L7']),
 sh(1792082056485, 'azul', A_, 'RNA pol II faz mRNA', 7, "lâmina 7 (NEBLI UC03 46)", itens=['L7']),
 sh(1792082057314, 'azul', A_, 'RNA pol III faz tRNA', 7, "lâmina 7 (NEBLI UC03 46)", itens=['L7']),
 au('promotores-ecoli', 'In <b>E. coli</b>, RNA polymerase searches about {{c1::2,000}} promoter sites and briefly unwinds the DNA at each start', 'R-detalhe', A_, 'funções da RNA pol', 8, "lâminas 8 e 9",
    extra='One polymerase makes each transcript from start to finish and stops at the termination signal.', itens=['L8', 'L9'], lacuna=LAC_),
 au('reacao', '<b>RNA polymerase</b> reads the template strand 3\'→5\' and adds each ribonucleoside triphosphate to the RNA {{c1::3\'-OH}}, so RNA grows 5\'→3\'', 'V-pilar', A_, 'reação da RNA pol', 10, "lâminas 9 e 10; exercício 14",
    extra='Each incoming NTP pairs with the template base and pyrophosphate is released.<br><br>' + IMG(10), itens=['L10', 'L9', 'E1-14'], lacuna=LAC_),
 sh(1794534570706, 'azul', A_, 'RNA pol sem primer', 10, "q-0108 (NEBLI UC01 21)", itens=['Q0108', 'R5']),
 sh(1794534572283, 'azul', A_, 'RNA pol sem revisão', 20, "lâmina 20; q-0108 (NEBLI UC01 21)", itens=['L20', 'Q0108']),
 ak('primer-promoter', 1467833327674, 'A-aula', A_, 'primer × promotor', 12, "q-0108 b", itens=['Q0108', 'R5']),
 ak('fita-molde', 1467833332774, 'V-pilar', A_, 'fita molde', 10, "exercício 13; resumo P3 p15", itens=['E1-13', 'R1', 'E1-14']),
 ak('fita-codificadora', 1467833342686, 'V-pilar', A_, 'fita codificadora', 10, "exercício 13; resumo P3 p15", itens=['E1-13', 'R1']),
 # B3
 au('ciclo', ORG('<b>Bacterial transcription start</b>, in order:<br><br>- polymerase with σ sits on the promoter: {{c1::binary}} complex<br>- the helix opens over about {{c1::17}} bases<br>- the first phosphodiester bond forms: {{c1::ternary}} complex'), 'V-pilar', A_, 'iniciação em ordem', 18, "lâminas 4, 11, 16, 17 e 18",
    extra='σ leaves soon after the first bonds form.', itens=['L16', 'L17', 'L18', 'BL3'], organizador=True, lacuna=LAC_),
 sh(1791664587819, 'verde', A_, 'σ reconhece −10 e −35', 13, "lâminas 13 e 17; q-0108 c (NEBLI UC03 29)", itens=['L13', 'L17', 'Q0108', 'E6-2']),
 sh(1791664587395, 'verde', A_, 'consenso TTGACA e TATAAT', 13, "lâminas 13–15 (NEBLI UC03 29)", itens=['L13', 'L14', 'L15']),
 sh(1791664577875, 'rosa', A_, 'posições negativas antes do +1', 14, "lâmina 14 (NEBLI UC03 29)", itens=['L14']),
 sh(1791627548153, 'azul', A_, 'promotor eucariótico TATA e CAAT', 13, "lâminas 13 e 14; Exercícios 6 q4 (NEBLI UC03 46)", itens=['L13', 'L14', 'E6-4']),
 sh(1792788314702, 'azul', A_, 'σ × fatores gerais', 13, "Exercícios 6 q4 (NEBLI UC03 46)", itens=['E6-4']),
 sh(1791627547602, 'azul', A_, 'RNA pol II e fatores gerais no promotor', 12, "lâmina 12; Exercícios 6 q4 (NEBLI UC03 46)", itens=['L12', 'E6-4']),
 au('sigma-afinidade', 'Without <b>σ</b>, RNA polymerase binds any DNA loosely; σ raises its affinity for promoters about {{c1::1,000}}-fold', 'A-aula', A_, 'σ e afinidade', 16, "lâmina 16",
    extra='σ contacts −10 and −35 with its carboxyl end, while its central region holds the rest of the polymerase.', itens=['L16', 'L17'], lacuna=LAC_),
 au('forca-promotor', 'A <b>bacterial promoter</b> is stronger the closer its −10 and −35 boxes are to the {{c1::consensus}} sequence', 'A-aula', A_, 'força do promotor', 15, "lâmina 15; Exercícios 6 q1",
    extra='Real promoters vary; the consensus is the most common base at each position: TTGACA at −35, TATAAT at −10 (the lecture writes TATATT).<br><br>' + IMG(15), itens=['E6-1', 'L15', 'L14', 'L12'], lacuna=LAC_),
 au('sigma32', 'When <b>E. coli</b> is heated, heat-shock genes turn on because a different sigma factor, σ{{c1::32}}, takes the place of σ70', 'R-detalhe', A_, 'choque térmico e σ32', 16, "Exercícios 6 q3",
    extra='Each σ recognizes its own promoter sequences, so swapping σ switches a whole set of genes.', itens=['E6-3'], lacuna=LAC_),
 # B4
 au('hibrido', 'During elongation, the new RNA pairs with the template in a short <b>RNA-DNA hybrid</b> of about {{c1::12}} base pairs', 'A-aula', A_, 'híbrido curto', 19, "lâmina 19; exercício 14",
    extra='The hybrid turns with each addition, keeping the RNA 3\'-OH in the active site.<br>Behind it, the DNA helix closes again.', itens=['L19', 'E1-14'], lacuna=LAC_),
 au('supercoil-rna', 'A moving <b>RNA polymerase</b> overwinds the DNA {{c1::ahead}} of it and underwinds it behind, and topoisomerases relieve both', 'A-aula', A_, 'superenrolamento na transcrição', 21, "lâminas 19 e 21",
    extra=IMG(21), itens=['L21', 'L19'], lacuna=LAC_),
 au('fidelidade', '<b>RNA polymerase</b> adds about 50 nucleotides per second and, with no proofreading, makes about one error in {{c1::10,000}} bases', 'A-aula', A_, 'velocidade e erro da RNA pol', 20, "lâmina 20",
    extra='This is far less accurate than DNA replication, but RNA is short-lived, so errors are tolerated.', itens=['L20'], lacuna=LAC_),
 # B5
 au('terminacao', ORG('<b>Bacterial transcription termination</b>:<br><br>- GC-rich hairpin followed by a run of uracils: {{c1::rho-independent}}<br>- an ATP-driven protein chases the polymerase along the RNA: {{c1::rho-dependent}}'), 'V-pilar', A_, 'dois tipos de terminação', 22, "lâminas 22–25; Exercícios 6 q6",
    extra='The stop signal is as precise as the start signal.<br><br>' + IMG(25), itens=['L22', 'L23', 'L24', 'L25', 'E6-6'], organizador=True, contraste_complementar=True, lacuna=LAC_),
 sh(1792786395007, 'azul', A_, 'grampo GC termina', 23, "lâmina 23 (NEBLI UC03 54)", itens=['L23']),
 au('au-fraco', 'In rho-independent termination, the run of <b>A-U pairs</b> after the GC hairpin is the {{c1::weakest}} base pairing, so the RNA comes off the template', 'A-aula', A_, 'por que o trecho A-U solta o RNA', 23, "lâmina 23",
    extra='The polymerase stalls at the hairpin, the hybrid falls apart, the DNA helix re-forms and the enzyme is released.', itens=['L23'], lacuna=LAC_),
 au('rho-atp', 'The <b>rho factor</b> uses {{c1::ATP}} to travel along the new RNA until it reaches the paused polymerase and frees the transcript', 'A-aula', A_, 'rho usa ATP', 26, "lâminas 24–26",
    extra=IMG(26), itens=['L24', 'L25', 'L26'], lacuna=LAC_),
 # B6
 au('gene-mrna', ORG('<b>Eukaryotic gene to mRNA</b>:<br><br>- gene: promoter, exons, introns, poly(A) signal<br>- primary transcript: exons and introns, still unprocessed<br>- mature mRNA: 5\' {{c1::cap}}, joined exons, 3\' {{c1::poly(A) tail}}'), 'V-pilar', A_, 'gene → transcrito → mRNA', 28, "lâminas 27 e 28; q-0110, q-0306; Exercícios 7 q1",
    extra='The mature mRNA is monocistronic and leaves the nucleus for translation.<br><br>' + IMG(28), itens=['L27', 'L28', 'Q0110', 'Q0306', 'E7-1'], organizador=True, lacuna=LAC_),
 au('processamento', ORG('<b>Pre-mRNA processing</b> and who does it:<br><br>- 5\' cap: {{c1::guanylyl transferase}}<br>- 3\' tail: {{c1::poly(A) polymerase}}<br>- intron removal: {{c1::spliceosome}}'), 'V-pilar', A_, 'etapas e enzimas do processamento', 29, "q-0317, q-0392; prova P3 (gabarito); lâminas 29, 32, 35",
    extra='The cap guanine is then methylated at position 7.', itens=['Q0317', 'Q0392', 'R3', 'R4', 'AP1', 'MM1'], organizador=True, lacuna=LAC_),
 ak('cap5', 1467927076561, 'V-pilar', A_, 'cap 5\' de 7-metilguanosina', 29, "lâminas 29 e 31; Exercícios 7 q2", itens=['L29', 'L31', 'E7-2']),
 au('cap-ponte', 'The <b>5\' cap</b> joins a 7-methylguanosine to the first nucleotide of the transcript through an unusual {{c1::5\'-5\'}} triphosphate bridge', 'A-aula', A_, 'ponte 5\'-5\'', 30, "lâminas 30 e 31; Exercícios 7 q2",
    extra='This backward link protects the mRNA from 5\' exonucleases and is what ribosomes recognize.<br><br>' + IMG(30), itens=['L30', 'L31', 'E7-2'], lacuna=LAC_),
 ak('polya', 1467927083137, 'V-pilar', A_, 'cauda poli(A) 3\'', 32, "lâmina 32; Exercícios 7 q2", itens=['L32', 'E7-2']),
 ak('aauaaa', 1467927099760, 'A-aula', A_, 'sinal AAUAAA', 32, "lâminas 32 e 33", itens=['L32', 'L33'], extra_add=IMG(33)),
 ak('polya-semmolde', 1467927092663, 'R-detalhe', A_, 'poli(A) polimerase sem molde', 32, "lâmina 32", itens=['L32']),
 au('corte-polya', 'In eukaryotes, the <b>pre-mRNA</b> is cut 10 to 30 nucleotides {{c1::downstream}} of AAUAAA, and 100 to 200 adenines are then added', 'A-aula', A_, 'corte e cauda', 33, "lâminas 32 e 33; Exercícios 6 q6",
    extra='RNA polymerase keeps going past the cut, so this cleavage, not the polymerase, sets the 3\' end.<br>The tail aids stability, export and translation.<br><br>' + IMG(33), itens=['L33', 'L32', 'E6-6'], lacuna=LAC_),
 # B7
 sh(1794532898263, 'verde', A_, 'íntrons transcritos e removidos', 34, "lâmina 34 (NEBLI UC01 20)", itens=['L34']),
 au('snrnps', 'Introns are removed by the <b>spliceosome</b>, built from five {{c1::snRNPs}} (U1, U2, U4, U5 and U6), each a small uracil-rich nuclear RNA bound to proteins', 'A-aula', A_, 'snRNPs', 35, "lâminas 35 e 41; Alberts cap. 6",
    extra='snRNP = small nuclear ribonucleoprotein.<br>They assemble and leave in a cycle that spends ATP.<br><br>' + IMG(41), itens=['L35', 'L41', 'BL1'], lacuna=LAC_),
 au('gu-ag', 'In the <b>pre-mRNA</b>, an intron almost always begins with {{c1::GU}} and ends with {{c1::AG}}', 'V-pilar', A_, 'GU...AG', 36, "lâminas 36 e 37; Exercícios 7 q4",
    extra='A branch site 18 to 40 nucleotides before the 3\' end is also essential.<br>Splicing happens only in the nucleus.<br><br>' + IMG(37), itens=['L36', 'L37', 'E7-4'], lacuna=LAC_),
 ak('doador-aceptor', 1467927145086, 'A-aula', A_, 'sítio doador e aceptor', 36, "lâmina 36", itens=['L36']),
 au('splicing-ordem', ORG('<b>Splicing</b>, in order:<br><br>- U1 pairs with the 5\' splice site and U2 with the {{c1::branch point}}<br>- the branch-point adenosine attacks the 5\' end of the intron: {{c1::lariat}}<br>- exon 1\'s free 3\'-OH attacks the 3\' splice site, joining the exons'), 'V-pilar', A_, 'splicing em ordem', 38, "lâminas 35, 38 e 40; Exercícios 7 q4",
    extra='Two transesterifications move phosphates from one sugar to another.<br><br>' + IMG(38), itens=['L38', 'L40', 'L35', 'E7-4'], organizador=True, lacuna=LAC_,
    duplicacao_ok="ganho: sequência do splicing; o AnKing do laço só nomeia o intermediário"),
 au('laco-ligacao', 'In the <b>lariat</b>, the 5\'-G of the intron is joined to the 2\'-OH of the branch-point {{c1::adenosine}}', 'A-aula', A_, 'ligação 2\'-5\' do laço', 39, "lâmina 39",
    extra='The 2\'-5\' bond is soon cut and the intron degraded in the nucleus.', itens=['L39'], lacuna=LAC_),
 au('ribozima', 'The bond exchanges of <b>splicing</b> are catalyzed by the snRNAs themselves, so the spliceosome works as a {{c1::ribozyme}}', 'A-aula', A_, 'catálise por RNA', 40, "lâmina 40; Alberts cap. 6",
    extra='U1 binds the 5\' site, U2 the branch point and U5 the 3\' site, bringing the two ends together.', itens=['L40', 'BL1'], lacuna=LAC_),
 au('precisao', '<b>Splicing</b> must be exact to the nucleotide, because one extra or missing base would shift the {{c1::reading frame}}', 'A-aula', A_, 'por que o splicing é exato', 36, "Exercícios 7 q3",
    extra='Introns are transcribed but never translated.', itens=['E7-3'], lacuna=LAC_),
 ak('alternativo', 1467927153960, 'V-pilar', A_, 'splicing alternativo', 42, "lâmina 42; Exercícios 7 q5; Alberts", itens=['L42', 'E7-5', 'BL2'],
    extra_add='α-tropomyosin differs between striated and smooth muscle.'),
 au('pula-exon', 'If a mutation destroys a <b>3\' splice site</b>, the spliceosome joins to the next one, so the exon in between is {{c1::skipped}}', 'A-aula', A_, 'mutação de sítio de splicing', 42, "Exercícios 7 q6; lâmina 42",
    extra='Splice sites are read in pairs, so losing one changes which exons end up joined.', itens=['E7-6', 'L42'], lacuna=LAC_),
]
REESCRITA_MOTIVOS = {**{c["key"]: dict(_SH) for c in CARDS if c["kind"] == "compartilhado"}, **{c["key"]: {"Extra": _MOT} for c in CARDS if c["kind"] == "text"}, **{k: {"Extra": _MOT, "Text": "negrito/sublinhado tirado de dentro da lacuna (MODELOS-AUTORAL C1); texto igual"} for k in ("primer-promoter", "cap5", "polya")}}

CARDS += [
 au('fases', '<div data-nebli-organizacao="true"><b>RNA synthesis</b> has three phases:<br><br>- opening the helix and joining the first two NTPs: {{c1::initiation}}<br>- adding NTPs 5\'→3\' with a short RNA-DNA hybrid: {{c1::elongation}}<br>- releasing the polymerase and the finished RNA: {{c1::termination}}</div>', 'V-pilar', A_, 'fases', 4, 'lâminas 4 e 11', extra='Initiation needs a promoter and termination needs a stop signal.<br><br><img src="bm22-s4.png" style="width:100%;max-width:700px;height:auto">', itens=['L4', 'L11'], organizador=True, lacuna=LAC_),
 au('holoenzima', "In <b>E. coli</b>, the core RNA polymerase (α2ββ'ω) can make RNA but needs <b>σ</b> to start at a promoter; core plus σ is the {{c1::holoenzyme}}", 'A-aula', A_, 'holoenzima', 7, 'Exercícios 6 q2', extra='σ leaves after initiation, so the core alone does the elongation.<br>No polymerase subunit stops transcription; termination uses a hairpin or the rho protein.', itens=['E6-2'], lacuna=LAC_),
 au('alt-tipos', '<div data-nebli-organizacao="true"><b>Alternative splicing</b> can:<br><br>- remove a whole exon: {{c1::exon skipping}}<br>- shift the 5\' or 3\' splice site: {{c1::alternative splice site}}<br>- keep an intron in the mRNA: {{c1::intron retention}}<br>- use one of two exons, never both: {{c1::mutually exclusive}} exons</div>', 'A-aula', A_, 'alt-tipos', 42, 'lâmina 42', extra='Each mode gives a different protein from the same gene.<br><br><img src="bm22-s42.png" style="width:100%;max-width:700px;height:auto">', itens=['L42'], organizador=True, duplicacao_ok="ganho: organizador do conjunto da lâmina; os avulsos ensinam cada caso", lacuna=LAC_),
 au('ynyray', "The intron <b>branch site</b> follows the consensus {{c1::YNYRAY}}, and its A makes the 2'-5' link of the lariat", 'R-detalhe', A_, 'ynyray', 39, 'lâmina 39', extra="Y = pyrimidine (C or U), R = purine (A or G), N = any base.<br>The branch site lies 18 to 40 nucleotides before the 3' splice site.", itens=['L39'], lacuna=LAC_),
 au('fatores-splicing', '<b>Neurons and glia</b> make different mRNAs from one gene because cell-specific {{c1::splicing factors}} steer the spliceosome toward different splice sites', 'A-aula', A_, 'fatores-splicing', 42, 'Exercícios 7 q5', extra='Same DNA and same pre-mRNA, but each cell type has its own regulatory proteins.<br>The Alzheimer gene mRNA is 2,400 nucleotides in neurons and 2,900 in glia.', itens=['E7-5'], lacuna=LAC_),
 au('ler-molde', "The <b>template strand</b> 3'-TACG-5' is transcribed into the mRNA 5'-{{c1::AUGC}}-3'", 'A-aula', A_, 'ler-molde', 10, 'Exercícios 1 q13–q14', extra='The mRNA is complementary and antiparallel to the template, with U in place of T.<br>So it has the same sequence as the coding strand.', itens=['E1-13', 'E1-14'], lacuna=LAC_),
 au('promotor-euk', '<div data-nebli-organizacao="true"><b>Eukaryotic promoter</b> boxes, from far to near the start site:<br><br>- CAAT box: {{c1::−110}}<br>- GC box: {{c1::−40}}<br>- TATA box: {{c1::−25}}</div>', 'A-aula', A_, 'promotor eucariótico', 14, 'lâminas 13 e 14; Exercícios 6 q4', extra='+1 is the start site; the TATA box is the main promoter region.<br>Bacteria use −35 and −10 instead.<br><br>' + IMG(14), itens=['L13', 'L14', 'E6-4'], organizador=True, lacuna=LAC_),
]
CORRECOES = {"regulacao": ["The main step at which <b>gene expression</b> is regulated is the synthesis of any RNA from a DNA template, called {{c1::transcription}}", "RNA polymerase is the key enzyme of the transcription complex.<br>Controlling this first step decides which genes are expressed."], "acoplado": ["<b>Ribosomes</b> can begin translating an mRNA while RNA polymerase is still making it only in cells without a nucleus, such as {{c1::bacteria}}", "There is no nucleus to separate them.<br>In eukaryotes the nucleus keeps the two apart, which allows more regulation.<br><br><img src=\"bm22-s2.png\" style=\"width:100%;max-width:700px;height:auto\">"], "subunidades": ["<div data-nebli-organizacao=\"true\"><b>Bacterial RNA polymerase</b> has four kinds of subunit:<br><br>- binds regulatory sequences: {{c1::α}}<br>- forms the phosphodiester bonds: {{c1::β}}<br>- binds the DNA template: {{c1::β'}}<br>- recognizes the promoter and starts synthesis: {{c1::σ}}</div>", "Composition: α2ββ'σ.<br>The core without σ can elongate but cannot find promoters; σ leaves after initiation.<br>Bacteria have one RNA polymerase (~500 kDa); eukaryotes have three."], "forca-promotor": ["A <b>bacterial promoter</b> is stronger the closer its −10 and −35 boxes are to the {{c1::consensus}} sequence", "Real promoters vary; the consensus is the most common base at each position: TTGACA at −35, TATAAT at −10 (the lecture writes TATATT).<br>The best promoters also keep the ideal spacing between the two boxes.<br><br><img src=\"bm22-s15.png\" style=\"width:100%;max-width:700px;height:auto\">"], "supercoil-rna": ["A moving <b>RNA polymerase</b> makes {{c1::positive}} supercoils <u>ahead</u> of it and {{c1::negative}} supercoils <u>behind</u> it", "Topoisomerases work on both sides to relieve the strain.<br><br><img src=\"bm22-s21.png\" style=\"width:100%;max-width:700px;height:auto\">"], "terminacao": ["<div data-nebli-organizacao=\"true\"><b>Bacterial transcription termination</b>:<br><br>- GC-rich hairpin followed by a run of uracils: {{c1::rho-independent}}<br>- an ATP-driven protein chases the polymerase along the RNA: {{c1::rho-dependent}}</div>", "The stop signal is as precise as the start signal.<br><br><img src=\"bm22-s26.png\" style=\"width:100%;max-width:700px;height:auto\">"], "au-fraco": ["In <b>rho-independent termination</b>, the RNA is released because a run of {{c1::A-U}} pairs, the weakest base pairs, follows the GC hairpin", "The polymerase stalls at the hairpin, the hybrid falls apart, the DNA helix re-forms and the enzyme is released."], "cap-ponte": ["The <b>5' cap</b> joins a 7-methylguanosine to the first nucleotide of the transcript through an unusual {{c1::5'-5'}} triphosphate bridge", "This backward link protects the mRNA from 5' exonucleases and helps its export and translation.<br><br><img src=\"bm22-s30.png\" style=\"width:100%;max-width:700px;height:auto\">"], "snrnps": ["Introns are removed by the <b>spliceosome</b>, built from five {{c1::snRNPs}} (U1, U2, U4, U5 and U6), each a small uracil-rich nuclear RNA bound to proteins", "snRNP = small nuclear ribonucleoprotein.<br>They assemble and leave in a cycle that spends ATP.<br><br><img src=\"bm22-s41.png\" style=\"width:100%;max-width:700px;height:auto\">"], "splicing-ordem": ["<div data-nebli-organizacao=\"true\"><b>Splicing</b>, in order:<br><br>- U1 pairs with the 5' splice site and U2 with the {{c1::branch point}}<br>- the adenosine of that site attacks the 5' end of the intron: {{c1::lariat}}<br>- exon 1's free 3'-OH attacks the 3' splice site, joining the exons</div>", "Two transesterifications move phosphates from one sugar to another.<br><br><img src=\"bm22-s38.png\" style=\"width:100%;max-width:700px;height:auto\">"], "ribozima": ["The two reactions of <b>splicing</b> are catalyzed by the small nuclear RNAs (snRNAs) themselves, so the spliceosome works as a {{c1::ribozyme}}", "U1 binds the 5' site, U2 the branch point and U5 the 3' site, bringing the two ends together."], "pula-exon": ["If a mutation destroys a <b>3' splice site</b>, the spliceosome uses the next 3' site and the exon in between is lost from the mRNA: {{c1::exon skipping}}", "Splice sites are read in pairs, so losing one changes which exons end up joined."], "fases": ["<div data-nebli-organizacao=\"true\"><b>RNA synthesis</b> has three phases:<br><br>- opening the helix and joining the first two nucleotides: {{c1::initiation}}<br>- adding nucleotides 5'→3' with a short RNA-DNA hybrid: {{c1::elongation}}<br>- releasing the polymerase and the finished RNA: {{c1::termination}}</div>", "Initiation needs a promoter and termination needs a stop signal.<br><br><img src=\"bm22-s4.png\" style=\"width:100%;max-width:700px;height:auto\">"], "alt-tipos": ["<div data-nebli-organizacao=\"true\"><b>Alternative splicing</b> can:<br><br>- remove a whole exon: {{c1::exon skipping}}<br>- shift where an exon starts or ends: {{c1::alternative splice site}}<br>- keep an intron in the mRNA: {{c1::intron retention}}<br>- use one of two exons, never both: {{c1::mutually exclusive}} exons</div>", "Each mode gives a different protein from the same gene.<br><br><img src=\"bm22-s42.png\" style=\"width:100%;max-width:700px;height:auto\">"], "rho-atp": ["The <b>rho factor</b> uses {{c1::ATP}} to travel along the new RNA until it reaches the paused polymerase and frees the transcript", "The polymerase pauses at the terminator, giving rho time to catch up.<br><br><img src=\"bm22-s26.png\" style=\"width:100%;max-width:700px;height:auto\">"]}
for _c in CARDS:
    if _c["key"] in CORRECOES:
        _c["text"], _c["extra"] = CORRECOES[_c["key"]]
        _c["cores"] = {}

# Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05): auditoria de completude independente
RPE_ = "revisão pós-entrega: " + LAC_ + ". Busca de 13/11 por significado em todos os acervos (u1u2u5, branch, lariat, onepol, jacob, utr, capfunc, rnapol, spacing, caat-gc, rhoind-ordem, tfiid, nucleo-vantagem, monocistronic) e seções First Aid/B&B/Bootcamp/OME de transcrição e processamento: nenhum card diz esta relação"
ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
CARDS += [
 sh(1791664580289, 'azul', A_, 'mRNA bacteriano policistrônico', 27, "nota NEBLI viva (Biologia Molecular 20/24): contraste com o mRNA maduro monocistrônico da lâmina 27; resumo P3 §2.1", itens=['L27', 'L2']),
 au('rpe-monocistronico', 'A mature <b>eukaryotic mRNA</b> carries the code for a single protein, so it is called {{c1::monocistronic}}', 'A-aula', A_, 'mRNA maduro monocistrônico', 27, "lâmina 27; q-0110, q-0306; resumo P3 §2.1",
    extra='Bacterial mRNAs are often polycistronic, one mRNA for several proteins.<br>Their genes are continuous, so there is nothing to splice.', itens=['L27', 'Q0110', 'Q0306', 'E7-1'], lacuna=RPE_),
 ak('rpe-utr', 1467833390571, 'A-aula', A_, 'UTR 5\' e 3\'', 28, "lâmina 28 (figura com 5' e 3' UTR no gene e no mRNA maduro); q-0110, q-0306; Exercícios 7 q1", itens=['L28', 'Q0110', 'Q0306', 'E7-1'],
    extra_add='The mature mRNA keeps both UTRs around its coding region, between the cap and the poly(A) tail.'),
 au('rpe-uma-pol', '<b>Bacteria</b> make all their RNAs with a single RNA polymerase of about 500 kDa, whereas eukaryotes use {{c1::three}}', 'A-aula', A_, 'uma RNA pol × três', 7, "lâmina 7",
    extra='In eukaryotes, pol I makes rRNA, pol II makes mRNA and pol III makes tRNA.<br>The bacterial enzyme changes its σ subunit instead.', itens=['L7'], lacuna=RPE_),
 au('rpe-jacob-monod', 'As Jacob and Monod predicted in 1961, <b>mRNA</b> has a base composition that mirrors the {{c1::DNA}} and associates with {{c2::ribosomes}} to be read', 'R-detalhe', A_, 'propriedades previstas do mRNA', 6, "lâmina 6",
    extra='They also predicted varied sizes and fast synthesis and breakdown.<br>A short life lets the cell change its proteins quickly.', itens=['L6'], lacuna=RPE_),
 ak('rpe-le-3-5', 1467771862566, 'A-aula', A_, 'DNA e RNA pol leem 3\'→5\'', 10, "q-0108 b (sentido de síntese das duas polimerases); lâmina 10", itens=['Q0108', 'R5', 'L10']),
 ak('rpe-baixa-fidelidade', 1467771938275, 'A-aula', A_, 'RNA de baixa fidelidade × DNA', 20, "q-0108 b (correção de erros: RNA pol × DNA pol); lâmina 20", itens=['Q0108', 'L20', 'R5']),
 au('rpe-espacamento', 'In a strong <b>bacterial promoter</b>, the −35 and −10 boxes are separated by about {{c1::17}} base pairs', 'R-detalhe', A_, 'espaçamento ideal −35/−10', 15, "Exercícios 6 q1; lâmina 15",
    extra='Closeness to the consensus and this spacing both let σ bind well, so transcription starts more often.', itens=['E6-1', 'L15'], lacuna=RPE_,
    duplicacao_ok="ganho: 17 pb de espaçamento entre as caixas (Exercícios 6 q1); o 17 do ciclo é a bolha aberta, outro fato"),
 au('rpe-tata-funcao', 'In a <b>eukaryotic promoter</b>, the box that fixes where transcription starts is the {{c1::TATA}} box, while the upstream CAAT and GC boxes are <u>activating</u> sequences', 'A-aula', A_, 'TATA posiciona, CAAT e GC ativam', 14, "lâminas 13 e 14; Exercícios 6 q4",
    extra='The TATA box lies about 25 base pairs before the start site.<br>CAAT and GC boxes raise how often RNA polymerase II begins there.', itens=['L13', 'L14', 'E6-4'], lacuna=RPE_,
    duplicacao_ok="ganho: função de cada caixa (posição do início × ativação); o card do AnKing só lista as caixas"),
 au('rpe-iniciacao-euk', ORGD('<b>Eukaryotic transcription start</b>, in order:<br><br>- binds the TATA box first: {{c1::transcription factor IID}}<br>- the other general transcription factors assemble<br>- the enzyme joins last and makes the RNA: {{c1::RNA polymerase II}}'), 'A-aula', A_, 'iniciação eucariótica em ordem', 12, "Exercícios 6 q4; lâminas 12 a 14",
    extra='Transcription factor IID grips the TATA box through its TATA-binding protein.<br>Pol II cannot find the promoter alone, so these factors do what σ does in bacteria.', itens=['E6-4', 'L12', 'L13'], organizador=True, lacuna=RPE_,
    duplicacao_ok="ganho: ordem da montagem na lâmina 12 e Exercícios 6 q4; os cards do promotor não pedem a sequência"),
 au('rpe-rho-indep-ordem', ORGD('<b>Rho-independent termination</b>, in order:<br><br>- the new RNA folds into a GC-rich {{c1::hairpin}} and the polymerase pauses<br>- the weak A-U pairs behind it let the RNA-DNA {{c1::hybrid}} fall apart<br>- the RNA and the polymerase are released and the DNA helix re-forms'), 'A-aula', A_, 'terminação rho-independente em ordem', 23, "lâminas 23 a 25; Exercícios 6 q6",
    extra='No protein is needed: the RNA sequence alone stops transcription.<br>In rho-dependent termination, rho uses ATP to reach the paused polymerase.', itens=['L23', 'L22', 'E6-6'], organizador=True, lacuna=RPE_,
    duplicacao_ok="ganho: a cadeia causal da terminação em ordem; os avulsos só nomeiam o grampo e o trecho A-U"),
 au('rpe-cap-polya-funcao', 'Both the <b>5\' cap</b> and the <b>poly(A) tail</b> shield the mRNA ends from {{c1::exonucleases}}, so the mRNA lasts longer in the cytoplasm', 'V-prova', A_, 'para que servem cap e poli(A)', 29, "lâminas 29 e 32; Exercícios 7 q2; q-0317; mapa mental",
    extra='Both also help export from the nucleus and the start of translation.<br>Without them, the mRNA is quickly degraded.', itens=['L29', 'L32', 'E7-2', 'Q0317', 'MM1'], lacuna=RPE_),
 au('rpe-snrnp-sitios', ORGD('<b>Spliceosome snRNPs</b> by where they bind:<br><br>- the 5\' splice site: {{c1::U1}}<br>- the branch point: {{c1::U2}}<br>- the 3\' splice site: {{c1::U5}}'), 'A-aula', A_, 'U1, U2 e U5 em seus sítios', 40, "lâminas 37 e 40; Alberts cap. 6",
    extra='Bound together, they bring the two ends of the intron close so the exons can be joined.<br>snRNP = small nuclear ribonucleoprotein.<br><br>' + IMG(37), itens=['L40', 'L37', 'BL1'], organizador=True, lacuna=RPE_,
    duplicacao_ok="ganho: os três pares snRNP-sítio da lâmina 40; o card do splicing em ordem entrega U1 e U2 na frente"),
 au('rpe-ramificacao', 'The <b>branch point</b> adenosine of an intron lies {{c1::18 to 40}} nucleotides upstream of the <u>3\' splice site</u>', 'A-aula', A_, 'distância do ponto de ramificação', 36, "lâmina 36",
    extra='This adenosine attacks the 5\' end of the intron and closes the lariat.<br>Without the branch point, splicing cannot happen.', itens=['L36', 'L39'], lacuna=RPE_),
 au('rpe-laco-destino', 'After splicing, the released <b>lariat</b> is short-lived: its {{c1::2\'-5\'}} branch bond is cut and the intron is degraded in the nucleus', 'A-aula', A_, 'destino do laço', 39, "lâmina 39; q-0317",
    extra='Opening the branch turns the intron into a linear RNA that nucleases digest.<br>Only the joined exons go on to the cytoplasm.', itens=['L39', 'Q0317'], lacuna=RPE_,
    duplicacao_ok="ganho: o destino do laço (lâmina 39); o card do ponto de ramificação só cita a ligação"),
]
REESCRITA_MOTIVOS.update({k: {"Extra": _MOT} for k in ("rpe-le-3-5", "rpe-baixa-fidelidade")})
REESCRITA_MOTIVOS.update({k: {"Extra": "revisão pós-entrega: linha da aula acrescentada ao Extra sem apagar o original"} for k in ("rpe-utr",)})

_FIG_RPE = {"rpe-tata-funcao": 14, "rpe-espacamento": 15}
for _c in CARDS:
    if _c["key"] in _FIG_RPE: _c["extra"] = _c.get("extra", "") + "<br><br>" + IMG(_FIG_RPE[_c["key"]])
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
ESCOPO = {"objetivo": "como o DNA é lido em RNA e o RNA é processado", "centrais": [["transcrição","regulacao","reacao","fita-molde","fita-codificadora"],["RNA pol","subunidades"],["início","ciclo","fases"],["terminação","terminacao"],["processamento","gene-mrna","processamento","cap5","polya"],["splicing","gu-ag","splicing-ordem","alternativo"]], "exemplos": [], "outras_aulas": ["DNA recombinante (q-0354)", "23 Tradução (cap e ribossomo)"]}
ESCOPO["centrais"].append(["revisão pós-entrega", "rpe-cap-polya-funcao"])
FORMATACAO_FINAL_14 = {"rpe-espacamento": ["In a strong <b>bacterial promoter</b>, the −35 and −10 boxes are separated by about {{c1::17}} base pairs", "Closeness to the consensus and this spacing both let σ bind well, so transcription starts more often.<br><br>"]}
for _c in CARDS:  # formatação final independente (14/11) prevalece
    if _c["key"] in FORMATACAO_FINAL_14:
        _c["text"], _c["extra"] = FORMATACAO_FINAL_14[_c["key"]]

_SEM_T6 = {'rpe-espacamento': ['L15', 'L14']}
for _c in CARDS:  # figura retirada pela formatação final: o item visual fica com o card que tem a figura
    if _c['key'] in _SEM_T6: _c['itens'] = [x for x in _c.get('itens', []) if x not in _SEM_T6[_c['key']]]

CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
REESCRITA_MOTIVOS["sh-1791664580289"] = {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}

# ── Conferência de fim de UC01 (bq16/conferencia-uc01-nebli34.json, 14/11/2026): sobreposição, contradições e clínica (F-20261113-CLAUDE-04/09)
UC1F_RETIRAR = {
 "primer-promoter": "sobreposição: escolha 'primer/promoter' com duas lacunas iguais; rnapol-primer (sh 1794534570706) e a associada 1792695024015 já cobrem cada lado (q-0108)",
}
UC1F_TEXTO = {
 "fatores-splicing": ['<b>Neurons and glia</b> make different mRNAs from one gene because cell-specific {{c1::splicing factors}} steer the spliceosome toward different splice sites',
                      'Same DNA and same pre-mRNA, but each cell type has its own regulatory proteins.<br>One neuronal gene, for example, gives a 2,400-nucleotide mRNA in neurons and a 2,900-nucleotide mRNA in glia.'],
 # contradição CAAT: a lâmina 14 dá −110; a associada da UC03 (1791627548153) diz 70-80 e não é editável por esta corrida
 "promotor-euk": ['<div data-nebli-organizacao="true"><b>Eukaryotic promoter</b> boxes, position in base pairs from the start site (+1):<br><br>- CAAT box: {{c1::−110}}<br>- GC box: {{c1::−40}}<br>- TATA box: {{c1::−25}}</div>',
                  'The TATA box, closest to the start site, is the main promoter region.<br>Bacteria use −35 and −10 instead.<br>Other texts place the CAAT box at about −70 to −80, since its position varies between genes.<br><br><img src="bm22-s14.png" style="width:100%;max-width:700px;height:auto">'],
}
_POLYA = 'Poly(A) polymerase then binds to this cleavage site and adds 100 to 200 adenines'
UC1F_OVERRIDE = {  # contradição poli(A): lâminas 32 e 33 dão 100 a 200 resíduos de A (o AnKing dizia ~50-250)
 "aauaaa": {"Extra": 'This sequence is recognized by endonucleases, which leads to cleavage of RNA at that site; ' + _POLYA + '<br><br>' + IMG(33)},
 "polya-semmolde": {"Extra": 'Instead, polyadenylation signal (AAUAAA) is recognized by endonucleases, which leads to cleavage of RNA at that site; ' + _POLYA},
}
for _c in CARDS:
    if _c["key"] in UC1F_TEXTO:
        _c["text"], _c["extra"] = UC1F_TEXTO[_c["key"]]
        _f = next(iter(_c["flags"].values()))
        _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _c["text"]))}
    if _c["key"] in UC1F_OVERRIDE:
        _c.setdefault("fields_override", {}).update(UC1F_OVERRIDE[_c["key"]]); _c.pop("extra_add", None)
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Extra"] = "conferência de fim de UC01: tamanho da cauda alinhado à lâmina 32 (100 a 200 A, o AnKing dizia ~50-250); linha solta 'Telomeres are TTAGGG' tirada"
CARDS[:] = [c for c in CARDS if c["key"] not in UC1F_RETIRAR]
for _v in ESCOPO.values():
    for _g in (_v if isinstance(_v, list) else []):
        if isinstance(_g, list): _g[:] = [x for x in _g if x not in UC1F_RETIRAR]
