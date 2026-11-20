 # ──────────────── B4 · terapia dirigida contra o evento molecular (lâminas 36 a 42) ────────────────
 au('tradicional-x-dirigida', 'A <b>cytotoxic</b> drug spots a tumour only by how fast it <u>divides</u>, while <b>targeted</b> therapy aims at the {{c1::molecular event}} that keeps the cell transformed',
    'V-pilar', B4, 'o que separa a terapia tradicional da dirigida', 36, 'lâmina 36 e lâminas I p. 34',
    extra='Cisplatin and taxol hit <b>any dividing cell</b>, so healthy tissue pays<br>A tumour-only target widens the safety margin',
    itens=['L36', 'F3p34'],
    lacuna=L('o acervo tem fármacos por classe; nenhum card explica o critério que torna a terapia dirigida mais específica')),
 au('philadelphia-fusao', 'In the <b>Philadelphia</b> chromosome the hybrid BCR-ABL kinase loses its <u>regulatory end</u> and is {{c1::constitutively}} active',
    'V-prova', B4, 'por que a fusão BCR-ABL causa leucemia', 37, 'lâminas 37-38, exercício Q6 e Alberts p. 1170',
    extra='Present in about <b>90%</b> of chronic myeloid leukaemia<br>Constant signal drives proliferation and blocks apoptosis',
    itens=['L37', 'L38', 'EX6B'],
    lacuna=L('o AnKing dá a translocação e a quinase aumentada; falta a frente que explica por que a fusão tira o controle')),
 ak('ak-bcr-abl-fusao', 1481330704958, 'A-aula', B4, 'a fusão BCR-ABL tem atividade de tirosina quinase aumentada', 37,
    'AnKing HY do tema, que nomeia a proteína da lâmina 37', itens=['L37', 'EX6B']),
 ak('ak-philadelphia', 1481477282577, 'A-aula', B4, 'o cromossomo Philadelphia na leucemia mieloide crônica', 37,
    'AnKing HY do tema: o nome que o exercício Q6 cobra', itens=['L38', 'EX6B']),
 au('imatinibe-bolso-atp', '<b>Imatinib</b> occupies the {{c1::ATP}} pocket of BCR-ABL, a kinase <u>only the leukaemic cell makes</u>, so normal cells are spared',
    'V-prova', B4, 'por que o imatinibe é específico', 39, 'lâmina 39 e Alberts p. 1171',
    extra='Five-year survival rose from about <b>30% to 90%</b><br>The target is a protein the healthy cell never makes',
    itens=['L39', 'EX6B'],
    lacuna=L('o acervo traz imatinibe como tratamento; falta a frente com a razão molecular da especificidade')),
 au('dependencia-oncogene', 'A <b>tumour</b> becomes {{c1::addicted}} to the oncogene it started with, so blocking that <u>one protein</u> kills it instead of merely slowing it down',
    'A-aula', B4, 'por que bloquear o oncogene mata a célula', 39, 'Alberts p. 1170: dependência de oncogene',
    extra='Later adaptations are built <b>on top of</b> that first signal<br>Remove it and the cell cannot run on what remains',
    itens=['AB1170'],
    lacuna=L('nenhum card do acervo traz o conceito de dependência de oncogene, que é o que justifica a terapia dirigida')),
 au('resistencia-imatinibe', '<b>Imatinib</b> resistance appears when a second mutation in the <b>BCR-ABL</b> kinase domain stops the drug {{c1::binding}}',
    'V-prova', B4, 'por que o tumor escapa do inibidor', 44, 'lâminas I p. 44 e Alberts p. 1171',
    extra='The same <b>genetic instability</b> that built the tumour produces it<br>Treatment is one more selective pressure; second-generation inhibitors target these mutants',
    itens=['F3p44', 'AB1170'],
    lacuna=L('o acervo tem resistência a quimioterápico por bomba de efluxo; falta a resistência por mutação no alvo')),
 au('her2-amplificado', 'When <b>HER2</b> is amplified the receptor pairs up and signals <u>with no ligand</u>, which is why those tumours answer to the antibody {{c1::trastuzumab}}',
    'V-prova', B4, 'por que o HER2 amplificado vira alvo', 40, 'lâminas 40-41, bibliografia da aula e prova P4 2019 2.6',
    extra='HER2 is <b>human epidermal growth factor receptor 2</b>, overexpressed in 20-30% of breast cancers<br>Lapatinib blocks the same pathway from inside',
    itens=['L40', 'L41', 'P57q26', 'F62p1', 'AB1172'],
    lacuna=L('o AnKing diz que o HER2 superexpresso amplifica a transdução; falta a frente que liga isso à escolha do anticorpo')),
 ak('ak-her2-super', 1517968031086, 'A-aula', B4, 'superexpressão do HER2 em mama e estômago', 41,
    'AnKing HY do tema que completa o caso da lâmina 41', itens=['L41', 'P57q26']),
 au('her2-resistencia-pi3k', '<b>Trastuzumab</b> fails when the pathway is reactivated <u>below</u> the receptor, by PTEN loss or by a {{c1::PIK3CA}} mutation',
    'R-detalhe', B4, 'por que o trastuzumabe falha em alguns tumores', 41, 'bibliografia da aula p. 5-6',
    extra='Pertuzumab blocks the <b>HER2-HER3 pair</b> instead<br>A downstream signal makes the upstream block irrelevant',
    itens=['F62p6'],
    lacuna=L('nenhum card do acervo trata resistência à terapia anti-HER2 pela via PI3K')),
 au('braf-melanoma', 'Melanomas carrying an activating <b>B-Raf</b> answer to its inhibitor because the mutated kinase keeps the {{c1::MAPK}} cascade on below Ras',
    'A-aula', B4, 'por que o inibidor de BRAF funciona no melanoma', 42, 'lâmina 42 e prova P4 2018 3.11',
    extra='If inhibiting a protein helps, it was driving growth: an <b>oncogene</b><br>Blocking the altered step cuts the signal',
    itens=['L42', 'P56q311'],
    lacuna=L('o AnKing associa BRAF a tumores; falta a frente que explica a lógica do alvo e da prova')),
 au('egfr-inibidor', 'Lung tumours with an activating <b>EGFR</b> mutation signal with no EGF bound, so an EGFR kinase inhibitor ({{c1::erlotinib}}) switches off the signal they depend on',
    'A-aula', B4, 'por que o inibidor de EGFR funciona', 42, 'lâminas I p. 42 e provas P4 2017 1.8 e 2025 2.8',
    extra='EGFR is the <b>epidermal growth factor receptor</b><br>The tumour depends on that signal, so blocking it kills the cell',
    itens=['F3p42', 'P59q28'],
    lacuna=L('o acervo cita EGFR mutado em adenocarcinoma; falta a frente com o porquê terapêutico')),
 au('parp-brca', 'A cell without <b>BRCA</b> has only the PARP route left to repair DNA, so a PARP inhibitor kills it and spares normal cells: {{c1::synthetic lethality}}',
    'A-aula', B4, 'letalidade sintética no tumor com BRCA perdido', 39, 'Alberts p. 1169',
    extra='PARP is <b>poly-ADP-ribose polymerase</b><br>Normal cells still repair by recombination; the BRCA-null tumour cannot, and dies',
    itens=['AB1169', 'P54q23'],
    lacuna=L('o AnKing traz BRCA e recombinação homóloga; nenhum card traz a letalidade sintética que o livro da aula explica')),
 au('janela-terapeutica', '<b>Tumour</b> cells: curve #1 (compound A) and #2 (compound B). <u>Normal</u> cells: #3 (B) and #4 (A). The better candidate is compound {{c1::A}}',
    'A-aula', B4, 'como ler o gráfico do exercício Q7', 39, 'exercício Q7 da aula, com as quatro curvas',
    extra='Curves <b>#1 and #4</b> are the farthest apart<br>A kills the tumour at a concentration that still spares normal cells' + IMG('pt76-curvas-q7.png'),
    itens=['EX7'],
    lacuna=L('nenhum card do acervo ensina a leitura de curvas de citotoxicidade comparada que o exercício pede')),
 au('terapia-pelo-perfil', 'Targeted therapy follows the <b>tumour\'s alteration</b>:<br><br>High <u>VEGF</u> (vascular endothelial growth factor): {{c1::antiangiogenic}}<br><u>PD-L1</u> on tumour cells: {{c1::checkpoint}} blocker',
    'V-prova', B4, 'como a prova pede terapia a partir do perfil', 42, 'prova P4 2025 2.8, que cobra duas terapias justificadas',
    extra='The target has to be an alteration the tumour <b>uses</b> and normal cells lack',
    itens=['P59q28', 'P55q41'],
    lacuna=L('o acervo tem cada fármaco isolado; falta o raciocínio alvo-a-alvo que a prova cobra')),
 ak('ak-tki-vias', 1495818993477, 'A-aula', B4, 'o que os inibidores de tirosina quinase bloqueiam abaixo do receptor', 36,
    'AnKing HY do tema que detalha as vias atingidas pela terapia dirigida', itens=['L36', 'F3p34']),
 au('gas-mostarda', 'The first chemotherapy came from <b>mustard gas</b>, noticed for <u>dropping the white-cell count</u>, which is why it was tried in {{c1::leukaemias}}',
    'R-detalhe', B5, 'de onde veio a quimioterapia', 35, 'lâminas I p. 35: nota histórica',
    extra='It attacks fast-dividing cells, white cells among them.<br>Hence an effective but unselective therapy from the start.',
    itens=['F3p35'],
    lacuna=L('nenhum card do acervo traz a origem histórica da quimioterapia')),
]

