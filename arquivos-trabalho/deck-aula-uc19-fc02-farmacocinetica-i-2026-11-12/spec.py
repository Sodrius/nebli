# Especificação — Farmacocinética I: bôlus EV, Clearance I e II (UC19 P1, Farmacologia; 184 lâminas do De Nucci). Pipeline v20:
# todo card aponta os itens da lista.json que faz lembrar. Ordem = lâminas.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {"ak-creatinina": {"Extra": "mesmo texto e mesma figura do AnKing; só a largura fixa de 493 px virou responsiva (figura legível no celular)"}, "ak-ordem1-curva": {'Extra': 'acrescentada a curva real da lâmina 3 (item visual da aula, MODELOS C5); texto do AnKing intacto'}, "ak-peg": {'Extra': 'acrescentada uma linha com o porquê ensinado na lâmina 23 (nuvem de hidratação reduz filtração e proteólise)'}, "ak-vd-def": {'Extra': 'acrescentada a figura da lâmina 38 (Vd de fármacos de 1 a 100 000 L), item visual da aula'}, "ak-renal-def": {'Extra': 'acrescentada a figura da lâmina 111 (plasma na artéria e veia renal), item visual da aula'}, "ak-renal-eq": {'Extra': 'retirado só o estilo de cor branca herdado de cópia, que some no tema claro; texto igual'}, "ak-creat-super": {'Extra': 'retirado o <br> final vazio pelo build; texto igual'}, "ak-manut-renal": {'Extra': 'acrescentada a figura da lâmina 121 (reduzir dose × alongar intervalo); o <br> final vazio retirado pelo build; texto igual'}, "ak-fase2": {'Extra': 'retirados pelo build a figura do metabolismo do paracetamol (fora desta aula) e o crédito Wikimedia embaixo (sem fonte embaixo, MODELOS C5); texto igual'}, "sh-1792241003542": {'Extra': 'cópia NEBLI viva de aula anterior: a linha sobre dose renal no idoso foi acrescentada naquela aula; nada mudou nesta'}, "sh-1794499373940": {'Text': 'cópia NEBLI viva da aula 01: negrito/sublinhado tirados de dentro das lacunas naquela aula (gate de forma)', 'Extra': 'cópia NEBLI viva da aula 01: verso de uma linha acrescentado naquela aula'}, "ak-pgp-local": {'Text': 'negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual'}, "ak-inulina": {'Text': 'negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual'}, "ak-cx-menor": {'Text': 'negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual'}, "ak-ph-base": {'Text': 'negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual'}, "ak-ph-acido": {'Text': 'negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual'}, "ak-cilastatina": {'Text': 'negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual'}, "ak-fase1-produto": {'Text': 'negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual'}, "ak-fase2-produto": {'Text': 'negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual'}, "ak-carbamazepina": {'Text': 'negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual'}, "ak-erva": {'Text': 'negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual'}, "ak-claritro": {'Text': 'negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual'}, "ak-nat2": {'Text': 'negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual'}, "ak-vd-formula": {'Text': 'fórmula inteira na lacuna virou frase com lacuna curta no denominador (C0), a relação que a aula usa (Vd = Dose/C0)'}, "ak-ataque": {'Text': 'fórmula inteira na lacuna virou frase com lacuna no Vd, que é o que se recupera; mesma fórmula'}, "ak-manutencao": {'Text': 'fórmula inteira na lacuna virou frase com lacuna no clearance; mesma fórmula'}, "ak-cl-formula": {'Text': 'as duas fórmulas inteiras na lacuna viraram uma frase com lacunas curtas (concentração plasmática, Ke)'}, "ak-ph-ionizado": {'Text': "lacuna reduzida a 'Ionized'; o '(trapped in urine)' fica visível como porquê"}, "ak-varfarina-cyp2c9": {'Text': 'lacuna de 6 palavras reduzida à sigla VKORC1 com o nome por extenso fora; negrito tirado da lacuna'}, "ak-extracao-fluxo": {'Text': "negrito reduzido a 'low' e 'high', que discriminam as duas linhas; texto igual"}}
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc19-fc02-20261112a"
SHORT = "u19fc02"
LESSON = "2026-uc19-farmacologia-02-farmacocinetica-i"
DECK = "NEBLI::UC19::P1::Farmacologia::02 Farmacocinética I"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 + PLANO-FARMACO, 12/11/2026"
_IMGS = {k: f"u19fc02-{k}.png" for k in ("l3", "l38", "l111", "l113", "l121", "l180", "l129", "l138", "l174", "l178", "l12", "l18", "l19", "l34", "l99", "l120", "l153")}
MEDIA = {v: f"img/{v}" for v in _IMGS.values()}
IMG = lambda k: f'<img src="{_IMGS[k]}" style="width:100%;max-width:850px;height:auto">'
IMGX = lambda k: "<br><br>" + IMG(k)
BUSCA = ("Três caminhos (12/11): seções FirstAid 05_Pharm 01–03 e 14_Renal 03, Bootcamp Pharmacology 02 e 04, B&B, NinjaNerd e Physeo de "
         "farmacocinética (busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt, 29 consultas); significado em "
         "todos os acervos e NEBLI vivo (busca/semantica.jsonl, 34 consultas). ")
