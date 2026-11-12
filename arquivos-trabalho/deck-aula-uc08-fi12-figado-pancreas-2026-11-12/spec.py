# Especificação curada — Função hepatobiliar e secreção pancreática (UC08 P2, Fisiologia; Profa. Fran Goulart da Silva; 7 lâminas).
# Ordem = slides. AnKing (seções First Aid de secreção pancreática, bile, secretina, CCK e resinas, decididas nota a nota) → NEBLI vivo → autoral SÓ para lacuna provada.
import json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, acervo

PIPELINE_VERSAO = 19
SECOES_MOTIVO = ""
SECOES_DA_AULA = [l for l in (HERE / "busca" / "secoes-da-aula.txt").read_text(encoding="utf-8").split() if l]
AUTORAL_EXCECAO = "Aula de mecanismo (CFTR, troca Cl−/HCO3−, vacúolo ácido, FXR/FGF19, transportadores da êntero-hepática): o AnKing tem fatos soltos sem esses elos; cada autoral prova lacuna nos três caminhos e está no mapa"
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc08-fi12-20261112a"
SHORT = "fi12"
LESSON = "2026-uc08-fisiologia-12-funcao-hepatobiliar"
DECK = "NEBLI::UC08::P2::Fisiologia::Função hepatobiliar e secreção pancreática"
CRITERIOS = "MEMORY.md + FEEDBACKS até F-20261112-CLAUDE-04 + pipeline v19 + MODELOS-AUTORAL, 12/11/2026"
_IMGS = ("duodeno", "acinar", "enzimas", "ductal", "fases", "bile", "entero-hepatica")
MEDIA = {f"fi12-{n}.png": f"img/fi12-{n}.png" for n in _IMGS}
IMG = lambda n: f'<br><br><img src="fi12-{n}.png" style="width:100%;max-width:850px;height:auto">'
BUSCA = ("Três caminhos (12/11): seções First Aid de secreção pancreática, bile, secretina, CCK e resinas de ácido biliar (busca/secoes), Bootcamp, B&B e Pathoma de pâncreas exócrino e bile lidos como apoio; "
         "palavra-chave em AnKing e Referências Externas (busca/anking.txt); significado em todos os acervos e NEBLI vivo (busca/semantica.jsonl). ")
A_, B_, C_, D_, E_, F_, G_, H_, I_ = ("A-duodeno", "B-acinar", "C-ductal", "D-fases", "E-autodigestao", "F-bile-sintese", "G-bile-vesicula", "H-entero-hepatica", "I-sequestrante")


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    return acervo(nid, cod, bloco, alvo, slide, motivo, lesson=LESSON, run_id=RUN_ID, **kw)


def F(loc, trecho):
    return [{"localizador": loc, "trecho": trecho}]


FORA_DO_RECORTE = []
EXCLUIDOS = [
 (1472672275670, "nomes da classe das resinas (colestiramina, colestipol, colesevelam): farmacologia da UC19, não processo da aula (F-20261112-CLAUDE-06)"),
 (1472673114787, "resinas aumentando a HMG-CoA redutase: farmacologia das resinas (UC19); o exercício pergunta a síntese de ácido biliar e a colesterolemia, já em k-sequestrante e 1472673121602"),
 (1791014717050, "outro assunto: secretina estimulando o pepsinogênio na célula principal, aula Secreção gástrica"),
 (1791780607096, "outro assunto: microbiota estimulando a produção de colipase, aula de microbiota"),
 (1791780607423, "outro assunto: microbiota no metabolismo de gluconato e ácidos biliares, aula de microbiota; os secundários entram por k-secundarios"),
 (1482115275376, "Na+ e K+ semelhantes ao plasma: a isotonia e a troca Cl−/HCO3− já entram por 1482115280312, 1482115284201 e 1482115290110"),
 (1671847140277, "outro assunto: inibidor de bomba de prótons e absorção de gordura, farmacologia gástrica"),
 (1482115345843, "outro assunto: bilirrubina como pigmento; o metabolismo da bilirrubina não é ensinado nas lâminas (só 0,3% da composição)"),
 (1482115403409, "função antimicrobiana da bile por ruptura de membrana: não está na aula nem no Aires desta seção"),
 (1521596607286, "outro assunto: excreção biliar de cobre (doença de Wilson)"),
 (1482115566901, "outro assunto: reesterificação no enterócito, aula Digestão e absorção dos nutrientes"),
 (1482115570847, "outro assunto: quilomícrons no enterócito, aula Digestão e absorção dos nutrientes"),
 (1482115575316, "outro assunto: quilomícrons nos lácteos, aula Digestão e absorção dos nutrientes"),
 (1482115579210, "outro assunto: quilomícrons pelo ducto torácico, aula Digestão e absorção dos nutrientes"),
 (1462327862046, "outro assunto: teste da secretina no Zollinger-Ellison, clínica de gastrinoma"),
 (1482021903019, "outro assunto: secretina inibindo o ácido gástrico e contraindo o piloro, aula Secreção gástrica"),
 (1482021853417, "outro assunto: CCK retardando o esvaziamento gástrico, aula de motilidade"),
 (1482021867244, "subtipo de receptor CCK-A: o mensageiro Ca2+ do CCK-A entra por 1482115337224; o nome do subtipo não ensina o princípio"),
 (1482021870350, "outro assunto: CCK-B com gastrina na célula parietal, aula Secreção gástrica"),
 (1482021878472, "fragmento heptapeptídico C-terminal da CCK: estrutura do peptídeo, não ensina a secreção"),
 (1472673133425, "efeito das resinas sobre o HDL: farmacologia clínica, a aula pergunta só síntese de ácido biliar e colesterolemia"),
 (1472673137003, "indicação clínica das resinas: farmacologia clínica (UC19)"),
 (1472673140490, "efeito das resinas sobre triglicerídeos: farmacologia clínica (UC19)"),
 (1472673161686, "efeitos adversos gastrointestinais das resinas: farmacologia clínica (UC19)"),
 (1472673178024, "intervalo entre resina e estatina: interação medicamentosa (UC19)"),
 (1482978436457, "outro assunto: fibratos e cálculos de colesterol"),
]

