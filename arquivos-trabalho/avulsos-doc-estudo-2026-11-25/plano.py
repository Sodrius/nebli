# Cards do lote do Docs 25/11. AUTORAIS: (chave, destino, cor, frente, verso).
# Idioma (MEMORY §5): inglês, como o AnKing; anatomia (an11, an13) com frente em português e
# verso em inglês. Verso sem hífen no início da linha (C3). Destinos resolvidos por âncora.

AUTORAIS = [
 # --- 75 ---
 ('anaplasia-morfologia', '75', 'verde',
  '<b>Anaplasia</b>, the changes in the cell:<br><br><u>Different sizes and shapes</u>: {{c1::pleomorphism}}<br><u>Dark, overloaded</u> nuclei: {{c1::hyperchromasia}}<br><u>Bizarre</u> division figures: {{c2::atypical mitoses}}<br>Cells no longer <u>in order</u>: {{c2::loss of polarity}}',
  'Tumor giant cells come from divisions that never complete.'),
 ('anaplasia-porque', '75', 'verde',
  'A cell that loses control of the cycle starts to <u>favor proliferating over producing</u>, and so the tumor grows more {{c1::<b>undifferentiated</b>}}',
  'The better differentiated a cell is, the more it serves the tissue and the less it divides'),
 ('displasia-nao-invasiva', '75', 'azul',
  '<b>Dysplasia</b> stays <u>inside the basement membrane</u>, so removing it still cures, and it is the {{c1::precursor}} of the invasive tumor beside which it is often found',
  'The cells are abnormal but have not invaded or metastasized<br>Not every dysplasia becomes cancer'),
 ('teoria-campo', '75', 'azul',
  'Cancer as a failure of normal <u>development</u>, where each cell depends on its context, is the {{c1::tissue organization field}} theory',
  'It explains why the same altered cell behaves differently in healthy and in inflamed tissue'),
 ('teoria-mutacao', '75', 'azul',
  'Cancer that starts in <u>one cell</u> whose change is inherited by all its descendants, so the tumor is a clone, is the {{c1::somatic mutation}} theory',
  'Every tumor cell carries the founding change<br>Clonality is a key argument for this theory'),
 # --- fungos43 ---
 ('micologia-sequencia', 'fungos43', 'verde',
  '<b>Mycological work-up</b>, in order:<br><br><u>Scraping</u> or biopsy: {{c1::collection}}<br>KOH or ink under the microscope, <u>same day</u>: {{c1::direct exam}}<br>Sabouraud growth, <u>days to weeks</u>: {{c2::culture}}<br><u>Auxanogram</u>, zymogram, urease: {{c2::biochemical tests}}',
  'Direct exam is fast; culture takes weeks but isolates the fungus'),
 ('micologia-auxano-zimo', 'fungos43', 'azul',
  'Biochemical tests of a yeast:<br><br><u>Assimilates</u> the carbon or nitrogen source, with air: {{c1::auxanogram}}<br><u>Ferments</u> the sugar, producing gas: {{c1::zymogram}}',
  'Both separate Candida species, which look alike on the direct exam.'),
 ('micologia-urease', 'fungos43', 'azul',
  '<b>Urease</b> test: Candida is <u>negative</u>, and the encapsulated yeast {{c1::Cryptococcus}} is <u>positive</u>',
  'Urease splits urea into ammonia, the pH rises and the indicator turns<br>India ink shows the capsule, urease confirms the yeast'),
 ('micologia-sensibilidade', 'fungos43', 'rosa',
  '<b>Histoplasma</b> is a tiny yeast hidden <u>inside macrophages</u>, so the direct exam has {{c1::low sensitivity}}',
  'A negative direct exam does not exclude the mycosis<br>Isolation in culture is the safer proof, though it takes weeks'),
 # --- hi09 ---
 ('glia-schwann-oligo', 'hi09', 'verde',
  '<b>Myelin</b>, two builders:<br><br>One cell wraps <u>several axons</u>, in brain and cord: {{c1::oligodendrocyte}}<br>One cell makes <u>one internode</u> of a single axon: {{c1::Schwann cell}}',
  'Schwann cells also form tubes that guide a cut axon, so peripheral nerves regenerate and central ones rarely do'),
 # --- hi08 ---
 ('endotelio-funcoes', 'hi08', 'verde',
  '<b>Endothelium</b>, what one flat layer does:<br><br>Releases <u>nitric oxide</u> and endothelin: {{c1::vessel tone}}<br>Hides the <u>collagen</u> from platelets: {{c1::antithrombotic surface}}<br>Controls its <u>junctions</u>: {{c2::permeability}}',
  'Endothelial injury, from hypertension or smoking, removes these defenses and lets an atherosclerotic plaque start'),
 # --- an13 ---
 ('peritonio-supra', 'an13', 'verde',
  'Entre o fígado e o diafragma, o ligamento <u>falciforme</u> separa os dois recessos {{c1::<b>subfrênicos</b>}}',
  'Below the liver, the hepatorenal recess is the lowest point of the supine abdomen, where free fluid collects'),
 ('peritonio-sacos', 'an13', 'azul',
  'A <u>bolsa omental</u> é o saco {{c1::<b>menor</b>}}, e todo o resto da cavidade peritoneal é o saco {{c1::<b>maior</b>}}',
  'The omental foramen is their only communication, so a posterior gastric perforation fills the lesser sac first.'),
 ('pregas-origem', 'an13', 'verde',
  '<b>Pregas umbilicais</b>, pelo que cada uma recobre:<br><br><u>Úraco</u> obliterado, único: prega {{c1::<b>mediana</b>}}<br><u>Artérias umbilicais</u> obliteradas: pregas {{c1::<b>mediais</b>}}<br><u>Vasos epigástricos inferiores</u>, pérvios: pregas {{c1::<b>laterais</b>}}',
  'Only the lateral fold carries open vessels, so it bleeds if cut'),
 ('pregas-fossas-ordem', 'an13', 'azul',
  'Da linha média para a lateral, alternando prega e fossa: prega umbilical mediana, fossa {{c1::<b>supravesical</b>}}, prega umbilical medial, fossa {{c1::<b>inguinal medial</b>}}, prega umbilical lateral, fossa inguinal lateral',
  'The lateral fossa holds the deep inguinal ring, where the indirect hernia follows the spermatic cord'),
 # --- fi12 ---
 ('pancreas-autodigestao', 'fi12', 'verde',
  '<b>Pancreas</b>, what stops its proteases from digesting it:<br><br>Made <u>inactive</u>, kept in granules: {{c1::zymogens}}<br>A peptide in the granule <u>blocks</u> early trypsin: {{c1::trypsin inhibitor}}<br>Pump that <u>acidifies</u> the granule: {{c2::H+ ATPase}}',
  'Trypsin switches on the other proenzymes, so it is blocked first'),
 ('bile-colerese-ducto', 'fi12', 'verde',
  'The bicarbonate-rich fluid that <b>secretin</b> adds to bile, raising its volume, is secreted by the cells of the {{c1::bile ducts}}, not by the hepatocyte',
  'Secretin raises cAMP there and opens CFTR; the chloride that leaves is swapped for bicarbonate, and water follows.'),
 ('bile-colerese-sais', 'fi12', 'azul',
  'The strongest <b>choleretic</b> stimulus is the return of bile salts to the hepatocyte, which drives secretion while it <u>holds back</u> their {{c1::synthesis}}',
  'Between meals, with no return, synthesis rises and secretion falls, filling the gallbladder'),
 # --- mot1 ---
 ('esplancnicos-toracicos', 'mot1', 'verde',
  '<b>Thoracic splanchnic nerves</b>, by the preaortic ganglion where they synapse:<br><br><u>Greater</u>, T5–T9: {{c1::celiac}}<br><u>Lesser</u>, T10–T11: {{c1::superior mesenteric}}<br><u>Least</u>, T12: {{c2::aorticorenal}}',
  'The higher the ganglion, the more proximal the gut: celiac for foregut, superior mesenteric for midgut'),
 ('simpatico-segue-arteria', 'mot1', 'azul',
  '<b>Postganglionic sympathetic</b> axons that leave the superior mesenteric ganglion <u>run along its artery</u>, so they reach the {{c1::jejunum and ileum}}',
  'Each gut segment is reached through the ganglion named for its artery<br>Celiac serves the foregut, inferior mesenteric the hindgut'),
 ('pelvico-unico-parassimpatico', 'mot1', 'azul',
  'Every <b>splanchnic</b> nerve carries sympathetic fibers except the {{c1::pelvic}} splanchnic, which is <u>parasympathetic</u> and arises from S2–S4',
  'Sympathetic outflow exists only from T1 to L2, so S2–S4 fibers can only be parasympathetic<br>It supplies the hindgut and the pelvic organs'),
 ('suprarrenal-sem-sinapse', 'mot1', 'azul',
  'The <b>adrenal medulla</b> needs only one neuron from the spinal cord, because its cells replace the {{c1::postganglionic}} neuron and release <u>adrenaline</u> into the blood',
  'Preganglionic fibers pass through the preaortic ganglia without synapsing<br>So the response is hormonal and body-wide, not local'),
 ('simpatico-vaso-secrecao', 'mot1', 'azul',
  "The <b>sympathetic</b> <u>constricts the gut's vessels</u>, so its glands get less blood and {{c1::secretion}} falls",
  'A gland must be perfused to secrete<br>The sympathetic also inhibits the enteric plexuses directly, which lowers motility'),
 ('aferente-visceral-dorsal', 'mot1', 'azul',
  '<b>Visceral pain</b> from the gut returns along the <u>splanchnic nerve</u> and enters the cord through the {{c1::dorsal}} root',
  'Efferent fibers leave by the ventral root<br>Visceral and body-wall afferents converge in the dorsal horn, so gut pain is referred to the body wall'),
 # --- fc05 ---
 ('ensaio-cegamento', 'fc05', 'verde',
  '<b>Blinding</b>, who does not know the allocation:<br><br><u>Single</u> blind: {{c1::participant}}<br><u>Double</u> blind: {{c1::participant}} and {{c1::investigator}}<br><u>Triple</u> blind: both plus the {{c2::analyst}}',
  'An open trial blinds no one<br>Participant blinding limits expectation effects, investigator blinding limits biased assessment'),
 ('ensaio-controlado', 'fc05', 'azul',
  "With <u>no comparison group</u>, the drug's effect cannot be told apart from the natural course of the disease: the trial is {{c1::<b>uncontrolled</b>}}",
  'The control can be a placebo or the standard treatment.'),
 # --- fc06 ---
 ('mab-mecanismos', 'fc06', 'verde',
  '<b>Monoclonal antibody</b>, by target:<br><br>Anti-<u>VEGF</u>, a circulating ligand: {{c1::neutralization}}<br>Anti-<u>HER2</u>, a surface receptor: {{c1::receptor blockade}}<br>Binds a <u>marker</u> on the cell itself: {{c2::Fc-mediated killing}}',
  'Bevacizumab neutralizes VEGF<br>Trastuzumab and cetuximab block receptors<br>Fc recruits NK cells to the bound cell'),
 ('mab-quimerico-meia-vida', 'fc06', 'azul',
  'Replacing the <u>murine constant region</u> by the human one makes a <b>chimeric</b> antibody with a longer {{c1::plasma half-life}} that again activates {{c1::complement}}',
  'Murine antibodies are recognized as foreign, so they are cleared faster and raised antibodies in 50 to 75% of patients'),
]

