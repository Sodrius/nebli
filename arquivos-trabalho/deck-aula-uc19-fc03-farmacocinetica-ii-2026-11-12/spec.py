# Especificação — Farmacocinética II: Tipos de medicamentos + Administração por via oral (UC19 P1, Farmacologia; 107 lâminas do De Nucci).
# Pipeline v20: todo card aponta os itens da lista.json que faz lembrar. Ordem = lâminas. F-20261112-CLAUDE-08: só o que a aula deu.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {
 "ak-F": {"Text": "fórmula inteira na lacuna virou fórmula visível com lacuna curta no AUC IV (o termo que corrige pela via); mesma fórmula",
          "Extra": "acrescentada uma linha com a conta das orientadoras (doses diferentes), cujo gabarito impresso (100%) está errado: dá 50%"},
 "ak-tetra": {"Text": "lacuna de 6 palavras reduzida a 'chelate'; o resto da frase fica visível como consequência; mesmo conteúdo"},
 "sh-1794508478784": {"Text": "cópia NEBLI viva da aula 02: lacunas sem negrito/sublinhado (gate de forma) naquela aula; nada mudou nesta"},
 "sh-1790980910107": {"Text": "cópia NEBLI viva da UC08: nada mudou nesta aula; associada pela área absortiva do delgado (lâmina 103)", "Extra": "cópia NEBLI viva da UC08: verso daquela aula, nada mudou nesta"},
 "ak-ph-amb": {"Text": "a resposta aparecia na frente (Acidic environments … acidic drugs): os ambientes viraram pH baixo/alto; mesma regra e mesmo verso"},
 "ak-entero": {"Extra": "acrescentada a figura da lâmina 107 (ciclo êntero-hepático do professor), item visual da aula; exemplo do lorazepam mantido"},
}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc19-fc03-20261112a"
SHORT = "u19fc03"
LESSON = "2026-uc19-farmacologia-03-farmacocinetica-ii"
DECK = "NEBLI::UC19::P1::Farmacologia::03 Farmacocinética II"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 + PLANO-FARMACO + F-20261112-CLAUDE-08, 12/11/2026"
_IMGS = {k: f"u19fc03-{k}.png" for k in ("l81", "l94", "l78", "l84", "l23", "l37", "l40", "l63", "l71", "l97", "l104", "l106", "l107")}
MEDIA = {v: f"img/{v}" for v in _IMGS.values()}
IMG = lambda k: f'<img src="{_IMGS[k]}" style="width:100%;max-width:850px;height:auto">'
IMGX = lambda k: "<br><br>" + IMG(k)
BUSCA = ("Três caminhos (12/11, refeitos depois de recongelar a lista): seções Bootcamp/B&B/Physeo/SketchyPharm de farmacocinética e absorção "
         "(busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt, 16 consultas); significado em todos os acervos e "
         "NEBLI vivo (busca/semantica.jsonl, 18 consultas). ")
EXCLUIDOS = [
 (1524255593454, "retal não é desta aula (outras vias, aula 05); a via sublingual fica com o Ankisthesia 1610986379331, que diz o porquê da lâmina 75-76"),
 (1472747837737, "nitrato oral em dose alta: mesma relação do 1472747814325, sem ganho"),
 (1505669489603, "tetraciclina e quelação: mesma relação do 1489531590482"), (1505669622191, "idem, em forma de lista"),
 (1606491423871, "segundo pico do diazepam em 6-12 h: número de outra droga; o princípio fica com c-entero-pico e a curva do micofenolato da aula"),
 (1506727731928, "pró-fármaco oral de antiviral não citado na aula; o exemplo da aula/livro é o enalapril (c-prodrug)"),
 (1506725542995, "idem (valaciclovir)"),
 (1464478447015, "antiácido mudando a biodisponibilidade: a aula não deu"),
 (1489343370935, "biodisponibilidade oral da amoxicilina × ampicilina: a aula mostra a curva da amoxicilina, não essa comparação"),
 (1486608754106, "vilosidades e área: já existe cópia NEBLI viva 1790980910107 (UC08), associada"),
 (1482022155210, "esvaziamento gástrico: já existe cópia NEBLI viva 1790999836003 (UC08), associada"),
]
FORA_DO_RECORTE = []
_L = _json.loads((HERE / "lista.json").read_text())
_IT = [i for i in _L["itens"] if not i.get("fora")]


