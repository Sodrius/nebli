# Especificação — 17 Ciclo de Krebs (UC01 P3, Bioquímica; 44 lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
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
RUN_ID = "uc01-bq17-20261113a"
SHORT = "bq17"
LESSON = "2026-uc01-bioquimica-17-ciclo-krebs"
DECK = "NEBLI::UC01::P3::Bioquímica::17 Ciclo de Krebs"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 13/11/2026"
_FIG = (2, 9, 10, 15, 17, 20, 23, 27, 28, 33, 36, 40, 42, 43, 44)
MEDIA = {f"bq17-s{n}.png": f"img/bq17-s{n}.png" for n in _FIG}
IMG = lambda n: f'<img src="bq17-s{n}.png" style="width:100%;max-width:700px;height:auto">'
BUSCA = ("Três caminhos (13/11/2026): seções inteiras do tema (busca/secoes/_SEL_secoes-do-tema.txt: First Aid TCA cycle, PDH complex e B1; B&B PDH e TCA; "
         "Physeo; Sketchy; NinjaNerd; Bootcamp; OME; MCAT Khan, Pixorize, MileDown, UWorld); palavra-chave em AnKing e Referências Externas "
         "(busca/anking.txt, 26 consultas); palavra no NEBLI vivo (UC01 BQ18 e BQ20, UC03 Integração metabólica I e II). ")
_CLIN = 'clínica (deficiência, doença carencial, toxicidade ou sinal): Bioquímica sem clínica por enquanto (F-20261113-CLAUDE-09)'
EXCLUIDOS = ([(n, _CLIN) for n in (1476583297365, 1476583304479, 1476583308513, 1476583312048, 1476583315863, 1476583320663, 1476583320664, 1476583335376,
                                   1476583339113, 1476583342751, 1476583346666, 1476583349919, 1481562832990, 1481562846112, 1481562848895, 1481562851228, 1484686804154,
                                   1476660917270, 1476660922750, 1476660925885, 1476660928619, 1476660930924, 1476660864184, 1476661013874,
                                   1476661018719, 1476312404296, 1476328353187, 1476583672286)]
             + [(n, 'mesma etapa já coberta pela cópia AnKing do First Aid/B&B (reação por imagem do MCAT, mesma resposta)') for n in (
                 1556660285108, 1556661597434, 1556661632745, 1556661670803, 1556661702632, 1556661739904, 1556661768812, 1556661794558,
                 1556661825545, 1556661893912, 1556661931848, 1556661960820, 1556662098201)]
             + [(n, 'mesmo fato do MCAT 1556917634620 (rendimento de uma volta em um card)') for n in (1474224751406, 1474224754273, 1474224757203, 1556663007087, 1556663020876, 1556663042374)]
             + [(1474224612779, 'só o nome do mnemônico; o irmão 1474224612778 tem as cinco coenzimas'),
                (1556918465165, 'mesma localização do 1474224747825'),
                (1556562860665, 'PDH converte piruvato em acetil-CoA: já no 1474224602587'), (1556888889454, 'idem 1474224602587'), (1556563364291, 'idem 1474224602587'),
                (1474224687127, 'GTP na succinil-CoA sintetase: já no 1474224692780'),
                (1474253934255, 'acetil-CoA ativa a piruvato carboxilase: já na nota NEBLI viva 1791729318263 (sh)'),
                (1476583642059, 'biotina da piruvato carboxilase: já no 1474253924220'),
                (1556917253663, 'alternativas "on or off"/"phosphorylated or dephosphorylated" na lacuna (MODELOS B5); fosforilação coberta pela nota NEBLI 1791647345271'),
                (1556917340893, 'idem 1556917253663'), (1556917697699, 'alternativas "activated or inhibited" na lacuna (MODELOS B5)'),
                (1556918130180, 'ADP ativa a IDH: já no 1474224656601'), (1556662822975, 'IDH limitante: já no 1474224658849'),
                (1474224763902, '10 ATP por acetil-CoA: já na nota NEBLI viva da 18 (1794578005040, sh)'),
                (1474224759216, 'cópia NEBLI viva da 18 (1794547293557) entra por sh'), (1474224761953, 'cópia NEBLI viva da 18 (1794547293808) entra por sh'),
                (1474224610331, 'cópia NEBLI viva da UC03 (1791647345394) entra por sh'), (1474253931216, 'cópia NEBLI viva da UC03 (1791729318263) entra por sh'),
                (1476583280119, 'cópia NEBLI viva da BQ20 (1794621310058) entra por sh'), (1476583580011, 'cópia NEBLI viva da BQ20 (1794621310660) entra por sh'),
                (1476583358077, 'cópia NEBLI viva da BQ20 (1794621309786) entra por sh'), (1476583449997, 'cópia NEBLI viva da BQ20 (1794621309437) entra por sh'),
                (1475896551561, 'cópia NEBLI viva da UC03 (1791729318607) entra por sh'), (1474164763461, 'cópia NEBLI viva da UC03 (1791647347871) entra por sh'),
                (1476583290698, 'outra aula: transcetolase é da via das pentoses'), (1476583293810, 'outra aula: desidrogenase de α-cetoácidos ramificados (aminoácidos)'),
                (1476665733378, 'outra aula: síntese do heme (a aula só cita succinil-CoA → porfirinas)'),
                (1476241324062, 'outra aula: transaminação (aminoácidos)'), (1556851726390, 'outra aula: ciclo da ureia (q-0211)'),
                (1474253942408, 'outra aula: gliconeogênese 16 (saída do OAA)'), (1474253948494, 'outra aula: gliconeogênese 16 (PEPCK)'),
                (1476154190117, 'outra aula: cetogênese'), (1475896519521, 'mesmo fato do MCAT 1556810675638 (citrato leva acetil-CoA ao citosol)'),
                (1556587089549, 'acetil-CoA para ciclo e síntese de ácidos graxos: genérico, coberto por 1556810675638'),
                (1556752977858, 'complexo II = parte do ciclo: nota NEBLI viva da 18 (1794547290009, sh)'), (1556749957743, 'idem'), (1556680532787, 'idem'),
                (1476660873231, 'NADPH anabólico: a aula só mostra a estrutura do NADP+'), (1476328314896, 'Ile/Val → propionil-CoA pela BCKDH: aminoácidos (outra aula)')])
EXCLUIDOS += [(1476328302039, 'maleilacetoacetato e ácido homogentísico não são da aula (revisor); a entrada de Phe/Tyr como fumarato está no organizador aa-entradas'), (1476660867190, 'dica "anabolic/catabolic" é alternativa na lacuna (MODELOS B5; revisor)'), (1556917803352, 'nomes do ciclo com lacuna longa; o nome vem do citrato (lâmina 4) e está no verso do rendimento'), (1556917157956, 'resposta visível na frente (pyruvate) e três enzimas já no organizador pdh-enzimas'), (1474224612778, 'lacunas longas ("Thiamine pyrophosphate (B1)"...); as cinco coenzimas viraram o organizador cinco-coenzimas'), (1556589503958, 'lacunas longas ("electrons in the form of NADH and FADH2"); o fato está no organizador tres-estagios'), (1474253936950, 'PC na mitocôndria: mesma resposta de 1474252425783 e detalhe sem processo')]
FORA_DO_RECORTE = []
A_ = "A-bq17"
LAC_ = ("busquei nas seções inteiras do tema (First Aid TCA cycle, PDH complex, B1; B&B PDH e TCA; Physeo; Sketchy; NinjaNerd; Bootcamp; OME; MCAT Khan, Pixorize, MileDown, UWorld) "
        "e por palavra (citrate synthase, aconitase, isocitrate/α-ketoglutarate/succinate/malate dehydrogenase, succinyl-CoA, fumarase, pyruvate dehydrogenase, thiamine, lipoic, "
        "coenzyme A, anaplerotic, pyruvate carboxylase, fluoroacetate, malonate, oxaloacetate, acetyl-CoA, citrate, FADH2) e no NEBLI vivo; nenhum card cobra esta relação do item")
ORGD = lambda s: '<div data-nebli-organizacao="true">' + s + '</div>'
M = 'AnKing-MCAT'

