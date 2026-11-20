 # ──────────────── B4 · as evidências de que a sequência existe (lâminas 10, 12 e 13) ────────────────
 au('evidencia-idade', 'If the adenoma is the <b>earlier</b> step, an adenoma should be found <u>younger</u> than a carcinoma: on average by {{c1::5 to 7}} years',
    'A-aula', B4, 'a evidência da idade', 10, 'lâmina 10 e transcrição p. 20',
    extra='Alone it could be chance in different people<br>It only convinces <u>together with</u> the other evidence',
    itens=['L10'],
    lacuna=L('nenhum card do acervo traz as evidências epidemiológicas que sustentam o modelo')),
 au('evidencia-contiguidade', 'If <b>carcinomas</b> began malignant, little <u>benign</u> tissue would be left around them; instead a resected one is usually surrounded by {{c1::adenomatous}} tissue',
    'V-prova', B4, 'a evidência da contiguidade', 10, 'lâmina 10 e transcrição p. 20',
    extra='Small carcinomas with no adenoma beside them are <b>rare</b><br>In advanced ones the adenoma disappears because the malignant clone outgrew it',
    itens=['L10', 'F3p20'],
    lacuna=L('o acervo não traz a contiguidade adenoma-carcinoma como argumento do modelo')),
 au('evidencia-familiar', 'In <b>familial</b> polyposis and Lynch, the inherited first hit starts the <u>same sequence early</u>: typical {{c1::adenomas}} precede the carcinoma',
    'A-aula', B4, 'a evidência das formas familiares', 12, 'lâmina 12',
    extra='The inherited hit is already in <b>every cell</b>, so adenomas start early and in number<br>Malignant turn: <b>villous change</b>, high-grade dysplasia, new alterations',
    itens=['L12'],
    lacuna=L('o AnKing descreve PAF e Lynch como síndromes; falta o papel delas como evidência da sequência')),
 au('perfil-sequencial-prova', 'A tumor with <b>KRAS</b> (early) and <b>TP53 plus SMAD4</b> (late) is sequential because malignancy comes from the {{c1::ordered accumulation}} of mutations',
    'V-prova', B4, 'a resposta que a P4 2025 pontua', 17, 'prova P4 2025 2.2, com critério de correção',
    extra='The ordered profile lets one <b>predict</b> how the tumor will progress<br>Each stage has its own alteration',
    itens=['P60q22', 'P58q211'],
    lacuna=L('o acervo tem os genes do pâncreas; falta a resposta estruturada que o gabarito cobra')),

 au('distribuicao-70', ORG('Adenomas and carcinomas lie in the same places, <u>70%</u> of the time:<br><br>'
    '<b>Sporadic</b>: {{c1::left}} colon<br>'
    '<b>Lynch</b> (hereditary nonpolyposis colorectal cancer): {{c1::right}} colon'),
    'A-aula', B4, 'a distribuição anatômica como evidência', 13,
    'lâmina 13 e transcrição p. 25-26: os dois 70% com lados opostos',
    extra='Same place points to <b>one lesion becoming the other</b><br>A right-sided cancer should make one look for a familial syndrome',
    itens=['L13'],
    lacuna=L('o acervo tem a lateralidade como quadro clínico; falta o uso dela como evidência da sequência')),
 au('sincronicos', '<b>Synchronous</b> means at the same time: in {{c1::30-40}}% of colorectal carcinomas a benign adenoma sits elsewhere in the same colon',
    'A-aula', B4, 'adenomas sincrônicos e metacrônicos', 13,
    'lâmina 13 e transcrição p. 26: a quarta evidência, com o seguimento após a cirurgia',
    extra='Metachronous adenomas appear after surgery in similar proportion: the <b>whole mucosa</b> is at risk<br>No single finding proves the sequence; the convergence does',
    itens=['L13', 'F3p26'],
    lacuna=L('nenhum card do acervo traz adenomas sincrônicos nem metacrônicos')),
 au('classes-carcinogeno', ORG('Carcinogen classes:<br><br>'
    '<b>Alkylating</b> agents: {{c1::chemical}}<br>'
    '<b>UV</b> and ionizing rays: {{c1::radiation}}<br>'
    '<b>Papillomavirus</b> and Epstein-Barr: {{c1::microbiological}}'),
    'A-aula', B1, 'as classes de carcinógeno que a lâmina lista', 2,
    'lâmina 2 e transcrição p. 3-4: os três tipos com exemplo',
    extra='Different agents, <b>same targets</b>: cell-cycle and repair genes',
    itens=['L2'],
    lacuna=L('as aulas 77 e 78 detalham cada agente; falta o quadro das três classes que esta lâmina dá')),
 # ──────────────── B5 · consequência prática e o segundo exemplo (lâminas 14 e 17) ────────────────
 au('janela-10-anos', 'An adenoma takes <b>10 to 12 years</b> to become carcinoma, and taking it out in that window lowers the rate of carcinoma by {{c1::65 to 85}}%',
    'V-prova', B5, 'por que a janela temporal importa', 14, 'lâmina 14 e transcrição p. 28',
    extra='The adenoma gets <b>no time</b> to malignize<br>Colonoscopy is the most sensitive test and resects in the same procedure',
    itens=['L14', 'F3p28'],
    lacuna=L('o AnKing traz rastreamento como conduta; falta a ligação com o tempo da sequência, que é o ponto da aula')),
 au('pancreas-sequencia', ORG('Pancreas, same logic:<br><br>'
    '<b>Starts</b> the lesion: {{c1::KRAS}}<br>'
    '<b>Aggravates</b> it: {{c1::p16}}<br>'
    '<b>Opens</b> the carcinoma: {{c2::p53}} and {{c2::BRCA2}}'),
    'A-aula', B5, 'a sequência do pâncreas', 17, 'lâmina 17 e transcrição p. 36',
    extra='No polyp forms: the lesion is <b>pancreatic intraepithelial neoplasia</b>, in grades<br>The percentages are about half of the colon ones' + IMG('pt79-pancreas.png'),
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
