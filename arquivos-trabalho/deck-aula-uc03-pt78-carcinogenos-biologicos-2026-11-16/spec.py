# Especificação — 78 Carcinógenos biológicos (UC03 P4, Patologia/Microbiologia; 46 lâminas). Pipeline v20.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import json as _json, pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, _call


def _sem_destaque_na_lacuna(nid):
    """Gate de forma (MODELOS-AUTORAL C1): negrito, itálico e sublinhado não ficam dentro da lacuna.
    Tira as tags só de dentro de {{c::…}}; fora da lacuna o destaque do AnKing é preservado."""
    v = _call("notesInfo", notes=[nid])[0]["fields"]["Text"]["value"]
    def limpa(m):
        return "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|em|strong)>", "", m.group(2)) + "}}"
    return _re.sub(r"\{\{c(\d+)::(.*?)\}\}", limpa, v, flags=_re.S)


def _extra_responsivo(nid):
    """Figura do AnKing com largura fixa (370 px, 328 px) não enche a tela do celular (gate de imagem a 390 px).
    Trocamos só os atributos de tamanho por largura responsiva; o conteúdo do Extra fica igual."""
    v = _call("notesInfo", notes=[nid])[0]["fields"]["Extra"]["value"]
    v = _re.sub(r'\s(?:width|height)="\d+"', "", v)
    v = _re.compile(r"(?:\s*<br\s*/?>\s*)*(?:<(?:em|span|i|div)[^>]*>\s*)*(?:Photo\s*cr(?:<[^>]*>)*edit|Image\s*cr(?:<[^>]*>)*edit|Image licensed)[\s\S]*?(?=<img|\Z)", _re.I).sub("", v)
    return v.replace("<img ", '<img style="width:100%;max-width:850px;height:auto" ')

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {k: {"Sources": "crédito da fonte retirado do card (gate de imagem: fonte embaixo da figura distrai); a origem fica registrada no plano"}
                     for k in ("ak-kshv-microbe", "ak-protooncogene-funcao", "ak-kaposi-hiv", "ak-hpv-microbe", "ak-ebv-microbe", "ak-htlv-microbe",
                               "ak-hcc-microbe", "ak-pylori-microbe", "ak-hbv-p53", "ak-ebna-latencia", "ak-burkitt-t814", "ak-myc-t814",
                               "ak-schistosoma", "ak-clonorchis", "ak-vacinas-recombinantes", "ak-hpv-alto-risco", "ak-kshv-rb", "ak-hbv-metade-chc")}
for _k in ("ak-protooncogene-funcao", "ak-clonorchis", "sh-1792695029189", "sh-1792695028840", "sh-1794420146803"):
    REESCRITA_MOTIVOS.setdefault(_k, {})["Extra"] = ("cópia mantida como está no conteúdo; o build só retirou o crédito visível da figura "
                                                     "(gate de imagem: fonte embaixo distrai) e normalizou o destaque")
REESCRITA_MOTIVOS.setdefault("sh-1794420146803", {})["Text"] = ("cópia NEBLI viva da aula 75, associada aqui; o build tirou o negrito de dentro da lacuna, "
                                                                "que o gate de forma reprova, sem mudar texto nem lacunas")
REESCRITA_MOTIVOS.setdefault("ak-hcc-microbe", {})["Text"] = ("tirei Aspergillus da lacuna (aflatoxina é carcinógeno químico, aula 77/79, e já tem card NEBLI) e "
                                                              "dividi a resposta em HBV e HCV, para a lacuna ficar curta como Davi pede")
REESCRITA_MOTIVOS.setdefault("ak-hpv-alto-risco", {})["Text"] = ("lacuna original tinha quatro tipos numa frase só; deixei os dois tipos que a aula e a prova citam, "
                                                                 "em lacunas curtas, com E6/E7 como contexto")
REESCRITA_MOTIVOS.setdefault("ak-protooncogene-funcao", {})["Text"] = "retirei o sublinhado de dentro das lacunas, que o gate de forma reprova; texto e lacunas iguais"
REESCRITA_MOTIVOS.setdefault("ak-ebna-latencia", {})["Text"] = "a lacuna original tinha quatro palavras; deixei a sigla na lacuna e o nome por extenso ao lado, como Davi pede para sigla"
REESCRITA_MOTIVOS.setdefault("ak-burkitt-t814", {})["Text"] = "negrito retirado de dentro das lacunas (gate de forma); o destaque da fonte continua no contexto, texto e lacunas iguais"
REESCRITA_MOTIVOS.setdefault("ak-myc-t814", {})["Text"] = "negrito retirado de dentro das lacunas (gate de forma); mantive o itálico de c-myc, que é nome de gene"
for _k in ("ak-kshv-microbe", "ak-kaposi-hiv"):
    REESCRITA_MOTIVOS[_k]["Extra"] = ("figuras do AnKing com largura fixa (370 px e 328 px) não ocupavam a tela do celular; "
                                      "troquei só os atributos de tamanho por largura responsiva, sem mexer no conteúdo")
SECOES_MOTIVO = ""
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-pt78-20261116a"
SHORT = "pt78"
LESSON = "2026-uc03-patologia-78-carcinogenos-biologicos"
DECK = "NEBLI::UC03::P4::Patologia::78 Carcinógenos biológicos"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 16/11/2026"
MEDIA = {n: f"img/{n}" for n in (
 "pt78-risco-relativo.png", "pt78-transducao-genomas.png", "pt78-protooncogene-receptor.png", "pt78-oncoproteinas-localizacao.png",
 "pt78-insercional.png", "pt78-seis-familias.png", "pt78-e6-e7-p53-prb.png", "pt78-tax-fluxo.png", "pt78-hepatite-cronica-curva.png",
 "pt78-burkitt-t814.png", "pt78-burkitt-malaria.png", "pt78-burkitt-igh-myc.png", "pt78-src-c-v.png",
 "pt78-insercional-myc.png", "pt78-insercional-pim.png", "pt78-kaposi-haart-ct.png", "pt78-rsv-src-genomas.png")}
IMG = lambda n: f'<br><br><img src="{n}" style="width:100%;max-width:850px;height:auto">'
BUSCA = ("Três caminhos (16/11/2026): seções de recurso do AnKing (busca/secoes: Pathoma Carcinogenesis, FirstAid Neoplasia/Carcinogens, "
         "Physeo Carcinogenesis, B&B Neoplasia); palavra-chave em AnKing e Referências Externas (busca/anking.txt, 17 rótulos); "
         "significado em todos os acervos, inclusive NEBLI-vivo (busca/semantica.jsonl). ")
EXCLUIDOS = [
 (1481335541845, "t(8;14) do Burkitt: o revisor mostrou que repete ak-myc-t814 e burkitt-duas-marcas; fica uma nota só"),
 (1481335558657, "starry-sky e índice mitótico do Burkitt: morfologia do linfoma, que a aula não dá (a aula usa Burkitt como exemplo de mecanismo)"),
 (1481335533276, "Burkitt africano da mandíbula: apresentação clínica, fora do recorte de mecanismo desta aula"),
 (1394240523986, "Papanicolaou como padrão-ouro de rastreamento: é da 74 Epidemiologia dos tumores"),
 (1499999109081, "mutagênese insercional como risco do tisagenlecleucel: terapia CAR-T, clínica fora da aula"),
 (1486591331907, "alfafetoproteína como marcador do hepatocarcinoma: diagnóstico, fora da aula"),
 (1461794652364, "interferon-α para tratar sarcoma de Kaposi: tratamento, fora da aula"),
 (1516759229282, "angiomatose bacilar no diferencial do Kaposi: clínica dermatológica, fora da aula"),
 (1509930430169, "praziquantel para Clonorchis: tratamento, fora da aula"),
]
FORA_DO_RECORTE = [
 "Rastreamento (Papanicolaou) e epidemiologia do câncer de colo: aula 74.",
 "Oncogenes e genes supressores em detalhe (Ras, p53, Rb, ciclo celular): aula 76 e UC01 Biologia Celular 40.",
 "Carcinógenos físicos e químicos (radiação, HPA, aflatoxina): aulas 77 e 79.",
 "Ciclo de replicação do HPV, do EBV e dos retrovírus: aulas 57-59 (Microbiologia).",
 "Imunologia dos tumores e checkpoints: aula 81.",
]
A_ = "A-carcinogenos-biologicos"

B1, B2, B3, B4, B5, B6, B7 = "B1", "B2", "B3", "B4", "B5", "B6", "B8"

