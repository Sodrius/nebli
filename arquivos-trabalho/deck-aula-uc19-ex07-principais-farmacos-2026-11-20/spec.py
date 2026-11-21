# Especificação — UC19 07 Extra: principais fármacos, mecanismos de ação (UC19 P1, Farmacologia; extra do PLANO-FARMACO).
# Base de lâminas: "Farmacodinâmica - slides (prova 1)" (35 p.); fármacos citados nas aulas 01-06, apostila, banco e Rang.
# Destino único do mecanismo: cards das aulas 01-04 e da UC03 que já cobram o mecanismo entram por associação (sh).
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
RUN_ID = "uc19-ex07-20261121a"
SHORT = "u19ex07"
LESSON = "2026-uc19-farmacologia-07-principais-farmacos"
DECK = "NEBLI::UC19::P1::Farmacologia::07 Extra Principais fármacos: mecanismos de ação"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (Partes F e G) + GUIA-4 + pipeline v20 + PLANO-FARMACO, 21/11/2026"
MEDIA = {}
PT = lambda s: f"<br><br><b>Em português</b>: {s}"
BUSCA = ("Três caminhos (21/11, depois de congelar a lista): seções do AnKing por fármaco/classe (busca/secoes), palavra-chave por "
         "mecanismo no AnKing sem Only_Step_2 (busca/anking.txt) e significado em todos os acervos com NEBLI vivo (busca/semantica.jsonl); "
         "cópias vivas das aulas UC19 01-04 e da UC03 (antibióticos, hemostasia) associadas. ")
LAC = "busquei nos três caminhos (seções, palavra-chave e significado, incluindo NEBLI vivo): "
EXCLUIDOS = []
FORA_DO_RECORTE = []
B = {k: k for k in ("B1", "B2", "B3", "B4", "B5", "B6")}