CARDS = [
 # ---------- Lâmina 2: resposta do duodeno ao quimo ----------
 K(1482021911657, "V-pilar", A_, "Secretina liberada por H+ e ácidos graxos", 2, "lâmina 2; Aires p.930"),
 K(1482021883479, "A-aula", A_, "Secretina vem das células S", 2, "lâmina 2; Armando"),
 K(1482021864452, "V-pilar", A_, "CCK liberada por ácidos graxos e aminoácidos", 2, "lâmina 2; Aires p.932"),
 K(1482021827543, "A-aula", A_, "CCK vem das células I", 2, "lâmina 2; Armando"),
 sh(1790999836655, "azul", A_, "Estímulos de liberação dos hormônios GI", 2, "organizador vivo da Secreção gástrica: gastrina, secretina e CCK pelo estímulo; associado sem repetir"),
 au("k-alcalinizar", "In the <b>duodenum</b>, pancreatic and biliary {{c1::bicarbonate}} neutralizes the acid chyme so that pancreatic enzymes can work",
    "V-pilar", A_, "Alcalinizar o quimo para digerir", 2, "lâmina 2; Aires p.930", motivacao="m4",
    fontes=F("lâmina 2", "ALCALINIZAÇÃO DO QUIMO E DIGESTÃO MACRONUTRIENTES"), imagem="fi12-duodeno.png",
    extra="Secretin and CCK reach the pancreas and liver through the blood, not the ducts.<br>Pancreatic enzymes work best near pH 8, and lipase is inactivated by acid." + IMG("duodeno")),
 K(1482359635387, "A-aula", A_, "Insuficiência pancreática baixa o pH duodenal", 2, "lâmina 2: alcalinização do quimo; Aires p.930"),
 K(1482115547887, "A-aula", A_, "Lipase inativada por pH duodenal baixo", 2, "lâmina 2: alcalinizar permite digerir; Aires p.931"),
 # ---------- Lâmina 3: célula acinar ----------
 K(1482115296382, "V-pilar", B_, "Componente enzimático pelas células acinares", 3, "lâmina 3"),
 K(1482115334134, "V-pilar", B_, "CCK estimula o componente enzimático", 3, "lâmina 3; Aires p.932"),
 K(1482115337224, "A-aula", B_, "CCK-A usa IP3/Ca2+", 3, "lâmina 3: Ca2+ na célula acinar; Aires p.927"),
 K(1482021831523, "A-aula", B_, "CCK aumenta enzimas pancreáticas", 3, "lâmina 3"),
 K(1482115420919, "A-aula", B_, "α-amilase hidrolisa ligações 1,4 do amido", 3, "lâmina 3: enzimas glicídicas; Aires p.931"),
 K(1482115442644, "A-aula", B_, "Amilase sai ativa", 3, "lâmina 3: α-amilase (ativa)"),
 K(1482115541696, "V-pilar", B_, "Lipase digere gordura no delgado", 3, "lâmina 3: enzimas lipolíticas"),
 au("k-colipase", "<b>Pancreatic lipase</b> works on dietary fat only with {{c1::colipase}}, a cofactor that anchors it to droplets coated by bile salts",
    "A-aula", B_, "Colipase ancora a lipase", 3, "lâmina 3; Aires p.931", motivacao="m8",
    fontes=F("lâmina 3", "Pró-colipase (inativa)"), sem_imagem="relação molecular sem figura na aula que mostre a colipase",
    extra="Bile salts coat the droplet and would push lipase away.<br>Colipase is secreted as procolipase and activated by trypsin."),
 au("k-endo-exo", "Among the <b>pancreatic proteases</b>, trypsin, chymotrypsin and elastase are <u>endopeptidases</u>, and the only <u>exopeptidase</u>, which removes amino acids from the end of the chain, is {{c1::carboxypeptidase}}",
    "A-aula", B_, "Endopeptidases × exopeptidase", 3, "lâmina 3; Aires p.931", motivacao="m9",
    fontes=F("lâmina 3", "Pró-carboxipeptidase – exopeptidase (inativa)"), imagem="fi12-enzimas.png",
    extra="Endopeptidases make peptides; only the exopeptidase frees single amino acids.<br>Brush-border peptidases finish the job." + IMG("enzimas")),
 # ---------- Lâmina 3: célula ductal ----------
 K(1482115305907, "V-pilar", C_, "Componente aquoso pelos ductos e centroacinares", 3, "lâmina 3"),
 K(1482115326502, "V-pilar", C_, "Secretina estimula o componente aquoso (HCO3−)", 3, "lâmina 3; Aires p.929"),
 K(1482115329490, "A-aula", C_, "Secretina usa cAMP", 3, "lâmina 3; Aires p.929"),
 K(1482021886990, "A-aula", C_, "Secretina aumenta o HCO3− pancreático", 3, "lâmina 2–3"),
 K(1482115316095, "A-aula", C_, "Ductos secretam HCO3−", 3, "lâmina 3"),
 K(1482115311272, "A-aula", C_, "Ductos absorvem Cl−", 3, "lâmina 3: troca Cl−/HCO3−"),
 au("k-secretina-camp-cftr", "In <b>pancreatic duct cells</b>, secretin raises cAMP and opens the {{c1::CFTR}} chloride channel, and the Cl− that leaves is swapped back for HCO3− by an apical exchanger",
    "V-pilar", C_, "Secretina → cAMP → CFTR → troca Cl−/HCO3−", 3, "lâmina 3; Aires p.929", motivacao="m10",
    fontes=F("lâmina 3", "Canal CFTR"), imagem="fi12-ductal.png",
    extra="CFTR is the cystic fibrosis transmembrane conductance regulator.<br>Without Cl− in the lumen the exchanger stops, so bicarbonate secretion falls (cystic fibrosis)." + IMG("ductal")),
 au("k-anidrase-ductal", "<b>Pancreatic duct cells</b> make the bicarbonate they secrete from CO2 and water with {{c1::carbonic anhydrase}}, sending the H+ to the blood",
    "A-aula", C_, "Anidrase carbônica forma o HCO3− no ducto", 3, "lâmina 3; Aires p.928", motivacao="m12",
    fontes=F("lâmina 3", "H2O + CO2 ⇄ HCO3− + H+ (AC)"), sem_imagem="a figura da célula ductal está em k-secretina-camp-cftr",
    extra="The same enzyme makes acid in the parietal cell, but there the H+ goes to the lumen.<br>Here the H+ goes to the blood, the mirror image."),
 au("k-na-h-ductal", "In <b>pancreatic duct cells</b>, the H+ made by carbonic anhydrase leaves to the blood through an {{c1::Na+/H+}} exchanger, powered by the low intracellular Na+ that the <u>Na+/K+ ATPase</u> maintains",
    "A-aula", C_, "Saída do H+ e entrada do Cl− no ducto", 3, "lâmina 3; apostila Aula 7 p.28; Aires p.928", motivacao="m13",
    fontes=F("apostila Aula 7 p.28", "trocador H+/Na+"), imagem="fi12-ductal.png",
    extra="The same Na+ gradient lets a Na+/K+/2Cl− cotransporter bring in the Cl− that leaves through CFTR." + IMG("ductal")),
 au("k-na-agua-paracelular", "As bicarbonate makes the <b>pancreatic duct</b> lumen <u>negative</u>, Na+ and water follow it into the lumen by the {{c1::paracellular}} pathway",
    "A-aula", C_, "Na+ e água pela via paracelular", 3, "lâmina 3; Aires p.929", motivacao="m14",
    fontes=F("lâmina 3", "Na+ / H2O entre as células (setas + e −)"), sem_imagem="a figura da célula ductal está em k-secretina-camp-cftr",
    extra="Water follows the salt, which is why the juice stays isotonic.<br>This is how 1.5 L of juice comes from a small gland."),
 K(1482115280312, "A-aula", C_, "Secreção isotônica em qualquer fluxo", 3, "lâmina 3: isotônica e alcalina, 1,5 L/dia"),
 K(1482115284201, "R-detalhe", C_, "Fluxo baixo: Cl− alto", 3, "Aires p.930: composição depende do fluxo"),
 K(1482115290110, "A-aula", C_, "Fluxo alto: HCO3− alto", 3, "Aires p.930"),
 K(1474670595105, "A-aula", C_, "Fibrose cística: insuficiência pancreática", 3, "Aires p.934: CFTR defeituoso no ducto"),
 # ---------- Lâmina 3: fases ----------
 au("k-fases-pancreas", ORG("<b>Pancreatic secretion</b> by phase of the meal:<br><br>- <b>cephalic</b> (vagal reflexes before food arrives): {{c1::10}}%<br>- <b>gastric</b> (stomach distension): {{c1::10}}%<br>- <b>intestinal</b> (chyme releasing secretin and CCK): {{c1::80}}%"),
    "V-pilar", D_, "Fases cefálica, gástrica e intestinal", 3, "lâmina 3; Aires p.932–933", motivacao="m17", organizador=True,
    organizacao_fonte="fontes/slides.txt", organizacao_trecho="FASES\nCEFÁLICA – GÁSTRICA - INTESTINAL\n10%\n10%\n80%",
    fontes=F("lâmina 3", "FASES CEFÁLICA – GÁSTRICA - INTESTINAL 10% 10% 80%"), imagem="fi12-fases.png",
    extra="The cephalic phase releases mostly enzymes, through acetylcholine on acinar cells.<br>The intestinal phase dominates because the chyme itself triggers the hormones." + IMG("fases")),
 K(1482021861281, "A-aula", D_, "CCK potencializa a secretina", 3, "Aires p.933: potencialização"),
 # ---------- Lâmina 4: autodigestão ----------
 K(1482115500165, "V-pilar", E_, "Proteases saem inativas (zimogênios)", 4, "lâmina 4 (exercício); lâmina 3"),
 sh(1792659601722, "azul", E_, "Grânulos de zimogênio no polo apical", 4, "F-20261110-CLAUDE-03: suspenso em outra aula (embriologia/histologia), vem dessuspenso para Davi reavaliar; grânulos de zimogênio protegem contra a autodigestão", reavaliar=True),
 au("k-inibidor-tripsina", "<b>Acinar cells</b> keep an inhibitor of {{c1::trypsin}}, the enzyme that activates the other zymogens, inside their zymogen granules to block <u>premature</u> activation",
    "V-prova", E_, "Inibidor de tripsina protege o pâncreas", 4, "lâminas 3–4 (exercício); Aires p.932, 935", motivacao="m21",
    fontes=F("lâmina 3", "INIBIDOR DE TRIPSINA"), sem_imagem="a lista de enzimas com o inibidor está em k-endo-exo",
    extra="It blocks only 10 to 20% of the trypsin, enough for a small leak.<br>A mutated inhibitor (SPINK1) predisposes to pancreatitis."),
 au("k-h-atpase", "In <b>acinar cells</b>, an H+ ATPase pumps protons into the condensing vacuoles, and their {{c1::low pH}} keeps the stored proteases <u>inactive</u>",
    "A-aula", E_, "Vacúolo ácido protege contra a autodigestão", 4, "lâmina 3; exercício da lâmina 4; Aires p.936", motivacao="m25",
    fontes=F("lâmina 3", "H+ ATPase"), imagem="fi12-acinar.png",
    extra="Zymogens in impermeable granules, the trypsin inhibitor and acidic vacuoles all keep the proteases inactive until the duodenum.<br>The slide marks this pump as H+ ATPase (1)." + IMG("acinar")),
 K(1482115492876, "V-pilar", E_, "Enteropeptidase ativa o tripsinogênio", 4, "lâmina 4 (exercício); Aires p.931"),
 K(1482115490061, "A-aula", E_, "Primeiro passo: tripsinogênio → tripsina", 4, "Aires p.931"),
 K(1482115504921, "V-pilar", E_, "Tripsina ativa todas as pró-enzimas", 4, "lâmina 4; Aires p.931"),
 K(1482115509710, "R-detalhe", E_, "Quimotripsinogênio ativado pela tripsina", 4, "lâmina 3"),
 K(1482115513922, "R-detalhe", E_, "Pró-elastase ativada pela tripsina", 4, "lâmina 3"),
 K(1482115518484, "R-detalhe", E_, "Pró-carboxipeptidase ativada pela tripsina", 4, "lâmina 3"),
 K(1482115525140, "A-aula", E_, "Tripsina ativa mais tripsinogênio", 4, "Aires p.931: autocatálise"),
 K(1482971291518, "V-prova", E_, "Pancreatite: tripsinogênio ativado precocemente", 4, "lâmina 4: pancreatite; Aires p.934"),
 # ---------- Lâmina 6: bile ----------
 K(1482115342571, "A-aula", F_, "Composição da bile", 6, "lâmina 6: composição"),
 K(1482115360476, "R-detalhe", F_, "O fígado sintetiza a bile", 6, "lâmina 6"),
 K(1482115388869, "V-pilar", F_, "7α-hidroxilase é o passo limitante", 6, "lâmina 6: CYP7A1; Ninja Nerd"),
 K(1472673075971, "A-aula", F_, "Ácidos biliares derivam do colesterol", 6, "lâmina 6; lâmina 7 (exercício)"),
 au("k-primarios", "From cholesterol, the <b>liver</b> makes the two primary bile acids, {{c1::cholic}} acid and {{c1::chenodeoxycholic}} acid",
    "A-aula", F_, "Ácidos biliares primários", 6, "lâmina 6; Aires p.940", motivacao="m28",
    fontes=F("lâmina 6", "Ácido cólico / Ácido quenodesoxicólico"), sem_imagem="dois nomes; a lâmina 6 inteira está no organizador da circulação êntero-hepática",
    extra="Both come from the 7α-hydroxylase (CYP7A1) pathway.<br>Cholic acid has three OH groups, chenodeoxycholic acid two."),
 K(1482115348463, "A-aula", F_, "Conjugação com glicina ou taurina", 6, "lâmina 6: TAURINA/GLICINA"),
 K(1482115351278, "A-aula", F_, "Conjugar aumenta a solubilidade", 6, "Aires p.940–941"),
 K(1482115357618, "A-aula", F_, "Anfipáticos emulsificam lipídios", 6, "Aires p.935, 941"),
 K(1482115554891, "V-pilar", F_, "Micelas solubilizam produtos da digestão lipídica", 6, "Aires p.941"),
 K(1482115562039, "A-aula", F_, "Micelas levam lipídios à borda em escova", 6, "Aires p.935"),
 K(1482115393714, "V-pilar", F_, "Bile ajuda a digerir e absorver lipídios", 6, "lâmina 2: digestão de macronutrientes"),
 K(1482115395969, "A-aula", F_, "Bile excreta colesterol", 6, "lâmina 7 (exercício): colesterolemia"),
 au("k-secundarios", "In the <b>colon</b>, bacteria remove a hydroxyl group from the two primary bile acids and form the secondary bile acids {{c1::deoxycholic}} acid and {{c1::lithocholic}} acid",
    "A-aula", F_, "Ácidos biliares secundários", 6, "lâmina 6; Ninja Nerd; Aires p.940", motivacao="m31",
    fontes=F("lâmina 6", "CÓLON AB1ario → AB2ario"), sem_imagem="a figura da bile está em k-primarios",
    extra="Cholic acid becomes deoxycholic acid, chenodeoxycholic acid becomes lithocholic acid.<br>Secondary acids are also reabsorbed and join the pool."),
 # ---------- Lâmina 6: vesícula e regulação ----------
 K(1482115362763, "A-aula", G_, "A vesícula armazena e concentra", 6, "lâmina 6: vesícula biliar (50 mL)"),
 au("k-volumes-bile", "<b>Hepatocytes</b> secrete about {{c1::900 mL}} of bile per day, and between meals about half goes to the <b>gallbladder</b>, which holds only about {{c2::50 mL}}",
    "A-aula", G_, "Volumes da bile", 6, "lâmina 6; Aires p.939", motivacao="m36",
    fontes=F("lâmina 6", "900 mL/dia"), sem_imagem="a lâmina 6 inteira está no organizador da circulação êntero-hepática",
    extra="The gallbladder absorbs water and ions, so a large volume is stored in a small space.<br>During digestion about 500 mL a day reaches the duodenum, a mix of gallbladder and liver bile."),
 au("k-vesicula-concentra", "Between meals the <b>gallbladder</b> concentrates bile by absorbing {{c1::water and ions}}, while bile acids and pigments stay behind",
    "A-aula", G_, "Vesícula: isotônica → hipertônica", 6, "lâmina 6; Aires p.943", motivacao="m33",
    fontes=F("lâmina 6", "BILE ISOTÔNICA / BILE HIPERTÔNICA"), sem_imagem="a figura da bile está em k-primarios",
    extra="Stored bile ends up 5 to 10 times more concentrated; the slide calls it hypertonic (Aires: the epithelium absorbs isotonically).<br>Too much cholesterol for the bile salts precipitates as gallstones."),
 K(1482115365440, "V-pilar", G_, "CCK é o principal estímulo da ejeção da bile", 6, "lâmina 6: CCK (colagogo)"),
 K(1482021838448, "A-aula", G_, "CCK contrai a vesícula", 6, "lâmina 6"),
 K(1482021846216, "A-aula", G_, "CCK relaxa o esfíncter de Oddi", 6, "Aires p.942"),
 K(1482021894404, "A-aula", G_, "Secretina aumenta a secreção de bile", 6, "lâmina 6: secretina (colerético)"),
 au("k-colagogo-coleretico", "After a meal, CCK empties the <b>gallbladder</b> in a {{c1::cholagogue}} effect, whereas secretin adds bicarbonate-rich fluid from the <b>bile ducts</b> in a {{c1::choleretic}} effect",
    "A-aula", G_, "Colagogo × colerético", 6, "lâmina 6; Aires p.939", motivacao="m34",
    fontes=F("lâmina 6", "CCK (Colagogo) / SECRETINA (Colerético)"), sem_imagem="a figura da bile está em k-primarios",
    extra="Returning bile salts are also choleretic: they stimulate the liver to secrete more bile.<br>The suffix -agogue means leading out, so a cholagogue pushes bile out of the gallbladder."),
 # ---------- Lâmina 6: circulação êntero-hepática ----------
 K(1472673086434, "V-pilar", H_, "95% dos ácidos biliares voltam ao fígado", 6, "lâmina 6: 95%, circulação êntero-hepática"),
 K(1482115382071, "V-pilar", H_, "Íleo terminal absorve sais biliares", 6, "lâmina 6: ÍLEO"),
 au("k-entero-hepatica", ORG("<b>Bile salt transporters</b> along the enterohepatic circulation:<br><br>- <b>hepatocyte</b> into the canaliculus: {{c1::BSEP}}<br>- <b>ileal lumen</b> into the enterocyte: {{c1::ASBT}}<br>- enterocyte into <b>portal blood</b>: OST-α/β<br>- portal blood back into the <b>hepatocyte</b>: {{c1::NTCP}}"),
    "V-pilar", H_, "Transportadores da circulação êntero-hepática", 6, "lâmina 6; Aires p.938–941", motivacao="m40", organizador=True,
    organizacao_fonte="fontes/slides.txt", organizacao_trecho="CIRCULAÇÃO ENTEROHEPÁTICA\nNTCP\nOATP\nASBT\nOST-α\nOST-β",
    fontes=F("lâmina 6", "NTCP OATP ASBT OST-α OST-β BSEP"), imagem="fi12-bile.png",
    extra="BSEP, bile salt export pump (ATP-driven).<br>ASBT, apical sodium-dependent bile acid transporter.<br>OST-α/β, organic solute transporter.<br>NTCP, Na+-taurocholate cotransporting polypeptide; it and ASBT use the Na+ gradient.<br>OATP also takes bile salts up from portal blood." + IMG("bile")),
 au("k-secundarios-difusao", "In the <b>intestine</b>, bile acids absorbed by <u>simple diffusion</u> are the lipid-soluble {{c1::secondary}} ones, whereas the conjugated {{c1::primary}} ones need the Na+-coupled ASBT",
    "A-aula", H_, "Absorção: difusão (secundários) × ASBT (primários)", 6, "apostila UC08 Aula 7 p.29; lâmina 6", motivacao="m41",
    fontes=F("apostila Aula 7 p.29", "o mecanismo de absorção utilizado é a difusão simples"), sem_imagem="a lâmina 6 inteira está no organizador da circulação êntero-hepática",
    extra="Bacteria deconjugate and dehydroxylate primary acids, so secondary acids are uncharged and cross membranes on their own.<br>Conjugated primary acids stay ionized and depend on the transporter, mostly in the terminal ileum."),
 au("k-fxr-fgf19", "When bile acids reach the <b>ileum</b>, they activate FXR, which releases {{c1::FGF19}} into portal blood to repress bile acid synthesis in the liver",
    "V-pilar", H_, "FXR → FGF19 freia a CYP7A1", 6, "lâmina 6", motivacao="m42",
    fontes=F("lâmina 6", "FXR → FGF19"), sem_imagem="a figura da circulação êntero-hepática está em k-entero-hepatica",
    extra="FXR is the farnesoid X receptor, a bile acid sensor; FGF19 is fibroblast growth factor 19.<br>FGF19 lowers 7α-hydroxylase (CYP7A1), so the liver makes only what is lost.<br>Less bile acid returning means less FGF19 and more synthesis."),
 K(1482115391361, "A-aula", H_, "Sais biliares inibem a 7α-hidroxilase", 6, "lâmina 6; Ninja Nerd"),
 # ---------- Lâmina 7: sequestrante (exercício) ----------
 au("k-sequestrante", "A drug that blocks ileal bile acid reabsorption lowers <b>FGF19</b>, so the liver converts more cholesterol into bile acids and refills its cholesterol by taking up more circulating {{c1::LDL}}, which lowers plasma cholesterol",
    "V-prova", I_, "Exercício: sequestrante, síntese e colesterolemia", 7, "lâmina 7 (exercício)", motivacao="m44",
    fontes=F("lâmina 7", "impede a reabsorção dos sais biliares nos intestinos"), sem_imagem="exercício em texto; a figura da circulação êntero-hepática está em k-entero-hepatica",
    extra="Less bile acid returns, so FXR in the ileum makes less FGF19 and CYP7A1 is released.<br>To make new bile acids the hepatocyte uses its cholesterol and puts more LDL receptors on its surface."),
 K(1472673094113, "V-prova", I_, "Resinas ligam ácidos biliares no lúmen", 7, "lâmina 7 (exercício)"),
 K(1472673105758, "V-prova", I_, "Resinas aumentam a síntese e gastam colesterol hepático", 7, "lâmina 7 (exercício)"),
 K(1472673121602, "V-prova", I_, "Resinas aumentam receptor de LDL", 7, "lâmina 7 (exercício): colesterolemia"),
 K(1472673129980, "A-aula", I_, "Resinas baixam o LDL", 7, "lâmina 7 (exercício)"),
 K(1472673168254, "A-aula", I_, "Resinas causam esteatorreia", 7, "Aires p.943: perda de sais biliares → má absorção de gordura"),
 K(1476583124449, "A-aula", I_, "Vitaminas lipossolúveis dependem de íleo, pâncreas e bile", 7, "Aires p.943"),
]