# Cópias de acervo: destino -> (origem, [nids])
COPIAS = {
 # CYP450: indutores e inibidores que faltavam (pedido 5)
 "fc02": ("AnKing", [1485127406267, 1503264783060, 1503259023522, 1509750647708, 1490137917396,
                     1490137951449, 1490137955804, 1490137960049, 1508367985399, 1506796830726,
                     1505674844706, 1505674881026, 1472091209218, 1509745235242]),
 # Identificação de estreptococos (pedido 14)
 "micro40": ("AnKing", [1500748169343, 1500748270800, 1500748339748, 1500748709824, 1500748915300,
                        1500751641847, 1500751718286, 1500751790122, 1500751895529,
                        1503183232885, 1503183368080, 1521577647748]),
 # Micologia: exames (pedido 9)
 "fungos43": ("AnKing", [1499975288531]),
 # Glia (pedido 13)
 "hi09": ("AnKing", [1479430428553, 1479430443097, 1479430452218, 1479430459987, 1479430546684,
                     1479430576741, 1479430579711]),
 # Inervação do TGI (pedido 19)
 "mot1": ("AnKing", [1486767214155, 1486767218479, 1486767222611, 1486767226342, 1479351996457,
                     1520713697891]),
 # Fígado: IO do Kenhub que faltavam (pedido 15)
 "an11": ("Kenhub", [1792591018130, 1792591018136, 1792591018137, 1792591018147, 1792591018150,
                     1792591018155]),
}