CARDS = [
 # B1 — visão geral
 au('tres-estagios', ORGD('<b>Cellular respiration</b> in three stages:<br><br>- fuels are oxidized to {{c1::acetyl-CoA}}<br>- its acetyl is oxidized to CO2 in the {{c1::Krebs cycle}}<br>- the electron transport chain reoxidizes coenzymes, making ATP by {{c1::oxidative phosphorylation}}'),
    'V-pilar', A_, 'três estágios da respiração', 2, "lâmina 2; resumo P2",
    extra='Glucose, fatty acids and amino acids all converge on acetyl-CoA.<br><br>' + IMG(2), itens=['L2', 'F45-2', 'F67-1'], organizador=True, lacuna=LAC_),
 ak('oxida-acetil', 1556660176734, 'V-pilar', A_, 'ciclo oxida acetil-CoA', 4, "lâmina 4; q-0320", origin=M, itens=['L4', 'Q0320', 'F45-2'],
    extra_add='The acetyl carbons are oxidized to CO2, while 3 NAD+ and 1 FAD are reduced, in four redox steps per turn.'),
 ak('rendimento', 1556917634620, 'V-prova', A_, 'rendimento de uma volta', 4, "lâmina 4; q-0169; lista do Fred Q5", origin=M, itens=['L4', 'Q0169', 'F4-11', 'F45-8'],
    extra_add='Named citric acid cycle after citrate, its first product.<br>Overall: acetyl-CoA + 3 NAD+ + FAD + GDP + Pi + 2 H2O → 2 CO2 + CoA + 3 NADH + FADH2 + GTP.'),
 sh(1794623062254, 'azul', A_, 'acetil-CoA ponto de convergência', 4, "resumo P2; Exercícios III (NEBLI UC01 BQ27)", itens=['F45-1', 'F67-1']),
 au('aerobio', 'Mitochondria given <b>14C-acetyl-CoA</b> release 14CO2 only with O2, because the Krebs cycle needs the {{c1::electron transport chain}} to reoxidize NADH and FADH2',
    'V-prova', A_, 'ciclo depende da cadeia (aerobiose)', 4, "lista do Fred objetivo 3; Marzzoco 10.1 e 20.5",
    extra='Without O2, methylene blue restores the 14CO2 by taking the electrons instead of O2, and it turns colorless.<br>Glycolysis, unlike the cycle, runs without O2.',
    itens=['F4-3', 'F4-4', 'F44-3', 'F71-8'], lacuna=LAC_),
 au('oaa-regenerado', 'Krebs cycle enzymes given <b>acetyl-CoA plus oxaloacetate</b> oxidize all the acetyl-CoA and end with {{c1::100%}} of the oxaloacetate, because the last reaction regenerates it',
    'V-pilar', A_, 'oxaloacetato regenerado (catalítico)', 4, "lista do Fred objetivos 2 e 5; Marzzoco 10.2",
    extra='With only acetyl-CoA, or only oxaloacetate, nothing reacts.<br>Succinate can replace oxaloacetate, since the cycle first turns it into oxaloacetate.',
    itens=['F4-2', 'F4-6', 'F45-10', 'F71-6', 'F71-9'], lacuna=LAC_),
 au('piruvato-entra', '<b>Pyruvate</b> made by glycolysis in the cytosol crosses the inner mitochondrial membrane on a {{c1::monocarboxylate}} transporter, together with H+',
    'A-aula', A_, 'transporte do piruvato para a matriz', 6, "lâmina 6",
    extra='The outer membrane lets it through porins.<br>This carrier is now called the mitochondrial pyruvate carrier.', itens=['L6'], lacuna=LAC_),
 ak('acetil-mito', 1474252425783, 'A-aula', A_, 'acetil-CoA feita na mitocôndria', 6, "lâminas 6 e 8", itens=['L6', 'L8', 'F45-3']),
 ak('krebs-mito', 1474224747825, 'A-aula', A_, 'ciclo na mitocôndria', 7, "lâmina 7", itens=['L7'],
    extra_add='All its enzymes are in the matrix, except succinate dehydrogenase, which sits in the inner membrane.'),
 sh(1794547290009, 'azul', A_, 'SDH única na membrana (complexo II)', 7, "lâmina 7; resumos P2 e P3 (NEBLI UC01 BQ18)", itens=['L7', 'F45-9', 'F57-2']),
 # B2 — complexo piruvato desidrogenase
 ak('pdh', 1474224602587, 'A-aula', A_, 'PDH: piruvato → acetil-CoA', 8, "lâmina 8", itens=['L8']),
 ak('pdh-co2-nadh', 1474224605745, 'A-aula', A_, 'PDH libera CO2 e NADH', 8, "lâmina 8", itens=['L8']),
 sh(1794623081629, 'azul', A_, 'tioéster de alta energia', 8, "lâminas 8 e 10 (NEBLI UC01 BQ27)", itens=['L8', 'L10', 'F45-3']),
 au('pdh-irreversivel', 'The <b>oxidative decarboxylation</b> that makes acetyl-CoA in the matrix is irreversible (ΔG°\' −33.4 kJ/mol), so acetyl-CoA can never be turned back into {{c1::pyruvate}}',
    'V-pilar', A_, 'PDH irreversível', 8, "lâmina 8; apostila; resumo P2; P2 turma 93 q3",
    extra='It is the gate between glycolysis and the cycle, not a step of the cycle.<br>So fatty acids, which yield only acetyl-CoA, cannot make glucose.',
    itens=['L8', 'F1-1', 'F45-3', 'F46-2'], lacuna=LAC_),
 au('pdh-particula', 'The <b>pyruvate dehydrogenase complex</b> packs dozens of copies of E1, E2 and E3 into one giant {{c1::multienzyme}} particle, larger than a ribosome',
    'R-detalhe', A_, 'complexo gigante', 9, "lâmina 9; Marzzoco 9.2",
    extra='Each intermediate passes from site to site without being released.<br>The particle is large enough to be seen in electron micrographs.<br><br>' + IMG(9), itens=['L9'], lacuna=LAC_),
 au('coa-tiol', '<b>Coenzyme A</b> carries acyl groups bound to its terminal {{c1::thiol::functional group}}, forming a high-energy bond',
    'A-aula', A_, 'CoA carrega acila pelo tiol', 10, "lâmina 10",
    extra='The acyl group binds the SH of CoA as a thioester, as in acetyl-CoA.<br>CoA is built from pantothenic acid (vitamin B5).<br><br>' + IMG(10), itens=['L10'], lacuna=LAC_),
 ak('carreadores-acila', 1476660894240, 'R-detalhe', A_, 'CoA e lipoamida carregam acila', 10, "lâminas 10 e 15", itens=['L10', 'L15']),
 au('pdh-enzimas', ORGD('<b>Pyruvate dehydrogenase complex</b>, enzyme and its bound cofactor:<br><br>- E1, pyruvate dehydrogenase: {{c1::thiamine pyrophosphate}}<br>- E2, dihydrolipoyl transacetylase: {{c1::lipoic acid}}<br>- E3, dihydrolipoyl dehydrogenase: {{c1::FAD}}'),
    'V-pilar', A_, 'três enzimas e seus cofatores', 11, "lâmina 11; resumo P2; Marzzoco 9.2",
    extra='Coenzyme A and NAD+ are the two cofactors taken in and released.<br>FAD is flavin adenine dinucleotide.', itens=['L11', 'F45-4'], organizador=True, lacuna=LAC_),
 au('cinco-coenzimas', ORGD('<b>Pyruvate dehydrogenase</b> coenzymes by vitamin of origin:<br><br>- coenzyme of E1 that decarboxylates pyruvate: {{c1::thiamine}}<br>- FAD: {{c1::riboflavin}}<br>- NAD+: {{c1::niacin}}<br>- coenzyme A: {{c1::pantothenic acid}}'),
    'V-pilar', A_, 'cinco coenzimas e vitaminas', 12, "lâmina 12; resumo P2",
    extra='Vitamins B1, B2, B3 and B5, in that order.<br>The fifth coenzyme, lipoic acid, is not a vitamin.<br>FAD is flavin adenine dinucleotide, NAD+ nicotinamide adenine dinucleotide.', itens=['L12', 'F45-4', 'L4'], organizador=True, lacuna=LAC_),
 sh(1794621310058, 'azul', A_, 'TPP forma ativa da B1', 12, "lâminas 12 e 13 (NEBLI UC01 BQ20)", itens=['L12', 'L13']),
 sh(1794621309786, 'azul', A_, 'B2 → FAD', 12, "lâmina 12 (NEBLI UC01 BQ20)", itens=['L12', 'F45-4']),
 sh(1794621309437, 'azul', A_, 'B3 → NAD+', 12, "lâmina 12 (NEBLI UC01 BQ20)", itens=['L12', 'F45-4']),
 sh(1794621310660, 'azul', A_, 'B5 → CoA', 12, "lâminas 10 e 12 (NEBLI UC01 BQ20)", itens=['L12', 'L10', 'F45-4']),
 ak('tpp-aldeido', 1476660912457, 'R-detalhe', A_, 'TPP carrega aldeído ativado', 13, "lâminas 13 e 17", itens=['L13', 'L17'],
    extra_add='In pyruvate dehydrogenase this activated aldehyde is the hydroxyethyl group left after CO2 leaves.'),
 au('tpp-tiazol', '<b>Thiamine pyrophosphate</b> attacks the carbonyl carbon of an α-keto acid with its {{c1::thiazole}} ring and stabilizes the carbanion left when CO2 leaves',
    'A-aula', A_, 'anel tiazólico do TPP', 13, "lâmina 13; apostila 1.2; Marzzoco 9.2",
    extra='In the pyruvate dehydrogenase complex this leaves hydroxyethyl-TPP.<br>The same chemistry works in α-ketoglutarate dehydrogenase.', itens=['L13', 'F1-1'], lacuna=LAC_),
 ak('tpp-pdh', 1476583284038, 'V-pilar', A_, 'TPP cofator da PDH', 14, "lâmina 14; P1 2020", itens=['L14', 'F13-3'],
    extra_add='Pyruvate dehydrogenase is not a glycolytic enzyme: it links glycolysis to the Krebs cycle in the matrix, so lack of TPP does not slow glycolysis itself.'),
 ak('tpp-akgdh', 1476583287550, 'V-pilar', A_, 'TPP cofator da α-KGDH', 14, "lâmina 14; P1 2020", itens=['L14', 'F13-3']),
 au('lipoato-lisina', 'In the <b>pyruvate dehydrogenase complex</b>, lipoic acid is bound to a {{c1::lysine}} of E2, forming a long flexible arm that carries the acetyl group between the active sites of E1, E2 and E3',
    'A-aula', A_, 'braço lipoil', 15, "lâmina 15; Marzzoco 9.2; apostila",
    extra='Lipoic acid is an 8-carbon acid whose two SH groups form a reversible disulfide.<br><br>' + IMG(15), itens=['L15', 'F71-1', 'F1-1'], lacuna=LAC_),
 au('pdh-etapas', ORGD('<b>Pyruvate dehydrogenase complex</b>, in order:<br><br>- E1 removes CO2 and holds the 2-carbon unit as {{c1::hydroxyethyl}}-TPP<br>- E2 hands the acetyl, carried on lipoamide, to {{c1::coenzyme A}}<br>- E3 reoxidizes lipoamide with FAD, whose electrons reduce {{c1::NAD+}}'),
    'V-pilar', A_, 'etapas da PDH', 17, "lâmina 17; Marzzoco 9.2",
    extra='Lipoamide is lipoic acid bound to E2.<br><br>' + IMG(17), itens=['L17', 'F1-1', 'F71-1'], organizador=True, lacuna=LAC_),
 # B3 — as oito reações
 au('tipos-reacao', '<div data-nebli-organizacao="true"><b>Krebs cycle</b>, first half by reaction type:<br><br>- citrate synthase: {{c1::condensation}}<br>- aconitase: {{c1::isomerization}}<br>- isocitrate and α-ketoglutarate dehydrogenases: {{c1::oxidative decarboxylation}}</div>',
    'A-aula', A_, 'tipo de cada reação', 18, "lâmina 18; q-0288 b; Liao",
    extra='Aconitase moves the OH through cis-aconitate, a dehydration and then a hydration.', itens=['L18', 'Q0288', 'F64-1'], organizador=True, lacuna=LAC_),
 au('tipos-reacao-2', '<div data-nebli-organizacao="true"><b>Krebs cycle</b>, second half by reaction type:<br><br>- succinyl-CoA synthetase: {{c1::substrate-level phosphorylation}}<br>- succinate and malate dehydrogenases: {{c1::dehydrogenation}}<br>- fumarase: {{c1::hydration}}</div>',
    'A-aula', A_, 'tipo de cada reação (segunda metade)', 18, "lâmina 18; q-0288 b; Liao",
    extra='Succinate dehydrogenase uses FAD and malate dehydrogenase uses NAD+, removing 2 H without losing carbon.', itens=['L18', 'Q0288', 'F64-1'], organizador=True, lacuna=LAC_),
 ak('cs', 1474224620340, 'A-aula', A_, 'citrato sintase', 19, "lâmina 19", itens=['L19']),
 au('cs-tioester', 'In <b>citrate synthase</b>, hydrolysis of the {{c1::thioester}} of acetyl-CoA releases −32.2 kJ/mol, making the first step of the cycle irreversible',
    'A-aula', A_, 'citrato sintase irreversível', 19, "lâmina 19; lista do Fred objetivo 6",
    extra='Acetyl (2 C) plus oxaloacetate (4 C) give citrate (6 C).', itens=['L19', 'F4-7'], lacuna=LAC_),
 ak('aconitase', 1474224635462, 'A-aula', A_, 'aconitase', 20, "lâmina 20", itens=['L20']),
 au('aconitase-cis', '<b>Aconitase</b> turns citrate into isocitrate through {{c1::cis-aconitate}}, a dehydration and then a hydration that move the OH to a carbon that can be oxidized',
    'A-aula', A_, 'isomerização via cis-aconitato', 20, "lâmina 20; Marzzoco 10.1",
    extra='ΔG°\' is +13.3 kJ/mol and the equilibrium favors citrate (10:1), but isocitrate dehydrogenase keeps pulling it forward.<br><br>' + IMG(20), itens=['L20', 'F71-7'], lacuna=LAC_),
 au('fluorcitrato', '<b>Fluoroacetate</b> becomes fluoroacetyl-CoA, citrate synthase condenses it with oxaloacetate into fluorocitrate, and fluorocitrate blocks {{c1::aconitase}}',
    'V-prova', A_, 'fluoracetato → fluorcitrato inibe aconitase', 21, "lâmina 21; lista do Fred introdução",
    extra='Citrate then builds up, and the cycle and cell respiration stop.<br>So poisoned tissue shows fluorocitrate, not only the fluoroacetate that was given.', itens=['L21', 'F4-1'], lacuna=LAC_),
 ak('idh', 1474224644660, 'A-aula', A_, 'isocitrato desidrogenase', 22, "lâmina 22", itens=['L22']),
 ak('idh-co2', 1474224651360, 'A-aula', A_, 'IDH libera CO2 e NADH', 22, "lâmina 22", itens=['L22']),
 au('oxalosuccinato', '<b>Isocitrate dehydrogenase</b> first oxidizes isocitrate to {{c1::oxalosuccinate}}, an enzyme-bound intermediate that then loses CO2 to give α-ketoglutarate',
    'R-detalhe', A_, 'oxalossuccinato', 23, "lâminas 22 e 23",
    extra='Mn2+ in the active site helps the decarboxylation.<br>Isoforms that use NADP+ make NADPH instead.<br><br>' + IMG(23), itens=['L23', 'L22'], lacuna=LAC_),
 au('nad-hidreto', '<b>NAD+</b> is reduced by taking two electrons and one proton as a {{c1::hydride}} ion on its nicotinamide ring, releasing the other H+',
    'A-aula', A_, 'NAD+ recebe hidreto', 24, "lâmina 24; resumo P2 (aoyama)",
    extra='FAD instead takes both electrons with two protons, as two hydrogen atoms.<br>NADP+ differs from NAD+ only by one phosphate on the adenosine ribose.', itens=['L24', 'F44-1', 'L29'], lacuna=LAC_),
 ak('akgdh', 1474224661689, 'A-aula', A_, 'α-cetoglutarato desidrogenase', 25, "lâmina 25; q-0157", itens=['L25', 'Q0157']),
 ak('akgdh-co2', 1474224670328, 'A-aula', A_, 'α-KGDH libera CO2 e NADH', 25, "lâmina 25; q-0157", itens=['L25', 'Q0157']),
 ak('akgdh-cofatores', 1474224740295, 'A-aula', A_, 'α-KGDH = mesmos cofatores da PDH', 25, "lâmina 25; Marzzoco; q-0288 b", itens=['L25', 'F71-3', 'Q0288'],
    extra_add='Both do an oxidative decarboxylation of an α-keto acid and attach what is left to CoA as a thioester.'),
 ak('scs', 1474224678678, 'A-aula', A_, 'succinil-CoA sintetase', 26, "lâmina 26; q-0157", itens=['L26', 'Q0157']),
 ak('gtp-etapa', 1474224692780, 'V-prova', A_, 'GTP na succinil-CoA → succinato', 26, "lâmina 26; P1 2020; q-0169", itens=['L26', 'F13-1', 'Q0169']),
 au('ndpk', 'The GTP made by <b>succinyl-CoA synthetase</b> passes its phosphate to ADP through {{c1::nucleoside diphosphate kinase}}, so it counts as one ATP',
    'A-aula', A_, 'GTP → ATP pela NDPK', 26, "lâmina 26; Marzzoco 10.1; q-0288 e",
    extra='This substrate-level phosphorylation is driven by the thioester of succinyl-CoA, so it still works with uncouplers.<br>Some tissues use an isoform that makes ATP directly.', itens=['L26', 'F71-4', 'Q0288'], lacuna=LAC_),
 au('scs-histidina', 'In <b>succinyl-CoA synthetase</b>, Pi displaces CoA, the phosphate passes to a {{c1::histidine}} of the enzyme, and then to GDP, forming GTP',
    'R-detalhe', A_, 'fosfo-histidina', 27, "lâmina 27",
    extra='Succinate is released when the phosphate moves to the histidine.<br><br>' + IMG(27), itens=['L27'], lacuna=LAC_),
 ak('sdh', 1474224711167, 'A-aula', A_, 'succinato desidrogenase', 28, "lâmina 28; q-0157", itens=['L28', 'Q0157']),
 ak('sdh-fadh2', 1474224719993, 'A-aula', A_, 'SDH produz FADH2', 28, "lâmina 28; q-0157", itens=['L28', 'Q0157'],
    extra_add='FAD is used because turning –CH2–CH2– into a double bond releases too little energy (ΔG°\' ≈ 0) to reduce NAD+.'),
 au('sdh-prostetico', 'In <b>succinate dehydrogenase</b>, FAD is covalently bound, so FADH2 is never released and passes its electrons straight to {{c1::coenzyme Q::mobile carrier}}',
    'A-aula', A_, 'FAD ligado à SDH', 28, "lâmina 28; Marzzoco 10.1",
    extra='The enzyme is complex II of the chain: succinate + CoQ → fumarate + CoQH2.<br><br>' + IMG(28), itens=['F71-5', 'L28'], lacuna=LAC_),
 ak('sdh-2h', 1556752410030, 'A-aula', A_, 'SDH tira 2 H do succinato para o FAD', 29, "lâminas 28 e 29", origin=M, itens=['L29', 'L28'],
    extra_add='Complex II is succinate dehydrogenase, the Krebs enzyme in the inner membrane.'),
 sh(1794547295257, 'azul', A_, 'malonato inibe SDH', 30, "lâmina 30 (NEBLI UC01 BQ18)", itens=['L30']),
 ak('fumarase', 1474224722812, 'A-aula', A_, 'fumarase', 31, "lâmina 31; q-0157", itens=['L31', 'Q0157']),
 ak('fumarase-h2o', 1556662038881, 'R-detalhe', A_, 'fumarase hidrata', 31, "lâmina 31; q-0288 b", origin=M, itens=['L31', 'Q0288'],
    extra_add='This hydration (a hydratase, class lyase) gives only L-malate.'),
 ak('mdh', 1474224729987, 'A-aula', A_, 'malato desidrogenase', 32, "lâmina 32; q-0157", itens=['L32', 'Q0157']),
 ak('mdh-nadh', 1474224737365, 'A-aula', A_, 'MDH produz NADH', 32, "lâmina 32; q-0157", itens=['L32', 'Q0157']),
 au('mdh-endergonica', '<b>Malate dehydrogenase</b> has ΔG°\' +29.7 kJ/mol yet runs forward, because citrate synthase keeps {{c1::oxaloacetate}} very low',
    'A-aula', A_, 'MDH endergônica puxada', 32, "lâmina 32; resumo P2 (aoyama); Marzzoco 20.5",
    extra='The next step, condensation with acetyl-CoA, is strongly exergonic and pulls the reaction.', itens=['L32', 'F44-4', 'F71-12'], lacuna=LAC_),
 au('saidas', ORGD('<b>Krebs cycle</b> steps that release each product:<br><br>- CO2: isocitrate and {{c1::α-ketoglutarate}} dehydrogenases<br>- NADH: those two plus {{c1::malate}} dehydrogenase<br>- FADH2: {{c1::succinate}} dehydrogenase<br>- GTP: {{c1::succinyl-CoA}} synthetase'),
    'V-pilar', A_, 'onde sai cada produto', 33, "lâminas 5 e 33; q-0157 c; q-0169; q-0320",
    extra='Four redox steps per turn: three with NAD+ and one with FAD.<br><br>' + IMG(33), itens=['L33', 'L5', 'Q0157', 'Q0169', 'Q0320'], organizador=True, lacuna=LAC_),
 au('trecho', ORGD('<b>Krebs cycle</b>, from α-ketoglutarate to oxaloacetate:<br><br>α-ketoglutarate → succinyl-CoA → {{c1::succinate}} → {{c1::fumarate}} → {{c1::malate}} → oxaloacetate'),
    'A-aula', A_, 'trecho α-KG → OAA', 33, "q-0157 a; q-0288 a; caderno P3",
    extra='α-Ketoglutarate dehydrogenase makes succinyl-CoA, and succinyl-CoA synthetase turns it into succinate.<br>Succinate dehydrogenase, fumarase and malate dehydrogenase finish the way to oxaloacetate.', itens=['Q0157', 'Q0288', 'F60-2'], organizador=True, lacuna=LAC_),
 au('trecho-atp', 'When one <b>α-ketoglutarate</b> is converted to oxaloacetate, the cycle yields 2 NADH, 1 FADH2 and 1 GTP, about {{c1::7.5}} ATP, and with 2,4-dinitrophenol only {{c2::1}} ATP',
    'V-prova', A_, 'ATP do trecho α-KG → OAA', 34, "q-0288 d e e; caderno P3",
    extra='With the uncoupler only the GTP from succinyl-CoA synthetase is left.<br>With the classic 3 and 2 ATP per coenzyme the count is 9.', itens=['Q0288', 'F60-2'], lacuna=LAC_),
 # B4 — saldo
 sh(1794578002041, 'verde', A_, 'coenzimas por glicose', 34, "lâmina 34 (NEBLI UC01 BQ18)", itens=['L34', 'F45-8']),
 sh(1794547300809, 'azul', A_, '38 e 36 ATP', 34, "lâmina 34 (NEBLI UC01 BQ18)", itens=['L34']),
 sh(1794547304058, 'azul', A_, 'só fosforilação no substrato com DNP', 34, "resumo P3 (NEBLI UC01 BQ18)", itens=['F57-1']),
 sh(1794578005040, 'verde', A_, '10 ATP por acetil-CoA', 35, "lâmina 35 (NEBLI UC01 BQ18)", itens=['L35']),
 sh(1794547293557, 'azul', A_, 'NADH 2,5 ATP', 35, "lâmina 35 (NEBLI UC01 BQ18)", itens=['L35']),
 sh(1794547293808, 'azul', A_, 'FADH2 1,5 ATP', 35, "lâmina 35 (NEBLI UC01 BQ18)", itens=['L35']),
 sh(1794547301308, 'azul', A_, '32 ATP com malato-aspartato', 35, "lâmina 35 (NEBLI UC01 BQ18)", itens=['L35']),
 # B5 — via anfibólica e anaplerose
 au('sem-oaa-liquido', 'Acetyl-CoA cannot make glucose in animals: each <b>Krebs turn</b> takes in 2 C and releases 2 CO2, so there is no net gain of {{c1::oxaloacetate}}',
    'V-pilar', A_, 'acetil-CoA não dá glicose', 36, "lâmina 36; P2 turma 93 q3; caderno P3 q2 e q30; Marzzoco 10.1",
    extra='Only carbon that enters as a cycle intermediate can leave through PEP toward glucose.<br>Pyruvate, lactate and glycerol can make glucose, even-chain fatty acids cannot.<br><br>' + IMG(36),
    itens=['L36', 'F46-2', 'F60-1', 'F71-6'], lacuna=LAC_,
    duplicacao_ok='ganho: aqui o oxaloacetato é o que falta para fazer glicose a partir de acetil-CoA (lâmina 36); no outro card é o substrato mantido baixo que puxa a malato desidrogenase'),
 au('anfibolico', 'The <b>Krebs cycle</b> both oxidizes acetyl-CoA and supplies intermediates for biosynthesis, so it is called {{c1::amphibolic}}',
    'V-pilar', A_, 'via anfibólica', 37, "lâmina 37",
    extra='Intermediates drawn off must be refilled by anaplerotic reactions, or the cycle slows.', itens=['L37', 'F45-11'], lacuna=LAC_),
 au('biossinteses', ORGD('<b>Krebs intermediates</b> drawn off for biosynthesis:<br><br>- citrate: {{c1::fatty acids}} and cholesterol<br>- α-ketoglutarate: {{c1::glutamate}}<br>- succinyl-CoA: {{c1::heme}}<br>- oxaloacetate: {{c1::aspartate}} and, through PEP, glucose'),
    'A-aula', A_, 'saídas biossintéticas', 38, "lâminas 38, 39 e 44; resumo P2",
    extra='Glutamate leads to glutamine, proline, arginine and purines, and aspartate to asparagine and pyrimidines.<br><br>' + IMG(44), itens=['L38', 'L39', 'F45-11'], organizador=True, lacuna=LAC_),
 ak('citrato-sai', 1556810675638, 'A-aula', A_, 'acetil-CoA sai como citrato', 38, "lâmina 38; q-0312 ii", origin=M, itens=['Q0312', 'Q0388', 'L38'],
    extra_add='Acetyl-CoA itself cannot cross the inner membrane: citrate leaves and is split back in the cytosol.'),
 sh(1791729318607, 'azul', A_, 'ATP-citrato liase', 38, "q-0312 ii (NEBLI UC03 Integração II)", itens=['Q0312', 'F71-14']),
 ak('propionil', 1476502597826, 'A-aula', A_, 'propionil-CoA entra como succinil-CoA', 39, "lâmina 39", itens=['L39'],
    extra_add='Propionyl-CoA becomes succinyl-CoA, a cycle intermediate, so it adds carbon.'),
 au('aa-entradas', '<div data-nebli-organizacao="true"><b>Amino acids</b> that enter the Krebs cycle as:<br><br>- phenylalanine and tyrosine: {{c1::fumarate}}<br>- isoleucine, methionine and valine: {{c1::succinyl-CoA}}<br>- aspartate: {{c1::oxaloacetate}}</div>',
    'A-aula', A_, 'entradas de aminoácidos', 39, "lâminas 39 e 44",
    extra='Odd-chain fatty acids also give succinyl-CoA, through propionyl-CoA.<br>Glutamate and other amino acids enter as α-ketoglutarate.', itens=['L39'], organizador=True, lacuna=LAC_),
 ak('metilmalonil', 1476328391687, 'R-detalhe', A_, 'metilmalonil-CoA → succinil-CoA', 39, "lâmina 39", itens=['L39']),
 au('anapleroticas', '<div data-nebli-organizacao="true"><b>Anaplerotic reactions</b> that refill the Krebs cycle:<br><br>- pyruvate + bicarbonate + ATP → oxaloacetate: {{c1::pyruvate carboxylase}}<br>- PEP + CO2 + GDP → oxaloacetate + GTP: {{c1::PEP carboxykinase}}<br>- PEP + bicarbonate → oxaloacetate + Pi: {{c1::PEP carboxylase}}<br>- pyruvate + CO2 + NADPH → malate: {{c1::malic enzyme}}</div>',
    'A-aula', A_, 'reações anapleróticas', 40, "lâmina 40 (Tabela 16-2); resumo P2 (aoyama)",
    extra='PEP is phosphoenolpyruvate.<br>Pyruvate carboxylase works in liver and kidney, PEP carboxykinase in heart and muscle.<br>PEP carboxylase is found in plants, yeast and bacteria, and malic enzyme almost everywhere.<br><br>' + IMG(40), itens=['L40', 'F44-5'], organizador=True, lacuna=LAC_),
 ak('pc', 1474253918609, 'V-pilar', A_, 'piruvato carboxilase', 41, "lâmina 41; P2 turma 93 q2", itens=['L41', 'F46-1', 'F48-1']),
 ak('pc-biotina', 1474253924220, 'A-aula', A_, 'PC usa ATP, biotina, CO2', 41, "lâmina 41; resumo P2", itens=['L41', 'F46-1']),
 sh(1791729318263, 'verde', A_, 'acetil-CoA ativador obrigatório da PC', 41, "lâminas 40 e 41 (NEBLI UC03 Integração II)", itens=['L41', 'L40', 'F46-1', 'F13-5']),
 au('pc-acelera', 'When <b>acetyl-CoA</b> builds up it activates pyruvate carboxylase, and the extra oxaloacetate speeds up {{c1::citrate synthase}}, so acetyl-CoA is oxidized faster',
    'V-prova', A_, 'PC ajusta a velocidade do ciclo', 40, "lâmina 40; lista do Fred objetivo 9 e Q6; Marzzoco 10.2 e 20.5; P2 turma 93 q2",
    extra='Low oxaloacetate is what usually limits citrate synthase.<br>In the liver the same oxaloacetate also feeds gluconeogenesis.',
    itens=['L40', 'F4-10', 'F4-6', 'F71-9', 'F71-12', 'F44-4', 'F46-1', 'F48-1', 'F13-5'], lacuna=LAC_),
 # B6 — regulação
 au('pdh-inibicao', '<b>Pyruvate dehydrogenase</b> is inhibited allosterically by its own products, {{c1::acetyl-CoA}} and {{c1::NADH}}, and by ATP',
    'V-prova', A_, 'PDH inibida pelos produtos', 42, "lâmina 42; resumo P2; P1 2020",
    extra='AMP, CoA, NAD+ and Ca2+ activate it.<br>Fatty acid oxidation raises acetyl-CoA and NADH, so pyruvate is spared in fasting.<br><br>' + IMG(42), itens=['L42', 'F45-5', 'F13-5'], lacuna=LAC_),
 sh(1791647345394, 'azul', A_, 'PDH ativada por ADP, Ca2+, NAD+', 42, "lâminas 42 e 43 (NEBLI UC03 Integração I)", itens=['L42', 'L43']),
 sh(1791647345271, 'azul', A_, 'fosforilação inativa a PDH', 42, "resumo P2; P2 turma 93 q2c (NEBLI UC03 Integração I)", itens=['F7-1', 'F44-2', 'F46-1']),
 sh(1791729321263, 'azul', A_, 'acetil-CoA ativa PDK4', 42, "Marzzoco 20.4; resumo P2; P1 2020 (NEBLI UC03 Integração II)", itens=['F71-11', 'F45-5', 'F13-5']),
 sh(1791729318137, 'azul', A_, 'insulina desfosforila a PDH', 42, "Marzzoco 20.4; resumo P2 (NEBLI UC03 Integração II)", itens=['F71-11', 'F44-2']),
 ak('tres-reguladoras', 1556662098970, 'V-prova', A_, 'três enzimas reguladoras', 42, "lâmina 42; resumo P2", origin=M, itens=['L42', 'F45-7']),
 au('cs-regulacao', '<b>Citrate synthase</b> is slowed by ATP, NADH and citrate, and {{c1::succinyl-CoA}} competes with acetyl-CoA at its active site',
    'A-aula', A_, 'regulação da citrato sintase', 42, "lâmina 42; Marzzoco 20.5",
    extra='ADP speeds it up.<br>Oxaloacetate, in turn, inhibits succinate dehydrogenase.<br>Unlike pyruvate dehydrogenase, no Krebs enzyme is regulated by phosphorylation.', itens=['L42', 'F71-13'], lacuna=LAC_),
 ak('idh-limitante', 1474224658849, 'V-pilar', A_, 'IDH limitante', 42, "lista do Fred Q8; Exercícios V", itens=['F4-13', 'F69-1', 'L42']),
 ak('idh-adp', 1474224656601, 'A-aula', A_, 'IDH ativada por ADP', 42, "lista do Fred objetivo 7", itens=['F4-8', 'L42']),
 ak('idh-atp-nadh', 1556918235949, 'A-aula', A_, 'IDH inibida por ATP e NADH', 42, "lista do Fred objetivo 7 e Q7", origin=M, itens=['F4-8', 'F4-12']),
 ak('akgdh-regul', 1474224673344, 'A-aula', A_, 'α-KGDH inibida', 42, "lâmina 42; resumo P2", itens=['L42', 'F45-7']),
 sh(1794578006887, 'azul', A_, 'ATP e NADH freiam CS, IDH, α-KGDH', 42, "lista do Fred Q7; q-0312 iv (NEBLI UC01 BQ18)", itens=['F4-12', 'Q0312', 'L42']),
 sh(1794547302107, 'azul', A_, 'ATP e NADH altos freiam as vias', 42, "q-0312 iv; q-0388 IV (NEBLI UC01 BQ18)", itens=['Q0312', 'Q0388', 'F4-12']),
 sh(1791731884406, 'azul', A_, 'IDH inibida → citrato acumula e sai', 42, "lista do Fred objetivo 8 e Q11; Marzzoco 20.5 (NEBLI UC03 Integração II)", itens=['F4-9', 'F4-14', 'F71-14', 'F44-3']),
 sh(1791647347871, 'azul', A_, 'citrato inibe PFK-1', 42, "q-0312 vi; P1 2020 (NEBLI UC03 Integração I)", itens=['Q0312', 'Q0388', 'F13-4', 'F4-14', 'F71-14']),
 au('acumula-substrato', 'When high ATP inhibits the <b>Krebs enzyme</b> that makes succinyl-CoA, the compound that builds up is its substrate, {{c1::α-ketoglutarate}}, not succinyl-CoA',
    'A-aula', A_, 'inibição acumula o substrato', 42, "P1 2020 V/F",
    extra='Blocking an enzyme raises what comes before it and lowers what comes after.', itens=['F13-2'], lacuna=LAC_),
 au('reversiveis', 'The direction of the <b>Krebs cycle</b> is set by its irreversible reactions, such as those of citrate synthase and {{c1::α-ketoglutarate dehydrogenase}}',
    'A-aula', A_, 'irreversíveis definem o sentido', 42, "lista do Fred objetivos 4 e 6; Marzzoco 10.1",
    extra='Isocitrate dehydrogenase, ΔG°\' −20.9 kJ/mol, is also practically irreversible and is the main control point.<br>Anaerobic E. coli without α-ketoglutarate dehydrogenase still makes fumarate by pyruvate → oxaloacetate → malate → fumarate.',
    itens=['F4-7', 'F4-5', 'F69-1'], lacuna=LAC_),
 au('calcio', 'In <b>working muscle</b>, rising {{c1::Ca2+}} activates pyruvate dehydrogenase, isocitrate dehydrogenase and α-ketoglutarate dehydrogenase, so the cycle speeds up as ATP is used',
    'A-aula', A_, 'Ca2+ ativa o ciclo', 43, "lâminas 42 e 43",
    extra='NADH is the inhibitor shared by all these control points.<br><br>' + IMG(43), itens=['L43', 'L42'], lacuna=LAC_),
]
REESCRITA_MOTIVOS.update({c["key"]: {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"} for c in CARDS if c["kind"] == "compartilhado"})
REESCRITA_MOTIVOS.update({c["key"]: {"Text": "negrito/sublinhado tirado de dentro da lacuna quando havia (MODELOS-AUTORAL C1); texto igual",
    "Extra": "créditos de imagem tirados do fim e largura responsiva (MEMORY §5); quando há, uma linha da aula (lâmina, lista do Fred, prova ou Marzzoco) acrescentada ao Extra sem apagar o original, para ligar o card ao item da aula"}
    for c in CARDS if c["kind"] == "text"})
finalizar(CARDS, HERE, BUSCA)

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {
 "akgdh-cofatores": "ganho: AnKing do First Aid; aqui a α-KGDH é achada pelos cinco cofatores iguais aos da PDH; no outro, só pelo TPP",
 "reversiveis": "ganho: aqui a α-KGDH aparece como uma das duas reações irreversíveis que dão o sentido ao ciclo (lista do Fred objetivo 6)",
 "acumula-substrato": "ganho: α-cetoglutarato como substrato acumulado quando a enzima é inibida (P1 2020)",
 "krebs-mito": "ganho: AnKing do ciclo na mitocôndria; no outro card é a produção de acetil-CoA (PDH) na mitocôndria, outro passo da lâmina 6/7",
 "idh-co2": "ganho: mesmo par CO2 + NADH, mas de outra enzima (isocitrato desidrogenase, lâmina 22): cada descarboxilação oxidativa tem seu card",
 "akgdh-co2": "ganho: mesmo par CO2 + NADH, agora da α-cetoglutarato desidrogenase (lâmina 25)",
 "mdh-endergonica": "ganho: oxaloacetato mantido baixo explica a MDH endergônica correr (lâmina 32); no AnKing é só o produto",
 "akgdh-regul": "ganho: succinil-CoA como inibidor da α-KGDH; no outro card inibe competitivamente a citrato sintase",
 "cs-tioester": "ganho: aqui o tioéster explica a irreversibilidade da citrato sintase (lâmina 19); no MCAT é a ligação de alta energia da acetil-CoA (lâmina 8)",
}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "bq17-s2.png": "três estágios da respiração: acetil-CoA, ciclo, cadeia (lâmina 2)",
 "bq17-s9.png": "partículas do complexo piruvato desidrogenase ao microscópio eletrônico (lâmina 9)",
 "bq17-s10.png": "estrutura da coenzima A com o tiol reativo (lâmina 10)",
 "bq17-s15.png": "ácido lipoico ligado à lisina da E2, formas oxidada, reduzida e acetilada (lâmina 15)",
 "bq17-s17.png": "cinco etapas do complexo PDH com E1, E2 e E3 (lâmina 17)",
 "bq17-s20.png": "aconitase: citrato → cis-aconitato → isocitrato (lâmina 20)",
 "bq17-s23.png": "isocitrato → oxalossuccinato → α-cetoglutarato com Mn2+ (lâmina 23)",
 "bq17-s27.png": "mecanismo da succinil-CoA sintetase com fosfo-His (lâmina 27)",
 "bq17-s28.png": "succinato → fumarato com FAD → FADH2 (lâmina 28)",
 "bq17-s33.png": "ciclo com os pontos de saída de NADH, CO2, FADH2, GTP (lâmina 33)",
 "bq17-s36.png": "acetil-CoA entra e sai como 2 CO2; só OAA vai a PEP e glicose (lâmina 36)",
 "bq17-s40.png": "tabela 16-2 de reações anapleróticas (lâmina 40)",
 "bq17-s42.png": "pontos de regulação da PDH e do ciclo com inibidores e ativadores (lâmina 42)",
 "bq17-s43.png": "NADH como inibidor central e Ca2+ ativador (lâmina 43)",
 "bq17-s44.png": "funções anfibólicas: entradas e saídas do ciclo (lâmina 44, igual à 39)",
}
REVISAO = {}
ESCOPO = {"objetivo": "como o piruvato vira acetil-CoA e como o ciclo de Krebs oxida o acetil a CO2 guardando energia em coenzimas, alimenta biossínteses e é regulado",
          "centrais": [["visão geral", "tres-estagios", "oxida-acetil", "rendimento", "aerobio", "oaa-regenerado"],
                       ["complexo PDH", "pdh-irreversivel", "pdh-enzimas", "cinco-coenzimas", "pdh-etapas", "lipoato-lisina"],
                       ["oito reações", "tipos-reacao", "tipos-reacao-2", "cs", "aconitase-cis", "fluorcitrato", "idh", "akgdh", "scs", "gtp-etapa", "sdh", "fumarase", "mdh", "saidas", "trecho"],
                       ["saldo", "trecho-atp"],
                       ["anfibólica e anaplerose", "sem-oaa-liquido", "anfibolico", "biossinteses", "anapleroticas", "pc", "pc-acelera"],
                       ["regulação", "pdh-inibicao", "tres-reguladoras", "idh-limitante", "cs-regulacao", "reversiveis", "calcio"]],
          "exemplos": ["fluorcitrato"],
          "outras_aulas": ["18 Cadeia respiratória (q-0325, q-0387, q-0400; malonato e complexo II já lá)", "ciclo da ureia (q-0211)",
                           "16 Gliconeogênese (PEPCK, jejum, caso von Gierke)", "clínica fora: beribéri, Wernicke, deficiência de PDH, arsênico (F-09)"]}
FORMATACAO_FINAL_14 = {"tres-estagios": ["<div data-nebli-organizacao=\"true\"><b>Cellular respiration</b> in three stages:<br><br>- fuels are oxidized to {{c1::acetyl-CoA}}<br>- its acetyl is oxidized to CO2 in the {{c1::Krebs cycle}}<br>- the electron transport chain reoxidizes coenzymes, making ATP by {{c1::oxidative phosphorylation}}</div>", "Glucose, fatty acids and amino acids all converge on acetyl-CoA.<br><br>"], "oaa-regenerado": ["Krebs cycle enzymes given <b>acetyl-CoA plus oxaloacetate</b> oxidize all the acetyl-CoA and end with the same amount of oxaloacetate, because the cycle regenerates it, so oxaloacetate acts as a {{c1::catalyst}}", "With only acetyl-CoA, or only oxaloacetate, nothing reacts.<br>Succinate can replace oxaloacetate, since the cycle first turns it into oxaloacetate."], "piruvato-entra": ["<b>Pyruvate</b> made by glycolysis in the cytosol crosses the inner mitochondrial membrane on a transporter that carries it in together with {{c1::H+}}", "The carrier is a monocarboxylate transporter, now called the mitochondrial pyruvate carrier.<br>The outer membrane lets it through porins."], "coa-tiol": ["<b>Coenzyme A</b> carries acyl groups bound to its terminal {{c1::thiol::functional group}}, forming a high-energy bond", "The acyl group binds the SH of CoA as a thioester, as in acetyl-CoA.<br>CoA is built from pantothenic acid (vitamin B5).<br><br>"], "pdh-etapas": ["<div data-nebli-organizacao=\"true\"><b>Pyruvate dehydrogenase complex</b>, in order:<br><br>- E1 removes CO2 and holds the 2-carbon unit as {{c1::hydroxyethyl}}-TPP<br>- E2 hands the acetyl, carried on lipoamide, to {{c1::coenzyme A}}<br>- E3 reoxidizes lipoamide with FAD, whose electrons reduce {{c1::NAD+}}</div>", "Lipoamide is lipoic acid bound to E2.<br><br>"], "tipos-reacao-2": ["<div data-nebli-organizacao=\"true\"><b>Krebs cycle</b>, second half by reaction type:<br><br>- succinyl-CoA synthetase: {{c1::substrate-level phosphorylation}}<br>- succinate to fumarate and malate to oxaloacetate: {{c1::dehydrogenation}}<br>- fumarase: {{c1::hydration}}</div>", "Succinate dehydrogenase uses FAD and malate dehydrogenase uses NAD+, removing 2 H without losing carbon."], "oxalosuccinato": ["<b>Isocitrate dehydrogenase</b> first oxidizes isocitrate to {{c1::oxalosuccinate}}, an enzyme-bound intermediate that then loses CO2 to give α-ketoglutarate", "Mn2+ in the active site helps the decarboxylation.<br>Isoforms that use NADP+ make NADPH instead.<br><br>"], "scs-histidina": ["In <b>succinyl-CoA synthetase</b>, Pi displaces CoA, the phosphate passes to a {{c1::histidine}} of the enzyme, and then to GDP, forming GTP", "Succinate is released when the phosphate moves to the histidine.<br><br>"], "aa-entradas": ["<div data-nebli-organizacao=\"true\"><b>Amino acids</b> that enter the Krebs cycle as:<br><br>- phenylalanine and tyrosine: {{c1::fumarate}}<br>- isoleucine, methionine and valine: {{c1::succinyl-CoA}}<br>- glutamate: {{c1::α-ketoglutarate}}</div>", "Aspartate enters as oxaloacetate by transamination, or as fumarate through the urea cycle.<br>Odd-chain fatty acids also give succinyl-CoA, through propionyl-CoA."], "anapleroticas": ["<div data-nebli-organizacao=\"true\"><b>Anaplerotic reactions</b> that refill the Krebs cycle (PEP = phosphoenolpyruvate):<br><br>- pyruvate + bicarbonate + ATP → oxaloacetate: {{c1::pyruvate carboxylase}}<br>- PEP + CO2 + GDP → oxaloacetate + GTP: {{c1::PEP carboxykinase}}<br>- PEP + bicarbonate → oxaloacetate + Pi: {{c1::PEP carboxylase}}<br>- pyruvate + CO2 + NADPH → malate: {{c1::malic enzyme}}</div>", "Pyruvate carboxylase works in liver and kidney, PEP carboxykinase in heart and muscle.<br>PEP carboxylase is found in plants, yeast and bacteria, and malic enzyme almost everywhere.<br><br>"], "cs-regulacao": ["<b>Citrate synthase</b> is slowed by ATP, NADH and citrate, and {{c1::succinyl-CoA}} competes with acetyl-CoA at its active site", "ADP speeds it up.<br>Oxaloacetate, in turn, inhibits succinate dehydrogenase.<br>Unlike pyruvate dehydrogenase, Krebs cycle enzymes in animals are not classically regulated by phosphorylation."], "reversiveis": ["The direction of the <b>Krebs cycle</b> is set by its irreversible reactions: citrate synthase, isocitrate dehydrogenase and {{c1::α-ketoglutarate dehydrogenase}}", "Isocitrate dehydrogenase, ΔG°' −20.9 kJ/mol, is the main control point.<br>Anaerobic E. coli without α-ketoglutarate dehydrogenase still makes fumarate by pyruvate → oxaloacetate → malate → fumarate."]}
for _c in CARDS:  # formatação final independente (14/11) prevalece
    if _c["key"] in FORMATACAO_FINAL_14:
        _c["text"], _c["extra"] = FORMATACAO_FINAL_14[_c["key"]]

CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

# ── Conferência de fim de UC01 (bq16/conferencia-uc01-nebli34.json, 14/11/2026): falta, sobreposição, contradições e clínica
# (F-20261113-CLAUDE-04/09). Retirar = sair do plano: o instalador suspende com tag de retirado, sem apagar.
# Convenção de ATP: trecho-atp passa a dizer a conta na frente; as associadas do BQ18 (38/32/2,5/1,5/10) são corrigidas na corrida dona.
# PDH: a lâmina 42 dá AMP, CoA, NAD+ e Ca2+ como ativadores; a associada AnKing da UC03 (1791647345394) diz ADP e não é editável aqui,
# então o verso de pdh-inibicao concilia (ADP também ativa, por inibir a quinase da PDH).
UC1F_ = "conferência de fim de UC01: " + LAC_
UC1F_RETIRAR = {
 "sdh-2h": "sobreposição: terceiro card do mesmo fato (complexo II = succinato desidrogenase, FAD, CoQ), com lacunas c1/c3 sem relação; ficam 1794547290009 e sdh-prostetico",
}
UC1F_TEXTO = {
 "trecho-atp": ['When one <b>α-ketoglutarate</b> is converted to oxaloacetate, the cycle yields 2 NADH, 1 FADH2 and 1 GTP, about {{c1::7.5}} ATP (current count, NADH = 2.5, FADH2 = 1.5), and with 2,4-dinitrophenol only {{c2::1}} ATP',
                'With the uncoupler only the GTP from succinyl-CoA synthetase is left.<br>With the classic 3 and 2 ATP per coenzyme the count is 9.'],
 "pdh-inibicao": ['<b>Pyruvate dehydrogenase</b> is inhibited allosterically by its own products, {{c1::acetyl-CoA}} and {{c1::NADH}}, and by ATP',
                  'AMP, CoA, NAD+ and Ca2+ activate it, and ADP too, by inhibiting its kinase.<br>Fatty acid oxidation raises acetyl-CoA and NADH, so pyruvate is spared in fasting.<br><br><img src="bq17-s42.png" style="width:100%;max-width:700px;height:auto">'],
 "aerobio": ['Mitochondria given <b>14C-acetyl-CoA</b> release 14CO2 only with O2, because the Krebs cycle needs the {{c1::electron transport chain}} to reoxidize NADH and FADH2',
             'Without O2, methylene blue, an artificial electron acceptor, restores the 14CO2 by taking the electrons instead of O2.<br>Glycolysis, unlike the cycle, runs without O2.'],
 "fluorcitrato": ['<b>Fluoroacetate</b> becomes fluoroacetyl-CoA, citrate synthase condenses it with oxaloacetate into fluorocitrate, and fluorocitrate blocks {{c1::aconitase}}',
                  'Citrate then builds up, and the cycle and cell respiration stop.<br>So the real inhibitor is fluorocitrate, made by the cell\'s own citrate synthase.'],
}
UC1F_NOVOS = [
 au('uc1f-pepck-sentidos', 'The same enzyme, <b>phosphoenolpyruvate (PEP) carboxykinase</b>, makes PEP from oxaloacetate in liver gluconeogenesis and makes oxaloacetate from PEP as an {{c1::anaplerotic}} reaction in heart and muscle',
    'A-aula', A_, 'PEPCK nos dois sentidos (fronteira com a gliconeogênese)', 40, "lâminas 38 e 40; aula 16 lâminas 18 e 19",
    extra='Gluconeogenesis drains oxaloacetate from the Krebs cycle, while anaplerosis refills it.<br>GTP is spent in one direction and made in the other.',
    itens=['L40', 'L38'], lacuna=UC1F_),
]
for _c in CARDS:
    if _c["key"] in UC1F_TEXTO:
        _c["text"], _c["extra"] = UC1F_TEXTO[_c["key"]]
        _f = next(iter(_c["flags"].values()))
        _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _c["text"]))}