from nebli.spec_lib import _call as _ac
_FMT = _re.compile(r"(\{\{c\d+::)(.*?)(\}\})", _re.S)
def _limpa(t):
    t = _FMT.sub(lambda m: m.group(1) + _re.sub(r"</?(b|i|u)>", "", m.group(2)) + m.group(3), t)
    return _re.sub(r"(\}\})<(b|i|u)>\s*</\2>", r"\1", t)
_TXT = {
 1482115290110: "At <u>{{c2::high}}</u> flow rates, <b>pancreatic secretions</b> are rich in {{c1::HCO<sub>3</sub><sup>-</sup>}}",
 1482115342571: "<b>Bile</b> solids are mostly {{c1::bile acids}}, then phospholipids, cholesterol and a little bilirubin",
 1482115337224: "Which <u>second messenger</u> is released when <b>cholecystokinin</b> binds CCK<sub>A</sub> receptors on acinar cells?<br><br>{{c1::IP3/Ca2+}}",
 1482115492876: "<b>Trypsinogen</b> is converted to <b>trypsin</b> by {{c1::enteropeptidase}} (enterokinase), a brush-border enzyme on duodenal and jejunal mucosa",
 1472673094113: "{{c1::Bile acid resins}} (e.g., cholestyramine) bind <b>bile acids</b> in the intestinal lumen, <u>preventing</u> absorption and recycling to the liver",
 1472673105758: "<b>Bile acid resins</b> (e.g., cholestyramine) <u>interrupt</u> bile acid recycling and promote synthesis of new bile acids, depleting liver {{c1::cholesterol}} stores",
 1472673168254: "<b>Bile acid resins</b> can lead to {{c1::steatorrhea}}, which may <u>impair</u> the absorption of {{c2::fat-soluble vitamins}} (A, D, E, K)",
}
_ak = [c for c in CARDS if c["kind"] == "text"]
_live = {n["noteId"]: n["fields"].get("Text", {}).get("value", "") for n in _ac("notesInfo", notes=[c["src"] for c in _ak])}
for _c in _ak:
    _ov = _c.setdefault("fields_override", {})
    _n = _ac("notesInfo", notes=[_c["src"]])[0]["fields"]
    for _f in ("Extra",):
        _v = _n.get(_f, {}).get("value", "")
        if "<img" in _v:
            _C1 = _re.compile(r"(?:\s*<br\s*/?>\s*)*(?:<(?:em|span|i|div)[^>]*>\s*)*(?:Photo\s*cr(?:<[^>]*>)*edit|Image\s*cr(?:<[^>]*>)*edit|Image licensed|Image\(s\) licensed|Image\(s\) provided)[\s\S]*?(?=<img|\Z)", _re.I)
            _C2 = _re.compile(r"(?:\s*<br\s*/?>\s*)*<(em|i|span)\b[^>]*>(?:(?!</\1>)[\s\S])*?(?:Wikimedia Commons|Public domain|CC BY)(?:(?!</\1>)[\s\S])*?</\1>", _re.I)
            _v = _C2.sub("", _C1.sub("", _v))
            _v = _re.sub(r'<span[^>]*>(?:(?!</span>).)*?Photo credit:.*?</span>', "", _v, flags=_re.S)
            _v = _re.sub(r'[^<>]*(?:<a[^>]*>[^<]*</a>,?\s*)+<a[^>]*creativecommons[^>]*>[^<]*</a>,?\s*via[^<]*', "", _v)
            _v = _re.sub(r'\swidth="\d+"', "", _v)
            if _c["src"] == 1482115337224:
                _v = _re.sub(r'<img src="f826f724045847ea9be8a5b2c440a5d4\.png"[^>]*>', "", _v)
            _ov[_f] = _re.sub(r"<img(?![^>]*style=)", '<img style="width:100%;max-width:850px;height:auto"', _v)
    if not _ov:
        _c.pop("fields_override")
