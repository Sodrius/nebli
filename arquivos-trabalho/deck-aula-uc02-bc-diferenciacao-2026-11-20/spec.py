# Especificação — 02 Diferenciação celular (UC02 P1, Biologia Celular; 56 lâminas). Pipeline v20.
# Biologia celular sem morfologia; células-tronco e epigenética já vivas na UC03 (Patologia 65, Biologia Molecular 52 e 54) e na aula 04: entram por associação.
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, kh, ORG, finalizar, acervo, _call

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {"rp-basal-tronco": {"Extra": "figura de 3413 px com tabela ilegível e créditos dentro retirada (regra de imagem; revisão profunda 21/11)"}, "rp-linfoblasto-b": {"Text": "sublinhado tirado de dentro da lacuna (regra de forma; revisão profunda 21/11)", "Extra": "crédito da Wikimedia retirado da figura (regra de imagem; revisão profunda 21/11)"}, "rp-linfoblasto-t": {"Text": "sublinhado tirado de dentro da lacuna (regra de forma; revisão profunda 21/11)", "Extra": "mesma figura do linfoblasto B, com crédito; fica num card só (MEMORY §5; revisão profunda 21/11)"}, "ak1554573463064": {"Text": "a segunda lacuna (mais de 3 palavras) virou texto visível, pela regra de forma; o conteúdo é o mesmo"}, "ak1719432902825": {"Text": "formatação tirada de dentro da lacuna (regra de forma); conteúdo igual"}, "ak1467682236755": {"Text": "formatação tirada de dentro das lacunas (regra de forma); conteúdo igual"}}
_MOT_AK = "formatação tirada de dentro da lacuna ou crédito de figura retirado (regras de forma e de imagem); conteúdo igual"
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc02-bc02-20261120a"
SHORT = "bc02"
LESSON = "2026-uc02-biologia-celular-02-diferenciacao"
DECK = "NEBLI::UC02::P1::Biologia Celular::02 Diferenciação celular"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20 (etapas travadas), 20/11/2026"
IMGS = ("bc02-angiogenese.png",)
MEDIA = {n: f"img/{n}" for n in IMGS}
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
FIG = lambda n: f'<img src="{n}" style="width:100%;max-width:850px;height:auto"><br>'
BUSCA = ("Caminhos (20/11/2026): seções de recurso do AnKing (busca/secoes: cromatina, metilação e histonas; células-tronco e diferenciação sem seção própria); "
         "palavra-chave em AnKing e Referências Externas, inclusive Kenhub (busca/anking.txt); significado em todos os acervos (busca/semantica.jsonl); NEBLI vivo lido na UC03 Patologia 65, Biologia Molecular 52 e 54, UC01 Biologia Celular e UC02 Histologia 04. "
         "As notas longas do Mescher (Cloze-AnKingMa) foram lidas só como confirmação: cada uma junta vários fatos em várias lacunas, fora da regra de forma. ")
EXCLUIDOS = []
FORA_DO_RECORTE = ["Estrutura do nucleossomo e histonas H1 a H4: biologia molecular (UC01).", "Inibidores de HDAC e fármacos epigenéticos: farmacologia.", "Diferenciação sexual e de linfócitos T: embriologia e imunologia."]
L = LESSON
_COR = {"V": "verde", "A": "azul", "R": "rosa"}


def K(nid, cod, bloco, alvo, slide, motivo, **kw):
    c = acervo(nid, cod, bloco, alvo, slide, motivo, lesson=L, run_id=RUN_ID, **kw)
    if not c.get("itens"):
        c["itens"] = list(kw.get("itens", []))
    return c


def KH(key, nid, cod, bloco, alvo, slide, motivo, itens, **kw):
    vivas = _call("findNotes", query=f'"tag:NEBLI::source::nid-{nid}" -"tag:NEBLI::retirado::*" -"tag:NEBLI::run::{RUN_ID}"')
    if vivas:
        return sh(vivas[0], _COR[cod[0]], bloco, alvo, slide, motivo + "; a nota já é de outra aula e entra aqui por associação", itens=list(itens))
    return kh("kh-" + key, nid, cod, bloco, alvo, slide, motivo, itens=list(itens), **kw)


def S(nid, cor, bloco, alvo, slide, motivo, itens):
    return sh(nid, cor, bloco, alvo, slide, motivo + "; cópia NEBLI viva de outra aula, entra por associação", itens=list(itens))


def LAC(t):
    return (f'busquei {t} por palavra-chave no AnKing e nas Referências Externas, inclusive Kenhub (busca/anking.txt), por significado (busca/semantica.jsonl) '
            'e li os decks vivos da UC03 Patologia 65 e Biologia Molecular 52 e 54: nenhum card curto diz a relação deste item')


