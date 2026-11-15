# Especificação — 20 Enzimas I (UC01 P2, Bioquímica; 61 lâminas pessoais + 10 da turma). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 20  # reforma 12/11: 5 passos, 12 gates (nebli/gates_v20.py)
REESCRITA_MOTIVOS = {"reusavel": {"Text": "formatação (negrito/itálico/sublinhado/sobrescrito) retirada de dentro da lacuna; conteúdo igual"}, "oxidorredutase": {"Text": "formatação (negrito/itálico/sublinhado/sobrescrito) retirada de dentro da lacuna; conteúdo igual"}, "transferase": {"Text": "lacuna longa (frase inteira) virou texto visível, fica só a lacuna curta do nome; formatação fora da lacuna"}, "liase": {"Text": "lacuna longa (frase inteira) virou texto visível, fica só a lacuna curta do nome; formatação fora da lacuna"}, "isomerase": {"Text": "lacuna de 4 palavras encurtada (tirado o artigo) e itálico retirado; conteúdo igual"}, "ligase": {"Text": "lacuna longa (frase inteira) virou texto visível, fica só a lacuna curta do nome; formatação fora da lacuna"}, "sitio-ativo": {"Text": "formatação (negrito/itálico/sublinhado/sobrescrito) retirada de dentro da lacuna; conteúdo igual"}, "niacina-nad": {"Text": "formatação (negrito/itálico/sublinhado/sobrescrito) retirada de dentro da lacuna; conteúdo igual"}, "riboflavina": {"Text": "formatação (negrito/itálico/sublinhado/sobrescrito) retirada de dentro da lacuna; conteúdo igual"}, "pantotenato": {"Text": "formatação (negrito/itálico/sublinhado/sobrescrito) retirada de dentro da lacuna; conteúdo igual"}, "folato": {"Text": "formatação (negrito/itálico/sublinhado/sobrescrito) retirada de dentro da lacuna; conteúdo igual"}, "biotina": {"Text": "formatação (negrito/itálico/sublinhado/sobrescrito) retirada de dentro da lacuna; conteúdo igual"}, "km-def": {"Text": "lacuna V<sub>max</sub> / 2 com 4 sinais e HTML virou Vmax/2; conteúdo igual"}, "km-afinidade": {"Text": "formatação (negrito/itálico/sublinhado/sobrescrito) retirada de dentro da lacuna; conteúdo igual"}, "gk-vmax": {"Text": "formatação (negrito/itálico/sublinhado/sobrescrito) retirada de dentro da lacuna; conteúdo igual"}, "lb-x": {"Text": "a resposta era a letra solta X/Y; a lacuna passou para o valor do intercepto (mesmo fato)"}, "lb-y": {"Text": "a resposta era a letra solta X/Y; a lacuna passou para o valor do intercepto (mesmo fato)"}, "b12": {"Text": "formatação (negrito/itálico/sublinhado) retirada de dentro da lacuna; conteúdo igual", "Extra": "crédito ou link externo retirado pela limpeza do build (MEMORY §5); conteúdo igual"}, "zinco": {"Text": "formatação (negrito/itálico/sublinhado) retirada de dentro da lacuna; conteúdo igual"}, "dg-positivo": {"Text": "formatação (negrito/itálico/sublinhado) retirada de dentro da lacuna; conteúdo igual"}, "primeira-ordem": {"Text": "formatação (negrito/itálico/sublinhado) retirada de dentro da lacuna; conteúdo igual"}, "ordem-zero": {"Text": "formatação (negrito/itálico/sublinhado) retirada de dentro da lacuna; conteúdo igual"}, "vmax-def": {"Text": "lacuna longa (frase inteira) virou texto visível; formatação fora da lacuna; conteúdo igual"}}  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
SECOES_MOTIVO = ""  # v20: opcional; a seção do recurso só serve para achar candidatos
SECOES_DA_AULA = []  # v20: opcional (o AnKing entra porque serve a um item da lista, não por estar na seção)
AUTORAL_EXCECAO = ""  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "uc01-bq20-20261113a"
SHORT = "bq20"
LESSON = "2026-uc01-bioquimica-20-enzimas-i"
DECK = "NEBLI::UC01::P2::Bioquímica::20 Enzimas I"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 13/11/2026"
MEDIA = {f: f"img/{f}" for f in ("bq20-michaelis.png", "bq20-lineweaver.png", "bq20-energia-catalise.png", "bq20-energia-ativacao.png", "bq20-ajuste-induzido.png", "bq20-ph-quimotripsina.png", "bq20-nad.png", "bq20-stickase.png", "bq20-ph-quimotripsina2.png", "bq20-stickase2.png", "bq20-stickase3.png", "bq20-nad2.png")}
IMG = lambda f: f'<img src="{f}" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (13/11/2026): seções de recurso do AnKing (busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt); "
         "significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = [(1476583475548, "pelagra: clínica (F-20261113-CLAUDE-09: nada de clínica na Bioquímica por enquanto)"), (1476583339113, "beribéri: clínica (F-09)"), (1744822068270, "catalisador baixa Ea: repete 1472426485090"), (1554206974108, "resposta é o sinal < solto"), (1476583592918, "lacuna de 4 palavras; PLP já coberto por 1476583589562"), ]  # (nid, motivo) de candidatos lidos e recusados
FORA_DO_RECORTE = []
ESCOPO = {"objetivo": "enzima: o que é, especificidade, cofatores, como baixa a energia de ativação (mecanismos) e cinética de Michaelis-Menten", "centrais": [["energia de ativação", "espontanea-lenta", "baixa-ea", "ea-def", "dg-velocidade", "nao-altera-equilibrio", "constante-velocidade", "stickase"], ["especificidade e mecanismo", "nao-covalente", "mecanismos", "ph-sino", "ph-x"], ["Michaelis-Menten", "saturacao", "estado-estacionario", "vmax-k2", "km-def", "km-afinidade", "calculo-mm", "ordem-mm", "mesmo-km", "galactose", "adh-meos", "kcat", "denominador", "hk-gk"], ["Lineweaver-Burk", "lb-x", "lb-y", "lb-calculo"]], "exemplos": ["rnase", "anidrase", "triade", "ajuste-induzido"], "outras_aulas": ["inibição e regulação (21 Enzimas II)", "laboratório de cinética da LDH (22)", "hexoquinase × glicoquinase na glicólise", "coenzimas na cadeia respiratória (18)"]}
A_ = "A-bq20"
LAC_ = ("busquei em AnKing e AnKing-MCAT (palavra: enzyme, Michaelis, Vmax, activation energy, transition state, cofactor, coenzyme, holoenzyme, prosthetic group, Lineweaver, kcat, ribozyme, induced fit, lock and key, active site, stereospecific, enzyme classes, carbonic anhydrase, chymotrypsin, catalytic triad, isozyme, niacin, NAD+, zinc, optimal pH, glucokinase, alcohol dehydrogenase, catalytic efficiency, saturation, reaction order), "
        "li inteiras as seções FirstAid Enzyme kinetics, B&B Enzymes, Bootcamp Michaelis-Menten, OME, Physeo, MCAT Kaplan Ch-02 Enzymes, UWorld Enzyme Activity, Khan e MileDown Enzymes (busca/secoes-tema.txt), "
        "mais 19 consultas por significado em todos os acervos com notas NEBLI vivas (busca/semantica.jsonl); nenhum card cobra esta relação do item")