EXCLUIDOS = [
 (1490066253471, "bicarbonato no tratamento da intoxicação é conduta; o princípio do pH urinário já está em 1474922575831"),
 (1490066229194, "cinética de ordem zero não é ensinada nesta aula (só primeira ordem)"), (1490066236446, "ordem zero, fora da aula"),
 (1490066244440, "ordem zero, fora da aula"), (1490066178586, "compartimento do Vd baixo: já dito pelos cards de tipo de molécula"),
 (1490066181877, "idem"), (1490066185604, "idem"), (1462849196492, "classifica insulinas por duração; o autoral c-insulina ensina o porquê da absorção"),
 (1462849107376, "duração das insulinas rápidas sem o mecanismo"), (1610987510497, "propofol: mesma relação do 1712360443539, fármaco de anestesia"),
 (1565123306620, "fase de distribuição: o autoral c-fases cobra a leitura do gráfico da lâmina 18"),
 (1474763228918, "Cx > TFG: secreção; o trio filtração/secreção/reabsorção fica com 1474763216543 e 1474763220134"),
 (1509745235242, "voriconazol não é citado na aula"), (1471999998145, "QT longo por antiarrítmicos: clínica fora da aula"),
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


B = {n: f"B-{n}" for n in ("bolus", "fases", "formul", "vd", "vdex", "ataque", "repet", "cl", "transp", "infusao", "renal", "irc", "perm",
                           "ph", "pop", "gen", "ind", "cyp", "clopi", "inib", "poli", "oral", "idade")}
LAC = "busquei nos três caminhos (seções FirstAid/Bootcamp/Physeo de farmacocinética, palavra-chave e significado em todos os acervos): "

CARDS = [
 ak("ak-ordem1-curva", 1490066239613, "V-pilar", B["bolus"], "Queda exponencial = primeira ordem", 2, "a curva do bôlus da lâmina 3 é exponencial (C = C0·e^-kt, fração constante por tempo)",
    itens=L(2, 9) + K("Farmacocinética descreve"), extra_add=IMG("l3")),
 au("c-semilog", "On a <b>semilog plot</b> of plasma concentration after an IV bolus, the line crosses the y-axis at {{c1::C0}} and its slope is {{c2::-k}}",
    "V-pilar", B["bolus"], "Leitura do gráfico semilog: intercepto C0, inclinação -k", 10,
    "ln C = ln C0 - kt é a forma que a aula usa para tirar C0 e k do gráfico",
    extra="Taking ln of C = C0·e^-kt turns the exponential fall into a straight line.<br>C0 is extrapolated: no elimination has happened yet." + IMGX("l12"),
    itens=L(10, 13) + K("Monocompartimental", "Farmacocinética descreve") + ["LV-newton"],
    lacuna=LAC + "'semilog slope', 'ln C', 'C0 intercept'; só há Lineweaver-Burk e curvas de outros temas; nenhum card cobra C0 e -k no gráfico da concentração"),
 au("c-t12", "In <b>first-order elimination</b>, half-life equals {{c1::0.693}} divided by the elimination constant {{c2::k}}",
    "V-pilar", B["bolus"], "t½ = 0,693/k", 14, "a dedução das lâminas 14–17 termina em t½ = 0,693/k (eq. 3)",
    extra="0.693 is ln 2: at one half-life C is C0/2.<br>k = 0.231/h means 23.1% per hour, so 3 h removes 50%, not 69%, because C keeps falling.",
    itens=L(14, 17) + K("t½ = 0,693/k", "k = 0,693/t½") + ["AP-k"],
    lacuna=LAC + "'half-life 0.693', 'elimination constant'; o AnKing 1490066195477 dá t½ = 0,7·Vd/CL, sem a relação com k que a aula deduz"),
 au("c-mrt", "In a <b>one-compartment model</b>, the mean residence time of a drug equals {{c1::1/k}}",
    "R-detalhe", B["bolus"], "MRT = 1/k", 17, "apostila e livro do professor definem o MRT; cai em questão (meia-vida 14,5 h → MRT ≈ 21 h)",
    extra="With k = 0.1/h, molecules stay on average 10 h in the body.<br>MRT = t½/0.693, so it is longer than the half-life.",
    itens=K("Tempo médio de residência") + ["AP-mrt"],
    lacuna=LAC + "'mean residence time', 'MRT'; zero notas em todos os acervos"),
 au("c-fases", "After an <b>IV bolus</b>, the steep initial fall of plasma concentration is the {{c1::distribution}} phase, and the straight line after it is the {{c2::elimination}} phase",
    "A-aula", B["fases"], "Fase de distribuição × eliminação no gráfico", 18, "lâmina 18 e Q31: a queda inicial é a distribuição",
    extra="Early on the drug leaves plasma for tissues; later the fall reflects only elimination.<br>Vd is calculated from C0 extrapolated from the elimination line." + IMGX("l18"),
    itens=L(18) + K("Queda inicial"),
    lacuna=LAC + "'distribution phase'; só o Ankisthesia 1565123306620 define a fase em modelo bicompartimental, sem o gráfico nem a eliminação ao lado"),
 au("c-vrg", ORG("<b>Lipophilic drug</b> after an IV bolus, compartment that peaks with:<br><br>- highest blood flow (brain, heart): {{c1::vessel-rich organs}}<br>- intermediate flow: {{c2::muscle}}<br>- lowest flow: {{c2::fat}}"),
    "A-aula", B["fases"], "Ordem de pico: VRG → músculo → gordura", 19, "lâmina 19 e Q35: a ordem segue a perfusão",
    extra="Blood flow decides the order: brain and heart get the drug first, fat last.<br>Redistribution to muscle and fat ends the effect of a single dose." + IMGX("l19"),
    itens=L(19),
    lacuna=LAC + "'vessel rich group', 'four-compartment', 'redistribution'; o AnKing do tiopental (1484778178394) cobra a redistribuição, não a ordem dos compartimentos"),
 ak("ak-tiopental-redist", 1484778178394, "A-aula", B["fases"], "Redistribuição encerra o efeito", 19, "objetivo de FC: redistribuição como modo de interromper a ação",
    itens=K("Queda inicial")),
 au("c-liberacao", "An <b>extended-release</b> morphine capsule changes the rate of {{c1::absorption}}, so it reduces peaks and troughs without changing the elimination {{c2::half-life}}",
    "A-aula", B["formul"], "Liberação estendida muda a absorção, não a eliminação", 20, "lâminas 20–22 e Q10",
    extra="The drug still leaves the body at the same rate; only its entry is slowed.<br>One daily dose then replaces six oral solution doses.",
    itens=L(20, 22) + K("Formulação de liberação"),
    lacuna=LAC + "'extended release', 'sustained release absorption'; nenhum card de farmacocinética da liberação prolongada"),
 ak("ak-peg", 1497439509366, "A-aula", B["formul"], "PEGilação prolonga a meia-vida", 23, "lâminas 23–24 e Q39 (interferon peguilado)",
    itens=L(23, 24) + K("Formulação de liberação"), extra_add="The PEG cloud of water slows renal filtration and proteolysis, lowering clearance.",
    text='<div><div>PEGylation of <b>interferons</b> allows what pharmacological property to be extended?</div></div><br><div>{{c1::Half-life}}</div>'),
 au("c-insulina", ORG("<b>Subcutaneous insulin</b> absorption:<br><br>- lispro, aspart, glulisine stay as {{c1::monomers}}: fastest peak<br>"
                      "- regular insulin forms {{c1::hexamers}} that must dissociate: slower<br>- glargine {{c2::precipitates}} at neutral pH: slow, no peak<br>"
                      "- detemir binds {{c2::albumin}} through a fatty acid: long action"),
    "A-aula", B["formul"], "Por que cada insulina absorve rápido ou devagar", 25, "lâminas 25–36 e Q40: o professor explica a duração pela forma molecular",
    extra="Absorption speed, not elimination, sets how long each insulin acts." + IMGX("l34"),
    itens=L(25, 37) + K("Glargina"),
    lacuna=LAC + "'lispro hexamer', 'glargine precipitate', 'detemir albumin'; os AnKing 1462849196492 e 1462849107376 só classificam por duração, sem o mecanismo"),
 ak("ak-vd-def", 1490061652098, "V-pilar", B["vd"], "Vd = volume teórico", 38, "lâminas 38–39: Vd varia muito e é aparente", itens=L(38, 39) + L(48, 51), extra_add=IMG("l38"),
    text='What <u>pharmacokinetic term</u> describes the theoretical volume occupied by the <b>total amount of drug</b> relative to its plasma concentration?<br><br>{{c1::Volume of distribution}} (V<sub>d</sub>)'),
 ak("ak-vd-grande", 1490066162567, "A-aula", B["vd"], "Molécula grande/carregada: Vd baixo", 40, "objetivo de distribuição; apostila (plasma ~4 L)", itens=L(40, 42) + ["AP-dist"]),
 ak("ak-vd-hidro", 1490066171169, "A-aula", B["vd"], "Hidrofílico pequeno: Vd médio", 43, "apostila: extracelular ~14 L", itens=L(43)),
 ak("ak-vd-lipo", 1490066174929, "V-pilar", B["vd"], "Lipofílico: Vd alto", 44, "lâminas 43–45 (coeficiente de partição) e exercício 9",
    itens=L(44, 45) + K("Vd maior que a água") + ["AP-vdt"]),
 ak("ak-vd-formula", 1490066159100, "V-pilar", B["vd"], "Vd = Dose/C0", 46, "lâminas 46–47 e 52; Q8", itens=L(46, 47) + L(52) + K("Vd = Dose/C0"),
    text='<b>Volume of distribution</b> (V<sub>d</sub>) is estimated as F × dose divided by the {{c1::initial plasma concentration}} (C<sub>p0</sub>)'),
 ak("ak-ataque", 1490066204599, "V-pilar", B["ataque"], "Dose de ataque = C × Vd", 53, "caso da aminofilina (lâminas 53–54)",
    itens=L(53, 54) + K("Dose de ataque") + ["LV-lento"],
    text='<b>Loading dose</b> = {{c1::target plasma concentration}} × volume of distribution / F'),
 au("c-fracao", "After {{c1::n}} <b>half-lives</b> the fraction of a dose still in the body is (½)ⁿ, so after about {{c2::5}} half-lives it is practically gone",
    "V-pilar", B["ataque"], "Fração que resta = (½)^n", 55, "lâminas 55–59 e várias questões de cálculo",
    extra="e^-kt = e^-0.693·n = (½)ⁿ, with n = t/t½.<br>One half-life leaves 50%, two leave 25%, three leave 12.5%.",
    itens=L(55, 59) + K("Fração que resta"),
    lacuna=LAC + "'fraction remaining half-lives', 'five half-lives eliminated'; o AnKing só cobra 4–5 meias-vidas para o platô da infusão"),
 au("c-acumulo", "With a <b>dose every interval τ</b>, each new dose adds to what remains (r = e^-kτ) until the amount lost per interval equals {{c1::one dose}}: the {{c2::steady state}}",
    "V-pilar", B["repet"], "Doses repetidas acumulam até o platô", 60, "lâminas 60–74 deduzem Qmax e Qmin; cai em questão de intervalo e platô",
    extra="At steady state Qmax = Dose/(1 − r) and Qmin = Qmax − Dose.<br>The same daily total split in shorter intervals fluctuates less." + IMGX("l138"),
    itens=L(60, 74) + L(138) + K("Doses repetidas") + ["LV-ss"],
    lacuna=LAC + "'accumulation', 'repeated dosing steady state', 'dosing interval'; só há os cards de dose de manutenção e de 4–5 meias-vidas"),
 au("c-extracao", ORG("<b>Hepatic extraction</b>, E = (Ca − Cv)/Ca:<br><br>- venous concentration zero: E = {{c1::1}}<br>"
                       "- venous equal to arterial: E = {{c1::0}}<br>- organ clearance = blood flow × {{c2::E}}"),
    "V-pilar", B["cl"], "Fração de extração e Cl = Fx·E", 76, "lâminas 76–88 e Q12–15",
    extra="E is the share of drug removed in one pass through the organ.<br>Clearance has units of flow because it is part of the organ's blood flow.",
    itens=L(76, 88) + K("E = (Ca - Cv)/Ca"),
    lacuna=LAC + "'extraction ratio', 'Ca Cv', 'clearance blood flow'; o Ankisthesia 1712359681436 só dá E = 1 na primeira passagem, sem a fórmula nem Cl = Fx·E"),
 ak("ak-extracao-fluxo", 1712360443539, "A-aula", B["cl"], "Baixa extração: capacidade hepática; alta: fluxo", 89, "lâminas 89 e 91; Q16–17",
    origin="Ankisthesia", itens=L(89) + L(91) + K("Alta extração"),
    text='The metabolism of drugs with <b>low</b> hepatic extraction ratio (much less than 1) will have&nbsp;{{c1::hepatic function}} as the <u>rate-limiting step.</u><div><br></div><div>The metabolism of drugs with&nbsp;<b>high</b> hepatic extraction ratio (close to 1)&nbsp;will have&nbsp;{{c1::liver blood flow}} as the <u>rate-limiting step.</u></div>'),
 au("c-lidocaina", "Propranolol lowers the clearance of <b>lidocaine</b>, a high-extraction drug, because it reduces {{c1::hepatic blood flow}}",
    "A-aula", B["cl"], "β-bloqueador reduz fluxo e o Cl da lidocaína", 90, "lâmina 90: o exemplo do professor para a dependência de fluxo",
    extra="High-extraction drugs are cleared as fast as blood brings them to the liver.<br>Low-extraction drugs (warfarin, diazepam) would not change.",
    itens=L(90),
    lacuna=LAC + "'lidocaine propranolol', 'hepatic blood flow clearance'; nenhum card liga a queda de fluxo ao clearance"),
 ak("ak-pgp-local", 1518398899725, "A-aula", B["transp"], "P-gp no intestino, túbulo e barreira", 92, "lâmina 92 e exercício 7 (loperamida)",
    itens=L(92) + K("P-gp faz efluxo") + ["LV-pgp"],
    text='The <b>P-glycoprotein</b> pump is normally found in {{c1::intestinal}} and {{c2::renal tubular}} epithelial cells and the {{c3::blood-brain barrier}} to <u>eliminate foreign compounds</u> from the body'),
 ak("ak-pgp-atp", 1518398747905, "R-detalhe", B["transp"], "P-gp: bomba de efluxo dependente de ATP", 92, "livro do professor (transportadores ABC)", itens=K("P-gp faz efluxo")),
 au("c-css", "During a <b>constant IV infusion</b>, steady-state concentration = infusion rate / {{c1::clearance}}, so doubling it {{c2::halves}} Css",
    "V-pilar", B["infusao"], "Css = R0/Cl", 93, "caso da aminofilina em infusão (lâminas 93–97) e Q1, Q7",
    extra="At the plateau intake equals elimination: R0 = Cl × Css.<br>That is how clearance is measured: infusion rate divided by Css.",
    itens=L(93, 96) + K("Css de infusão") + ["LV-infusao"],
    lacuna=LAC + "'steady state infusion rate clearance', 'Css'; o AnKing 1490066207488 dá a dose de manutenção com τ e F, não a relação Css = R0/Cl da infusão"),
 ak("ak-manutencao", 1490066207488, "A-aula", B["infusao"], "Dose de manutenção = C × Cl × τ/F", 95, "dose de manutenção pelo clearance", itens=K("Css de infusão"),
    text='<b>Maintenance dose</b> = target plasma concentration × {{c1::clearance}} × dosing interval / F'),
 ak("ak-platô-infusao", 1490066198198, "V-pilar", B["infusao"], "Infusão: 4–5 meias-vidas até o platô", 99, "lâmina 99 caso A", itens=K("Css de infusão")),
 ak("ak-cl-formula", 1490066192922, "V-pilar", B["infusao"], "Cl = taxa de eliminação/C = Vd × k", 97, "lâminas 97–101 e Q11, Q19",
    itens=L(97, 98) + L(100, 101) + K("Clearance é o volume", "Cl = k × Vd"),
    text='<b>Drug clearance</b> = rate of elimination / {{c1::plasma concentration}} = V<sub>d</sub> × {{c1::K<sub>e</sub>}} (elimination constant)'),
 ak("ak-t12-vdcl", 1490066195477, "A-aula", B["infusao"], "t½ = 0,7·Vd/CL", 97, "liga meia-vida a Vd e Cl (questão de pediatria)", itens=K("Cl = k × Vd")),
 au("c-bolus-infusao", "Starting an <b>infusion</b> together with a <b>loading bolus</b> equal to Css × Vd brings the amount in the body to the plateau {{c1::immediately}}",
    "A-aula", B["infusao"], "Bôlus de ataque + infusão atinge o platô já", 99, "lâmina 99 (casos A–D)",
    extra="Infusion alone takes 4 to 5 half-lives.<br>A bolus too large or too small still converges to the same plateau." + IMGX("l99"),
    itens=L(99),
    lacuna=LAC + "'loading dose infusion plateau'; os AnKing só dão as fórmulas de ataque e de 4–5 meias-vidas, sem o efeito de somar os dois"),
 au("c-aditivo", "Total <b>systemic clearance</b> is the {{c1::sum}} of hepatic, renal and other clearances",
    "V-pilar", B["infusao"], "Aditividade dos clearances", 102, "lâminas 102–104, Q18 e objetivo de excreção",
    extra="Each elimination rate is Cl × C; dividing the sum of rates by C gives the sum of clearances.<br>Elimination = metabolism + excretion.",
    itens=L(102, 104) + K("Clearance sistêmico", "Excreção é a saída"),
    lacuna=LAC + "'total clearance sum', 'additive clearance'; zero cards sobre a soma das vias"),
 ak("ak-renal-def", 1474763194481, "A-aula", B["infusao"], "Cl renal = volume de plasma limpo por tempo", 105, "lâminas 105–111", itens=L(105, 108) + L(111), extra_add=IMG("l111"),
    text='{{c1::Renal clearance}} is the <u>volume of </u>{{c2::plasma}} completely cleared of a substance by the <b>kidneys</b> <i>per unit time</i>'),
 ak("ak-renal-eq", 1474763204239, "V-pilar", B["renal"], "Cl renal = U·V/P", 109, "lâminas 109–110, 130 e Q36",
    itens=L(109, 110) + L(130) + K("Cl renal = Cu", "AUC é a exposição")),
 ak("ak-inulina", 1474763614010, "V-pilar", B["renal"], "Inulina mede a TFG", 112, "lâmina 112 e Q37", itens=L(112),
    text='<div><div>{{c2::Inulin}} <b>clearance</b> can be used to calculate {{c1::GFR}} because it is <i>freely filtered</i> and is not <u>reabsorbed</u> or <u>secreted</u></div></div>'),
 ak("ak-cx-tfg", 1474763216543, "A-aula", B["renal"], "Cx = TFG: sem secreção nem reabsorção", 113, "lâmina 113 (filtração, secreção, reabsorção)", itens=L(113)),
 ak("ak-cx-menor", 1474763220134, "A-aula", B["renal"], "Cx < TFG: reabsorção", 113, "lâmina 113", itens=["AP-renal"],
    text='<div>If <b>C<sub>x</sub> </b>{{c2::&lt;}}<b> GFR</b>, there is net tubular {{c1::reabsorption}} of X </div>'),
 ak("ak-creatinina", 1474763658246, "V-pilar", B["renal"], "Creatinina estima a TFG", 114, "lâminas 114–117 e Q38", itens=L(114, 117) + ["LV-cg", "LV-renal25"],
    extra='- Steady-state creatinine level is a result of balance between creatinine synthesis in the muscle / excretion via glomerular filtration / proximal tubule secretion; thus, serum creatinine levels depend primarily on GFR<br><br>- Nonlinear relationship; a person\'s serum creatinine can be essentially normal even after 50% loss of kidney function; serum creatinine levels begin to rise significantly as GFR declines to &lt; 60 mL/min <br><br>- Slightly overestimates GFR due to extra secretion of creatinine in renal tubules<br><br><img src="50123ede978badffdb59494b30d5f2f1.png" style="width:100%;max-width:850px;height:auto">'),
 ak("ak-creat-super", 1474763662554, "R-detalhe", B["renal"], "Creatinina superestima a TFG (secreção)", 116, "De Nucci: Cockcroft-Gault superestima", itens=L(116),
    text='<div><b>Creatinine clearance</b> slightly {{c1::over}}<u>estimates</u> <b>GFR</b> because creatinine is moderately {{c1::secreted}} by renal tubules</div>'),
 sh(1792241003542, "azul", B["renal"], "TFG cai com a idade", 117, "cópia NEBLI viva: a idade reduz a eliminação renal (objetivo de excreção)", itens=K("Idoso e recém-nascido")),
 au("c-renaldose", "In <b>renal failure</b>, the half-life of a drug cleared only by the kidneys {{c1::rises}}, so the dose is reduced or the {{c2::interval}} between doses lengthened",
    "V-pilar", B["irc"], "Insuficiência renal: t½ sobe, ajustar dose ou intervalo", 118, "lâminas 118–127 e exemplo do professor (nefropata)",
    extra="Drugs not cleared by the kidneys keep the same half-life.<br>End-stage renal disease can also lower nonrenal clearance (fexofenadine)." + IMGX("l120"),
    itens=L(118, 127) + K("Na insuficiência renal"),
    lacuna=LAC + "'renal failure half-life', 'renal dose adjustment interval'; o AnKing só diz que a dose de manutenção cai, sem o porquê nem o intervalo"),
 ak("ak-manut-renal", 1490066212502, "A-aula", B["irc"], "Manutenção diminui na doença renal/hepática", 121, "lâminas 121–122", itens=L(121, 122), extra_add=IMG("l121")),
 ak("ak-ataque-renal", 1490066209783, "A-aula", B["irc"], "Dose de ataque não muda", 121, "ataque depende do Vd, não do Cl", itens=K("Na insuficiência renal")),
 au("c-perm", "A drug crosses the skin and the <b>blood-brain barrier</b> more easily the lower its molecular weight and the higher its {{c1::lipophilicity}}",
    "A-aula", B["perm"], "Peso molecular e lipofilicidade → permeabilidade", 128, "lâminas 128–129; objetivo de distribuição",
    extra="Lipophilicity is measured by the octanol/water partition coefficient.<br>P-gp substrates such as phenytoin enter the brain less than their lipophilicity predicts." + IMGX("l129"),
    itens=L(128, 129) + K("Lipofílico e de baixo peso"),
    lacuna=LAC + "'partition coefficient', 'blood-brain barrier lipophilic'; só o AnKing 1474571703670 sobre anti-histamínicos H1, sem a regra geral"),
 ak("ak-ph-ionizado", 1490066246680, "V-pilar", B["ph"], "Ionizado é eliminado (preso na urina)", 131, "lâminas 131–133", itens=L(131),
    text='In <b>urine</b>, the {{c1::ionized}} form of a drug is cleared more quickly because it is trapped and not reabsorbed'),
 ak("ak-ph-base", 1474922592292, "A-aula", B["ph"], "Urina ácida: mais excreção de base fraca", 131, "metanfetamina (lâmina 131)", itens=L(131),
    text='<div>At {{c1::low (acidic)}} urine pH, the<b> BH<sup>+</sup></b> form of a <b>weak base</b> exists, thus {{c3::increasing}} excretion </div>'),
 ak("ak-ph-acido", 1474922575831, "V-pilar", B["ph"], "Urina alcalina: mais excreção de ácido fraco", 132, "salicilato e fenobarbital (lâminas 132–134)",
    itens=L(132, 134) + K("Urina alcalina"),
    text='<div>At {{c1::high (alkaline)}} urine pH, the A- form of a <b>weak acid</b> exists, thus {{c3::increasing}} excretion</div>'),
 ak("ak-probenecida", 1504365355577, "A-aula", B["ph"], "Probenecida aumenta nível de penicilina", 135, "lâmina 135 (amoxicilina)", itens=L(135)),
 ak("ak-teofilina-cyp", 1474580933087, "R-detalhe", B["pop"], "Teofilina é metabolizada por CYP", 137, "lâmina 137 e Q5", itens=L(137)),
 au("c-fumo", "<b>Smoking</b> induces CYP1A2, so after quitting theophylline clearance {{c1::falls}} and its levels {{c2::rise}}",
    "A-aula", B["pop"], "Fumo induz CYP1A2; parar eleva a teofilina", 137, "lâmina 137 (fumantes têm Cl maior) e Q5, Q25",
    extra="Polycyclic hydrocarbons in smoke increase CYP1A2 synthesis.<br>Theophylline has a narrow window, so the rise causes tremor and tachycardia.",
    itens=L(137) + K("Indutor (rifampicina"),
    lacuna=LAC + "'smoking CYP1A2', 'theophylline smoking'; os AnKing de teofilina tratam do mecanismo e do efeito adverso, não do fumo"),
 au("c-variab-genetica", "With the same dose, <b>nortriptyline</b> levels vary widely between people but little between identical twins, because its metabolism depends on {{c1::genes}} (CYP2D6)",
    "A-aula", B["gen"], "Variabilidade do metabolismo é genética", 140, "lâminas 140–142",
    extra="Poor CYP2D6 metabolizers reach much higher levels; people with many gene copies, much lower.",
    itens=L(140, 142),
    lacuna=LAC + "'nortriptyline', 'twins metabolism', 'interindividual variability'; nenhum card"),
 ak("ak-varfarina-cyp2c9", 1488765308661, "A-aula", B["gen"], "Varfarina: polimorfismo de CYP2C9", 143, "lâminas 143–145", itens=L(143, 145),
    text='<div>Metabolism of <b>warfarin</b> is affected by <i>polymorphisms</i> in the genes for {{c1::VKORC1}} (vitamin K epoxide reductase complex) and {{c2::CYP2C9::specific P450 enzyme}}</div>'),
 ak("ak-rifampicina", 1503259126424, "V-pilar", B["ind"], "Rifampicina induz CYP", 146, "lâminas 146 e 173; Q3", itens=L(146) + L(173)),
 au("c-inducao", "An enzyme <b>inducer</b> raises CYP {{c1::synthesis}}, so clearance of its substrates rises and their levels and effect fall over {{c2::days}}",
    "V-pilar", B["ind"], "Mecanismo e curso da indução", 146, "lâminas 146 e 149–150; objetivo de indução",
    extra="Rifampicin given for 3 days drops warfarin levels and prothrombin time.<br>Phenobarbital's effect on dicumarol follows phenobarbital's own 4-day half-life.",
    itens=L(149, 150) + K("Indutor (rifampicina"),
    lacuna=LAC + "'enzyme induction time course'; os AnKing só nomeiam indutores, sem o mecanismo nem o tempo"),
 sh(1794499373940, "verde", B["ind"], "Barbitúricos induzem CYP", 149, "cópia NEBLI viva (aula 01): fenobarbital/pentobarbital induzem", itens=L(149, 150)),
 au("c-cyp2d6", "<b>Poor CYP2D6 metabolizers</b> given standard oral metoprolol have {{c1::higher}} plasma levels and more side effects than extensive metabolizers",
    "A-aula", B["ind"], "Metabolizador pobre de CYP2D6 acumula", 147, "lâmina 147 e Q10 (Clearance II)",
    extra="Less first-pass metabolism leaves more drug in the blood.<br>Codeine works the other way: CYP2D6 turns it into morphine.",
    itens=L(147) + K("Polimorfismos (CYP2D6") + ["LV-codeina"],
    lacuna=LAC + "'CYP2D6 poor metabolizer', 'metoprolol'; nenhum card; o AnKing 1525889378661 só diz que a codeína não é ativa"),
 ak("ak-codeina", 1525889378661, "R-detalhe", B["ind"], "Codeína não é ativa por si", 147, "livro do professor: pró-fármaco do CYP2D6", itens=["LV-codeina"]),
 au("c-fu", "Only the {{c1::free}} drug acts and is cleared; with 99.9% <b>plasma protein binding</b>, displacing just 0.1% {{c2::doubles}} the fraction that can act",
    "V-pilar", B["ind"], "Fração livre e deslocamento da ligação", 151, "lâmina 151 (fenilbutazona e varfarina) e objetivo de ligação proteica",
    extra="Acidic drugs bind albumin, basic drugs α1-acid glycoprotein.<br>The risk matters most for narrow-index drugs such as warfarin.",
    itens=L(151) + K("Só o fármaco livre") + ["LV-fu", "LV-alfa1"],
    lacuna=LAC + "'free drug protein binding', 'displacement'; só cards de Vd baixo e Ankisthesia de neonatos, sem a fração livre"),
 ak("ak-imipenem-dhp", 1505265548040, "R-detalhe", B["ind"], "Imipenem é degradado pela desidropeptidase renal", 152, "lâmina 152 e Q9", itens=L(152) + K("Cilastatina")),
 ak("ak-fase1", 1490066261471, "V-pilar", B["cyp"], "Fase I: oxidação, redução, hidrólise", 153, "objetivo e Q21", itens=K("Biotransformação") + ["AP-biot"]),
 ak("ak-fase1-produto", 1490066263554, "A-aula", B["cyp"], "Fase I: metabólito pouco polar, ainda ativo", 153, "apostila", itens=["LV-enalapril"],
    text='<div><b>Phase</b> {{c1::I}} <u>drug metabolism</u> usually yields <b><i>slightly</i> polar</b>, water-soluble metabolites (often still <b>active</b>)</div>'),
 ak("ak-fase2", 1490066265387, "V-pilar", B["cyp"], "Fase II: conjugação", 153, "objetivo e livro (UGT)", itens=["LV-ugt"]),
 ak("ak-fase2-produto", 1490066268966, "A-aula", B["cyp"], "Fase II: muito polar, inativo", 153, "apostila: polar para excretar", itens=["AP-biot"],
    text='<div><div><b>Phase</b> {{c1::II}} <u>drug metabolism</u> usually yields <b><i>very</i> polar</b>, water-soluble metabolites (<b>inactive</b>)</div></div>'),
 au("c-cyp-pct", "The <b>CYP isoform</b> that metabolizes the largest share of clinically used drugs (about a third) is {{c1::CYP3A4/5}}",
    "V-pilar", B["cyp"], "CYP3A4/5 metaboliza ~36%", 153, "lâmina 153 e Q22",
    extra="Next come CYP2D6 (21%) and CYP2C8/9 (17%).<br>CYP3A4 is also abundant in the intestinal wall." + IMGX("l153"),
    itens=L(153) + K("CYP3A4/5 metaboliza"),
    lacuna=LAC + "'CYP3A4 most drugs', 'percentage CYP isoforms'; nenhum card dá a fração"),
 au("c-clopidogrel", "<b>Clopidogrel</b> is a {{c1::prodrug}} activated by CYP2C19, so omeprazole, which inhibits this enzyme, {{c2::reduces}} its antiplatelet effect",
    "V-pilar", B["clopi"], "Clopidogrel: pró-fármaco do CYP2C19; IBP reduz o efeito", 154, "lâminas 154–164; Q7, Q23 e Clearance II q1",
    extra="CYP2C19*2 carriers also form less active metabolite.<br>Prasugrel and ticagrelor depend less on CYP2C19.",
    itens=L(154, 164) + K("Clopidogrel é pró-fármaco"),
    lacuna=LAC + "'clopidogrel CYP2C19', 'omeprazole clopidogrel'; os AnKing de clopidogrel tratam do receptor P2Y12, não da ativação"),
 au("c-terfenadina", "<b>Ketoconazole</b> inhibits CYP3A4, so <b>terfenadine</b> accumulates and causes {{c1::QT prolongation}} with torsades de pointes",
    "A-aula", B["inib"], "Inibição de CYP3A4 eleva o substrato a nível tóxico", 165, "lâmina 165, Q2 e Clearance II q2",
    extra="Terfenadine is normally removed by first-pass CYP3A4 metabolism; blocked, it reaches the heart and blocks hERG K⁺ channels.",
    itens=L(165),
    lacuna=LAC + "'terfenadine', 'ketoconazole CYP3A4'; os AnKing de QT longo são de antiarrítmicos e azóis em geral, sem a interação"),
 au("c-inibidores", ORG("<b>CYP inhibitors</b> and the isoform they block (lecture tables):<br><br>- ketoconazole, clarithromycin, grapefruit: {{c1::CYP3A4}}<br>"
                         "- omeprazole: {{c2::CYP2C19}}<br>- fluoxetine, paroxetine: {{c2::CYP2D6}}<br>- disulfiram: {{c1::CYP2E1}}"),
    "A-aula", B["inib"], "Inibidor × isoforma", 166, "lâminas 158, 166–172; Q24, Q26, Q30",
    extra="Inhibition lowers the clearance of the substrates and raises their levels.<br>Grapefruit and clarithromycin inactivate CYP3A4 irreversibly (mechanism-based).",
    itens=L(148) + L(166, 172) + K("Inibidor de CYP"),
    lacuna=LAC + "'grapefruit CYP3A4', 'disulfiram CYP2E1', 'fluoxetine CYP2D6'; os AnKing nomeiam inibidores de CYP450 sem a isoforma"),
 ak("ak-claritro", 1505674705547, "A-aula", B["inib"], "Claritromicina/eritromicina inibem CYP", 171, "lâmina 171 (midazolam)", itens=L(171),
    text='Clarithromycin and erythromycin {{c1::inhibit}} <b>cytochrome P-450</b>'),
 ak("ak-ritonavir", 1506796939961, "R-detalhe", B["inib"], "Ritonavir: inibidor mais potente", 167, "tabela de inibidores (inibidores de protease)", itens=L(167)),
 ak("ak-carbamazepina", 1485127272816, "A-aula", B["inib"], "Carbamazepina induz CYP", 167, "tabela de indutores", itens=L(167),
    text='<div><b>Carbamazepine</b> is a(n) {{c2::inducer}} of {{c1::cytochrome P450}} and thus may have many drug interactions<br></div>'),
 ak("ak-erva", 1490137927528, "R-detalhe", B["inib"], "Erva-de-são-joão induz CYP", 168, "tabela de indutores (St. John's wort)", itens=L(168),
    text="<div><b>St. John's wort</b> is a(n) {{c1::inducer}} of <b>CYP-450</b></div>"),
 ak("ak-alcool", 1490137911734, "R-detalhe", B["inib"], "Álcool crônico induz CYP", 168, "objetivo de indução (álcool)", itens=K("Indutor (rifampicina")),
 au("c-cyp2c19", "In poor metabolizers of {{c1::CYP2C19}}, the fast hydroxylation of <b>S-mephenytoin</b> is lost and both enantiomers are cleared slowly",
    "R-detalhe", B["poli"], "Polimorfismo de CYP2C19 (mefenitoína)", 174, "lâmina 174 e Q27",
    extra="The same enzyme activates clopidogrel, so its variants also blunt antiplatelet therapy.<br>Panel A: normal metabolizers. Panel B: poor metabolizers, both curves slow and close." + IMGX("l174"),
    itens=L(174),
    lacuna=LAC + "'mephenytoin', 'CYP2C19 poor metabolizer'; nenhum card"),
 ak("ak-nat2", 1503257887579, "A-aula", B["poli"], "Isoniazida é metabolizada pela NAT2", 175, "lâminas 175–176 e Q4", itens=L(175, 176),
    text='<b>Isoniazid</b> is metabolized by the <u>hepatic enzyme</u> {{c1::N-acetyltransferase 2}} (NAT2)'),
 ak("ak-acetilador-inh", 1503257926878, "A-aula", B["poli"], "Acetilador lento: mais efeito adverso da isoniazida", 176, "Q4", itens=L(176)),
 au("c-cirrose", "In <b>cirrhosis</b>, a drug with high hepatic extraction taken orally escapes first-pass metabolism, so its oral bioavailability and half-life {{c1::increase}}",
    "A-aula", B["idade"], "Cirrose: F e t½ sobem; AUC aumenta", 178, "lâminas 177–178 e 182–184; Q29 e Clearance II q5",
    extra="Fewer hepatocytes and portosystemic shunts reduce hepatic clearance (verapamil, amprenavir AUC by Child-Pugh).<br>Morphine shows how much first pass normally removes: oral F ≈ 20%." + IMGX("l178"),
    itens=L(136) + L(177, 178) + L(182, 184) + K("Cirrose reduz"),
    lacuna=LAC + "'cirrhosis bioavailability', 'Child-Pugh AUC'; nenhum card; os de primeira passagem são de carcinoide"),
 au("c-idade", ORG("<b>Age</b> and drug metabolism (lecture graphs):<br><br>- newborns and older adults: {{c1::longest}} diazepam half-life<br>"
                    "- young children: {{c2::higher}} clearance per kg of carbamazepine and valproate<br>- fetus and newborn: low intestinal {{c1::CYP3A4}} activity"),
    "A-aula", B["idade"], "Idade muda o metabolismo", 179, "lâminas 179–181; Q6 e Q28",
    extra="Phase I oxidation is lost first with aging.<br>Children often need more mg/kg than adults for the same plateau." + IMGX("l180"),
    itens=L(179, 181) + K("Idoso e recém-nascido"),
    lacuna=LAC + "'neonate CYP3A4', 'diazepam elderly half-life', 'children clearance per kg'; só o AnKing 1490066273472 (fase I no idoso)"),
 au("c-primeira-ordem", "In <b>first-order elimination</b>, a constant {{c1::fraction}} of the drug still in the body is eliminated per unit of time, so the concentration follows C = C0·e^-kt",
    "V-pilar", B["bolus"], "Primeira ordem: fração constante por tempo; C = C0·e^-kt", 4, "lâminas 4–9, orientadoras q32–q33 (revisor: falta mais pesada)",
    extra="The amount eliminated per hour falls as the concentration falls, but the percentage stays the same.<br>C0 is the concentration extrapolated to time zero, and k is the elimination constant.",
    itens=L(4, 9) + ["AP-k"], lacuna=LAC + "'constant fraction eliminated'; o AnKing 1490066232397 cobra o nome 'first-order' (mesma resposta do 1490066239613, já no deck), não a fração nem a equação"),
 sh(1794499361707, "verde", B["bolus"], "Farmacocinética × farmacodinâmica", 2, "cópia NEBLI viva da aula 01: o corpo faz ao fármaco × o fármaco faz ao corpo (Banco p38q7, p75q39)",
    itens=K("Farmacocinética descreve")),
 au("c-vd-volumes", ORG("<b>Apparent Vd</b> of a 70-kg adult, by type of drug:<br><br>- large or protein-bound: about {{c1::4 liters}}, the plasma<br>- small hydrophilic: about {{c1::14 liters}}, the extracellular fluid<br>- small lipophilic: about {{c1::42 liters}}, the total body water"),
    "A-aula", B["vd"], "Volumes de referência do Vd", 46, "apostila cap. 3; Banco p8q4, p13q2, p40q2; exercício 9",
    extra="A Vd far above 42 liters means the drug is sequestered in tissues: Vd is an apparent volume with no anatomic reality.",
    itens=["AP-dist"] + K("Vd maior que a água"), lacuna=LAC + "'volume of distribution 4 liters plasma'; os AnKing de Vd dão só baixo/médio/alto, sem os volumes"),
 au("c-vd-t12", "A drug with a very high <b>Vd</b> is mostly in tissues, out of reach of the eliminating organs, so its half-life is {{c1::prolonged}}",
    "A-aula", B["ataque"], "Vd alto prolonga a meia-vida", 52, "apostila cap. 4 (Vd e t½)",
    extra="t½ ≈ 0.7·Vd/Cl: raising Vd or lowering Cl lengthens it.<br>A large or protein-bound drug stays in plasma (Vd about 4 L), where the liver and kidney reach it.",
    itens=["AP-vdt"], lacuna=LAC + "'large volume of distribution half-life'; só a fórmula 1490066195477, sem o porquê"),
 au("c-dose-por-meia-vida", "With a dose every <b>half-life</b>, after about 5 half-lives the amount in the body oscillates between {{c1::1}} and {{c1::2}} doses",
    "A-aula", B["repet"], "Dose a cada meia-vida: platô entre 1 e 2 doses", 62, "fala do professor no livro; Banco p87q01, p23q4, p90q4",
    extra="Here r = e^-kτ = ½, the fraction of a dose left at the end of the interval, so Qmax = Dose/(1 − ½) = 2 doses and Qmin = Qmax − Dose = 1 dose.<br>The amount does not rise forever: the loss per interval grows until it equals one dose.",
    itens=["LV-ss"], lacuna=LAC + "'dosing every half-life steady state'; só o card de 4–5 meias-vidas da infusão"),
 au("c-oatp", "The <b>hepatic uptake</b> transporter {{c1::OATP1B1}} carries drugs such as atorvastatin from the blood into hepatocytes, so IV rifampicin, which inhibits it, raises atorvastatin exposure",
    "R-detalhe", B["transp"], "OATP1B1: captação hepática; rifampicina IV inibe", 92, "lâminas 92 e 173",
    extra="In the enterocyte and hepatocyte, P-gp pumps drugs out and CYP3A metabolizes them.<br>With OATP blocked the statin stays in the blood, so its AUC rises.",
    itens=L(92) + L(173), lacuna=LAC + "'OATP1B1 hepatic uptake'; zero cards de OATP; os de estatina tratam do HMG-CoA"),
 au("c-vias-excrecao", ORG("<b>Excretion</b> of drugs:<br><br>- main routes: {{c1::renal}} and {{c1::biliary}}<br>- lungs: main route only for {{c2::inhaled agents}}<br>- minor routes: sweat and {{c2::milk}}"),
    "A-aula", B["renal"], "Vias de excreção", 109, "objetivo FC s5ii; Banco p52q18",
    extra="Excretion is the exit of the drug or its metabolites from the body.<br>Elimination = metabolism + excretion.",
    itens=K("Excreção é a saída"), lacuna=LAC + "'routes of drug excretion'; só cards de leite e bile fora de farmacologia"),
 ak("ak-excrecao-renal", 1474922326239, "V-pilar", B["renal"], "Excreção = filtração + secreção − reabsorção", 113, "lâmina 113 e objetivo s5iii",
    itens=L(113) + ["AP-renal"]),
 au("c-eliminacao-renal-25", "A drug is considered <b>renally eliminated</b> when at least {{c1::25%}} of the dose is excreted unchanged in the urine",
    "R-detalhe", B["renal"], "Critério de eliminação renal", 116, "livro do professor (clearance renal)",
    extra="About 32% of the 200 most prescribed drugs are eliminated by the kidney.",
    itens=["LV-renal25"], lacuna=LAC + "'renally eliminated 25% unchanged'; nenhum card"),
 au("c-pgp-bhe", "Phenytoin and phenobarbital enter the brain less than their lipophilicity predicts because they are substrates of {{c1::P-glycoprotein}} at the <b>blood-brain barrier</b>",
    "A-aula", B["perm"], "P-gp na barreira limita a entrada no SNC", 129, "livro do professor (P-gp), exercício 7 da apostila",
    extra="P-gp pumps its substrates back into the blood.<br>Inhibiting it increases drug entry into the brain.",
    itens=["LV-pgp"] + K("P-gp faz efluxo"), lacuna=LAC + "'P-glycoprotein blood brain barrier phenytoin'; o AnKing 1518398899725 só localiza a bomba, sem a consequência"),
 ak("ak-bhe-juncoes", 1479430599490, "A-aula", B["perm"], "Barreira: junções firmes entre capilares sem fenestra", 129, "objetivo s3v; livro do professor",
    itens=K("Lipofílico e de baixo peso"), text='<div>One component of the <b>blood-brain barrier</b> is {{c1::tight junctions}} between <b>non-fenestrated</b> capillary endothelial cells </div>'),
 au("c-auc", "<b>Total exposure</b> to a drug is the area under the concentration-time curve (AUC), and clearance equals the IV {{c1::dose}} divided by the AUC",
    "A-aula", B["ph"], "Cl = Dose/AUC", 130, "lâmina 130, Banco p29q2, livro do professor",
    extra="Renal clearance is the total amount excreted in urine divided by the AUC.<br>For the same dose, a larger AUC means a lower clearance.",
    itens=L(130) + K("AUC é a exposição"), lacuna=LAC + "'clearance dose AUC'; nenhum card liga AUC a clearance"),
 au("c-reabsorcao-lipofilico", "<b>Lipophilic drugs</b> are {{c1::reabsorbed}} in the renal tubule, so the liver first converts them into more polar metabolites that the kidney can excrete",
    "V-pilar", B["cyp"], "Por que o fígado biotransforma", 153, "apostila cap. 2 (biotransformação); orientadoras q21",
    extra="A neutral lipophilic molecule diffuses back from the tubular lumen into the blood.<br>Phase I adds polarity (oxidation, reduction, hydrolysis); phase II conjugation makes metabolites very polar.",
    itens=["AP-biot"], lacuna=LAC + "'lipophilic reabsorbed tubule metabolism polar'; nenhum card dá o motivo"),
]

_TXT = {k: "negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual" for k in
        ("ak-peg", "ak-pgp-local", "ak-renal-def", "ak-inulina", "ak-cx-menor", "ak-creat-super", "ak-ph-base", "ak-ph-acido",
         "ak-fase1-produto", "ak-fase2-produto", "ak-carbamazepina", "ak-erva", "ak-claritro", "ak-nat2")}
_TXT.update({"ak-vd-def": "lacuna reduzida a 'Volume of distribution' (sigla fora) e negrito só no fragmento que discrimina; mesma pergunta",
             "ak-vd-formula": "fórmula inteira na lacuna virou frase com lacuna curta no denominador (C0), a relação que a aula usa (Vd = Dose/C0)",
             "ak-ataque": "fórmula inteira na lacuna virou frase com a lacuna na concentração-alvo; mesma fórmula",
             "ak-manutencao": "fórmula inteira na lacuna virou frase com lacuna no clearance; mesma fórmula",
             "ak-cl-formula": "as duas fórmulas inteiras na lacuna viraram uma frase com lacunas curtas (concentração plasmática, Ke)",
             "ak-ph-ionizado": "pergunta com as duas alternativas visíveis entregava a resposta; virou frase com a lacuna em 'ionized' e o porquê visível",
             "ak-varfarina-cyp2c9": "lacuna de 6 palavras reduzida à sigla VKORC1 com o nome por extenso fora; negrito tirado da lacuna",
             "ak-extracao-fluxo": "negrito reduzido a 'low' e 'high', que discriminam as duas linhas; texto igual"})
_TXT["ak-bhe-juncoes"] = "negrito tirado de dentro da lacuna (gate de forma); texto igual"
for _k, _v in _TXT.items():
    REESCRITA_MOTIVOS.setdefault(_k, {})["Text"] = _v

_FIX = json_fix = _json.loads((HERE / "revisao-fix.json").read_text())
for _c in CARDS:
    if _c["key"] in _FIX:
        _c["text"], _c["extra"] = _FIX[_c["key"]]
REESCRITA_MOTIVOS.setdefault("ak-excrecao-renal", {})["Extra"] = "retirado pelo build o crédito Wikimedia embaixo da figura (sem fonte embaixo, MODELOS C5); figura e texto do AnKing intactos"
finalizar(CARDS, HERE, BUSCA)

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {"ak-manutencao": "ganho: c-css cobra a relação da infusão (Css = R0/Cl); este cobra a fórmula da dose de manutenção com intervalo e F, objetivo de FC quantitativa", "c-cyp2c19": "ganho: aqui o CYP2C19 é lembrado pelo polimorfismo da mefenitoína (Q27); no c-clopidogrel, pela ativação do pró-fármaco (Q7, Q23)"}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "u19fc02-l113.png": "lâmina 113 (Vander fig. 1-7) sem título nem fonte: néfron com filtração (1), secreção (2) e reabsorção (3)",
 "u19fc02-l121.png": "lâmina 121 (Rowland & Tozer) sem título: na insuficiência renal, manter o nível reduzindo a dose (τ 8 h) ou alongando o intervalo (τ 32 h)",
 "u19fc02-l180.png": "lâmina 180 (Rowland & Tozer fig. 14.14) sem título: meia-vida do diazepam por idade, maior no prematuro e no idoso",
 "u19fc02-l111.png": "lâmina 111 (Vander, fig. 3-1) sem a fonte: plasma na artéria e na veia renal e o que vai à urina; mostra o clearance renal",
 "u19fc02-l129.png": "lâmina 129 (Rowland & Tozer fig. 4.4) sem título nem fonte: permeabilidade na barreira × coeficiente de partição",
 "u19fc02-l174.png": "lâmina 174: curvas de R- e S-mefenitoína no metabolizador normal (A) e no pobre de CYP2C19 (B)",
 "u19fc02-l178.png": "lâmina 178 (Rowland & Tozer fig. 15.2) sem título: AUC do amprenavir sobe com o Child-Pugh",
 "u19fc02-l3.png": "lâmina 3: curva linear da concentração após bôlus de 200 mg, queda exponencial",
 "u19fc02-l38.png": "lâmina 38 (Rowland & Tozer fig. 4.17) sem título nem fonte: Vd de 1 a 100 000 L entre fármacos",
 "u19fc02-l138.png": "lâmina 138: teofilina em 24/24 h, 8/8 h e infusão, com o mesmo total diário",
 "u19fc02-l12.png": "lâmina 12: semilog do bôlus com a reta e o -k marcado; no verso, mostra intercepto e inclinação",
 "u19fc02-l18.png": "lâmina 18 (Principles of Pharmacology fig. 3-6) sem a fonte: queda inicial = distribuição, reta = eliminação",
 "u19fc02-l19.png": "lâmina 19: modelo de quatro compartimentos com picos de sangue, VRG, músculo e gordura, no verso do card da ordem",
 "u19fc02-l34.png": "lâmina 34 sem a legenda: perfis de ação das insulinas, rápidas a ultralongas",
 "u19fc02-l99.png": "lâmina 99: quantidade no corpo com infusão sozinha ou com bôlus de 100, 200 e 400 mg",
 "u19fc02-l120.png": "lâmina 120 sem a legenda: meia-vida × função renal para fármaco só renal (A) e não renal (B)",
 "u19fc02-l153.png": "lâmina 153 sem o título: pizza das isoformas do CYP450 com CYP3A4/5 36%",
}
REVISAO = {}
ESCOPO = {"objetivo": _L["o_que_a_aula_ensina"], "centrais": [(c["alvo"], c["key"]) for c in CARDS if str(c.get("motivo", "")).startswith("V-")], "exemplos": [], "outras_aulas": [("vias, absorção e biodisponibilidade oral", "03 Farmacocinética II")]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
