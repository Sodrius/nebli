"""Propostas offline; este módulo não escreve no Anki."""
EDIT = {}
def put(nid, text=None, extra=None, **kw):
    e = dict(kw)
    if text is not None: e['Text'] = text
    if extra is not None: e['extra_texto'] = extra
    EDIT[nid] = e

put(1791000315902, extra='Claudins form the selective <b>paracellular pores</b>; different claudins favor different ions<br>Occludin helps regulate the seal, while ZO proteins anchor the junction to actin')
put(1791625422408, '<b>Microbe-activated APCs</b> release {{c1::IL-12}}, driving <u>Th1 differentiation and NK-cell IFN-γ production</u>', 'IL-12 links early microbial recognition to macrophage activation<br>IL-2 instead expands antigen-activated T cells; it does not specify the Th1 program')
put(1791625422907, extra='<b>Double-negative</b> means neither CD4 nor CD8 is expressed yet<br>RAG rearranges the TCR β chain; a working pre-TCR triggers proliferation and progression to the CD4⁺CD8⁺ stage')
put(1791625423557, extra='Self-peptide–MHC binding supplies a <b>survival signal</b> during positive selection<br>Without that signal the thymocyte undergoes apoptosis; strong self-reactivity instead triggers negative selection')
put(1791625425478, extra='Infected tissue is usually patrolled by <b>effector T cells</b>, whereas naive T cells circulate through lymph nodes<br>Langerhans cells carry skin antigen to the draining node, increase costimulation and prime the naive cells there')
put(1791625427783, '<b>Memory T cells</b> persist after antigen clearance because {{c1::IL-7}} supplies <u>survival signals</u>', 'IL-15 also supports homeostatic renewal, especially of memory CD8 cells<br>Recall is faster because antigen-specific precursors are more numerous and already carry an effector-ready program')
put(1791625427907, extra='<b>CCR7 and CD62L</b> guide central memory cells back into lymph nodes, where they proliferate on recall<br>Effector memory cells lack CCR7 and rapidly supply effector functions at peripheral sites; tissue-resident memory cells remain in the tissue')
put(1791625428782, extra='CTLA-4 binds B7 more avidly than <b>CD28</b>, reducing access to costimulation<br>Tregs also remove B7 from APCs, so nearby T cells receive less of the second activation signal')
put(1791625433908, extra='<b>NK cells</b> supply IFN-γ early in response to IL-12, before antigen-specific T cells expand<br>Th1 cells sustain macrophage activation later; activated CD8 T cells can also produce IFN-γ')
put(1791625435532, extra='<b>IL-10</b> reduces macrophage and dendritic-cell IL-12 production and costimulation<br>This weakens Th1 activation, while TGF-β directly restrains T-cell proliferation')
put(1791629595622, extra='Antigen binding changes pentameric IgM from a flat to a <b>staple-like shape</b>, exposing clustered Fc sites for C1q<br>One surface-bound IgM can initiate the classical pathway; soluble IgM normally cannot')
put(1791780602055, '<b>Commensal-derived butyrate</b> inhibits histone deacetylases in T cells, favoring {{c1::FOXP3}} expression and <u>regulatory T-cell development</u>', 'More Tregs restrain inflammation against food and commensals<br>Butyrate also fuels colonocytes, helping maintain the epithelial barrier', audit_deck=True)
put(1792166970267, '<b>Self-reactive lymphocytes</b> deleted during development undergo {{c1::central}} tolerance; mature clones restrained by <u>anergy or Tregs</u> undergo {{c1::peripheral}} tolerance', 'Central tolerance acts in thymus or bone marrow before mature cells enter circulation<br>Peripheral mechanisms control clones that escape deletion; B cells can also edit their receptor centrally')
put(1792330093160, extra='Sensory neuron cell bodies lie in the <b>dorsal root ganglion</b><br>Their central axons enter the spinal cord through the posterior root; the anterior root carries motor output')
put(1792351095459, extra='The sigmoid sinus continues through the <b>jugular foramen</b> into the superior bulb of the internal jugular vein<br>The inferior petrosal sinus also drains into that bulb')
put(1792588686967, 'Na <b>via eferente visceral</b>, o neurônio pré-ganglionar sai do {{c1::SNC}} e faz sinapse no {{c1::gânglio autônomo}}, de onde o pós-ganglionar segue até a víscera', 'The ganglion contains the second neuron, whose axon reaches smooth muscle, cardiac muscle or a gland<br>This two-neuron chain allows the CNS to modulate visceral output through a peripheral relay')
put(1792697440304, 'No <b>cerebelo</b>, cada {{c1::lóbulo}} reúne várias <u>folhas</u> e é separado dos vizinhos por fissuras mais profundas', 'Lobules group into lobes: the primary fissure separates anterior from posterior, and the posterolateral fissure isolates the flocculonodular lobe')
put(1792753608341, extra='A <b>latent genome persists</b> in a surviving cell while productive replication is suppressed<br>Reactivation restarts viral gene expression and virion production; herpesviruses are classic examples, but their latent gene programs differ')
put(1792753612016, extra='CD8 T cells recognize viral peptides on <b>MHC I</b> and kill infected hepatocytes by perforin/granzymes and Fas signaling<br>HBV itself is largely noncytopathic; a stronger immune attack can clear infection while producing acute hepatitis')
put(1792756972610, '<b>Rotavirus diarrhea</b><br><br><u>Electrolyte release</u> driven by <b>NSP4</b>: {{c1::secretory}}<br><u>Unabsorbed sugar</u> after <b>lactase loss</b>: {{c1::osmotic}}', 'NSP4 raises intracellular Ca²⁺ and promotes secretion<br>Villus injury reduces lactase, leaving lactose in the lumen to retain water; both mechanisms contribute')
put(1792787433932, '<b>Viral virulence</b>, by the advantage gained:<br><br>More infectious <u>progeny</u>: {{c1::replication}}<br>Access to a host <u>niche</u>: {{c1::colonization}}<br>Escape from host <u>defenses</u>: immune {{c1::evasion}}', 'NSP4 illustrates direct tissue dysfunction: it promotes intestinal secretion<br>Virulence can reflect increased viral numbers, access to susceptible cells or reduced immune clearance')
put(1793784423639, elogio=True)
put(1793784427166, extra='Gut microbial antigens resemble <b>ABO sugars</b>, so anti-A/anti-B arise without prior transfusion<br>Rh is a protein antigen requiring exposure; anti-D is usually IgG and can cross the placenta, whereas IgM cannot')
put(1793786649454, '<b>Histamine</b> raises endothelial Ca²⁺ through {{c1::H1}} receptors, making <u>venular endothelial cells contract and leak plasma</u>', 'Endothelial gaps allow protein-rich fluid to leave the circulation, producing edema<br>H1 also contracts bronchial smooth muscle; endothelial nitric oxide contributes to arteriolar dilation')
put(1793802187379, extra='Arteriolar dilation raises inflow, and venous constriction can raise upstream <b>capillary hydrostatic pressure</b><br>Histamine also opens postcapillary venular gaps, so protein leakage adds to edema')
put(1793875228027, 'During <b>matrix breakdown</b>, heparan sulfate releases {{c1::FGF-2}}, stimulating <u>nearby endothelial growth</u> at the injury site')
put(1793875231698, 'When a healing <b>surgical wound</b> cannot withstand tension and its edges <u>separate again</u>, the complication is {{c1::dehiscence}}', 'Immature collagen provides little tensile strength, so raised abdominal pressure can pull the wound apart<br>Evisceration additionally means protrusion of viscera through the opening')
put(1793984247575, extra='<b>FGF-2 binds heparan sulfate</b> in the matrix, which stores it and helps present it to its receptor<br>Injury releases this local reservoir, stimulating endothelial growth and migration as well as fibroblast proliferation')
put(1794313583505, '<b>Palatine tonsil crypts</b> trap material from the mouth, bringing antigen close to {{c1::lymphoid follicles}} beneath <u>stratified squamous epithelium</u>', 'Crypts enlarge antigen-contact area<br>The pharyngeal tonsil is mainly covered by respiratory epithelium, so squamous epithelium is not a rule for every tonsil')
put(1794313583756, extra='<b>Intraepithelial T cells</b> detect infected or stressed epithelial cells and can kill them before microbes cross the barrier<br>Both conventional αβ and unconventional γδ populations occur; their proportions vary by intestinal region and species')
put(1794313585305, '<b>Intestinal macrophages</b> release {{c1::IL-10}}, restraining <u>APC activation and inflammatory cytokines</u> despite constant exposure to commensals', 'Tolerance requires active suppression rather than simply hiding microbial receptors<br>Barrier invasion adds danger signals and recruits inflammatory cells, shifting the response toward defense')
put(1794313585805, '<b>Gut dendritic-cell IDO</b> consumes {{c1::tryptophan}}, limiting <u>local effector T-cell proliferation</u> and favoring regulation', 'IDO means indoleamine 2,3-dioxygenase<br>Tryptophan depletion and its metabolites restrain effector cells and help establish a regulatory environment')
put(1794313586058, '<b>Gut dendritic cells</b> present food antigens with <u>TGF-β and retinoic acid</u>, inducing {{c1::regulatory T cells}} instead of an inflammatory response', 'Retinoic acid reinforces FOXP3 induction and imprints gut-homing receptors<br>During infection, activated dendritic cells increase costimulation and inflammatory cytokines, allowing defense against pathogens')
put(1794313587104, extra='<b>IL-10 restrains intestinal APCs</b>, reducing inflammatory cytokines and T-cell activation against commensals<br>Without this brake, ordinary microbial stimulation can maintain destructive colitis; severity depends on the microbial environment')
put(1794313587889, 'In the <b>anterior chamber of the eye</b>, {{c1::TGF-β}} in the aqueous humor <u>suppresses T-cell activation</u>, limiting inflammation that would impair vision', 'Immune privilege also involves barriers and local inhibitory ligands<br>Fas ligand can eliminate activated lymphocytes, while PD-L1 inhibits their activation; the cornea is normally avascular')
put(1794323273167, '<b>Intestinal dendritic cells</b> can extend processes <u>between epithelial cells</u> to sample luminal antigen while preserving the seal with {{c1::tight junctions}}', 'This transepithelial route samples antigen without transport through an M cell<br>Its extent depends on the dendritic-cell population and local conditions')
put(1794323273817, '<b>Food-antigen presentation</b> with <u>TGF-β and retinoic acid</u> induces gut Tregs, suppressing later systemic responses to the same protein: {{c1::oral tolerance}}', 'The effect is antigen-specific: regulatory cells restrain responses to that protein rather than shutting down all immunity<br>Deletion and anergy of antigen-specific T cells can contribute, depending on dose and exposure')
put(1794421452183, extra='Basal nuclei alter <b>thalamocortical drive</b> rather than directly commanding spinal motor neurons<br>Direct-pathway disinhibition helps select a movement, while indirect-pathway inhibition suppresses competing movements')
put(1794421452244, extra='The putamen and globus pallidus look like one <b>lens-shaped mass</b>, hence the macroscopic name<br>Functionally, the putamen receives cortical input, whereas the internal pallidal segment is a major output nucleus')
put(1794495625017, extra='The bleeding vessel follows its attachment: middle meningeal artery against skull, <b>bridging veins</b> crossing toward dural sinuses<br>Ruptured cerebral aneurysms spill blood into CSF around the brain, in the subarachnoid space')
put(1794508491884, '<b>Intestinal and hepatic CYP3A</b> oxidizes many drugs <u>before they reach systemic blood</u>, contributing to {{c1::first-pass metabolism}}', 'CYP3A4/5 are cytochrome P450 enzymes in enterocytes and hepatocytes<br>Inhibiting them can increase oral drug exposure; inducing them can reduce it', dessuspender=True)
put(1794688531431, 'O <b>peritônio</b> produz líquido que permite o <u>deslizamento das vísceras</u>; seu epitélio pavimentoso simples chama-se {{c1::mesotélio}}', 'Mesothelial cells overlie connective tissue, together forming a serous membrane<br>The parietal layer lines the wall and the visceral layer covers organs')
put(1794688531685, 'A dor do <b>peritônio parietal</b> é <u>bem localizada</u> porque seus aferentes acompanham os nervos {{c1::somáticos}} da parede', 'Somatic afferents preserve a precise body-wall map<br>Visceral afferents converge with somatic inputs in the spinal cord, producing poorly localized or referred pain')
put(1794688531940, 'O <b>peritônio visceral</b> gera dor quando a víscera sofre {{c1::distensão}} ou {{c1::irritação química}}, com localização <u>pouco precisa</u>', 'Stretch and inflammatory mediators activate visceral afferents<br>Light touch, cutting and temperature are much less effective stimuli than for parietal peritoneum')
put(1794688532287, '<b>Dor visceral referida</b>, pela origem embrionária:<br><br>Intestino <b>anterior</b>: região {{c1::epigástrica}}<br>Intestino <b>médio</b>: região {{c1::umbilical}}<br>Intestino <b>posterior</b>: região {{c1::hipogástrica}}', 'Visceral and somatic afferents converge on spinal neurons, so visceral pain is perceived in corresponding midline dermatomes<br>Parietal irritation later produces more precisely localized pain')
put(1794688534688, extra='The two peritoneal layers enclose a <b>neurovascular route</b> from posterior wall to bowel<br>This suspends the intestine while allowing mobility and preserving its blood supply')
put(1794688540912, 'Atrás do <b>estômago</b> e do <b>omento menor</b>, o espaço que permite seu deslizamento é a {{c1::bolsa omental}}', 'Also called the lesser sac<br>It communicates with the greater sac through the omental foramen, behind the free edge of the lesser omentum')
put(1794688544011, 'A <b>raiz do mesentério</b> cruza obliquamente o andar infracólico e o divide nos espaços {{c1::direito}} e {{c1::esquerdo}}', 'Paracolic gutters lie lateral to the ascending and descending colon<br>They connect abdominal compartments with the pelvis, allowing fluid and infection to spread')
put(1794688545690, extra='The <b>omental foramen</b> opens into the greater sac near the liver and duodenum<br>Fluid may then reach subhepatic spaces and the right paracolic gutter; the route is not a direct tube from bursa to gutter')
put(1794688546189, 'A reflexão do <b>peritônio</b> ao redor do duodeno e do ceco forma pequenas bolsas de fundo cego, os {{c1::recessos}} peritoneais', 'Their openings can admit a bowel loop, creating an internal hernia<br>They are potential pockets of the peritoneal cavity, not spaces inside solid organs')
put(1794688546690, 'Na <b>mulher</b>, a cavidade peritoneal comunica-se com o exterior pela tuba uterina, cujo {{c1::óstio abdominal}} se abre <u>junto às fímbrias</u>', 'The route continues through uterine tube, uterus and vagina<br>This connection permits ascending infection; the male peritoneal cavity is closed')
put(1794688546936, 'Na parede anterior, o <b>úraco obliterado</b> eleva a prega umbilical {{c1::mediana}}, e as <b>artérias umbilicais obliteradas</b> elevam as {{c1::mediais}}', 'The lateral folds instead contain patent inferior epigastric vessels<br>These landmarks delimit supravesical and inguinal fossae')
put(1794688547189, extra='The <b>urachus</b> linked fetal bladder to umbilicus; its remnant is the median umbilical ligament<br>Do not confuse this single midline fold with the paired medial folds over obliterated umbilical arteries')
put(1794688547510, extra='The distal <b>umbilical artery</b> becomes a fibrous cord after birth and raises the medial fold<br>Its proximal patent part supplies superior vesical branches; inferior epigastric vessels lie under the lateral fold')
put(1794688547763, extra='Unlike the obliterated fetal vessels beneath the medial folds, <b>inferior epigastric vessels remain patent</b><br>The lateral inguinal fossa and deep inguinal ring lie lateral to them')
put(1794688550087, 'O líquido entre as lâminas do <b>peritônio</b> permite que as vísceras deslizem com {{c1::pouco atrito}}, mesmo durante <u>peristaltismo e respiração</u>', 'Mesenteries suspend organs and carry vessels and nerves<br>Omentum and peritoneal immune cells also help contain local infection; thermal insulation is not the defining peritoneal function')
put(1794850942873, 'A raiz do <b>mesocolo transverso</b> fixa o colo à parede posterior cruzando <u>anteriormente</u> o {{c1::duodeno}} e o {{c1::pâncreas}}', 'This attachment separates supracolic from infracolic compartments<br>It continues toward the left colic flexure along the anterior pancreatic border')
put(1794850943019, '<b>Bolsa omental</b>, estruturas em suas paredes:<br><br><b>Anterior</b>: estômago e {{c1::omento menor}}<br><b>Posterior</b>: peritônio sobre o {{c1::pâncreas}}<br><b>Superior</b>: lobo {{c1::caudado}} do fígado', 'The spleen and its peritoneal ligaments bound the left side<br>The omental foramen connects its right side to the greater sac')

