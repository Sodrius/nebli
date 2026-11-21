# Especificação — UC19 06 Farmacocinética IV: farmacoeconomia, anticorpos monoclonais, tirosina quinase
# (UC19 P1, Farmacologia; 98 lâminas do Prof. Gilberto De Nucci em três apresentações, enviadas em 10/11; aula 23/11).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc19-fc06-20261120a"
SHORT = "u19fc06"
LESSON = "2026-uc19-farmacologia-06-farmacocinetica-iv"
DECK = "NEBLI::UC19::P1::Farmacologia::06 Farmacocinética IV: farmacoeconomia, anticorpos monoclonais e tirosina quinase"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (Partes F e G) + GUIA-4 + pipeline v20 + PLANO-FARMACO, 20/11/2026"
_IMGS = {k: f"u19fc06-{k}.png" for k in ("custo-svr", "checkpoint", "resposta-citogenetica", "bcr-abl", "origem", "rtk", "rtk-onco", "tki-zoom", "tki-tipos", "rtk-dimerizacao", "insulina-dimero", "conjugado", "faricimab", "biespecifico-etapas", "sufixos-2023", "ctla4-painel-b")}
MEDIA = {v: f"img/{v}" for v in _IMGS.values()}
IMG = lambda k: f'<img src="{_IMGS[k]}" style="width:100%;max-width:850px;height:auto">'
PT = lambda s: f"<br><br><b>Em português</b>: {s}"
BUSCA = ("Três caminhos (20/11, depois de congelar a lista): seções SketchyPharm de inibidores de quinase e anticorpos monoclonais, "
         "First Aid de anticorpos anticâncer, checkpoint e imatinib, Bootcamp de anti-TNF (busca/secoes); palavra-chave em todos os acervos "
         "(busca/anking.txt: hibridoma, QALY, RTK, receptor de insulina, palivizumab/omalizumab/mepolizumab, T315I, humanizado); "
         "cópias vivas da UC03 (BCR-ABL, PI3K, PD-1, CTLA-4, IRS) e da UC07/UC08 (anti-TNF, tocilizumab, receptor de insulina). ")
LAC = "busquei nos três caminhos (seções, palavra-chave e significado, incluindo NEBLI vivo): "
EXCLUIDOS = []
FORA_DO_RECORTE = []
B = {k: k for k in ("B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8")}