CARDS = [
 # ---------------- B1 · onde o agente infeccioso entra e como a associação foi descoberta ----------------
 au('origens-cancer-org', ORG('<b>Acquired causes of cancer</b>:<br><br>Ionising radiation and UV light: {{c1::physical}}<br>Hundreds of compounds in cigarette smoke: {{c1::chemical}}<br>Chronic infection by a virus, bacterium or helminth: {{c1::biological}}'),
    'A-aula', B1, 'as três vias adquiridas de câncer', 2, 'item da aula sem card de acervo que separe as três vias adquiridas',
    extra='Inherited mutations explain a minority of tumours; most damage is acquired.<br>Biological agents account for 15 to 20% of human cancers.',
    itens=['L2', 'R25-1'], organizador=True,
    lacuna='busquei "carcinogen classes", "physical chemical biological carcinogens" no AnKing (FirstAid Carcinogens, Pathoma Important_Carcinogens) e por significado em todos os acervos: os cards listam carcinógenos um a um, nenhum separa as três vias'),
 au('rous-filtrado', 'In 1911 <b>Peyton Rous</b> injected a healthy chicken with a <u>cell-free filtrate</u> of a sarcoma, fine enough to hold back bacteria, and the bird grew the {{c1::same tumour}}',
    'A-aula', B1, 'experimento de Rous', 8, 'item da aula sem card de acervo',
    extra='A transmissible agent, not the transplanted cells, carried the tumour.<br>The agent was later named Rous sarcoma virus.',
    itens=['L3', 'L8', 'R25-2'],
    lacuna='busquei "Rous sarcoma virus", "src", "filterable agent" no AnKing e nos acervos externos por palavra e por significado; o acervo só traz Rous como fonte do v-src em tabelas de oncogenes, sem o experimento'),
 au('primeira-associacao-humana', 'The first virus tied to a human tumour was {{c1::EBV}}, isolated in 1965 from a <b>Burkitt lymphoma</b> sample',
    'R-detalhe', B1, 'primeira associação vírus-tumor em humanos', 3, 'item da aula sem card de acervo',
    extra='Before that, the evidence came from birds, rabbits and hamsters.<br>Hepatitis B and liver cancer followed at the end of the 1960s.',
    itens=['L3', 'L4'],
    lacuna='busquei "first human tumour virus", "1965 Burkitt EBV discovery" por palavra e significado; os acervos trazem a associação EBV-Burkitt, nunca a data nem a primazia'),
 au('carga-populacional', 'Oncogenic viruses are ordinary passengers: about {{c1::90}}% of adults carry <b>EBV</b> and roughly {{c2::one third}} of people carry <b>HPV</b> at any time',
    'R-detalhe', B1, 'prevalência dos vírus oncogênicos', 5, 'número que a fala dá e o deck precisa para explicar o risco pequeno por pessoa',
    extra='There are also 300 to 400 million chronic HBV carriers and 25 million with HTLV-1.<br>A small risk per carrier still produces many tumours.',
    itens=['TR12', 'L5'],
    lacuna='busquei "EBV seroprevalence", "HPV prevalence adults" nos acervos; o AnKing traz prevalência de doença, não a carga de portadores que a aula usa'),

 # ---------------- B2 · panorama: seis famílias, todos os tumores ----------------
 au('sem-caracteristica-unica', 'No single feature marks an <b>oncogenic virus</b>: the human ones come from six families and carry either {{c1::DNA or RNA}} genomes',
    'A-aula', B2, 'não há característica comum aos vírus oncogênicos', 5, 'gabarito repetido nas P4 (2018 teste 7)',
    extra='Their routes differ too: sexual, parenteral, vertical, saliva or contact.<br>What they share is persistence and a large burden in populations.',
    itens=['L5', 'Q18-07'],
    lacuna='busquei "oncogenic virus DNA or RNA", "virus families cancer" por palavra e significado; o acervo lista micróbio por tumor, nunca a ausência de uma característica comum'),
 au('tumores-por-virus-org', ORG('Virus and the <b>tumour lineage</b> it causes:<br><br>Leukaemia of adult T cells: {{c1::HTLV-1}}<br>Vascular sarcoma of skin and viscera: {{c1::KSHV}}<br>Carcinoma of Merkel cells: {{c1::MCPyV}}'),
    'A-aula', B2, 'vírus e linhagem tumoral', 6, 'item da aula sem card de acervo (o AnKing cobre HPV, EBV e KSHV avulsos, não o eixo da linhagem)',
    extra='Lymphomas also come from EBV and HIV; carcinomas from HPV, HBV, HCV and EBV.<br>No tumour lineage is out of reach of a virus.',
    itens=['L6', 'Q18-11'], organizador=True,
    lacuna='busquei "oncogenic microbe", "virus associated tumour" no AnKing e externos; os cards existentes vão do tumor ao vírus um a um, sem o eixo carcinoma/sarcoma/linfoma/leucemia'),
 ak('ak-hpv-microbe', 1496159486876, 'V-hy', B2, 'HPV e carcinoma cervical, anogenital e de cabeça e pescoço', 6, 'AnKing que serve ao item do painel de vírus e tumores', itens=['L6', 'L37']),
 ak('ak-ebv-microbe', 1496159344591, 'V-hy', B2, 'EBV e carcinoma nasofaríngeo e linfomas', 6, 'AnKing que serve ao item do painel de vírus e tumores', itens=['L6', 'L37']),
 ak('ak-kshv-microbe', 1496159409280, 'V-hy', B2, 'KSHV e sarcoma de Kaposi', 6, 'AnKing que serve ao item do painel de vírus e tumores', itens=['L6', 'L37'], fields_override={'Extra': _extra_responsivo(1496159409280)}),
 ak('ak-htlv-microbe', 1496159468936, 'A-aula', B2, 'HTLV-1 e leucemia/linfoma de células T do adulto', 6, 'AnKing que serve ao item do painel de vírus e tumores', itens=['L6', 'L37']),
 ak('ak-hcc-microbe', 1496159440092, 'V-hy', B2, 'HBV e HCV no carcinoma hepatocelular', 6, 'AnKing que serve ao item do painel de vírus e tumores', itens=['L6', 'L37', 'L38'],
    text='Which <b>oncogenic viruses</b> are associated with <u>hepatocellular carcinoma</u>?<br><br>{{c1::HBV}} and {{c1::HCV}}'),
 ak('ak-pylori-microbe', 1517779075936, 'A-aula', B7, 'H. pylori no adenocarcinoma gástrico e no linfoma MALT', 42, 'AnKing que serve ao item dos agentes não virais', itens=['L42', 'Q17-23']),
 au('risco-relativo', 'Compared with uninfected people, chronic <b>HBV</b> carriers run about {{c1::100}}× the risk of liver cancer, and women persistently infected by high-risk HPV about {{c2::600}}× the risk of cervical precancer',
    'A-aula', B2, 'risco relativo das infecções virais', 39, 'gráfico da aula, número que situa o vírus entre os carcinógenos',
    extra='Alcohol raises oral cancer about fivefold and smoking lung cancer about tenfold.<br>Risks of this size put these viruses in IARC group 1.'+IMG("pt78-risco-relativo.png"),
    itens=['L39'],
    lacuna='busquei "relative risk HBV liver cancer", "HPV cervical relative risk" por palavra e significado; o acervo traz fatores de risco qualitativos, sem os números do gráfico da aula'),

 # ---------------- B3 · mecanismos diretos nos retrovírus animais ----------------
 au('rsv-src', 'Cultures infected by <b>Rous sarcoma virus</b> piled up transformed colonies, and the variant that still replicated <u>without transforming</u> had lost one gene, {{c1::src}}',
    'A-aula', B3, 'src como primeiro oncogene', 8, 'item da aula sem card de acervo',
    extra='Every retrovirus carries gag, pol and env; src was a fourth gene.<br>A gene able to turn cells was named an oncogene after this comparison.',
    itens=['TR22', 'L9', 'R25-2'],
    lacuna='busquei "Rous sarcoma virus src", "transformation defective retrovirus" no AnKing e externos, por palavra e por significado; nenhum card cobra a comparação entre o vírus com e sem src'),
 au('transducao-aguda', 'An <b>acute transforming retrovirus</b> carries an activated copy of a host growth gene, so its tumours appear fast and in {{c1::100%}} of infected animals',
    'V-prova', B3, 'transdução de oncogene ativado', 9, 'gabarito repetido nas P4 (2018 teste 5, 2019 teste 6, 2024 2.9)',
    extra='Carrying the stolen gene costs viral genes, so many of these viruses can no longer replicate.<br>No human virus transforms this way.'+IMG("pt78-transducao-genomas.png"),
    itens=['L9', 'L10', 'Q18-05', 'R21-2'],
    lacuna='busquei "acute transforming retrovirus", "transduced oncogene v-onc" por palavra e significado em AnKing, MCAT e externos; nenhum card do acervo trata dos retrovírus animais'),
 au('protooncogene-funcional', 'A <b>proto-oncogene</b> growth-factor receptor only signals while its ligand is bound, whereas the oncogenic version signals {{c1::without ligand}} and division never stops',
    'V-pilar', B3, 'proto-oncogene × oncogene na prática', 11, 'item da aula sem card de acervo que mostre o liga-desliga',
    extra='The cellular copy is written c-onc and the viral copy v-onc.<br>One mutated allele is enough, unlike tumour suppressors, which need both.'+IMG("pt78-protooncogene-receptor.png"),
    itens=['L11', 'R21-1'],
    lacuna='busquei "proto-oncogene gain of function", "growth factor receptor constitutively active" no AnKing (FirstAid Oncogenes, Pathoma Oncogenes) e por significado; os cards definem proto-oncogene, mas não o contraste ligante-dependente × constitutivo'),
 au('src-416-527', '<b>Src</b> is switched on by phosphorylation of tyrosine 416 and switched off at tyrosine {{c1::527}}, and the viral copy lacks the C-terminal tail that carries it',
    'A-aula', B3, 'como v-Src fica permanentemente ativa', 12, 'item da aula sem card de acervo',
    extra='Losing the off switch leaves a permanent growth signal.<br>This was the first proto-oncogene traced from a virus back to the cell.',
    itens=['L12', 'R25-3'],
    lacuna='busquei "Src tyrosine 527", "v-src truncated" no AnKing e externos; o acervo cita Src como tirosina-quinase não receptora, sem o sítio inibitório'),
 au('classes-oncoproteinas-org', ORG('<b>Retroviral oncoproteins</b>, by the job they take over:<br><br>Growth factor released by the cell: {{c1::Sis}}<br>Receptor tyrosine kinase at the membrane: {{c1::ErbB}}<br>Transcription factor in the nucleus: {{c1::Myc}}'),
    'R-org', B3, 'classes funcionais das oncoproteínas retrovirais', 13, 'item da aula sem card de acervo com este eixo',
    extra='Ras is the G protein of the group and Src the non-receptor kinase.<br>Every class sits on one growth pathway, at a different step.'+IMG("pt78-oncoproteinas-localizacao.png"),
    itens=['L13'], organizador=True,
    lacuna='busquei "retroviral oncoprotein classes", "sis erbB myc source virus" por palavra e significado; o AnKing organiza oncogenes humanos por classe, não as oncoproteínas retrovirais da tabela da aula'),
 au('drivers-humanos', 'Genes first found in retroviruses drive human tumours: <b>MYC</b> by {{c1::amplification}} or raised transcription, and RAS, RAF and EGFR by {{c2::activating mutations}}',
    'A-aula', B3, 'oncogenes retrovirais como drivers humanos', 13, 'ponto da fala que liga a lição animal à doença humana',
    extra='MYC in Burkitt lymphoma and neuroblastoma, RAS in pancreatic cancer, RAF in melanoma.<br>The virus pointed at the gene; in humans the mutation does the work.',
    itens=['TR40'],
    lacuna='busquei "oncogenes identified in retroviruses human cancer", "MYC amplification neuroblastoma" por palavra e significado; os cards tratam de cada oncogene humano isolado, sem a ligação com a descoberta retroviral'),
 au('transformacao-lenta', 'A <b>slow transforming retrovirus</b> carries no cellular oncogene, keeps replicating normally and causes tumours late, in a {{c1::minority}} of infected animals',
    'A-aula', B3, 'transformação lenta × aguda', 14, 'contraste que a prova cobra junto com a transdução',
    extra='With no stolen gene the genome is intact, so replication is unimpaired.<br>Its tumours come from where the provirus happens to land.',
    itens=['L14', 'R21-2'],
    lacuna='busquei "slow transforming retrovirus", "cis-activating provirus" por palavra e significado; nenhum card do acervo separa os dois tipos de retrovírus'),
 au('insercional-myc', 'In <b>insertional mutagenesis</b> the integrated LTR, a strong viral promoter, lands next to c-Myc and raises its {{c1::transcription}}',
    'V-prova', B3, 'mutagênese insercional por promotor', 15, 'mecanismo cobrado na P4 2017 2.2 e nos testes',
    extra='Retroviral integration is obligatory and the site is random.<br>No viral protein takes part: the accident alone changes the cell.'+IMG("pt78-insercional.png"),
    itens=['L15', 'TR26', 'Q17-22'],
    lacuna='busquei "insertional mutagenesis LTR promoter", "provirus upstream proto-oncogene" no AnKing e externos; o único card do acervo trata do risco da terapia CAR-T, não do mecanismo'),
 au('insercional-pim', 'A provirus landing in the 3\' end of <b>Pim-1</b> deletes the sequence that shortens its mRNA half-life, so the proto-oncogene rises by mRNA {{c1::stabilisation}}',
    'R-detalhe', B3, 'segunda via da mutagênese insercional', 15, 'item da aula sem card de acervo',
    extra='Two accidents, one result: a stronger promoter upstream or a longer-lived message downstream.<br>Neither needs a viral protein.',
    itens=['L15'],
    lacuna='busquei "Pim-1 mRNA stability provirus", "insertional mutagenesis mRNA half-life" por palavra e significado; nada no acervo cobre esta via'),
 ak('ak-protooncogene-funcao', 1496159985409, 'A-aula', B3, 'proto-oncogene é gene normal de crescimento', 11, 'AnKing que serve ao item do proto-oncogene celular', itens=['L11', 'R21-1'],
    text='<b>Proto-oncogenes</b> are essential for cell {{c1::growth}} and {{c2::differentiation}}'),

 # ---------------- B4 · vírus humanos: carcinógenos incompletos com oncogenes próprios ----------------
 au('carcinogeno-incompleto', 'Human tumour viruses are <b>incomplete carcinogens</b>: the virus starts the process, but the tumour still needs {{c1::cofactors}} and decades of time',
    'V-prova', B4, 'carcinógeno incompleto', 16, 'ideia central cobrada em quase todas as P4',
    extra='Diet, smoking and co-infections are the cofactors the professor names.<br>Most infected people never develop the cancer.',
    itens=['L16', 'L34', 'Q18-06'],
    lacuna='busquei "incomplete carcinogen", "virus cofactor cancer" no AnKing e nos externos por palavra e significado; o acervo não trabalha este conceito'),
 au('imunossuprimido-risco', 'Among the carriers of an <b>oncogenic virus</b>, the ones who most often develop its tumour are the {{c1::immunosuppressed}}',
    'V-prova', B4, 'imunossupressão aumenta a incidência', 16, 'gabarito da P4 2019 teste 7',
    extra='Losing surveillance lets the infected clone expand.<br>HIV raises the risk of any tumour about threefold.',
    itens=['L16', 'Q19-07', 'R21-3'],
    lacuna='busquei "immunosuppression virus associated tumour incidence" por palavra e significado; o AnKing liga HHV-8 e EBV a imunocomprometidos sem generalizar a regra'),
 au('oncogene-proprio', 'Unlike the animal retroviruses, <b>human tumour viruses</b> express oncogenes with no cellular counterpart: genes they keep for their own {{c1::viral cycle}}',
    'V-prova', B4, 'oncogene viral sem homólogo celular', 17, 'gabarito da P4 2018 teste 8 e 2024 2.10',
    extra='HPV, EBV, HTLV-1 and MCPyV work this way.<br>Nothing was stolen from the host, so there is no c-onc version to compare.',
    itens=['L17', 'Q18-08', 'Q19-09'],
    lacuna='busquei "viral oncogene no cellular homolog", "oncogenes important for viral cycle" por palavra e significado; nenhum card do acervo faz este contraste'),
 au('insercional-humanos', 'In humans, integration is an <b>accident of the route</b>, not a programme: HBV and HPV genomes found inside tumour DNA disturb the neighbouring genes by {{c1::insertional mutagenesis}}',
    'A-aula', B4, 'mutagênese insercional nos vírus humanos', 17, 'item da aula sem card de acervo',
    extra='HIV and HTLV-1 integrate obligatorily; HBV and HPV only sometimes.<br>In cervical cancer the integrated genome is clonal, so it came before the tumour.',
    itens=['L17', 'Q17-04'],
    lacuna='busquei "HBV integration hepatocyte genome", "HPV integration host genome" no AnKing e externos; só há um card sobre HBV inativar p53, sem a integração como mecanismo'),
 au('hit-and-run', 'In the <b>hit and run</b> hypothesis the viral genome or its proteins mutate the cell and the virus is afterwards {{c1::cleared}}, leaving the damage behind',
    'R-detalhe', B4, 'hit and run', 17, 'terceiro mecanismo direto, no slide II da aula',
    extra='Proposed for HSV and CMV, and hard to prove because the suspect has left.<br>It would explain tumours where no viral genome is found.',
    itens=['S223'],
    lacuna='busquei "hit and run oncogenesis", "virus mutagenic then cleared" por palavra e significado; nada no acervo'),
 sh(1792695029189, 'verde', B4, 'E6 degrada p53', 18, 'cópia NEBLI viva que já diz o item da aula (não recriar)', itens=['L18', 'Q16-13', 'R6-1']),
 sh(1792695028840, 'verde', B4, 'E7 degrada pRb', 18, 'cópia NEBLI viva que já diz o item da aula (não recriar)', itens=['L18', 'Q15-18', 'R6-1']),
 au('e6-e7-pleiotropicas', '<b>E6 and E7</b> are small pleiotropic HPV proteins that immortalise keratinocytes: they force DNA replication out of context, block apoptosis and blunt the {{c1::immune response}}',
    'V-pilar', B4, 'o que E6 e E7 fazem juntas', 18, 'item da aula sem card de acervo que reúna as três consequências',
    extra='E6 degrades p53 and E7 degrades pRb, the two brakes of the cycle.<br>The virus needs S-phase machinery in a cell that has stopped dividing.'+IMG("pt78-e6-e7-p53-prb.png"),
    itens=['L18', 'L19', 'Q17-04', 'R6-1'],
    lacuna='busquei "E6 E7 pleiotropic keratinocyte immortalisation" no AnKing e externos por palavra e significado; os cards cobrem E6-p53 e E7-Rb separados, nenhum reúne imortalização, apoptose e evasão'),
 au('hpv-integracao-e2', 'Integration of the <b>HPV</b> genome breaks the E1/E2 reading frame, and without the viral repressor {{c1::E2}} the cell overexpresses E6 and E7',
    'A-aula', B4, 'por que a integração aumenta E6/E7', 18, 'mecanismo do livro da aula (Robbins cap. 7) que explica a lâmina',
    extra='In benign warts the genome stays episomal; in cancer it is integrated.<br>Cells with integrated HPV show more genomic instability.',
    itens=['RB-2', 'Q17-04'],
    lacuna='busquei "HPV integration E2 loss E6 E7 overexpression" por palavra e significado em todos os acervos; nenhum card traz o papel repressor de E2'),
 au('e6-telomerase', 'Besides degrading p53, <b>E6</b> of high-risk HPV degrades the pro-apoptotic BAX and switches on {{c1::telomerase}}',
    'R-detalhe', B4, 'outras ações de E6', 20, 'ponto do livro da aula que completa os hallmarks cobertos por E6/E7',
    extra='That adds limitless replication to the loss of the p53 brake.<br>High-risk E6 binds p53 more tightly than low-risk E6.',
    itens=['RB-2', 'L20'],
    lacuna='busquei "E6 telomerase BAX degradation" por palavra e significado; o acervo só traz E6 contra p53'),
 au('tax-htlv', 'The <b>Tax</b> protein of HTLV-1 switches on IL-2 and its receptor, so the infected T cell keeps dividing while Tax also blocks DNA {{c1::repair}} and cell-cycle arrest',
    'V-pilar', B4, 'Tax do HTLV-1', 21, 'item da aula sem card de acervo (o AnKing só liga HTLV-1 a ATLL)',
    extra='Division with broken repair and no apoptosis gives genomic instability and immortalisation.<br>Leukaemia appears in 3 to 5% of carriers, decades later.'+IMG("pt78-tax-fluxo.png"),
    itens=['L21', 'RB-1', 'R25-3'],
    lacuna='busquei "Tax HTLV-1", "IL-2 receptor transactivation" no AnKing, MCAT e externos; o único resultado é um card de retrovírus diploides, sem Tax'),
 au('retrovirus-complexos', '<b>HIV and HTLV-1</b> are complex retroviruses: beyond gag, pol and env they carry an extra region whose proteins run the viral cycle and behave as {{c1::oncogenes}}',
    'A-aula', B4, 'retrovírus complexos', 17, 'ponto da fala que explica de onde vem Tax',
    extra='Tax is the example: it is needed for transcription from the viral LTR.<br>Simple retroviruses carry no such region.',
    itens=['TR50', 'L17'],
    lacuna='busquei "complex retrovirus accessory genes", "HTLV genome tax region" por palavra e significado; nada no acervo distingue retrovírus simples de complexo'),
 au('convergencia-p53-prb', '<b>Every human tumour virus</b> converges on the same two brakes, inactivating {{c1::p53}} and {{c1::pRb}}, and all of them also evade interferon',
    'V-pilar', B4, 'alvos comuns dos vírus oncogênicos', 22, 'item da aula sem card de acervo',
    extra='HPV uses E6 and E7, EBV LMP-1, HBV HBx, KSHV LANA, HCV core and NS5.<br>They also push protein synthesis and autophagy, to make more virus.',
    itens=['L22', 'L36'],
    lacuna='busquei "viral proteins inactivate p53 Rb", "interferon evasion oncogenic virus" por palavra e significado; o acervo traz pares isolados (E6-p53, HBV-p53), nunca a convergência'),
 sh(1792695029538, 'verde', B4, 'câncer é subproduto acidental da replicação viral', 34, 'cópia NEBLI viva que já diz o item da aula (gabarito das P4)', itens=['L34', 'Q18-09', 'TR62']),
 au('ebv-lmp1-ebna2', 'In an EBV-infected B cell, <b>LMP-1</b> behaves as a permanently engaged {{c1::CD40}} receptor and EBNA-2 as an active {{c2::Notch}} receptor',
    'A-aula', B4, 'oncoproteínas do EBV', 22, 'mecanismo do livro da aula para o oncogene viral próprio do EBV',
    extra='The B cell grows as if a helper T cell were signalling, with no T cell present.<br>LMP-1 also turns on BCL-2, so the cell resists apoptosis.',
    itens=['RB-3', 'R6-2'],
    lacuna='busquei "LMP-1 CD40 mimic", "EBNA-2 Notch" no AnKing e externos; só há cards sorológicos de EBNA, sem a função oncogênica'),
 ak('ak-hbv-p53', 1526999515077, 'A-aula', B4, 'HBV integrado inativa p53', 24, 'AnKing que serve ao item do mecanismo direto do HBV', itens=['L24', 'Q25-32']),
 ak('ak-ebna-latencia', 1403149942402, 'A-step', B4, 'EBNA é o antígeno da latência do EBV', 22, 'AnKing que serve ao item da latência do EBV na carcinogênese', itens=['TR94'],
    text='Which serological antigen from <b>EBV</b> is seen in <u>latent</u> infection?<br><br>{{c1::EBNA}}, the Epstein-Barr nuclear antigen'),

 au('genoma-em-todas-as-fases', 'Because the virus is the <b>cause</b> and not a passenger, part of its genome is found in the tumour cells at {{c1::every stage}} of the disease',
    'V-prova', B4, 'genoma viral presente em todas as fases', 17, 'gabarito repetido nas P4 (2018 teste 4, 2024 2.8)',
    extra='In cervical cancer and in ATLL the integration site is clonal, so it was there before the tumour grew.<br>A virus that arrived after transformation would be found in only part of the cells.',
    itens=['Q18-04', 'L17'],
    lacuna='busquei "viral genome present all stages tumour", "clonal integration tumour" no AnKing e externos por palavra e significado; nenhum card cobra este critério de causalidade'),

 au('cooperacao-oncogenes', 'The <b>acute retroviruses</b> able to carry <u>two</u> host oncogenes at once, such as <i>erbA</i> with <i>erbB</i>, gave rise to the idea of oncogene {{c1::cooperation}}',
    'R-detalhe', B3, 'cooperação entre oncogenes', 10, 'falta apontada pelo revisor: item L10 sem card (só verso e figura)',
    extra='Their tumours showed that one activated oncogene is rarely enough to transform a cell.<br>In humans the same idea appears as the several mutations a tumour needs.',
    itens=['L10'],
    lacuna='busquei "oncogene cooperation", "two oncogenes transformation" no AnKing e externos, por palavra e significado; nada no acervo'),
 au('classes-oncoproteinas-org-2', ORG('<b>Retroviral oncoproteins</b>, more examples by function:<br><br>Membrane G protein with GTPase activity: {{c1::Ras}}<br>Non-receptor tyrosine kinase: {{c1::Src}}<br>Serine/threonine kinase: {{c1::Mos}}'),
    'R-org', B3, 'classes restantes das oncoproteínas', 13, 'falta apontada pelo revisor: a lâmina 13 lista nove classes e o deck cobria três',
    extra='Abl is another non-receptor tyrosine kinase and Akt another serine/threonine kinase.<br>Adaptor Crk, hormone receptor ErbA and lipid kinase PI3K complete the table.',
    itens=['L13'], organizador=True,
    lacuna='busquei "retroviral oncoprotein classes", "Ras Src Mos source virus" por palavra e significado; o AnKing classifica oncogenes humanos, não as oncoproteínas retrovirais'),
 au('hallmarks-virais', 'The viral oncoproteins reach almost every <b>hallmark of cancer</b>: HPV does it with E5, E6 and E7, and KSHV with LANA, vGPCR and {{c1::vFLIP}}',
    'A-aula', B4, 'proteínas virais cobrem os hallmarks', 20, 'falta apontada pelo revisor: lâminas 20, 35 e 36 sem card',
    extra='vFLIP: viral FLICE-inhibitory protein, which blocks apoptosis.<br>They all converge on the same targets: p53, pRb and the interferon response.',
    itens=['L20', 'L35', 'L36'],
    lacuna='busquei "hallmarks of cancer viral proteins", "KSHV LANA vGPCR vFLIP" no AnKing e externos; os cards de hallmark não mencionam proteína viral'),
 au('ebv-latencia-linfoma', 'The <b>EBV</b> latency programmes most linked to lymphoma are {{c1::II and III}}, the ones that express oncogenic proteins and RNAs',
    'R-detalhe', B6, 'padrões de latência do EBV e linfoma', 22, 'falta apontada pelo revisor: ponto da fala (p. 94) sem card',
    extra='Latency 0 and I, with almost no viral protein, are the quiet states in memory B cells.<br>Robbins notes that Burkitt cells themselves keep only EBNA-1, which is how they hide from T cells.',
    itens=['TR94'],
    lacuna='busquei "EBV latency programmes I II III lymphoma" no AnKing e externos; só há cards sorológicos de EBNA'),
 au('kshv-ciclina-vflip', '<b>KSHV</b> carries viral copies of the proteins that run the cell cycle and block death: the G1 cyclin (cyclin {{c1::D}}) and the apoptosis inhibitor vFLIP',
    'A-aula', B5, 'oncoproteínas do KSHV', 35, 'falta apontada pelo revisor: o flashcard de veterano cobra o KSHV e o deck só tinha o lado do EBV',
    extra='KSHV: Kaposi sarcoma herpesvirus, also called HHV-8.<br>LANA, another of its proteins, inactivates p53 and pRb.',
    itens=['R6-2', 'L35'],
    lacuna='busquei "KSHV viral cyclin vFLIP", "HHV-8 oncoproteins" no AnKing e externos; o acervo só liga HHV-8 ao sarcoma de Kaposi'),
 au('maioria-nunca-adoece', 'Of the people infected by a <b>human tumour virus</b>, {{c1::most}} never develop the tumour, and those who do take {{c2::years}}',
    'A-aula', B4, 'minoria adoece, e tarde', 16, 'falta apontada pelo revisor: gabarito cobrado na prova três vezes (P4 2018 teste 6, 2019 teste 8, 2024 2.12)',
    extra='The virus is necessary but not sufficient: cofactors and time complete the process.<br>Immunosuppressed carriers are the exception that develops it more often.',
    itens=['Q18-06', 'L16'],
    lacuna='busquei "most infected never develop cancer", "minority tumour years after infection" no AnKing e externos; nada cobra esta relação'),
 au('koilocito-alto-risco', 'A cervical lesion with <b>koilocytes</b> and dysplasia points to a {{c1::high-risk}} HPV type, such as 16 or 18, and not to the types that cause common warts',
    'A-aula', B4, 'coilócito e tipo de HPV', 18, 'falta apontada pelo revisor: gabarito da P3 2016 1.2 (coilocitose → HPV-16, não HPV-2)',
    extra='Koilocyte: a cell with a clear halo around a wrinkled nucleus.<br>HPV-2 causes skin warts and the low-risk types 6 and 11 cause genital warts.',
    itens=['Q16-12', 'L18'],
    lacuna='busquei "koilocyte HPV high risk", "HPV 2 benign wart" no AnKing; há cards do coilócito e dos tipos, nenhum liga o achado ao risco oncogênico cobrado na prova'),

 au('leucemia-aviaria-1908', 'Em 1908 o <b>filtrado</b> de sangue de aves com leucemia já transmitia a doença, mas o achado ficou esquecido porque a leucemia ainda não era contada como {{c1::tumor}}',
    'R-detalhe', B1, 'o primeiro experimento, esquecido', 3, 'falta do replanejamento página a página: a fala (p. 6) conta o episódio que a lâmina 3 só resume',
    extra='Three years later Rous repeated it with a solid sarcoma, and that one counted as a tumour.<br>Both filtrates were pushed through a filter that held back the smallest known bacterium.',
    itens=['TR6'],
    lacuna='busquei "avian leukosis virus", "filterable agent leukemia 1908" no AnKing e nos externos; nada no acervo'),
 au('linhagens-parentais', 'Todo <b>retrovírus transdutor</b> veio de uma de duas linhagens parentais, e a surpresa foi achar na célula sadia cópias quase iguais aos genes que esses vírus carregavam, provando a {{c1::origem celular}} do oncogene',
    'A-aula', B3, 'as duas linhagens e a origem celular', 13, 'falta do replanejamento página a página: ponto da fala (p. 28) sem card',
    extra='The parent viruses caused no tumour; the derivatives, carrying the extra sequence, did.<br>Avian tumours came from the avian leukosis line and murine ones from the murine leukaemia line.',
    itens=['TR28'],
    lacuna='busquei "cellular origin oncogene retrovirus", "avian leukosis virus" por palavra e por significado; nada no acervo'),
 au('kshv-no-saudavel', 'No <b>indivíduo imunocompetente</b> o KSHV faz o ciclo comum dos herpesvírus, latência e reativação com lise, e por isso a quase totalidade dos infectados fica {{c1::assintomática}}',
    'R-detalhe', B5, 'o KSHV quando a imunidade está inteira', 27, 'falta do replanejamento página a página: ponto da fala (p. 76) sem card',
    extra='The lytic cycle kills the cell it reactivates in, so no transformed clone accumulates.<br>KSHV: Kaposi sarcoma herpesvirus. It is the loss of this control that opens the way to the tumour.',
    itens=['TR76'],
    lacuna='busquei "HHV-8 latency reactivation", "asymptomatic KSHV infection" no AnKing e externos; o acervo só traz o sarcoma instalado'),
 au('microbiota-candidatos', 'A lista de agentes do grupo 1 continua aberta: além do <b>H. pylori</b>, estudos ligam a {{c1::microbiota}} à predisposição a alguns tumores',
    'R-detalhe', B7, 'novos agentes bacterianos', 42, 'falta do replanejamento página a página: ponto da fala (p. 104) sem card',
    extra='The professor expects new bacterium and cancer associations to be established.<br>The same happened with papillomaviruses and polyomaviruses, recognised decades after being described.',
    itens=['TR104'],
    lacuna='busquei "microbiome cancer risk", "bacteria carcinogenesis" no AnKing e nos externos; nada no acervo'),

 # ---------------- B5 · mecanismos indiretos ----------------
 au('indiretos-org', ORG('<b>Indirect routes</b> from infection to cancer:<br><br>Killing cells and forcing repair for decades: chronic {{c1::inflammation}}<br>Removing tumour surveillance: {{c1::immunodeficiency}}<br>Keeping the infection alive: immune {{c1::evasion}}'),
    'V-pilar', B5, 'os três mecanismos indiretos', 24, 'eixo que a P4 2017 2.2 e a P4 2025 3.2 cobram',
    extra='HBV and HCV act mainly by the first, HIV and HTLV-1 by the second.<br>Every virus uses the third to some degree.',
    itens=['L7', 'L24', 'S232', 'Q17-22'], organizador=True,
    lacuna='busquei "indirect carcinogenesis chronic inflammation", "immunodeficiency tumour surveillance" no AnKing e externos; não há card com os três eixos'),
 au('hepatite-cronica', 'In <b>chronic</b> hepatitis B or hepatitis C, the immune attack kills hepatocytes for decades, and every round of {{c1::regeneration}} copies DNA in an inflamed, oxidative field',
    'V-prova', B5, 'inflamação crônica e carcinoma hepatocelular', 25, 'questão de 1,5 ponto na P4 2025 (3.2) e de 0,5 (3.3)',
    extra='Waves of transaminases mark the repeated injury.<br>Dysplastic regenerative nodules are the step before hepatocellular carcinoma.'+IMG("pt78-hepatite-cronica-curva.png"),
    itens=['L25', 'Q25-32', 'Q25-33'],
    lacuna='busquei "chronic hepatitis regeneration hepatocellular carcinoma mechanism" no AnKing e externos; os cards listam a hepatite como fator de risco, sem o mecanismo de regeneração'),
 au('nfkb-hepatocito', 'In the inflamed liver, <b>NF-κB</b> switched on inside the hepatocyte blocks its {{c1::apoptosis}}, so cells carrying genotoxic damage go on dividing',
    'A-aula', B5, 'por que a inflamação crônica fixa a mutação', 25, 'mecanismo molecular do livro da aula para a lâmina 25',
    extra='Reactive oxygen species from immune cells supply the damage.<br>HBx adds a direct push from the virus itself.',
    itens=['RB-4'],
    lacuna='busquei "NF-kB hepatocyte apoptosis chronic inflammation cancer" por palavra e significado; nada no acervo'),
 au('hbv-sem-oncoproteina', 'Neither <b>HBV nor HCV</b> encodes a classic oncoprotein, so their main road to liver cancer is the {{c1::indirect}} one',
    'R-org', B5, 'HBV e HCV: direto × indireto', 24, 'a P4 2025 3.2 pede exatamente os dois eixos no HBV',
    extra='HBx and the HCV core protein still add direct effects on transcription and signalling.<br>HBV DNA integrates without a consistent target gene.',
    itens=['RB-4', 'Q25-32'],
    lacuna='busquei "HBV HCV no viral oncoprotein", "indirect mechanism hepatitis cancer" por palavra e significado; o acervo não contrasta os dois eixos'),
 au('hiv-imunossupressao', '<b>HIV</b> produces the most severe immunosuppression known, and the tumours that follow are caused by {{c1::other viruses}}: KSHV, EBV and HPV',
    'V-pilar', B5, 'HIV como mecanismo indireto', 26, 'item da aula sem card de acervo que diga que o tumor é de outro agente',
    extra='Kaposi sarcoma, non-Hodgkin lymphoma and cervical cancer are the AIDS-defining ones.<br>Some HIV proteins may also act directly.',
    itens=['L26', 'Q19-07'],
    lacuna='busquei "HIV associated malignancies other viruses" no AnKing e externos; os cards citam Kaposi e linfoma na AIDS, nenhum diz que o agente causal é outro vírus'),
 au('kaposi-haart', 'In AIDS the relative risk of <b>Kaposi sarcoma</b> is about {{c1::258}}×, and the lesions regress when {{c2::antiretroviral}} therapy restores immunity',
    'A-aula', B5, 'número e reversibilidade do Kaposi na AIDS', 29, 'tabela e fotografia da aula, com o argumento de que repor a imunidade trata o tumor',
    extra='Non-Hodgkin lymphoma runs about 78 times the general risk.<br>A tumour caused by another virus is controlled by treating the immunosuppression.',
    itens=['L28', 'L29'],
    lacuna='busquei "Kaposi sarcoma relative risk HAART regression" por palavra e significado; o acervo traz tratamento com interferon, não a regressão pela terapia antirretroviral'),
 au('kshv-abortivo', 'In HIV infection, inflammation reactivates <b>KSHV</b> into an abortive lytic cycle: with no {{c1::lysis}}, the viral proteins that drive the cell cycle stay inside and transform it',
    'R-detalhe', B5, 'por que o Kaposi aparece na AIDS', 27, 'item do slide II da aula sem card de acervo',
    extra='Lysis and cancer are incompatible: a cell that bursts does not become a tumour.<br>vGPCR, vFLIP and LANA are the proteins left behind.',
    itens=['S237', 'L27'],
    lacuna='busquei "abortive lytic KSHV", "lytic cycle shut down Kaposi" por palavra e significado; nada no acervo'),
 ak('ak-kaposi-hiv', 1488680746086, 'V-hy', B5, 'Kaposi ligado a HHV-8 e HIV', 27, 'AnKing que serve ao item da interação HIV-KSHV', itens=['L26', 'L27'], fields_override={'Extra': _extra_responsivo(1488680746086)}),
 sh(1792166978490, 'azul', B5, 'imunodeficiência aumenta o linfoma não-Hodgkin', 26, 'cópia NEBLI viva que já diz o item da aula', itens=['L26', 'L29']),

 # ---------------- B6 · Burkitt: direto e indireto no mesmo tumor ----------------
 au('burkitt-duas-marcas', '<b>Burkitt lymphoma</b> carries two marks: EBV infection and the t(8;14) translocation, which puts the MYC proto-oncogene under the busy promoter of the {{c1::immunoglobulin heavy chain}}',
    'V-prova', B6, 'as duas marcas do linfoma de Burkitt', 31, 'caso da P4 2024 e exemplo central da aula',
    extra='A B cell transcribes that promoter constantly, so MYC is transcribed constantly.<br>Outside Africa most cases carry the translocation without EBV.'+IMG("pt78-burkitt-t814.png"),
    itens=['L30', 'L31', 'Q24-27'],
    lacuna='busquei "Burkitt t(8;14) IgH promoter MYC" no AnKing e externos; há um card da translocação, nenhum explica por que o promotor de IgH ativa MYC'),
 au('malaria-cofator', 'Where <b>malaria</b> is endemic, the repeated attacks keep EBV-infected memory B cells {{c1::proliferating}}, and the growing clone collects the changes that end in lymphoma',
    'V-pilar', B6, 'a malária como cofator ambiental', 33, 'item da aula sem card de acervo; é o exemplo do carcinógeno incompleto',
    extra='Children there are bitten 200 to 300 times a day and have 3 to 4 attacks a month.<br>The environment supplies what the virus alone cannot.'+IMG("pt78-burkitt-malaria.png"),
    itens=['L32', 'L33', 'TR88'],
    lacuna='busquei "malaria Burkitt cofactor", "chronic malaria B cell proliferation EBV" por palavra e significado; nenhum card do acervo liga malária ao linfoma'),
 au('burkitt-geografia', '<b>Burkitt lymphoma</b> in sub-Saharan Africa is a childhood tumour, EBV-positive in over {{c1::95}}% of cases, while in the United States it appears after 60 and only about {{c2::20}}% are EBV-positive',
    'A-aula', B6, 'as duas epidemiologias do Burkitt', 31, 'número da fala que prova a necessidade do cofator',
    extra='Same morphology, two routes to the same translocation.<br>The endemic form follows the malaria map.',
    itens=['TR82', 'L31'],
    lacuna='busquei "endemic versus sporadic Burkitt EBV positivity" por palavra e significado; o acervo distingue as formas pela apresentação, sem as frequências de EBV'),
 au('burkitt-fuga-imune', 'Burkitt cells stop expressing <b>LMP-1</b> and <b>EBNA-2</b>, the EBV proteins that cytotoxic T cells recognise, which is the clone\'s route to immune {{c1::escape}}',
    'R-detalhe', B6, 'por que o clone sobrevive à imunidade', 33, 'ponto do livro da aula que fecha o raciocínio do Burkitt',
    extra='In immunosuppressed patients the EBV lymphomas do express them, because no T cells are left to attack.<br>Those tumours can regress when immunosuppression is lifted.',
    itens=['RB-3'],
    lacuna='busquei "Burkitt cells do not express LMP-1 EBNA2" por palavra e significado; nada no acervo'),
 sh(1792753609843, 'azul', B6, 'EBV: ciclo lítico no epitélio e latência na célula B de memória', 33, 'cópia NEBLI viva que já diz o item da aula', itens=['TR86', 'TR94']),

 # ---------------- B8 · fecho: IARC, agentes não virais, peso e prevenção ----------------
 au('take-home-org', ORG('<b>Take home</b> of viral carcinogenesis:<br><br>What the virus gains from the tumour: {{c1::nothing}}<br>What the tumour needs besides the virus: {{c1::cofactors}}<br>How long direct and indirect routes act: {{c1::decades}}'),
    'R-org', B7, 'as três mensagens finais da aula', 34, 'gabarito recorrente nas P4 (o câncer como acidente)',
    extra='Transformation is a side effect of manipulating the cell to make more virus.<br>That is why most infected people never develop cancer.',
    itens=['L34', 'TR62', 'Q18-09'], organizador=True,
    lacuna='busquei "transformation not part of viral cycle", "virus does not benefit from tumour" por palavra e significado; só há a cópia NEBLI viva sobre o acidente, nenhum card reúne as três mensagens'),
 au('iarc-grupo1-org', ORG('<b>IARC group 1</b> viruses, proven carcinogens in humans:<br><br>Two hepatitis viruses: {{c1::HBV and HCV}}<br>Two retroviruses: {{c1::HIV-1 and HTLV-1}}<br>Two herpesviruses: {{c1::EBV and KSHV}}'),
    'R-org', B7, 'os carcinógenos virais do grupo 1', 41, 'gabarito da P4 2019 teste 4',
    extra='High-risk HPV types complete the list; MCPyV and HPV68 are group 2A.<br>SV40 and CMV remain candidates, with no proof.',
    itens=['L41', 'Q19-04'], organizador=True,
    lacuna='busquei "IARC group 1 viruses", "type 1 carcinogen human virus" no AnKing e externos; nenhum card traz a classificação'),
 au('iarc-grupo1-familias-2', ORG('<b>IARC group 1</b> viruses, by family (continued):<br><br>Retroviridae: {{c1::HIV-1}} and HTLV-1<br>Papillomaviridae: the {{c1::high-risk}} HPV types<br>Polyomaviridae, group 2A: {{c1::MCPyV}}'),
    'R-org', B7, 'famílias restantes dos carcinógenos virais', 41, 'gabarito da P4 2019 teste 4 pede as famílias; a primeira nota cobre três e esta as demais',
    extra='MCPyV: Merkel cell polyomavirus, only probably carcinogenic (group 2A).<br>Adenovirus is not on the list, which is o que a prova cobra.',
    itens=['L41', 'Q19-04'], organizador=True,
    lacuna='busquei "IARC group 1 viruses", "virus family classification cancer" no AnKing e externos; nenhum card traz a classificação'),
 au('nao-virais-org', ORG('Non-viral <b>group 1 agents</b> and the tumour each one causes:<br><br>Gastric adenocarcinoma and MALT lymphoma: {{c1::Helicobacter pylori}}<br>Cholangiocarcinoma, from liver flukes: {{c1::Opisthorchis and Clonorchis}}<br>Squamous carcinoma of the bladder: {{c1::Schistosoma haematobium}}'),
    'R-org', B7, 'agentes infecciosos não virais', 42, 'gabarito da P4 2017 2.3 (bactéria, helminto e vírus)',
    extra='In all three it is the chronic infection, not a single event, that causes the tumour.<br>H. pylori was the first bacterium classified as carcinogenic.',
    itens=['L42', 'Q17-23'], organizador=True,
    lacuna='busquei "Schistosoma bladder", "Clonorchis cholangiocarcinoma", "H pylori gastric cancer" no AnKing; cada agente tem card próprio, nenhum reúne os três como grupo 1 não viral'),
 ak('ak-schistosoma', 1475463395276, 'V-hy', B7, 'Schistosoma haematobium e carcinoma de bexiga', 42, 'AnKing que serve ao item dos agentes não virais', itens=['L42', 'Q17-23']),
 ak('ak-clonorchis', 1509930058799, 'V-hy', B7, 'Clonorchis sinensis e colangiocarcinoma', 42, 'AnKing que serve ao item dos agentes não virais', itens=['L42', 'Q17-23']),
 sh(1794420146803, 'azul', B7, 'H. pylori aumenta adenocarcinoma gástrico e linfoma MALT', 42, 'cópia NEBLI viva que já diz o item da aula', itens=['L42', 'RB-5']),
 au('pylori-sequencia', '<b>H. pylori</b> gastritis reaches cancer through a sequence of atrophy, intestinal metaplasia and dysplasia, and it does so in about {{c1::3}}% of those infected',
    'A-aula', B7, 'como a gastrite crônica chega ao câncer', 42, 'mecanismo do livro da aula para o agente não viral',
    extra='CagA enters the epithelial cell and mimics unregulated growth-factor signalling.<br>The same inflammation and repair logic as chronic viral hepatitis.',
    itens=['RB-5'],
    lacuna='busquei "H pylori gastritis atrophy metaplasia dysplasia carcinoma", "CagA" no AnKing e externos; os cards ligam H. pylori ao tumor sem a sequência nem a fração'),
 au('fracao-atribuivel', 'When the tumour is essentially always viral, the <b>attributable fraction</b> reaches {{c1::100}}%, as in HTLV-1 leukaemia and Kaposi sarcoma, while for hepatitis C liver cancer it is near {{c2::20}}%',
    'R-detalhe', B7, 'fração atribuível por vírus', 38, 'tabela da aula que mede o peso de cada agente',
    extra='HBV accounts for 56% of its tumour and EBV for 50 to 85% of its own.<br>The fraction says how much of the tumour would vanish without the virus.',
    itens=['L38'],
    lacuna='busquei "attributable fraction virus cancer" por palavra e significado; nada no acervo'),
 sh(1792753617191, 'verde', B7, '15 a 20% dos cânceres humanos são virais', 37, 'cópia NEBLI viva que já diz o item da aula', itens=['L37', 'L41', 'R25-1']),
 au('prevencao-vacina', 'Prophylactic vaccines exist against two tumour viruses, <b>HBV and HPV</b>, and what they prevent is the {{c1::initial infection}}',
    'V-prova', B7, 'o que a vacina previne', 45, 'gabarito da P4 2018 teste 10, 2019 teste 11 e 2024 2.11',
    extra='They do not treat established infection or existing lesions.<br>Follow-up is over 30 years for HBV and about 12 for HPV; in Brazil the HPV vaccine is free from 9 to 14 years.',
    itens=['L45', 'Q18-10', 'Q19-11'],
    lacuna='busquei "HPV vaccine prevents infection", "hepatitis B vaccine cancer prevention" no AnKing; os cards tratam de doses, idade e tipo de vacina, não do que ela previne na carcinogênese'),
 ak('ak-vacinas-recombinantes', 1502065688092, 'A-step', B7, 'HBV e HPV têm vacinas recombinantes', 45, 'AnKing que serve ao item da profilaxia dos vírus tumorais', itens=['L45']),
 au('intervencao', 'Infection-related cancer leaves <b>room to intervene</b>: few carriers develop it, the tumour appears years later and, unlike most cancers, the {{c1::causal agent}} is known',
    'A-aula', B7, 'por que esses tumores são preveníveis', 44, 'fechamento da aula sem card de acervo',
    extra='Knowing the agent allows vaccination, screening and antiviral cure.<br>Hepatitis C can now be cured, removing the risk it carries.',
    itens=['L44'],
    lacuna='busquei "cancer prevention known infectious cause" por palavra e significado; nada no acervo'),
 au('paises-em-desenvolvimento', 'Most infection-related tumours happen in <b>developing countries</b>: about {{c1::80}}% of cervical cancers and {{c2::88}}% of their deaths',
    'R-detalhe', B7, 'distribuição global dos tumores infecciosos', 43, 'número da fala que a aula usa para falar de prevenção',
    extra='Screening and health systems, not the biology of the virus, explain the gap.<br>The agent is the same everywhere; the outcome is not.',
    itens=['L43'],
    lacuna='busquei "cervical cancer developing countries burden" por palavra e significado; o acervo traz epidemiologia dos EUA, não esta distribuição'),
 ak('ak-hpv-alto-risco', 1494087380814, 'A-aula', B4, 'tipos de HPV que codificam E6 e E7', 18, 'AnKing que serve ao item do HPV de alto risco cobrado na P3 2016', itens=['L18', 'Q16-12'],
    text='The HPV types that encode <b>E6 and E7</b> are the high-risk ones, led by {{c1::16}} and {{c1::18}}'),
 ak('ak-myc-t814', 1481335552189, 'V-hy', B6, 'a t(8;14) superexpressa c-myc', 31, 'AnKing que serve ao item da translocação do Burkitt', itens=['L31'],
    text='The <b>t(</b>{{c2::8}}<b>;</b>{{c2::14}}<b>) translocation</b> results in <u>overexpression</u> of <i>{{c1::c-myc}}</i>, which promotes growth'),
 ak('ak-kshv-rb', 1516759003698, 'A-aula', B4, 'KSHV também inativa pRb', 22, 'AnKing que serve ao item da convergência sobre p53 e pRb', itens=['L22', 'L35']),
 ak('ak-hbv-metade-chc', 1582564331167, 'A-step', B7, 'metade dos carcinomas hepatocelulares vem de HBV crônico', 38, 'AnKing que serve ao item da fração atribuível', itens=['L38']),
 sh(1794420132528, 'azul', B3, 'ganho de função converte proto-oncogene em oncogene', 11, 'cópia NEBLI viva da aula 75 que já diz o item', itens=['L11', 'R21-1']),
]


