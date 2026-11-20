 # ──────────────── B4 · as evidências de que a sequência existe (lâminas 10, 12 e 13) ────────────────
 au('evidencia-idade', 'Adenomas are found on average <b>5 to 7 years</b> earlier than carcinomas, which is what you expect if the adenoma is the <u>previous</u> {{c1::step}}',
    'A-aula', B4, 'a evidência da idade', 10, 'lâmina 10 e transcrição p. 20',
    extra='Alone it could be chance in different people<br>It only convinces <u>together with</u> the other evidence',
    itens=['L10'],
    lacuna=L('nenhum card do acervo traz as evidências epidemiológicas que sustentam o modelo')),
 au('evidencia-contiguidade', 'Around a resected <b>carcinoma</b> one usually finds benign <u>adenomatous tissue</u>, and a small carcinoma with no adenoma beside it is {{c1::rare}}',
    'V-prova', B4, 'a evidência da contiguidade', 10, 'lâmina 10 e transcrição p. 20',
    extra='In the advanced carcinoma the adenoma disappears because the malignant clone <b>outgrew</b> it',
    itens=['L10', 'F3p20'],
    lacuna=L('o acervo não traz a contiguidade adenoma-carcinoma como argumento do modelo')),
 au('evidencia-familiar', 'The familial forms (polyposis and <b>Lynch</b>) begin with typical adenomas, and malignancy announces itself by villous change, high-grade dysplasia and <u>progressive</u> {{c1::molecular}} changes',
    'A-aula', B4, 'a evidência das formas familiares', 12, 'lâmina 12',
    extra='Inheriting the first hit <u>anticipates</u> the same sequence, which makes it visible earlier',
    itens=['L12'],
    lacuna=L('o AnKing descreve PAF e Lynch como síndromes; falta o papel delas como evidência da sequência')),
 au('evidencia-distribuicao', '<b>Adenomas</b> and carcinomas share the same anatomical <u>distribution</u>, and 30-40% of carcinomas come with {{c1::synchronous}} adenomas',
    'R-detalhe', B4, 'a evidência da distribuição', 13, 'lâmina 13',
    extra='Same place and same time point to <b>one lesion becoming the other</b>',
    itens=['L13'],
    lacuna=L('nenhum card do acervo traz adenomas sincrônicos como argumento')),
 au('evidencias-conjunto', 'No single finding proves the sequence: it is the <b>convergence</b> of age, contiguity, familial forms, distribution and synchronous lesions that {{c1::closes}} the argument',
    'V-pilar', B4, 'como as evidências se somam', 10, 'transcrição p. 26: o professor fecha o argumento',
    extra='Each piece alone can be chance<br>Together they make the <u>adenoma-carcinoma</u> sequence the simplest explanation',
    itens=['F3p26'],
    lacuna=L('o acervo nunca trata a lógica de evidência convergente, que é o fecho deste bloco')),
 au('multistep-prova', 'To say a lesion fits <b>multistep</b> carcinogenesis you have to show stages with their own {{c1::genetic}} alterations, not just a growing tumour',
    'V-prova', B4, 'como a prova cobra o encaixe no modelo', 10, 'prova P4 2019 2.11, que pede a justificativa',
    extra='The expected answer pairs each <u>morphological stage</u> with the alteration that defines it',
    itens=['P58q211'],
    lacuna=L('nenhum card ensina o que a prova espera como justificativa do modelo')),
 au('perfil-sequencial-prova', 'A <b>molecular profile</b> like KRAS, p16, TP53 and SMAD4 is sequential because malignancy comes from the <u>progressive and ordered</u> build-up, which lets one predict {{c1::progression}} and target therapy',
    'V-prova', B4, 'a resposta que a P4 2025 pontua', 17, 'prova P4 2025 2.2, com critério de correção',
    extra='KRAS marks the <b>early</b> lesion and TP53 with SMAD4 the <b>advanced</b> one<br>Order plus accumulation is what the examiner wants written',
    itens=['P60q22'],
    lacuna=L('o acervo tem os genes do pâncreas; falta a resposta estruturada que o gabarito cobra')),

 # ──────────────── B5 · consequência prática e o segundo exemplo (lâminas 14 e 17) ────────────────
 au('janela-10-anos', 'The colon sequence takes <b>10 to 12 years</b>, and that window is what makes screening work: removing the adenoma stops the {{c1::carcinoma}} from ever forming',
    'V-prova', B5, 'por que a janela temporal importa', 14, 'lâmina 14 e transcrição p. 28',
    extra='Incidence falls 65 to 85% because the lesion is taken out <u>before</u> malignising<br>Colonoscopy also allows resection in the same procedure',
    itens=['L14', 'F3p28'],
    lacuna=L('o AnKing traz rastreamento como conduta; falta a ligação com o tempo da sequência, que é o ponto da aula')),
 au('pancreas-sequencia', ORG('<b>Pancreas</b> follows the same model:<br><br>'
    'Starts the intraepithelial lesion: {{c1::KRAS}}<br>'
    'Makes it more aggressive: {{c1::p16}}<br>'
    'Opens the carcinoma: {{c2::p53}} and {{c2::BRCA2}}'),
    'A-aula', B5, 'a sequência do pâncreas', 17, 'lâmina 17 e transcrição p. 36',
    extra='There is no polyp: the lesion is <u>pancreatic intraepithelial neoplasia</u> in grades<br>The percentages are about half of the colon ones' + IMG('pt79-pancreas.jpeg', 720),
    itens=['L17', 'F3p36'],
    lacuna=L('o AnKing tem KRAS e p16 no pâncreas; nenhum card os põe como sequência comparável à do cólon')),
]

