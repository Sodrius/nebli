# Especificação — 24 Embriologia I Gametogênese e fertilização (UC02 P3, Embriologia; 46 páginas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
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
RUN_ID = "uc02-em01-20261119a"
SHORT = "u2em01"
LESSON = "2026-uc02-embriologia-01-gametogenese-fertilizacao"
DECK = "NEBLI::UC02::P3::Embriologia::24 Gametogênese e fertilização"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 19/11/2026"
_FIG = ("s2a", "s27b", "s3b", "s6b", "s10b", "s11b", "s15a", "s17a", "s18c", "s22a", "s24b", "s25b", "s27b-direita", "s28b", "s29b", "s34a", "s37b", "s42a", "s43b", "s44a", "s44b")
MEDIA = {f"u2em01-{k}.png": f"img/u2em01-{k}.png" for k in _FIG}
IMG = lambda k: f'<br><br><img src="u2em01-{k}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (19/11/2026): seções do recurso do tema lidas inteiras (Bootcamp Gametogenesis; First Aid Early fetal development, Oogenesis, Spermatogenesis; B&B Embryogenesis; busca/secoes); palavra no NEBLI vivo (oocyte, spermatozoa, acrosome, zona pellucida, polyspermy, blastocyst, morula, capacitation); significado. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
A_ = "A-u2em01"
LAC_ = ("busquei nas seções de gametogênese e embriologia inicial do AnKing (Bootcamp, First Aid, B&B, Physeo), em Referências Externas e no NEBLI vivo (nenhum card de embriologia inicial); nenhum card cobra esta relação do item")
M_ = "AnKing-MCAT"