# ---- correções do revisor único (revisao.json): frente e verso que ele devolveu prontos ----
_rev = _json.loads((HERE / "revisao.json").read_text(encoding="utf-8"))
_por_chave = {c["key"]: c for c in _rev["cards"] if c.get("veredito") == "corrigir"}
_aplicadas = []
for _c in CARDS:
    _r = _por_chave.get(_c.get("key"))
    if not _r or _c["kind"] == "compartilhado":
        continue
    _f, _v = (_r.get("frente") or "").strip(), (_r.get("verso") or "").strip()
    if _v.startswith("(sem texto novo"):
        _v = ""
    if _c["kind"] == "autoral":
        if _f:
            _c["text"] = _f
        if _v:
            _c["extra"] = _v
    else:
        if _f:
            _c["text"] = _f
            REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = "correção do revisor único (revisao.json): " + _r.get("problema", "")[:160]
        if _v:
            _c["extra_add"] = _v
            REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Extra"] = "verso acrescentado por pedido do revisor único (cópia AnKing sem verso): " + _r.get("problema", "")[:120]
    _aplicadas.append(_c["key"])

# ---- etapa 5: profundidade (A1b). O revisor devolveu frente_profunda/verso_profundo para os autorais 'descreve' ----
for _c in CARDS:
    _r = _por_chave.get(_c.get("key")) or next((x for x in _rev["cards"] if x.get("key") == _c.get("key")), None)
    if not _r or _c["kind"] != "autoral":
        continue
    if _r.get("frente_profunda"):
        _c["text"] = _r["frente_profunda"]
    if _r.get("verso_profundo"):
        _c["extra"] = _r["verso_profundo"]