CARDS = [
 # ───────── B1 · especialização, sinais, potência ─────────
 au("diferenciacao-def", "Cell differentiation is the specialization of a cell that, by first making its own set of <b>proteins</b>, comes to perform a few functions with great {{c1::efficiency}}",
    "V-pilar", "B1", "definição de diferenciação", 4, "lâmina 4, resumo P1 e Junqueira",
    extra="Muscle precursors, for example, make actin and myosin before they elongate into fibers.",
    itens=["L4", "L3", "F3p8", "F38p42"], lacuna=LAC('"cell differentiation specialization efficiency proteins"')),
 au("sinais-org", ORG("<b>Extracellular signals</b> animal cells need:<br><br>To divide, overcoming the cycle brakes: {{c1::mitogens}}<br>To grow in mass: {{c1::growth factors}}<br>To escape apoptosis: {{c1::survival factors}}"),
    "A-aula", "B1", "sinais extracelulares", 5, "lâmina 5 e resumo P1", organizador=True,
    extra="These signals can be membrane proteins, matrix components or secreted proteins.",
    itens=["L5", "F3p8"], lacuna=LAC('"mitogens growth factors survival factors"')),
 au("homeostase", "A tissue keeps its size because cell <b>death</b> is balanced by cell division and {{c1::differentiation}}",
    "A-aula", "B1", "homeostase", 6, "lâmina 6",
    extra="When the balance tips toward division, the tissue grows.",
    itens=["L6"], lacuna=LAC('"homeostasis death division differentiation"')),
 au("gastrula", "In animals, cell differentiation begins at the {{c1::gastrula}}, when the three <b>germ layers</b> form",
    "A-aula", "B1", "início na gástrula", 7, "lâmina 7 e resumo P1",
    extra="Each germ layer can already give only a limited set of tissues.",
    itens=["L7", "F3p8"], lacuna=LAC('"differentiation begins gastrula germ layers"')),
 au("potencia-inversa", "Along development, as a cell's <b>specialization</b> rises, its {{c1::potency}}, the ability to give rise to other cell types, falls",
    "V-pilar", "B1", "diferenciação × potencialidade", 8, "lâmina 8, resumo P1 e P1 2022",
    extra="The P1 quiz marks as false that differentiation is proportional to potency.",
    itens=["L8", "F3p8", "F4p3"], lacuna=LAC('"differentiation inversely proportional potency"')),

 # ───────── B2 · células-tronco ─────────
 au("celula-tronco", "A stem cell is not terminally differentiated, divides without limit, and its daughters either stay stem cells, a <b>self-renewal</b>, or {{c1::differentiate}}",
    "V-pilar", "B2", "célula-tronco", 9, "lâminas 9, 10 e 19, resumo P1 e Junqueira",
    extra="Which daughter does what is random, while the type it becomes follows the needs of the body.",
    itens=["L9", "L10", "L19", "F3p8", "F38p42"], lacuna=LAC('"stem cell self-renewal differentiate daughters"')),
 au("tronco-org", ORG("<b>Stem cells</b> by what they can generate:<br><br>The embryo and also its annexes: {{c1::totipotent}}<br>Cells of all three germ layers, but no annexes: {{c1::pluripotent}}<br>A few cell types of a single tissue: {{c1::multipotent}}"),
    "V-pilar", "B2", "tipos de célula-tronco", 12, "lâminas 12 a 15, resumo P1 e P1 2022", organizador=True,
    extra="Embryonic stem cells are pluripotent, while adult, or tissue, stem cells are multipotent.",
    itens=["RP1", "L12", "L13", "L14", "L15", "F3p9", "F4p3"], lacuna=LAC('"totipotent pluripotent multipotent stem cells"')),
 S(1793984244203, "verde", "B2", "totipotente", 13, "V-pilar: totipotente gera até a placenta (UC03 Patologia 65)", ["L13", "F4p3"]),
 S(1793984244646, "verde", "B2", "pluripotente", 14, "V-pilar: pluripotente gera tudo menos a placenta (UC03 Patologia 65)", ["L14"]),
 S(1793984245050, "verde", "B2", "multipotente", 15, "V-pilar: multipotente gera tipos de uma linhagem (UC03 Patologia 65)", ["L15"]),
 au("medula-tronco", "Stem cells taken from a patient's own <b>bone marrow</b> can be grown into other tissues and transplanted back without {{c1::rejection}}",
    "R-detalhe", "B4", "células-tronco da medula", 49, "Junqueira",
    extra="Adult stem cells also avoid the ethical conflicts of embryonic ones.",
    itens=["F38p259"], lacuna=LAC('"bone marrow stem cells no rejection autologous"')),

 # ───────── B3 · expressão gênica e epigenética ─────────
 S(1791627546300, "azul", "B3", "expressão gênica gera diferenciação", 20, "A-aula: regular a expressão gênica dirige a diferenciação (UC01)", ["L20"]),
 au("expressao-genica", "All cells of the body share the same DNA, so differentiation comes from a controlled pattern of <b>gene expression</b>, with some genes {{c1::activated}} and others silenced",
    "V-pilar", "B3", "diferenciação por expressão gênica", 20, "lâmina 20 e resumo P1",
    extra="Regulatory proteins switch the genes, induced or inhibited by signals.",
    itens=["L20", "F3p9"], lacuna=LAC('"differentiation gene expression activated silenced same DNA"')),
 au("memoria-celular", "The ability of a daughter cell to keep its parent's pattern of gene expression, without any change in the <b>DNA sequence</b>, is called cell {{c1::memory}}",
    "V-pilar", "B3", "memória celular", 22, "lâminas 21 a 23 e resumo P1",
    extra="It is the basis of epigenetic inheritance, which works on chromatin, not on the DNA sequence.",
    itens=["L21", "L22", "L23", "F3p9", "F3p10"], lacuna=LAC('"cell memory epigenetic inheritance gene expression pattern"')),
 au("mecanismos-cis", ORG("<b>Epigenetic mechanisms</b> acting in cis (one copy of a gene):<br><br>Marks on cytosines, copied after each replication: {{c1::methylation}}<br>Chemical tags on the proteins that wrap the chromosome: {{c1::histone modification}}"),
    "V-pilar", "B3", "mecanismos em cis", 24, "lâmina 24 e resumo P1", organizador=True,
    extra="These marks sit on the chromosome itself, so they affect only one copy of the gene.",
    itens=["L24", "L33", "F3p10"], lacuna=LAC('"epigenetic cis methylation histone modification"')),
 au("virchow", "A new cell arises only by division of a {{c1::preexisting}} <b>cell</b>, as Virchow stated in 1858",
    "A-aula", "B1", "Virchow", 3, "lâmina 3",
    extra="This is why cells form lineages.",
    itens=["L3"], lacuna=LAC('"Virchow cell from preexisting cell"')),
 au("estocastico", "Whether a stem-cell daughter self-renews or differentiates is {{c1::random}}, but the cell type it becomes follows the <b>needs of the body</b>",
    "A-aula", "B2", "modelo estocástico e indutivo", 9, "resumo P1",
    extra="The first is the stochastic model and the second the inductive model.",
    itens=["F3p8"], lacuna=LAC('"stem cell stochastic inductive model"')),
 au("nicho-vascular", "In the bone marrow, the {{c1::vascular}} niche lets blood cells mature and leave, while the endosteal niche keeps stem cells <b>quiescent</b>",
    "R-detalhe", "B4", "nichos da medula", 44, "P1 2022 e aula 04",
    extra="Quiescent means resting, out of division.",
    itens=["F4p3"], lacuna=LAC('"bone marrow vascular niche endosteal niche"')),
 S(1791631346967, "verde", "B3", "epigenética persiste na divisão", 22, "V-pilar: estados epigenéticos passam pela divisão sem mudar a sequência (UC03 Biologia Molecular 52)", ["L22"]),
 au("mecanismos-org", ORG("<b>Epigenetic inheritance</b> by mechanism:<br><br>A protein needed for its own transcription: {{c1::positive feedback}}<br>Marks on histones that open or condense chromatin: {{c1::histone modification}}<br>Marks on cytosines copied after replication: {{c1::DNA methylation}}<br>Self-propagating protein shapes, as in prions: protein conformation"),
    "V-pilar", "B3", "mecanismos em trans", 24, "lâmina 24 e resumo P1", organizador=True,
    extra="Each one keeps the pattern through division by a different route.",
    itens=["L24", "L25", "L33", "F3p9", "F3p10"], lacuna=LAC('"four epigenetic mechanisms positive feedback histone methylation"')),
 au("eucromatina", "Euchromatin is loose and can be transcribed, so it is most abundant in cells making a lot of {{c1::protein}}, while condensed <b>heterochromatin</b> stays silent",
    "A-aula", "B3", "eucromatina × heterocromatina", 27, "lâmina 27, resumo P1 e Junqueira",
    extra="Their proportion makes a nucleus look pale or dark.",
    itens=["L27", "F38p73", "F3p10"], lacuna=LAC('"euchromatin active abundant protein synthesis heterochromatin"')),
 S(1791627547178, "azul", "B3", "heterocromatina inativa", 27, "A-aula: heterocromatina inativa e inacessível (UC01 Biologia Molecular 20)", ["L27"]),
 K(1467682236755, "A-aula", "B3", "metilação de histona reprime", 33, "lâmina 33 e resumo P1 (modificação de histonas)", itens=["L33", "F3p10"], fields_override={"Text": "<div><b>Histone</b> {{c1::methylation}} <i>usually</i> reversibly {{c2::represses}} DNA transcription</div>"}),
 S(1791627547302, "azul", "B3", "acetilação de histona ativa", 33, "A-aula: acetilação de histona ativa a transcrição (UC01)", ["L33"]),
 au("x-mosaico", "In the early <b>female embryo</b> one X chromosome (X, a sex chromosome) per cell, chosen at random, condenses into heterochromatin, and every daughter keeps that choice, so the woman is a {{c1::mosaic}}",
    "V-pilar", "B3", "inativação do X", 29, "lâminas 28 e 29 e Junqueira",
    extra="The condensed X is the sex chromatin, seen as a drumstick in female neutrophils.",
    itens=["L28", "L29", "F38p74"], lacuna=LAC('"X inactivation random inherited mosaic"')),
 S(1792786404662, "azul", "B3", "lyonização por metilação", 29, "A-aula: o X inativo condensa por metilação de citosina (UC03 Biologia Molecular 54)", ["L29", "L28"]),
 S(1795123611995, "azul", "B3", "corpúsculo de Barr", 28, "A-aula: cromatina sexual no neutrófilo (aula 04)", ["L28", "F38p74"]),
 S(1791631347092, "verde", "B3", "metiltransferase de manutenção", 31, "V-pilar: a metiltransferase de manutenção copia a metilação na fita nova (UC03 Biologia Molecular 52)", ["L31", "F3p10"]),
 K(1554573463064, "A-aula", "B3", "metilação fecha a cromatina", 32, "lâmina 32 e resumo P1 (metilação impede a ligação de proteínas)", itens=["L32", "F3p10"], fields_override={"Text": "{{c2::DNA methylation}}&nbsp;{{c1::decreases::increases or decreases}}&nbsp;the <u>accessibility of&nbsp;chromatin</u>&nbsp;by stopping DNA binding proteins from interacting."}),
 S(1791631346617, "azul", "B3", "metilação nas ilhas CpG", 32, "A-aula: metilação em CpG reprime (UC03 Biologia Molecular 52)", ["L32"]),
 au("ambiente", "Epigenetic marks change with the environment and may even pass to the next generation, as suggested by descendants of <b>famine</b> {{c1::survivors}}",
    "R-detalhe", "B3", "ambiente e epigenética", 34, "lâmina 34",
    extra="That is how environment can leave a heritable mark without changing the DNA.",
    itens=["L34"], lacuna=LAC('"epigenetic marks environment famine descendants"')),

 # ───────── B4 · controle extracelular, nicho, células teciduais ─────────
 K(1719432902825, "R-detalhe", "B3", "microRNA silencia", 36, "lâmina 36 (microRNA)", itens=["L36"], fields_override={"Text": "<b>Micro RNA</b> (miRNA) <u>bind </u>{{c2::messenger RNA&nbsp;(mRNA)}} to {{c1::silence}} gene expression"}),
 au("nicho", "The local microenvironment of a stem cell, whose <b>signals and contacts</b> decide whether its daughters stay stem cells or differentiate, is the {{c1::niche}}",
    "V-pilar", "B4", "nicho", 37, "lâminas 37 e 44 e resumo P1",
    extra="Differentiation is controlled by intracellular factors and by intense communication with neighbors and matrix.",
    itens=["L37", "F3p9"], lacuna=LAC('"stem cell niche microenvironment signals"')),
 au("assimetrica", "When a stem cell divides at the edge of its niche, the daughter that keeps contact stays undifferentiated and the other differentiates, an {{c1::asymmetric}} <b>division</b>",
    "A-aula", "B4", "divisão assimétrica", 39, "lâminas 39 e 44",
    extra="The asymmetry comes from the environment, not from the cell itself.",
    itens=["L39"], lacuna=LAC('"asymmetric division niche contact"')),
 au("fita-imortal", "By the immortal strand hypothesis, a stem cell keeps the original <b>template DNA strands</b> at each division, sparing itself from {{c1::replication errors}}",
    "R-detalhe", "B4", "fita imortal", 41, "lâmina 41",
    extra="The newly copied strands go to the daughter that will differentiate.",
    itens=["L41"], lacuna=LAC('"immortal strand hypothesis template DNA stem cell"')),
 au("combinacoes", "A few <b>transcriptional regulators</b>, used in different {{c1::combinations}}, can generate many cell types during development",
    "A-aula", "B4", "combinação de reguladores", 42, "lâmina 42",
    extra="Three regulators on or off already give eight different patterns.",
    itens=["L42"], lacuna=LAC('"few transcription regulators combinations many cell types"')),
 au("teciduais-org", ORG("<b>Tissue renewal</b> lineage:<br><br>Rare, divides seldom, high potency: {{c1::stem cell}}<br>Committed, divides fast, multiplies the number: {{c1::transit amplifying}} cell<br>Works and no longer divides: {{c1::specialized}} cell"),
    "V-pilar", "B4", "células-tronco teciduais", 45, "lâmina 45, resumo P1 e Junqueira", organizador=True,
    extra="The progenitors are multipotent and do the bulk of the dividing.",
    itens=["L45", "L46", "F3p8", "F38p42"], lacuna=LAC('"tissue stem cell transit amplifying specialized"')),
 au("angiogenese", FIG("bc02-angiogenese.png") + "Sixty hours after a wound (right), the network of capillaries has grown dense compared with the control (left): new vessels formed by {{c1::angiogenesis}}, driven by <b>VEGF</b> (vascular endothelial growth factor)",
    "A-aula", "B4", "angiogênese", 47, "lâminas 46 a 48",
    extra="It shows that differentiation goes on in the adult, not only in the embryo.",
    itens=["L46", "L47", "L48"], lacuna=LAC('"angiogenesis VEGF adult differentiation"')),
 S(1795123622792, "azul", "B4", "célula-tronco hematopoética", 49, "A-aula: célula-tronco CD34 dá as linhagens mieloide e linfoide (aula 04)", ["L49"]),
 au("hematopoese-exemplo", "The hematopoietic stem cell, which gives every blood cell type through myeloid and lymphoid progenitors, is the classic example of a {{c1::multipotent}} <b>adult</b> stem cell",
    "A-aula", "B4", "hematopoese como exemplo", 49, "lâmina 49 e resumo P1",
    extra="Blood cells themselves are highly specialized and short-lived.",
    itens=["L49"], lacuna=LAC('"hematopoietic stem cell multipotent example"')),

 # ───────── B5 · reversão e iPS ─────────
 au("reversao", "Differentiation can be reversed, but only with great difficulty, because the cell's <b>epigenetic memory</b> holds its {{c1::gene expression}} pattern",
    "V-pilar", "B5", "reversão difícil", 50, "lâminas 50 e 51 e P1 2022",
    extra="Some animals regenerate whole limbs, including muscle.",
    itens=["L50", "L51", "F4p3"], lacuna=LAC('"differentiation reversible difficult epigenetic memory"')),
 au("transdiferenciacao", "The direct conversion of one specialized cell type into another, without going back to a stem cell, as islet cells turning into <b>beta cells</b>, is {{c1::transdifferentiation}}",
    "A-aula", "B5", "transdiferenciação", 54, "lâminas 52 a 54",
    extra="Beta cells make insulin, which is why this is studied for type 1 diabetes.",
    itens=["L52", "L54"], lacuna=LAC('"transdifferentiation islet beta cells"')),
 au("pax4", "In mice, forcing a single gene, Pax4, in pancreatic islet cells turns them into insulin-producing {{c1::beta}} cells, a hope for <b>type 1 diabetes</b>",
    "R-detalhe", "B5", "Pax4", 53, "lâmina 53",
    extra="One transcription factor can change a cell's fate.",
    itens=["L53"], lacuna=LAC('"Pax4 beta cells type 1 diabetes"')),
 au("cultura", "Stem cells in culture can be steered into chosen cell types by giving the right <b>signals</b>, such as {{c1::Wnt}}",
    "R-detalhe", "B5", "diferenciação em cultura", 55, "lâmina 55",
    extra="The same signals that guide the embryo are used in the dish.",
    itens=["L55"], lacuna=LAC('"stem cells culture Wnt signals"')),
 au("ips-vantagem", "Induced pluripotent stem cells come from <b>adult somatic cells</b> reprogrammed by adding a few genes, so obtaining them needs no {{c1::embryos}}",
    "V-pilar", "B5", "iPS", 56, "lâmina 56 e resumo P1",
    extra="The four genes are Oct3/4, Sox2, c-Myc and Klf4, and the cells behave like embryonic stem cells.",
    itens=["L56", "F3p9"], lacuna=LAC('"induced pluripotent stem cells no embryos"')),
 S(1791631347767, "verde", "B5", "iPS por quatro fatores", 56, "V-pilar: fibroblastos reprogramados por quatro fatores (UC03 Biologia Molecular 52)", ["L56"]),
 S(1791631347892, "azul", "B5", "c-Myc é oncogene", 56, "A-aula: risco do c-Myc na reprogramação (UC03 Biologia Molecular 52)", ["L56"]),
 # 21/11 — revisão profunda (F-20261120-CLAUDE-11): faltas da auditoria, AnKing primeiro
 ak('rp-morfogenos', 1713812625477, 'A-aula', 'B5', 'morfógenos dependem da concentração', 5, 'lâmina 5 (revisão profunda 21/11)', itens=['L5'], origin='AnKing-MCAT'),
 sh(1794544529925, 'azul', 'B5', 'neurônios dependem de fatores do alvo', 5, 'NEBLI Biologia Celular 40 (revisão profunda 21/11)', itens=['L5']),
 sh(1794545462789, 'azul', 'B5', 'apoptose entre os dígitos', 6, 'NEBLI Biologia Celular 41 (revisão profunda 21/11)', itens=['L6']),
 sh(1795108227578, 'azul', 'B5', 'derivados dos folhetos (aula 26)', 7, 'NEBLI Embriologia 26 (revisão profunda 21/11)', itens=['L7']),
 sh(1795107431381, 'azul', 'B5', 'massa celular interna × trofectoderma', 14, 'NEBLI Embriologia 24 (revisão profunda 21/11)', itens=['L14']),
 sh(1793875226975, 'azul', 'B5', 'célula-tronco somática só do próprio tecido', 15, 'NEBLI Patologia 65 (revisão profunda 21/11)', itens=['L15']),
 au('rp-gurdon', '{{c1::Gurdon}} put the nucleus of a <b>differentiated</b> frog cell into an enucleated egg and got a <u>whole animal</u>, so differentiation does not lose genes',
    'R-detalhe', 'B5', 'transferência nuclear de Gurdon', 20, 'Alberts p. 1252-1253; apostila p. 25 (revisão profunda 21/11)',
    extra='Cell types differ in which genes they express, not in which genes they have', itens=['L20'], lacuna=LAC('"revisão profunda 21/11: AnKing, Referências Externas e NEBLI vivo sem card desta relação"')),
 au('rp-genetica-epigenetica', 'A gene silenced <b>epigenetically</b>, by a <u>chromatin change</u>, stays off in the daughter cells but, unlike a mutation, can be reset when the body makes {{c1::germ cells}}',
    'A-aula', 'B5', 'herança genética × epigenética', 23, 'lâmina 23; Alberts p. 412; P1 2022 Q1d (revisão profunda 21/11)',
    extra='<b>Em português</b><br>germ cells = células germinativas<br><br>The mark sits on chromatin, not on the DNA sequence, so it can be erased', itens=['L23', 'RP2', 'RP4'], lacuna=LAC('"revisão profunda 21/11: AnKing, Referências Externas e NEBLI vivo sem card desta relação"')),
 sh(1794629475841, 'azul', 'B5', 'príon replica só a proteína', 24, 'NEBLI Bioquímica 09 (revisão profunda 21/11)', itens=['L24']),
 au('rp-feedback-memoria', 'The form of <b>cell memory</b> found in <u>all species</u>, and probably the most common, is {{c1::positive feedback}}',
    'A-aula', 'B5', 'retroalimentação positiva e memória', 25, 'lâmina 25; Alberts p. 401-402; Liao p. 27 (revisão profunda 21/11)',
    extra='<b>Em português</b><br>positive feedback = retroalimentação positiva<br><br>A brief signal switches on a transcription regulator that activates its own gene<br>Each division gives it to both daughters, so the pattern outlasts the signal', itens=['L25', 'RP2', 'RP4'], lacuna=LAC('"revisão profunda 21/11: AnKing, Referências Externas e NEBLI vivo sem card desta relação"')),
 sh(1792082183634, 'azul', 'B5', 'leitor e escritor de marcas nas histonas', 27, 'NEBLI Biologia Molecular 52 (revisão profunda 21/11)', itens=['L27']),
 sh(1791631345616, 'azul', 'B5', 'heterocromatina constitutiva', 27, 'NEBLI Biologia Molecular 52 (revisão profunda 21/11)', itens=['L27']),
 sh(1791630178145, 'azul', 'B5', 'X inativado pelo Xist', 28, 'NEBLI Biologia Molecular 54 (revisão profunda 21/11)', itens=['L28']),
 sh(1791630178270, 'azul', 'B5', 'Xist cobre o próprio cromossomo', 28, 'NEBLI Biologia Molecular 54 (revisão profunda 21/11)', itens=['L28']),
 au('rp-assim-divisional', ORG('<b>Asymmetry</b> between stem-cell daughters:<br><br><u>Born different</u>: {{c1::divisional}}<br><u>Born alike</u>: {{c1::environmental}}'),
    'A-aula', 'B5', 'assimetria ambiental × divisional', 38, 'lâminas 38 e 40; Alberts p. 1222; P1 2022 Q1e (revisão profunda 21/11)',
    extra='<b>Em português</b><br>divisional asymmetry = assimetria divisional<br>environmental asymmetry = assimetria ambiental<br><br>Divisional: the mother polarizes a determinant and passes it to one daughter<br>Environmental: the niche signals decide which daughter stays a stem cell', itens=['L39', 'RP3', 'RP4'], lacuna=LAC('"revisão profunda 21/11: AnKing, Referências Externas e NEBLI vivo sem card desta relação"')),
 sh(1790980910905, 'azul', 'B5', 'criptas: células-tronco do intestino', 44, 'NEBLI (revisão profunda 21/11)', itens=['L45']),
 sh(1790980913229, 'azul', 'B5', 'Paneth protege as células-tronco', 44, 'NEBLI (revisão profunda 21/11)', itens=['L45']),
 sh(1790980916280, 'azul', 'B5', 'nicho da cripta no cólon', 44, 'NEBLI (revisão profunda 21/11)', itens=['L45']),
 ak('rp-basal-tronco', 1488502261762, 'A-aula', 'B5', 'camada basal da epiderme é a de células-tronco', 46, 'lâmina 46; Liao p. 32 (revisão profunda 21/11)', itens=['L46'], fields_override={'Extra': ''}),
 sh(1794896560786, 'azul', 'B5', 'células basais dividem e sobem', 46, 'NEBLI Histologia 01 (revisão profunda 21/11)', itens=['L46']),
 sh(1794534568633, 'azul', 'B5', 'bloqueio da replicação atinge as células que se dividem', 46, 'NEBLI Biologia Molecular 21; Questões I Q13 (revisão profunda 21/11)', itens=['RP4']),
 sh(1793875230950, 'azul', 'B5', 'hipóxia e VEGF fazem brotar capilares', 47, 'NEBLI Patologia 65 (revisão profunda 21/11)', itens=['L47']),
 sh(1795123623392, 'azul', 'B5', 'nicho osteoblástico × vascular', 49, 'NEBLI Histologia 04 (revisão profunda 21/11)', itens=['L49', 'RP4']),
 sh(1795123626638, 'azul', 'B5', 'mieloide → eritroblasto', 49, 'NEBLI Histologia 04 (revisão profunda 21/11)', itens=['L49']),
 sh(1795123626893, 'azul', 'B5', 'mieloide → mieloblasto', 49, 'NEBLI Histologia 04 (revisão profunda 21/11)', itens=['L49']),
 sh(1795123627144, 'azul', 'B5', 'mieloide → monoblasto', 49, 'NEBLI Histologia 04 (revisão profunda 21/11)', itens=['L49']),
 sh(1795123627393, 'azul', 'B5', 'mieloide → megacarioblasto', 49, 'NEBLI Histologia 04 (revisão profunda 21/11)', itens=['L49']),
 ak('rp-linfoblasto-b', 1480563864179, 'R-detalhe', 'B5', 'linfoblasto B', 49, 'lâmina 49 (revisão profunda 21/11)', itens=['L49'], fields_override={'Text': '<b>Lymphoid stem cells</b> may differentiate into {{c1::B lymphoblasts}}, which mature into <b>naive B cells</b> and then <b>plasma cells</b>', 'Extra': '<img src="3cc3628727cfe2c485b0540e5caf20c4.jpg" style="width:100%;max-width:700px;height:auto">'}),
 ak('rp-linfoblasto-t', 1480563868792, 'R-detalhe', 'B5', 'linfoblasto T', 49, 'lâmina 49 (revisão profunda 21/11)', itens=['L49'], fields_override={'Text': '<b>Lymphoid stem cells</b> may differentiate into {{c1::T lymphoblasts}}, which mature into <b>naive T cells</b> and then <b>CD4<sup>+</sup></b> / <b>CD8<sup>+</sup> T cells</b>', 'Extra': ''}),
 au('rp-blastema', "In a newt's amputated limb, muscle fibres dedifferentiate and form a {{c1::blastema}}, yet their daughters rebuild <b>only muscle</b>",
    'R-detalhe', 'B5', 'blastema e regeneração', 51, 'lâmina 51; Alberts p. 1249 (revisão profunda 21/11)',
    extra='<b>Em português</b><br>blastema = blastema (broto de regeneração)<br>dedifferentiate = desdiferenciar<br><br>Cells keep their origin, so regeneration does not make them pluripotent', itens=['L51'], lacuna=LAC('"revisão profunda 21/11: AnKing, Referências Externas e NEBLI vivo sem card desta relação"')),
 au('rp-ips-fatores', ORG('<b>Yamanaka factors</b> besides Oct4:<br><br><u>Master regulators</u>: {{c1::Sox2}} and {{c1::Klf4}}<br><u>Oncogene</u>: {{c1::c-Myc}}'),
    'A-aula', 'B5', 'fatores de Yamanaka', 56, 'lâmina 56; Alberts p. 1254 (revisão profunda 21/11)',
    extra='<b>Em português</b><br>iPS (induced pluripotent stem) cells = células-tronco de pluripotência induzida<br>Oct4 = octamer-binding transcription factor 4<br>Sox2 = SRY-box 2<br>Klf4 = Krüppel-like factor 4<br>c-Myc = cellular myelocytomatosis oncogene<br><br>Oct4, Sox2 and Klf4 alone can reprogram a fibroblast, so c-Myc is not essential', itens=['L56', 'RP3'], lacuna=LAC('"revisão profunda 21/11: AnKing, Referências Externas e NEBLI vivo sem card desta relação"')),
]