EXCLUIDOS = [(1472426576894, "inibição competitiva: aula 21 Enzimas II"), (1472426585896, "inibição: aula 21"), (1472426600174, "inibição: aula 21"),
             (1472426609949, "inibição: aula 21"), (1472426633744, "cinética alostérica sigmoide: aula 21 (regulação)"), (1554090838792, "inibição: aula 21"),
             (1554091909204, "inibição: aula 21"),
             (1554088813742, "Km: AnKing 1472426494725 já cobre (mesma resposta)"), (1554089291465, "equação inteira na lacuna (MODELOS-AUTORAL: relação na frente, nunca a equação inteira)"), (1554090318485, "ajuste induzido: autoral com a figura da hexoquinase da lâmina 25 (mesma resposta)"),
             (1554077571849, "grupo prostético de proteína conjugada em geral; autoral holo-apo traz a definição da lâmina 15"), (1747086441094, "estado de transição: autoral ea-def tem a mesma resposta com a definição da lâmina 22"),
             (1468090084627, "peptidil transferase: aula de tradução (Biologia Molecular 23)"),
             (1475636756999, "acetazolamida: clínica, fora da UC01"), (1476583763287, "anemia perniciosa por fator intrínseco: clínica além do que a lâmina 18 dá"),
             (1474164683962, "hexoquinase Vmax baixa: par do 1474164693118, redundante")]
FORA_DO_RECORTE = []