def L(a, b=None):
    return [f"L{n}" for n in range(a, (b or a) + 1) if f"L{n}" in {i["id"] for i in _IT}]


def K(*pref):
    out = [i["id"] for i in _IT if i["fonte"] != "lamina" and any(i["saber"].startswith(p) for p in pref)]
    assert out, pref
    return out


B = {n: f"B-{n}" for n in ("tipos", "equiv", "bioeq", "custo", "subst", "curvas", "F", "primeira", "alimento", "nano", "perm", "entero")}
LAC = "busquei nos três caminhos (seções Bootcamp/B&B/Physeo/SketchyPharm de farmacocinética, palavra-chave e significado em todos os acervos e NEBLI vivo): "

CARDS = [
 au("c-tipos", ORG("<b>Drug products in Brazil</b>:<br><br>- innovator laboratory, patent, brand name: {{c1::reference}}<br>- same drug and strength, <u>pharmaceutical form may differ</u>, brand name: {{c1::similar}}<br>- same drug, strength and <u>pharmaceutical form</u>, sold under the drug's name: {{c1::generic}}"),
    "V-pilar", B["tipos"], "Referência × similar × genérico", 9, "lâminas 9-18 e orientadoras q1; Banco p23q2, p41q2, p50q15, p68q26, p82q11, p83q12, p90q2",
    extra="Fluoxetine: Prozac is the reference, Psiquial a similar, \"fluoxetine\" the generic.<br>Similar and generic both prove pharmaceutical equivalence and/or bioequivalence.",
    itens=L(9) + L(11, 14) + L(16, 18) + K("Referência, similar e genérico", "Medicamento tem princípio ativo"),
    lacuna=LAC + "'generic drug', 'brand name', 'similar drug', 'reference drug': zero notas sobre tipos de medicamento em todos os acervos (só propofol genérico no Ankisthesia)"),
 au("c-patente", "A <b>newly launched drug</b> has no similar or generic versions because its {{c1::patent}} gives the innovator a time-limited monopoly",
    "A-aula", B["tipos"], "Patente: sem cópias durante o monopólio", 20, "lâminas 12, 19-20 (Helleva); orientadoras q6",
    extra="Example in the lecture: lodenafil (Helleva).<br>The monopoly lets the innovator recover the cost of developing the drug.",
    itens=L(19, 20) + K("Durante a patente"),
    lacuna=LAC + "'patent', 'monopoly', 'generic': nenhum card de acervo cobra patente de medicamento"),
 au("c-equiv-farm", "<b>Pharmaceutical equivalence</b> is tested {{c1::in vitro}}: drug content, physical characteristics of the formulation and {{c2::dissolution}} profile",
    "A-aula", B["equiv"], "Equivalência farmacêutica = testes in vitro", 22, "lâminas 21-22; orientadoras q7 e q17",
    extra="Bioequivalence is tested in humans.<br>Matching in vitro results do not replace it when it is required.",
    itens=L(21, 22) + K("Equivalência farmacêutica (in vitro)"),
    lacuna=LAC + "'pharmaceutical equivalence', 'dissolution profile', 'in vitro': zero notas"),
 au("c-dissol-perm", "A difference between two tablets <b>seen in vitro</b> changes bioavailability in vivo when absorption is limited by {{c1::dissolution}} (glibenclamide), but not when it is limited by {{c1::permeability}} (ranitidine)",
    "A-aula", B["equiv"], "Dissolução prediz biodisponibilidade só quando a limita", 23, "lâminas 23-24; orientadoras q7; Banco p28q5",
    extra="Glibenclamide: the products that dissolved less in vitro (left) also reached lower plasma levels (right)." + IMGX("l23"),
    itens=L(23, 24) + K("Equivalência farmacêutica (in vitro)"),
    lacuna=LAC + "'dissolution rate limited', 'permeability limited absorption': zero notas"),
 au("c-bioeq", "<b>Bioequivalence</b> studies compare in humans the {{c1::bioavailability}} of two formulations; bioequivalent products are considered {{c2::interchangeable}}",
    "V-pilar", B["bioeq"], "Bioequivalência: biodisponibilidade comparada; intercambiáveis", 25, "lâminas 21, 25-26; Banco p54q22, p55q24, p29q3",
    extra="The premise: the same exposure in the blood gives the same therapeutic effect.",
    itens=L(25, 26) + K("Bioequivalência: estudo cruzado", "Bioequivalência mede"),
    lacuna=LAC + "'bioequivalence', 'interchangeable': zero notas em todos os acervos"),
 au("c-crossover", "A <b>bioequivalence study</b> gives each healthy volunteer both formulations on separate occasions, in random order: an open, randomized, two-period {{c1::crossover}} design",
    "A-aula", B["bioeq"], "Desenho cruzado em voluntários sadios", 27, "lâminas 27-29; orientadoras q10",
    extra="Each volunteer is their own control, so differences between people drop out.<br>In 99.9% of studies the plasma concentration is measured; urinary excretion or an acute effect are alternatives.",
    itens=L(27, 29),
    lacuna=LAC + "'crossover study', 'bioequivalence design': só cards de bioestatística sobre ensaio clínico, nenhum sobre bioequivalência"),
 au("c-auc-cmax", ORG("<b>Oral concentration-time curve</b>:<br><br>- total exposure, extent of absorption: {{c1::AUC}}<br>- highest concentration, peak of absorption: {{c1::Cmax}}<br>- time to reach the peak: {{c2::tmax}}"),
    "V-pilar", B["bioeq"], "AUC = extensão; Cmax e tmax = pico e velocidade", 37, "lâminas 35-37; orientadoras q5 e q19",
    extra="AUC is the area under the curve. Bioequivalence compares AUC and Cmax.<br>Same AUC with a different Cmax and tmax: the same amount absorbed at a different rate." + IMGX("l37"),
    itens=L(35, 37) + K("Cmax = pico"),
    lacuna=LAC + "'Cmax', 'Tmax', 'peak plasma concentration': zero notas de acervo; só Cmax/MIC de antibiótico (outra aula)"),
 au("c-ic90", "Two formulations are <b>bioequivalent</b> when the 90% confidence interval of the test/reference ratio of AUC and Cmax lies between {{c1::80}} and {{c1::125}}%",
    "V-prova", B["bioeq"], "IC 90% entre 80 e 125%", 39, "lâminas 38-41; orientadoras q11 e q20",
    extra="The ratios are log-transformed, so the limits are symmetric: 0.80 = 1/1.25.<br>Sertraline, Tolrest × Zoloft: AUC 89.3 to 100.3%, Cmax 91.7 to 108.8%, bioequivalent." + IMGX("l40"),
    itens=L(38, 41),
    lacuna=LAC + "'bioequivalence 80 125', '90% confidence interval ratio': só intervalos de confiança de bioestatística, nenhum de bioequivalência"),
 au("c-custo", "A <b>generic</b> costs far less than the reference drug because it proves {{c1::bioequivalence}} instead of repeating the clinical trials",
    "A-aula", B["custo"], "Genérico reduz custo sem repetir ensaios", 42, "lâmina 42 (Por que genéricos? Reduzem os custos) com a lâmina 10 de desenvolvimento; Banco p33q5",
    extra="The innovator pays for phases I to III and recovers it during the patent.",
    itens=L(42),
    lacuna=LAC + "'generic cost', 'generic drug': zero notas"),
 au("c-nocebo", "Complaints after switching to a <b>bioequivalent generic</b> can be a {{c1::nocebo}} effect, caused by negative expectation rather than by the drug",
    "A-aula", B["subst"], "Queixa após troca por genérico = nocebo", 57, "lâminas 47-61 (exemplo: lamotrigina, antiepilépticos, opinião de pacientes, FDA); Banco p20q1",
    extra="More likely if the switch is sold on low price, the information is wrong or the pill looks different.<br>FDA, 2070 studies: generics differed from innovators by about 4% in Cmax and AUC.",
    itens=L(47, 61) + K("Nocebo:"),
    lacuna=LAC + "'nocebo', 'placebo': nenhum card de nocebo; só placebo em ensaio clínico (MCAT), outra relação"),
 sh(1794508473935, "verde", B["curvas"], "Liberação estendida muda absorção, não t½", 63, "cópia NEBLI viva da aula 02 (SODAS): responde a orientadoras FC1 q10, classificada aqui",
    itens=K("Liberação estendida")),
 au("c-curva-oral", "After an <b>oral dose</b>, plasma concentration rises while {{c1::absorption}} outpaces elimination, peaks when the two rates are equal, then falls",
    "A-aula", B["curvas"], "Curva oral: subida = absorção, pico, queda", 63, "lâminas 63-66 (amoxicilina, venlafaxina, anlodipino); De Nucci: ka e ke",
    extra="Amoxicillin 500 mg in a healthy volunteer.<br>The rise depends on the absorption constant (ka), the fall on elimination (ke)." + IMGX("l63"),
    itens=L(63, 66) + K("Após dose oral a concentração"),
    lacuna=LAC + "'oral absorption curve', 'absorption rate constant', 'peak': nenhum card explica a forma da curva oral"),
 ak("ak-F", 1520710751756, "V-pilar", B["F"], "F = AUC oral/AUC IV corrigida pela dose", 68, "lâminas 67-68; orientadoras q4 e q9; Banco p3q4, p51q17, p56q25, p64q15",
    itens=L(67, 68) + K("Biodisponibilidade absoluta = ASC VO"),
    text='<b>Absolute bioavailability</b> from plasma curves: F = (AUC<sub>oral</sub> × Dose<sub>IV</sub>) / ({{c1::AUC<sub>IV</sub>}} × Dose<sub>oral</sub>)',
    extra_add="Different doses: oral 200 mg with AUC 60, IV 100 mg with AUC 60 → F = 0.30/0.60 = 50%."),
 au("c-F-abs-rel", "Bioavailability is <b>absolute</b> when the oral AUC is compared with the {{c1::intravenous}} AUC, and <b>relative</b> when it is compared with another formulation given by the {{c1::same route}}",
    "A-aula", B["F"], "Biodisponibilidade absoluta × relativa", 69, "lâminas 69-70; orientadoras q16; Banco p78q46",
    extra="Frel = AUC test / AUC reference: 90/120 = 75%.<br>IV is the reference for absolute F because it puts the whole dose in the blood.",
    itens=L(69, 70) + K("Biodisponibilidade relativa"),
    lacuna=LAC + "'relative bioavailability', 'absolute bioavailability': só a fórmula de F do AnKing (ak-F), sem a distinção"),
 au("c-F-def", "<b>Bioavailability (F)</b> is the fraction of the dose that reaches the {{c1::systemic circulation}} unchanged, whatever the route",
    "V-pilar", B["F"], "Definição de biodisponibilidade", 70, "lâmina 70; apostila cap. 1; Banco p21q4, p38q6, p63q12, p88q2",
    extra="By the IV route F is 100%.<br>F = 0: none of the oral dose reaches the blood, so the oral AUC is zero.",
    itens=L(70) + K("Biodisponibilidade EV = 100%"),
    lacuna=LAC + "'bioavailability definition', 'fraction reaching systemic circulation': o AnKing 1520710751756 traz a fórmula, não a definição"),
 au("c-trajeto", ORG("<b>Oral drug</b>, losses before the systemic circulation:<br><br>- left unabsorbed or destroyed in the intestinal lumen<br>- metabolized in the gut {{c1::wall}}<br>- metabolized in the {{c1::liver}}, reached through the portal vein"),
    "V-pilar", B["primeira"], "F = FL × FP × FF", 71, "lâminas 71 e 77; orientadoras q3 e q13; Banco p1q1, p5q5, p14q5, p20q3, p32q3, p35q3, p47q11",
    extra="Bioavailability is the product of the fractions escaping each loss: 0.8 × 0.75 × 0.5 = 0.30.<br>Insulin is destroyed in the lumen by digestive enzymes." + IMGX("l71"),
    itens=L(71) + L(77) + K("Primeira passagem:", "Além da primeira passagem", "Fatores da biodisponibilidade oral"),
    lacuna=LAC + "'first pass gut wall liver', 'bioavailability product of fractions': AnKing só tem exemplos (nitrato, carcinoide), nenhum com as três perdas"),
 ak("ak-nitro-sl", 1472747814325, "A-aula", B["primeira"], "Nitroglicerina sublingual escapa da primeira passagem", 72, "lâminas 72-74: o caso do infarto",
    itens=L(72, 74)),
 ak("ak-sl-cava", 1610986379331, "V-pilar", B["primeira"], "Sublingual drena para a cava superior", 75, "lâminas 75-76 (veias do pescoço e do tórax) e Banco p65q17, p86q2",
    origin="Ankisthesia", itens=L(72, 74) + K("Via que não drena")),
 au("c-prodrug", "<b>Enalapril</b> is an ester {{c1::prodrug}}: less hydrophilic than enalaprilat, it is absorbed by the enterocyte and activated in the gut wall and liver",
    "A-aula", B["primeira"], "Pró-fármaco para absorção oral (enalapril)", 77, "De Nucci cap. 1 (pró-fármacos e primeira passagem)",
    extra="Injectable Renitec contains enalaprilat itself: the IV route needs no absorption.",
    itens=K("Pró-fármaco esconde", "Renitec comprimido"),
    lacuna=LAC + "'prodrug oral bioavailability', 'enalapril': AnKing só tem pró-fármacos de antivirais não citados (excluídos); nenhum enalapril"),
 au("c-revest", "<b>Acid-labile drugs</b> such as omeprazole are given as {{c1::enteric-coated}} tablets, which dissolve only at the higher pH of the duodenum",
    "R-detalhe", B["primeira"], "Revestimento gastrorresistente", 77, "apostila cap. 2 (omeprazol revestido); Banco p35q3",
    extra="The coating protects the drug from gastric acid, one of the losses in the intestinal lumen.",
    itens=K("Fármaco instável em ácido"),
    lacuna=LAC + "'enteric-coated', 'acid labile': zero notas"),
 au("c-alimento-vel", "A <b>meal</b> lowered the {{c1::Cmax}} and delayed the {{c1::tmax}} of paracetamol without changing its AUC: food slowed the rate, not the extent, of absorption",
    "V-pilar", B["alimento"], "Alimento muda velocidade × extensão", 78, "lâminas 78-83; orientadoras q5; Banco p5q2, p35q5",
    extra="A fatty English breakfast did the opposite with immediate-release nifedipine: higher Cmax, same AUC.<br>Fat in the duodenum slows gastric emptying." + IMGX("l78"),
    itens=L(78, 83) + K("Alimento muda velocidade"),
    lacuna=LAC + "'food effect absorption', 'Cmax tmax food': nenhum card de efeito de alimento sobre a curva"),
 sh(1790999836003, "azul", B["alimento"], "Gordura e ácido no duodeno retardam o esvaziamento", 79, "cópia NEBLI viva (UC08): o mecanismo pelo qual a refeição atrasa o tmax",
    itens=K("Alimento muda velocidade")),
 ak("ak-tetra", 1489531590482, "A-aula", B["alimento"], "Tetraciclina + leite/ferro: quelação", 85, "lâminas 85 e 90; orientadoras q2",
    itens=L(85) + L(90) + K("Tetraciclina + leite"),
    text='Why should <b>tetracyclines</b> and fluoroquinolones be avoided with milk? Divalent cations {{c1::chelate}} the drug, decreasing absorption'),
 au("c-alimento-dir", ORG("<b>Food and oral bioavailability</b> in the lecture:<br><br>- captopril, tetracycline: {{c1::decreased}}<br>- lovastatin, posaconazole with fat, isotretinoin: {{c1::increased}}<br>- enalapril, atorvastatin, irbesartan: {{c2::unchanged}}"),
    "A-aula", B["alimento"], "Alimento pode baixar, subir ou não mudar F", 86, "lâminas 84, 86-88, 91 e 105; orientadoras q18",
    extra="Pravastatin loses bioavailability with food but keeps its lipid-lowering effect: an interaction matters only if the effect changes.<br>Posaconazole suspension: far higher levels after a fatty meal." + IMGX("l84"),
    itens=L(84) + L(86, 88) + L(91) + L(105) + K("Alimento muda velocidade"),
    lacuna=LAC + "'food increases bioavailability', 'captopril food': nenhum card de acervo"),
 au("c-toranja", "<b>Grapefruit juice</b> blocks CYP3A4 in the {{c1::intestinal wall}}, so more oral simvastatin escapes first pass and its bioavailability rises many-fold",
    "A-aula", B["alimento"], "Toronja aumenta F das estatinas", 89, "lâmina 89; orientadoras q8",
    extra="Lovastatin +1400%, simvastatin +1500%, atorvastatin +200%: more effect and more risk of muscle toxicity.",
    itens=L(89) + K("Toronja aumenta"),
    lacuna=LAC + "'grapefruit': zero notas em todos os acervos; a cópia da 02 (c-inibidores) cobra a isoforma, não a biodisponibilidade oral"),
 sh(1794499361956, "azul", B["nano"], "Fase biofarmacêutica: comprimido se desintegra e dissolve", 92, "cópia NEBLI viva da aula 01: dissolver vem antes de absorver",
    itens=K("Partícula menor")),
 au("c-nano", "Shrinking <b>drug particles</b> to nanometers enlarges their {{c1::surface area}}, so they dissolve faster and absorption rises when it is limited by dissolution",
    "V-pilar", B["nano"], "Partícula menor dissolve e absorve mais", 93, "lâminas 92-100; orientadoras q14; Banco p64q14",
    extra="Same dose: the 100 nm NanoCrystal reaches the highest levels, the 5 µm conventional form the lowest.<br>Nanoformulation also removed the food effect of fenofibrate." + IMGX("l97"),
    itens=L(92, 100) + K("Partícula menor"),
    lacuna=LAC + "'particle size dissolution', 'nanoparticle bioavailability': zero notas de farmacologia"),
 sh(1794508485557, "azul", B["perm"], "Peso molecular e lipofilicidade na permeabilidade", 101, "cópia NEBLI viva da aula 02 (lâmina 128 de lá): mesma relação das lâminas 101-102",
    itens=L(101, 102) + K("Baixo peso molecular")),
 sh(1794508478784, "azul", B["perm"], "P-gp no epitélio intestinal", 101, "cópia NEBLI viva da aula 02: P-gp no intestino reduz a absorção (apostila; Banco p3q2, p38q9; exercício 7)",
    itens=K("P-gp no enterócito", "A P-gp bombeia")),
 au("c-solubilidade", "<b>Oral bioavailability</b> is highest for drugs lipophilic enough to cross the gut wall yet {{c1::water-soluble}} enough to dissolve in the gut fluid",
    "A-aula", B["perm"], "Lipofílico mas hidrossolúvel = melhor F oral", 102, "apostila cap. 2 e exercício 4; Banco p31q4, p38q8, p74q37, p39q2",
    extra="A drug has to be dissolved to be absorbed.<br>Most drugs cross by passive diffusion; carriers move only drugs that resemble nutrients.",
    itens=K("Fatores da biodisponibilidade oral", "A maioria dos fármacos se absorve"),
    lacuna=LAC + "'lipophilic water soluble oral bioavailability': nenhum card; os de lipossolubilidade são de capilar e barreira"),
 sh(1790980910107, "azul", B["perm"], "Vilosidades aumentam a área absortiva", 103, "cópia NEBLI viva (UC08): a área do delgado (lâmina 103)",
    itens=L(103)),
 ak("ak-ph-amb", 1610986138534, "A-aula", B["perm"], "Meio ácido favorece absorver ácido", 104, "objetivos s1i, s1iv, s2iii; orientadoras q15; exercício 3",
    origin="Ankisthesia", itens=K("Ácido fraco fica não ionizado"),
    text="<b>Low pH</b> favors the absorption of weakly {{c1::acidic}} drugs; <b>high pH</b> favors the absorption of weakly {{c1::basic}} drugs."),
 au("c-hh", "For a <b>weak acid</b>, each pH unit above its pKa makes the ionized form {{c1::10}} times more abundant relative to the nonionized form",
    "A-aula", B["perm"], "Henderson-Hasselbalch de cabeça", 104, "objetivo s1i; Banco p31q3, p68q25, p42q4",
    extra="At pH = pKa, half is ionized.<br>Salicylic acid (pKa 3): half nonionized at pH 3, about 0.1% at pH 6.",
    itens=K("Ácido fraco fica não ionizado"),
    lacuna=LAC + "'Henderson-Hasselbalch', 'pKa ionized ratio': o Ankisthesia 1614190448511 fala de anestésico local, sem a regra de 10× por unidade"),
 au("c-area", "<b>Salicylic acid</b> (pKa 3) is more nonionized at pH 3, yet it is absorbed faster from the {{c1::intestine}} (pH 6) than from the stomach, because its absorptive area is hundreds of times larger",
    "V-pilar", B["perm"], "Área do intestino vence a ionização", 104, "lâminas 103-104; orientadoras q15",
    extra="Stomach about 0.1 m², each small-intestine segment about 60 m².<br>Ionization sets how easily each molecule crosses; area sets how many cross at once." + IMGX("l104"),
    itens=L(103, 104),
    lacuna=LAC + "'stomach intestine absorption pH area': nenhum card compara estômago × intestino na absorção de fármaco"),
 au("c-entero-pico", "A drug or its glucuronide that reaches the gut in the <b>bile</b> can be freed and reabsorbed, producing a late {{c1::second peak}} and prolonging its stay",
    "A-aula", B["entero"], "Êntero-hepático: segundo pico, permanência maior", 106, "lâminas 106-107; orientadoras q12",
    extra="Mycophenolate: a small late rise after the main peak; the reference (CellCept) and the generic overlap." + IMGX("l106"),
    itens=L(106, 107) + K("Ciclo êntero-hepático prolonga"),
    lacuna=LAC + "'enterohepatic second peak': só o diazepam 6-12 h do Ankisthesia (número de outra droga, excluído)"),
 ak("ak-entero", 1610987735929, "A-aula", B["entero"], "Ciclo êntero-hepático: bile → intestino → reabsorção", 107, "lâmina 107; orientadoras q12",
    origin="Ankisthesia", itens=L(107) + K("Ciclo êntero-hepático prolonga"), extra_add=IMG("l107")),
]