for c in _ak:
    novo = _TXT.get(c["src"]) or _limpa(_live.get(c["src"], ""))
    if novo and novo != _live.get(c["src"]):
        c.setdefault("fields_override", {})["Text"] = novo

VERSO = {
 "ak1482021911657": "- Acid in the duodenum is the strongest stimulus; it reaches the pancreas through the blood",
 "ak1482021864452": "- Products of fat and protein digestion, not intact food, release CCK",
 "ak1482359635387": "- Without pancreatic bicarbonate the acid chyme is not neutralized",
 "ak1482115547887": "- This is why the pancreas must neutralize the acid before fat can be digested",
 "ak1482115420919": "- It makes maltose and limit dextrins; brush-border enzymes finish the job",
 "ak1482115329490": "- cAMP opens CFTR in the duct cell, which drives bicarbonate secretion",
 "ak1482115311272": "- Cl− is exchanged for HCO3−, so the juice loses chloride as it gains bicarbonate",
 "ak1482115296382": "- CCK and acetylcholine act on these cells through Ca2+",
 "ak1482115305907": "- Secretin acts mainly here, on the extralobular ducts",
 "ak1482115326502": "- Acid chyme releases secretin, which reaches the ducts through the blood",
 "ak1482115334134": "- Fat and protein digestion products release CCK from I cells",
 "ak1482021831523": "- CCK also contracts the gallbladder in the same meal",
 "ak1482115442644": "- Only proteases need activation; amylase and lipase work as soon as they arrive",
 "ak1482115504921": "- One activated trypsin starts a cascade, which is why trypsin inhibitor matters",
 "ak1482115509710": "- Like all proteases, it is activated only in the duodenum",
 "ak1482115513922": "- Elastase digests elastin and other fibrous proteins",
 "ak1482115518484": "- Carboxypeptidase frees single amino acids from the chain end",
 "ak1482115525140": "- Autocatalysis amplifies activation once it starts",
 "ak1482115490061": "- Enteropeptidase on the brush border starts the cascade",
 "ak1482115360476": "- Hepatocytes make about 900 mL of bile a day",
 "ak1472673075971": "- 7α-hydroxylase (CYP7A1) is the first and rate-limiting step",
 "ak1482115348463": "- Conjugation keeps them ionized in the gut, so they stay in the lumen until the ileum",
 "ak1482115351278": "- Ionized bile salts cannot cross the jejunal membrane passively",
 "ak1482115357618": "- One side faces fat and the other faces water, so they coat droplets",
 "ak1482115554891": "- Micelles carry fatty acids across the unstirred water layer",
 "ak1482115562039": "- Bile salts stay in the lumen and are reabsorbed later in the ileum",
 "ak1482115393714": "- Without bile, fat stays in large droplets and much of it ends in the stool",
 "ak1482115395969": "- Bile is the main route to remove cholesterol from the body",
 "ak1482115365440": "- Fat in the duodenum is the strongest stimulus for CCK",
 "ak1482021838448": "- The stored, concentrated bile is ejected during the meal",
 "ak1482021846216": "- Relaxing the sphincter lets bile and pancreatic juice enter the duodenum",
 "ak1482021894404": "- Secretin acts on the bile duct cells, adding bicarbonate-rich fluid (choleretic)",
 "ak1472673094113": "- Bound bile acids are lost in the stool instead of returning to the liver",
 "ak1472673129980": "- More LDL receptors on the hepatocyte clear LDL from the blood",
 "ak1472673168254": "- Fewer bile acids in the lumen means fewer micelles to absorb fat",
 "ak1482021861281": "- CCK alone gives little bicarbonate, but it amplifies the secretin effect",
 "ak1482115284201": "- At low flow little bicarbonate is exchanged, so chloride stays high",
 "ak1482021883479": "- S cells sit in the duodenal and upper jejunal mucosa",
 "ak1482021827543": "- I cells sit in the duodenum and proximal jejunum",
 "ak1482115541696": "- It needs colipase and bile salts to reach fat in droplets",
 "ak1482115492876": "- This keeps protein digestion away from the pancreas itself",
 "ak1482115342571": "- About 67% bile acids, 22% phospholipids, 4% cholesterol, 4.5% protein",
 "ak1482115337224": "- Acetylcholine uses the same Ca2+ pathway on acinar cells",
 "ak1482115280312": "- Ducts add water with the ions, so tonicity matches plasma",
 "ak1482115290110": "- Secretin speeds the duct exchange, so HCO3− rises as Cl− falls",
 "ak1474670595105": "- A defective CFTR in duct cells lowers bicarbonate and water, so thick juice plugs the ducts",
 "ak1482115500165": "- Zymogens sit in granules with an impermeable membrane, so the acinar cell is not digested",
 "ak1482971291518": "- Alcohol or a gallstone in the duct can trigger activation inside the gland",
 "ak1482115388869": "- It drives the classic neutral route, about 75% of synthesis; the acidic alternative route gives about 25%",
 "ak1482115362763": "- About half of the 900 mL made daily goes to the gallbladder first",
 "ak1472673086434": "- The pool recirculates several times a day; only a small fecal loss is replaced by new synthesis",
 "ak1482115382071": "- A Na+-coupled transporter (ASBT) takes them up there",
 "ak1482115391361": "- In humans this feedback works mostly through FGF19 from the ileum",
 "ak1472673105758": "- Without FGF19 feedback the liver keeps converting cholesterol into bile acids",
 "ak1472673121602": "- The cholesterol-depleted hepatocyte takes up more LDL from the blood",
 "ak1476583124449": "- Losing ileal bile salt reabsorption shrinks the pool and leaves fat in the stool",
}
REESCRITA_MOTIVOS = {k: {"Extra": "acrescenta o porquê ligado à aula (lâminas 2–7, Aires), sem mudar a frente AnKing"} for k in VERSO}
_MOT = {"_extra_1482115337224": None, 1482115290110: "a frente mostrava high visível ao lado da lacuna c2 (resposta entregue)", 1482115342571: "a lacuna era Bile, entregue por bile salts na mesma frase; passa a cobrar o componente principal (bile acids) da lâmina 6",
 1482115337224: "lacuna com tags sub/sup contava como 4 palavras; mesmo conteúdo em texto simples e contexto da célula acinar", 1482115492876: "lacuna de 3+ palavras com o sinônimo; o sinônimo sai da lacuna e fica visível",
 1472673094113: "lacuna com o exemplo entre parênteses; o exemplo fica visível fora da lacuna", 1472673105758: "negrito numa oração inteira; destaque reduzido ao sujeito",
 1472673168254: "lacuna c2 com a lista entre parênteses e negrito dentro do cloze; lista visível, sem negrito na lacuna"}