CARDS[:] = [c for c in CARDS if c["key"] not in UC1F_RETIRAR]
CARDS += finalizar(UC1F_NOVOS, HERE, BUSCA)
for _v in ESCOPO.values():
    for _g in (_v if isinstance(_v, list) else []):
        if isinstance(_g, list): _g[:] = [x for x in _g if x not in UC1F_RETIRAR]

# ── Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01; revisao-bioquimica-uc01-2026-11-14/APLICAR.md e aplicado-bq17.json).
# Um card por fato; organizador da lâmina 42 no lugar das listas soltas; avulso cobrado literalmente (Fred F4-5/F4-7: reversiveis) fica.
# BQ17 é dona de "sem ganho líquido de oxaloacetato" (sem-oaa-liquido) e de "PDH irreversível" (pdh-irreversivel): a BQ27 associa.
# 10 ATP por volta: a cópia AnKing 1474224763902 entra na BQ18 (no lugar de rpe-acetil-coa); associar aqui quando a BQ18 for instalada.
BQR_ = "revisão da Bioquímica UC01 (F-20261114-CLAUDE-01): " + LAC_
BQR_RETIRAR = {
 "tres-reguladoras": ("organizador-uc01", "MCAT só lista as três enzimas; o quadro bqr-controle-krebs dá as três com o efetor de cada uma"),
 "idh-atp-nadh": ("organizador-uc01", "ATP e NADH inibindo os três pontos estão no título do quadro; idh-limitante e idh-adp ficam"),
 "oxida-acetil": ("repeticao-bq-uc01", "definição fraca com lacuna que sai do contexto; tres-estagios e o quadro saidas ensinam o mesmo com conteúdo"),
 "acetil-mito": ("repeticao-bq-uc01", "trivial: piruvato-entra e krebs-mito já situam a PDH na matriz"),
 "tpp-akgdh": ("repeticao-bq-uc01", "mesma resposta de akgdh-cofatores (mesmos 5 cofatores da PDH), mais completo"),
 "gtp-etapa": ("repeticao-bq-uc01", "scs (Extra: 1 GTP) e o quadro saidas (GTP: succinil-CoA sintetase) cobram"),
 "fumarase-h2o": ("repeticao-bq-uc01", "'requer H2O' sai do nome hidratação; fumarase e o quadro tipos-reacao-2 cobrem a reação"),
 "sh-1794578006887": (None, "rpe-krebs-freio sai da BQ18 (regulação do Krebs mora aqui): o quadro bqr-controle-krebs cobre F4-12, q-0312 e L42"),
}
BQR_TEXTO = {
 "aa-entradas": ['<div data-nebli-organizacao="true"><b>Amino acids</b> that enter the Krebs cycle as:<br><br>- phenylalanine and tyrosine: {{c1::fumarate}}<br>- isoleucine, methionine, threonine and valine: {{c1::succinyl-CoA}}<br>- aspartate and asparagine: {{c1::oxaloacetate}}</div>',
                 'Glutamate, glutamine, proline, arginine and histidine enter as α-ketoglutarate.<br>Odd-chain fatty acids also give succinyl-CoA, through propionyl-CoA.'],
}
BQR_EXTRA_ADD = {
 "pdh-co2-nadh": 'This is the first CO2 lost from glucose; the other four leave in the Krebs cycle, two per acetyl-CoA.',
 "idh-co2": 'It is the first oxidative decarboxylation of the cycle and its main control point.',
 "metilmalonil": 'This is how odd-chain fatty acids and valine, isoleucine, methionine and threonine feed carbon into the cycle as succinyl-CoA.',
 "akgdh-regul": 'Blocking it raises its substrate α-ketoglutarate, not succinyl-CoA.',
}
BQR_ITENS = {"scs": ['L26', 'F13-1', 'Q0169'], "akgdh-cofatores": ['L14', 'F13-3'], "tres-estagios": ['L4', 'Q0320', 'F45-2'],
             "pdh-co2-nadh": ['L6', 'L8', 'F45-3'], "fumarase": ['L31', 'Q0288']}
