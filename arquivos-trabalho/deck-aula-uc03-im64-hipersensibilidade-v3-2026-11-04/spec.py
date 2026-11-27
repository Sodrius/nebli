# Especificação curada — <AULA> (<UC> <Pn>, <componente>; <professor>; <N> lâminas). Gerada a partir de inventario.py (escrito antes).
# Ordem = slides. AnKing → externos → autoral SÓ para lacuna provada em busca/cobertura.tsv (gate duro), último do último caso.
# Modelo vivo: arquivos-trabalho/deck-aula-uc03-rd02-diagnostico-radiologico-v2-2026-10-16/spec.py (16/10).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 13
from nebli.spec_lib import acervo
SECOES_MOTIVO = ""
SECOES_DA_AULA = [l for l in (HERE / "busca" / "secoes-da-aula.txt").read_text(encoding="utf-8").split() if l]
AUTORAL_EXCECAO = ("O AnKing classifica doenças por tipo, mas não traz os fios mecanísticos que o professor ensina: o efetor de cada tipo num quadro só, "
                   "a fase de sensibilização sem sintoma, a IgE que dura semanas no mastócito, o esquema de mediadores 'muito bom para decorar', a curva imediata × tardia, "
                   "a via de entrada que separa reação local de anafilaxia, o pacote Th2, a imunofluorescência indireta, IgM natural × IgG anti-Rh, onde o complexo deposita, "
                   "o padrão granular × linear e o tempo das reações cutâneas. Cobertura da aula vem antes do teto (F-20261029-CLAUDE-02); todo autoral está num item do mapa e numa motivação.")
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-im64-20261104a"
SHORT = "hs64"
LESSON = "2026-uc03-imunologia-64-hipersensibilidade"
DECK = "NEBLI::UC03::P3::Imunologia::64 Reações de hipersensibilidade"
CRITERIOS = "MEMORY.md + pipeline v13 + FEEDBACKS até F-20261103-CODEX-04 + GUIA-1 a GUIA-4 relidos em 04/11/2026"
_IMGS = ("gell-slide2", "penfigo-if-slide7", "doenca-soro-slide19", "if-granular-linear-slide26", "reacoes-cutaneas-slide41", "mediadores-slide70", "fases-curva-slide74")
MEDIA = {f"im64-{n}.png": f"img/im64-{n}.png" for n in _IMGS}
IMG = lambda n: f'<br><br><img src="im64-{n}.png" style="width:100%;max-width:850px;height:auto">'
BUSCA = ("Três caminhos (04/11): seções de recurso do AnKing de hipersensibilidade (FirstAid I–IV, Bootcamp 01–05, B&B, Physeo, OME, Pixorize, DirtyMedicine; busca/secoes); "
         "palavra-chave com sinônimos em AnKing e Referências Externas (busca/anking.txt, 25 rótulos); significado em todos os acervos e no NEBLI vivo, uma consulta por card planejado (busca/semantica.jsonl). ")


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    return acervo(nid, cod, bloco, alvo, slide, motivo, lesson=LESSON, run_id=RUN_ID, **kw)


def F(loc, trecho):
    return [{"localizador": loc, "trecho": trecho}]


_LISTA = "lista de doenças por tipo: a aula é mecanismo, doença só como exemplo único (F-20261021-CLAUDE-04)"
_CLIN = "clínica/diagnóstico/tratamento fora do ciclo básico desta aula"
_FARM = "fármaco específico: UC19"
EXCLUIDOS = [
 (1487207203586, 'tempo do Arthus: mesma lacuna da linha III do k4-cutaneas, que já contrasta com os outros tipos'),
 (1509300563305, 'anticorpo quimérico e prazo de 5–14 dias: farmacologia fora da aula; fármaco como causa já em 1487207181602'),
 (1496865067791, 'tratamento da doença do soro: não está na aula; a regressão com a eliminação do antígeno já é cobrada'),
 (1509301502004, 'nomes de anticorpos quiméricos: detalhe farmacológico de outra UC'),
 (1487207210931, 'frequência relativa doença do soro × Arthus: trivia, não ensina o mecanismo'),
 (1509300714526, 'repete a resposta de 1487207175248 (doença do soro)'),
  (1473628105781, 'repete o crosslink de 1487207079363 e o fim de k1-sensibilizacao'),
              (1488502491982, _LISTA), (1505343399768, _FARM),
 (1505343486874, _FARM), (1505343622984, _FARM), (1505343825105, _FARM), (1505343884890, _FARM), (1505343931425, _FARM), (1514429990469, _FARM),
 (1514437669394, _CLIN),  (1487117328797, "entra pela cópia NEBLI 1791629595996"), (1488679982353, _LISTA), (1478995345984, _CLIN), (1478995351309, _CLIN), (1478995369644, _CLIN),
 (1547916046967, _CLIN), (1549800055025, _CLIN),
 (1509300714526, _FARM), (1514438709754, _CLIN),
 (1517254540516, _FARM), (1556395773720, _CLIN),  (1485127168406, _FARM), (1486952670744, "MHC: aula de MHC e apresentação (P1)"), (1487115889320, "MHC: aula de MHC (P1)"),
 (1487116831797, "MHC: aula de MHC (P1)"), (1488502525511, _CLIN), (1488502527762, "dermatite de contato: coberta pelo teste de contato 1487207244285"), (1488680084399, _CLIN),
 (1488680091101, _FARM), (1508367148310, _FARM), (1523377868136, _FARM), (1523585012668, _CLIN), (1545258451697, _CLIN), (1555761434577, _CLIN), (1579988455367, _CLIN),
 (1487640108934, "nota original do AnKing; a cópia NEBLI 1791169336677 entra por sh"), (1487640136892, "nota original do AnKing; repete o crosslink de 1487207079363"),
 (1791169090006, "bradicinina não é mediador do mastócito nesta aula (aula de edema)"), (1791667097913, "repete sh-1791667097788 (anafilatoxinas degranulam o mastócito)"),
 (1791667098038, "C5a × C3a: detalhe do complemento (P2), fora da lâmina 59"),
 (1791780349113, "neutrófilo aderido lesando endotélio: aula de inflamação aguda"), (1791780351076, "fontes de histamina: detalhe da inflamação aguda"),
 (1791780353019, "repete IgE/eosinófilo contra vermes (sh-1791629596247)"), (1791910084649, "repete o granuloma tipo IV (sh-1791716408660, sh-1791625436658)"),
 (1792166977241, "autoanticorpos específicos do lúpus: diagnóstico, aula de Distúrbios do SI"),
 (1792241810149, "IgM não cruza a placenta: o contraste entra em k2-abo"), (1792241812245, "abundância sérica da IgE: aula de reconhecimento adaptativo"),
 (1792241813320, "IgA e placenta: outra classe, fora da aula"),
 (1792241808513, "cópia suspensa de IL-4/IL-13 → IgE: o mesmo alvo entra no organizador k1-org-th2 (IL-4) e em sh-1791625432133 (Th2)"),
]
FORA_DO_RECORTE = [
 "Capa (lâmina 1).",
 "Listas de doenças por tipo (lâminas 9, 10, 15, 28): só uma doença por mecanismo (F-20261021-CLAUDE-04).",
 "Tabela HLA × doença (lâmina 39): sem fala do professor; HLA é de Distúrbios do SI.",
 "História de Prausnitz-Küstner, Mota e Ishizaka (lâmina 56) e sinalização do FcεRI (68–69: ‘não vou entrar muito nisso’).",
 "Números de herança da atopia e mapa da esclerose múltipla: probabilidade e epidemiologia sem mecanismo.",
 "Tratamento: só a epinefrina da anafilaxia; anti-histamínicos, cromolina, corticoide e RhoGAM ficam na UC19/clínica.",
]
I0, I1, IX1, I2, I3, I4, I5, I6, T2, TX1, TX2, TX3, T3, TX4, TX5, T3IF, T4, TX6, TX7, TX8, TC, TX9 = (
 "A-gell", "B-tipoI", "BX-quadros", "C-sensibilizacao", "D-desencadeamento", "E-fases", "F-asma-th2", "G-vermes",
 "H-tipoII", "HX-if", "HX-doencas", "HX-abo-rh", "I-tipoIII", "IX-soro", "IX-lupus", "I-if", "J-tipoIV", "JX-contato", "JX-autoimune", "JX-granuloma", "K-cutaneas", "JX-cd8")