for _c in CARDS:
    if _c["kind"] == "text" and _c.get("fields_override", {}).get("Text"):
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = _MOT.get(_c["src"], "negrito retirado de dentro das lacunas (padrão do MODELOS-AUTORAL C1), conteúdo igual ao AnKing")
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        if c.get("fields_override", {}).get("Extra"):
            c["fields_override"]["Extra"] = VERSO[c["key"]] + "<br><br>" + c["fields_override"]["Extra"]
        else:
            c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
finalizar(CARDS, HERE, BUSCA)
DUPLICACAO = {"k-inibidor-tripsina": "ganho: o inibidor guardado nos grânulos bloqueia a tripsina ativada antes da hora (exercício da lâmina 4); os AnKing com resposta trypsin cobram quem ativa as pró-enzimas", "ak1482115326502": "ganho: componente aquoso estimulado pela secretina (lâmina 3, ducto); a cópia viva 1482021886990 cobra a função da secretina sobre o HCO3−, mesma resposta em outro alvo", "ak1482115290110": "ganho: fluxo alto dá HCO3− alto; 1482115284201 cobra o lado do Cl− em fluxo baixo, o par do mesmo gráfico com lacunas diferentes", "ak1472673129980": "ganho: efeito clínico das resinas sobre o LDL plasmático; k-sequestrante cobra o elo FGF19 → síntese → captação de LDL do exercício", "ak1482115395969": "ganho: a bile como via de excreção do colesterol (exercício da lâmina 7); 1472673075971 cobra a origem dos ácidos biliares e 1472673105758 o esgotamento pelas resinas", "ak1472673105758": "ganho: resinas esgotam o colesterol hepático ao forçar nova síntese (exercício da lâmina 7), relação diferente da origem (1472673075971)",}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "fi12-duodeno.png": "lâmina 2: duodeno com quimo, secretina e CCK pela circulação, suco pancreático e biliar",
 "fi12-acinar.png": "lâmina 3: célula acinar com receptores de CCK e ACh, Ca2+ e grânulos",
 "fi12-enzimas.png": "lâmina 3: lista de enzimas glicídicas, lipolíticas e proteolíticas, ativas e inativas, e o inibidor de tripsina",
 "fi12-ductal.png": "lâmina 3: célula ductal com anidrase carbônica, CFTR, trocador Cl−/HCO3− e Na+/K+-ATPase",
 "fi12-fases.png": "lâmina 3: secreção pancreática isotônica e alcalina e as fases 10/10/80",
 "fi12-bile.png": "lâmina 6: fígado, vesícula e intestino com composição, CYP7A1, BSEP, transportadores e FXR/FGF19",
 "fi12-entero-hepatica.png": "lâmina 6 (recorte): circulação êntero-hepática do colédoco ao íleo, com ASBT, OST-α/β, FXR→FGF19 e NTCP/OATP",
}
REVISAO = {}
ESCOPO = {"objetivo": "Secreção pancreática (ácino e ducto, fases, proteção contra autodigestão) e secreção biliar (síntese, vesícula, circulação êntero-hepática e seu freio), com o sequestrante de sais biliares",
          "centrais": [("pilares", *[c["key"] for c in CARDS if str(c.get("motivo", "")).startswith("V-")])],
          "exemplos": [], "outras_aulas": ["Secreção gástrica", "Digestão e absorção dos nutrientes", "Anatomia 11 Fígado, pâncreas e vias biliares"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))