_FIX = _json.loads((HERE / "revisao-fix.json").read_text())
_N = _FIX["new"]
CARDS += [
 au("c-elementos", _N["c-elementos"]["text"], "R-detalhe", B["tipos"], "Elementos de um medicamento", 11, "lâmina 11; apostila cap. 5 (revisor: falta L11)",
    extra=_N["c-elementos"]["extra"], itens=L(11) + K("Medicamento tem princípio ativo"),
    lacuna=LAC + "'active ingredient', 'pharmaceutical form', 'presentation': só o card da aula 01 (fármaco × medicamento × excipiente), outra relação"),
 au("c-determinacao", _N["c-determinacao"]["text"], "A-aula", B["bioeq"], "Como se determina a bioequivalência", 28, "lâminas 28-29 (revisor: falta L28)",
    extra=_N["c-determinacao"]["extra"], itens=L(28, 29),
    lacuna=LAC + "'bioequivalence determination', 'urinary excretion bioequivalence': zero notas"),
 au("c-nifedipina", _N["c-nifedipina"]["text"], "A-aula", B["alimento"], "Alimento pode acelerar a absorção (nifedipina)", 81, "lâminas 81-83 (revisor: falta L81-83)",
    extra=_N["c-nifedipina"]["extra"], itens=L(81, 83),
    lacuna=LAC + "'nifedipine food', 'food increases Cmax': zero notas"),
 au("c-fenofibrato", _N["c-fenofibrato"]["text"], "A-aula", B["nano"], "Nanoformulação elimina o efeito do alimento", 94, "lâminas 94-96 e 98 (revisor: falta L94-96)",
    extra=_N["c-fenofibrato"]["extra"], itens=L(94, 96) + L(98),
    lacuna=LAC + "'fenofibrate food effect', 'nanoparticle food': zero notas"),
 au("c-ph-trato", _N["c-ph-trato"]["text"], "A-aula", B["perm"], "pH do estômago e do jejuno", 103, "lâmina 103 (revisor: falta L103)",
    extra=_N["c-ph-trato"]["extra"], itens=L(103) + K("Ácido fraco fica não ionizado"),
    lacuna=LAC + "'gastric pH', 'jejunum pH': AnKing traz secreção ácida, não o pH dos meios em que o fármaco se absorve"),
]
for _c in CARDS:
    if _c["key"] in _FIX["fix"]:
        _c["text"] = _FIX["fix"][_c["key"]]["text"]; _c["extra"] = _FIX["fix"][_c["key"]]["extra"]