CARDS = [
 # ── B1 Farmacoeconomia
 au("c-hepa-volume", "In the <b>hepatitis A</b> cost model, routine laboratory tests cost more than <u>liver transplants</u>, because a cheap test repeated across many cases adds up: the total is driven by {{c1::volume}}",
    "A-aula", B["B1"], "Exames de rotina superam transplante", 11, "lâminas 8-12; orientadora 2",
    extra="Tests about US$ 4.7 million, transplants about US$ 1.3 million<br>A hypothetical cohort from birth to 50 years projected the cases" + PT("volume"),
    itens=["L8", "L10", "Q-o2"], lacuna=LAC + "'cost model hepatitis A laboratory transplant': zero notas"),
 au("c-hepa-razao", "Vaccinating <b>children</b> against hepatitis A in Paraná saved more than {{c1::twice}} its own cost in <u>disease spending</u>",
    "A-aula", B["B1"], "Razão benefício/custo da vacina", 14, "lâminas 2-7, 13-14; orientadora 1",
    extra="US$ 2.26 saved for each US$ 1 spent, an underestimate: prophylaxis, post-transplant drugs, social costs and deaths were left out<br>82% of cases were 15 years old or younger" + PT("mais que o dobro"),
    itens=["L2", "L13", "L14", "Q-o1"], lacuna=LAC + "'hepatitis A vaccine cost benefit': zero notas"),
 au("c-custo-svr", "Over 25 years of <b>hepatitis C</b> drugs the price per treatment rose, but the cost per {{c1::cure}} stayed stable, because the <u>response rate</u> rose in proportion",
    "A-aula", B["B1"], "Custo por SVR estável", 21, "lâminas 15-21; orientadora 3; Questões UC19 p1",
    extra="Cost per cure = cost per treatment ÷ cure rate<br>Sustained virological response (SVR) went from about 12% to 96%<br><br>" + IMG("custo-svr") + PT("cura (resposta virológica sustentada)"),
    itens=["L15", "L20", "Q-o3", "Q-u1"], lacuna=LAC + "'cost per SVR hepatitis C': zero notas"),
 au("c-valor", "Anchoring each new <b>hepatitis C</b> cure to the price paid for a cure decades earlier is {{c1::value-based}} pricing",
    "A-aula", B["B1"], "Precificação baseada em valor", 22, "lâmina 22",
    extra="The price follows the health gain, not research and development costs" + PT("baseada em valor"),
    itens=["L22"], lacuna=LAC + "'value-based pricing': zero notas"),
 au("c-impacto", "New <b>hepatitis C</b> antivirals cure almost everyone and the infection is common, so the same price per cure times <u>many patients</u> gives an unaffordable {{c1::budget impact}}",
    "A-aula", B["B1"], "Impacto orçamentário", 22, "lâmina 22; orientadora 4",
    extra="Even Switzerland and the United States could not treat every infected person" + PT("impacto orçamentário"),
    itens=["L22", "Q-o4"], lacuna=LAC + "'budget impact': zero notas"),
 au("c-qaly", "A <b>QALY</b> (quality-adjusted life year) adds the <u>time</u> spent in each health state multiplied by that state's {{c1::value}}, on a scale from 0 (death) to 1 (full health)",
    "A-aula", B["B1"], "QALY", 23, "lâmina 23; orientadora 5",
    extra="So 2 years at 0.5 count as 1 QALY, and treatments that prolong life or improve it share one unit" + PT("valor (peso da qualidade de vida)"),
    itens=["L23", "Q-o5"], lacuna=LAC + "'QALY quality-adjusted': zero notas no AnKing"),
 # ── B2 INN
 au("c-inn", "A <b>nonproprietary name</b> (INN) ends in a stem shared by drugs of similar action, so a prescriber recognizes the {{c1::class}} and avoids <u>combining</u> two similar drugs",
    "A-aula", B["B2"], "Função do sufixo INN", 26, "lâminas 25-27",
    extra="The WHO gives the name after the first use in humans; biologics receive one when well characterized" + PT("classe farmacológica"),
    itens=["L25", "L26", "L27"], lacuna=LAC + "'nonproprietary name stem': zero notas"),
 au("c-sufixos", ORG("Which <b>suffix</b> each protein drug takes:<br><br><u>Monoclonal antibody</u>: {{c1::-mab}}<br><u>Receptor fusion</u>: {{c1::-cept}}<br><u>Peptide</u>: {{c1::-tide}}"),
    "A-aula", B["B2"], "Sufixos de proteínas", 28, "lâminas 28-29",
    extra="The suffix tells the structure, and so the kind of target and how long it lasts" + PT("anticorpo monoclonal, receptor de fusão, peptídeo"),
    itens=["L28"], lacuna=LAC + "o AnKing tem -nib e -tinib, não o trio -mab/-cept/-tide"),
 au("c-partes-nome", "A <b>drug name</b> is read in parts: a free prefix, an infix for the {{c1::target}} and a stem for the class, as in fil-gra-stim, a granulocyte <u>colony-stimulating</u> factor",
    "R-detalhe", B["B2"], "Leitura do nome por partes", 30, "lâminas 30-31",
    extra="In romiplostim, 'mi' marks a mimetic and 'plo' the thrombopoietin receptor" + PT("alvo"),
    itens=["L30"], lacuna=LAC + "'filgrastim name stem': zero notas"),
 # ── B3 Estrutura e origem
 au("c-origem", ORG("Which <b>origin</b> each traditional infix marks:<br><br><u>-mo-</u>: {{c1::murine}}<br><u>-xi-</u>: {{c1::chimeric}}<br><u>-zu-</u>: {{c2::humanized}}<br><u>-u-</u>: {{c2::human}}"),
    "A-aula", B["B3"], "Infixo de origem", 35, "lâminas 33-35; orientadora 11; Questões UC19 p2",
    extra="Blue is mouse sequence, red is human: infliximab is chimeric, trastuzumab humanized, adalimumab human<br><br>" + IMG("origem") + PT("murino, quimérico, humanizado, humano"),
    itens=["L33", "Q-o11", "Q-u2"], lacuna=LAC + "o AnKing só cobra -xi- (1496864920755), associado abaixo"),
 au("c-imunogenicidade", "<b>Mouse</b> monoclonals provoked antibodies in 50 to 75% of patients, so replacing mouse parts with human ones lowers {{c1::immunogenicity}} and lengthens <u>half-life</u>",
    "A-aula", B["B3"], "Por que humanizar", 33, "Rang cap. 59; Questões UC19 p2",
    extra="A chimeric antibody (mouse Fab + human Fc) lasts about 5 times longer and activates human complement" + PT("imunogenicidade"),
    itens=["R1", "Q-u2"], lacuna=LAC + "'immunogenicity humanized murine': zero notas"),
 au("c-humanizado", "A <b>humanized</b> antibody keeps from the mouse only the {{c1::hypervariable}} regions, which <u>bind the antigen</u>",
    "A-aula", B["B3"], "O que o humanizado mantém", 34, "Rang cap. 59; lâminas 34, 36-37",
    extra="A chimeric keeps the whole mouse variable domain; a human antibody has no mouse sequence" + PT("regiões hipervariáveis"),
    itens=["R1", "L36"], lacuna=LAC + "'hypervariable humanized': zero notas"),
 au("c-hibridoma", "Fusing one <u>B-cell clone</u> with an <b>immortal tumor cell</b> gives a {{c1::hybridoma}}, which secretes one defined antibody indefinitely",
    "A-aula", B["B3"], "Hibridoma", 33, "Rang cap. 59",
    extra="The tumor cell supplies immortality and the lymphocyte the specificity (Milstein and Köhler, 1975)" + PT("hibridoma"),
    itens=["R2"], lacuna=LAC + "'hybridoma': zero notas no AnKing"),
 au("c-conjugado", "Attaching a <b>cytotoxic drug</b> to an antibody makes an antibody-drug {{c1::conjugate}}, which delivers it only to cells carrying the <u>antigen</u>",
    "A-aula", B["B3"], "Imunoconjugado", 32, "lâminas 32, 38-39",
    extra="Ado-trastuzumab emtansine is trastuzumab carrying a drug<br>Radionuclides and liposomes are targeted the same way" + PT("conjugado anticorpo-fármaco"),
    itens=["L32", "L38"], lacuna=LAC + "'antibody-drug conjugate': zero notas"),
 au("c-mab-vd", "A <b>monoclonal antibody</b> is large and polar, so it stays in plasma and interstitial fluid and has a {{c1::low}} apparent <u>volume of distribution</u>",
    "R-detalhe", B["B3"], "Vd baixo do anticorpo", 33, "banco UC19 p. 11 q3",
    extra="A small lipophilic molecule, by contrast, enters tissues and has the highest volume" + PT("baixo"),
    itens=["B11"], lacuna=LAC + "'monoclonal volume of distribution': zero notas"),
 # ── B4 Infixos de alvo
 au("c-alvo", ORG("Which <b>target</b> each infix names:<br><br><u>-ci-</u>: {{c1::circulatory}} system<br><u>-os-</u>: {{c1::bone}}<br><u>-ki-</u>: {{c1::interleukin}}<br><u>-tu-</u>: {{c2::tumor}}<br><u>-li(m)-</u>: {{c2::immune}} system"),
    "A-aula", B["B4"], "Infixo de alvo", 40, "lâmina 40; orientadora 14",
    extra="Bevacizumab (VEGF), denosumab (RANKL), ustekinumab (IL-12 and IL-23), rituximab (CD20), golimumab (TNF-α)<br>-vi- is viral and -bac- bacterial" + PT("sistema circulatório, osso, interleucina, tumor, sistema imune"),
    itens=["L40", "Q-o14"], lacuna=LAC + "o AnKing cobra cada anticorpo, não o infixo"),
 au("c-bezlo", "<b>Bezlotoxumab</b> neutralizes the <u>toxin</u> TcdB of Clostridioides difficile, so the toxin cannot bind colon cells and the infection is less likely to {{c1::recur}}",
    "R-detalhe", B["B4"], "Anticorpo antitoxina", 44, "lâminas 43-44; orientadora 14",
    extra="Raxibacumab, a human IgG1, treats and prevents inhalational anthrax<br>Bevacizumab is anti-VEGF, not antitoxin" + PT("recorrer"),
    itens=["L43", "Q-o14"], lacuna=LAC + "'bezlotoxumab raxibacumab': zero notas"),
 # ── B5 Biespecíficos e sufixos novos
 au("c-biespecifico", "A <b>bispecific</b> antibody with one arm on a tumor antigen and one on <u>CD3</u> pulls a {{c1::T cell}} onto the tumor cell, which it then kills",
    "A-aula", B["B5"], "Biespecífico recruta célula T", 49, "lâminas 46-49, 63-66",
    extra="Alveltamig binds two DLL3 epitopes plus CD3, holding on even when the tumor has little DLL3" + PT("linfócito T"),
    itens=["L46", "L63"], lacuna=LAC + "'bispecific CD3': zero notas"),
 au("c-faricimab", "<b>Faricimab</b> blocks both VEGF-A and angiopoietin-2, two drivers of retinal <u>leakage</u>, and its modified {{c1::Fc}} lowers systemic exposure",
    "R-detalhe", B["B5"], "Faricimab", 47, "lâmina 47",
    extra="Two targets make it a -mig antibody" + PT("porção Fc"),
    itens=["L47"], lacuna=LAC + "'faricimab': zero notas"),
 au("c-sufixos-2023", ORG("Which 2023 <b>suffix</b> each antibody format takes:<br><br><u>Unmodified</u>: {{c1::-tug}}<br><u>Engineered</u>: {{c1::-bart}}<br><u>Fragment</u>: {{c2::-ment}}<br><u>Multitarget</u>: {{c2::-mig}}"),
    "A-aula", B["B5"], "Sufixos novos da OMS", 55, "lâminas 53-63; orientadoras 12-13",
    extra="They replace -mab, because the format predicts function and half-life<br>Idarucizumab, a Fab fragment that reverses dabigatran, would be -ment" + PT("não modificado, modificado por engenharia, fragmento, multiespecífico"),
    itens=["L55", "L57", "L59", "L61", "Q-o12", "Q-o13"], lacuna=LAC + "'tug bart ment mig': zero notas"),
 # ── B6 Checkpoint
 au("c-checkpoint", ORG("Where each <b>checkpoint</b> brakes T cells:<br><br><u>CTLA-4</u>: {{c1::lymph node}}<br><u>PD-1</u>: {{c1::tumor}}"),
    "A-aula", B["B6"], "CTLA-4 × PD-1", 67, "lâminas 67-69; orientadora 15",
    extra="CTLA-4 acts in priming, PD-1 in the effector phase; blocking either releases the brake<br><br>" + IMG("checkpoint") + PT("linfonodo, tumor"),
    itens=["L67", "Q-o15"], lacuna=LAC + "o AnKing cobra o alvo de cada fármaco, não onde cada freio age"),
 au("c-ctla4", "On the activated T cell, <b>CTLA-4</b> binds B7 on the dendritic cell more strongly than the T cell's own costimulator {{c1::CD28}}, so blocking it restores <u>costimulation</u>",
    "A-aula", B["B6"], "CTLA-4 compete com CD28", 67, "lâmina 67; orientadora 15",
    extra="CTLA-4 rises 2 to 3 days after activation, to stop T-cell expansion" + PT("CD28"),
    itens=["L67", "Q-o15"], lacuna=LAC + "o NEBLI tem ipilimumab → CTLA-4 (associado), não a competição com CD28"),
 # ── B7 RTK
 au("c-egfr-tyr", "Binding of EGF makes the <b>EGF receptor</b> phosphorylate itself on {{c1::tyrosine}}, as the insulin and PDGF receptors do, so the <u>phosphorylated residue</u> is the signal",
    "A-aula", B["B7"], "Sinal por fosforilação de tirosina", 73, "lâminas 72-74; orientadora 6",
    extra="NGF (Levi-Montalcini) and EGF (Cohen) were the first growth factors, Nobel 1986" + PT("tirosina"),
    itens=["L72", "L73", "Q-o6"], lacuna=LAC + "'EGF receptor tyrosine phosphorylation': AnKing cobra RTK em geral, associado abaixo"),
 au("c-gama", "A tyrosine kinase moves the {{c1::gamma (γ)}} phosphate of <b>ATP</b> to a tyrosine <u>hydroxyl</u>, so a drug in the ATP site switches the kinase off",
    "A-aula", B["B7"], "Fosfato γ do ATP", 78, "lâmina 78; orientadora 6",
    extra="The human genome has 90 tyrosine kinase genes: 58 receptor and 32 non-receptor" + PT("fosfato gama"),
    itens=["L78", "Q-o6"], lacuna=LAC + "'gamma phosphate ATP tyrosine': zero notas"),
 au("c-rtk-passos", ORG("How a <b>receptor tyrosine kinase</b> signals:<br><br><u>Ligand binds</u>: {{c1::dimerization}}<br><u>Kinases cross-act</u>: {{c1::autophosphorylation}}<br><u>Docking sites</u>: {{c2::recruitment}} of signaling proteins"),
    "V-pilar", B["B7"], "Ativação do RTK", 77, "lâminas 76-77, 82-83; Questões UC19 p3",
    extra="Phosphotyrosines are docking sites for proteins that carry the signal on<br><br>" + IMG("rtk") + PT("dimerização, autofosforilação, recrutamento"),
    itens=["L76", "L82", "Q-u3"], lacuna=LAC + "AnKing cobra monômero e dímero (associados), não a sequência"),
 au("c-fgf", "<b>FGF</b> cannot dimerize its receptor alone and needs the accessory {{c1::heparan sulfate}}, whereas VEGF and PDGF are <u>homodimers</u> that bridge two receptors",
    "R-detalhe", B["B7"], "Estratégias de dimerização", 81, "lâminas 79-81",
    extra="Growth hormone and erythropoietin bind two receptors at once (1:2)" + PT("sulfato de heparana"),
    itens=["L79"], lacuna=LAC + "'FGF heparan sulfate': zero notas"),
 au("c-insulina-dimero", "Most <b>receptor tyrosine kinases</b> are monomers that pair when the ligand binds, but the insulin receptor is already an α2β2 dimer held by {{c1::disulfide}} bonds",
    "A-aula", B["B7"], "Receptor de insulina pré-dimerizado", 84, "lâmina 84; orientadora 7",
    extra="Insulin then rearranges the dimer and raises autophosphorylation, so both active forms are dimers" + PT("pontes dissulfeto"),
    itens=["L84", "Q-o7"], lacuna=LAC + "o AnKing cobra 'monomer/dimer', não as pontes dissulfeto"),
 au("c-egfr-super", "<b>EGFR</b> overexpressed in epithelial tumors signals growth even with little EGF, because more receptors in the membrane form more {{c1::dimers}}",
    "A-aula", B["B7"], "Superexpressão do EGFR", 75, "lâmina 75",
    extra="The EGFR family is EGFR, HER2 (ERBB2), HER3 and HER4" + PT("dímeros"),
    itens=["L75"], lacuna=LAC + "'EGFR overexpression dimer': zero notas"),
 au("c-rtk-onco", ORG("How a <b>receptor tyrosine kinase</b> stays <u>on</u> in cancer:<br><br>Point change: {{c1::mutation}}<br>Too many copies: {{c1::amplification}}<br>Gene fusion: {{c1::rearrangement}}<br>Own ligand: {{c2::autocrine}} activation"),
    "A-aula", B["B7"], "Ativação oncogênica do RTK", 85, "lâminas 85-86, 90-91; orientadora 8",
    extra="Each keeps the kinase active without the normal ligand; tyrosine phosphatases normally switch it off<br><br>" + IMG("rtk-onco") + PT("mutação, amplificação, rearranjo, ativação autócrina"),
    itens=["L85", "L90", "Q-o8"], lacuna=LAC + "o AnKing cobra exemplos (KIT, RET), não as formas de ativação"),
 # ── B8 Inibidores
 au("c-pequena", "A <b>small-molecule</b> kinase inhibitor enters the cell and blocks the kinase from <u>inside</u>, whereas a large {{c1::antibody}} acts outside on the receptor or its ligand",
    "A-aula", B["B8"], "Pequena molécula × anticorpo", 87, "lâmina 87; Rang Fig. 55.8",
    extra="Trastuzumab binds HER2 and bevacizumab VEGF outside; imatinib and erlotinib block kinases inside" + PT("anticorpo"),
    itens=["L87", "R3"], lacuna=LAC + "'small molecule versus antibody': zero notas"),
 au("c-tki-tipos", ORG("Where each <b>kinase inhibitor</b> type binds:<br><br><u>Active</u> form, ATP site: {{c1::type I}}<br><u>Inactive</u> form, beside ATP: {{c1::type II}}<br>Cysteine bond: {{c2::covalent}}"),
    "A-aula", B["B8"], "Tipos de inibidor", 89, "lâminas 88-89; orientadora 9",
    extra="Imatinib and nilotinib are type II<br><br>" + IMG("tki-tipos") + PT("tipo I, tipo II, covalente"),
    itens=["L88", "Q-o9"], lacuna=LAC + "'type II kinase inhibitor': zero notas"),
 au("c-bcr-abl", "The <b>BCR-ABL</b> fusion leaves the ABL tyrosine kinase {{c1::constitutively}} active, so myeloid stem cells proliferate and <u>resist apoptosis</u>",
    "V-pilar", B["B8"], "Consequência da fusão BCR-ABL", 92, "lâminas 92-93; orientadora 9",
    extra="Found in 95% of chronic myeloid leukemia and 15 to 30% of acute lymphoblastic leukemia (proteins p190 and p210)<br><br>" + IMG("bcr-abl") + PT("constitutivamente"),
    itens=["L92", "Q-o9"], lacuna=LAC + "o NEBLI tem t(9;22) (associado), não a consequência"),
 au("c-imatinib-sel", "<b>Imatinib</b> spares normal cells because BCR-ABL exists only in the leukemic cells, whose survival {{c1::depends}} on its <u>kinase activity</u>",
    "V-pilar", B["B8"], "Seletividade do imatinib", 94, "lâmina 94; Rang cap. 55",
    extra="It is oral, with a half-life of about 18 hours, and binds the inactive form" + PT("depende"),
    itens=["L94", "R4", "Q-o9"], lacuna=LAC + "o AnKing cobra o alvo, não a razão da seletividade"),
 au("c-t315i", "The <b>T315I</b> mutation changes the <u>gatekeeper</u> residue of the ATP pocket, so imatinib and second-generation inhibitors no longer fit and only {{c1::ponatinib}} works",
    "A-aula", B["B8"], "T315I e ponatinib", 98, "lâminas 96, 98; orientadora 10; Questões UC19 p4",
    extra="About 16% of imatinib-resistant patients carry it, and ponatinib is reserved for them" + PT("ponatinibe"),
    itens=["L96", "L98", "Q-o10", "Q-u4"], lacuna=LAC + "'T315I ponatinib': zero notas"),
 au("c-geracoes", ORG("Which <b>BCR-ABL inhibitor</b> belongs to each generation:<br><br><u>First</u>: {{c1::imatinib}}<br><u>Second</u>: {{c1::dasatinib}} and nilotinib<br><u>Third</u>: {{c2::ponatinib}}"),
    "A-aula", B["B8"], "Gerações de inibidores", 95, "lâminas 95-98",
    extra="Second-generation drugs still bind most imatinib-resistant mutants, and dasatinib is about 325 times more potent<br><br>" + IMG("resposta-citogenetica") + PT("imatinibe, dasatinibe, ponatinibe"),
    duplicacao_ok="ganho: situa cada geração; c-t315i cobra por que só o ponatinib vence a T315I",
    itens=["L95", "L96", "L98"], lacuna=LAC + "o AnKing tem imatinib/dasatinib, não as gerações"),
 # ── AnKing
 ak("ak-xi", 1496864920755, "A-step", B["B3"], "Infixo -xi- = quimérico", 33, "lâmina 33", itens=["L33"]),
 ak("ak-soro", 1509300563305, "A-step", B["B3"], "Quimérico causa doença do soro", 33, "Rang: imunogenicidade do murino", itens=["R1"]),
 ak("ak-rituximab-quim", 1509299512818, "A-step", B["B4"], "Rituximab quimérico", 51, "lâmina 51", itens=["L51"]),
 ak("ak-rituximab-cd20", 1509299648024, "A-step", B["B4"], "Rituximab anti-CD20", 51, "lâmina 51", itens=["L51"]),
 ak("ak-mepolizumab", 1579659417265, "R-detalhe", B["B4"], "Mepolizumab anti-IL-5", 51, "lâmina 51", itens=["L51"]),
 ak("ak-omalizumab", 1474580948335, "R-detalhe", B["B4"], "Omalizumab anti-IgE", 52, "lâmina 52", itens=["L51"]),
 ak("ak-palivizumab", 1506457932361, "A-step", B["B4"], "Palivizumab contra proteína F do VSR", 41, "lâmina 41", itens=["L41"]),
 ak("ak-denosumab", 1495730440382, "A-step", B["B4"], "Denosumab age como osteoprotegerina", 45, "lâmina 45", itens=["L45"]),
 ak("ak-bevacizumab", 1509301756101, "A-step", B["B4"], "Bevacizumab anti-VEGF", 40, "lâmina 40; orientadora 14", itens=["L40", "Q-o14"]),
 ak("ak-ustekinumab", 1489968541246, "R-detalhe", B["B4"], "Ustekinumab anti-IL-12/23", 40, "lâmina 40 (-ki-)", itens=["L40"]),
 ak("ak-etanercept", 1489968446315, "A-step", B["B4"], "Etanercept receptor solúvel isca", 50, "lâmina 50", itens=["L50"]),
 ak("ak-pembro", 1495599072939, "A-step", B["B6"], "Pembrolizumab anti-PD-1", 67, "lâmina 67", itens=["L67"]),
 ak("ak-pdl1", 1495599620681, "A-step", B["B6"], "Tumor aumenta PD-L1", 67, "lâminas 67-69", itens=["L67"]),
 ak("ak-anti-pdl1", 1582764939400, "A-step", B["B6"], "Anti-PD-L1 ligam PD-L1 no tumor", 68, "lâminas 67-69", itens=["L67"]),
 ak("ak-nivolumab", 1582764819566, "A-step", B["B6"], "Nivolumab anti-PD-1", 67, "lâmina 68", itens=["L67"]),
 ak("ak-rtk", 1461866207939, "A-step", B["B7"], "RTK tem atividade quinase intrínseca", 76, "lâminas 76, 82-83", itens=["L76", "L82"]),
 ak("ak-rtk-monomero", 1461866925105, "A-step", B["B7"], "RTK monômero dimeriza e se autofosforila", 84, "lâmina 84", itens=["L84"]),
 ak("ak-insulina-beta", 1462128120927, "R-detalhe", B["B7"], "Insulina autofosforila subunidades β", 84, "lâmina 84", itens=["L84"]),
 ak("ak-her2", 1509302652566, "A-step", B["B7"], "HER2 é receptor da família do EGF", 75, "lâmina 75", itens=["L75"]),
 ak("ak-trastuzumab", 1495735525371, "A-step", B["B7"], "Trastuzumab impede dimerização do HER2", 75, "lâmina 75; Rang Fig. 55.8", itens=["L75", "R3"]),
 ak("ak-cetuximab", 1509301097672, "R-detalhe", B["B8"], "Cetuximab anti-EGFR", 87, "Rang Fig. 55.8", itens=["R3"]),
 ak("ak-erlotinib", 1509297794322, "R-detalhe", B["B8"], "Erlotinib inibe a quinase do EGFR", 87, "Rang Fig. 55.8", itens=["R3"]),
 ak("ak-tinib", 1509296561348, "A-step", B["B8"], "Sufixo -tinib", 87, "lâmina 87 (nome)", itens=["L87"]),
 ak("ak-imatinib-comp", 1495818787111, "V-prova", B["B8"], "Imatinib compete na BCR-ABL", 94, "lâmina 93-94; orientadora 9", itens=["L94", "Q-o9"]),
 ak("ak-imatinib-lmc", 1509296694186, "A-step", B["B8"], "Imatinib trata LMC t(9;22)", 94, "lâmina 94", itens=["L94"]),
 # ── Associados (cópias vivas)
 sh(1794499373685, "azul", B["B4"], "Infliximab anti-TNF-α (UC07)", 50, "lâmina 50", itens=["L50"]),
 sh(1792240189993, "rosa", B["B4"], "Tocilizumab anti-receptor de IL-6 (UC03)", 51, "lâmina 51", itens=["L51"]),
 sh(1791625428907, "azul", B["B6"], "Ipilimumab anti-CTLA-4 (UC03)", 67, "lâmina 67", itens=["L67"]),
 sh(1792166971544, "azul", B["B6"], "PD-1 mantém tolerância periférica (UC03)", 67, "lâmina 69", itens=["L67"]),
 sh(1792240370772, "azul", B["B7"], "Autofosforilação do receptor de insulina recruta IRS-1 (UC08)", 76, "lâmina 76", itens=["L76"]),
 sh(1794547847527, "azul", B["B7"], "RTK dímero (receptor de insulina)", 84, "lâmina 84", itens=["L84"]),
 sh(1794626575550, "azul", B["B7"], "Tirosina quinase não receptora (UC08)", 78, "lâmina 78", itens=["L78"]),
 sh(1795185238527, "rosa", B["B7"], "Vias abaixo da tirosina quinase (UC03)", 76, "lâmina 76", itens=["L76"]),
 sh(1795185240379, "verde", B["B8"], "t(9;22) cromossomo Filadélfia (UC03)", 92, "lâmina 92", itens=["L92"]),
]