REESCRITA_MOTIVOS.setdefault("ak1482115337224", {})["Extra"] = "retirada a figura da célula parietal gástrica (outra aula); fica só a figura da regulação da secreção pancreática, que mostra o alvo"

for _c in CARDS:
    if _c["key"] == "ak1472673168254":
        _c.setdefault("fields_override", {})["Extra"] = "- Fewer bile acids in the lumen means fewer micelles to absorb fat"
        _c.pop("extra_add", None)
REESCRITA_MOTIVOS.setdefault("ak1472673168254", {})["Extra"] = "Extra original trazia varfarina (Step 2, outra aula); fica só o porquê ligado à aula"
for _c in CARDS:
    if _c.get("kind") == "compartilhado" or str(_c.get("key", "")).startswith("sh-"):
        for _f in ("Text", "Extra", "Front", "Back"):
            REESCRITA_MOTIVOS.setdefault(_c["key"], {}).setdefault(_f, "cópia NEBLI viva associada de outra aula; a diferença para o AnKing vem da edição feita na aula de origem (tradução, negrito ou verso) e não foi alterada nesta corrida")
for _c in CARDS:
    if _c["key"] == "ak1482115326502":
        _c.setdefault("fields_override", {})["Extra"] = "- Acid chyme releases secretin, which reaches the ducts through the blood<br>- The enzymatic component is driven mainly by cholecystokinin (CCK)"
        _c.pop("extra_add", None)
REESCRITA_MOTIVOS.setdefault("ak1482115326502", {})["Extra"] = "o Extra original dizia que pH alto mantém os zimogênios inativos, o contrário da aula (vacúolo ácido, lâmina 3 e apostila p.28); fica o porquê da secretina e a linha da CCK"