# Reescritas de campo de cópia AnKing (relatório AnKing, F-20261111-CODEX-03)
_TEXTO = {'ak-ras-gap': ('{{c1::GTPase activating protein (GAP)}} binding site',
                         'GTPase activating protein ({{c1::GAP}}) binding site'),
          'ak-philadelphia': ('{{c1::chronic myeloid leukemia (CML)::disease}}', 'chronic myeloid leukemia ({{c1::CML}})'),
          'ak-tki-vias': ('<div><b>Tyrosine kinase inhibitors </b>target downstream signaling pathways involved in growth, mainly:</div>',
                          '<div><b>Tyrosine kinase inhibitors</b> act on the signalling pathways below the receptor, mainly:</div>')}
_LARG = {'ak-ras-gap': ('<img src="83e174141e227f387a25441412e3431e.jpg" width="317">',
                        '<img src="83e174141e227f387a25441412e3431e.jpg" style="width:100%;max-width:760px;height:auto">')}
for _c in CARDS:
    if _c["kind"] == "text" and _c["key"] in _LARG:
        _de, _para = _LARG[_c["key"]]
        _ex = _call("notesInfo", notes=[_c["src"]])[0]["fields"]["Extra"]["value"].replace(_de, _para)
        _ex = _re.sub(r"<div><i><span style=\"font-size: 10pt;\">Photo credit:.*", "", _ex, flags=_re.S)
        _c["extra"] = _ex
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Extra"] = ("a figura do AnKing vinha com largura fixa de 317 px e ficava pequena no celular; "
                                                                "troquei por largura responsiva (100%, máximo 760 px) e tirei a linha de crédito da foto que ficava embaixo (MODELOS-AUTORAL C5), sem mexer no texto nem na imagem")