ESCOPO = {"objetivo": "Farmacoeconomia, leitura do nome e do mecanismo dos anticorpos monoclonais, e receptores e inibidores de tirosina quinase",
          "centrais": [(c["alvo"], c["key"]) for c in CARDS if str(c.get("cod", "")).startswith("V-")],
          "exemplos": [("hepatite A e C como exemplos de custo-benefício e custo por cura", "c-custo-svr")],
          "outras_aulas": [("checkpoint e oncogenes", "UC03 Imunologia e Patologia 76/79")]}
for _k in ("ak-rtk-monomero", "ak-pembro", "ak-pdl1", "ak-her2", "ak-trastuzumab", "ak-palivizumab", "ak-omalizumab", "ak-denosumab", "ak-etanercept", "ak-rtk", "ak-imatinib-comp"):
    REESCRITA_MOTIVOS.setdefault(_k, {}).setdefault("Extra", "crédito de foto/fonte retirado do Extra (regra dos créditos); conteúdo e imagem iguais")
for _c in CARDS:
    if _c["kind"] == "compartilhado":
        _m = "cópia NEBLI viva de outra aula; associada sem mudar nada nesta aula"
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).update({"Text": _m, "Extra": _m})
import json as _json
_R = _json.loads((HERE / "revisao-fix.json").read_text(encoding="utf-8"))
def _org(t):
    p = '<div data-nebli-organizacao="true">'
    return ORG(t[len(p):-len("</div>")]) if t.startswith(p) else t