_negrito = {
 "hit-and-run": ("leaving the damage behind", "leaving the <b>damage behind</b>"),
 "retrovirus-complexos": ("such as HIV and HTLV-1", "such as <b>HIV</b> and <b>HTLV-1</b>"),
 "genoma-em-todas-as-fases": ("part of the viral genome", "part of the <b>viral genome</b>"),
 "hepatite-cronica": ("In chronic hepatitis B or C,", "In <b>chronic hepatitis</b> B or hepatitis C,"),
 "classes-oncoproteinas-org-2": ("Membrane G protein with GTPase activity", "Membrane <b>GTP-binding protein</b>"),
 "malaria-cofator": ("Chronic {{c1::malaria}}", "Chronic {{c1::malaria}} in <b>endemic Africa</b>"),
 "hallmarks-virais": ("Viral oncoproteins such as HPV E5, E6 and E7", "<b>Viral oncoproteins</b> such as HPV E5, E6 and E7"),
 "intervencao": ("an infection-related tumour has a known cause", "an <b>infection-related tumour</b> has a known cause"),
 "burkitt-fuga-imune": ("Burkitt cells <u>escape", "<b>Burkitt cells</b> <u>escape"),
 "transformacao-lenta": ("tumour <u>fast</u> in <u>all</u> infected animals", "tumour fast in all infected animals"),
 "transformacao-lenta2": ("tumour <u>late</u> in a <u>minority</u>", "tumour late in a <u>minority</u>"),
 "paises-em-desenvolvimento": ("where the health system fails to find them early", "where <u>screening</u> fails to find them early"),
}
_negrito["transformacao-lenta-2"] = ("<b>How animal retroviruses transform cells</b>:", "How <b>animal retroviruses</b> transform cells:")
for _c in CARDS:
    for _k2 in (_c.get("key"), str(_c.get("key")) + "-2"):
        _par = _negrito.get(_k2)
        if _par and _par[0] in _c.get("text", ""):
            _c["text"] = _c["text"].replace(*_par)