CARDS = [
 # ── B1 Receptores
 au("c-agonistas", ORG("Which <b>agonist type</b> each opioid or antihistamine is:<br><br><u>Morphine</u>: {{c1::full}}<br><u>Buprenorphine</u>: {{c1::partial}}<br><u>Loratadine</u>: {{c2::inverse}}<br><u>Oliceridine</u>: {{c2::biased}}"),
    "A-aula", B["B1"], "Um fármaco de cada tipo de agonismo", 21, "lâmina 21 (resumo de agonismo)",
    extra="Partial: submaximal effect, so it can block a full agonist<br>Inverse: lowers a receptor's constitutive activity<br>Biased: favors the G-protein path over β-arrestin" + PT("pleno, parcial, inverso, tendencioso"),
    itens=["D01", "D02", "D03"], lacuna=LAC + "o AnKing tem cada fármaco solto (associados abaixo), não o eixo tipo de agonista"),
 sh(1794499369684, "azul", B["B1"], "Buprenorfina agonista μ parcial (aula 01)", 21, "lâmina 21", itens=["D01", "Q-fd37"]),
 sh(1794499369335, "azul", B["B1"], "Agonista parcial precipita abstinência (aula 01)", 21, "lâmina 21; orientadora FD 37", itens=["D01", "Q-fd37"]),
 sh(1794499373183, "azul", B["B1"], "Naloxona antagonista μ (aula 01)", 21, "lâmina 21", itens=["D01"]),
 ak("ak-loratadina", 1474571788333, "A-step", B["B1"], "Loratadina anti-H1 de 2ª geração", 21, "lâmina 21", itens=["D03"]),
 au("c-propranolol", "<b>Propranolol</b> blocks <u>both</u> β1 and β2 receptors competitively, so it is {{c1::nonselective}} and a high catecholamine level can overcome it",
    "A-aula", B["B1"], "Propranolol antagonista β competitivo não seletivo", 29, "lâmina 29; orientadora FD 36",
    extra="James Black designed it rationally from the β agonist isoproterenol<br>Blocking β2 can narrow the airways" + PT("não seletivo"),
    itens=["D04", "Q-fd36"], lacuna=LAC + "o AnKing cobra o propranolol por indicações (tireotoxicose, tremor), não pelo mecanismo"),
 ak("ak-isoproterenol", 1477011748932, "A-step", B["B1"], "Isoproterenol agonista β1 e β2", 29, "lâmina 29", itens=["D04"]),
 sh(1795172567740, "azul", B["B3"], "Zanamivir inibe a neuraminidase (aula 04)", 36, "lâmina 36", itens=["D31"]),
 sh(1794499376283, "azul", B["B1"], "Atropina antagonista competitivo muscarínico (aula 01)", 25, "lâmina 25", itens=["D05"]),
 ak("ak-antimuscarinico", 1476919620070, "A-step", B["B1"], "Classe da atropina", 25, "lâmina 25", itens=["D05"]),
 ak("ak-h2", 1461615646774, "A-step", B["B1"], "Cimetidina e ranitidina antagonistas H2", 28, "banco p. 28 q5", itens=["D06"]),
 ak("ak-cimetidina", 1461616635772, "A-step", B["B1"], "Cimetidina inibe o CYP450", 28, "slides de FC p. 13", itens=["D06"]),
 sh(1794499366412, "azul", B["B1"], "Benzodiazepínicos no sítio alostérico do GABA-A (aula 01)", 27, "lâmina 27", itens=["D07"]),
 sh(1794499366660, "azul", B["B1"], "Benzodiazepínicos aumentam a frequência de abertura (aula 01)", 27, "lâmina 27", itens=["D07"]),
 ak("ak-barbiturico", 1484778153479, "A-step", B["B1"], "Barbitúricos aumentam a duração de abertura", 27, "lâmina 26-27", itens=["D07"]),
 sh(1794499372481, "azul", B["B1"], "Bloqueadores não despolarizantes antagonistas nicotínicos (aula 01)", 9, "lâmina 9", itens=["D08"]),
 ak("ak-tubocurarina", 1485382373819, "R-detalhe", B["B1"], "Tubocurarina não despolarizante", 9, "lâmina 9 (curare)", itens=["D08"]),
 # ── B2 Canais
 ak("ak-lidocaina", 1472000064700, "A-step", B["B2"], "Lidocaína é classe IB", 11, "lâmina 11; orientadora FD 13", itens=["D10", "Q-fd13"]),
 ak("ak-arb", 1474686517153, "A-step", B["B1"], "ARBs bloqueiam o AT1", 29, "slides de FC p. 17", itens=["D09"]),
 ak("ak-fenitoina-na", 1485127348698, "A-step", B["B2"], "Fenitoína bloqueia canais de Na⁺", 11, "lâmina 11; orientadora FD 13", itens=["D10", "Q-fd13"]),
 ak("ak-classe1-estado", 1471999865945, "A-step", B["B2"], "Classe I liga o canal aberto ou inativado", 11, "lâmina 11", itens=["D10"]),
 ak("ak-classe4-l", 1472261858159, "A-step", B["B2"], "Não di-hidropiridínicos: canal de Ca²⁺ tipo L do coração", 67, "Clearance II p. 20", itens=["D11"]),
 ak("ak-dhp", 1472502461817, "A-step", B["B2"], "Di-hidropiridinas: canal L do músculo liso", 67, "lâmina 67", itens=["D36"]),
 ak("ak-gabapentina", 1485127537767, "R-detalhe", B["B2"], "Gabapentina bloqueia canais de Ca²⁺", 67, "lâmina 67", itens=["D36"]),
 sh(1791054014146, "azul", B["B2"], "Sulfonilureias fecham o canal de K⁺-ATP da célula β (UC03)", 67, "lâmina 67", itens=["D36"]),
 ak("ak-amilorida", 1475803118764, "R-detalhe", B["B2"], "Amilorida bloqueia o ENaC", 67, "lâmina 67", itens=["D36"]),
 ak("ak-ttx", 1490137861396, "R-detalhe", B["B2"], "Tetrodotoxina bloqueia canais de Na⁺", 67, "lâmina 67", itens=["D36"], duplicacao_ok="ganho: toxina natural no mesmo canal da fenitoína, exemplo de bloqueador da lâmina 67"),
 sh(1794499375684, "azul", B["B2"], "Anestésicos locais bloqueiam canais de Na⁺ (aula 01)", 67, "lâminas 67-69", itens=["D10", "D36"]),
 ak("ak-ndhp", 1472502520244, "A-step", B["B2"], "Verapamil (não di-hidropiridínico) reduz a contratilidade", 11, "slides de FC p. 30", itens=["D11"]),
 # ── B3 Enzimas
 sh(1791743345958, "verde", B["B3"], "Aspirina inibidor irreversível da COX (aula 01)", 25, "lâmina 25", itens=["D12"]),
 sh(1791743346085, "azul", B["B3"], "Aspirina acetila a COX (aula 01)", 25, "lâmina 25", itens=["D12"]),
 au("c-aspirina-plaqueta", "Low-dose <b>aspirin</b> acetylates platelet COX-1 for good, and platelets <u>cannot make new protein</u>, so thromboxane returns only after about {{c1::7 to 10}} days",
    "A-aula", B["B3"], "Aspirina dura a vida da plaqueta", 26, "Rang cap. 24",
    extra="Nucleated cells resynthesize COX, so the platelet effect outlasts the drug in plasma" + PT("7 a 10 dias"),
    itens=["R3", "D12"], lacuna=LAC + "o AnKing cobra a acetilação (associado), não a duração na plaqueta"),
 ak("ak-paracetamol", 1488855134152, "A-step", B["B3"], "Paracetamol inibe a COX de forma reversível", 31, "lâmina 31", itens=["D13"]),
 sh(1794499371785, "azul", B["B3"], "Inibidores de bomba de prótons irreversíveis (aula 01)", 25, "lâmina 25", itens=["D12"]),
 sh(1794499372232, "azul", B["B3"], "iMAO irreversíveis (aula 01)", 25, "lâmina 25", itens=["D12"]),
 sh(1791000314251, "verde", B["B3"], "Varfarina inibe a epóxido redutase (UC03)", 26, "lâmina 26", itens=["D14", "R2"]),
 ak("ak-varfarina-gama", 1488765231664, "A-step", B["B3"], "Varfarina impede a γ-carboxilação dos fatores II, VII, IX, X", 26, "Rang cap. 24", itens=["D14", "R2"]),
 ak("ak-varfarina-lenta", 1488765310513, "A-step", B["B3"], "Varfarina tem início lento (dias)", 26, "Rang cap. 24", itens=["R2"]),
 ak("ak-fator7", 1488765233649, "A-step", B["B3"], "Fator VII cai primeiro com varfarina", 26, "Rang cap. 24", itens=["R2"]),
 sh(1794499373940, "azul", B["B3"], "Barbitúricos induzem o CYP (aula 01)", 26, "lâmina 26; orientadora FD 39", itens=["D14", "Q-fd39"]),
 sh(1794508489258, "azul", B["B3"], "Indutor aumenta a síntese do CYP (aula 02)", 26, "orientadora FD 39", itens=["D14", "Q-fd39"]),
 sh(1794499363758, "azul", B["B3"], "Nitratos liberam NO (aula 01)", 10, "lâmina 10; orientadora FD 15", itens=["D15", "Q-fd15"]),
 sh(1790999269982, "azul", B["B3"], "NO ativa a guanilato ciclase (UC01)", 10, "lâmina 10", itens=["D15", "Q-fd15"]),
 ak("ak-no-gmpc", 1472747773497, "A-step", B["B3"], "NO aumenta GMPc no músculo liso", 10, "lâmina 10", itens=["D15"]),
 ak("ak-pde5", 1499356681385, "A-step", B["B3"], "Sildenafil inibidor da PDE5", 10, "lâmina 10; orientadora FD 16", itens=["D15", "Q-fd16", "R4"]),
 ak("ak-pde5-nitrato", 1472747945251, "A-step", B["B3"], "PDE5 + nitrato: evitar", 10, "lâmina 10", itens=["D15"]),
 ak("ak-teofilina-pde", 1474580895509, "A-step", B["B3"], "Teofilina inibe fosfodiesterase", 10, "banco p. 49; Rang cap. 3", itens=["D20", "R4"]),
 ak("ak-teofilina-adenosina", 1474580937969, "A-step", B["B3"], "Teofilina bloqueia adenosina", 10, "banco p. 49", itens=["D20"]),
 ak("ak-ieca-tosse", 1474686384532, "A-step", B["B3"], "Tosse seca por bradicinina", 29, "slides de FC p. 17", itens=["D16"]),
 ak("ak-aine-reversivel", 1488854977018, "A-step", B["B3"], "AINEs inibem a COX reversivelmente, exceto aspirina", 54, "banco p. 26", itens=["D13", "D12"]),
 sh(1794499364007, "azul", B["B3"], "Inibidores de PDE5 impedem a degradação do GMPc (aula 01)", 30, "lâmina 30; orientadora FD 16", itens=["D15", "Q-fd16", "R4"]),
 sh(1794530052219, "azul", B["B3"], "Enalapril pró-fármaco éster (aula 03)", 29, "Clearance II p. 29", itens=["D16"]),
 ak("ak-ieca-angii", 1474686246072, "A-step", B["B3"], "IECA reduzem angiotensina II", 29, "Clearance II p. 29", itens=["D16"]),
 sh(1794508493559, "azul", B["B3"], "Carbamazepina induz o CYP (aula 02)", 59, "lâmina 59", itens=["D37"]),
 sh(1794530931594, "azul", B["B3"], "Vasoconstritor no anestésico: antagonismo farmacocinético (aula 01)", 59, "lâmina 59", itens=["D37"]),
 sh(1794508494485, "azul", B["B3"], "Claritromicina e eritromicina inibem o CYP (aula 02)", 32, "Clearance II p. 20", itens=["D18"]),
 sh(1794508492460, "azul", B["B3"], "Clopidogrel pró-fármaco do CYP2C19; omeprazol reduz (aula 02)", 24, "slides de FC p. 24", itens=["D17"]),
 ak("ak-p2y12", 1471899158974, "A-step", B["B3"], "Clopidogrel inibe o receptor P2Y12 (ADP)", 24, "slides de FC p. 24", itens=["D17"]),
 sh(1792170504428, "azul", B["B3"], "Azóis inibem a 14α-desmetilase (UC03)", 32, "slides de FC p. 32", itens=["D18"]),
 sh(1794508492958, "azul", B["B3"], "Inibidores de CYP das tabelas da aula (aula 02)", 32, "slides de FC p. 32", itens=["D18"]),
 ak("ak-rifampicina", 1503259229749, "A-step", B["B3"], "Rifampicina inibe a RNA polimerase bacteriana", 48, "banco p. 48", itens=["D19"]),
 sh(1794508489011, "azul", B["B3"], "Rifampicina induz o CYP (aula 02)", 48, "banco p. 48", itens=["D19"]),
 ak("ak-antraciclina", 1509235247004, "R-detalhe", B["B5"], "Antraciclinas intercalam no DNA", 27, "lâmina 27", itens=["D27"]),
 ak("ak-mtx", 1476496127251, "A-step", B["B5"], "Metotrexato inibe a DHFR", 34, "lâmina 34", itens=["D27"]),
 # ── B4 Transportadores
 ak("ak-digoxina-bomba", 1472487477564, "A-step", B["B4"], "Digoxina inibe a Na⁺/K⁺-ATPase", 16, "lâmina 16", itens=["D21"]),
 ak("ak-digoxina-ca", 1472487509113, "A-step", B["B4"], "Digoxina aumenta Ca²⁺ intracelular", 16, "lâmina 16", itens=["D21"]),
 ak("ak-ssri", 1485037158388, "A-step", B["B4"], "ISRS inibem a recaptação de serotonina", 16, "apostila p. 12", itens=["D22"]),
 sh(1795172569861, "azul", B["B4"], "Digoxina e lítio: índice terapêutico estreito (aula 04)", 60, "lâmina 60", itens=["D33", "D21"]),
 sh(1794499374885, "azul", B["B4"], "Fármacos de índice estreito (aula 01)", 60, "lâmina 60", itens=["D33"]),
 ak("ak-triciclicos", 1485042559919, "A-step", B["B4"], "Tricíclicos inibem a recaptação de NA e 5-HT", 66, "lâmina 66", itens=["D35"]),
 sh(1792241258898, "azul", B["B4"], "Anfetaminas deslocam catecolaminas (aula 01)", 66, "lâmina 66", itens=["D35"]),
 au("c-falso-substrato", "<b>Cocaine</b> <u>blocks</u> the norepinephrine transporter, but amphetamine and methyldopa are carried in by it as {{c1::false substrates}}",
    "A-aula", B["B4"], "Inibidor × falso substrato do transportador", 66, "lâmina 66",
    extra="A false substrate competes for the carrier and is transported itself" + PT("falsos substratos"),
    itens=["D35"], lacuna=LAC + "o AnKing tem cocaína e anfetamina soltas (associadas), não o contraste inibidor × falso substrato"),
 sh(1794508487582, "azul", B["B4"], "Probenecida aumenta a penicilina sérica (aula 02)", 66, "lâmina 66", itens=["D35"]),
 sh(1794499375435, "azul", B["B4"], "Cocaína bloqueia NET e DAT (aula 01)", 16, "história p. 10", itens=["D23"]),
 sh(1794530930873, "azul", B["B4"], "Furosemida bloqueia o NKCC2 (aula 01)", 16, "história p. 10", itens=["D23"]),
 au("c-loperamida", "<b>Loperamide</b> is a μ-opioid agonist kept out of the brain because {{c1::P-glycoprotein}} pumps it back across the <u>blood-brain barrier</u>",
    "A-aula", B["B4"], "Loperamida e glicoproteína P", 16, "apostila p. 19",
    extra="With a P-gp inhibitor, it enters the brain and can depress the central nervous system" + PT("glicoproteína P"),
    itens=["D24"], lacuna=LAC + "o AnKing diz que não cruza a barreira, não o transportador que a expulsa"),
 # ── B5 Síntese
 sh(1791668519814, "azul", B["B5"], "Penicilina imita D-Ala-D-Ala nas PBPs (UC03)", 5, "história p. 5", itens=["D25"]),
 ak("ak-pbp", 1489092893676, "A-step", B["B5"], "β-lactâmicos inibem transpeptidases (PBPs)", 5, "história p. 5", itens=["D25"]),
 sh(1791668521339, "azul", B["B5"], "Clavulanato inibidor suicida da β-lactamase (UC03)", 34, "orientadora FD 35", itens=["D25", "Q-fd35"]),
 sh(1791668521464, "azul", B["B5"], "Inibidores de β-lactamase protegem o parceiro (UC03)", 34, "orientadora FD 35", itens=["Q-fd35"]),
 sh(1791668521716, "azul", B["B5"], "Vancomicina liga D-Ala-D-Ala (UC03)", 27, "banco p. 27", itens=["D26"]),
 sh(1791668522739, "azul", B["B5"], "Tetraciclinas na subunidade 30S (UC03)", 27, "banco p. 79", itens=["D26"]),
 sh(1794530053323, "azul", B["B5"], "Tetraciclinas queladas por cátions (aula 03)", 27, "banco p. 79", itens=["D26"]),
 sh(1794499363008, "azul", B["B5"], "Platinas fazem ligações cruzadas no DNA (aula 01)", 34, "lâmina 34; orientadora FD 20", itens=["D27", "Q-fd20"]),
 sh(1794499363259, "azul", B["B5"], "Antraciclinas cardiotóxicas (aula 01)", 34, "orientadora FD 20", itens=["D27", "Q-fd20"]),
 sh(1794499363508, "azul", B["B5"], "Cisplatina nefrotóxica (aula 01)", 34, "orientadora FD 20", itens=["D27", "Q-fd20"]),
 ak("ak-calcineurina", 1489966899449, "A-step", B["B5"], "Ciclosporina inibe a calcineurina e a IL-2", 34, "De Nucci p. 8", itens=["D28"]),
 # ── B6 Físico-químicos
 sh(1794499364458, "azul", B["B6"], "Fármacos sem alvo: manitol, antiácido, quelante (aula 01)", 32, "lâminas 32-33; orientadoras FD 17-19", itens=["D29", "Q-fd17", "Q-fd18", "Q-fd19"]),
 au("c-antag-quimico", "Infliximab and dimercaprol are {{c1::chemical}} antagonists: each <u>binds the agonist or toxin itself</u> (TNF-α, metals) instead of a <b>receptor</b>",
    "A-aula", B["B6"], "Antagonismo químico", 57, "lâmina 57",
    extra="Infliximab is a chimeric monoclonal antibody that neutralizes TNF-α and calms inflammation" + PT("químico"),
    itens=["D32"], lacuna=LAC + "o AnKing tem o infliximabe (associado) e o dimercaprol soltos, não o tipo de antagonismo"),
 sh(1794499373685, "azul", B["B6"], "Infliximabe anti-TNF-α (aula 01)", 57, "lâmina 57", itens=["D32"]),
 au("c-resina", "In hyperkalemia, <b>sodium polystyrene sulfonate</b> is a non-absorbed {{c1::cation-exchange}} resin: it <u>holds potassium in the colon</u> in return for sodium, and the stool carries it out",
    "R-detalhe", B["B6"], "Resina de troca catiônica para K⁺", 65, "lâmina 65",
    extra="Patiromer works alike, trading calcium for potassium" + PT("troca catiônica"),
    itens=["D34"], lacuna=LAC + "'polystyrene sulfonate potassium': nenhum AnKing com o mecanismo (achado do Revisor Mestre)"),
 sh(1794499364707, "azul", B["B6"], "Manitol diurético osmótico (aula 01)", 11, "orientadora FD 17", itens=["D29", "Q-fd17"]),
 sh(1794499373435, "azul", B["B6"], "Dimercaprol quelante (aula 01)", 11, "orientadora FD 19", itens=["D29", "Q-fd19"]),
 ak("ak-heparina", 1488767918819, "A-step", B["B6"], "Heparina ativa a antitrombina III", 11, "apostila p. 11; Rang cap. 24", itens=["D30", "R1"]),
 ak("ak-antitrombina-alvos", 1474340703084, "A-step", B["B6"], "Alvos principais da antitrombina: IIa e Xa", 11, "Rang cap. 24", itens=["D30", "R1"]),
]