CARDS = [
 # B1 — o que são enzimas, nomenclatura, especificidade e cofatores (lâminas 2-20)
 au('ribozimas', 'Almost all <b>enzymes</b> are proteins, except catalytic RNA molecules called {{c1::ribozymes}}', 'A-aula', A_, 'enzimas são proteínas, exceto ribozimas', 4, "lâmina 4; resumo de veterano P2",
    extra="The ribosome's peptidyl transferase is a ribozyme.", itens=['L2', 'L4', 'F45-1'], lacuna=LAC_),
 au('aceleracao', 'Compared with the uncatalyzed reaction, <b>enzymes</b> raise reaction rates by a factor of about {{c1::10^6 to 10^12}}', 'A-aula', A_, 'aceleração de 10^6 a 10^12', 4, "lâmina 4",
    extra='That is far more than ordinary chemical catalysts achieve, and under mild conditions.', itens=['L4'], lacuna=LAC_),
 au('vs-catalisador', ORG('<b>Enzymes versus ordinary catalysts</b>:<br><br>- working conditions: {{c1::mild}} temperature, pressure and near-neutral pH<br>- choice of substrate: {{c1::higher specificity}}<br>- activity: can be {{c1::regulated}}'), 'A-aula', A_, 'enzima × catalisador comum', 5, "lâminas 4-5",
    extra='Like any catalyst, an enzyme leaves the reaction unchanged and is reused.', itens=['L4', 'L5'], organizador=True, lacuna=LAC_),
 ak('reusavel', 1554078471509, 'A-aula', A_, 'enzima não é consumida', 4, "resumo de veterano: catalisador não é consumido", origin="MCAT", itens=['F45-1', 'L4'], text='{{c1::Enzymes}} are reusable <b>catalysts</b> that are {{c2::unchanged}} by the reactions they catalyze.'),
 au('plasma', 'An <b>enzyme</b> in a mixture such as plasma is quantified by its {{c1::activity}}, measured with substrate in excess, instead of being purified', 'A-aula', A_, 'dosagem de enzima no plasma pela atividade', 3, "lâmina 3; lâmina 6 da turma; resumo de veterano P2",
    extra='The result is given in units (µmol of product per minute).<br>Transaminases (AST and ALT), amylase and lipase are measured this way.', itens=['L3', 'T6', 'F44-4'], lacuna=LAC_),
 au('nomenclatura', 'Common <b>enzyme names</b> add the suffix {{c1::-ase}} to the substrate or to the reaction catalyzed', 'R-detalhe', A_, 'sufixo -ase', 6, "lâmina 6",
    extra='Urease hydrolyzes urea.<br>Alcohol dehydrogenase oxidizes alcohols to aldehydes.', itens=['L6'], lacuna=LAC_),
 ak('oxidorredutase', 1554078727986, 'A-aula', A_, 'oxidorredutase', 7, "lâmina 7: classes IUBMB", origin="MCAT", itens=['L7'], text='A/an {{c1::oxidoreductase::type of enzyme}} catalyzes {{c2::REDOX}} reactions that involve the {{c3::transfer of electrons}}.'),
 ak('transferase', 1554078742019, 'A-aula', A_, 'transferase', 7, "lâmina 7", origin="MCAT", itens=['L7'], text='A/an {{c1::transferase::type of enzyme}} moves a functional group from one molecule to another.', uncloze=[2]),
 ak('hidrolase', 1554078805212, 'A-aula', A_, 'hidrolase', 7, "lâmina 7", origin="MCAT", itens=['L7']),
 ak('liase', 1554078839091, 'A-aula', A_, 'liase', 7, "lâmina 7", origin="MCAT", itens=['L7'], text='A/an {{c1::lyase::type of enzyme}} catalyzes {{c2::cleavage}} without the addition of H<sub>2</sub>O or the transfer of electrons.', uncloze=[3]),
 ak('isomerase', 1554078881201, 'A-aula', A_, 'isomerase', 7, "lâmina 7", origin="MCAT", itens=['L7'], text='A/an {{c1::isomerase::type of enzyme}} catalyzes {{c2::interconversion of isomers}}.'),
 ak('ligase', 1554078956960, 'A-aula', A_, 'ligase', 7, "lâmina 7", origin="MCAT", itens=['L7'], text='A/an {{c1::ligase::type of enzyme}} joins two large biomolecules, often of the same type, via bond formation and <b>NTP hydrolysis</b> (usually ATP).', uncloze=[2]),
 au('ec-numero', 'An <b>EC number</b> such as 3.4.17.1 gives class, subclass, sub-subclass and serial number, so its first digit, 3, places carboxypeptidase A among the {{c1::hydrolases}}', 'R-detalhe', A_, 'número EC', 8, "lâmina 8; Lehninger 6.1",
    extra='Its systematic name is peptidyl-L-amino-acid hydrolase.<br>Hexokinase is EC 2.7.1.1, a transferase.', itens=['L8', 'F69-1'], lacuna=LAC_),
 ak('sitio-ativo', 1554089999324, 'A-aula', A_, 'sítio ativo', 9, "lâmina 9", origin="MCAT", itens=['L9'], text='The {{c1::active site::part of enzyme}} is the site of {{c2::catalysis}}.'),
 au('nao-covalente', '<b>Enzyme-substrate binding</b> relies on many weak {{c1::noncovalent}} interactions inside a cleft complementary to the substrate', 'V-pilar', A_, 'ligação E-S por forças não covalentes', 9, "lâminas 9-11; lâmina 3 da turma",
    extra='Hydrophobic contacts and hydrogen bonds are typical examples.<br>The site is built by residues brought together by the tertiary fold.', itens=['L9', 'L10', 'L11', 'T3'], lacuna=LAC_),
 au('lock-key', 'The {{c1::lock-and-key}} model treats the active site as a rigid shape that matches the substrate, unlike induced fit, in which the <b>enzyme</b> changes shape as the substrate binds', 'A-aula', A_, 'chave-fechadura × ajuste induzido', 11, "lâminas 10-11; lâmina 3 da turma",
    extra='Hydrophobic groups and hydrogen bonds hold the substrate in the rigid site.<br>Real enzymes are not rigid.', itens=['L11', 'L10', 'T3'], lacuna=LAC_),
 au('ajuste-induzido', 'When glucose binds, <b>hexokinase</b> changes shape and closes around it, so the enzyme adapts to the substrate: the {{c1::induced fit}} model', 'A-aula', A_, 'ajuste induzido (hexoquinase)', 25, "lâminas 10 e 25; lâmina 3 da turma",
    extra='Enzymes are not rigid, as the lock-and-key model suggests.' + '<br><br>' + IMG('bq20-ajuste-induzido.png'), itens=['L25', 'L10', 'T3'], lacuna=LAC_),
 au('estereo', 'Built only from L-amino acids, <b>enzymes</b> have asymmetric sites and bind just one {{c1::stereoisomer}} of a chiral substrate', 'A-aula', A_, 'estereoespecificidade', 12, "lâmina 12",
    extra='The enzyme\'s own chirality is what makes the site asymmetric.', itens=['L12'], lacuna=LAC_),
 au('quimotripsina-ester', 'Some enzymes are promiscuous: besides peptide bonds, <b>chymotrypsin</b> also hydrolyzes {{c1::ester}} bonds', 'R-detalhe', A_, 'quimotripsina promíscua', 13, "lâmina 13",
    extra='Both are carbonyl bonds attacked the same way in the active site.', itens=['L13'], lacuna=LAC_),
 au('cofator-coenzima', 'An enzyme <b>cofactor</b> may be an inorganic ion such as Zn2+ or Mg2+ or an organic molecule, and the organic ones are called {{c1::coenzymes}}', 'A-aula', A_, 'cofator × coenzima', 14, "lâmina 14; lâmina 2 da turma",
    extra='Some enzymes work with the protein part alone.<br>Most coenzymes derive from vitamins.', itens=['L14', 'T2'], lacuna=LAC_),
 au('holo-apo', ORG('<b>Parts of an enzyme</b> that needs a cofactor:<br><br>- protein part alone, inactive: {{c1::apoenzyme}}<br>- protein plus cofactor, active: {{c1::holoenzyme}}<br>- cofactor bound tightly or covalently: {{c1::prosthetic group}}'), 'A-aula', A_, 'holoenzima, apoenzima, grupo prostético', 15, "lâmina 15; Liao",
    extra='Cofactors do chemistry that amino-acid side chains cannot, such as group transfer and redox.', itens=['L15', 'T2'], organizador=True, lacuna=LAC_),
 au('metais', ORG('<b>Metal cofactors</b> and their enzymes:<br><br>- carbonic anhydrase, alcohol dehydrogenase: {{c1::Zn2+}}<br>- hexokinase, pyruvate kinase: {{c1::Mg2+}}<br>- urease: {{c1::Ni2+}}<br>- catalase, peroxidase: {{c1::Fe}}'), 'R-detalhe', A_, 'metais cofatores', 16, "lâmina 16",
    extra='Cytochrome oxidase uses both Fe and Cu.<br>Pyruvate kinase also needs K+.', itens=['L16'], organizador=True, lacuna=LAC_),
 au('metais-raros', ORG('<b>Less common metal cofactors</b>:<br><br>- arginase, ribonucleotide reductase: {{c1::Mn2+}}<br>- dinitrogenase: {{c1::Mo}}<br>- glutathione peroxidase: {{c1::Se}}<br>- pyruvate kinase, besides Mg2+: {{c1::K+}}'), 'R-detalhe', A_, 'metais menos comuns', 16, "lâmina 16",
    extra='These are less common than Zn2+ and Mg2+, and each is tied to specific enzymes.', itens=['L16'], organizador=True, lacuna=LAC_),
 au('coenzimas-grupos1', ORG('<b>Coenzymes</b> as transient carriers:<br><br>- NAD+: {{c1::hydride}}<br>- FAD: {{c1::electrons}}<br>- coenzyme A: {{c1::acyl groups}}<br>- thiamine pyrophosphate: {{c1::aldehydes}}'), 'A-aula', A_, 'grupo que cada coenzima carrega I', 17, "lâmina 17; Liao",
    extra='Lipoate carries electrons and acyl groups.<br>Each carrier comes from a vitamin and is regenerated after the reaction.', itens=['L17', 'F63-1'], organizador=True, lacuna=LAC_),
 au('coenzimas-grupos2', ORG('<b>Coenzymes</b> as transient carriers:<br><br>- pyridoxal phosphate: {{c1::amino groups}}<br>- biotin: {{c1::CO2}}<br>- tetrahydrofolate: {{c1::one-carbon groups}}<br>- cobalamin: {{c1::alkyl groups}}'), 'A-aula', A_, 'grupo que cada coenzima carrega II', 17, "lâmina 17; Liao",
    extra='The vitamins behind them are B6, biotin, folate and B12.', itens=['L17', 'F63-1'], organizador=True, lacuna=LAC_),
 ak('niacina-nad', 1476583449997, 'A-aula', A_, 'niacina forma NAD+', 17, "lâminas 17-18: coenzimas derivadas de vitaminas", itens=['L17', 'L18'], text='<b>Vitamin B<sub>3</sub></b> (niacin) is a constituent of {{c2::NAD+}} and {{c2::NADP+}}'),
 ak('riboflavina', 1476583358077, 'A-aula', A_, 'riboflavina forma FAD', 17, "lâminas 17-18", itens=['L17'], text='<b>Vitamin B<sub>2</sub></b> (riboflavin) is a <i>precursor</i> to {{c1::FAD}} and {{c1::FMN}}'),
 ak('tpp', 1476583280119, 'A-aula', A_, 'TPP da tiamina', 17, "lâminas 17-18", itens=['L17']),
 ak('b12', 1476583744866, 'A-aula', A_, 'cobalamina como coenzima', 17, "lâminas 17-18: coenzimas de cobalamina", itens=['L17'], text='<b>Vitamin B<sub>12</sub></b> (cobalamin) is a <u>cofactor</u> for {{c1::methionine synthase}} and {{c2::methylmalonyl-CoA mutase}}'),
 ak('zinco', 1476584073597, 'A-aula', A_, 'zinco em mais de 100 enzimas', 16, "lâmina 16: metais cofatores", itens=['L16'], text='{{c1::Zinc}} is a <u>mineral</u> that is essential for the activity of 100+ enzymes'),
 ak('pantotenato', 1476583580011, 'A-aula', A_, 'CoA do pantotenato', 17, "lâminas 17-18", itens=['L17'], text='<b>Vitamin</b> {{c2::B5 (pantothenic acid)}} is an essential component of {{c1::coenzyme A}} and <b>fatty acid synthase</b>'),
 ak('plp', 1476583589562, 'A-aula', A_, 'PLP da B6', 17, "lâminas 17-18", itens=['L17']),
 ak('folato', 1476583678630, 'A-aula', A_, 'THF do folato', 17, "lâminas 17-18", itens=['L17'], text='<b>Vitamin B<sub>9</sub></b> (folate) is converted to {{c1::tetrahydrofolate (THF)}}, a coenzyme for {{c2::1-carbon::#}} transfer/methylation reactions'),
 ak('biotina', 1476583635491, 'A-aula', A_, 'biotina carboxila', 17, "lâminas 17-18; Liao", itens=['L17', 'F63-1'], text='<b>Vitamin B<sub>7</sub></b> (biotin) is a cofactor for {{c1::carboxylation}} reactions'),
 au('coenzima-regenera', '<b>Coenzymes</b> such as NAD+ leave the reaction chemically changed, as NADH, and must be {{c1::regenerated}} by another reaction before reuse', 'A-aula', A_, 'coenzima é regenerada', 19, "lâminas 19-20",
    extra='Alcohol dehydrogenase passes a hydride from ethanol to the nicotinamide ring of NAD+.<br>NADP+ differs only by one extra phosphate.<br><br>' + IMG('bq20-nad2.png'), itens=['L19', 'L20'], lacuna=LAC_),
 # B2 — como as enzimas funcionam (lâminas 21-31 e turma)
 au('esquema-ep', 'In the catalytic scheme enzyme (E) + substrate (S) ⇌ ES ⇌ {{c1::EP}} ⇌ E + product (P), the <b>substrate</b> becomes product while still bound to the enzyme', 'A-aula', A_, 'E + S ⇌ ES ⇌ EP ⇌ E + P', 21, "lâmina 21",
    extra='ES is the enzyme-substrate complex and EP the enzyme-product complex.<br>The enzyme leaves unchanged.', itens=['L21'], lacuna=LAC_),
 au('espontanea-lenta', '<b>Glucose oxidation</b> is spontaneous (ΔG < 0) yet barely happens without enzymes, because ΔG tells the direction while the {{c1::activation energy}} sets the rate', 'V-pilar', A_, 'espontaneidade × velocidade', 22, "lâmina 1 da turma; lâmina 22",
    extra='Diamond turning into graphite is another spontaneous but extremely slow reaction.<br>The enzyme opens an alternative path with a lower barrier.', itens=['T1', 'L22'], lacuna=LAC_),
 ak('exergonica', 1554078518047, 'A-aula', A_, 'exergônica libera energia', 22, "lâmina 1 da turma: reações espontâneas liberam energia", origin="MCAT", itens=['T1']),
 ak('endergonica', 1554078642642, 'A-aula', A_, 'endergônica requer energia', 22, "lâmina 1 da turma", origin="MCAT", itens=['T1']),
 ak('dg-positivo', 1472426481431, 'A-aula', A_, 'ΔG > 0 precisa de energia', 22, "lâmina 1 da turma: espontaneidade", itens=['T1'], text='If <b>ΔG</b> for a reaction is {{c1::greater}} than zero, <b>energy must be added</b> for the reaction to occur'),
 ak('baixa-ea', 1472426485090, 'V-pilar', A_, 'enzima baixa a energia de ativação', 22, "lâmina 22; lâmina 1 da turma", itens=['L22', 'T1']),
 au('ea-def', '<b>Activation energy</b> is the free-energy difference between the ground state and the {{c1::transition state}}, so the higher it is, the slower the reaction', 'V-pilar', A_, 'definição de energia de ativação', 22, "lâminas 22-24",
    extra='The transition state is the top of the curve, a fleeting arrangement, not an intermediate.<br><br>' + IMG('bq20-energia-ativacao.png'), itens=['L22', 'L24'], lacuna=LAC_),
 au('dg-velocidade', 'In a <b>free-energy diagram</b>, the height of the barrier (ΔG‡) sets the reaction {{c1::rate}}, while the gap between substrate (S) and product (P) (ΔG°′) sets the {{c2::equilibrium}}', 'V-pilar', A_, 'ΔG‡ × ΔG°′', 23, "lâmina 23; Lehninger 6.2",
    extra='An enzyme changes only ΔG‡.<br><br>' + IMG('bq20-energia-ativacao.png'), itens=['L23', 'L24', 'F69-2'], lacuna=LAC_),
 ak('nao-altera-equilibrio', 1558228237658, 'V-prova', A_, 'enzima não altera ΔG nem equilíbrio', 23, "prova: P1 2021 6d; P2 2024 q6; compilado 2023 q9", origin="MCAT", itens=['F14-1', 'F48-2', 'F6-1']),
 au('constante-velocidade', "By lowering the free energy of the transition state, an <b>enzyme</b> raises the reaction's {{c1::rate constant}}, leaving ΔG and Keq untouched", 'V-prova', A_, 'enzima muda k e o estado de transição', 23, "prova: compilado 2023 q9; P2 2024 q6; foto P2 turma 113",
    extra='Exam traps: the enzyme does not change the free energy of S or P, the position of equilibrium or the reversibility.', itens=['F6-1', 'F48-2', 'F30-1'], lacuna=LAC_),
 au('ida-volta', 'Because a catalyst lowers the barrier equally in both directions, an <b>enzyme</b> speeds the forward and reverse reactions alike, so it cannot change the {{c1::equilibrium constant}}', 'A-aula', A_, 'acelera ida e volta', 23, "Lehninger 6.2; resumo de veterano",
    extra='In a pathway, the step with the highest activation energy is the rate-limiting step.', itens=['F69-2', 'F45-1'], lacuna=LAC_),
 au('stickase', "If an enzyme bound its <b>substrate</b> more tightly than the transition state, the substrate's energy well would deepen and the activation barrier would {{c1::rise}}", 'V-pilar', A_, 'sítio complementar ao estado de transição', 26, "lâminas 26-29 (stick-ase); Lehninger 6.2",
    extra='So catalysis needs a site complementary to the transition state.<br>In the stick analogy, magnets that pull the bent stick help it break.' + '<br><br>' + IMG('bq20-stickase3.png'), itens=['L26', 'L27', 'L28', 'L29', 'F69-3'], lacuna=LAC_),
 au('energia-ligacao', 'In the <b>catalyzed reaction</b>, the lower barrier is paid for by the {{c1::binding energy}} released by weak interactions between the enzyme and the transition state', 'A-aula', A_, 'energia de ligação', 30, "lâmina 30; Lehninger 6.2",
    extra='The path passes through ES and EP, and ΔG‡cat is smaller than ΔG‡uncat.<br>The same weak interactions explain specificity.<br><br>' + IMG('bq20-energia-catalise.png'), itens=['L30', 'F69-3'], lacuna=LAC_),
 au('mecanismos', ORG('<b>Catalytic mechanisms</b> by what the enzyme supplies:<br><br>- proton donated or removed by side chains: {{c1::acid-base}} catalysis<br>- transient bond between enzyme and substrate: {{c1::covalent}} catalysis<br>- Zn2+, Fe or Mg2+ in the site: {{c1::metal ion}} catalysis<br>- charged groups that stabilize charge in the substrate: electrostatic catalysis<br>- substrates held together and aligned: proximity and orientation<br>- tightest binding at the reaction peak: {{c1::transition-state}} binding'), 'V-pilar', A_, 'mecanismos catalíticos', 31, "lâmina 31",
    extra='Most enzymes combine several mechanisms at once.<br>Chymotrypsin uses acid-base and covalent catalysis, and carbonic anhydrase uses a metal ion.', itens=['L31'], organizador=True, lacuna=LAC_),
 au('estrategias', ORG('<b>General strategies of catalysis</b>:<br><br>- substrates held close and aligned: {{c1::approximation and orientation}}<br>- polar groups moving charge within the substrate: {{c1::electronic rearrangement}}<br>- substrate pushed out of its relaxed shape: {{c1::strain}}'), 'R-org', A_, 'estratégias gerais de catálise', 31, "lâmina 2 da turma; Liao",
    extra='Most enzymes use all three at once.', itens=['T2', 'F63-1'], organizador=True, lacuna=LAC_),
 au('ph-sino', 'If <b>catalysis</b> needs a carboxyl (pKa 5) deprotonated and an amine (pKa 9) protonated, activity against <b>pH</b> is {{c1::bell-shaped}}, peaking near pH 7', 'V-prova', A_, 'atividade × pH em sino', 31, "prova: lista ENZIMAS q1; lâmina 4 da turma; P2 turma 95",
    extra='Carboxyl alone: activity rises above pH 5 and plateaus.<br>Amine alone: high at acid pH, falling above pH 9.<br>Chymotrypsin activity also follows a bell, peaking near pH 8.' + '<br><br>' + IMG('bq20-ph-quimotripsina2.png'), itens=['F4-1', 'T4', 'F47-1'], lacuna=LAC_),
 au('ph-x', "If lowering <b>pH</b> from 7 to 6 doubles the Vmax of one enzyme but not of another, the first one's active site holds a group whose {{c1::protonated}} form drives catalysis", 'V-prova', A_, 'Vmax que muda com o pH', 31, "prova: P2 turma 113 q14",
    extra='If enzyme X doubles and enzyme Y does not, Y has no catalytic group titrating between pH 6 and 7.<br>The same logic ties phosphofructokinase activity to a Glu with pKa about 4.', itens=['F36-2', 'F47-1'], lacuna=LAC_),
 au('temperatura', 'Raising the <b>temperature</b> speeds an enzymatic reaction only until the protein {{c1::denatures}}', 'A-aula', A_, 'temperatura e desnaturação', 31, "resumo de veterano P2",
    extra='Each enzyme has an optimal pH and temperature.', itens=['F45-1'], lacuna=LAC_),
 # B3 — exemplos de catálise (lâminas 32-40 e turma)
 au('rnase', 'In <b>RNase A</b>, the general base that takes the proton of the ribose 2′-OH is {{c1::His12}}, and the general acid that protonates the leaving group is {{c2::His119}}', 'A-aula', A_, 'RNase A: His12 e His119', 34, "lâminas 33-34",
    extra='His12 has pK 5.4 and His119 pK 6.4, which fits one being mostly deprotonated and the other protonated.', itens=['L33', 'L34'], lacuna=LAC_),
 au('his-versatil', '<b>Histidine</b> is a common acid-base catalyst because its imidazole pKa is near {{c1::6}}, so at physiological pH it can both donate and accept a proton', 'A-aula', A_, 'histidina catalisadora', 35, "lâmina 35; lâmina 5 da turma",
    extra='Asp, Glu, Lys, Arg, Cys, Ser and Tyr also act, each in its acid (donor) or base (acceptor) form.', itens=['L35', 'T5'], lacuna=LAC_),
 au('acido-base-formas', 'The side chains (R) of <b>Glu and Asp</b> act as a general acid in the form {{c1::R-COOH}} and as a general base in the form {{c2::R-COO−}}', 'A-aula', A_, 'formas ácida e básica das cadeias laterais', 35, "lâmina 35",
    extra='Likewise Lys and Arg (R-NH3+ acid, R-NH2 base), Cys (R-SH, R-S−), Ser and Tyr (R-OH, R-O−).<br>His works in both forms.', itens=['L35'], lacuna=LAC_),
 au('triade', 'In the <b>chymotrypsin</b> catalytic triad, His57 removes the proton of {{c1::Ser195}}, turning it into the nucleophile that attacks the peptide bond, while Asp102 orients His57', 'A-aula', A_, 'tríade catalítica da quimotripsina', 35, "lâmina 5 da turma",
    extra='The serine forms a transient covalent bond with the substrate, so this is also covalent catalysis.<br>At acidic pH His57 stays protonated and the enzyme is inactive.', itens=['T5'], lacuna=LAC_),
 au('quimo-ph', '<b>Chymotrypsin</b> activity peaks near pH {{c1::8}}, because at acidic pH His57 stays protonated and cannot take the proton of Ser195', 'A-aula', A_, 'quimotripsina inativa em pH ácido', 35, "lâminas 4-5 da turma",
    extra='At higher pH the activity falls again, giving a bell-shaped curve.' + '<br><br>' + IMG('bq20-ph-quimotripsina2.png'), itens=['T5', 'T4'], lacuna=LAC_),
 au('metal-funcoes', '<b>Metal ions</b> in active sites orient the substrate, mediate redox and shield negative charge much as a {{c1::proton}} would, but at neutral pH', 'A-aula', A_, 'funções dos íons metálicos', 37, "lâmina 37",
    extra='A metal ion carries a charge higher than one, and is present at neutral pH, unlike free H+.', itens=['L37'], lacuna=LAC_),
 au('anidrase', 'In <b>carbonic anhydrase</b>, Zn2+ held by three {{c1::His}} polarizes a bound water until it loses H+, and the OH− left behind attacks CO2 to form HCO3−', 'A-aula', A_, 'anidrase carbônica com Zn2+', 38, "lâminas 38-39",
    extra='A new water then enters and regenerates the site.', itens=['L38', 'L39', 'L37'], lacuna=LAC_),
 au('proximidade', 'By binding two substrates side by side and aligned, an <b>enzyme</b> stops their relative {{c1::translation and rotation}}, so they react far more often than by random collision', 'A-aula', A_, 'proximidade e orientação', 40, "lâmina 40; lâmina 2 da turma",
    extra='It also puts them in contact and in the right orientation.', itens=['L40', 'T2'], lacuna=LAC_),
 # B4 — cinética (lâminas 41-61 e turma)
 au('colisoes', 'At constant temperature, the rate of an <b>elementary reaction</b> is proportional to the {{c1::frequency of collisions}} between the reactants', 'A-aula', A_, 'velocidade e colisões', 43, "lâmina 43; resumo de veterano P2",
    extra='The proportionality constant is the rate constant, k.<br>Only collisions with enough energy and the right orientation react.', itens=['L43', 'F44-1'], lacuna=LAC_),
 au('ordem-reacao', '<b>Elementary reactions</b> have an order equal to their {{c1::molecularity}}: A → product (P) is first order and 2A → P second order', 'R-detalhe', A_, 'ordem de reação', 44, "lâminas 43-44",
    extra='Molecularity is the number of molecules that collide in the single step.<br>v = k[A] for the first and v = k[A]² for the second.', itens=['L43', 'L44'], lacuna=LAC_),
 au('saturacao', '<b>Enzyme rate</b> levels off at high substrate (S) concentration, [S], because nearly every enzyme molecule is already in the {{c1::enzyme-substrate complex}}, leaving no free enzyme to bind more substrate', 'V-pilar', A_, 'saturação explica a hipérbole', 47, "lâminas 47 e 53; lâmina 6 da turma",
    extra='Then the step ES → E + P (k2) limits the rate.<br>An uncatalyzed reaction keeps rising linearly with [S].', itens=['L47', 'L51', 'T6'], lacuna=LAC_),
 ak('hiperbolica', 1554081319826, 'A-aula', A_, 'curva de Michaelis-Menten hiperbólica', 53, "lâmina 53: hipérbole retangular", origin="MCAT", itens=['L53']),
 au('v-inicial', '<b>Enzyme rates</b> are measured as the initial velocity (v0), while at most about {{c1::5}}% of substrate (S) has become product, so [S] is still practically constant and the reverse reaction negligible', 'A-aula', A_, 'velocidade inicial', 49, "lâminas 7-8 da turma; resumo de veterano P2",
    extra='This is the period in which [ES] is constant.', itens=['F44-1', 'T7'], lacuna=LAC_),
 au('estado-estacionario', 'The <b>Michaelis-Menten</b> model assumes a {{c1::steady state}}: early in the reaction the enzyme-substrate complex (ES) forms as fast as it breaks down, so [ES] stays constant', 'V-pilar', A_, 'estado estacionário', 49, "lâmina 49; lâminas 7-8 da turma; Liao",
    extra='In symbols, k1([Et] − [ES])[S] = k−1[ES] + k2[ES], where Et is the total enzyme.<br>The other condition is that the second step, ES → E + P, is the slow one.', itens=['L49', 'L21', 'L42', 'T7', 'F63-2'], lacuna=LAC_),
 au('km-ks', 'The <b>Michaelis constant</b>, Km = (k−1 + k2)/k1, approaches the dissociation constant of the enzyme-substrate complex (ES), and so measures affinity, only when k2 is much {{c1::smaller}} than k−1', 'A-aula', A_, 'Km como afinidade', 56, "lâminas 50 e 56",
    extra='k1 forms ES from E + S, k−1 returns ES to E + S, and k2 turns ES into E + P.<br>Solving the steady state gives [ES] = [Et][S]/(Km + [S]).', itens=['L50', 'L56'], lacuna=LAC_),
 au('vmax-k2', 'At saturation all the <b>enzyme</b> (total Et) is in the enzyme-substrate complex (ES), so from v0 = k2[ES] the maximal velocity is Vmax = {{c1::k2[Et]}}', 'V-pilar', A_, 'Vmax = k2[Et]', 51, "lâminas 51-52; lâmina 9 da turma",
    extra='Here k2 is the rate constant of ES → E + P.<br>So v0 = k2[Et][S]/(Km + [S]).<br>Vmax follows the enzyme concentration, so it is not an enzyme constant, but it leads to one: kcat = Vmax/[Et].', itens=['L51', 'T8'], lacuna=LAC_),
 au('denominador', 'In the <b>Michaelis-Menten equation</b>, v0 = Vmax[S]/( … ) for substrate (S), the denominator is {{c1::Km + [S]}}', 'V-pilar', A_, 'equação de Michaelis-Menten', 51, "lâminas 51-53; prova P1 2024",
    extra='At [S] = Km it gives v0 = Vmax/2.<br>Common mistake: using only Km in the denominator.', itens=['L51'], lacuna=LAC_),
 ak('vmax-def', 1554089236456, 'A-aula', A_, 'Vmax é a velocidade máxima', 51, "lâminas 51-52", origin="MCAT", itens=['L51'], text='{{c1::Vmax}} is the {{c2::maximum rate}} at which an enzyme can catalyze a reaction.', uncloze=[3]),
 ak('vmax-enzima', 1472426513341, 'A-aula', A_, 'Vmax proporcional à enzima', 51, "lâmina 51: Vmax = k2[Et]; lâmina 9 da turma", itens=['L51', 'T8']),
 ak('km-def', 1472426494725, 'V-pilar', A_, 'Km = [S] em Vmax/2', 55, "lâmina 55", itens=['L55'], text='The Michaelis-Menten <i>constant</i>, <b>K<sub>m</sub></b>, is defined as the {{c1::substrate}} concentration at which rate is equal to {{c1::Vmax/2}}'),
 ak('km-afinidade', 1472426501144, 'V-pilar', A_, 'Km inverso da afinidade', 55, "lâmina 55; resumo de veterano", itens=['L55', 'F44-2'], text='The Michaelis-Menten constant, <b>K<sub>m</sub></b>, is {{c1::inversely}} proportional to the <b>affinity of the enzyme</b> for its substrate'),
 au('km-pequeno', 'An enzyme with a small <b>Km</b> has high {{c1::affinity}} for its substrate', 'A-aula', A_, 'Km pequeno', 55, "lâmina 55",
    extra='Half of Vmax is reached with little substrate.', itens=['L55'], lacuna=LAC_),
 au('curva-mm', 'On the <b>Michaelis-Menten curve</b> of v0 against substrate (S) concentration, the rate is half of Vmax at [S] = Km and reaches {{c1::90}}% of Vmax at [S] = 9 Km, so Vmax is approached but never reached', 'A-aula', A_, 'leitura da hipérbole', 54, "lâminas 53-54",
    extra='Fraction of Vmax = [S]/(Km + [S]); at 9 Km that is 9/10.<br><br>' + IMG('bq20-michaelis.png'), itens=['L53', 'L54'], lacuna=LAC_),
 au('calculo-mm', '<b>Michaelis-Menten</b>: an enzyme with Km 2 mM and Vmax 100 µmol/min, at substrate (S) 6 mM, has v0 = {{c1::75}} µmol/min', 'V-prova', A_, 'cálculo de Michaelis-Menten', 51, "prova: P1 2024 (q-0158); caderno P2 2024 q1",
    extra='v0 = Vmax[S]/(Km + [S]) = 100 × 6/8.<br>[S] = 3 Km gives 3/4 of Vmax.<br>Trap: dividing [S] by Km alone gives an impossible 300.', itens=['Q0158', 'F48-1', 'L51'], lacuna=LAC_),
 au('ordem-mm', 'At substrate (S) concentration far below <b>Km</b>, v0 rises in proportion to [S], and far above Km it becomes nearly {{c1::independent}} of [S]', 'V-prova', A_, 'v0 abaixo e acima do Km', 55, "prova: P2 turma 113 q12; resumo de veterano P2",
    extra='Below Km the reaction is first order in S, and above it zero order, with v0 ≈ Vmax.<br>Km itself does not change with [S].', itens=['F36-1', 'F44-3', 'L47'], lacuna=LAC_),
 ak('primeira-ordem', 1472426521266, 'A-aula', A_, 'primeira ordem', 44, "lâmina 44; resumo de veterano: [S] << Km", itens=['L44', 'F44-3'], text='In {{c1::first}} <b>order kinetics</b>, the <u>rate of reaction</u> is directly proportional to the substrate (drug) concentration'),
 au('mesmo-km', 'Two <b>enzymes</b> with the same Km working at substrate (S) concentration equal to Km each run at {{c1::half}} of their own Vmax, so the one with the larger Vmax makes more product', 'V-prova', A_, 'mesmo Km, Vmax diferente', 55, "prova: compilado 2023 q10; P2 turma 113",
    extra='Enzyme X (Vmax 10) gives 5 and enzyme Y (Vmax 20) gives 10.', itens=['F6-2', 'F30-1'], lacuna=LAC_),
 au('galactose', 'An <b>enzyme</b> with Km 8 mM for galactose and 30 mM for fructose has {{c1::higher}} affinity for galactose', 'V-prova', A_, 'Km menor, mais afinidade', 55, "prova: compilado 2023 q11; P1 2021 q11",
    extra='The lower Km reflects more noncovalent interactions between the active site and that substrate.<br>Likewise hexokinase has Km 0.15 mM for glucose and 1.5 mM for fructose.', itens=['F6-3', 'F14-2', 'F44-2'], lacuna=LAC_),
 au('mais-enzima', 'Raising the amount of <b>penicillinase</b> fourfold multiplies its Vmax by 4 and leaves its Km {{c1::unchanged}}', 'A-aula', A_, 'mais enzima: Vmax sobe, Km igual', 52, "prova: Exercícios II penicilinase d; dúvida da aula",
    extra='Vmax = k2[Et], so it follows the enzyme.<br>Half of a larger Vmax still falls at the same substrate concentration, which is Km.', itens=['F65-1', 'F65-2', 'T8'], lacuna=LAC_),
 au('hk-gk', 'At low glucose, {{c1::hexokinase}} (low Km) is already near saturation, whereas {{c2::glucokinase}} (high Km, high Vmax) works mostly when <b>glucose</b> is high', 'V-prova', A_, 'hexoquinase × glicoquinase', 55, "prova: P1 2020 Exercício 1",
    extra='Same reaction, different Km: they are isoenzymes.<br>Low Km means high affinity.', itens=['F13-1'], lacuna=LAC_),
 sh(1791647346746, 'azul', A_, 'glicoquinase Km alto', 55, "cópia NEBLI viva da AnKing 1474164674426 (UC03): P1 2020 Exercício 1", itens=['F13-1']),
 sh(1791647346871, 'azul', A_, 'hexoquinase Km baixo', 55, "cópia NEBLI viva da AnKing 1474164568985 (UC03): P1 2020 Exercício 1", itens=['F13-1']),
 ak('gk-vmax', 1474164693118, 'A-aula', A_, 'glicoquinase Vmax alta', 55, "P1 2020 Exercício 1", itens=['F13-1'], text='<b>Glucokinase</b> is characterized by a(n) {{c1::high}} <b>V<sub>max</sub></b> relative to <b>hexokinase</b>'),
 au('isoenzimas', '<b>Isoenzymes</b> catalyze the same reaction but differ in sequence and in substrate affinity, measured by {{c1::Km}}, as hexokinase and glucokinase do', 'A-aula', A_, 'isoenzimas', 55, "resumo de veterano P2",
    extra='Glucokinase, with its high Km, works mostly when glucose is high, after a meal.', itens=['F45-3', 'F13-1'], lacuna=LAC_),
 au('adh-meos', 'At 6.4 mM <b>ethanol</b>, alcohol dehydrogenase (Km 0.04 mM) runs near saturation while MEOS (microsomal ethanol-oxidizing system, Km 11 mM) works below half speed, so most ethanol goes through the enzyme with the {{c1::lower}} Km', 'V-prova', A_, 'ADH × MEOS pelo Km', 55, "prova: P1 2020 Exercício 2",
    extra='MEOS gains weight only when ethanol is much higher.', itens=['F13-2'], lacuna=LAC_),
 ak('adh-ordem-zero', 1474254039590, 'A-aula', A_, 'ADH em ordem zero', 55, "P1 2020 Exercício 2: ADH saturada", itens=['F13-2']),
 au('kcat', 'The <b>turnover number</b>, kcat = Vmax/[Et], counts the substrate molecules each active site converts per unit time, and in a simple Michaelis-Menten enzyme it equals {{c1::k2}}', 'V-pilar', A_, 'kcat', 57, "lâmina 57; lâmina 9 da turma; Liao",
    extra='kcat describes how fast the enzyme works once it is saturated.', itens=['L57', 'T8', 'F63-2'], lacuna=LAC_),
 au('eficiencia', "The ratio <b>kcat/Km</b> measures an enzyme's catalytic {{c1::efficiency}}, high when it turns over fast and binds substrate well", 'A-aula', A_, 'kcat/Km', 57, "resumo de veterano P2; Lehninger 6.3",
    extra='Its ceiling, about 10^8 to 10^9 M−1·s−1, is set by diffusion.<br>Enzymes near it are called catalytically perfect.', itens=['F45-2', 'F69-4'], lacuna=LAC_),
 au('lb-figura', 'The hyperbola of v0 against substrate (S) concentration never shows Vmax clearly, so plotting 1/v0 against <b>1/[S]</b> gives a straight line, the {{c1::Lineweaver-Burk}} plot', 'A-aula', A_, 'gráfico duplo-recíproco', 58, "lâminas 58-59",
    extra='Also called the double-reciprocal plot.<br>1/v0 = (Km/Vmax)(1/[S]) + 1/Vmax, so Km and Vmax are read more precisely.<br><br>' + IMG('bq20-lineweaver.png'), itens=['L58', 'L59'], lacuna=LAC_),
 au('lb-inclinacao', 'On a <b>Lineweaver-Burk</b> plot of 1/v0 against the inverse of substrate (S) concentration, 1/[S], the slope equals {{c1::Km/Vmax}}', 'A-aula', A_, 'inclinação Km/Vmax', 59, "lâmina 59",
    extra='The y-intercept is 1/Vmax and the x-intercept is −1/Km.<br><br>' + IMG('bq20-lineweaver.png'), itens=['L59', 'L58'], lacuna=LAC_),
 ak('lb-x', 1472426541101, 'V-pilar', A_, 'intercepto x = −1/Km', 59, "lâmina 59", itens=['L59'], text='The <b>x-intercept</b> of a <u>Lineweaver-Burk plot</u> represents {{c1::−1/Km}}'),
 ak('lb-y', 1472426549510, 'V-pilar', A_, 'intercepto y = 1/Vmax', 59, "lâmina 59; compilado 2023 q15", itens=['L59', 'F6-4'], text='The <b>y-intercept</b> of a <u>Lineweaver-Burk plot</u> represents {{c1::1/Vmax}}'),
 ak('lb-y-sobe', 1472426560728, 'A-aula', A_, 'intercepto y maior, Vmax menor', 59, "compilado 2023 q15; P1 2021 q15", itens=['F6-4', 'F14-2']),
 au('lb-calculo', 'In the <b>penicillinase</b> double-reciprocal plot the line crosses the y axis at 1.46 × 10^9 L·min/mol, so Vmax = 1/(1.46 × 10^9) ≈ {{c1::6.9 × 10^−10}} mol/L/min', 'V-prova', A_, 'Vmax pelo intercepto', 59, "prova: Exercícios II q3 (penicilinase); compilado 2023 q15",
    extra='Km then comes from the x intercept, −1/Km, about 5 × 10^−6 M.' + '<br><br>' + IMG('bq20-lineweaver.png'), itens=['F65-1', 'F6-4', 'F14-2'], lacuna=LAC_),
 au('graficos', ORG('<b>Michaelian enzyme</b> plots:<br><br>- v0 against [ES]: {{c1::straight line}} through the origin<br>- [ES] against substrate (S): {{c1::hyperbola}}<br>- [ES] against enzyme (E), substrate in excess: {{c1::straight line}}<br>- free [E] against [S]: {{c1::falls}}'), 'A-aula', A_, 'gráficos da enzima michaeliana', 53, "lista ENZIMAS q2",
    extra='v0 = k2[ES], so the first plot is linear.<br>Free enzyme falls as more of it becomes ES.<br>[ES] against [S] has the same hyperbola as v0, since v0 = k2[ES].<br><br>' + IMG('bq20-michaelis.png'), itens=['F4-2'], organizador=True, lacuna=LAC_),
 au('km-tabela', '<b>Km values</b> span several {{c1::orders of magnitude}} among enzymes, and one enzyme can show a different Km for each substrate', 'R-detalhe', A_, 'Km variam entre enzimas', 60, "lâmina 60",
    extra='Hexokinase binds glucose (0.15 mM) more tightly than fructose (1.5 mM).<br>Catalase has a high Km for H2O2.', itens=['L60', 'F44-2'], lacuna=LAC_),
 au('unidade', 'One international <b>unit</b> of enzyme is the amount that forms 1 {{c1::µmol}} of product per minute under defined conditions', 'A-aula', A_, 'unidade internacional', 61, "lâmina 61; resumo de veterano P2",
    extra='Defined conditions means fixed pH, temperature and substrate in excess.', itens=['L61', 'F44-4'], lacuna=LAC_), au('atividade-especifica', '<b>Specific activity</b> is the number of enzyme units per {{c1::mg of protein}}, so it rises as the enzyme is purified', 'A-aula', A_, 'atividade específica', 61, "lâmina 61",
    extra='One unit forms 1 µmol of product per minute under defined conditions.', itens=['L61'], lacuna=LAC_),
]

# Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01; revisao-bioquimica-uc01-2026-11-14/aplicado-bq20.json): chaves bqr-
BQR_RETIRAR = {"mais-enzima", "lb-inclinacao", "lb-x", "km-pequeno", "constante-velocidade", "ida-volta"}  # motivos em retirado-motivos.json
_it = {c["key"]: c.get("itens", []) for c in CARDS}
CARDS[:] = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
RPE_ = "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): " + LAC_
ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
CARDS += [
 au('bqr-enzima-muda', ORGD('What an <b>enzyme</b> does to the reaction it catalyzes:<br><br>- <u>changes</u>: transition-state energy, activation energy and the {{c1::rate constant}}<br>- <u>does not change</u>: ΔG, reversibility and the {{c1::equilibrium constant}}'), 'V-pilar', A_, 'o que a enzima muda e o que não muda', 23, "prova: P2 2024 q6; compilado 2023 q9; P1 2021 6d; P2 turma 113",
    extra='The barrier drops equally in both directions, so forward and reverse rates rise together and equilibrium is reached sooner, not moved.<br>The free energies of S and P stay the same.<br>In a pathway, the step with the highest activation energy is rate-limiting.<br><br>' + IMG('bq20-energia-catalise.png'),
    itens=list(dict.fromkeys(_it["constante-velocidade"] + _it["ida-volta"] + ['L23'])), lacuna=RPE_, organizador=True),
 au('bqr-parametros-mm', ORGD('<b>Michaelis-Menten parameters</b>:<br><br>- substrate concentration giving half the maximal rate, low if affinity is high: {{c1::Km}}<br>- maximal rate, reached when all enzyme is bound to substrate: {{c1::Vmax}}<br>- molecules converted per active site per second: {{c1::kcat}}<br>- turnover and affinity together, the catalytic efficiency: {{c1::kcat/Km}}'), 'A-aula', A_, 'Km, Vmax, kcat e kcat/Km lado a lado', 57, "lâminas 55-57; resumo de veterano P2 (Aula 8, §11)",
    extra='kcat = Vmax/[Et], so it is a constant of the enzyme, while Vmax rises with the amount of enzyme.<br>A high kcat/Km means fast turnover (high kcat) and tight binding (low Km).',
    itens=['L55', 'L57', 'F45-2'], lacuna=RPE_, organizador=True, duplicacao_ok='ganho: as quatro grandezas lado a lado (resumo de veterano), que km-def, vmax-k2, kcat e eficiencia ensinam soltas'),
 au('bqr-classes-ec', ORGD('<b>Enzyme classes</b> by the first digit of the Enzyme Commission (EC) number:<br><br>1 · electron transfer: {{c1::oxidoreductases}}<br>2 · group transfer: {{c1::transferases}}<br>3 · bond cleavage by water: {{c1::hydrolases}}<br>4 · cleavage without water or redox, leaving a double bond: {{c1::lyases}}<br>5 · rearrangement within one molecule: {{c1::isomerases}}<br>6 · joining two molecules, paid by ATP: {{c1::ligases}}'), 'A-aula', A_, 'as seis classes pela ordem do número EC', 7, "lâminas 7-8",
    extra='Carboxypeptidase A is EC 3.4.17.1, a hydrolase, and hexokinase is EC 2.7.1.1, a transferase.',
    itens=['L7', 'L8'], lacuna=RPE_, organizador=True, duplicacao_ok='ganho: a ordem 1–6 do número EC, que os seis cards MCAT de cada classe não dão'),
 ak('bqr-mais-enzima', 1472426537468, 'A-aula', A_, 'mais enzima: Vmax sobe, Km igual', 52, "prova: Exercícios II penicilinase d; dúvida da aula", itens=_it["mais-enzima"],
    extra_add="So fourfold more penicillinase gives four times the Vmax with the same Km.<br>Half of a larger Vmax still falls at the same substrate concentration, which is Km."),
 ak('bqr-lb-grafico', 1554092060280, 'V-pilar', A_, 'interceptos e inclinação do duplo-recíproco', 59, "lâminas 58-59; lista ENZIMAS", origin="AnKing-MCAT",
    itens=list(dict.fromkeys(_it["lb-inclinacao"] + _it["lb-x"])), extra_add="1/v0 = (Km/Vmax)(1/[S]) + 1/Vmax, so the straight line gives Km and Vmax more precisely than the hyperbola."),
 ak('bqr-ordem-zero', 1472426529103, 'A-aula', A_, 'ordem zero na saturação', 47, "lâmina 47; resumo de veterano P2 (Aula 8, §8)", itens=['L47', 'F44-3'],
    text='In {{c1::zero}} <b>order kinetics</b>, the <u>rate of reaction</u> is constant', extra_add="For a Michaelis-Menten enzyme this holds when [S] is far above Km."),
]
for _c in CARDS:
    if _c["key"] == "isoenzimas":
        _c["extra"] += "<br>LDH is another case, as the heart form (LDH1) binds lactate more tightly and pyruvate less tightly than the muscle form (LDH5)."
    if _c["key"] == "baixa-ea":
        _c["extra_add"] = "A catalyst opens a new path, as when H+ binds the oxygen of an ester and makes its carbon easier for water to attack."
    if _c["key"] == "temperatura":
        _c["extra"] += "<br>Heat makes collisions more frequent and gives more molecules the activation energy, so the rate rises until the fold is lost."
    if _c["key"] == "v-inicial":
        _c["extra"] += "<br>Later the rate falls, because substrate is used up and product feeds the reverse reaction."