_ajustes_finais = {
 "kshv-ciclina-vflip": ("the G1 cyclin (cyclin {{c1::D}}) and the apoptosis inhibitor vFLIP",
                        "a {{c1::viral cyclin}} that pushes the G1 phase and the apoptosis inhibitor vFLIP"),
 "transformacao-lenta": ("Carries none, tumour <u>late</u> in a <u>minority</u>",
                         "Carries none, tumour late in a minority"),
 "iarc-grupo1-org": ("Hepatitis viruses: {{c1::HBV}} and {{c2::HCV}}<br>Retroviruses: {{c1::HIV-1}} and {{c2::HTLV-1}}<br>Herpesviruses: {{c1::EBV}} and {{c2::KSHV}}",
                      "Hepadnaviridae (partly double-stranded DNA): {{c1::HBV}}<br>Flaviviridae (single-stranded RNA): {{c1::HCV}}<br>Herpesviridae (double-stranded DNA): {{c1::EBV}} and KSHV"),
}
for _c in CARDS:
    _par = _ajustes_finais.get(_c.get("key"))
    if _par and _par[0] in _c.get("text", ""):
        _c["text"] = _c["text"].replace(*_par)

# ---- consertos da formatação final (agente independente, formatacao-final-parecer.json, 16/11) ----
_fmt_text = {
 "drivers-humanos": ("Genes first found in <b>acute retroviruses</b> drive human cancers: <b>MYC</b> by amplification or raised transcription, <b>RAS</b>, <b>RAF</b> and <b>EGFR</b> by {{c1::activating mutations}}",
   "Genes first found in <b>acute retroviruses</b> drive human cancers: MYC by amplification or raised transcription, RAS, RAF and EGFR by {{c1::activating mutations}}"),
 "maioria-nunca-adoece": ("{{c1::most}} infected people never develop the tumour, and those who do take years",
   "most infected people never develop the tumour, and those who do take {{c1::decades}}"),
 "retrovirus-complexos": ("Retroviruses with an extra 3' region, beyond <i>gag</i>, <i>pol</i> and <i>env</i>, that codes regulatory proteins, such as <b>HIV</b> and <b>HTLV-1</b>, are called {{c1::complex}} retroviruses",
   "Retroviruses with an <b>extra 3' region</b>, beyond <i>gag</i>, <i>pol</i> and <i>env</i>, that codes regulatory proteins, such as HIV and HTLV-1, are called {{c1::complex}} retroviruses"),
 "hallmarks-virais": ("The classic list of <b>cancer traits</b>, from sustained proliferation to immune evasion, is the {{c1::hallmarks of cancer}}, and viral oncoproteins such as HPV E5, E6 and E7 reach almost all of them",
   "The classic list of <b>traits</b> a cell acquires on the way to cancer, from sustained proliferation to immune evasion, is called the {{c1::hallmarks}} of cancer, and viral oncoproteins such as HPV E5, E6 and E7 reach almost all of them"),
 "kshv-abortivo": ("In HIV infection, inflammation reactivates <b>KSHV</b> into an abortive lytic cycle: with no {{c1::lysis}}, the viral proteins that drive the cell cycle stay inside and transform it",
   "In HIV infection, inflammation reactivates <b>KSHV</b> into an {{c1::abortive}} lytic cycle: the cell does not burst, so the viral proteins that drive the cell cycle stay inside and transform it"),
 "paises-em-desenvolvimento": ("About {{c1::80}}% of <b>cervical cancers</b>, all linked to HPV, are diagnosed in <b>developing countries</b>, where <u>screening</u> fails to find them early",
   "About {{c1::80}}% of <b>cervical cancers</b>, all linked to HPV, are diagnosed in developing countries, where <u>screening</u> fails to find them early"),
 "intervencao": ("Unlike most cancers, an <b>infection-related tumour</b> has a known cause, so it can be prevented by acting on the {{c1::infectious agent}}",
   "Unlike most cancers, an <b>infection-related tumour</b> has a known cause and appears only {{c1::years}} after the infection, which leaves a long window for prevention"),
}
_fmt_extra = {
 "sem-caracteristica-unica": ("The other three families: Papillomaviridae (HPV), Retroviridae (HIV-1, HTLV-1) and Polyomaviridae (MCPyV).",
   "The other three families: Papillomaviridae (HPV), Retroviridae (HIV-1 and HTLV-1, human T-lymphotropic virus 1) and Polyomaviridae (MCPyV, Merkel cell polyomavirus)."),
 "oncogene-proprio": ("HPV, EBV, HTLV-1 and MCPyV work this way.",
   "HPV, EBV, HTLV-1 (human T-lymphotropic virus 1) and MCPyV (Merkel cell polyomavirus) work this way."),
 "insercional-humanos": ("HIV and HTLV-1 integrate obligatorily",
   "HIV and HTLV-1 (human T-lymphotropic virus 1) integrate obligatorily"),
 "indiretos-org": ("HIV and HTLV-1 by the second.",
   "HIV and HTLV-1 (human T-lymphotropic virus 1) by the second."),
 "fracao-atribuivel": ("Hepatitis B virus accounts",
   "HTLV-1 is the human T-lymphotropic virus 1.<br>Hepatitis B virus accounts"),
 "iarc-grupo1-familias-2": ("HPV types 16 and 18 are the best known of the high-risk ones.",
   "HPV types 16 and 18 are the best known of the high-risk ones.<br>HTLV-1: human T-lymphotropic virus 1."),
 "e6-e7-pleiotropicas": ("E6 degrades p53 and E7 degrades pRb, the two brakes of the cell cycle.",
   "E6 degrades p53 and E7 degrades pRb (the retinoblastoma protein), the two brakes of the cell cycle."),
 "kshv-ciclina-vflip": ("LANA, another of its proteins, inactivates p53 and pRb.",
   "LANA, another of its proteins, inactivates p53 and pRb (the retinoblastoma protein)."),
 "hbv-sem-oncoproteina": ("HBx and the HCV core protein",
   "HBx (the hepatitis B virus X protein) and the HCV core protein"),
 "nfkb-hepatocito": ("HBx adds a direct push from the virus itself.",
   "HBx (the hepatitis B virus X protein) adds a direct push from the virus itself."),
 "ebv-lmp1-ebna2": ("The viral EBNA-2 acts the same way as an active Notch receptor.",
   "The viral EBNA-2 (Epstein-Barr nuclear antigen 2) acts the same way as an active Notch receptor."),
 "risco-relativo": ("put these viruses in IARC group 1.",
   "put these viruses in group 1 of the IARC (International Agency for Research on Cancer)."),
 "convergencia-p53-prb": ("HPV uses E6 and E7, EBV LMP-1, HBV HBx, KSHV LANA, HCV core and NS5.",
   "HPV uses E6 and E7, EBV LMP-1 (latent membrane protein 1), HBV HBx, KSHV (Kaposi sarcoma herpesvirus) LANA, HCV core and NS5.<br>pRb is the retinoblastoma protein."),
 "iarc-grupo1-org": ("High-risk HPV types complete the list.",
   "HBV and HCV are the hepatitis B and C viruses, EBV the Epstein-Barr virus and KSHV the Kaposi sarcoma herpesvirus; IARC is the International Agency for Research on Cancer.<br>High-risk HPV types complete the list."),
 "hallmarks-virais2": ("KSHV does the same with LANA, vGPCR, vFLIP and vIRF-1.",
   "KSHV (Kaposi sarcoma herpesvirus) does the same with LANA, vGPCR, vFLIP and vIRF-1."),
 "kshv-abortivo2": ("Lysis and cancer are incompatible",
   "KSHV is the Kaposi sarcoma herpesvirus.<br>Lysis and cancer are incompatible"),
 "retrovirus-complexos2": ("Tax of HTLV-1, for example, switches on transcription from the viral LTR.",
   "Tax of HTLV-1 (human T-lymphotropic virus 1), for example, switches on transcription from the viral promoter, the LTR (long terminal repeat)."),
}
for _c in CARDS:
    _k = _c.get("key")
    for _alvo, _par in ((_k, _fmt_text.get(_k)), (_k, None)):
        pass
    _par = _fmt_text.get(_k)
    if _par and _par[0] in _c.get("text", ""):
        _c["text"] = _c["text"].replace(*_par)
    for _kk in (_k, str(_k) + "2"):
        _pe = _fmt_extra.get(_kk)
        if _pe and _pe[0] in _c.get("extra", ""):
            _c["extra"] = _c["extra"].replace(*_pe)

