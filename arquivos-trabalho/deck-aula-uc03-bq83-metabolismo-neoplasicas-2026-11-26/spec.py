# Especificação — 83 Metabolismo das células neoplásicas (UC03 P4, Bioquímica; 35 lâminas 2026 + 3 lâminas extras da versão 2024
# + transcrição de 66 páginas). Pipeline v21: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # noqa: F401

PIPELINE_VERSAO = 21
REESCRITA_MOTIVOS = {
    "ak-warburg-def": {"Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5) e largura fixa de 373 px trocada por largura responsiva para ler a 390 px"},
    "ak-enzima-malica-nadph": {"Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5)"},
    "ak-mtor-proto": {"Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5)"},
    "ak-vhl-hif": {"Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5)"},
    "ak-hif-epo": {"Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5)"},
    "ak-caquexia-citocinas": {"Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5)", "Text": "lacuna de quatro citocinas (mais de 3 palavras, MODELOS-AUTORAL B4) reduzida à principal, TNF, que é a do critério da P4 2025; resposta em negrito e pista sublinhada pelo padrão aprovado em 25/11"},
    "ak-caquexia-def": {"Extra": "crédito da figura retirado de baixo da imagem (MODELOS-AUTORAL C5)"},
}
REESCRITA_MOTIVOS["sh-1794420130030"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1794623083122"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1795185232603"] = {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1794625916624"] = {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1794625899665"] = {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1791647346246"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1791743347685"] = {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1792241688923"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1794895116916"] = {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1794896360591"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1791729318861"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1794896361589"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1792241689622"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1794895119387"] = {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1791647347370"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1794896364984"] = {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1794895116464"] = {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1791729319338"] = {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1791729318437"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1791729318607"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1791647348796"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1791743343758"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1792117370323"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1794895134313"] = {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1794895133687"] = {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1792117370072"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1792117368771"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1794895129018"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1794895129865"] = {"Text": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo", "Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS["sh-1792117369823"] = {"Extra": "cópia NEBLI viva associada, alterada antes na corrida da aula de origem (crédito retirado, negrito e verso corrigidos em rodadas de comentários); esta corrida só acrescenta a tag da aula e não muda o campo"}
REESCRITA_MOTIVOS['ak-pfk-atp'] = {**REESCRITA_MOTIVOS.get('ak-pfk-atp', {}), **{'Text': 'sublinhado e itálico dentro da lacuna trocados por negrito na resposta (padrão aprovado por Davi em 25/11)'}}
REESCRITA_MOTIVOS['ak-pdh-fosforilada'] = {**REESCRITA_MOTIVOS.get('ak-pdh-fosforilada', {}), **{'Text': 'itálico dentro da lacuna trocado por negrito na resposta (padrão aprovado em 25/11)'}}
REESCRITA_MOTIVOS['ak-purina-aa'] = {**REESCRITA_MOTIVOS.get('ak-purina-aa', {}), **{'Text': 'lacuna de três aminoácidos com dica numérica dividida em três lacunas de uma palavra no mesmo índice (MODELOS-AUTORAL B4/C4b)'}}
REESCRITA_MOTIVOS['ak-pirimidina-cps2'] = {**REESCRITA_MOTIVOS.get('ak-pirimidina-cps2', {}), **{'Text': 'lacuna de quatro palavras reduzida a synthetase II, mesmo índice (MODELOS-AUTORAL B4)', 'Extra': 'crédito da figura retirado de baixo da imagem (C5)'}}
REESCRITA_MOTIVOS['ak-purina-r5p'] = {**REESCRITA_MOTIVOS.get('ak-purina-r5p', {}), **{'Extra': 'crédito da figura retirado de baixo da imagem (C5)'}}
REESCRITA_MOTIVOS['ak-gpx-gsh'] = {**REESCRITA_MOTIVOS.get('ak-gpx-gsh', {}), **{'Extra': 'crédito retirado e largura fixa das figuras trocada por largura responsiva (legível a 390 px)'}}
REESCRITA_MOTIVOS['ak-pfk-amp'] = {**REESCRITA_MOTIVOS.get('ak-pfk-amp', {}), **{'Extra': 'crédito da figura retirado (C5)'}}
REESCRITA_MOTIVOS['ak-enzimas-reguladoras'] = {**REESCRITA_MOTIVOS.get('ak-enzimas-reguladoras', {}), **{'Extra': 'crédito da figura retirado (C5)'}}
REESCRITA_MOTIVOS['ak-nadph-gsh'] = {**REESCRITA_MOTIVOS.get('ak-nadph-gsh', {}), **{'Extra': 'crédito da figura retirado (C5)'}}
REESCRITA_MOTIVOS['ak-purina-proliferacao'] = {**REESCRITA_MOTIVOS.get('ak-purina-proliferacao', {}), **{'Extra': 'crédito da figura retirado (C5)'}}
REESCRITA_MOTIVOS['sh-1791054013222'] = {**REESCRITA_MOTIVOS.get('sh-1791054013222', {}), **{'Extra': 'cópia NEBLI viva associada, alterada antes na corrida da aula de origem; esta corrida só acrescenta a tag da aula e não muda o campo'}}
REESCRITA_MOTIVOS['sh-1792240995317'] = {**REESCRITA_MOTIVOS.get('sh-1792240995317', {}), **{'Extra': 'cópia NEBLI viva associada, alterada antes na corrida da aula de origem; esta corrida só acrescenta a tag da aula e não muda o campo'}}
REESCRITA_MOTIVOS['sh-1791743339611'] = {**REESCRITA_MOTIVOS.get('sh-1791743339611', {}), **{'Text': 'cópia NEBLI viva associada, alterada antes na corrida da aula de origem; esta corrida só acrescenta a tag da aula e não muda o campo'}}
SECOES_MOTIVO = ("Seções do tema varridas inteiras e decididas card a card em busca/varredura-anking.json e busca/decisoes.json: "
                 "FirstAid Warburg_Effect, Cachexia (neoplasia e nutrição), regulação da glicólise, PDH, via das pentoses, síntese de "
                 "ácidos graxos e radicais livres; a maior parte já tem cópia NEBLI viva na UC01/UC02/UC03 e entra associada.")
SECOES_DA_AULA = [
    "#AK_Step1_v12::#FirstAid::04_Pathology::03_Neoplasia::04_Hallmarks_of_cancer::*Warburg_Effect",
    "#AK_Step1_v12::#FirstAid::04_Pathology::03_Neoplasia::16_Paraneoplastic_syndromes::*Cachexia",
]
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-bq83-20261126a"
SHORT = "bq83"
LESSON = "2026-uc03-bioquimica-83-metabolismo-celulas-neoplasicas"
DECK = "NEBLI::UC03::P4::Bioquímica::83 Metabolismo das células neoplásicas"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (Partes A-H) + GUIA-4 + pipeline v21, 26/11/2026"
IMGS = ("bq83-warburg.png", "bq83-pi3k-glut1.png", "bq83-celula-proliferativa.png", "bq83-pet.png", "bq83-citrato.png",
        "bq83-vias-equilibradas.png", "bq83-nucleotideos.png", "bq83-glutationa.png", "bq83-motilidade.png", "bq83-hif.png",
        "bq83-hif-alvos.png", "bq83-lkb1-ampk.png", "bq83-ampk-alvos.png", "bq83-estroma.png", "bq83-hif-sem-o2.png")
MEDIA = {n: f"img/{n}" for n in IMGS}
BUSCA = ("Três caminhos (26/11/2026): seções de recurso do AnKing (8 seções do tema, decisão por card); palavra-chave em AnKing e "
         "Referências Externas (busca/anking.txt, 31 consultas); significado em todos os acervos com uma consulta por item da lista "
         "(busca/semantica.jsonl). Cópias NEBLI vivas achadas pela tag NEBLI::source e por palavra nas aulas 75, 76, 81 e na "
         "Bioquímica da UC01/UC02/UC03 entram associadas. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'

CARDS = [
 # ── B1 O que é o efeito Warburg (L2–L4) ───────────────────────────────────────────────────────────────────────────────
 ak("ak-warburg-def", 1509581590048, "V-pilar", "A-B1", "efeito Warburg: glicólise + fermentação láctica", 2,
    "HY da seção Warburg_Effect: define o fenômeno que abre a aula", itens=["L2", "EX1", "ALB1"]),
 sh(1794420130030, "verde", "A-B1", "Warburg como marca do câncer (sai da fosforilação oxidativa para a glicólise)", 2,
    "cópia viva da aula 75; HY da seção Warburg_Effect e resposta da P4 2017 4.1", itens=["L2", "P17", "EX1"]),
 au("au-warburg-biomassa",
    "Fermenting glucose to lactate even with plenty of <u>oxygen</u>, because a dividing cell needs carbon for biomass more than maximal ATP, is called {{c1::<b>aerobic glycolysis</b>}}",
    "V-pilar", "A-B1", "porquê do efeito Warburg: biomassa > ATP", 2, "núcleo da aula: a vantagem e o nome (exercícios 1 e 2)",
    extra="Also called the Warburg effect<br>It yields 2 ATP per glucose instead of about 36, but keeps the carbon",
    itens=["L2", "L7", "L11", "EX1", "EX2"], porque_no_card="because a dividing cell needs carbon for biomass more than maximal ATP",
    lacuna="AnKing Warburg_Effect só define (glicólise + lactato); nenhum card diz por que a célula que divide prefere biomassa a ATP"),
 au("au-sinal-crescimento",
    "In a multicellular organism, <u>abundant nutrients</u> switch a cell to proliferative metabolism (glucose → biomass + lactate) only when a {{c1::<b>growth factor</b>}} signal arrives; otherwise the cell oxidizes glucose to CO2",
    "A-aula", "A-B1", "metabolismo proliferativo × quiescente depende de sinal", 3, "lâmina 3: célula de organismo multicelular só prolifera com sinal",
    extra="A unicellular organism needs only abundant nutrients",
    itens=["L3"], porque_no_card="switch a cell to proliferative metabolism (glucose → biomass + lactate)",
    lacuna="busca por proliferative metabolism/growth factor/quiescent nos acervos: nenhum card contrasta proliferativo × quiescente"),
 au("au-85-lactato",
    "With or without O2, a proliferating tumor sends about {{c1::<b>85</b>}}% of its pyruvate to <u>lactate</u> and only about 5% into mitochondrial oxidation",
    "A-aula", "A-B1", "leitura da figura do efeito Warburg", 4, "figura central da aula (lâmina 4), repetida na lâmina 11",
    extra="Differentiated tissue makes lactate only when O2 is missing, because pyruvate then cannot enter the mitochondria" + IMG("bq83-warburg.png", 820),
    itens=["L4", "AL1133"], porque_no_card="because pyruvate then cannot enter the mitochondria", lacuna="nenhum card de acervo traz a partição 85% / 5% nem a comparação com o tecido diferenciado"),
 sh(1792117367771, "rosa", "A-B1", "célula hipóxica faz glicólise anaeróbia e acumula ácido láctico", 4,
    "contraste do tecido diferenciado sem O2 (lâmina 4)", itens=["L4"]),
 au("au-proliferacao-geral",
    "Aerobic glycolysis is not unique to cancer: {{c1::<b>embryonic stem</b>}} cells and activated lymphocytes do it too, because any <u>fast-dividing</u> cell needs biomass",
    "A-aula", "A-B1", "outras células que fazem glicólise aeróbica", 4, "exercício 3 e fala da professora (p. 4 e 18)",
    extra="That is why inflammation can also light up on FDG-PET",
    itens=["T4a", "EX3", "T18c"], porque_no_card="because any fast-dividing cell needs biomass",
    lacuna="busca por embryonic stem cells/lymphocyte aerobic glycolysis: nenhum card nos acervos"),
 sh(1794624644402, "rosa", "A-B1", "sistemas de energia do músculo: glicólise até lactato no esforço", 4,
    "base do exercício 4 (exercício intenso × tumor)", itens=["T8", "EX4"]),
 au("au-musculo-tumor",
    "In a sprint, muscle ferments glucose to lactate because {{c1::<b>oxygen</b>}} <u>cannot arrive in time</u>; a tumor ferments even when it can",
    "A-aula", "A-B1", "semelhança e diferença com o exercício intenso", 4, "exercício 4 e fala (p. 8)",
    extra="Same pathway, different cause: lack of O2 in the muscle, a growth program in the tumor",
    itens=["T8", "EX4"], porque_no_card="muscle ferments glucose to lactate because",
    lacuna="o card de sistemas de energia do músculo não compara com o tumor"),
 # ── B2 hipóxia não é a causa inicial (L5) ─────────────────────────────────────────────────────────────────────────────
 au("au-hipoxia-tardia",
    "Hypoxia cannot start the Warburg effect: leukemic cells and lung tumors, <u>with plenty of O2</u>, already ferment glucose, and tumor hypoxia appears {{c1::<b>late</b>}}",
    "A-aula", "A-B2", "hipóxia é evento tardio", 5, "lâmina 5 e fala (p. 10): a hipótese antiga e por que caiu",
    extra="It comes once growth outpaces the vessels<br>Then it reinforces glycolysis through HIF-1",
    itens=["L5", "T10"], porque_no_card="Hypoxia cannot start the Warburg effect: leukemic cells and lung tumors",
    lacuna="nenhum card de acervo discute a hipótese da hipóxia como causa do efeito Warburg"),
 # ── B3 proliferar exige biomassa; sinalização (L6–L8) ─────────────────────────────────────────────────────────────────
 au("au-requisitos",
    "To divide, a cell must <u>take up</u> glucose, amino acids, lipids and nucleotides and turn them into {{c1::<b>biomass</b>}}, so anabolism also makes free radicals it must neutralize",
    "A-aula", "A-B3", "o que a proliferação exige", 6, "lâmina 6: os três requisitos da proliferação",
    extra="It also has to replicate its DNA",
    itens=["L6"], porque_no_card="so anabolism also makes free radicals it must neutralize",
    lacuna="busca por cell proliferation requirements/biomass nos acervos: nenhum card"),
 au("au-pi3k-glut1",
    ORG("From growth factor to <b>glucose uptake</b>:<br><br>receptor tyrosine kinase activates {{c1::<b>PI3K</b>}} → PIP3<br>PDK1 activates {{c1::<b>AKT</b>}}<br>AKT moves {{c2::<b>GLUT1</b>}} to the membrane"),
    "V-pilar", "A-B3", "via RTK → PI3K → AKT → GLUT1", 8, "lâmina 8: primeira via alterada no tumor (fala p. 16)",
    extra="AKT also activates hexokinase<br>A mutated receptor (oncogene) keeps it on without ligand" + IMG("bq83-pi3k-glut1.png", 820),
    itens=["L8", "T16", "AL1150"], porque_no_card="receptor tyrosine kinase activates PI3K → PIP3",
    lacuna="AnKing tem PI3K/Akt só como alvo de fármaco; nenhum card liga a via ao GLUT1"),
 sh(1795185228755, "azul", "A-B3", "PTEN remove PIP3; sem ele Akt/mTOR fica ligado", 8, "cópia viva da aula 76; freio da via da lâmina 8",
    itens=["L8", "AL1150"]),
 sh(1795185229002, "rosa", "A-B3", "PTEN mutado → mTOR hiperativo", 8, "cópia viva da aula 76", itens=["AL1150"]),
 sh(1795185232603, "rosa", "A-B3", "HER2 é receptor de fator de crescimento (proto-oncogene)", 8, "cópia viva da aula 76; HER2 citado na fala (p. 16)",
    itens=["T16"]),
 # ── B4 glicose e glutamina, PET, vantagem, caquexia (L9–L11) ──────────────────────────────────────────────────────────
 au("au-destinos",
    ORG("Fates in a <b>proliferating cell</b>:<br><br>glucose-6-P → {{c1::<b>ribose</b>}} and NADPH (pentose phosphate pathway)<br>glycolytic 3-carbon → {{c1::<b>serine</b>}}<br>pyruvate → {{c2::<b>lactate</b>}}, exported by MCT<br>glutamine → refills the {{c2::<b>TCA</b>}} cycle"),
    "V-pilar", "A-B4", "destinos da glicose e da glutamina na célula proliferativa", 9, "lâmina 9: mapa do metabolismo proliferativo",
    extra="Each branch removes carbon, so less is burned to CO2" + IMG("bq83-celula-proliferativa.png", 820),
    itens=["L9", "T18a", "P19"], porque_no_card="Each branch removes carbon, so less is burned to CO2",
    lacuna="acervos têm a via das pentoses e o lactato isolados; nenhum organiza os destinos na célula proliferativa"),
 sh(1794895118132, "rosa", "A-B4", "produto da via das pentoses por tecido: células que dividem guardam ribose-5-P", 9,
    "cópia viva da UC02 Bioquímica 11; ribose para nucleotídeos", itens=["L9", "L15"]),
 au("au-glutamina",
    "Citrate leaving the mitochondria for lipid synthesis <u>drains the TCA cycle</u>, so tumors refill it with {{c1::<b>glutamine</b>}}, which enters as α-ketoglutarate",
    "V-pilar", "A-B4", "por que o tumor consome glutamina (anaplerose)", 9, "fala p. 18 e 34, lâmina 20, exercício 9",
    extra="This refilling is called anaplerosis<br>Glutamine also gives nitrogen and aspartate for nucleotides",
    itens=["T18b", "T34a", "T18a", "EX9", "L20"], porque_no_card="so tumors refill it with",
    lacuna="AnKing só traz glutamina como transporte de amônia e substrato renal; nenhum card de anaplerose tumoral"),
 sh(1794625914601, "rosa", "A-B4", "intermediários do ciclo de Krebs retirados para biossíntese", 9, "cópia viva da UC01 Krebs: o que a glutamina repõe",
    itens=["T34a", "AP2", "L15"]),
 au("au-mitocondria",
    "The Warburg effect is not caused by broken mitochondria: most tumors need them intact, because the TCA cycle <u>still exports</u> {{c1::<b>citrate</b>}} for lipids and aspartate for nucleotides",
    "A-aula", "A-B4", "Warburg não é disfunção mitocondrial", 9, "apostila guia BM p. 62 e flashcard de veterano (mitocôndria funcional)",
    extra="Only a few tumors carry mutations in mitochondrial enzymes",
    itens=["AP2", "AP1"], porque_no_card="because the TCA cycle still exports citrate for lipids and aspartate for nucleotides",
    lacuna="nenhum card de acervo nega a hipótese da mitocôndria defeituosa"),
 sh(1794625916624, "rosa", "A-B4", "piruvato → oxaloacetato pela piruvato carboxilase", 9,
    "cópia viva da UC01 Krebs; apostila p. 62: segunda entrada do carbono da glicose no ciclo", itens=["AP1"]),
 sh(1794625899665, "rosa", "A-B4", "piruvato → acetil-CoA pela piruvato desidrogenase", 9,
    "cópia viva da UC01 Krebs; apostila p. 62: via predominante nos tumores", itens=["AP1"]),
 sh(1795185225102, "verde", "A-B4", "PET acende o tumor pela captação de fluorodesoxiglicose", 10,
    "cópia viva da aula 76; lâmina 10 e Alberts 2-93", itens=["L10", "ALB2"]),
 au("au-fdg",
    "<b>FDG</b> enters through GLUT and is phosphorylated by {{c1::<b>hexokinase</b>}}, but cannot continue glycolysis, so it is trapped in cells that take up the most glucose",
    "A-aula", "A-B4", "por que o FDG marca o tumor", 10, "lâmina 10; Lehninger Quadro 14-1 p. 587",
    extra="Kidneys and bladder also light up because FDG is excreted in urine" + IMG("bq83-pet.png", 760),
    itens=["L10", "LV587", "ALB2"], porque_no_card="but cannot continue glycolysis, so it is trapped",
    lacuna="o card de PET da aula 76 diz que o tumor capta mais; nenhum explica o aprisionamento pela hexoquinase"),
 sh(1791647346246, "rosa", "A-B4", "GLUT-1 é transportador independente de insulina", 10, "cópia viva da UC03 BQ25; Lehninger p. 586",
    itens=["LV586"]),
 au("au-glut-insulina",
    "Tumors raise glucose uptake by overexpressing GLUT1 and GLUT3, transporters that <u>work without</u> {{c1::<b>insulin</b>}}, so uptake escapes the body's control",
    "A-aula", "A-B4", "como o tumor aumenta a captação de glicose", 10, "Lehninger p. 586; exercício 5",
    extra="The more aggressive the tumor, the higher its glycolytic rate<br>Some tumors import glucose 100 times faster than neighbors",
    itens=["LV586", "EX5", "AL1133", "T18a"], porque_no_card="so uptake escapes the body's control",
    lacuna="o AnKing de GLUT-1 só lista onde ele está; nenhum card relaciona GLUT1/3 ao tumor"),
 sh(1794624642005, "azul", "A-B4", "glicólise anaeróbia rende 2 ATP por glicose", 11, "cópia viva da UC01 Glicólise; número da lâmina 11",
    itens=["L11"]),
 au("au-caquexia-gliconeo",
    "A tumor that consumes glucose avidly makes the liver run {{c1::<b>gluconeogenesis</b>}} from <u>muscle amino acids</u>, so muscle wastes: a root of cancer cachexia",
    "V-prova", "A-B4", "caquexia pelo consumo de glicose", 11, "fala (p. 2 e 6) e prova P4 2024 2.2 / 2025 2.5",
    extra="This is the Warburg side of cachexia; the other is inflammatory cytokines",
    itens=["CAQ1", "P24", "P25"], porque_no_card="so muscle wastes: a root of cancer cachexia",
    lacuna="AnKing de caquexia só traz citocinas e proteassoma; nenhum liga o consumo de glicose à gliconeogênese muscular"),
 sh(1791647345871, "rosa", "A-B4", "no jejum prolongado a proteína muscular alimenta a gliconeogênese", 11,
    "cópia viva da UC01 Gliconeogênese; base do mecanismo da caquexia", itens=["CAQ1"]),
 au("au-caquexia-org",
    ORG("<b>Cancer cachexia</b> mechanisms:<br><br>glucose drained by the tumor: {{c1::<b>Warburg</b>}} effect<br>main cytokine: {{c1::<b>TNF-α</b>}}<br>muscle breakdown: {{c2::<b>ubiquitin-proteasome</b>}}<br>peripheral {{c2::<b>insulin</b>}} resistance"),
    "V-pilar", "A-B4", "organizador da caquexia (critério da P4 2025)", 11, "prova P4 2025 2.5: dois principais e dois secundários",
    extra="The first two are the main ones in the exam criterion",
    itens=["P25", "P24", "VET2", "VET3", "CAQ1"], porque_no_card="glucose drained by the tumor: Warburg effect",
    lacuna="AnKing tem a caquexia por citocinas, mas não o conjunto com o efeito Warburg e a resistência à insulina"),
 ak("ak-caquexia-citocinas", 1518398718435, "V-prova", "A-B4", "citocinas ativam a via ubiquitina-proteassoma na caquexia", 11,
    "HY 1 da seção Cachexia; mecanismo secundário do critério da P4 2025", itens=["P25", "VET3", "P24"]),
 ak("ak-caquexia-def", 1518398479841, "A-aula", "A-B4", "caquexia: perda de peso, atrofia muscular e fadiga em doença crônica", 11,
    "HY 1 da seção Cachexia; define o que a prova pede para explicar", itens=["P24", "CAQ1"]),
 sh(1791743347685, "azul", "A-B4", "TNF-α dos macrófagos medeia caquexia", 11, "cópia viva da UC03 Imuno 37; mecanismo principal do critério",
    itens=["VET2", "P25"]),
 sh(1791780360756, "rosa", "A-B4", "TNF e IL-1 tiram o apetite", 11, "cópia viva da UC03 Pato 38; anorexia do gabarito P4 2024",
    itens=["P24"]),
 # ── B5 ATP, AMP, AMPK (L12–L14) ──────────────────────────────────────────────────────────────────────────────────────
 au("au-adenilato",
    "When ATP dips, tumor cells restore it with {{c1::<b>adenylate kinase</b>}} (<u>2 ADP → ATP + AMP</u>), but the AMP made drives AMPK activation",
    "A-aula", "A-B5", "adenilato quinase repõe ATP e gera AMP", 12, "lâmina 12 e fala (p. 24)",
    extra="So tumors keep ATP high, but not excessive",
    itens=["L12"], porque_no_card="but the AMP made drives AMPK activation",
    lacuna="busca adenylate kinase/myokinase: nenhum card nos acervos"),
 sh(1792241688348, "azul", "A-B5", "AMPK ativada por AMP/ATP alto liga catabolismo e desliga biossíntese", 13,
    "cópia viva da UC03 BQ16; base da lâmina 13", itens=["L13", "T24", "EX10"]),
 au("au-lkb1",
    "The <u>tumor-suppressor</u> kinase {{c1::<b>LKB1</b>}} activates AMPK, which inhibits mTOR, induces autophagy and blocks the Warburg effect, so tumors keep AMP low",
    "V-pilar", "A-B5", "LKB1 → AMPK freia o crescimento", 13, "lâmina 13 e fala (p. 24): por que é supressor tumoral",
    extra="AMPK depends on AMP, not on cyclic AMP like PKA",
    itens=["L13", "EX10"], porque_no_card="which inhibits mTOR, induces autophagy and blocks the Warburg effect, so tumors keep AMP low",
    lacuna="busca LKB1 em todos os acervos: nenhum card"),
 au("au-ampk-alvos",
    ORG("<b>AMPK</b> spares ATP by phosphorylating:<br><br>fatty acid synthesis: {{c1::<b>acetyl-CoA carboxylase</b>}}<br>cholesterol synthesis: {{c1::<b>HMG-CoA reductase</b>}}<br>growth signaling: {{c2::<b>mTORC1</b>}}"),
    "A-aula", "A-B5", "alvos anabólicos da AMPK", 13, "figura da lâmina 13 (alvos da AMPK)",
    extra="It also turns on autophagy and fatty acid oxidation",
    itens=["T24"], porque_no_card="AMPK spares ATP by phosphorylating:",
    lacuna="os cards de AMPK nos acervos falam de metformina; nenhum lista os alvos"),
 sh(1792241688923, "rosa", "A-B5", "metformina ativa AMPK", 14, "cópia viva da UC03 BQ16; lâmina 14", itens=["L14", "EX7"]),
 au("au-metformina",
    "Using metformin, <u>a diabetes drug</u>, against tumors because the AMPK it activates brakes PI3K/Akt/mTOR is an example of {{c1::<b>drug repurposing</b>}}",
    "R-detalhe", "A-B5", "metformina antitumoral", 14, "lâmina 14 (título) e exercício 7",
    itens=["L14", "EX7"], porque_no_card="because the AMPK it activates brakes PI3K/Akt/mTOR",
    lacuna="o card de metformina dos acervos é sobre gliconeogênese hepática"),
 ak("ak-mtor-proto", 1495635688466, "A-aula", "A-B5", "mTOR é proto-oncogene", 13,
    "apostila p. 62: mTOR ativado de forma aberrante no tumor", itens=["AP4"]),
 # ── B6 destino do carbono (L15–L22) ──────────────────────────────────────────────────────────────────────────────────
 au("au-precursores",
    ORG("Glucose carbons kept for <b>biomass</b> instead of ATP:<br><br>acetyl-CoA → {{c1::<b>fatty acids</b>}}<br>glycolytic intermediates → nonessential {{c1::<b>amino acids</b>}}<br>ribose → {{c1::<b>nucleotides</b>}}"),
    "V-pilar", "A-B6", "precursores macromoleculares", 15, "lâmina 15",
    itens=["L15"], porque_no_card="Glucose carbons kept for biomass instead of ATP",
    lacuna="nenhum card de acervo reúne os três destinos biossintéticos da glicose"),
 sh(1794895116916, "rosa", "A-B6", "via das pentoses fornece ribose-5-fosfato", 15, "cópia viva da UC02 Bioquímica 11", itens=["L15"]),
 au("au-90-lactato",
    "About {{c1::<b>90</b>}}% of the glucose a tumor cell takes up leaves as <u>lactate or alanine</u>",
    "A-aula", "A-B6", "fração da glicose excretada", 15, "lâmina 15 (número dado em negrito)",
    extra="For glutamine the figure is about 60%<br>Dumping excess carbon keeps NAD+ regenerated and glycolysis flowing",
    itens=["T28"], lacuna="nenhum card nos acervos traz essas frações"),
 au("au-palmitato",
    "Making one <b>palmitate</b> costs only {{c1::<b>7</b>}} ATP but {{c1::<b>14</b>}} NADPH (plus 8 acetyl-CoA)",
    "V-pilar", "A-B6", "a conta do palmitato", 18, "lâminas 16–18: a conta que mostra que o gargalo é NADPH",
    extra="ATP only makes malonyl-CoA; NADPH drives both reductions of each turn<br>One oxidized glucose covers that ATP fivefold, but about 7 must feed the pentose pathway",
    itens=["L18"], lacuna="AnKing tem palmitato de 16 carbonos e as enzimas, mas não o custo em ATP e NADPH"),
 sh(1794896360591, "azul", "A-B6", "acetil-CoA carboxilase requer ATP, biotina e CO2", 17, "cópia viva da UC02 Lipídios; onde o ATP entra",
    itens=["L17"]),
 sh(1791729318861, "rosa", "A-B6", "acetil-CoA → malonil-CoA pela acetil-CoA carboxilase", 17, "cópia viva da UC03 BQ33; lâmina 17", itens=["L17"]),
 sh(1794896361589, "azul", "A-B6", "ácido graxo sintase usa NADPH", 17, "cópia viva da UC02 Lipídios; onde o NADPH entra", itens=["L17"]),
 sh(1792241689622, "rosa", "A-B6", "acetil-CoA carboxilase é a enzima limitante", 17, "cópia viva da UC03 BQ16", itens=["L17"]),
 au("au-excesso-atp",
    "If a tumor cell oxidized all its glucose, the excess ATP would <u>allosterically inhibit</u> {{c1::<b>PFK-1</b>}} and pyruvate kinase, so the flow that feeds biomass would stop",
    "V-pilar", "A-B6", "por que excesso de ATP atrapalha", 19, "lâmina 19, fala (p. 32) e exercício 10",
    extra="Too little ATP is no better: AMP rises and AMPK brakes growth",
    itens=["L19", "EX10", "LV585"], porque_no_card="so the flow that feeds biomass would stop",
    lacuna="o card vivo de ATP alto diz que a glicólise acompanha a fosforilação oxidativa, não o que isso custa ao tumor"),
 sh(1794547302107, "azul", "A-B6", "ATP e NADH altos freiam glicólise, PDH e Krebs", 19, "cópia viva da UC01 Krebs; base da lâmina 19",
    itens=["L19", "LV585"]),
 sh(1791647345394, "rosa", "A-B6", "PDH ativada por ADP, Ca2+ e NAD+/NADH alto", 19, "cópia viva da UC03 BQ25; regulação da PDH (lâmina 19)",
    itens=["T32"]),
 au("au-nadph-fontes",
    ORG("<b>NADPH</b> sources for tumor lipid synthesis:<br><br>glucose-6-P oxidation: {{c1::<b>pentose phosphate</b>}} pathway<br>malate → pyruvate: {{c1::<b>malic enzyme</b>}}<br>glutamate → α-ketoglutarate: {{c1::<b>glutamate dehydrogenase</b>}}"),
    "V-pilar", "A-B6", "fontes de NADPH", 20, "lâmina 20 e fala (p. 34)",
    itens=["L20"], porque_no_card="NADPH sources for tumor lipid synthesis:",
    lacuna="AnKing tem pentoses + enzima málica; a glutamina como fonte de NADPH não está em nenhum acervo"),
 ak("ak-enzima-malica-nadph", 1475896534611, "A-aula", "A-B6", "enzima málica gera NADPH", 20, "seção Fatty_Acid_Synthesis; lâmina 20",
    itens=["L20"]),
 sh(1794896364984, "azul", "A-B6", "NADPH da síntese de ácido graxo vem da via das pentoses e da enzima málica", 20,
    "cópia viva da UC02 Lipídios; HY da seção", itens=["L20"]),
 au("au-ldh",
    "Blocking <u>lactate dehydrogenase</u> slows tumors because they can no longer regenerate {{c1::<b>NAD+</b>}} for glycolysis or dump excess carbon as lactate",
    "A-aula", "A-B6", "por que a LDH é essencial ao tumor", 20, "lâmina 20 (2024), fala (p. 33–34) e exercício 6",
    extra="Glyceraldehyde-3-phosphate dehydrogenase needs NAD+ to keep glycolysis going",
    itens=["T33", "EX6"], porque_no_card="because they can no longer regenerate NAD+ for glycolysis",
    lacuna="o card vivo de LDH só nomeia a reação piruvato → lactato"),
 sh(1791647351570, "rosa", "A-B6", "LDH converte piruvato em lactato", 20, "cópia viva da UC01 Glicólise", itens=["EX6", "T33"]),
 au("au-citrato",
    "<u>High ATP/ADP and NADH/NAD+</u> inhibit {{c1::<b>isocitrate dehydrogenase</b>}}, so citrate builds up and leaves for the cytosol, where ATP-citrate lyase yields acetyl-CoA for lipids",
    "V-pilar", "A-B6", "acúmulo de citrato para lipídios", 21, "lâmina 21",
    extra="Blocking ATP-citrate lyase slows tumor growth" + IMG("bq83-citrato.png", 600),
    itens=["L21"], porque_no_card="so citrate builds up and leaves for the cytosol",
    lacuna="AnKing tem a lançadeira de citrato e a citrato liase, não por que o citrato acumula no tumor"),
 sh(1791729318437, "rosa", "A-B6", "citrato sai da mitocôndria pela lançadeira", 21, "cópia viva da UC03 BQ33", itens=["L21"]),
 sh(1791729318607, "azul", "A-B6", "ATP-citrato liase gera acetil-CoA + oxaloacetato no citosol", 21, "cópia viva da UC03 BQ33; alvo da lâmina 21",
    itens=["L21", "EX11"]),
 sh(1791647348796, "rosa", "A-B6", "citrato e insulina ativam a acetil-CoA carboxilase", 21, "cópia viva da UC03 BQ25", itens=["L21"]),
 au("au-vias-equilibradas",
    ORG("Tuning tumor metabolism toward <b>biomass</b>:<br><br>speeds glucose uptake and glycolysis: {{c1::<b>PI3K/AKT</b>}}<br>low-activity isoform damming glycolytic intermediates: {{c1::<b>PKM2</b>}}<br>turns on glutaminolysis: {{c2::<b>MYC</b>}}<br>must stay off: {{c2::<b>AMPK</b>}}"),
    "A-aula", "A-B6", "pontos de controle equilibrados", 22, "lâmina 22 e flashcard de veterano (PI3K/AKT, MYC)",
    extra=IMG("bq83-vias-equilibradas.png", 820),
    itens=["L22"], porque_no_card="low-activity isoform damming glycolytic intermediates:",
    lacuna="PKM2 e MYC/glutaminólise não aparecem em nenhum acervo"),
 au("au-alvos",
    ORG("Metabolic weak points studied as <b>anticancer targets</b>:<br><br>first glycolytic step: {{c1::<b>hexokinase</b>}}<br>NAD+ regeneration: {{c1::<b>lactate dehydrogenase</b>}}<br>cytosolic acetyl-CoA: {{c2::<b>ATP-citrate lyase</b>}}<br>glutamine use: {{c2::<b>glutaminase</b>}}"),
    "R-org", "A-B6", "alvos metabólicos", 22, "exercício 11, lâminas 20–21 e Lehninger p. 587",
    extra="Normal dividing cells share these pathways, hence side effects",
    itens=["EX11", "EX8"], porque_no_card="Normal dividing cells share these pathways, hence side effects",
    lacuna="nenhum card de acervo reúne os alvos metabólicos"),
 au("au-idh",
    "Mutant IDH1/2 makes the <u>oncometabolite</u> {{c1::<b>2-hydroxyglutarate</b>}}, which inhibits α-ketoglutarate-dependent TET enzymes, so DNA becomes hypermethylated and differentiation stalls",
    "R-detalhe", "A-B6", "oncometabólito 2-HG", 22, "flashcard de veterano (oncometabólitos)",
    extra="IDH is isocitrate dehydrogenase",
    itens=["VET1"], porque_no_card="so DNA becomes hypermethylated and differentiation stalls",
    lacuna="busca IDH/2-hydroxyglutarate: nenhum card nos acervos"),
 # ── B7 nucleotídeos e heterogeneidade (L23–L24) ──────────────────────────────────────────────────────────────────────
 au("au-nucleotideos",
    ORG("Amino acids a tumor takes up to build <b>nucleotide</b> rings:<br><br>purines and pyrimidines: glutamine and {{c1::<b>aspartate</b>}}<br>purines only: {{c1::<b>glycine</b>}}"),
    "A-aula", "A-B7", "aminoácidos para bases nitrogenadas", 23, "lâmina 23",
    extra=IMG("bq83-nucleotideos.png", 820),
    itens=["L23"], porque_no_card="Amino acids a tumor takes up to build nucleotide rings:",
    lacuna="o card vivo de átomos da purina não traz as pirimidinas nem a captação pelo tumor"),
 sh(1794532901711, "rosa", "A-B7", "átomos do anel da purina por fonte", 23, "cópia viva da UC01 Ácidos nucleicos", itens=["L23"]),
 au("au-lactato-vizinhas",
    "In a heterogeneous tumor, oxygenated and stromal cells <u>take up the lactate</u> exported by hypoxic cells and turn it back into {{c1::<b>pyruvate</b>}}, so lactate becomes their fuel",
    "A-aula", "A-B7", "lactato reaproveitado por células vizinhas", 24, "lâmina 24 e fala (p. 42)",
    extra="Lactate dehydrogenase works in reverse in these cells",
    itens=["L24"], porque_no_card="so lactate becomes their fuel",
    lacuna="nenhum card de acervo trata o lactato como combustível de células vizinhas"),
 # ── B8 progressão, estroma, ROS (L25–L28) ────────────────────────────────────────────────────────────────────────────
 au("au-estroma",
    ORG("When tumor growth <b>outpaces</b> its vessels:<br><br>low O2 and lactate → {{c1::<b>VEGF</b>}} → angiogenesis<br>self-digestion for amino acids: {{c1::<b>autophagy</b>}}<br>extracellular matrix protein taken in by {{c2::<b>macropinocytosis</b>}}<br>TGF-β → {{c2::<b>epithelial-mesenchymal</b>}} transition<br>low O2 → {{c3::<b>HIF-1</b>}}"),
    "V-pilar", "A-B8", "interação com o estroma e hipóxia", 25, "lâmina 25 (cinco consequências)",
    itens=["L25", "T44a"], porque_no_card="low O2 and lactate → VEGF → angiogenesis",
    lacuna="nenhum acervo organiza as consequências da hipóxia e do estroma para o tumor"),
 sh(1794545470387, "rosa", "A-B8", "autofagia como resposta de sobrevivência à falta de nutrientes", 25, "cópia viva da UC01 Morte celular",
    itens=["T44a"]),
 sh(1795228418560, "rosa", "A-B8", "transição epitélio-mesenquimal no carcinoma", 25, "cópia viva da aula 82; TGF-β → TEM (lâmina 25)",
    itens=["L25"]),
 au("au-nadh-ros",
    "Intense glycolysis and biomass synthesis raise a tumor cell's {{c1::<b>NADH/NAD+</b>}} ratio, so more <u>electrons leak</u> from the respiratory chain to O2 as superoxide",
    "A-aula", "A-B8", "por que o tumor gera mais radicais", 26, "lâmina 26 e fala (p. 46)",
    extra="O2 needs 4 electrons to become water; one at a time forms radicals<br>NADPH oxidases (NOX) also make superoxide",
    itens=["L26"], porque_no_card="so more electrons leak from the respiratory chain to O2 as superoxide",
    lacuna="os cards de radicais livres não ligam o NADH/NAD+ alto ao vazamento de elétrons"),
 sh(1792117368023, "azul", "A-B8", "O2 que recebe um elétron vira superóxido", 26, "cópia viva da UC03 Pato 09", itens=["L26"]),
 sh(1792117368271, "rosa", "A-B8", "dois elétrons: peróxido de hidrogênio", 26, "cópia viva da UC03 Pato 09", itens=["L26"]),
 sh(1792117368524, "rosa", "A-B8", "três elétrons: radical hidroxila", 26, "cópia viva da UC03 Pato 09", itens=["L26", "L28"]),
 sh(1791780361432, "rosa", "A-B8", "NADPH oxidase converte O2 em superóxido", 26, "cópia viva da UC03 Pato 38; NOX da lâmina 26", itens=["L26"]),
 sh(1794577996191, "rosa", "A-B8", "estresse oxidativo quando a produção supera as defesas", 26, "cópia viva da UC01 Cadeia respiratória",
    itens=["L26", "L27"]),
 au("au-adaptacao",
    ORG("Adaptations that let tumor cells survive <u>hypoxia, acid and ROS</u>:<br><br>{{c1::<b>antioxidant</b>}} defenses switched on<br>motility {{c1::<b>plasticity</b>}}<br>resistance to {{c1::<b>apoptosis</b>}}, which also leads to drug resistance"),
    "A-aula", "A-B8", "mecanismos de adaptação", 27, "lâmina 27",
    extra="Driven by transcription factors such as NF-κB, HIF-1α and Nrf2",
    itens=["L27"], porque_no_card="which also leads to drug resistance",
    lacuna="nenhum acervo traz o conjunto de adaptações do tumor ao ambiente hostil"),
 au("au-motilidade",
    "A <u>large-mesh</u> matrix favors {{c1::<b>amoeboid</b>}} migration (few integrin adhesions, Rho/ROCK), while a <u>dense</u> matrix favors {{c1::<b>mesenchymal</b>}} migration, because the cell must digest the mesh with MMPs",
    "R-detalhe", "A-B8", "rigidez da matriz e estilo de migração", 27, "lâmina 27 da versão 2024 e fala (p. 47–52)",
    extra="Losing adhesion molecules and changing matrix stiffness let the tumor cell move" + IMG("bq83-motilidade.png", 760),
    itens=["F60p27", "F60p24", "T48"], porque_no_card="because the cell must digest the mesh with MMPs",
    lacuna="busca amoeboid/mesenchymal migration: nenhum card nos acervos"),
 au("au-glutationa",
    "Tumors also need the pentose pathway as an antioxidant: its <u>NADPH</u> lets {{c1::<b>glutathione reductase</b>}} regenerate GSH, which glutathione peroxidase spends to destroy H2O2",
    "V-pilar", "A-B8", "glutationa e NADPH", 28, "lâmina 28 e apostila p. 62 (NADPH antioxidante)",
    extra="Without GSH, hydroxyl radicals damage lipids, proteins and DNA" + IMG("bq83-glutationa.png", 700),
    itens=["L28", "AP3"], porque_no_card="Tumors also need the pentose pathway as an antioxidant:",
    lacuna="os cards de glutationa estão ligados à hemácia, não à necessidade do tumor"),
 sh(1794895134313, "azul", "A-B8", "GSSG volta a GSH pela glutationa redutase", 28, "cópia viva da UC02 Bioquímica 11", itens=["L28"]),
 sh(1794895133687, "rosa", "A-B8", "GSH vira GSSG pela glutationa peroxidase", 28, "cópia viva da UC02 Bioquímica 11", itens=["L28"]),
 sh(1792117370072, "azul", "A-B8", "catalase e glutationa peroxidase reduzem H2O2", 28, "cópia viva da UC03 Pato 09", itens=["L28"]),
 sh(1794895120673, "rosa", "A-B8", "NADPH da via das pentoses mantém a glutationa reduzida", 28, "cópia viva da UC02 Bioquímica 11", itens=["L28"]),
 sh(1792117368771, "rosa", "A-B8", "radical hidroxila é o mais danoso", 28, "cópia viva da UC03 Pato 09", itens=["L28"]),
 # ── B9 HIF-1 (L29–L34) ───────────────────────────────────────────────────────────────────────────────────────────────
 au("au-hif-normoxia",
    "In normoxia, {{c1::<b>prolyl hydroxylases</b>}} <u>use O2</u> to hydroxylate HIF-1α, so VHL can ubiquitinate it for proteasomal degradation",
    "V-pilar", "A-B9", "sensor de O2: degradação do HIF-1α", 30, "lâmina 30 e fala (p. 56)",
    extra="Mitochondrial ROS in hypoxia inhibit these enzymes and stabilize HIF-1α" + IMG("bq83-hif.png", 760),
    itens=["L30", "AP3"], porque_no_card="so VHL can ubiquitinate it for proteasomal degradation",
    lacuna="AnKing tem VHL → HIF no carcinoma renal, sem a hidroxilação dependente de O2"),
 au("au-hif-hipoxia",
    "In hypoxia, HIF-1α <u>escapes degradation</u>, so it reaches the nucleus, binds {{c1::<b>HIF-1β</b>}} and turns on genes for glycolysis, angiogenesis and erythropoiesis",
    "V-pilar", "A-B9", "o que o HIF-1 liga", 30, "lâmina 30 e Lehninger p. 586",
    extra="A good anticancer target, since it drives the adaptation of hypoxic tumor cells",
    itens=["L30", "EX8"], porque_no_card="so it reaches the nucleus",
    lacuna="AnKing só traz o HIF-1α induzindo eritropoetina no rim"),
 ak("ak-vhl-hif", 1475463026584, "A-aula", "A-B9", "perda de VHL → HIF alto → VEGF e PDGF", 30, "a ubiquitina ligase VHL da lâmina 30",
    itens=["L30"]),
 ak("ak-hif-epo", 1473385338969, "A-aula", "A-B9", "hipóxia → HIF-1α → eritropoetina", 30, "eritropoiese, um dos alvos do HIF na lâmina 30",
    itens=["L30"]),
 au("au-hif-sem-hipoxia",
    "HIF-1α can rise even with normal O2: <u>bacterial signals</u> via TLR and {{c1::<b>NF-κB</b>}}, and T-cell activation via PI3K/mTOR, increase its mRNA",
    "R-detalhe", "A-B9", "ativação do HIF independente de O2", 31, "lâmina 31 e fala (p. 58)",
    itens=["L31"], porque_no_card="HIF-1α can rise even with normal O2:",
    lacuna="nenhum acervo traz o controle transcricional do HIF-1α"),
 au("au-pdk1",
    "HIF-1 induces {{c1::<b>PDK1</b>}}, which <u>phosphorylates and inactivates</u> pyruvate dehydrogenase, so pyruvate becomes lactate instead of acetyl-CoA",
    "V-pilar", "A-B9", "HIF-1 desvia o piruvato pela PDK1", 32, "lâminas 32–33",
    extra="HIF-1 also raises GLUT1, glycolytic enzymes and VEGF",
    itens=["L32"], porque_no_card="so pyruvate becomes lactate instead of acetyl-CoA",
    lacuna="os cards de PDH fosforilada falam de PDK4 no jejum, não de HIF/PDK1"),
 sh(1791647345271, "rosa", "A-B9", "fosforilação da E1 inativa a PDH", 32, "cópia viva da UC01 Krebs", itens=["L32"]),
 au("au-hif-ros",
    ORG("<b>HIF-1</b> targets that lower mitochondrial ROS in hypoxia:<br><br>pyruvate → lactate: {{c1::<b>LDHA</b>}}<br>pyruvate dehydrogenase blocked: {{c1::<b>PDK1</b>}}<br>mitochondria removed: {{c1::<b>BNIP3</b>}}"),
    "A-aula", "A-B9", "alvos do HIF que reduzem ROS", 33, "lâmina 33",
    extra="With little O2 the respiratory chain leaks electrons, so less mitochondrial flux means fewer radicals" + IMG("bq83-hif-alvos.png", 700),
    itens=["L33"], porque_no_card="HIF-1 targets that lower mitochondrial ROS in hypoxia:",
    lacuna="nenhum acervo traz LDHA/PDK1/BNIP3 como alvos do HIF"),
 au("au-hif-imunes",
    ORG("<b>HIF-1α</b> effects in tumor-infiltrating immune cells:<br><br>MDSC: more {{c1::<b>arginase</b>}}, NO and PD-L1<br>macrophages: VEGF and {{c1::<b>MMP-9</b>}}<br>Treg cells: {{c2::<b>Foxp3</b>}} degraded"),
    "R-detalhe", "A-B9", "HIF nas células imunes", 34, "lâmina 34",
    extra="The net effect is immune suppression around the tumor",
    itens=["L34"], porque_no_card="HIF-1α effects in tumor-infiltrating immune cells:",
    lacuna="nenhum acervo traz o HIF nas células mieloides e T"),
 sh(1795223745715, "azul", "A-B9", "no Warburg o ácido do tumor inibe NK e T citotóxicas", 34, "cópia viva da aula 81; fala (p. 4 e 64)",
    itens=["T4b", "T64"]),
 au("au-nutrientes-imunes",
    "Tumors also <u>starve T cells</u>: they consume {{c1::<b>arginine</b>}} and glutamine and, via IDO, deplete tryptophan, so effector lymphocytes cannot proliferate",
    "R-detalhe", "A-B9", "competição por nutrientes com as células imunes", 34, "lâmina 34 da versão 2024 e apostila p. 63",
    extra="Succinate and fumarate from the tumor push macrophages toward M2",
    itens=["F60p34", "AP5", "T64"], porque_no_card="so effector lymphocytes cannot proliferate",
    lacuna="busca IDO/arginine depletion: nenhum card nos acervos"),
 au("au-curso",
    ORG("Metabolic course of a growing <b>tumor</b>:<br><br>early, with O2: {{c1::<b>aerobic glycolysis</b>}}<br>larger: hypoxia stabilizes {{c1::<b>HIF-1</b>}}<br>then: {{c2::<b>angiogenesis</b>}} and immunosuppression"),
    "V-pilar", "A-B10", "mensagem final da aula", 35, "fala final (p. 66) e P4 2019 2.9",
    extra="HIF-1 comes late because hypoxia needs growth to outpace the vessels<br>Throughout, glutamine and the pentose pathway supply carbon and NADPH",
    itens=["T66", "P19", "P17"], porque_no_card="because hypoxia needs growth to outpace the vessels",
    lacuna="nenhum acervo traz a progressão metabólica do tumor"),
 # ── associadas da varredura HY das seções do tema (FirstAid) ─────────────────────────────────────────────────────────
 sh(1794623083122, "rosa", "A-B1", "glicólise é a única via que gera ATP sem O2", 4, "cópia viva da UC01 BQ27; HY da seção de glicólise", itens=["T8"]),
 sh(1791647347370, "azul", "A-B6", "PFK-1 é a enzima limitante da glicólise", 19, "cópia viva da UC03 BQ25; a enzima que o ATP inibe (lâmina 19)", itens=["L19"]),
 sh(1794895129018, "azul", "A-B8", "G6PD é a enzima limitante da via das pentoses", 28, "cópia viva da UC02 BQ11; G6PD da lâmina 28", itens=["L28"]),
 sh(1794895116464, "azul", "A-B6", "via das pentoses fornece NADPH para reações redutoras", 20, "cópia viva da UC02 BQ11; fonte principal de NADPH", itens=["L20", "L9"]),
 sh(1794895119387, "rosa", "A-B6", "G6P → ribulose-5-P gera 2 NADPH e CO2", 18, "cópia viva da UC02 BQ11; base da conta de glicoses para o NADPH", itens=["L18", "L20"]),
 sh(1791729319338, "rosa", "A-B6", "no fígado a via das pentoses dá NADPH para ácidos graxos", 20, "cópia viva da UC03 BQ33", itens=["L20"]),
 sh(1794895129865, "rosa", "A-B8", "na hemácia a via das pentoses dá NADPH para reduzir H2O2 via glutationa", 28, "cópia viva da UC02 BQ11", itens=["L28"]),
 sh(1791743343758, "rosa", "A-B8", "no neutrófilo o NADPH alimenta a NADPH oxidase", 26, "cópia viva da UC03 Imuno 37; NOX da lâmina 26", itens=["L26"]),
 sh(1792117369568, "rosa", "A-B8", "radicais livres peroxidam lipídios e oxidam DNA e proteínas", 28, "cópia viva da UC03 Pato 09; dano da lâmina 28", itens=["L28"]),
 sh(1792117369823, "rosa", "A-B8", "superóxido dismutase reduz superóxido a H2O2", 28, "cópia viva da UC03 Pato 09; passo da lâmina 28", itens=["L28"]),
 sh(1792117370323, "rosa", "A-B8", "antioxidantes: glutationa reduzida e vitaminas A, C e E", 27, "cópia viva da UC03 Pato 09; defesas da lâmina 27", itens=["L27"]),

 # ── entram pela busca por item (decididos por Claude sobre a pré-triagem local) ───────────────────────────────────────
 ak("ak-pfk-amp", 1556856934734, "A-aula", "A-B5", "PFK-1 ativada por AMP e frutose-2,6-bisfosfato", 13, "AMP alto acelera a glicólise: o outro lado do sinal de energia (lâminas 12–13)", itens=["L13", "L19"], origin="MCAT"),
 ak("ak-pfk-atp", 1556855694244, "V-pilar", "A-B6", "PFK-1 inibida por ATP e citrato", 19, "o freio que o excesso de ATP puxaria (lâmina 19); citrato acumulado também freia", itens=["L19", "EX10", "LV585"], origin="MCAT"),
 ak("ak-enzimas-reguladoras", 1556595607274, "A-aula", "A-B6", "as três enzimas reguladoras da glicólise", 19, "Lehninger p. 585 e figura da lâmina 19", itens=["LV585", "L19"], origin="MCAT"),
 ak("ak-pdh-fosforilada", 1556917253663, "A-aula", "A-B9", "PDH desligada quando fosforilada (PDK)", 32, "o que a PDK1 induzida pelo HIF faz (lâmina 32)", itens=["L32"], origin="MCAT"),
 ak("ak-nadph-gsh", 1478995099150, "A-aula", "A-B8", "NADPH da G6PD regenera glutationa reduzida", 28, "lâmina 28: a via das pentoses como antioxidante", itens=["L28"]),
 ak("ak-gpx-gsh", 1475890995812, "R-detalhe", "A-B8", "glutationa peroxidase usa GSH como redutor", 28, "lâmina 28", itens=["L28"]),
 ak("ak-purina-aa", 1467683857613, "A-aula", "A-B7", "aminoácidos da síntese de purinas: glicina, aspartato e glutamina", 23, "lâmina 23", itens=["L23"]),
 ak("ak-pirimidina-cps2", 1476495989813, "A-aula", "A-B7", "pirimidina começa com glutamina + CO2 → carbamoil fosfato (CPS II)", 23, "lâmina 23 (CAD)", itens=["L23"]),
 ak("ak-purina-r5p", 1476496170803, "R-detalhe", "A-B7", "síntese de purinas começa na ribose-5-fosfato", 23, "lâmina 23: ribose da via das pentoses vira nucleotídeo", itens=["L23", "L15"]),
 ak("ak-purina-proliferacao", 1497067317568, "A-aula", "A-B3", "célula que prolifera gera purinas de novo ou por salvamento", 6, "lâmina 6: replicar DNA exige nucleotídeos", itens=["L6"]),
 sh(1791647351746, "rosa", "A-B6", "piruvato → lactato recicla NAD+", 20, "cópia viva da UC03 BQ25; exercício 6", itens=["EX6", "T33"]),
 sh(1791743339611, "rosa", "A-B9", "TLR ativa NF-κB", 31, "cópia viva da UC03 Imuno 37; via O2-independente do HIF (lâmina 31)", itens=["L31"]),
 sh(1791054013222, "rosa", "A-B4", "glucagon, cortisol e adrenalina induzem resistência à insulina", 11, "cópia viva do Grand Round 2; resistência à insulina do gabarito P4 2024", itens=["P24", "P25"]),
 sh(1792240995317, "rosa", "A-B4", "proteassoma degrada proteínas marcadas com ubiquitina", 11, "cópia viva da UC03 Pato 13; via da proteólise muscular na caquexia", itens=["VET3", "P25"]),

]

# Correções do revisor único (revisao.json, 26/11), aplicadas como texto final dos autorais
_COR = __import__("json").loads((HERE / "correcoes-revisor.json").read_text())
for _c in CARDS:
    if _c["key"] in _COR["cards"]:
        _c["text"] = _COR["cards"][_c["key"]]["text"]; _c["extra"] = _COR["cards"][_c["key"]]["extra"]
    if _c["key"] in _COR["porque"]:
        _c["porque_no_card"] = _COR["porque"][_c["key"]]

finalizar(CARDS, HERE, BUSCA)

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
    "bq83-warburg.png": "lâmina 4: tecido diferenciado com e sem O2 × tecido proliferativo/tumor com 85% a lactato",
    "bq83-pi3k-glut1.png": "lâmina 8: RTK → PI3K → PIP3 → PDK1 → AKT → GLUT1/HK, com PTEN",
    "bq83-celula-proliferativa.png": "lâmina 9: célula proliferativa com pentoses, serina, lactato/MCT e glutamina",
    "bq83-pet.png": "lâmina 10: PET-FDG antes e depois da terapia e a molécula de FDG",
    "bq83-citrato.png": "lâmina 21: ciclo de Krebs com as inibições por ATP e NADH (isocitrato desidrogenase)",
    "bq83-vias-equilibradas.png": "lâmina 22: mapa com PI3K/AKT, AMPK/LKB1, PKM2, MYC e fontes de NADPH",
    "bq83-nucleotideos.png": "lâmina 23: síntese de pirimidinas e purinas com glutamina, aspartato e glicina",
    "bq83-glutationa.png": "lâmina 28: ciclo da glutationa peroxidase/redutase com NADPH da G6PD",
    "bq83-motilidade.png": "lâmina 27 da versão 2024: rigidez da matriz e motilidade ameboide × mesenquimal",
    "bq83-hif.png": "lâmina 30: normóxia (PHD, VHL, proteassoma) × hipóxia (HIF-1α/β, HRE, genes-alvo)",
    "bq83-hif-alvos.png": "lâmina 33: HIF-1α → LDHA, PDK1, BNIP3, COX4-2, miR-210 reduzindo ROS mitocondrial",
}
REVISAO = {}
ESCOPO = {"objetivo": "por que a célula que prolifera fermenta glicose com O2 e como o tumor ajusta ATP, NADPH, carbono e HIF-1",
          "centrais": ["Warburg", "biomassa > ATP", "AMPK/LKB1", "palmitato", "glutamina", "citrato", "HIF-1", "caquexia"],
          "exemplos": ["metformina", "PET"], "outras_aulas": ["75 Biologia dos tumores", "76 Oncogenes", "81 Imunologia dos tumores", "82 Angiogênese"]}
for _c in CARDS:
    if _c["key"] == "ak-warburg-def":
        _c["fields_override"] = {"Extra": 'Compared to relatively low rates of glycolysis followed by pyruvate metabolism in normal cells<br><br>\n\n<img src="1300707a678833ffb30e7a0d8768fe23.jpg" style="width:100%;max-width:560px;height:auto">'}
    if _c["key"] == "ak-caquexia-citocinas":
        _c["fields_override"] = {"Text": '<b>Cachexia</b> is mediated by <u>pro-inflammatory cytokines</u> ({{c1::<b>TNF</b>}}, IFN-γ, IL-1 and IL-6) that activate the {{c2::<b>ubiquitin-proteasome</b>}} pathway'}
    if _c["key"] == 'ak-pfk-atp':
        _c.setdefault("fields_override", {}).update({'Text': '<i>Phosphofructokinase-1</i> is {{c2::<b>inhibited</b>::inhibited or activated}}&nbsp;by {{c1::<b>ATP</b>}} and {{c1::<b>citrate</b>}}.'})
    if _c["key"] == 'ak-pdh-fosforilada':
        _c.setdefault("fields_override", {}).update({'Text': '<u>Pyruvate dehydrogenase complex</u> is turned {{c2::<b>off</b>::on or off}} when it is {{c1::<b>phosphorylated</b>::phosphorylated or dephosphorylated}}.'})
    if _c["key"] == 'ak-purina-aa':
        _c.setdefault("fields_override", {}).update({'Text': '<div>What <u>amino acids</u> are necessary for <b>purine synthesis</b>? </div><br><div>{{c1::<b>Glycine</b>}}, {{c1::<b>aspartate</b>}} and {{c1::<b>glutamine</b>}}</div>'})
    if _c["key"] == 'ak-pirimidina-cps2':
        _c.setdefault("fields_override", {}).update({'Text': '<div><div>In the first step of <u>pyrimidine synthesis</u>, {{c1::<b>glutamine</b>}} and {{c1::<b>CO<sub>2</sub></b>}} are combined to form carbamoyl phosphate via the enzyme carbamoyl phosphate synthetase II (requires 2 ATP)</div></div>'})
    if _c["key"] == 'ak-gpx-gsh':
        _c.setdefault("fields_override", {}).update({'Extra': '- A <b>reducing agent</b> is a substance that <u>causes</u> <b>reduction</b> by being oxidized<br><div>- <b>GSH</b> is an electron <u>donor</u></div><div><br><div><img src="b38d738e8ffb7be7e030673ac66e2fd7.webp" style="width:100%;max-width:700px;height:auto"><br></div><br><div><img src="eb6a9d9998309d0651ac2b77dfc1b226.webp" style="width:100%;max-width:600px;height:auto"></div>'})
ESCOPO["centrais"] = [["núcleo da aula (V-pilar/V-prova)"] + [c["key"] for c in CARDS if c["kind"] != "compartilhado" and str(c.get("motivo", "")).split(":")[0] in ("V-pilar", "V-prova", "V-hy")]]
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