put(1791000311352, extra='Water moving <b>between enterocytes</b> carries dissolved ions through the same pathway<br>This bulk flow differs from diffusion down an ion concentration gradient or transport through an ion channel', imagem='hi01-trans-paracelular.png')
put(1791023354943, extra='At rest, <b>submandibular glands</b> supply most saliva; parotid contribution rises markedly during stimulation', tabela_saliva=True)
put(1792328896320, extra='Inerva músculos <b>intrínsecos do dorso</b> e a pele adjacente', conferir_io=True)
put(1792338888267, extra='Comanda os músculos da <b>expressão facial</b>', layout_io=True)
put(1792338896538, **{'Nome PT':'Núcleo espinal do acessório', 'Pergunta':'', 'Sinonimos':'Núcleo espinal do nervo acessório; Nucleus nervi accessorii; Nucleus nervi cranialis XI'}, extra='Envia fibras motoras ao <b>esternocleidomastóideo</b> e ao trapézio', refazer_rotulo=True)
put(1792345987491, extra='Relacionam a formação reticular à <b>ativação cortical</b>', refazer_seta=True, layout_io=True)
put(1792439723323, extra='Suas reflexões formam a <b>foice</b> e o tentório', layout_io=True)
put(1792659607326, '<b>Hepatic acini</b> receive blood from terminal portal venules and hepatic arterioles, then drain toward {{c1::central veins}}', 'The acinus maps the <b>oxygen gradient</b> from periportal zone 1 to centrilobular zone 3<br>A portal lobule instead groups tissue by bile drainage into one bile duct', imagem='88e6f391ba20815528648cf0741def8d.webp')
put(1793199689805, pedido_novo='citocinas-ativacao')
put(1793986734608, '<b>Platelet ADP signaling</b><br><br><b>P2Y₁</b> mobilizes Ca²⁺, initiating {{c1::shape change}}<br><b>P2Y₁₂</b> lowers cAMP, sustaining {{c1::aggregation}}', 'P2Y₁ couples to Gq; P2Y₁₂ couples to Gi<br>The two receptors cooperate, so calcium-dependent shape change should not be attributed to P2Y₁₂ alone')
put(1794688535188, '<b>Pregas peritoneais</b>, pela fixação:<br><br>Víscera à <b>parede posterior</b>: {{c1::mesos}}<br>Estômago às <b>estruturas vizinhas</b>: {{c1::omentos}}<br>Órgão a <b>órgão</b>: {{c2::ligamentos}}', 'These are overlapping anatomical names for double peritoneal folds<br>They convey vessels and nerves while supporting organs', dividir='formacoes')
put(1794688538045, **{'Nome PT':'Ligamento gastroesplênico'}, refazer_referencia=True)
put(1794688545432, extra='The numbered routes in the figure are:<br><b>1</b> right paracolic gutter; <b>2</b> left paracolic gutter<br><b>5</b> subphrenic spaces; <b>6</b> hepatorenal recess (Morison pouch)', legenda_conferir=True)
put(1794688823157, '<b>Mesos</b>, pela víscera que sustentam:<br><br>Alças do <b>delgado</b>: {{c1::mesentério}}<br><b>Colo transverso</b>, entre os andares: {{c1::mesocolo transverso}}<br>Alça do <b>sigmoide</b>: {{c2::mesocolo sigmoide}}', 'A double peritoneal fold carries each organ’s vessels and nerves from the posterior wall<br>The appendix has its own fold, the mesoappendix', dividir='mesoapendice')
put(1794688986933, 'No <b>colo transverso</b>, a prega que vem do <u>estômago</u> é o {{c1::ligamento gastrocólico}}; a que vem da <u>parede posterior</u> é o {{c1::mesocolo transverso}}', 'The gastrocolic ligament is part of the greater omentum<br>The transverse mesocolon fixes the colon posteriorly and separates the supracolic and infracolic compartments')