REESCRITA_MOTIVOS.update({k: {"Extra": "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): linha da aula acrescentada ao Extra sem apagar o original"} for k in ("bqr-mais-enzima", "bqr-lb-grafico", "bqr-ordem-zero", "baixa-ea")})
REESCRITA_MOTIVOS["bqr-ordem-zero"]["Text"] = "formatação (negrito) retirada de dentro da lacuna; conteúdo igual"
from nebli.spec_lib import _call as _bqr_ac
_lb = _bqr_ac("notesInfo", notes=[1554092060280])[0]["fields"]["Text"]["value"]
next(c for c in CARDS if c["key"] == "bqr-lb-grafico")["text"] = _re.sub(r"\{\{c(\d+)::(.*?)\}\}", lambda m: "{{c" + m.group(1) + "::" + _re.sub(r"</?sub>", "", m.group(2)) + "}}", _lb)
REESCRITA_MOTIVOS["bqr-lb-grafico"]["Text"] = "subscrito retirado de dentro das lacunas (Km, Vmax); conteúdo igual"
next(c for c in CARDS if c["key"] == "bqr-mais-enzima")["text"] = 'If the <b>amount of enzyme</b> rises twofold, V<sub>max</sub> {{c1::doubles}}, while K<sub>m</sub> {{c1::remains constant}}'
REESCRITA_MOTIVOS["bqr-mais-enzima"]["Text"] = "'doubles' tirado da frente (resposta visível, gate 7): 'amount of enzyme doubles' virou 'rises twofold'; conteúdo igual"
next(c for c in CARDS if c["key"] == "adh-ordem-zero")["duplicacao_ok"] = "ganho: o etanol na ADH como exemplo de ordem zero (P1 2020), não a definição de ordem zero"
for _g in ESCOPO["centrais"]:
    _g[:] = [k for k in _g if k not in BQR_RETIRAR]