_fmt_extra2 = {
 "retrovirus-complexos": ("Tax of HTLV-1, for example, switches on transcription from the viral LTR.",
   "Tax of HTLV-1 (human T-lymphotropic virus 1), for example, switches on transcription from the viral promoter, the LTR (long terminal repeat)."),
 "hallmarks-virais": ("They all converge on the same targets: p53, pRb and the interferon response.",
   "They all converge on the same targets: p53, pRb (retinoblastoma protein) and the interferon response."),
 "convergencia-p53-prb": ("HBV HBx, KSHV (Kaposi sarcoma herpesvirus) LANA",
   "HBV HBx (hepatitis B virus X protein), KSHV (Kaposi sarcoma herpesvirus) LANA"),
 "hbv-sem-oncoproteina": ("HBx (the hepatitis B virus X protein) and the HCV core protein",
   "HBx (hepatitis B virus X protein) and the HCV core protein"),
 "nfkb-hepatocito": ("HBx (the hepatitis B virus X protein) adds a direct push from the virus itself.",
   "HBx (hepatitis B virus X protein) adds a direct push from hepatitis B virus itself."),
}
for _c in CARDS:
    _pe = _fmt_extra2.get(_c.get("key"))
    if _pe and _pe[0] in _c.get("extra", ""):
        _c["extra"] = _c["extra"].replace(*_pe)