# Troca de figura ou recorte focal. O preparo valida cada arquivo e registra sua origem.
IMAGENS = {
1790972070012:'nebli-uc08-an13-cadaver-mesenterio.png',
1791014715374:'nebli-uc08-fi06-p04f.png',
1791014719199:'nebli-1011-lps-barreira.jpg',
1791023298718:'hi01-vilo-microvilo.png',
1791023352198:'tg-sulcus.jpg',
1791023355944:'hi01-mamaria-secrecao.png',
1791023357394:'7622bdccaa72d53bb3fae2ccf397d414.webp',
1791625426108:'nebli-0811-im45-16.png',
1791628675824:'nebli-0411-mb48-35.png',
1791629593971:'a10fc17517aad74736e4bb8bd3204683.webp',
1791780605649:'im67-mcelula-junqueira.png',
1791780613803:'c2a4235bbf2c484b7c1d718078efbc8e.jpg',
1792330093160:'kh-posterior-roots.jpg',
1792588687020:'kh-flocculus.jpg',
1792696995880:'kh-cuneate-fasciculus.jpg',
1792697000580:'kh-substantia-nigra.jpg',
1792697136972:'nebli-1211-topografia-vertebromedular.png',
1792713392280:'khref-2f8be4e21e7002fce93c-back.jpg',
1792713400703:'67b38361dac283741647b3565f25f20f.jpg',
1792713407879:'paste-1416338480300033.jpg',
1792753635966:'mb59-hpv-tropismo.png',
1793784428840:'nebli-0811-imunocomplexos.png',
1793875228274:'nebli-0811-integrinas.png',
1793875231200:'pt65-granulacao-histo-v2.png',
1793986734608:'bd7599533e7dd0b78fdb602cb7176044.jpg',
1793986756890:'nebli-1211-embolia-gasosa-nasa.png',
1793986758313:'02f71bdd1ff135507be09ee80d6a8afc.jpg',
1794313586858:'im67-th3-th17.png',
1794323269618:'im67-escada-mucociliar.png',
1794421452244:'cbec2ae2c0e641001fdde6b42ec52e9c.jpg',
1794421452247:'cbec2ae2c0e641001fdde6b42ec52e9c.jpg',
1794495621231:'4c4240e176397786adeee7e022be7839.jpg',
1794495621720:'kh-sigmoid-sinus.jpg',
1794688538288:'nebli-uc08-an13-fig10-ligamentos.png',
1794688538535:'nebli-uc08-an13-fig10-ligamentos.png',
1794688541738:'nebli-uc08-an13-fig15-recessos.png',
1794688542587:'768817465c4994531d3026eb58c95fce.png',
1794688543090:'nebli-uc08-an13-fig19-subida.png',
1794688545939:'nebli-uc08-an13-fig18-drenagem.png',
1794688547189:'nebli-uc08-an13-cadaver-pregas.png',
1794688547510:'nebli-uc08-an13-cadaver-pregas.png',
1794688547763:'nebli-uc08-an13-cadaver-anel-inguinal.png',
1794688550438:'nebli-uc08-an13-fig10-ligamentos.png',
1794688823157:'nebli-uc08-an13-cadaver-mesenterio.png',
1794688986933:'nebli-uc08-an13-fig08-mesocolo.png',
1794747092227:'nebli-uc08-an13-cadaver-anel-inguinal.png',
1794850942873:'nebli-uc08-an13-fig08-mesocolo.png',
}
for nid, img in IMAGENS.items(): EDIT.setdefault(nid,{})['imagem'] = img