# Cópia de nota de texto de outro modelo (só Text e Extra): o acervo Kenhub não tem IO da
# impressão cólica, só esta nota em cloze.
COPIAS_TEXTO = {"an11": [1792591018701]}

# Associações: (nid vivo, destino) — o card já existe e passa a contar para a aula pedida
ASSOCIACOES = [
 (1487117321802, "fc06"),      # NK mata pela ligação CD16–Fc de IgG
 (1487117328797, "fc06"),      # ADCC é mediada por IgG
 (1795111511021, "an11"),      # lóbulo clássico × portal × ácino hepático
 (1790999838429, "neuroveg"),  # vago e esplâncnico pélvico levam o parassimpático ao TGI
 (1794791912794, "mot1"),      # glândula sudorípara: pós-ganglionar simpático colinérgico
 # exames micológicos que já vivem em 50 Micoses sistêmicas: associar, não repetir
 (1791630910669, "fungos43"),  # tinta nanquim desenha a cápsula do Cryptococcus
 (1792176906327, "fungos43"),  # aglutinação do látex para o antígeno capsular
 (1791630910543, "fungos43"),  # cultivo em ágar Sabouraud
 (1791630909466, "fungos43"),  # tubo germinativo a 37 °C
 (1791630909341, "fungos43"),  # tubo germinativo positivo indica Candida albicans
 (1791630910843, "fungos43"),  # urease positiva no Cryptococcus
 (1792176895108, "fungos43"),  # antígeno rápido em soro e urina para Histoplasma
]