ESCOPO["centrais"].append(["revisão Bioquímica UC01", "bqr-enzima-muda", "bqr-lb-grafico"])
# formatação final independente (14/11, gate 12): seis lacunas em um índice só dividem-se em dois grupos de três (MODELOS C4)
next(c for c in CARDS if c["key"] == "bqr-classes-ec")["text"] = ORGD('<b>Enzyme classes</b> by the first digit of the Enzyme Commission (EC) number:<br><br>1 · electron transfer: {{c1::oxidoreductases}}<br>2 · group transfer: {{c1::transferases}}<br>3 · bond cleavage by water: {{c1::hydrolases}}<br>4 · cleavage without water or redox, leaving a double bond: {{c2::lyases}}<br>5 · rearrangement within one molecule: {{c2::isomerases}}<br>6 · joining two molecules, paid by ATP: {{c2::ligases}}')
REESCRITA_MOTIVOS.setdefault("bqr-classes-ec", {})["Text"] = "formatação final (gate 12): seis lacunas divididas em c1 (classes 1-3) e c2 (4-6); conteúdo igual"

finalizar(CARDS, HERE, BUSCA)
for _c in CARDS:  # cloze transformado em texto (uncloze): o card dele sai do plano
    for _n in _c.get('uncloze', []):
        _c['flags'].pop(_n, None)