BQR_NOVOS = [
 au('bqr-controle-krebs', ORGD('<b>Krebs cycle</b> control points, all slowed by high ATP and NADH:<br><br>- also slowed by succinyl-CoA and by its own product: {{c1::citrate synthase}}<br>- activated by ADP and Ca2+, the main control point: {{c1::isocitrate dehydrogenase}}<br>- slowed by its own product succinyl-CoA, activated by Ca2+: {{c1::α-ketoglutarate dehydrogenase}}'),
    'V-pilar', A_, 'pontos de controle do ciclo e seus efetores (lâmina 42)', 42, "lâmina 42 (Lehninger Fig. 16-19); P2 turma 93 (F45-7); Fred (F4-8, F4-12)",
    extra='Pyruvate dehydrogenase, the gate into the cycle, is slowed the same way by ATP, NADH and acetyl-CoA.<br>Low NAD+/NADH also stops the cycle by starving its dehydrogenases of substrate.',
    itens=['L42', 'F45-7', 'F4-8', 'F4-12', 'F69-1', 'Q0312'], organizador=True,
    lacuna="quadro de comparação pedido pela revisão (F-20261114-CLAUDE-01): o AnKing traz cada efetor em card solto (MCAT das três enzimas sem efetor, IDH e α-KGDH separados) e nenhum põe os três pontos lado a lado como a lâmina 42; " + LAC_,
    duplicacao_ok='ganho: quadro dos três pontos com o efetor de cada um; os avulsos cobram cada efetor no sentido enzima → efetor'),
]
# 10 ATP por volta: a BQ18 troca o autoral rpe-acetil-coa (associado aqui) pela cópia AnKing 1474224763902. Enquanto a cópia não
# existir no Anki, fica a associada antiga; depois de instalar a BQ18, rodar o build desta corrida de novo troca a associação sozinho.
from nebli.spec_lib import _call as _bqr_call
_bqr_copia = _bqr_call("findNotes", query='"tag:NEBLI::source::nid-1474224763902" -"tag:NEBLI::retirado::*"')
if _bqr_copia:
    BQR_RETIRAR["sh-1794578005040"] = (None, "rpe-acetil-coa sai da BQ18 (substituído pela cópia AnKing 1474224763902), associada aqui no lugar")
    BQR_NOVOS.append(sh(_bqr_copia[0], 'verde', A_, '10 ATP por acetil-CoA (AnKing, BQ18)', 35, "lâmina 35 (NEBLI UC01 BQ18)", itens=['L35', 'F45-8']))
    REESCRITA_MOTIVOS["sh-%d" % _bqr_copia[0]] = {"Text": "nota NEBLI viva de outra aula; esta corrida não a altera", "Extra": "nota NEBLI viva de outra aula; esta corrida não a altera"}