NOVOS = [
dict(key='citocinas-ativacao', parent=1791625429033, text='<b>T-cell activation</b>, what the cytokine signal determines:<br><br><u>Clone expansion</u> after activation: {{c1::IL-2}}<br><u>Th1 differentiation</u> against intracellular microbes: {{c1::IL-12}}<br><u>Th2 differentiation</u> against helminths: {{c1::IL-4}}', extra='Antigen recognition selects the clone and costimulation licenses activation<br>Cytokines then control how much the clone expands and which effector program it adopts', tipo='T4', modelo=1792065031181),
dict(key='formacoes', parent=1794688535188, text='<b>Peritônio</b>, espaços e relevos:<br><br>Espaço <b>atrás do estômago</b>: {{c1::bolsa omental}}<br>Relevo sobre vasos na <b>parede anterior</b>: {{c1::prega peritoneal}}', extra='The bursa is a compartment of the peritoneal cavity<br>A fold is parietal peritoneum raised by an underlying structure', tipo='T4', modelo=1792659588301),
dict(key='mesoapendice', parent=1794688823157, text='Os vasos chegam ao <b>apêndice vermiforme</b> entre as lâminas do {{c1::mesoapêndice}}', extra='This mesentery connects the appendix to the ileal mesentery and conveys the appendicular artery', tipo='T5', modelo=1790981524153),
]
NOVOS[2]['extra']+='<br><br><img src="khref-81812a354e0b15d50bf4-back.jpg" style="display:block;width:100%;max-width:900px;height:auto;margin:16px auto 0">'