for _c in CARDS:
    if _c["kind"] == "text" and "text" not in _c:
        _c["text"] = _sem_destaque_na_lacuna(_c["src"])
        if _c["key"] in _TEXTO:
            _de, _para = _TEXTO[_c["key"]]
            _c["text"] = _c["text"].replace(_de, _para)
            REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = (
                "lacuna de cinco palavras encurtada para a sigla, com o nome por extenso visível (MODELOS-AUTORAL B4); "
                "no card dos inibidores, 'growth' saiu da frente porque entregava a resposta (B3)")
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = ("negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, "
                                                               "MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está")
for _nid in (1794420129031, 1794420112829, 1794420124582, 1794420125127, 1794420119603, 1792240571243, 1794420128377,
             1794844458224, 1794420132528, 1794844468849, 1791631347892, 1794420132781, 1794544519092, 1794420135127,
             1794544523666, 1794420134830, 1794420135631, 1794544517667, 1794544522568, 1792117387647, 1792117386797,
             1794544523419, 1795138022968):
    for _campo in ("Text", "Extra"):
        REESCRITA_MOTIVOS.setdefault(f"sh-{_nid}", {})[_campo] = (
            "diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, "
            "só associa a nota a esta aula por tags")

for _c in CARDS:
    if _c["kind"] == "text":
        REESCRITA_MOTIVOS.setdefault(_c["key"], {}).setdefault("Extra", "")
        REESCRITA_MOTIVOS[_c["key"]]["Extra"] = (REESCRITA_MOTIVOS[_c["key"]]["Extra"] + " " if REESCRITA_MOTIVOS[_c["key"]]["Extra"] else "") + (
            "linha de crédito da imagem retirada de baixo da figura, que distrai na revisão (MODELOS-AUTORAL C5); texto e figura do AnKing preservados")
        REESCRITA_MOTIVOS[_c["key"]].setdefault("Text", "negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está")

finalizar(CARDS, HERE, BUSCA)

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}
REVISAO = {}
ESCOPO = {"objetivo": "entender no nível molecular como a célula normal vira maligna", "centrais": [["núcleo da aula: oncogene, supressor e os mecanismos do ciclo", "benigno-maligno-consequencia", "braf-melanoma", "classes-oncogenes", "classes-oncogenes-a", "classes-oncogenes-b", "classificar-gene", "doenca-genetica-epigenetica", "dominante-um-alelo", "epigenetica-silencia", "familiar-primeiro-hit", "ganho-perda-moeda", "genes-proliferacao-morte", "her2-amplificado", "imatinibe-bolso-atp", "inativar-supressor", "p53-duas-saidas", "p53-mais-mutado", "philadelphia-fusao", "ras-g12v", "ras-gtp-gdp", "rb-dispensa-cdk", "receptor-sem-ligante", "resistencia-imatinibe", "smad4-tgfb", "sociedade-celulas", "src-origem-celular", "supressor-funcao", "terapia-pelo-perfil", "tradicional-x-dirigida", "tres-modos-ativacao", "two-hits", "uma-mutacao-nao-basta", "weinberg-ras"]], "exemplos": ["L36", "L37", "L38", "L39", "L40", "L41", "L42"], "outras_aulas": ["metástase (82)", "carcinogênese sequencial (79)", "telômeros e reparo (85)", "imunologia dos tumores (81)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