for _k in BQR_EXTRA_ADD: REESCRITA_MOTIVOS.setdefault(_k, {})["Extra"] = "revisão Bioquímica UC01 (F-20261114-CLAUDE-01): linha de abrangência acrescentada ao Extra, sem apagar o original"
for _c in CARDS:
    if _c["key"] in BQR_TEXTO:
        _t, _e = BQR_TEXTO[_c["key"]]
        if _t:
            _c["text"] = _t
            _f = next(iter(_c["flags"].values()))
            _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _t))}
        if _e: _c["extra"] = _e
    if _c["key"] in BQR_EXTRA_ADD:
        _c["extra_add"] = (_c["extra_add"] + "<br>" if _c.get("extra_add") else "") + BQR_EXTRA_ADD[_c["key"]]
    if _c["key"] in BQR_ITENS:
        _c["itens"] = list(dict.fromkeys(list(_c.get("itens", [])) + BQR_ITENS[_c["key"]]))
CARDS[:] = [c for c in CARDS if c["key"] not in BQR_RETIRAR]
CARDS += finalizar(BQR_NOVOS, HERE, BUSCA)
for _v in ESCOPO.values():
    for _g in (_v if isinstance(_v, list) else []):
        if isinstance(_g, list): _g[:] = [x for x in _g if x not in BQR_RETIRAR]
ESCOPO["centrais"].append(["revisão Bioquímica UC01", "bqr-controle-krebs"])

# Formatação final independente (gate 12, F-20261114-CLAUDE-01): correções de forma, uma por chave.
FORMATACAO_FINAL_15 = {
 "pdh-etapas": [
  None,
  "Lipoamide is lipoic acid bound to E2.<br>TPP is thiamine pyrophosphate, the coenzyme made from vitamin B1.<br><br>"
 ]
}
for _c in CARDS:
    if _c["key"] in FORMATACAO_FINAL_15:
        _t, _e = FORMATACAO_FINAL_15[_c["key"]]
        if _t:
            _c["text"] = _t
            _f = next(iter(_c["flags"].values()))
            _c["flags"] = {int(n): _f for n in set(_re.findall(r"\{\{c(\d+)::", _t))}
        if _e: _c["extra"] = _e