CARDS = [
 # B1 — origem dos gametas e meiose
 au('pgc', 'Gametes come from {{c1::primordial germ cells}}, which first appear outside the embryo in the <b>yolk sac</b> wall and migrate to the genital ridge',
    'V-pilar', A_, 'origem dos gametas', 2, "lâmina 2; monitoria p. 1; Liao p. 3-4",
    extra='They arrive around weeks 5 to 6.<br>In XX embryos they become oocytes, in XY embryos (SRY gene) sperm.' + IMG('s2a'), itens=['L2', 'M1', 'M18'], lacuna=LAC_),
 au('meiose-sexos', 'Female germ cells enter meiosis already in <b>fetal life</b> and stop at prophase I, whereas male germ cells start meiosis only at {{c1::puberty}} and then keep dividing',
    'V-pilar', A_, 'meiose feminina × masculina', 3, "lâminas 3 e 4; monitoria p. 2; P4 composta p. 10; resumo p. 4",
    extra='Female germ cells replicate their DNA between weeks 12 and 20 of fetal life.' + IMG('s3b'), itens=['L3', 'L4', 'M2', 'M15', 'M28', 'M30'], lacuna=LAC_),
 ak('oogonia', 1462984399517, 'A-aula', A_, 'ovogônia → ovócito I em prófase I', 3, "lâmina 3; monitoria p. 2", itens=['L3', 'M2']),
 au('atresia', 'Germ cells peak at about 7 million in mid-fetal life, but atresia goes on through childhood, leaving only about {{c1::400,000}} primordial follicles at <b>puberty</b>',
    'A-aula', A_, 'número de folículos', 7, "lâminas 3 e 7; monitoria p. 2",
    extra='All follicles a woman will ever have are already formed before birth.', itens=['L7', 'L3', 'M2'], lacuna=LAC_),
 au('n-c', 'A primary oocyte in prophase I has already replicated its DNA, so it holds 46 chromosomes but {{c1::92}} <b>chromatids</b>',
    'R-detalhe', A_, 'N=46, C=92', 5, "lâminas 5 e 10",
    extra='After meiosis I the secondary oocyte has 23 chromosomes and 46 chromatids.', itens=['L5', 'L10'], lacuna=LAC_),
 au('crossing', 'In prophase I, paired <b>homologous chromosomes</b> exchange segments by {{c1::crossing over}}, so each gamete carries new combinations of alleles',
    'A-aula', A_, 'recombinação na prófase I', 6, "lâmina 6; resumo p. 2-3",
    extra='Meiosis I then separates the homologs, and meiosis II the sister chromatids.', itens=['L6', 'L9', 'M28', 'L15'], lacuna=LAC_),
 ak('preso-profase', 1462984508078, 'V-hy', A_, 'ovócito I parado em prófase I', 7, "lâmina 7", itens=['L7'],
    fields_override={'Extra': 'Strictly, the LH surge, about a day before ovulation, restarts meiosis I'}),
 # B2 — ovogênese, folículo
 ak('ovulacao-meiose1', 1462984460832, 'A-aula', A_, 'ovulação: ovócito I completa a meiose I', 8, "lâmina 8; monitoria p. 2-3", itens=['L8', 'M3'],
    fields_override={'Extra': 'Strictly, the LH surge, about a day before ovulation, restarts meiosis I'}),
 au('lh', 'The mid-cycle surge of {{c1::luteinizing hormone}} acting on the <b>dominant follicle</b> makes the primary oocyte finish meiosis I and advance to metaphase II',
    'V-prova', A_, 'LH retoma a meiose', 8, "lâmina 8; P4 composta p. 5; Liao p. 7",
    extra='The same surge drives ovulation through collagenase and prostaglandins.', itens=['M13', 'L8', 'M19'], lacuna=LAC_),
 ak('metafase-ii', 1462984522924, 'V-hy', A_, 'ovócito II parado em metáfase II', 11, "lâmina 11; monitoria p. 2-3", itens=['L11', 'M3']),
 au('ovulado', 'What leaves the ovary at <b>ovulation</b> is a {{c1::secondary oocyte}}, not an ovum, because meiosis II is completed only if a sperm enters',
    'V-prova', A_, 'o que se ovula', 13, "lâminas 11 e 13; monitoria p. 3; P4 composta p. 5",
    extra='The first polar body is already formed.<br>The second appears only at fertilization.', itens=['L13', 'L11', 'M3', 'M13'], lacuna=LAC_),
 au('um-gameta', '<b>Oogenesis</b> yields one egg instead of four because both meiotic divisions split the cytoplasm unequally, discarding the extra chromosome sets in {{c1::polar bodies}}',
    'V-pilar', A_, 'um gameta e corpúsculos polares', 9, "lâmina 9; Liao p. 8; exercícios Q2",
    extra='The egg keeps almost all the cytoplasm to nourish the early embryo.', itens=['M20', 'M11', 'L9'], lacuna=LAC_),
 ak('unidade-folicular', 1462984377331, 'R-detalhe', A_, 'folículo: unidade funcional do ovário', 12, "lâmina 12", itens=['L12']),
 ak('primordial-primario', 1462984530226, 'A-aula', A_, 'primordial → primário', 12, "Liao p. 5-7", itens=['M19']),
 ak('graaf', 1462984565173, 'A-aula', A_, 'folículo de Graaf', 10, "lâmina 10; Liao p. 6-7", itens=['M19', 'L10']),
 ak('dominante', 1462984581013, 'A-aula', A_, 'um folículo domina e rompe', 8, "lâmina 8", itens=['L8', 'M19']),
 au('granulosa-zp', 'Follicular (granulosa) cells surround the growing oocyte and feed it through {{c1::gap junctions}}, while helping it build the glycoprotein coat called the <b>zona pellucida</b>',
    'A-aula', A_, 'granulosa e zona pelúcida', 12, "lâmina 12; monitoria p. 3; Liao p. 5",
    extra='Most zona glycoproteins (ZP1, ZP2, ZP3) are made by the oocyte itself.', itens=['L12', 'M4', 'M19'], lacuna=LAC_),
 au('estruturas', ORG('<b>Around the ovulated oocyte</b>, from outside in:<br><br>Follicular cells, the first barrier the sperm crosses: {{c1::corona radiata}}<br>Glycoprotein coat that binds sperm of the same species: {{c1::zona pellucida}}<br>Gap that holds the polar bodies: {{c1::perivitelline space}}'),
    'A-aula', A_, 'camadas ao redor do ovócito', 11, "lâminas 11 e 13; monitoria p. 3",
    extra='Cortical granules sit just under the oocyte membrane.' + IMG('s11b'), itens=['L11', 'L13', 'M4'], organizador=True, lacuna=LAC_),
 # B3 — espermatogênese
 ak('esperm-1', 1462935563125, 'A-aula', A_, 'espermatogônia → espermatócito I', 14, "lâminas 14 e 15", itens=['L14', 'L15']),
 ak('esperm-2', 1462935591927, 'A-aula', A_, 'espermatócito I → II pela meiose I', 15, "lâmina 15", itens=['L15']),
 ak('esperm-3', 1462935608373, 'A-aula', A_, 'espermatócito II → espermátide', 15, "lâmina 15", itens=['L15']),
 ak('esperm-4', 1462935620453, 'A-aula', A_, 'espermátide → espermatozoide', 15, "lâmina 15; Liao p. 13", itens=['L15', 'M21']),
 ak('epididimo', 1462935686800, 'V-hy', A_, 'maturação no epidídimo', 16, "lâmina 16; P4 composta p. 13", itens=['L16', 'M17']),
 au('espermiogenese', ORG('<b>Spermiogenesis</b>, what each change gives the sperm:<br><br>Golgi vesicles cap the nucleus with enzymes to cross the egg coats: {{c1::acrosome}}<br>Chromatin packed and water removed, a small light head: nuclear {{c1::condensation}}<br>Mitochondria wrapped around the tail base, energy to swim: {{c1::midpiece}}'),
    'V-pilar', A_, 'espermiogênese', 17, "lâminas 17 e 18; monitoria p. 3-4; Liao p. 13",
    extra='RNA and most cytoplasm are discarded.<br>The flagellum forms from the centriole.', itens=['L17', 'L18', 'M5', 'M21'], organizador=True, lacuna=LAC_),
 au('cabeca', 'Over its nucleus the <b>sperm head</b> carries three lipid bilayers: the plasma membrane and the outer and inner {{c1::acrosomal}} membranes, with receptors for ZP3 and ZP2',
    'R-detalhe', A_, 'membranas da cabeça', 18, "lâminas 18 e 19",
    extra='The outer acrosomal membrane fuses with the plasma membrane in the acrosome reaction.' + IMG('s18b'), itens=['L18', 'L19'], lacuna=LAC_),
 au('capacitacao', 'Freshly ejaculated sperm cannot fertilize until, over 7 to 12 hours in the <b>female tract</b>, {{c1::capacitation}} removes cholesterol and makes their membrane fluid enough to fuse',
    'V-prova', A_, 'capacitação', 20, "lâminas 19 e 20; monitoria p. 4; P4 composta p. 13; Liao p. 17",
    extra='It happens in the uterus and uterine tube, not in the epididymis.<br>It prepares the sperm for the acrosome reaction.', itens=['L20', 'L19', 'M6', 'M17', 'M22', 'M11'], lacuna=LAC_),
 # B4 — fertilização
 ak('ampola', 1462995830556, 'V-hy', A_, 'fertilização na ampola', 24, "Liao p. 15; P4 composta p. 10", itens=['M22', 'M14']),
 au('hialuronidase', 'Sperm cross the <b>corona radiata</b> by releasing {{c1::hyaluronidase}}, which breaks the hyaluronic acid that holds the follicular cells together',
    'A-aula', A_, 'hialuronidase na corona', 24, "lâmina 24; monitoria p. 4",
    extra='The acrosome is still intact when the sperm first touches the zona pellucida.', itens=['L24', 'L25', 'M6'], lacuna=LAC_),
 au('zp3', 'Binding of the sperm to {{c1::ZP3}}, a zona pellucida glycoprotein that only sperm of the same species recognize, triggers the <b>acrosome reaction</b>',
    'V-pilar', A_, 'ZP3 e espécie-especificidade', 25, "lâminas 13, 19 e 25; Liao p. 18; P4 composta p. 6",
    extra='Removing the zona can let sperm of another species fertilize the egg.', itens=['L25', 'M23', 'M14', 'M29', 'M30'], lacuna=LAC_),
 au('calcio', 'In the <b>acrosome reaction</b> a rise in {{c1::calcium}} fuses the sperm plasma membrane with the outer acrosomal membrane, releasing acrosin that digests a path through the zona',
    'V-pilar', A_, 'reação acrossômica', 26, "lâminas 26 e 27; monitoria p. 5; Liao p. 19",
    extra='The digestion is local, just where the sperm head is.' + IMG('s27b'), itens=['L26', 'L27', 'M6', 'M23', 'M29'], lacuna=LAC_),
 au('zp2', 'After the acrosome reaction, the exposed <b>inner acrosomal membrane</b> binds {{c1::ZP2}}, holding the sperm while it digests its way through the zona',
    'A-aula', A_, 'ZP2 após a reação', 27, "lâmina 27; monitoria p. 5; P4 composta p. 10",
    extra='This inner membrane is the one that approaches the oocyte.', itens=['L27', 'M6', 'M14'], lacuna=LAC_),
 au('izumo', 'Membrane fusion depends on the sperm protein IZUMO1 binding the oocyte receptor {{c1::JUNO}}, which is then shed so <b>no second sperm</b> can fuse',
    'A-aula', A_, 'IZUMO1 e JUNO', 28, "lâmina 28; Liao p. 20-21",
    extra='Several sperm may cross the zona, but only one fuses with the oocyte membrane.', itens=['L28', 'M24'], lacuna=LAC_),
 au('cortical', 'After fusion a <b>calcium wave</b> makes the oocyte release its {{c1::cortical granules}}, whose enzymes alter ZP2 and ZP3 so no other sperm can bind',
    'V-pilar', A_, 'reação cortical e de zona', 29, "lâminas 21, 29 e 30; monitoria p. 5; Liao p. 22",
    extra='This cortical reaction is the main block to polyspermy in humans.<br>A membrane depolarization adds little.' + IMG('s29b'), itens=['L29', 'L30', 'L21', 'M7', 'M24', 'M29', 'M11'], lacuna=LAC_),
 au('triploide', '<b>Polyspermy</b> must be blocked because a second sperm would add a third chromosome set, producing a {{c1::triploid}} zygote that cannot develop',
    'A-aula', A_, 'por que bloquear a polispermia', 29, "lâmina 29; monitoria p. 5",
    extra='The zygote must have exactly two sets, one from each parent.', itens=['L29', 'M7'], lacuna=LAC_),
 ak('meiose-ii-fim', 1462984495155, 'A-aula', A_, 'após a fertilização termina a meiose II', 31, "lâmina 31; monitoria p. 5", itens=['L31', 'M8']),
 au('pronucleos', '<b>Sperm entry</b> activates the oocyte to finish meiosis II, releasing the second polar body and forming the female {{c1::pronucleus}}, which with the male one restores 46 chromosomes',
    'V-pilar', A_, 'pró-núcleos e 2n', 31, "lâminas 31 a 34; monitoria p. 5-6; Liao p. 23",
    extra='Each pronucleus replicates its DNA before they meet, and the first cleavage begins.', itens=['L31', 'L32', 'L33', 'L34', 'M8', 'M25'], lacuna=LAC_),
 # B5 — clivagem a blastocisto
 au('clivagem', 'During cleavage the zygote divides repeatedly without growing, so its <b>blastomeres</b> get {{c1::smaller}} while the embryo stays inside the zona pellucida',
    'A-aula', A_, 'clivagem sem crescimento', 38, "lâminas 22, 37, 38 e 40; monitoria p. 6; Liao p. 26",
    extra='By about 72 hours the embryo is a morula of 16 or more cells.' + IMG('s22a'), itens=['L38', 'L37', 'L22', 'L40', 'M9', 'M25'], lacuna=LAC_),
 ak('morula-dia', 1405189423019, 'A-aula', A_, 'mórula no dia 4', 40, "lâmina 40", itens=['L40']),
 au('genoma', 'Between the 4- and 8-cell stages the <b>embryo</b> starts transcribing its own genes instead of using maternal mRNA: {{c1::embryonic genome activation}}',
    'V-prova', A_, 'ativação do genoma embrionário', 40, "P4 composta p. 1; Liao p. 26",
    extra='Before it, the embryo runs on proteins and RNA stored in the oocyte.', itens=['M12', 'M26'], lacuna=LAC_),
 au('compactacao', 'At <b>compaction</b>, E-cadherin adhesion and {{c1::tight junctions}} between the outer blastomeres seal the embryo, so fluid pumped in later is retained',
    'V-prova', A_, 'compactação', 43, "lâmina 43; P4 composta p. 12; Liao p. 27-28",
    extra='Gap junctions link the inner cells, which will form the embryo.' + IMG('s43b'), itens=['L43', 'M16', 'M26', 'M30'], lacuna=LAC_),
 au('blastocele', 'Outer blastomeres pump <b>sodium</b> inward and water follows, opening a fluid cavity, the {{c1::blastocoel}}, that turns the morula into a blastocyst',
    'A-aula', A_, 'cavitação', 42, "lâminas 41 e 42; P4 composta p. 12; Liao p. 29",
    extra='Fluid enters through the zona around days 4 to 5.', itens=['L41', 'L42', 'M16', 'M27'], lacuna=LAC_),
 au('mci-trofo', 'In the blastocyst, the {{c1::inner cell mass}} forms the embryo proper, while the <b>trophectoderm</b> forms the embryonic part of the placenta, though both share one genome',
    'V-pilar', A_, 'massa celular interna × trofoectoderme', 44, "lâminas 44 e 45; monitoria p. 6",
    extra='Inner or outer position during compaction decides each cell\'s fate.' + IMG('s44b'), itens=['L44', 'M9', 'M27'], lacuna=LAC_),
 au('eclosao', 'Before implanting, the blastocyst must break out of the <b>zona pellucida</b>, called {{c1::hatching}}, because the zona is anti-adhesive',
    'A-aula', A_, 'eclosão', 46, "lâminas 44 e 46; monitoria p. 6-7; Liao p. 30-31",
    extra='The zona also prevents the embryo from implanting too early in the uterine tube.', itens=['L46', 'L44', 'M10', 'M27', 'M16'], lacuna=LAC_),
 ak('tubulos', 1462935673020, 'A-aula', A_, 'túbulos seminíferos', 15, "lâminas 14 e 15 (falta do revisor)", itens=['L14', 'L15']),
 au('sertoli', "<b>Sertoli cells</b> nurse the developing sperm inside the seminiferous tubules, and <u>tight junctions</u> between them form the {{c1::blood-testis barrier}}",
    'V-prova', A_, 'Sertoli e barreira hematotesticular', 15, "Liao p. 10-11; P4 composta p. 13 (falta do revisor)", extra="FSH acts on Sertoli cells to help spermatids mature.<br>LH acts on Leydig cells in the interstitium, which make testosterone.", itens=['M21', 'M17'], lacuna=LAC_),
 au('foliculo-inicial', "<div data-nebli-organizacao=\"true\"><b>Early follicle stages</b>, by the cells around the oocyte:<br><br><b>Flat</b> follicular cells: {{c1::primordial}} follicle<br><b>Cuboidal</b> follicular cells and a new zona pellucida: {{c1::primary}} follicle</div>",
    'A-aula', A_, 'folículo primordial × primário', 12, "Liao p. 5-7; exercício 3 (falta do revisor)", extra="Primordial follicles wait for years with their oocyte stopped in prophase I.<br>The antral follicle comes next, when the granulosa cells form a fluid-filled antrum under FSH.", itens=['M19', 'M11'], organizador=True, lacuna=LAC_),
 au('tuba', "After ovulation, the <b>uterine tube</b> carries the oocyte, and later the embryo, toward the uterus by {{c1::ciliary beating}}, mucus production and muscle motility",
    'A-aula', A_, 'função da tuba uterina', 24, "Liao p. 15-17; exercício 5; P4 composta p. 13 (falta do revisor)", extra="Rising estradiol around ovulation boosts all three activities.<br>Fertilization happens in the ampulla of the tube, where the sperm are also capacitated.", itens=['M22', 'M17', 'M11'], lacuna=LAC_),
 au('zigoto-nc', "At the telophase of the zygote's first mitosis, each nucleus has 46 chromosomes and {{c1::46}} chromatids, because the <b>sister chromatids</b> have already separated",
    'R-detalhe', A_, 'N e C do zigoto', 37, "lâminas 31, 33, 34 e 37 (falta do revisor)", extra="Before this, each pronucleus replicated its DNA and held 23 chromosomes with 46 chromatids.<br>The sperm nucleus enters with 23 chromosomes and 23 chromatids.<br><br><img src=\"u2em01-s37b.png\" style=\"width:100%;max-width:700px;height:auto\">", itens=['L37', 'L33', 'L34', 'L31'], lacuna=LAC_),
 au('corpo-luteo', "After the oocyte leaves at ovulation, the <b>granulosa</b> and <b>theca interna</b> cells left behind become the {{c1::corpus luteum}}, which secretes progesterone",
    'A-aula', A_, 'origem do corpo lúteo', 10, "Liao p. 8-9; P4 composta p. 5 (falta do revisor)", extra="The corona radiata leaves with the oocyte, so it cannot form the corpus luteum.", itens=['M20', 'M13'], lacuna=LAC_),
 au('tecas', "<div data-nebli-organizacao=\"true\"><b>Growing follicle</b>, layers outside the granulosa:<br><br>Outer <b>connective capsule</b> of the follicle: {{c1::theca externa}}<br>Layer that <b>with the granulosa</b> makes estrogens: {{c1::theca interna}}</div>",
    'A-aula', A_, 'teca interna × externa e cumulus', 10, "lâmina 21 (página 10); Liao p. 6 (falta do revisor)", extra="The mound of follicular cells that holds the oocyte inside the antrum is the cumulus oophorus.<br><br><img src=\"u2em01-s10b.png\" style=\"width:100%;max-width:700px;height:auto\">", itens=['L10', 'M19'], organizador=True, lacuna=LAC_),
 au('onde-capacidades', "<div data-nebli-organizacao=\"true\"><b>Sperm</b> gain two abilities in two places:<br><br>Motility: {{c1::epididymis}}<br>Fertilizing ability, called capacitation: {{c1::female tract}}</div>",
    'V-pilar', A_, 'onde o espermatozoide ganha mobilidade e capacidade', 16, "exercício 7 (falta do revisor)", extra="Sperm leave the epididymis able to move but not yet able to fertilize.<br>The membrane changes of capacitation come later, after ejaculation.", itens=['M11', 'M17'], organizador=True, lacuna=LAC_),
 au('imo', "Primary oocytes stay stopped in diplotene under the action of {{c1::oocyte maturation inhibitor}} until the <b>LH surge</b> lets them resume meiosis",
    'R-detalhe', A_, 'inibidor de maturação do oócito', 7, "resumo 2026 p. 4 (falta do revisor)", extra="The arrest begins in fetal life and can last for decades.<br>The LH surge of each cycle releases one oocyte from it.", itens=['M28'], lacuna=LAC_),
 au('quatro-um', 'One spermatocyte yields four functional sperm but one oocyte yields a single egg, because spermatogenesis splits the cytoplasm {{c1::equally}} while <b>oogenesis</b> keeps it in one cell',
    'A-aula', A_, '4 espermatozoides × 1 óvulo', 3, "lâmina 5/6; P4 composta (falta do Revisor Mestre)", extra='The small cells left over in oogenesis are polar bodies.<br>Before meiosis, spermatogonia and oogonia multiply by mitosis.', itens=['L3', 'M11', 'M12'], lacuna=LAC_),
 au('ciclo-clivagem', 'During cleavage the blastomeres go straight from DNA copying to mitosis, skipping the growth phases {{c1::G1 and G2}}, so each division halves <b>cell size</b>',
    'A-aula', A_, 'ciclo celular da clivagem', 39, "lâminas 39-40; P4 histologia p. 11 (falta do Revisor Mestre)", extra='A somatic cell grows in G1 and G2 before dividing; cleavage cells do not.', itens=['M12', 'M26'], lacuna=LAC_),
 au('morula', 'About 72 hours after fertilization, cleavage has made a {{c1::solid}} ball of blastomeres, the <b>morula</b>, before any fluid cavity appears',
    'R-detalhe', A_, 'mórula', 40, "lâmina 40 (falta do Revisor Mestre)", extra='The fluid cavity that comes next makes it a blastocyst.', itens=['L40'], lacuna=LAC_),
 # 21/11 — revisão profunda (F-20261120-CLAUDE-11): faltas da auditoria, AnKing primeiro
 ak('rp-mitose-oogonia', 1462984387058, 'R-detalhe', A_, 'oogônias por mitose até a semana 20', 4, "lâmina 4 (revisão profunda 21/11)", itens=['L4']),
 ak('rp-reduz-meiose1', 1462935652670, 'A-aula', A_, 'haploide após a meiose I', 9, "lâmina 9; resumo p. 2-3 (revisão profunda 21/11)", itens=['L9', 'M28'],
    fields_override={'Text': '<div>After which stage of <b>spermatogenesis</b> does the diploid cell become <b>haploid</b>?</div><br><div>{{c1::Meiosis I::stage}}</div>', 'Extra': 'It is the step from primary to secondary spermatocyte.<br><br><img src="ef023d8d2c6448c2fb9c2b9737b310ef.webp" style="width:100%;max-width:700px;height:auto">'}),
 au('rp-homologos', 'In meiosis <b>I</b> the {{c1::homologous chromosomes}} move apart, but in meiosis <b>II</b> it is the {{c1::sister chromatids}} that move apart',
    'A-aula', A_, 'meiose I × II', 9, "lâmina 9; resumo p. 2-3 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>homologous chromosomes = cromossomos homólogos<br>sister chromatids = cromátides-irmãs<br><br>Meiosis I is the reductional division, 46 chromosomes become 23', itens=['L9', 'M28'], lacuna=LAC_),
 ak('rp-nao-disjuncao', 1463526446923, 'A-aula', A_, 'não-disjunção meiótica e aneuploidia', 9, "F16 p. 13 (revisão profunda 21/11)", itens=['RP1']),
 sh(1794544527791, 'azul', A_, 'coesina une as cromátides', 9, "F16 p. 14 (NEBLI; revisão profunda 21/11)", itens=['RP1']),
 sh(1794544521742, 'azul', A_, 'separase corta a coesina', 9, "F16 p. 14 (NEBLI; revisão profunda 21/11)", itens=['RP1']),
 au('rp-coesina-idade', 'Because <b>human oocytes</b> stay arrested for decades, segregation errors rise greatly with <u>maternal age</u>, mostly in {{c1::meiosis I}}',
    'A-aula', A_, 'coesina, idade materna e não-disjunção', 9, "F16 p. 14-15; Alberts p. 1045 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>meiosis I = meiose I<br><br>When homologs fail to separate, the egg gets an extra or a missing chromosome, as in most trisomy 21', itens=['RP1'], lacuna=LAC_),
 ak('rp-primordiais-cortex', 1462984331349, 'R-detalhe', A_, 'folículos primordiais no córtex', 12, "exercícios Q3; Junqueira p. 449 (revisão profunda 21/11)", itens=['L12', 'M11']),
 au('rp-antro', 'Under follicle-stimulating hormone (<b>FSH</b>), <u>fluid collects</u> between granulosa cells and merges into one cavity, the {{c1::antrum}}',
    'R-detalhe', A_, 'antro folicular', 12, "lâmina 12; Liao p. 5-7 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>antrum = antro<br><br>The fluid is a filtrate of the ovarian interstitial fluid.<br>The antrum\'s growth makes the follicle swell before ovulation', itens=['L12', 'M19'], lacuna=LAC_),
 ak('rp-espermatogonia', 1462935407964, 'A-aula', A_, 'espermatogônias mantêm o pool', 15, "lâmina 15; Junqueira p. 435-436 (revisão profunda 21/11)", itens=['L15'],
    fields_override={'Text': '<div><div>{{c1::Spermatogonia}} keep the <b>stem-cell pool</b> and produce <b>primary spermatocytes</b></div></div>'}),
 ak('rp-barreira-autoimune', 1462935441365, 'A-aula', A_, 'barreira hematotesticular contra o ataque imune', 15, "Junqueira p. 441 (revisão profunda 21/11)", itens=['RP4', 'M21']),
 ak('rp-fsh-sertoli', 1462981823546, 'A-aula', A_, 'FSH age na Sertoli', 15, "Liao p. 11 (revisão profunda 21/11)", itens=['M21']),
 ak('rp-lh-leydig', 1462981835488, 'A-aula', A_, 'LH age na Leydig', 15, "Liao p. 11 (revisão profunda 21/11)", itens=['M21']),
 ak('rp-sertoli-granulosa', 1462935465969, 'R-detalhe', A_, 'Sertoli homóloga da granulosa', 15, "Liao p. 10-13 (revisão profunda 21/11)", itens=['M21']),
 ak('rp-ovocito-24h', 1462995824386, 'R-detalhe', A_, 'fecundação até um dia após a ovulação', 24, "Junqueira p. 458 (revisão profunda 21/11)", itens=['M22']),
 au('rp-progesterona', 'In the tube, {{c1::progesterone::hormone}} released near the oocyte <u>attracts</u> <b>capacitated</b> sperm',
    'R-detalhe', A_, 'quimiotaxia por progesterona', 24, "P4 composta p. 13; Liao p. 17 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>progesterone = progesterona<br><br>Capacitation makes sperm hyperactive and able to sense the hormone, so only capacitated sperm are guided to the oocyte', itens=['RP3', 'M17'], lacuna=LAC_),
 au('rp-zona-reacao', ORG('<b>Polyspermy block</b> after fusion:<br><br><u>Granules exocytosed</u>: {{c1::cortical}} reaction<br><u>Glycoproteins altered</u>: {{c1::zona}} reaction'),
    'A-aula', A_, 'reação cortical × reação de zona', 29, "lâminas 29-30; F21 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>cortical reaction = reação cortical<br>zona reaction = reação de zona<br><br>ZP3 is modified and ZP2 is cut, so no other sperm can bind', itens=['L29', 'L30', 'M7', 'RP5'], organizador=True, lacuna=LAC_),
 sh(1794544526044, 'azul', A_, 'MPF e retomada da meiose', 31, "lâmina 31 (NEBLI; revisão profunda 21/11)", itens=['L31']),
 au('rp-centriolo', 'Of the sperm, the oocyte keeps only the nucleus and the {{c1::centriole::organelle}}, while sperm <u>mitochondria are degraded</u>, so mitochondrial DNA comes from the <b>mother</b>',
    'R-detalhe', A_, 'centríolo do espermatozoide', 32, "Liao p. 21 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>centriole = centríolo<br><br>It is duplicated to form the spindle poles of the zygote\'s first mitosis', itens=['M24'], lacuna=LAC_),
 ak('rp-blastocisto-d5', 1405189436675, 'R-detalhe', A_, 'blastocisto no dia 5', 41, "lâmina 41 (revisão profunda 21/11)", itens=['L41']),
 au('rp-juncoes', 'After compaction, <u>outer</u> cells sealed by tight junctions form the placenta, while <b>inner</b> cells, which pass small signals straight to each other through {{c1::gap junctions}}, form the embryo',
    'A-aula', A_, 'junções e destino celular', 43, "lâmina 43; P4 composta p. 12 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>gap junctions = junções comunicantes<br><br>Each gap junction is a channel of connexins joining the cytoplasm of two cells', itens=['L43', 'M16'], lacuna=LAC_),
 au('rp-zp-blastomeros', 'Before <u>junctions</u> form, the <b>blastomeres</b> stay together because the {{c1::zona pellucida}} encloses them',
    'R-detalhe', A_, 'zona pelúcida une os blastômeros', 40, "F20 ponto 4; Liao p. 31 (revisão profunda 21/11)",
    extra='<b>Em português</b><br>zona pellucida = zona pelúcida<br><br>E-cadherin adhesion and tight junctions appear only at compaction, around the 8-cell stage', itens=['RP2', 'M10'], lacuna=LAC_),
]

for _k, (_f, _v) in _json.loads((HERE / "etapas" / "correcoes-revisor.json").read_text()).items():  # correções do revisor único, texto pronto
    _c = next(c for c in CARDS if c["key"] == _k)
    _c["text"], _c["extra"] = _f, _v

finalizar(CARDS, HERE, BUSCA)

# sem figura repetida: cada figura do acervo num card só (preenchido após o build, se houver repetição)
REESCRITA_MOTIVOS_RP = {'rp-reduz-meiose1': {'Text': 'lacuna reduzida a Meiosis I, a etapa fica visível fora dela (revisão profunda 21/11)'}, 'rp-espermatogonia': {'Text': 'germ pool virou stem-cell pool, que soletrava a resposta (revisão profunda 21/11)'}, 'preso-profase': {'Extra': 'linha NEBLI: o pico de LH retoma a meiose I (revisão profunda 21/11)'}, 'ovulacao-meiose1': {'Extra': 'linha NEBLI: o pico de LH retoma a meiose I (revisão profunda 21/11)'}}
STRIP_IMG = {"preso-profase": ["6456fe4c5091adf4a8b14fc210770b16.webp"], "ovulacao-meiose1": ["6456fe4c5091adf4a8b14fc210770b16.webp"], "metafase-ii": ["6456fe4c5091adf4a8b14fc210770b16.webp"], "meiose-ii-fim": ["6456fe4c5091adf4a8b14fc210770b16.webp"], "esperm-2": ["ef023d8d2c6448c2fb9c2b9737b310ef.webp"], "esperm-3": ["ef023d8d2c6448c2fb9c2b9737b310ef.webp"], "esperm-4": ["ef023d8d2c6448c2fb9c2b9737b310ef.webp"], "graaf": ["7124c9abaecbca8b6deab8b5da1df88f.webp"], "primordial-primario": ["7124c9abaecbca8b6deab8b5da1df88f.webp"]}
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
DUPLICACAO = {"rp-coesina-idade": "ganho: erros de segregação crescem com a idade materna, sobretudo na meiose I; rp-reduz-meiose1 cobra a etapa em que a célula vira haploide", "zigoto-nc": "ganho: uma cromátide por cromossomo depois da anáfase do zigoto; rp-ovocito-24h cobra um dia de vida do ovócito, outro fato com a mesma palavra", "rp-juncoes": "ganho: junções comunicantes nas células internas após a compactação; granulosa-zp cobra a nutrição do ovócito pela granulosa", "eclosao": "ganho: a eclosão para implantar e a superfície antiadesiva; rp-zp-blastomeros cobra a zona segurando os blastômeros", "dominante": "ganho: um só folículo domina e rompe na ovulação; preso-profase cobra a parada do ovócito por anos"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"u2em01-s2a.png": "lâmina 3: embrião de 4 semanas com PGC no saco vitelino e crista genital", "u2em01-s22a.png": "lâmina 49: embrião humano in vitro com 2 blastômeros dentro da zona pelúcida", "u2em01-s6b.png": "lâmina 12: ovócito I em prófase I com homólogos pareados e recombinados", "u2em01-s10b.png": "lâmina 21: folículo com tecas externa e interna, antro, corona radiata, zona pelúcida e cumulus", "u2em01-s15a.png": "lâmina 32: testículo com túbulos seminíferos", "u2em01-s17a.png": "lâmina 36: etapas da espermiogênese (acrossomo, peça intermediária, flagelo)", "u2em01-s18c.png": "lâmina 39: cabeça do espermatozoide com as três membranas, marcas do slide apagadas", "u2em01-s24b.png": "lâmina 53: espermatozoide atravessando a corona radiata", "u2em01-s25b.png": "lâmina 55: primeiro contato com a zona pelúcida e receptor para ZP3", "u2em01-s27b-direita.png": "lâmina 59 (metade direita): receptor para ZP2 na membrana acrossomal interna", "u2em01-s28b.png": "lâmina 61: fusão das membranas dos dois gametas", "u2em01-s34a.png": "lâmina 72: pró-núcleos feminino e masculino com cromossomos duplicados", "u2em01-s37b.png": "lâmina 79: zigoto na telófase da 1ª clivagem", "u2em01-s42a.png": "lâmina 88: formação da blastocele com bombas de sódio", "u2em01-s44a.png": "lâmina 92: eclosão do blastocisto da zona pelúcida", "u2em01-s3b.png": "lâmina 6: meiose masculina × feminina, ovócitos parados em diplóteno até a puberdade", "u2em01-s11b.png": "lâmina 23: ovócito II com zona pelúcida, espaço perivitelino, grânulos corticais e corona radiata", "u2em01-s18b.png": "lâmina 39: cabeça do espermatozoide com membrana plasmática e membranas externa e interna do acrossomo", "u2em01-s27b.png": "lâmina 59: reação acrossômica e interação de ZP2 com o receptor", "u2em01-s29b.png": "lâmina 63: bloqueios à polispermia, membrana do ovócito alterada", "u2em01-s43b.png": "lâmina 91: compactação com junções reforçadas antes da cavitação", "u2em01-s44b.png": "lâmina 93: blastocisto com massa celular interna, blastocele, trofoectoderme e zona pelúcida"}
REVISAO = {}
_V = [c["key"] for c in CARDS if c["kind"] != "compartilhado" and str(c.get("motivo", "")).split(":")[0] in ("V-pilar", "V-prova", "V-hy")]
ESCOPO = {"objetivo": "como se formam os gametas e como a fertilização leva ao blastocisto", "centrais": [["núcleo: PGC, meiose nos dois sexos, ovogênese, espermatogênese, capacitação, fertilização, polispermia, clivagem, blastocisto"] + _V], "exemplos": [], "outras_aulas": ["meiose (UC01)", "histologia do ovário e testículo (UC02)", "Embriologia II (implantação)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