for _c in CARDS:
    if _c["key"] == "c-crossover":
        _c["extra"] = "Each volunteer is their own control, so differences between people drop out."
    if _c["key"] == "c-nano":
        _c["extra"] = _c["extra"].replace("<br>Nanoformulation also removed the food effect of fenofibrate.", "")
    if _c["key"] == "c-solubilidade":
        _c["alvo"] = "Fatores da biodisponibilidade oral (organizador)"; _c["itens"] = _c["itens"] + K("Além da primeira passagem", "P-gp no enterócito")

finalizar(CARDS, HERE, BUSCA)

IMAGENS_VISTAS = {
 "u19fc03-l81.png": "lâmina 81 sem título nem rodapé: Cmax da nifedipina em jejum × café continental × inglês (maior)",
 "u19fc03-l94.png": "lâmina 94: fenofibrato 160 mg (35% de diferença alimentado × jejum) × 145 mg nanoformulado (equivalente)",
 "u19fc03-l78.png": "lâmina 78 sem título nem rodapé: Cmax do paracetamol em jejum × café continental × inglês",
 "u19fc03-l84.png": "lâmina 84 sem título: posaconazol suspensão em jejum × refeição pouco gordurosa × gordurosa",
 "u19fc03-l23.png": "lâmina 23 sem título nem conclusões: dissolução in vitro (esq.) e níveis plasmáticos (dir.) de produtos de glibenclamida",
 "u19fc03-l37.png": "lâmina 37 sem título: curva oral com Cmax e tmax marcados",
 "u19fc03-l40.png": "lâmina 40 sem título: sertralina Zoloft × Tolrest, curvas sobrepostas (24 voluntários)",
 "u19fc03-l63.png": "lâmina 63 sem título: curva da amoxicilina 500 mg oral, subida rápida, pico e queda",
 "u19fc03-l71.png": "lâmina 71 sem título: luz intestinal → parede → veia porta → fígado → local de medida, com fezes e metabolismo",
 "u19fc03-l97.png": "lâmina 97 sem título nem fonte: concentração plasmática por tamanho de partícula (100 nm a 5 µm)",
 "u19fc03-l104.png": "lâmina 104 sem título: ácido salicílico que resta para absorver no estômago pH 3 × intestino pH 6",
 "u19fc03-l106.png": "lâmina 106 sem título: micofenolato referência × genérico, pico precoce e elevação tardia",
 "u19fc03-l107.png": "lâmina 107 sem título: ciclo êntero-hepático (fígado, bile, intestino, veia porta)",
}
REVISAO = {}
ESCOPO = {"objetivo": _L["o_que_a_aula_ensina"], "centrais": [(c["alvo"], c["key"]) for c in CARDS if str(c.get("motivo", "")).startswith("V-")],
          "exemplos": [("substituição por genérico", "c-nocebo")], "outras_aulas": [("outras vias de administração", "05 Farmacocinética III")]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