_fmt_extra3 = {
 "retrovirus-complexos": ("Tax of HTLV-1, for example, switches on transcription from the viral promoter, the LTR.",
   "Tax of HTLV-1 (human T-lymphotropic virus 1), for example, switches on transcription from the viral promoter, the LTR (long terminal repeat)."),
 "hbv-sem-oncoproteina": ("HBx inactivates p53, alters DNA repair",
   "HBx (hepatitis B virus X protein) inactivates p53, alters DNA repair"),
 "nfkb-hepatocito": ("HBx adds a direct push from hepatitis B virus itself.",
   "HBx (hepatitis B virus X protein) adds a direct push from hepatitis B virus itself."),
}
for _c in CARDS:
    _pe = _fmt_extra3.get(_c.get("key"))
    if _pe and _pe[0] in _c.get("extra", ""):
        _c["extra"] = _c["extra"].replace(*_pe)
_fig_troca = {"transducao-aguda": ("pt78-transducao-genomas.png", "pt78-rsv-src-genomas.png")}
for _c in CARDS:
    _t = _fig_troca.get(_c.get("key"))
    if _t and _t[0] in _c.get("extra", ""):
        _c["extra"] = _c["extra"].replace(*_t)

for _c in CARDS:
    if _c["kind"] == "text" and "text" not in _c:
        _novo = _sem_destaque_na_lacuna(_c["src"])
        _c["text"] = _novo
        REESCRITA_MOTIVOS.setdefault(_c["key"], {})["Text"] = ("negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, "
                                                               "MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está")