for _c in CARDS:
    if _c["key"] in _R["fix"]:
        _t, _x = _R["fix"][_c["key"]]
        _c["text"] = _org(_t); _c["extra"] = _x + "<br><br>"
    if _c["key"] == "c-insulina-dimero" and "c-insulina-dimero" not in _R["fix"]:
        _c["extra"] = "Insulin then rearranges the dimer and raises autophosphorylation, so both active forms are dimers<br><br>" + IMG("insulina-dimero") + PT("pontes dissulfeto")
_NEW = {"L38": ("c-biossimilar", "R-detalhe", "B3", "Biossimilares não intercambiáveis", 39, "lâmina 39"),
        "L41": ("c-ansuvimab", "R-detalhe", "B4", "Ansuvimab anti-Ebola", 42, "lâminas 41-42"),
        "L55": ("c-ta", "R-detalhe", "B5", "Infixo -ta- desde 2017", 56, "lâmina 56"),
        "L76": ("c-rtk-estrutura", "A-aula", "B7", "Arquitetura do RTK", 77, "lâminas 76-77")}
for _it, (_k, _cod, _b, _alvo, _sl, _mot) in _NEW.items():
    _t, _x = _R["new"][_it]
    CARDS.append(au(_k, _org(_t), _cod, B[_b], _alvo, _sl, _mot, extra=_x + "<br><br>", itens=[_it],
                    lacuna=LAC + "item apontado pelo revisor; nenhum AnKing cobre"))
_AKT = _json.loads((HERE / "ak-texto.json").read_text(encoding="utf-8"))
for _c in CARDS:
    if _c["key"] in _AKT:
        _c["text"] = _AKT[_c["key"]]
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = "formatação tirada de dentro da lacuna (gate de forma); lacuna longa encurtada no ranibizumab, ustekinumab e soro; mesmo fato"
for _c in CARDS:
    if _c["kind"] == "autoral" and not _c.get("busca"):
        _c["busca"] = BUSCA + "Busca por significado do próprio card em busca/semantica.jsonl (chave " + _c["key"] + "). " + _c.get("lacuna", "")
finalizar(CARDS, HERE, BUSCA)