# Refinamento depois da inspeção dos arquivos reais.
for nid, img in {
1791014715374:'coment1711-somatostatina.png',1791014719199:'coment1711-barreira.png',
1791023357394:'coment1711-serosa.png',1791628675824:'coment1711-micetoma.png',
1791629593971:'coment1711-foliculo.png',1791780613803:'coment1711-higiene.png',
1792659607326:'coment1711-acino.png',1792697136972:'coment1711-medula-lombossacral.png',
1792713400703:'coment1711-esplenorrenal.png',1793986734608:'coment1711-plaqueta.png',
1794495621231:'coment1711-seio-reto.png',1794688541738:'coment1711-bolsa-recessos.png',
1794688543090:'coment1711-drenagem-subida.png',1794688545432:'coment1711-drenagem-subida.png',
1794688545939:'coment1711-drenagem-inferior.png',1794688547189:'coment1711-pregas.png',
1794688547510:'coment1711-pregas.png',1794688547763:'coment1711-fossas.png',1794747092227:'coment1711-fossas.png',
}.items(): EDIT.setdefault(nid,{})['imagem']=img

EDIT[1794688550087]['Text']='Entre as lâminas lisas do <b>peritônio</b>, a película que <u>lubrifica e permite o deslizamento</u> das vísceras é o {{c1::líquido peritoneal}}'
put(1794688547189, 'A prega peritoneal <b>única na linha média</b>, entre bexiga e umbigo, recobre o {{c1::úraco}} obliterado', EDIT[1794688547189]['extra_texto'], imagem='coment1711-pregas.png')
put(1794688547510, 'As pregas umbilicais <b>mediais</b>, uma de cada lado da mediana, recobrem as {{c1::artérias umbilicais}} obliteradas', EDIT[1794688547510]['extra_texto'], imagem='coment1711-pregas.png')
put(1794688547763, 'A prega umbilical <b>lateral</b> recobre os vasos {{c1::epigástricos inferiores}}, ainda <u>pérvios</u>, e por isso sangra quando seccionada', EDIT[1794688547763]['extra_texto'], imagem='coment1711-fossas.png')
put(1794747092227, '<b>Fossas peritoneais</b> da parede anterior:<br><br>Ao lado do <b>úraco</b>: {{c1::supravesical}}<br><b>Entre</b> a umbilical obliterada e os epigástricos: {{c1::inguinal medial}}<br><b>Lateral</b> aos epigástricos, no anel profundo: {{c1::inguinal lateral}}', 'The inferior epigastric vessels separate direct hernias, medial to them, from indirect hernias, lateral to them<br>The supravesical fossa lies between the median and medial folds', imagem='coment1711-fossas.png')