BOLD = {}

for _c in CARDS:
    if _c["kind"] == "compartilhado":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).update({
            "Text": "cópia NEBLI viva associada: o texto já foi reescrito na aula de origem; esta corrida não altera o campo",
            "Extra": "cópia NEBLI viva associada: o verso já foi reescrito na aula de origem; esta corrida não altera o campo"})

_OVP = HERE / "revisao-aplicada.json"
_OV = _json.loads(_OVP.read_text(encoding="utf-8")) if _OVP.exists() else {}
for c in CARDS:
    if c["kind"] == "autoral" and c["key"] in _OV:
        _f, _v = _OV[c["key"]]
        if _f:
            c["text"] = _f
        if _v:
            c["extra"] = _v

for _k, (_f, _v) in _json.loads((HERE / "etapas" / "correcoes-revisor.json").read_text()).items():  # correções da revisão profunda, texto pronto
    _c = next(c for c in CARDS if c["key"] == _k)
    _c["text"], _c["extra"] = _f, _v

_VERDES = []
for _c in CARDS:
    if _c.get("cod", "").startswith("V-p"):
        _VERDES.append(_c["key"])
for _c in CARDS:
    if _c["kind"] not in ("autoral", "compartilhado") and _c["key"].startswith("ak"):
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).setdefault("Extra", _MOT_AK)
        REESCRITA_MOTIVOS[_c["key"]].setdefault("Text", _MOT_AK)