CARDS = [
 # ---------- Lâminas 1–2: Gell e Coombs (princípio) ----------
 au("k0-gell", ORG("<b>Hypersensitivity types</b> by the effector that causes tissue injury:<br>"
    "- I · mast-cell activation: {{c1::IgE}}<br>- II · antibody against a fixed cell or matrix antigen: {{c1::IgG/IgM}}<br>"
    "- III · deposited antigen–antibody aggregates: {{c1::immune complexes}}<br>- IV · direct cytotoxicity or macrophage activation: {{c1::T cells}}"),
    "V-pilar", I0, "Quatro tipos pelo efetor", 2, "lâmina 2; transcrição p.4; Abbas cap.11 p.209", motivacao="m2", organizador=True,
    organizacao_fonte="fontes/transcricao.txt", organizacao_trecho="os quatro tipos se distinguem pelo tipo de processo",
    fontes=F("transcrição p.4", "No tipo 1, o elemento central é a IgE, que age sobre o mastócito"),
    extra="Hypersensitivity is tissue damage caused by the immune response itself.<br>Gell and Coombs grouped the lesions by effector, not by disease.<br>The effector predicts how fast the reaction appears and what tissue is hit." + IMG("gell-slide2")),
 # ---------- Lâminas 44–49: tipo I, alérgeno (princípio) ----------
 K(1473628094568, "A-aula", I1, "Alérgeno induz Th2 no predisposto", 45, "lâminas 45–48: atópico faz Th2/IgE contra antígeno inócuo"),
 # ---------- Lâmina 50: quadros locais × anafilaxia (exemplo) ----------
 au("k1-local-sist", "In <b>type I hypersensitivity</b>, an allergen gives local rhinitis when inhaled but <b>anaphylaxis</b> when it reaches the {{c1::bloodstream}}",
    "A-aula", IX1, "Via de entrada: local × sistêmico", 50, "lâmina 50; transcrição p.34 e p.58", motivacao="m5",
    fontes=F("transcrição p.34", "quando o meu alérgeno penetra no organismo, ele se difunde facilmente e cria uma reação sistêmica"),
    sem_imagem="mecanismo de distribuição, sem figura na aula",
    extra="The allergen degranulates the mast cells of the site it reaches, so in the blood it reaches them all.<br>Systemic vasodilation drops blood pressure while bronchoconstriction blocks the airway.<br>Epinephrine is the treatment."),
 # ---------- Lâminas 51–61: sensibilização (princípio) ----------
 au("k1-sensibilizacao", "The <b>first contact</b> with an allergen gives no symptoms because it only coats <b>mast cells</b> with IgE, the {{c1::sensitization}} phase",
    "V-pilar", I2, "Primeiro contato só sensibiliza", 53, "lâminas 53–54; transcrição p.20; prova 2025 P3 3.2", motivacao="m6",
    fontes=F("lâmina 53", "Não há hipersensibilidade tipo I no primeiro contato com um alérgeno, mas somente em contatos posteriores"),
    sem_imagem="sequência temporal sem figura focal; a curva do desencadeamento está em k1-fases",
    extra="Th2 cells make IL-4, B cells switch to IgE, and IgE binds FcεRI on mast cells.<br>IFN-γ from Th1 cells blocks this switch.<br>Symptoms need a second contact, when the allergen cross-links that IgE."),
 K(1487116878738, "A-aula", I2, "Th2 promove IgE", 55, "lâmina 55: Th2 e IL-4 fazem a célula B produzir IgE"),
 K(1474580620228, "A-aula", I2, "FcεRI de alta afinidade", 58, "lâminas 57–58: mastócitos e basófilos têm receptor para IgE", text="Once produced, <b>IgE</b> binds to {{c1::high-affinity}} FcεRI receptors on mast cells in the airway mucosa"),
 au("k1-meia-vida", "<b>Free IgE</b> lasts only 2–3 days in serum, but IgE bound to the <b>mast-cell FcεRI</b> lasts {{c1::weeks}}",
    "A-aula", I2, "IgE dura semanas no mastócito", 59, "lâmina 59; transcrição p.22", motivacao="m9",
    fontes=F("lâmina 59", "Enquanto a IgE no soro dura somente 2-3 dias, na superfície do mastócito dura semanas"),
    sem_imagem="número da lâmina, sem figura",
    extra="Bound IgE keeps the mast cell armed long after serum IgE falls.<br>So a sensitized person can react to the allergen weeks later."),
 K(1487207079363, "V-pilar", I2, "Crosslink da IgE agrega o receptor", 59, "lâmina 59 ‘agrupamento da IgE’; transcrição p.4", text="<b>Type I HSR</b> occurs due to cross-linking of Ig{{c1::E}} on presensitized {{c3::mast cells}} and {{c3::basophils}} by antigens, leading to receptor aggregation"),
 K(1487640139590, "A-aula", I2, "Anafilatoxinas degranulam", 59, "lâmina 59: C3a e C5a; prova 2015 P1 2.3"),
 # ---------- Lâminas 62–70: desencadeamento e mediadores (princípio) ----------
 K(1487207084334, "V-pilar", I3, "Histamina pré-formada", 66, "transcrição p.25: ‘a grande amina vasoativa é a histamina’"),
 K(1474571630796, "A-aula", I3, "Histamina aumenta a permeabilidade", 70, "lâmina 70: vasodilatação e aumento de permeabilidade"),
 K(1487640108934, "A-aula", I3, "Leucotrienos: broncoespasmo", 70, "lâmina 70: broncoconstrição"),
 K(1487207091819, "V-pilar", I3, "Resposta tardia por quimiocinas", 70, "transcrição p.25: citocinas demoram mais"),
 au("k1-org-mediadores", ORG("<b>Mast-cell mediators</b> and their effect:<br>- {{c1::histamine::h…}}: vasodilation, leaky vessels<br>"
    "- {{c1::leukotrienes::l…}}: bronchoconstriction<br>- {{c1::cytokines::c…}}: late-phase inflammation<br>- {{c1::tryptase::t…}}: tissue damage"),
    "V-pilar", I3, "Esquema mediador → efeito", 70, "lâmina 70; transcrição p.28 ‘muito bom para aprender e decorar’", motivacao="m15", organizador=True,
    organizacao_fonte="fontes/transcricao.txt", organizacao_trecho="Esse esquema é muito bom para aprender e decorar",
    fontes=F("transcrição p.28", "a histamina que vai levar a vasodilatação e aumento da permeabilidade"),
    extra="Histamine is preformed in granules, leukotrienes are made from arachidonic acid in minutes, and cytokines need gene transcription.<br>Leukotrienes also speed up the gut, and tryptase is one of the granule enzymes." + IMG("mediadores-slide70")),
 K(1479267436105, "A-aula", I3, "Proteína básica principal do eosinófilo", 70, "lâmina 70; transcrição p.28: eosinófilo lesivo para helminto e tecido"),
 # ---------- Lâminas 71–82: imediata × tardia (princípio) ----------
 au("k1-fases", "In <b>type I hypersensitivity</b>, the immediate reaction starts within {{c1::minutes}} and the late-phase reaction, from recruited leukocytes, {{c1::hours}} later",
    "V-pilar", I4, "Curva imediata × tardia", 74, "lâminas 71–74; Abbas Fig.11-3", motivacao="m17",
    fontes=F("lâmina 71", "Reação Imediata (minutos) Fase Tardia (horas e pode perdurar até dias)"),
    extra="The first peak is preformed histamine and lipid mediators acting on vessels and smooth muscle.<br>The second needs transcribed cytokines, which bring eosinophils and neutrophils that injure the tissue." + IMG("fases-curva-slide74")),
 K(1487207100136, "A-step", I4, "IgE específica no diagnóstico", 82, "transcrição p.68: dosagem de IgE total e específica"),
 # ---------- Lâminas 83–87: asma e pacote Th2 (princípio) ----------
 au("k1-org-th2", ORG("<b>Th2 cytokines</b> in allergic airways and what each drives:<br>- IL-4: class switch to {{c1::IgE::I…}}<br>- IL-5: recruits {{c1::eosinophils::e…}}<br>- IL-13: {{c1::mucus::m…}} production"),
    "A-aula", I5, "Pacote Th2", 87, "lâmina 87; transcrição p.72; prova 2025 P3 3.4", motivacao="m20", organizador=True,
    organizacao_fonte="fontes/transcricao.txt", organizacao_trecho="guardem isso aqui, IgE, muco, recrutamento de eosinóﬁlo",
    fontes=F("lâmina 87", "-IL-5 ------------- recrutamento e ativação de eosinófilos"),
    sem_imagem="lâmina 87 é texto",
    extra="Together these cytokines arm mast cells, bring eosinophils and fill the bronchi with mucus.<br>Leukotrienes add smooth muscle contraction."),
 sh(1791983686733, "azul", I5, "Remodelamento brônquico por lesão repetida", 86, "A-aula: lâminas 84–86, lesão e reparo repetidos espessam a membrana basal e hipertrofiam o músculo liso"),
 # ---------- Lâminas 88–90: Th2 contra vermes (princípio) ----------
 K(1487117266817, "A-aula", I6, "IgE e eosinófilo contra vermes", 89, "lâminas 88–89: destruição de parasitas grandes"),
 # ---------- Lâminas 3–4: tipo II (princípio) ----------
 K(1487207102783, "V-pilar", T2, "Tipo II: anticorpo contra superfície celular", 3, "lâmina 3"),
 K(1487207122541, "V-pilar", T2, "IgM e IgG", 3, "lâmina 3: anticorpos IgM ou IgG"),
 K(1487207105743, "A-aula", T2, "Destruição por opsonização", 3, "transcrição p.4; apostila cap.2"),
 K(1487207112553, "A-aula", T2, "Disfunção sem destruição", 3, "transcrição p.74: bloqueia a ação da molécula"),
 K(1487207119666, "A-aula", T2, "Inflamação por complemento", 3, "transcrição p.4: ativação do complemento"),
 sh(1791629595996, "azul", T2, "IgG faz ADCC", 3, "A-aula: transcrição p.4, célula com receptor Fc (NK) mata o alvo"),
 au("k2-if", "In <b>indirect immunofluorescence</b>, the patient's {{c1::serum}} is placed on normal tissue, and a fluorescent anti-IgG shows where autoantibodies bound",
    "A-aula", T2, "Imunofluorescência indireta", 4, "lâmina 4; transcrição p.76", motivacao="m25",
    fontes=F("lâmina 4", "incubando o soro do paciente com cortes do tecido que é o suposto alvo dos anticorpos"),
    extra="It is indirect because the patient's antibody is detected on someone else's tissue; direct immunofluorescence stains antibody already bound in the patient's own biopsy.<br>In pemphigus serum the fluorescence outlines each keratinocyte, where the desmosomes are." + IMG("penfigo-if-slide7")),
 # ---------- Lâminas 5–8: imunofluorescências (exemplo) ----------
 K(1488679926154, "A-aula", TX1, "IgG anti-desmogleína desfaz a adesão", 7, "lâmina 7: antidesmossomos; transcrição p.78 perda da junção", text="<b>Pemphigus vulgaris</b> is due to Ig{{c2::G}} antibodies against {{c1::desmoglein::specific antigen}} 1 and 3"),
 # ---------- Lâminas 9–11: destruir, bloquear, estimular (exemplo) ----------
 K(1462038188179, "A-aula", TX2, "Anticorpo estimula o receptor de TSH", 10, "lâmina 10; transcrição p.82: mimetiza o TSH"),
 # ---------- Lâminas 12–13: ABO e Rh (exemplo) ----------
 K(1516061921946, "A-aula", TX3, "Rh− mãe, Rh+ feto", 13, "lâmina 13; transcrição p.88", text='<b>Rh hemolytic disease of the newborn</b> has the potential to occur when a Rh{{c1::-}} mother has a Rh{{c1::+}} fetus'),
 K(1516062859864, "A-aula", TX3, "Primeira gestação poupada", 13, "transcrição p.88: na primeira gravidez não tem nenhum problema", extra="Anti-D IgG forms only after fetal Rh+ cells reach the mother, mostly at delivery.<br>So the next Rh+ fetus is the one at risk."),
 au("k2-abo", "<b>Natural anti-A and anti-B</b> are mostly {{c1::IgM}}, which cannot cross the placenta, whereas anti-Rh made after <b>sensitization at delivery</b> is {{c1::IgG}}",
    "A-aula", TX3, "IgM natural × IgG anti-Rh", 12, "lâminas 12–13; transcrição p.86–88", motivacao="m28",
    fontes=F("transcrição p.86", "E esses são anticorpos do tipo IgM"),
    sem_imagem="contraste de classe; a figura do Rh mostra a sequência, não a classe",
    extra="Preformed anti-A/anti-B fix complement and lyse mismatched transfused cells.<br>The first Rh+ birth sensitizes the mother, and her IgG then reaches the next Rh+ fetus.<br>Group O mothers also make some IgG anti-A/B, which causes only mild disease."),
 # ---------- Lâminas 14–18: tipo III (princípio) ----------
 K(1487207162179, "V-pilar", T3, "Tipo III: imunocomplexos circulantes", 14, "lâmina 14"),
 K(1487207167794, "V-pilar", T3, "Complexo ativa complemento e atrai neutrófilo", 17, "lâmina 17; transcrição p.96", text='In <u>type III HSRs</u>, <b>antigen-antibody complexes</b> activate {{c1::complement}}, which attracts {{c2::neutrophils}}'),
 au("k3-onde", "Circulating <b>immune complexes</b> lodge where plasma is filtered under pressure, such as the {{c1::glomerulus}} and synovium",
    "A-aula", T3, "Onde o complexo deposita", 18, "lâmina 18; transcrição p.96; Abbas p.215", motivacao="m31",
    fontes=F("transcrição p.96", "principalmente em superfícies onde existe uma pressão positiva para sair o líquido"),
    sem_imagem="relação causal; a figura da lâmina 17 está no AnKing do mecanismo",
    extra="Because the complexes circulate, type III disease is systemic: vasculitis, nephritis and arthritis, whatever the source of the antigen.<br>When the antigen is cleared, the lesions regress."),
 K(1487207194698, "A-aula", T3, "Arthus: depósito local", 15, "lâminas 15 e 41", text='{{c1::Arthus reaction}} is a local subacute <u>immune complex-mediated HSR</u> to antigen in <b>intradermal injection</b>'),
 # ---------- Lâminas 19–21: doença do soro (exemplo) ----------
 K(1487207175248, "A-aula", TX4, "Doença do soro: anticorpo contra soro estranho", 19, "lâmina 19; transcrição p.100 (soro antiveneno de cavalo)",
   extra_add="Antibody rises while horse protein is still present, and complexes form at equivalence." + IMG("doenca-soro-slide19"), text='{{c1::Serum sickness}} is an <u>immune complex</u> disease in which <b>antibodies</b> to <b>foreign serum proteins</b> are produced'),
 K(1487207190223, "R-detalhe", TX4, "Sintomas 1–2 semanas depois", 19, "curva da lâmina 19: dias após a injeção"),
 # ---------- Lâminas 22–25: lúpus (exemplo) ----------
 K(1487815313912, "A-aula", TX5, "Antinucleares formam imunocomplexos", 24, "lâminas 22–25; transcrição p.104", text="In <b>systemic lupus erythematosus</b>, the type III lesions come from complexes of autoantibodies against {{c1::nuclear}} antigens such as dsDNA"),
 # ---------- Lâmina 26: granular × linear (princípio) ----------
 au("k3-if-padrao", "On glomerular <b>immunofluorescence for IgG</b>, deposited immune complexes (type III) look {{c1::granular}}, while anti–basement membrane antibody (type II) looks {{c1::linear}}" + IMG("if-granular-linear-slide26"),
    "V-pilar", T3IF, "IF granular × linear", 26, "lâmina 26", motivacao="m35",
    fontes=F("lâmina 26", "Complexos imunes (SLE) Tipo III Anticorpos Anti-membrana basal (Goodpasture) Tipo II"),
    extra="Panel 1 is lupus, panel 2 is Goodpasture syndrome.<br>Antibody against a fixed membrane antigen spreads along it, while complexes formed in blood stay where they were trapped."),
 # ---------- Lâminas 27–28: tipo IV (princípio) ----------
 sh(1791625436408, "verde", T4, "CD4: hipersensibilidade tardia", 27, "V-pilar: lâmina 27, CD4+; Davi apontou que o card é desta aula (‘card do conteúdo errado’)"),
 K(1487207220752, "A-aula", T4, "CD8: citotoxicidade direta", 27, "lâmina 27, CD8+", text='<b>Type</b> {{c2::IV}} <b>HSRs</b> may occur via <u>direct cell cytotoxicity</u>, which involves <b>CD8<sup>+</sup> T cells</b>'),
 sh(1791625436533, "verde", T4, "PPD é tipo IV", 28, "V-prova: transcrição p.114; prova 2023 P2 3.1; Davi apontou que o card é desta aula"),
 # ---------- Lâminas 29–32: dermatite de contato (exemplo) ----------
 K(1487207184256, "A-aula", TX6, "Hapteno", 31, "lâminas 31–32: níquel e pentadecacatecol ligam-se a proteínas", text='A(n) {{c1::hapten}} is a <u>small molecule</u> that may <b>conjugate with larger proteins</b> to elicit an immune response'),
 # ---------- Lâminas 33–35: tipo IV autoimune (exemplo) ----------
 K(1481836336120, "A-aula", TX7, "T autorreativo destrói a mielina", 33, "lâmina 33; transcrição p.122", text='In <b>multiple sclerosis</b>, autoreactive T cells recruit macrophages that destroy CNS {{c1::myelin}} and later {{c2::oligodendrocytes}}'),
 # ---------- Lâminas 36–38: granulomas (exemplo) ----------
 sh(1791625436658, "azul", TX8, "IFN-γ forma o granuloma", 37, "A-aula: transcrição p.128, macrófagos e células gigantes"),
 # ---------- Lâminas 40–42: reações cutâneas comparadas (princípio) ----------
 au("k4-cutaneas", ORG("<b>Skin reactions</b> to antigen injected in a sensitized person, by onset:<br>- type I, wheal and flare: minutes<br>- type III, Arthus reaction: {{c1::5–12 hours}}<br>- type IV, induration: {{c1::48 hours}}") + IMG("reacoes-cutaneas-slide41"),
    "A-aula", TC, "Tempo das reações cutâneas", 41, "lâminas 41–42; transcrição p.130", motivacao="m42", organizador=True,
    organizacao_fonte="fontes/transcricao.txt", organizacao_trecho="Aqui estão os aspectos das três principais reações cutâneas",
    fontes=F("transcrição p.130", "Tipo 3: imunocomplexo, vemos em 5 ou 12 horas isso acontecer"),
    extra="Panel 1 is the type I wheal in minutes, panel 2 the Arthus reaction, panel 3 the type IV induration.<br>Complexes need hours to form and draw neutrophils; T cells need days to arrive.<br>The type IV induration comes from T cells and macrophages in the dermis, not from leaky vessels."),
 # ---------- Lâmina 43: CD8 na hepatite (exemplo) ----------
 K(1487117293576, "A-aula", TX9, "CD8 mata a célula infectada", 43, "lâmina 43, ‘Exemplo: vírus da Hepatite’: o CD8 que mata o hepatócito infectado é a lesão"),
 K(1487207097572, "A-step", I1, "Step: atopia é tipo I", 45, "HY Step ligado ao mecanismo da lâmina 45 (Davi 04/11: puxar boa quantidade do Step)", text='<b>Atopic reactions</b> such as allergic asthma and rhinitis are type {{c1::I}} hypersensitivity'),
 K(1474571583341, "A-step", I3, "Step: histamina age no receptor H1", 70, "HY Step ligado ao mecanismo da lâmina 70 (Davi 04/11: puxar boa quantidade do Step)", text='In <b>allergic inflammation</b>, histamine acts on the {{c1::H1}} histamine receptor'),
 K(1487116873670, "A-step", I6, "Step: Th2 recruta eosinófilos contra parasitas", 89, "HY Step ligado ao mecanismo da lâmina 89 (Davi 04/11: puxar boa quantidade do Step)", text='The helper T cell that recruits <b>eosinophils</b> for <u>parasite defense</u> is {{c1::Th2}}'),
 K(1487207142388, "A-step", TX2, "Step: destruição de hemácias e plaquetas", 9, "HY Step ligado ao mecanismo da lâmina 9 (Davi 04/11: puxar boa quantidade do Step)", text='In <b>autoimmune hemolytic anemia</b> and <b>immune thrombocytopenia</b>, antibody-coated cells are destroyed mainly in the {{c1::spleen}}'),
 K(1487207158134, "A-step", TX2, "Step: receptor bloqueado ou estimulado", 10, "HY Step ligado ao mecanismo da lâmina 10 (Davi 04/11: puxar boa quantidade do Step)", text='In type II receptor diseases, <b>Graves</b> antibodies {{c1::stimulate}} the TSH receptor while <b>myasthenia</b> antibodies {{c1::block}} the acetylcholine receptor'),
 K(1488418525490, "A-step", TX2, "Step: anticorpo bloqueia receptor de acetilcolina", 10, "HY Step ligado ao mecanismo da lâmina 10 (Davi 04/11: puxar boa quantidade do Step)", text='<b>Myasthenia gravis</b> is caused by autoantibodies to postsynaptic {{c1::acetylcholine}} receptors at the neuromuscular junction'),
 K(1475376572176, "A-step", TX2, "Step: antimembrana basal é tipo II", 10, "HY Step ligado ao mecanismo da lâmina 10 (Davi 04/11: puxar boa quantidade do Step)", text='<b>Goodpasture syndrome</b>, antibody against the glomerular and alveolar basement membrane, is type {{c1::II}} hypersensitivity'),
 K(1474132602716, "A-step", T3, "Step: imunocomplexo na parede arterial", 15, "HY Step ligado ao mecanismo da lâmina 15 (Davi 04/11: puxar boa quantidade do Step)", text='<b>Polyarteritis nodosa</b>, a type III vasculitis, is often caused by complexes of {{c1::hepatitis B}} antigen'),
 K(1462326990404, "A-step", T4, "Step: CD8 destrói célula beta", 28, "HY Step ligado ao mecanismo da lâmina 28 (Davi 04/11: puxar boa quantidade do Step)", text='In <b>type 1 diabetes mellitus</b>, a type IV reaction, islet beta cells are killed by {{c1::CD8}} T cells'),
 K(1487207240713, "A-step", T4, "Step: doença enxerto contra hospedeiro é tipo IV", 28, "HY Step ligado ao mecanismo da lâmina 28 (Davi 04/11: puxar boa quantidade do Step)", text='In <b>graft-versus-host disease</b>, a type IV reaction, {{c1::donor}} T cells attack the host tissue'),
 K(1487207238825, "V-pilar", TX6, "Hapteno na pele: lesão por T, não IgE", 29, "lâmina 29; transcrição p.116: ‘muita gente chama alergia, mas não é tipo 1’",
   text="Unlike IgE allergies, <b>allergic contact dermatitis</b> (poison ivy, nickel) appears only {{c1::48–72 hours}} after re-exposure, because T cells mediate it"),
 K(1487207244285, "A-step", TC, "Step: patch test é tipo IV", 41, "HY Step ligado ao mecanismo da lâmina 41 (Davi 04/11: puxar boa quantidade do Step)", text='The {{c1::patch}} test reads a type IV reaction to a <b>contact allergen</b> left on the skin'),
 K(1489972338045, "A-step", IX1, "Step: proteína plasmática do doador e urticária", 50, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='An <b>allergic transfusion reaction</b>, a type I reaction to donor plasma proteins, presents with {{c1::urticaria}} and itching'),
 K(1471541327679, "A-step", I3, "Step: histamina dilata arteríolas", 70, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='<b>Histamine</b> causes arteriolar {{c1::dilation}} and venous {{c1::constriction}}'),
 K(1473536756997, "A-step", I1, "Step: mastócito nasal e histamina", 45, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='In <b>allergic rhinitis</b>, pollen cross-links IgE on nasal {{c1::mast cells}}, which release {{c2::histamine}}', extra='Pollen cross-links IgE on nasal mast cells: sneezing, itching and watery discharge within minutes.'),
 K(1473628085810, "A-step", I1, "Step: estímulo alérgico no brônquio", 45, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='<b>Asthma</b> is most often triggered by {{c2::allergic stimuli}}, though {{c1::viral infections}} and stress also trigger attacks', extra='Th2 cytokines and mast-cell mediators narrow the bronchi; the late phase adds eosinophilic inflammation.'),
 K(1474571606722, "A-step", I3, "Step: histamina aumenta muco", 70, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='<b>Histamine</b> acting on H<sub>1</sub> receptors {{c1::increases}} nasal and bronchial <b>mucus</b> production', extra='H1 activation on glands adds to the edema and bronchospasm of the immediate phase.'),
 K(1474571636173, "A-step", I3, "Step: histamina contrai o brônquio", 70, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", extra='This is why antihistamines help the itch and edema but do little for established asthma.'),
 K(1487117263860, "A-step", I2, "Step: crosslink da IgE", 59, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)"),
 K(1487206917325, "A-step", I2, "Step: crosslink define o tipo I", 59, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", extra='Cross-linking of two adjacent IgE molecules by the allergen is the trigger for degranulation.'),
 K(1500239144039, "A-step", IX1, "Step: aspergilose broncopulmonar alérgica é tipo I", 50, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)"),
 K(1503602428756, "A-step", I2, "Step: fármaco como alérgeno IgE", 59, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)"),
 K(1582068541475, "A-step", I2, "Step: degranulação sem IgE (radiocontraste)", 59, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)"),
 K(1487207094725, "A-step", I2, "Step: mastócito armado na reação sistêmica", 59, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='<b>Anaphylaxis</b> to food, drugs or bee stings is mediated by IgE on presensitized {{c1::mast cells}}'),
 K(1478995359420, "A-step", T2, "Step: Coombs direto", 4, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='The {{c1::direct}} <b>Coombs test</b> asks: "Are the patient\'s red cells <i>already bound</i> by immunoglobulin or complement?"', extra='Positive in autoimmune hemolysis and hemolytic disease of the newborn.'),
 K(1478995378594, "A-step", T2, "Step: Coombs indireto", 4, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='The {{c1::indirect}} <b>Coombs test</b> asks: "Does the patient have <i>antibodies in the serum</i>?"', extra='Used to screen pregnant women and to cross-match blood before transfusion.'),
 K(1487207141168, "A-step", T2, "Step: Coombs detecta anticorpo na hemácia", 4, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)"),
 K(1487207145930, "A-step", TX3, "Step: aloanticorpo destrói hemácia", 12, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='In <b>hemolytic disease of the newborn</b> and <b>transfusion reactions</b>, antibodies bind {{c1::red blood cell}} antigens and destroy the cells', extra='IgG or IgM coats the red cell, which is lysed by complement or removed by splenic macrophages.'),
 K(1487207156353, "A-step", TX2, "Step: rejeição hiperaguda", 10, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='In <b>hyperacute transplant rejection</b>, preformed antibodies bind donor {{c1::endothelium}} and activate complement within minutes', extra='Antibodies against ABO or HLA are present before surgery, so thrombosis starts within minutes.'),
 K(1487207160372, "A-step", TX1, "Step: anticorpo antidesmossomo e acantólise", 7, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='In <b>pemphigus vulgaris</b>, antibodies against desmosomes cause {{c1::acantholysis}}, the loss of adhesion between keratinocytes', extra='The antibody targets desmoglein in the desmosome, so keratinocytes separate and blisters form.'),
 K(1489972348185, "A-step", TX3, "Step: reação febril não hemolítica", 12, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='In a <b>febrile nonhemolytic transfusion reaction</b>, recipient antibodies react against donor {{c1::leukocytes}}'),
 K(1489972385073, "A-step", TX3, "Step: reação hemolítica aguda", 12, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='In an <b>acute hemolytic transfusion reaction</b>, preformed anti-{{c1::ABO}} antibodies lyse the donor red cells', extra='Complement lyses the cells inside vessels: fever, hemoglobinuria and shock within an hour.'),
 K(1501511684746, "A-step", TX2, "Step: anticorpo contra fator intrínseco", 10, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='In <b>pernicious anemia</b>, type II autoantibodies target {{c1::intrinsic factor}} and gastric parietal cells'),
 K(1503089762191, "A-step", TX2, "Step: reação cruzada com o coração", 10, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='In <b>rheumatic fever</b>, antistreptococcal antibodies cross-react with {{c1::heart}} antigens, a type II reaction'),
 K(1516062222140, "A-step", TX3, "Step: hidropisia fetal", 13, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)"),
 K(1516062395011, "A-step", TX3, "Step: icterícia do RN", 13, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='In <b>Rh disease</b>, a newborn who survives delivery develops {{c1::jaundice}}, which in severe cases progresses to {{c2::kernicterus}}', extra='Maternal anti-D IgG destroys fetal red cells (alloimmune), forming large amounts of unconjugated bilirubin.<br>Unconjugated bilirubin can deposit in the basal ganglia, causing <b>kernicterus</b>.<br><br><img src="ea7e85830a08ecdce8884c2055cfe823.webp" style="width:100%;max-width:900px;height:auto">'),
 K(1487207248593, "A-step", I0, "Step: I, II e III são por anticorpo", 2, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='Hypersensitivity types I, II and III are all mediated by {{c1::antibodies}}; type IV is mediated by T cells', extra='Type I uses IgE, type II antibodies against fixed antigens, type III immune complexes.'),
 K(1487207181602, "A-step", TX4, "Step: reação semelhante à doença do soro", 19, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='<b>Serum sickness-like reactions</b> follow some infections, such as {{c2::hepatitis B}}, and drugs acting as {{c1::haptens}}', extra='The drug binds a host protein; antibodies against the complex deposit about 1–2 weeks later.'),
 K(1487207192567, "A-step", TX4, "Step: complexos na parede do vaso", 19, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='<b>Serum sickness</b> is a type III reaction in which complexes of antibody and foreign protein deposit in {{c1::vessel walls}}'),
 K(1487207200447, "A-step", T3, "Step: Arthus na pele", 17, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='The <b>Arthus reaction</b> forms <u>immune complexes</u> locally in the {{c1::skin}}, with edema, necrosis and complement activation'),
 K(1487207216546, "A-step", T3, "Step: GNPE nefrítica", 15, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='In <b>post-streptococcal glomerulonephritis</b>, antistreptococcal immune complexes deposit in the glomerulus and cause a {{c1::nephritic}} syndrome'),
 K(1583964087768, "A-step", T3, "Step: imunocomplexo na articulação", 15, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)"),
 K(1475376486636, "A-step", T3, "Step: IF granular na GNPE", 16, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='{{c3::Post-streptococcal glomerulonephritis::disease}} shows a {{c1::granular}} ("lumpy bumpy") <u>immunofluorescence</u> pattern due to {{c2::immune complex}} deposition'),
 K(1475376552582, "A-step", T3IF, "Step: IF linear do anticorpo antimembrana basal", 26, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='In {{c2::Goodpasture::disease}} syndrome, a rapidly progressive glomerulonephritis, immunofluorescence shows a {{c1::linear}} pattern', extra='Antibodies bind the basement membrane itself, a type II reaction; granular deposits mean type III.'),
 K(1487207218837, "A-step", T4, "Step: tipo IV é por T", 27, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)"),
 K(1520351135706, "A-step", TC, "Step: teste de Candida", 41, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='The <b>Candida extract skin test</b> is read as a type IV reaction mediated by {{c1::CD4}} T cells'),
 K(1482275928004, "A-step", T4, "Step: gastrite autoimune", 28, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='In <b>chronic autoimmune gastritis</b>, a type IV reaction, T cells destroy the gastric {{c1::parietal}} cells', extra='Parietal-cell destruction is T-cell mediated (type IV); anti-intrinsic factor and anti-parietal-cell antibodies also form.<br>First Aid lists pernicious anemia as type II because anti-IF blocks B12 absorption.<br><br><img src="a80f3b267d2602619a54f6b55ec55750.webp" style="width:100%;max-width:800px;height:auto"><br><br><img src="b9a7f0771521c69a6ee7f4985578118e.webp" style="width:100%;max-width:1000px;height:auto">'),
 K(1487815446107, "R-detalhe", T4, "Step: Sjögren", 28, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", text='In <b>Sjögren syndrome</b>, lymphocytes infiltrate and destroy the {{c1::salivary}} and lacrimal glands', extra='Mainly CD4 T cells infiltrate the glands, giving dry eyes and dry mouth.'),
 K(1503253636167, "A-step", TC, "Step: BCG e PPD", 42, "HY Step da seção da aula (Davi 04/11: puxar os HY 1–3, deixar full)", extra='BCG primes T cells against mycobacterial antigens, so the PPD can react without TB infection.'),
]

finalizar(CARDS, HERE, BUSCA)

# 04/11: versões corrigidas no Anki vivo pelo Codex na rodada de comentários (k0-gell: "indução fraca, tem que induzir o mais importante"),
# adotadas sem as dicas de inicial (F-20261104-CODEX-01: inicial entrega a resposta); no k0-gell o gate de indução recoloca a inicial (4 lacunas num índice; nenhuma é sigla toda em maiúscula).
_VIVO = {"k0-gell": '<div data-nebli-organizacao="true"><b>Hypersensitivity types</b> by the effector that causes tissue injury:<br>- I · mast-cell activation: {{c1::IgE}}<br>- II · antibody against a fixed cell or matrix antigen: {{c1::IgG/IgM}}<br>- III · deposited antigen–antibody aggregates: {{c1::immune complexes}}<br>- IV · direct cytotoxicity or macrophage activation: {{c1::T cells}}</div>',}
for c in CARDS:
    if c["key"] in _VIVO:
        from nebli.spec_lib import dicas as _dicas
        c["text"] = _dicas(_VIVO[c["key"]])
        if c["key"] == "k0-gell":
            c["extra"] = 'Types I to III are antibody-mediated; type IV is T-cell-mediated. The effector predicts the mechanism of tissue injury.' + IMG("gell-slide2")


VERSO = {"ak1487207097572": "Atopic people make IgE to harmless antigens, and that IgE arms the mast cells.",
         "ak1474571583341": "H1 receptors mediate vasodilation, leaky vessels and bronchoconstriction, which is why antihistamines block them.",
         "ak1487207142388": "The antibody coats red cells or platelets and phagocytes destroy them, mostly in the spleen.",
         "ak1487207158134": "No cell is destroyed: Graves gives hyperthyroidism and myasthenia gives fatigable weakness.<br>The effect follows the receptor, not the tissue damage.",
         "ak1475376572176": "The antibody binds a fixed basement membrane antigen, so immunofluorescence is linear.",
         "ak1487207216546": "Complexes form in the blood after the infection and lodge in the glomerulus, unlike the cross-reactive antibody of rheumatic fever.",
         "ak1474132602716": "Viral antigen and antibody form complexes that deposit in medium-sized vessel walls.",
         "ak1487207200447": "It is local because the antigen is injected into skin where IgG is already present.",
         "ak1462326990404": "T cells against islet antigens kill beta cells, so insulin falls.",
         "ak1487207240713": "Here the donor T cells recognize the host as foreign.",
         "ak1487207244285": "The allergen is left on the skin and the reaction is read days later, as in any type IV test.","ak1487207122541": "Both bind antigens fixed on the cell or matrix and activate complement; IgE belongs to type I.",
         "ak1487207220752": "CD8 T cells kill the cell that presents the antigen; CD4 T cells instead recruit and activate macrophages.",
         "ak1473628094568": "Most people make little or IgM/IgG response to pollen or dander; the atopic person switches to Th2 and IgE.",
         "ak1487207100136": "Both detect IgE specific to the suspected allergen; total IgE is also high in atopic patients."}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "", "centrais": [["Quatro tipos pelo efetor", "k0-gell"], ["Sensibilização", "k1-sensibilizacao"], ["Crosslink", "ak1487207079363"], ["Mediadores", "k1-org-mediadores"], ["Imediata × tardia", "k1-fases"], ["Tipo II", "ak1487207102783", "ak1487207122541"], ["Tipo III", "ak1487207162179", "ak1487207167794"], ["IF granular × linear", "k3-if-padrao"]], "exemplos": [], "outras_aulas": []}
FAIXAS = [[1, 2], [44, 90], [3, 13], [14, 26], [27, 43]]  # ordem da fala (transcrição): intro, I, II, III, IV
_slide = lambda c: int(_re.search(r"\d+", c["evid"]).group())
CARDS.sort(key=lambda c: next((i for i, f in enumerate(FAIXAS) if f[0] <= _slide(c) <= f[1]), len(FAIXAS)) * 1000 + _slide(c))
ESCOPO = {"objetivo": "Classificar a lesão imune pelo efetor (Gell e Coombs) e explicar como, em cada tipo, o reconhecimento leva ao dano; doenças só como exemplo do mecanismo.",
          "centrais": [["Quatro tipos pelo efetor", "k0-gell"], ["Sensibilização", "k1-sensibilizacao"], ["Crosslink", "ak1487207079363"], ["Mediadores", "k1-org-mediadores"], ["Imediata × tardia", "k1-fases"], ["Tipo II", "ak1487207102783", "ak1487207122541"], ["Tipo III", "ak1487207162179", "ak1487207167794"], ["IF granular × linear", "k3-if-padrao"]],
          "exemplos": ["k1-local-sist", "ak1488679926154", "k2-abo", "ak1487207175248", "ak1487815313912", "ak1487207244285", "ak1481836336120"],
          "outras_aulas": ["sh-1791625436658", "sh-1791716408660", "sh-1791667097788", "sh-1791625432133"]}
IMAGENS_VISTAS = {
 "im64-gell-slide2.png": "lâmina 2: os quatro painéis de Gell e Coombs (mastócito com IgE, célula-alvo com anticorpo, complexo na membrana basal, T e macrófago); no verso do organizador, não na frente",
 "im64-penfigo-if-slide7.png": "lâmina 7: imunofluorescência indireta do soro de pênfigo contornando cada célula da epiderme; mostra o que a técnica revela",
 "im64-doenca-soro-slide19.png": "lâmina 19: curva de proteína estranha, anticorpo e complexos no tempo, com sintomas na fase dos complexos; sem copyright",
 "im64-if-granular-linear-slide26.png": "lâmina 26: painéis 1 (lúpus, granular) e 2 (Goodpasture, linear), recortados sem as legendas que dariam a resposta",
 "im64-reacoes-cutaneas-slide41.png": "lâmina 41: as três reações cutâneas numeradas 1–3 (pápula, Arthus, induração), sem as legendas de tipo e tempo",
 "im64-mediadores-slide70.png": "lâmina 70 (figura 19-6): cada mediador do mastócito e do eosinófilo ligado ao efeito; no verso do organizador",
 "im64-fases-curva-slide74.png": "lâmina 74: curva de manifestações clínicas com o pico imediato e o segundo pico tardio, sem os títulos ‘Immediate’ e ‘Late phase’",
}