# Escrita das relações que as figuras inicialmente selecionadas não mostravam.
put(1793986755117, '<b>Organized pulmonary emboli</b> leave fibrous webs that <u>raise vascular resistance</u>, producing chronic pulmonary {{c1::hypertension}}', 'Persistent obstruction reduces the available vascular bed<br>Remodeling of smaller vessels can further raise resistance and overload the right ventricle', imagem_buscar='trombo-organizado')
put(1793986759614, extra='Slow narrowing gives preexisting <b>anastomoses time to enlarge</b> and carry flow around the obstruction<br>Protection also depends on the tissue’s oxygen demand and whether a second blood supply exists', imagem='nebli-moore-fig-5-54.png')
put(1794313586858, '<b>Gut regulatory CD4 cells</b>, by suppressive cytokine:<br><br>Predominantly <b>TGF-β</b>: {{c1::Th3}}<br>Predominantly <b>IL-10</b>: {{c1::Tr1}}', 'These historical functional names describe cytokine-producing regulatory populations<br>They are not simply the same classification as FOXP3-positive thymic Tregs', imagem_buscar='th3-tr1')
EDIT[1793986756890]['imagem_buscar']='descompressao'
EDIT[1792697000580]['imagem_buscar']='mesencefalo-transversal'
EDIT[1791023298718]['imagem_buscar']='quilomicron-lacteal'
EDIT[1791780605649]['imagem_buscar']='mcell-dc-recorte'
EDIT[1794323273167]['imagem_buscar']='dc-transepitelial'
EDIT[1794495625017]['imagem_buscar']='espacos-meningeos'
EDIT[1794688539561]={'io_kenhub_buscar':'gastrofrenico'}
EDIT[1794688540062]={'io_kenhub_buscar':'gastrocolico'}
EDIT[1791629595622]['Text']='<b>Antigen-bound IgM</b> exposes <u>clustered Fc binding sites</u> for {{c1::C1q}}, initiating the classical complement pathway'
EDIT[1793784427166]['Text']='<b>Anti-A/anti-B</b> are predominantly {{c1::IgM}}, whereas anti-Rh after <b>Rh sensitization</b> is mainly {{c1::IgG}}'
EDIT[1794313587889]['Text']='In the <b>anterior chamber</b> of the eye, {{c1::TGF-β}} in the aqueous humor <u>suppresses T-cell activation</u>, limiting inflammation that would impair vision'
EDIT[1794313586858]['Text']='<b>Mucosal</b> regulatory CD4 cells, by suppressive cytokine:<br><br>Predominantly <u>TGF-β</u>: {{c1::Th3}}<br>Predominantly <u>IL-10</u>: {{c1::Tr1}}'
EDIT[1791625427783]['Text']='<b>Memory T cells</b> receive <u>IL-7 survival signals</u> through the receptor α chain {{c1::CD127}}'
EDIT[1791625427783]['extra_texto']='IL-7 induces anti-apoptotic proteins such as <b>BCL-2</b>, helping memory cells survive without persistent antigen<br>IL-15 also supports memory CD8-cell maintenance; recall is faster because more antigen-specific cells remain with an effector-ready gene program'
EDIT[1791625425478]['Text']='<b>Langerhans cells</b> carry skin antigen to the <u>draining lymph node</u>, where peptide–MHC and costimulation prime naive {{c1::T}} cells'
EDIT[1791625435532]['Text']='Treg-derived {{c1::TGF-β}} activates <u>SMAD2/3 signaling</u> in responding <b>T cells</b>, restraining their clonal expansion'
EDIT[1792753612016]['Text']='In acute <b>HBV infection</b>, hepatocytes display viral peptides on <u>MHC I</u>, allowing {{c1::cytotoxic T cells}} to kill them'
EDIT[1794688545690]['Text']='Após sair da bolsa omental pelo forame, o líquido pode descer à pelve pelos {{c1::sulcos paracólicos}}, <u>laterais aos colos</u> ascendente e descendente'
EDIT[1794688823157]['Text']='<b>Mesos</b>, pela relação anatômica:<br><br>Suspende as alças do <b>delgado</b>: {{c1::mesentério}}<br>Divide o abdômen em <b>dois andares</b>: {{c1::mesocolo transverso}}<br>Prende a alça da <b>fossa ilíaca esquerda</b>: {{c2::mesocolo sigmoide}}'
EDIT[1794313587889]['Text']='In the <b>anterior chamber</b> of the eye, aqueous {{c1::TGF-β}} <u>activates SMAD2/3</u> to suppress T-cell activation'
EDIT[1794421452183]['Text']='O circuito <u>córtex → estriado → pálido → tálamo → córtex</u> permite que os {{c1::núcleos da base}} <b>selecionem movimentos</b> por desinibição talâmica'
for nid,extra in {
1791625422907:'<b>Double-negative</b> means CD4⁻CD8⁻<br>A functional pre-TCR after β-chain rearrangement triggers proliferation and CD4/CD8 expression; failed rearrangement prevents progression',
1791625425478:'Naive T cells circulate through <b>nodes</b>, whereas effectors patrol tissues<br>Migration delivers skin antigen and costimulation where naive-cell priming can occur',
1791625427783:'IL-7 induces <b>BCL-2</b>, preventing apoptosis without antigen<br>IL-15 renews memory CD8 cells; expanded precursors and accessible effector genes speed recall',
1791625427907:'<b>CCR7/CD62L</b> guide central memory cells into nodes for expansion<br>Effector memory cells lack CCR7 and act rapidly in peripheral sites; resident cells remain there',
1791625428782:'CTLA-4 outcompetes <b>CD28</b> for B7<br>Tregs also remove B7 from APCs, depriving nearby T cells of the second activation signal',
1791629595622:'Antigen binding bends IgM into a <b>staple-like shape</b>, exposing clustered Fc sites<br>One bound IgM can activate C1q; soluble IgM normally cannot',
1794313583756:'Intraepithelial T cells <b>kill stressed or infected epithelial cells</b> before microbes cross<br>Both αβ and γδ populations occur, with proportions varying by region and species',
1794313586058:'Retinoic acid reinforces <b>FOXP3 induction</b> and gut homing<br>Infection instead increases dendritic-cell costimulation and inflammatory cytokines, permitting pathogen defense',
1794313587104:'<b>IL-10 restrains intestinal APCs</b><br>Without this brake, stimulation by commensals can sustain destructive colitis; severity depends on the microbial environment',
1794508491884:'CYP3A4/5 are <b>cytochrome P450</b> enzymes<br>Inhibition reduces pre-systemic oxidation and can raise oral drug exposure; induction can lower it',
1794688545690:'The foramen opens into the <b>greater sac</b> near liver and duodenum<br>Fluid can then reach subhepatic spaces and the right paracolic gutter',
1794688550087:'Mesenteries suspend organs and carry vessels and nerves<br>The <b>omentum</b> and peritoneal immune cells help contain infection',
}.items():EDIT[nid]['extra_texto']=extra
EDIT[1791625433908]['Text']='<b>IFN-γ</b> producers:<br><br>Circulating <u>innate cytotoxic</u> lymphocytes: {{c1::NK cells}}<br><u>CD4 effector</u> subset against intracellular microbes: {{c1::Th1 cells}}'