_TEXTO = {'ak-polipo-forma': ('{{c2::pedunculated (on a stalk)}}', '{{c2::pedunculated}} (on a stalk)'),
          'ak-fap-apc': ('{{c3::Familial adenomatous polyposis (FAP)}}', 'Familial adenomatous polyposis ({{c3::FAP}})'),
          'ak-fap-polipos': ('{{c2::Familial adenomatous polyposis (FAP)}}', 'Familial adenomatous polyposis ({{c2::FAP}})')}

# Reescritas de campo de cópia AnKing (relatório AnKing, F-20261111-CODEX-03)
_ALTURA = ('ak-polipo-forma', 'ak-fap-polipos')
for _c in CARDS:
    if _c["kind"] == "text" and _c["key"] in _ALTURA:
        _ex = _call("notesInfo", notes=[_c["src"]])[0]["fields"]["Extra"]["value"]
        _ex = _re.sub(r'<img([^>]*?) (?:height|width)="\d+"', r'<img\1 style="width:100%;max-width:760px;height:auto"', _ex)
        _ex = _re.sub(r'<div><i><span style="font-size: 10pt;">Photo credit:.*', '', _ex, flags=_re.S)
        _ex = _re.sub(r'(?i)<[^>]*>\s*(photo credit|image credit|source)\s*:.*', '', _ex, flags=_re.S)
        _c["extra"] = _ex
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Extra"] = ("as figuras do AnKing vinham com altura ou largura fixa (250 a 451 px) e ficavam pequenas no celular; "
                                                               "troquei por largura responsiva (100%, máximo 760 px), sem mexer no texto nem nas imagens")
for _c in CARDS:
    if _c["kind"] == "text" and "text" not in _c:
        _c["text"] = _sem_destaque_na_lacuna(_c["src"])
        if _c["key"] in _TEXTO:
            _de, _para = _TEXTO[_c["key"]]
            _c["text"] = _c["text"].replace(_de, _para)
            REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = ("a lacuna original tinha quatro palavras (pedunculated (on a stalk)); "
                                                                   "nas três notas a lacuna de quatro palavras foi encurtada, deixando o nome por extenso visível e a sigla na lacuna (MODELOS-AUTORAL B4)")
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = ("negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, "
                                                               "MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está")
        REESCRITA_MOTIVOS[_c["key"]].setdefault("Extra", "linha de crédito da imagem retirada de baixo da figura, que distrai na revisão (MODELOS-AUTORAL C5); texto e figura do AnKing preservados")
for _nid in (1795087768370,):
    for _campo in ("Text", "Extra"):
        REESCRITA_MOTIVOS.setdefault(f"sh-{_nid}", {})[_campo] = (
            "diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa por tags")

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
ESCOPO = {"objetivo": "entender que a malignidade surge pelo acúmulo ordenado de mutações", "centrais": [["núcleo da aula: o acúmulo ordenado de mutações e a sequência do cólon", "conceito-sequencial", "cruzadas-sintese", "evidencia-contiguidade", "evidencias-conjunto", "fatores-envolvidos", "invasao-parede", "janela-10-anos", "microssatelites", "multistep-prova", "p53-ponto-virada", "percentuais-sequencia", "perfil-sequencial-prova", "reparo-acelera", "sequencia-genes", "sequencia-morfologica"]], "exemplos": ["L14", "L17"], "outras_aulas": ["metástase (82)", "telômeros e reparo (85)", "epidemiologia (74)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