ANCORAS = {  # chave: (nota viva da aula, tag da aula)
 "75":       (1794420124327, "NEBLI::2026-uc03-patologia-75-biologia-crescimento-tumores"),
 "fungos43": (1791557941633, "NEBLI::2026-uc03-microbiologia-43-biologia-fungos"),
 "micro40":  (1792044820779, "NEBLI::2026-uc03-microbiologia-40-pratica-3"),
 "hi09":     (1793889229424, "NEBLI::2026-uc02-histologia-09-nervoso"),
 "hi08":     (1795147049815, "NEBLI::2026-uc02-histologia-08-circulatorio"),
 "an13":     (1794688530642, "NEBLI::2026-uc08-anatomia-13-cavidade-abdominal-peritonio"),
 "an11":     (1792713394868, "NEBLI::2026-uc08-anatomia-11-figado-pancreas-vias-biliares"),
 "fi12":     (1794500225235, "NEBLI::2026-uc08-fisiologia-12-funcao-hepatobiliar"),
 "mot1":     (1790999268605, "NEBLI::2026-uc08-fisiologia-08-motilidade-i"),
 "fc01":     (1794530931245, "NEBLI::2026-uc19-farmacologia-01-introducao-mecanismos"),
 "fc02":     (1794508492958, "NEBLI::2026-uc19-farmacologia-02-farmacocinetica-i"),
 "fc05":     (1795205372454, "NEBLI::2026-uc19-farmacologia-05-farmacocinetica-iii"),
 "fc06":     (1795221304873, "NEBLI::2026-uc19-farmacologia-06-farmacocinetica-iv"),
 "neuroveg": (1794828443149, "NEBLI::2026-uc07-fisiologia-05-sistemas-neurovegetativos"),
}

# Figuras do próprio Docs, recortadas no alvo (texto acima, sem fonte embaixo).
IMG_HTML = '<img src="{}" style="width:100%;max-width:850px;height:auto">'
IMAGENS = {
 "avulsos2511-pregas-umbilicais.png": "img/avulsos2511-pregas-umbilicais.png",
 "avulsos2511-strep-identificacao.png": "img/avulsos2511-strep-identificacao.png",
}
FIGURA_AUTORAL = {"pregas-origem": "avulsos2511-pregas-umbilicais.png"}
# Figura pedida por Davi em card que já existe ("os que couber"): acrescentar sem apagar o verso
FIGURA_VIVO = [(1792065944376, "avulsos2511-strep-identificacao.png")]