# Similares do comentário sobre falta de porquê em Microbiologia 39.
put(1791780576172, 'By occupying adhesion sites and consuming available nutrients, <b>resident microbiota</b> restricts incoming pathogens, an effect called {{c1::colonization resistance}}', 'A potential pathogen must find both a place to attach and resources to multiply<br>Loss of commensals removes these constraints; the effect is also called bacterial antagonism')
put(1791780601643, '<b>Antibiotics</b> can favor C. difficile overgrowth by removing commensals that normally compete for {{c1::nutrients}} and {{c1::adhesion sites}}', 'The drug changes the community before the opportunist expands<br>Commensal antimicrobial products and changes in the chemical environment also contribute to colonization resistance')
put(1791780603148, '<b>Gut bacteria</b> recover energy from carbohydrates that human enzymes cannot digest by producing {{c1::short-chain fatty acids}} through fermentation', 'The host can absorb the fermentation products instead of losing all of that substrate in feces<br>Butyrate also supplies colonocytes and connects bacterial metabolism to barrier maintenance')
put(1791780606400, 'Disruption of <b>intestinal tight junctions</b> increases {{c1::paracellular permeability}}, allowing microbial products such as LPS to reach tissue immune cells', 'This barrier defect is often called leaky gut<br>Microbial products stimulate inflammation, which can further impair the barrier; dysbiosis alone does not invariably establish this whole sequence')