_T6 = {i["id"] for i in _json.loads((HERE / "lista.json").read_text(encoding="utf-8"))["itens"] if i.get("tipo") == "T6"}
for _c in CARDS:
    if _c["kind"] == "autoral" and "<img" not in (_c.get("text", "") + _c.get("extra", "")):
        _c["itens"] = [i for i in _c.get("itens", []) if i not in _T6]
finalizar(CARDS, HERE, BUSCA)
for c in CARDS:
    if c["kind"] == "autoral" and not c.get("busca"):
        c["busca"] = BUSCA + "Para este card: " + c.get("lacuna", "")

VERSO = {}
DUPLICACAO = {"rp-feedback-memoria": "ganho: a retroalimentação positiva é a forma de memória presente em todas as espécies e provavelmente a mais comum (Alberts p. 402); mecanismos-org a lista entre os mecanismos", "rp-ips-fatores": "ganho: os quatro nomes de Yamanaka, que só estavam no verso; as cópias da Biologia Molecular 52 cobram o fato e o risco do c-Myc", "tronco-org": "ganho: as três cópias da Patologia 65 cobram cada tipo isolado; este os compara pelo que geram, como a P1 cobra", "hematopoese-exemplo": "ganho: a cópia da aula 04 cobra as linhagens; este dá a célula hematopoética como exemplo de célula-tronco adulta"}
DUPLICACAO.pop("pseudounipolar_", None)
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"bc02-angiogenese.png": "lâmina 48: rede capilar controle × 60 horas após ferimento, com legendas em inglês e barras de escala, recortada sem o título"}
REVISAO = {}
ESCOPO = {"objetivo": "Diferenciação celular: especialização e sinais, diferenciação × potencialidade, tipos de célula-tronco, herança epigenética, nicho e células-tronco teciduais, reversão e iPS.", "centrais": [["conceitos", "diferenciacao-def", "potencia-inversa"], ["células-tronco", "celula-tronco", "tronco-org"], ["epigenética", "memoria-celular", "mecanismos-org", "metilacao-heranca"], ["controle", "nicho", "teciduais-org"], ["reversão", "reversao", "ips-vantagem"]], "exemplos": ["inativação do X", "Pax4 e diabetes tipo 1"], "outras_aulas": ["hematopoese (aula 04)", "biologia molecular (UC01 e UC03)"]}
ESCOPO["centrais"].append(["núcleo verde: características e reconhecimento cobrados em prova", *_VERDES])
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