for _c in CARDS:
    if _c["kind"] == "autoral":
        _c["busca"] = BUSCA + _c.get("lacuna", "")

finalizar(CARDS, HERE, BUSCA)

# ---- consertos da 5ª passada da formatação final (linhas duplicadas pelas substituições em cascata) ----
_fmt5_extra = {
 "fracao-atribuivel": "HTLV-1 is the human T-lymphotropic virus 1.<br>Hepatitis B virus accounts for 56% of its tumours, Merkel cell polyomavirus for 80% and Epstein-Barr virus for 50 to 85% of theirs.",
 "iarc-grupo1-org": "HBV and HCV are the hepatitis B and C viruses, EBV the Epstein-Barr virus and KSHV the Kaposi sarcoma herpesvirus; IARC is the International Agency for Research on Cancer.<br>High-risk HPV types complete the list.<br>Merkel cell polyomavirus (MCPyV) and HPV68 are group 2A, SV40 and CMV remain candidates with no proof.",
 "iarc-grupo1-familias-2": "Adenovirus is not a group 1 family.<br>HPV types 16 and 18 are the best known of the high-risk ones.<br>HTLV-1: human T-lymphotropic virus 1.",
 "retrovirus-complexos": "Tax of HTLV-1 (human T-lymphotropic virus 1), for example, switches on transcription from the viral promoter, the LTR (long terminal repeat).<br>Simple retroviruses carry no such region.",
 "e6-telomerase": "High-risk E6 binds p53 more tightly than low-risk E6.<br>Telomerase rebuilds the chromosome ends, so the cell does not run out of divisions.",
 "linhagens-parentais": "The parent viruses caused no tumour, while the derivatives, carrying the extra sequence, did.<br>That is how the first oncogenes were shown to be cellular genes the virus had picked up, not viral inventions.",
}
_fmt5_text = {
 "linhagens-parentais": "Every <b>transducing retrovirus</b> descends from a harmless parent line (avian leukosis or murine leukaemia virus), and the extra sequence that makes it transform is nearly identical to a gene already present in the {{c1::host genome}}",
}
for _c in CARDS:
    if _c["kind"] != "autoral":
        continue
    if _c.get("key") in _fmt5_extra:
        _c["extra"] = _fmt5_extra[_c["key"]]
    if _c.get("key") in _fmt5_text:
        _c["text"] = _fmt5_text[_c["key"]]
    if _c.get("key") == "origens-cancer-org":
        _c["text"] = _c["text"].replace("<b>Acquired causes of cancer</b>, of which infection is the only one whose cause can be prevented:",
                                        "<b>Acquired causes of cancer</b>, grouped by the kind of agent:")

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {
 "pt78-risco-relativo.png": "gráfico de barras do risco relativo (álcool 5, fumo 10, HBV 100, HPV 600), recortado sem o título do slide; legível a 390 px",
 "pt78-transducao-genomas.png": "painel dos genomas de retrovírus transdutores (progenitor gag-pol-env e derivados com src, myc, ras), mostra o gene extra em vermelho",
 "pt78-protooncogene-receptor.png": "receptor de fator de crescimento inativo e ativado na membrana, com a seta para divisão celular normal",
 "pt78-oncoproteinas-localizacao.png": "esquema da célula com cada classe de oncoproteína no seu lugar (receptores, proteínas G, quinases citoplasmáticas, fatores nucleares)",
 "pt78-insercional.png": "esquema da mutagênese insercional: provírus a montante do proto-oncogene aumentando a transcrição e provírus interrompendo um supressor",
 "pt78-e6-e7-p53-prb.png": "esquema compacto p53 ⊣ E6 E7 ⊣ pRb, só a figura, sem o texto do slide",
 "pt78-tax-fluxo.png": "fluxograma do Tax do HTLV-1 (replicação de T, reparo, parada do ciclo) até evolução tumoral",
 "pt78-hepatite-cronica-curva.png": "curva da hepatite B crônica ao longo de 50 anos, com DNA viral e ALT alternando em ondas",
 "pt78-burkitt-t814.png": "cariótipo da t(8;14) com myc indo do cromossomo 8 para o 14 ao lado de IgH",
 "pt78-burkitt-malaria.png": "esquema da expansão de clones B infectados pelo EBV em região endêmica de malária até o câncer",
}
REVISAO = {}
ESCOPO = {
 "objetivo": "Como um agente infeccioso causa câncer: mecanismos diretos (oncogene transduzido, mutagênese insercional, oncogene viral próprio) e indiretos (inflamação crônica, imunodeficiência, evasão), com os agentes do grupo 1 e a prevenção.",
 "centrais": [
   ["mecanismos diretos nos retrovírus animais", "transducao-aguda", "protooncogene-funcional", "insercional-myc", "rsv-src", "src-416-527"],
   ["vírus humanos como carcinógenos incompletos", "carcinogeno-incompleto", "oncogene-proprio", "genoma-em-todas-as-fases", "imunossuprimido-risco"],
   ["E6/E7 e Tax", "e6-e7-pleiotropicas", "tax-htlv", "convergencia-p53-prb", "hpv-integracao-e2"],
   ["mecanismos indiretos", "indiretos-org", "hepatite-cronica", "hiv-imunossupressao", "hbv-sem-oncoproteina"],
   ["o caso misto do Burkitt", "burkitt-duas-marcas", "malaria-cofator"],
   ["agentes do grupo 1 virais e não virais", "prevencao-vacina"]],
 "exemplos": ["linfoma de Burkitt na África", "sarcoma de Kaposi na AIDS", "carcinoma hepatocelular na hepatite crônica"],
 "outras_aulas": ["76 oncogenes e genes supressores", "77/79 carcinógenos físicos e químicos", "74 epidemiologia dos tumores", "58-59 multiplicação e patogênese viral", "81 imunologia dos tumores"],
 "cronograma": {"aulas_vizinhas": ["74 Epidemiologia dos tumores", "75 Biologia e crescimento dos tumores", "76 Oncogenes e supressores", "77 Carcinógenos físicos e químicos", "79 Carcinogênese sequencial", "81 Imunologia dos tumores"]},
}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