import json as _json
_R = _json.loads((HERE / "revisao-fix.json").read_text(encoding="utf-8"))
for _c in CARDS:
    if _c["key"] in _R:
        _t, _x = _R[_c["key"]]
        _p = '<div data-nebli-organizacao="true">'
        _c["text"] = ORG(_t[len(_p):-6]) if _t.startswith(_p) else _t
        _c["extra"] = _x + "<br><br>"
_AKT = _json.loads((HERE / "ak-texto.json").read_text(encoding="utf-8"))
for _c in CARDS:
    if _c["key"] in _AKT:
        _c["text"] = _AKT[_c["key"]]
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = "formatação tirada de dentro da lacuna; resposta longa encurtada (≤ 3 palavras) ou pergunta virou frase, nos de classe e alvo; mesmo fato"
for _k in ("ak-amilorida", "ak-classe1-estado", "ak-mtx", "ak-varfarina-gama", "ak-heparina", "ak-pde5", "ak-p2y12", "ak-calcineurina", "ak-rifampicina"):
    REESCRITA_MOTIVOS.setdefault(_k, {}).setdefault("Extra", "crédito de foto/fonte retirado do Extra (regra dos créditos); conteúdo igual")
for _c in CARDS:
    if _c["kind"] == "autoral" and not _c.get("busca"):
        _c["busca"] = BUSCA + "Busca por significado do próprio card em busca/semantica.jsonl (chave " + _c["key"] + "). " + _c.get("lacuna", "")
ESCOPO = {"objetivo": "Mecanismo de ação dos fármacos citados na UC19, agrupados por alvo",
          "centrais": [(c["alvo"], c["key"]) for c in CARDS if str(c.get("cod", "")).startswith("V-")],
          "exemplos": [], "outras_aulas": [("conceitos de agonismo, antagonismo e alvos", "UC19 01 e 04")]}
for _c in CARDS:
    if _c["kind"] == "compartilhado":
        _m = "cópia NEBLI viva de outra aula; associada sem mudar nada neste deck"
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).update({"Text": _m, "Extra": _m})
finalizar(CARDS, HERE, BUSCA)
