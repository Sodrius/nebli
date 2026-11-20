# Especificação — 76 Oncogenes e genes supressores de tumor (UC03 P4, Patologia; 42 lâminas no bloco II + 48 no bloco I).
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, _call


def _sem_destaque_na_lacuna(nid):
    """Gate de forma (MODELOS-AUTORAL C1): tira negrito, itálico e sublinhado de dentro das lacunas, preservando o resto."""
    v = _call("notesInfo", notes=[nid])[0]["fields"]["Text"]["value"]
    def limpa(m):
        return "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|em|strong)>", "", m.group(2)) + "}}"
    return _re.sub(r"\{\{c(\d+)::(.*?)\}\}", limpa, v, flags=_re.S)

PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
SECOES_MOTIVO = ("Seções do tema percorridas inteiras e decididas card a card em busca/varredura-anking.json (148 HY 1-3: 42 entram, 106 fora com motivo): "
                 "Pathoma 03_Neoplasia::02_Carcinogenesis 2_Oncogenes e 3_Tumor_Suppressor_Genes, FirstAid 03_Neoplasia 08_Oncogenes e 09_Tumor_suppressor_genes, "
                 "Bootcamp Pathology 08_Cell_Growth_Regulation e 09_Oncogenes_and_Tumor_Suppressor_Genes, OME 07_Biology_of_Cancer e 05_Cell_Cycle, B&B 11_Neoplasia.")
SECOES_DA_AULA = ["#AK_Step1_v12::#Pathoma::03_Neoplasia::02_Carcinogenesis::2_Oncogenes",
                  "#AK_Step1_v12::#Pathoma::03_Neoplasia::02_Carcinogenesis::3_Tumor_Suppressor_Genes",
                  "#AK_Step1_v12::#FirstAid::04_Pathology::03_Neoplasia::08_Oncogenes",
                  "#AK_Step1_v12::#FirstAid::04_Pathology::03_Neoplasia::09_Tumor_suppressor_genes"]
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-pt76-20261120a"
SHORT = "pt76"
LESSON = "2026-uc03-patologia-76-oncogenes-supressores"
DECK = "NEBLI::UC03::P4::Patologia::76 Oncogenes e genes supressores de tumor"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 20/11/2026"
MEDIA = {n: f"img/{n}" for n in (
 "pt76-ras-ciclo-gtp.png", "pt76-ativacao-protooncogene.jpeg", "pt76-two-hits.jpeg", "pt76-epigenetica.jpeg", "pt76-myc-ras-curvas.jpeg",
 "pt76-pet-fdg.png", "pt76-incidencia-idade.jpeg", "pt76-curvas-q7.png")}
BUSCA = ("Três caminhos (20/11/2026): seções de recurso do AnKing (busca/secoes, 249 seções; decisão card a card em busca/varredura-anking.json); "
         "palavra-chave em AnKing e Referências Externas; cruzamento com as notas NEBLI vivas (busca/entra-vs-vivo.json). ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'

B1, B2, B3, B4, B5 = "B1", "B2", "B3", "B4", "B5"
L = lambda t: ("busquei no AnKing (seções Pathoma 2_Oncogenes e 3_Tumor_Suppressor_Genes, FirstAid 08_Oncogenes e 09_Tumor_suppressor_genes, "
               "Bootcamp 08/09, OME Biology of Cancer), nas Referências Externas e nas notas NEBLI vivas: " + t)

CARDS = [
 # ──────────────── B1 · o câncer como processo microevolutivo clonal (lâminas 2 a 21) ────────────────
 au('sociedade-celulas', 'Normal cells divide <u>only on signal</u> and die when damaged. A cancer cell <b>ignores both</b> and is a {{c1::selfish::social behaviour}} cell',
    'V-pilar', B1, 'por que o comportamento egoísta é selecionado', 4, 'abre a aula: a lâmina 4 trata o tecido como sociedade de células',
    extra='Tissue cells cooperate: they proliferate on demand, stop on contact and sacrifice themselves<br>Breaking these rules gives a <b>growth advantage</b>, so the clone is selected',
    itens=['L4'],
    lacuna=L('o acervo define neoplasia e hallmarks, mas nenhum card diz por que ignorar os sinais sociais dá vantagem competitiva')),
 sh(1794420129031, 'azul', B1, 'as marcas do câncer que a aula lista', 6,
    'cópia NEBLI viva da aula 75: os hallmarks são as mesmas propriedades da lâmina 6', itens=['L6']),
 sh(1794420112829, 'azul', B1, 'carcinoma é epitelial e sarcoma é mesenquimal', 5,
    'cópia NEBLI viva da aula 75, que já ensina a classificação pelo tecido de origem', itens=['L5']),
 au('carcinoma-80', 'About {{c1::80}}% of human cancers are carcinomas because <b>epithelia</b> <u>keep dividing</u> in the adult and meet most external agents',
    'A-aula', B1, 'por que o carcinoma predomina', 5, 'lâmina 5 dá o número; o Alberts p. 1127 dá o porquê',
    extra='Proliferating tissue has more chances of a replication error.<br>Surface tissue also takes the chemical and physical hits.',
    itens=['L5', 'AB1127'],
    lacuna=L('há cards de nomenclatura tumoral na 75, mas nenhum explica por que a maioria dos cânceres nasce de epitélio')),
 sh(1794420124582, 'azul', B1, 'a progressão do epitélio até o carcinoma', 7,
    'cópia NEBLI viva da aula 75: hiperplasia, displasia e carcinoma in situ, as etapas da lâmina 7', itens=['L7', 'L8']),
 sh(1794420125127, 'rosa', B1, 'o carcinoma in situ ainda não atravessa a membrana basal', 7,
    'cópia NEBLI viva da aula 75, que marca o limite entre in situ e invasivo da lâmina 7', itens=['L7']),
 sh(1794420119603, 'azul', B1, 'invasão da membrana basal separa benigno de maligno', 11,
    'cópia NEBLI viva da aula 75, critério histológico da lâmina 11', itens=['L11']),
 au('benigno-maligno-consequencia', 'A benign tumour stays in place and is cured by removal; a <b>malignant</b> one <u>invades vessels</u> and seeds {{c1::metastases}}, which cause most cancer deaths',
    'A-aula', B1, 'por que a invasividade muda o desfecho', 11, 'lâmina 11 e Alberts p. 1127: a invasão é a propriedade decisiva',
    extra='<b>Invasiveness</b> is what turns a local problem into a systemic one',
    itens=['L11', 'AB1127'],
    lacuna=L('a 75 compara benigno e maligno pela histologia; falta a consequência clínica que a lâmina tira da invasão')),
 au('uma-mutacao-nao-basta', 'A <b>single mutation</b> cannot cause cancer, but a <u>limited number</u> in {{c1::critical}} genes can: every gene mutates many times in a lifetime',
    'V-pilar', B1, 'por que uma mutação não basta', 14, 'lâmina 14 e Alberts p. 1129: o argumento quantitativo',
    extra='About 10<sup>16</sup> cell divisions occur in a human life<br>The rare event is the <b>right combination</b> in one lineage',
    itens=['L14', 'EX2'],
    lacuna=L('os cards de hallmarks dizem que o câncer acumula mutações, nenhum traz o argumento de por que uma só não basta')),
 au('seis-sete-eventos', 'Cancer needs about {{c1::6 to 7}} <b>genetic and epigenetic events</b>, accumulated over 20 to 40 years',
    'A-aula', B1, 'quantos eventos e em quanto tempo', 16, 'lâmina 16: número de eventos e tempo',
    extra='Each rare event must be <b>selected</b> before the next one lands<br>An inherited first event means every cell starts one step ahead',
    itens=['L16'],
    lacuna=L('nenhum card do acervo traz o número de eventos nem a janela de tempo que a lâmina dá')),
 au('cooperacao-myc-ras', 'Mice carrying <b>Myc</b> and <b>Ras</b> together develop tumours far earlier than mice with either alone: the oncogenes {{c1::cooperate}}',
    'A-aula', B1, 'por que dois oncogenes cooperam', 15, 'lâmina 15: as três curvas do experimento',
    extra='Myc drives the cycle; Ras keeps the growth signal on.<br>One alone is held back by the barrier the other removes.' + IMG('pt76-myc-ras-curvas.jpeg'),
    itens=['L15'],
    lacuna=L('o acervo traz Myc e Ras separados; nenhum card explica a cooperação que a curva da lâmina mostra')),
 au('clone-x-inativo', 'In a woman, every tumour cell keeps the <u>same active <b>sex chromosome</b></u>, unlike the mosaic of normal tissue, so the tumour grew from a {{c1::single cell}}',
    'A-aula', B1, 'a prova da origem monoclonal', 18, 'lâmina 18: a prova do X inativo',
    extra='Random X inactivation is <b>inherited</b> by every daughter cell<br>A uniform patch in a mosaic betrays a clone',
    itens=['L18', 'F24p553', 'AB1128'],
    lacuna=L('a 75 diz que a neoplasia é monoclonal; nenhum card traz a evidência do X inativo que a lâmina usa')),
 sh(1792240571243, 'azul', B1, 'neoplasia é monoclonal e hiperplasia é policlonal', 18,
    'cópia NEBLI viva da aula 75: o contraste que fecha a prova de clonalidade', itens=['L18']),
 sh(1794420128377, 'azul', B1, 'expansão clonal e subclones', 17,
    'cópia NEBLI viva da aula 75: é o modelo de evolução clonal da lâmina 17', itens=['L17']),
 au('incidencia-idade', 'The chance of a tumour climbs steeply with <b>age</b>: one mutation would give a flat yearly risk, so the rising curve argues for {{c1::accumulated}} changes',
    'A-aula', B1, 'o que a curva de incidência prova', 19, 'lâminas 17 e 19: a segunda previsão do modelo clonal',
    extra='A one-step disease would have a <b>constant</b> hazard per year<br>The rising curve is the face of clonal evolution' + IMG('pt76-incidencia-idade.jpeg'),
    itens=['L19', 'F24p553'],
    lacuna=L('nenhum card do acervo liga a curva de incidência por idade ao número de mutações necessárias')),
 au('latencia-exposicao', 'Tumours appear only {{c1::decades}} after the <b>exposure</b> (smoking, atomic bombs, occupational agents) because the agent <u>supplies one step</u> of several',
    'A-aula', B1, 'por que há latência longa', 16, 'Alberts p. 1130, que explica a latência da lâmina 16',
    extra='The remaining steps depend on new rare mutations in that lineage.<br>Latency is the time selection needs, not the time the agent needs.',
    itens=['AB1130'],
    lacuna=L('as aulas 77 e 78 têm cards de agentes; nenhum explica por que o intervalo até o tumor é de décadas')),
 au('pet-fdg', 'A <b>PET</b> scan (positron emission tomography) lights a tumour up because its cells take up <u>far more</u> of the radioactive analogue of {{c1::glucose}}',
    'R-detalhe', B1, 'por que o PET enxerga o tumor', 10, 'lâmina 10: a imagem de PET-CT com FDG',
    extra='The analogue, <b>FDG</b>, is phosphorylated and cannot leave the cell<br>PI3K/Akt signalling raises glucose uptake in tumours' + IMG('pt76-pet-fdg.png'),
    itens=['L10'],
    lacuna=L('o efeito Warburg aparece na 75 e na 83 como metabolismo; nenhum card explica a base do exame de imagem da lâmina')),
 # ──────────────── B2 · proto-oncogene → oncogene: descoberta, Ras e modos de ativação (lâminas 22 a 31) ────────────────
 au('rous-filtrado', 'Rous showed that a <u>cell-free filtrate</u> of a chicken <b>sarcoma</b> gives the same tumour in another bird, so the cause was a {{c1::virus}}',
    'A-aula', B2, 'o que o experimento de Rous provou', 23, 'lâminas 23 e 24: o primeiro vírus tumoral',
    extra='The filter holds back cells, so the agent is <b>smaller than a cell</b><br>It was the first tumour virus found',
    itens=['L23', 'L24'],
    lacuna=L('a aula 78 tem cards de vírus oncogênicos; nenhum traz o experimento do filtrado que abre esta aula')),
 au('src-origem-celular', 'The <b>avian sarcoma virus</b> transforming gene has a <u>copy in normal bird DNA</u>: the virus <u>captured</u> a gene that the host already had: a {{c1::cellular gene}}',
    'V-pilar', B2, 'de onde vem o oncogene viral', 25, 'lâmina 25: o achado de 1976 que deu o Nobel de 1989',
    extra='v-Src came from the host <b>c-Src</b> and mutated on the way<br>Cancer became a disease of our own genes',
    itens=['L25', 'L26'],
    lacuna=L('a aula 78 ensina transdução de oncogene pelo retrovírus; falta o achado de que o gene é de origem celular')),
 au('weinberg-ras', 'Weinberg put fragments of human <b>bladder-tumour DNA</b> into <u>mouse</u> fibroblasts; the one fragment that transformed them carried a mutant {{c1::Ras}}',
    'V-prova', B2, 'o que o experimento de Weinberg identificou', 27, 'lâmina 27 e apostila BM p. 57',
    extra='Each cell takes up about <b>one gene</b>, so the transformed colony marks the culprit<br>It proved the proto-oncogene hypothesis in human cells',
    itens=['L27', 'F14p57a'],
    lacuna=L('o acervo traz Ras como oncogene, nunca o ensaio de transformação que o identificou')),
 au('mef-senescencia', 'Mutant <b>Ras</b> transforms immortalised fibroblasts, but in a <u>fully normal</u> cell it alone triggers {{c1::senescence}} instead',
    'R-detalhe', B2, 'por que o ensaio precisa de célula já alterada', 27, 'mega-resumo p. 555: a ressalva do experimento',
    extra='Excess oncogenic signal is read as <b>stress</b> and raises p53<br>It is the clearest proof that one mutation is not enough',
    itens=['F24p555'],
    lacuna=L('nenhum card do acervo traz a senescência induzida por oncogene nem a ressalva do ensaio')),
 sh(1794844458224, 'azul', B2, 'o que um proto-oncogene faz na célula normal', 31,
    'cópia NEBLI viva da aula 78 (AnKing do tema): define proto-oncogene, item da lâmina 31', itens=['L31']),
 sh(1794420132528, 'verde', B2, 'ganho de função converte proto-oncogene em oncogene', 28,
    'cópia NEBLI viva da aula 75, que é exatamente a regra da lâmina 28', itens=['L28', 'EX3']),
 au('dominante-um-alelo', 'A mutated <b>oncogene</b> signals on its own, so the remaining normal copy cannot switch it off: one altered allele is enough, a {{c1::dominant}} effect',
    'V-prova', B2, 'por que basta um alelo no oncogene', 28, 'lâmina 28 e prova P4 2017 1.8, que cobra a herança dominante',
    extra='Gain of function adds an activity instead of removing one.<br>A suppressor is the opposite: the remaining copy still brakes.',
    itens=['L28', 'P55q18', 'EX3'],
    lacuna=L('o AnKing pergunta se os dois alelos precisam mutar, mas nenhum card diz por que um basta no ganho de função')),
 ak('ak-um-alelo', 1517957799716, 'A-aula', B2, 'um alelo basta no proto-oncogene', 28,
    'AnKing HY do tema que cobra o one-hit da lâmina 28', itens=['L28', 'EX3']),
 au('ras-gtp-gdp', '<b>Ras</b> is active only while it holds GTP: the {{c1::GEF}} loads it, and the GTPase-activating protein <u>speeds up GTP hydrolysis</u>, switching it off',
    'V-pilar', B2, 'como o Ras se liga e se desliga', 16, 'lâminas I p. 16: o ciclo GTP/GDP',
    extra='GEF is the <b>guanine nucleotide exchange factor</b><br>Ras hydrolyses its own GTP slowly, so the signal is a pulse' + IMG('pt76-ras-ciclo-gtp.png'),
    itens=['F3p16', 'CR4', 'CR3'],
    lacuna=L('o AnKing tem cards soltos de GAP e de GTPase; nenhum põe GEF, GAP e hidrólise na mesma frente como a figura da aula')),
 au('ras-g12v', 'The <b>G12V</b> mutation stops Ras from hydrolysing its GTP, so it cannot return to the inactive {{c1::GDP}}-bound state, even with no growth factor bound',
    'V-prova', B2, 'por que o Ras mutado fica sempre ativo', 16, 'lâminas I p. 16 e prova P3 2015 Q15',
    extra='Losing the <b>off-switch</b> is enough: no extra signal is needed<br>Downstream kinases stay active in the tumour',
    itens=['F3p16', 'P47q15'],
    lacuna=L('o AnKing descreve mutação no sítio da GAP; falta a frente que liga a perda da hidrólise ao sinal permanente da prova')),
 ak('ak-ras-gap', 1496160431451, 'A-aula', B2, 'mutação que prolonga o estado ativo do Ras', 16,
    'AnKing do tema que detalha a mutação no sítio de ligação da GAP', itens=['F3p16']),  # lacuna encurtada abaixo (B4)
 au('ras-cascata', 'The adaptor Grb2 brings the Ras activator {{c1::SOS}} to the activated receptor, which loads <b>Ras</b> with GTP and starts the <u>MAPK</u> kinase cascade',
    'A-aula', B2, 'o que o Ras faz na via', 14, 'lâminas I p. 14-15: o esquema da via MAPK',
    extra='The receptor never talks to the nucleus <b>directly</b><br>The cascade ends by switching on transcription of cell-cycle genes',
    itens=['F3p14'],
    lacuna=L('há cards de transdutor de sinal no AnKing; nenhum mostra a cadeia receptor → Ras → MAPK → transcrição da figura da aula')),
 au('tres-modos-ativacao', 'Three accidents make an <b>oncogene</b>: a point mutation gives a hyperactive protein in normal amounts, while {{c1::amplification}} and chromosomal {{c1::rearrangement}} give <u>too much protein</u> or a <u>fusion</u> one',
    'V-prova', B2, 'os três modos de ativar um proto-oncogene', 29, 'lâmina 29 e exercício Q4',
    extra='Mutation changes quality; amplification changes quantity.<br>Rearrangement can do either, by fusion or by a new promoter.' + IMG('pt76-ativacao-protooncogene.jpeg'),
    itens=['L29', 'EX4'],
    lacuna=L('o AnKing cobra cada modo isolado; o exercício da aula pede os três juntos, e nenhum card do acervo os reúne')),
 sh(1794844468849, 'azul', B2, 'translocação que superexpressa c-myc', 29,
    'cópia NEBLI viva da aula 78 (mesmo AnKing do tema): exemplo de rearranjo da lâmina 29', itens=['L29']),
 ak('ak-t11-14-ciclina', 1481335477349, 'A-aula', B2, 'translocação que superexpressa ciclina D1', 29,
    'AnKing HY do tema: segundo exemplo de rearranjo, com a consequência no G1/S', itens=['L29']),
 au('classes-oncogenes-a', ORG('<b>Oncogene products</b> by class:<br><br>'
    '<b>PDGFB</b>: {{c1::growth factor}}<br>'
    '<b>HER2</b>: {{c1::receptor}}<br>'
    '<b>Ras</b>: {{c1::G protein}}'),
    'V-pilar', B2, 'as classes de proteínas codificadas por oncogenes (I)', 30,
    'lâmina 30: as classes da lista, cobradas pelo gene que a aula nomeia',
    extra='PDGFB is platelet-derived growth factor B and HER2 is human epidermal growth factor receptor 2<br>All sit on one road: <b>receive the signal</b> and execute proliferation',
    itens=['L30'],
    lacuna=L('o AnKing tem um card por gene; nenhum organizador liga a classe funcional ao exemplo como a lâmina 30 pede')),
 au('classes-oncogenes-b', ORG('<b>Oncogene products</b> by class:<br><br>'
    '<b>MYC</b>: {{c1::transcription factor}}<br>'
    '<b>BCL-2</b>: {{c1::anti-apoptotic}} protein<br>'
    '<b>ABL</b>: {{c1::kinase}}'),
    'V-pilar', B2, 'as classes de proteínas codificadas por oncogenes (II)', 30,
    'lâmina 30: as classes de núcleo, apoptose e quinase, com o gene de cada uma',
    extra='The slide also lists DNA-repair and cell-cycle proteins, without naming a gene<br>Gain of function <b>anywhere on the road</b> has the same effect',
    itens=['L30'],
    lacuna=L('mesma lacuna do organizador anterior: o acervo tem os genes soltos, sem o eixo das classes')),
 ak('ak-myc-nuclear', 1496161382381, 'A-aula', B2, 'c-myc como regulador nuclear', 30,
    'AnKing HY do tema que nomeia a classe reguladora nuclear da lâmina 30', itens=['L30', 'CR3']),
 sh(1791631347892, 'rosa', B2, 'c-Myc na reprogramação é preocupante por ser oncogene', 30,
    'cópia NEBLI viva da UC02 02 (diferenciação): a resposta 11 das cruzadas sobre MYC', itens=['CR3']),
 ak('ak-abl-quinase', 1496161158673, 'A-aula', B2, 'ABL como tirosina quinase citosólica', 30,
    'AnKing HY do tema: transdutor de sinal, classe da lâmina 30 e base do bloco de terapia', itens=['L30', 'L37'], duplicacao_ok='ganho: a mesma classe vista no transdutor citosólico (ABL) e no regulador nuclear (MYC), que é o eixo da lâmina 30'),
 ak('ak-her2-receptor', 1496160811848, 'A-aula', B2, 'HER2 como receptor de fator de crescimento', 30,
    'AnKing HY do tema que nomeia a classe receptor, usada no caso do trastuzumabe', itens=['L30', 'L40']),
 ak('ak-bcl2-apoptose', 1496162483849, 'A-aula', B2, 'BCL-2 estabiliza a membrana mitocondrial', 30,
    'AnKing HY do tema: classe de proteína antiapoptótica da lâmina 30', itens=['L30']),
 ak('ak-braf-ganho', 1508612489372, 'A-aula', B2, 'mutação de ganho de função no BRAF', 42,
    'AnKing HY do tema, que serve ao caso do melanoma da lâmina 42', itens=['L42', 'P56q311']),
 au('receptor-sem-ligante', 'A normal receptor signals only while its <u>ligand</u> is bound, but the oncogenic receptor keeps signalling with <u>no ligand</u> at all: it became {{c1::ligand-independent}}',
    'V-pilar', B2, 'o que muda do proto-oncogene para o oncogene', 30, 'apostila de Patologia p. 65, com o exemplo do receptor',
    extra='The protein is not new, the <b>dependence</b> is gone<br>EGFR with a truncated external domain is the classic case',
    itens=['F28p65', 'P55q18'],
    lacuna=L('o acervo tem EGFR mutado como fato; falta a frente que contrasta depender e não depender do ligante')),
 au('inativar-supressor', ORG('<b>Inactivating a suppressor</b> allele:<br><br>'
    '<u>Point</u> change: {{c1::mutation}}<br>'
    '<u>Lost</u> segment: {{c1::deletion}}<br>'
    '<u>No sequence change</u>: {{c1::epigenetic}} silencing'),
    'V-prova', B3, 'os três modos de inativar um supressor', 33,
    'exercício Q4 pede os três mecanismos; Alberts p. 1143-1144 detalha as vias do segundo hit',
    extra='Both alleles must go: the second hit is often <b>chromosome loss</b> or mitotic recombination, which leaves only the mutant DNA',
    itens=['EX4', 'AB1138'],
    lacuna=L('o acervo tem mutação e metilação separadas; nenhum card reúne os três modos como o exercício pede')),
 au('classificar-gene', ORG('<b>Reading a tumour profile</b>:<br><br>'
    '<u>Hyperactive</u>, tumour grows: {{c1::oncogene}}<br>'
    '<u>Inactive</u>, tumour grows: {{c1::suppressor}}'),
    'V-prova', B3, 'como classificar o gene pelo dado da prova', 34,
    'provas P4 2017 1.7, 2024 1.3 e 1.6 e P3 2016 2.4 cobram exatamente essa leitura',
    extra='Expression alone is not enough: a protein can be <b>overexpressed yet nonfunctional</b>, which is loss of function<br>Inhibiting it helps: oncogene',
    itens=['P55q17', 'P58q13', 'P58q16', 'P48q24'],
    lacuna=L('o AnKing define ganho e perda de função; nenhum card ensina a inferir a classe a partir do dado de expressão da prova')),
 au('reparo-carcinogenico', 'Losing a <b>DNA-repair</b> gene is carcinogenic because mutations in oncogenes and <u>suppressors</u> are {{c1::not corrected}} and pass to the daughter cells',
    'A-aula', B3, 'por que falha de reparo é carcinogênica', 32,
    'prova P3 2015 2.2 cobra o princípio com hMLH1, hPMS1 e hPMS2',
    extra='Repair genes neither push nor brake the cycle: they keep the <b>mutation rate</b> low<br>Losing them speeds up every other step',
    itens=['P47q22'],
    lacuna=L('o AnKing traz BRCA e recombinação homóloga; nenhum card diz por que perder reparo acelera a carcinogênese')),
 au('tres-controles', ORG('<b>Three controls broken</b> in nearly every cancer:<br><br>'
    '<u>Growth</u>: {{c1::PI3K}} pathway<br>'
    '<u>Cell division</u>: {{c1::Rb}} pathway<br>'
    '<u>Stress and DNA damage</u>: {{c1::p53}} pathway'),
    'A-aula', B3, 'os três controles centrais do câncer', 34,
    'Alberts p. 1148-1149: em quase todo glioblastoma e ovário há mutação nas três vias',
    extra='In one tumour usually <b>one gene per pathway</b> is hit: what matters is losing the control, not which gene',
    itens=['AB1138', 'F3p25'],
    lacuna=L('o acervo tem cada via isolada; nenhum card mostra que as três são quebradas em quase todo câncer')),
 # ──────────────── B3 · genes supressores de tumor: two-hits, Rb/E2F, p53 e epigenética (lâminas 32 a 35) ────────────────
 sh(1794420132781, 'verde', B3, 'perda de função no supressor aumenta o risco de câncer', 33,
    'cópia NEBLI viva da aula 75: a regra da lâmina 33', itens=['L33', 'EX3']),
 au('supressor-funcao', 'A <b>tumour suppressor</b> encodes a <u>stop</u> signal: it brakes the cycle or triggers {{c1::apoptosis}}',
    'V-pilar', B3, 'o que um supressor faz na célula normal', 32, 'lâmina 32: a definição funcional',
    extra='Cells receive <b>go</b> and <b>stop</b> signals<br>Forcing the go (oncogene) or losing the stop (suppressor) both end in growth',
    itens=['L32', 'EX3', 'L21', 'L22', 'L34', 'F3p23', 'AB1138'],
    lacuna=L('o AnKing diz que o supressor regula o crescimento; falta a frente que separa frear o ciclo de induzir morte')),
 au('two-hits', 'A <b>suppressor</b> needs <u>both copies</u> lost: one intact allele still makes enough protein to brake the cycle, so the mutation is {{c1::recessive}}',
    'V-prova', B3, 'por que o supressor é recessivo', 33, 'lâmina 33 e exercício Q3: two-hits contra one-hit',
    extra='That is the Knudson two-hit model.<br>Loss of function removes an activity, so what remains still works.' + IMG('pt76-two-hits.jpeg'),
    itens=['L33', 'EX3', 'F14p57b'],
    lacuna=L('o AnKing enuncia a hipótese dos dois hits; nenhum card diz por que uma cópia restante ainda basta')),
 ak('ak-knudson', 1496162010080, 'A-aula', B3, 'hipótese dos dois hits de Knudson', 33,
    'AnKing HY do tema que nomeia o modelo da lâmina 33', itens=['L33', 'EX5']),
 ak('ak-dois-alelos', 1517957865677, 'A-aula', B3, 'os dois alelos do supressor precisam ser perdidos', 33,
    'AnKing HY do tema, par do card do one-hit no oncogene', itens=['L33', 'EX3']),
 au('familiar-primeiro-hit', 'In <b>familial retinoblastoma</b> the first hit is already in every cell, so <u>one somatic event</u> is enough, and the pedigree shows the trait in every {{c1::generation}}',
    'V-prova', B3, 'por que o retinoblastoma familiar parece dominante', 33, 'exercício Q6 e apostila BM p. 57',
    extra='The gene is still <b>recessive</b> inside the cell, so the pedigree looks dominant<br>Hence bilateral and early tumours in the inherited form',
    itens=['EX6A', 'CR2', 'F14p57b', 'F24p557'],
    lacuna=L('o AnKing traz retinoblastoma uni e bilateral; falta a frente que explica por que o heredograma parece dominante')),
 ak('ak-rb-germinativa', 1496162437825, 'A-aula', B3, 'mutação germinativa do Rb dá retinoblastoma bilateral', 30,
    'AnKing HY do tema: a consequência clínica do primeiro hit herdado', itens=['EX6A', 'F3p30']),
 au('retinoblastoma-idade', 'Retinoblastoma appears up to about <b>age 6</b> because the tumour can only start while the {{c1::retinoblasts}} are <u>still dividing</u>',
    'R-detalhe', B3, 'por que o retinoblastoma tem idade limitada', 30, 'lâminas I p. 30: incidência e faixa etária',
    extra='After the retina stops proliferating there is <b>no target cell</b> left<br>About 1 in 20,000 children is affected',
    itens=['F3p30'],
    lacuna=L('o acervo traz a apresentação clínica do retinoblastoma; nenhum card explica a janela de idade')),
 sh(1794544519092, 'verde', B3, 'Rb hipofosforilada segura o E2F', 29,
    'cópia NEBLI viva da UC01 40 (divisão celular): o mecanismo do freio da lâmina 29', itens=['F3p29', 'EX5', 'F3p24']),
 sh(1794420135127, 'azul', B3, 'Rb hiperfosforilada solta o E2F e começa a fase S', 29,
    'cópia NEBLI viva da UC01 40: o outro lado do interruptor', itens=['F3p29']),
 sh(1794544523666, 'verde', B3, 'Rb mutada deixa o E2F permanentemente livre', 29,
    'cópia NEBLI viva da UC01 40: a consequência cobrada no exercício Q5', itens=['F3p29', 'EX5']),
 au('rb-dispensa-cdk', 'With <b>Rb</b> lost, the cell enters S phase without needing cyclin D/CDK4-6 at all: the {{c1::mitogen}} requirement disappears',
    'A-aula', B3, 'por que perder Rb dispensa o sinal externo', 29, 'lâminas I p. 29: entrada em S independente de CDK',
    extra='Phosphorylating Rb is the <b>main job</b> of cyclin D with CDK4 and CDK6<br>Oncogenic HPV E7 reaches the same end by degrading Rb',
    itens=['F3p29', 'EX5'],
    lacuna=L('a UC01 tem a fosforilação do Rb; falta a frente que diz que sem Rb o ponto de restrição deixa de existir')),
 sh(1794420134830, 'azul', B3, 'ciclinas e CDK fosforilam o Rb', 28,
    'cópia NEBLI viva da UC01 40: quem move o ponto de restrição da lâmina 28', itens=['F3p28']),
 sh(1794420135631, 'verde', B3, 'p53 e Rb governam o ponto de controle G1', 28,
    'cópia NEBLI viva da UC01 40: os dois supressores centrais da aula', itens=['F3p28', 'F3p31']),
 sh(1794544517667, 'azul', B3, 'p16 (CDKN2A) inibe CDK4/6 e libera o p53', 28,
    'cópia NEBLI viva da UC01 40: o inibidor cobrado nas provas P4 2018 e 2025', itens=['F3p28', 'P56q32', 'P59q23']),
 au('p16-perda-sobrevida', 'Tumours that lose <b>p16</b> progress faster: <u>CDK4 and CDK6</u> escape inhibition and keep phosphorylating {{c1::Rb}}, so the G1 brake is released',
    'A-aula', B3, 'por que a perda de p16 piora a sobrevida', 28, 'prova P4 2018 3.2: p16 ausente e menor sobrevida',
    extra='Less p16 means more tumour, so it behaves as a <b>suppressor</b><br>More p16, longer survival',
    itens=['P56q32', 'P48q24', 'P58q13', 'P55q17', 'P58q16'],
    lacuna=L('o AnKing diz o que CDKN2A inibe; falta a leitura que a prova pede, da expressão para a função do gene')),
 sh(1794544522568, 'verde', B3, 'p53 para o ciclo e chama o reparo diante de dano', 31,
    'cópia NEBLI viva da UC01 40: a primeira resposta do p53, cobrada na P3 2015 Q16', itens=['F3p31', 'P47q16']),
 sh(1792117387647, 'azul', B3, 'sem reparo possível, o p53 induz apoptose', 31,
    'cópia NEBLI viva da UC03 09 (lesão celular): a segunda resposta do p53', itens=['F3p31', 'P48q23']),
 sh(1792117386797, 'azul', B3, 'p53 induz apoptose ativando BAX e BAK', 31,
    'cópia NEBLI viva da UC01 41 (morte celular): o mecanismo cobrado nas cruzadas e na P3 2016', itens=['CR1', 'P48q23']),
 au('p53-duas-saidas', 'The <b>p53</b> response reads the damage: <u>repairable</u> damage buys time through {{c1::p21}}, <u>unrepairable</u> damage ends in {{c1::apoptosis}}',
    'V-pilar', B3, 'como o p53 decide entre parar e matar', 31, 'lâminas I p. 31, cruzadas e prova P3 2016 2.3',
    extra='p21 blocks the CDK complexes, so the cycle halts in G1.<br>Either way the damaged genome is not passed on.',
    itens=['F3p31', 'CR1', 'P48q23'],
    lacuna=L('há cards para cada saída do p53; nenhum põe as duas na mesma frente com o critério que decide entre elas')),
 au('p53-mais-mutado', '<b>p53</b> is the most mutated gene in cancer: tumour cells live under DNA damage, {{c1::hypoxia}} and oncogenic overdrive, which an intact p53 would answer with arrest or death',
    'V-prova', B3, 'por que o p53 é o gene mais mutado', 31, 'lâminas I p. 31 e mega-resumo p. 558 (mais de 50% dos tumores)',
    extra='Losing p53 lets the cell <b>survive</b> that stress<br>It is lost in more than half of human tumours',
    itens=['F3p31', 'F24p558', 'CR1'],
    lacuna=L('o AnKing dá o número de tumores com p53 perdida; nenhum card explica por que essa perda é quase obrigatória')),
 sh(1794544523419, "azul", B3, 'perda de p53 em mais de 50% dos cânceres', 31,
    'cópia NEBLI viva da UC01 40 (mesmo AnKing do tema)', itens=['F3p31', 'F24p558']),
 ak('ak-li-fraumeni', 1517602052000, 'A-aula', B3, 'p53 germinativa e síndrome de Li-Fraumeni', 31,
    'AnKing HY do tema: a herança do primeiro hit no p53, resposta 14 das cruzadas (nenhum outro card trata p53 germinativo)', itens=['CR1'], clinica_ok='a aula cobra p53 germinativo pelas cruzadas; é a única condição hereditária de p53 no deck'),
 au('elefantes-peto', 'Bigger animals have more cells yet no more cancer: <b>elephants</b>, with <u>20 copies</u> of {{c1::p53}}, die of it far less than humans (3.1% against 22%)',
    'R-detalhe', B3, 'o paradoxo de Peto', 32, 'lâminas I p. 32: 3,1% contra 22% de mortalidade',
    extra='This is <b>Peto\'s paradox</b><br>More p53 means a stronger DNA damage response',
    itens=['F3p32'],
    lacuna=L('nenhum card do acervo traz o paradoxo de Peto nem as cópias extras de p53')),
 au('epigenetica-silencia', 'A suppressor can be silenced <u>without any mutation</u>, by {{c1::methylation}} of its promoter or packaging into {{c1::heterochromatin}}, inherited by the daughter cells',
    'A-aula', B3, 'como o supressor é inativado sem mutação', 35, 'lâmina 35 e Alberts p. 1144',
    extra='Cancer is genetic <b>and</b> epigenetic: this silencing is the second hit in many tumours<br>No sequence change, so sequencing shows nothing' + IMG('pt76-epigenetica.jpeg'),
    itens=['L35', 'L13'],
    lacuna=L('a UC02 05 tem metilação de promotor; falta a frente que a coloca como caminho de inativação do supressor')),
 sh(1795138022968, 'azul', B3, 'APC degrada a beta-catenina na via Wnt', 32,
    'cópia NEBLI viva da UC02 05 (mesmo AnKing do tema): supressor cobrado nas provas e nas cruzadas', itens=['CR1', 'P59q23']),
 ak('ak-brca-recombinacao', 1517965672372, 'A-aula', B3, 'BRCA1 e BRCA2 no reparo por recombinação homóloga', 32,
    'AnKing HY do tema: supressores de manutenção do genoma, cobrados na P3 Sub 2015', itens=['P54q23', 'P47q22']),
 au('smad4-tgfb', '<b>SMAD4</b> relays the signal of the anti-growth cytokine {{c1::TGF-β}} to the nucleus, so a cell without it ignores that brake',
    'V-prova', B3, 'por que SMAD4 é supressor', 32, 'prova P4 2025 2.3, que lista SMAD4 entre os supressores',
    extra='TGF-β is <b>transforming growth factor beta</b>, which holds epithelial proliferation back<br>Without SMAD4 the brake never reaches the nucleus',
    itens=['P59q23'],
    lacuna=L('o AnKing associa SMAD4 a síndromes; falta a frente que explica por que a perda dele libera a proliferação')),
 au('pten-pi3k', '<b>PI3K</b> turns PIP<sub>2</sub> into PIP<sub>3</sub> and the suppressor {{c1::PTEN}} <u>turns it back</u>, so losing it keeps the Akt/mTOR growth pathway on',
    'A-aula', B3, 'por que PTEN é supressor', 26, 'lâminas I p. 25-26 e Alberts p. 1150',
    extra='PIP<sub>3</sub> activates <b>Akt</b> and <b>mTOR</b><br>Without the eraser the cell grows with no external signal',
    itens=['F3p25'],
    lacuna=L('o AnKing diz que PTEN perdido aumenta o mTOR; falta a frente com o mecanismo de apagar o sinal')),
 ak('ak-pten-mtor', 1518024093214, 'A-aula', B3, 'perda de PTEN aumenta a atividade do mTOR', 26,
    'AnKing HY do tema que completa o item da via PI3K da lâmina I p. 25-26', itens=['F3p25']),
 au('mst2-splicing', 'The <b>MST2</b> isoform lacking {{c1::exon 7}} cannot bind Mob, so the cells overgrow: a tumour suppressor inactivated by <u>alternative splicing</u>',
    'R-detalhe', B3, 'splicing alternativo como inativação de supressor', 47, 'lâminas I p. 45-47: dados do laboratório do professor',
    extra='The gene is <b>intact</b> and still transcribed<br>Hippo kinases normally stop proliferation and allow death',
    itens=['F3p45'],
    lacuna=L('nenhum card do acervo trata a via Hippo nem o splicing como rota de perda de função')),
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
 au('dependencia-oncogene', 'A tumour becomes {{c1::addicted}} to the oncogene it started with, so blocking that <u>one protein</u> kills it instead of merely slowing it down',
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
 au('janela-terapeutica', 'Tumour cells: #1 = A, #2 = B. Normal cells: #3 = B, #4 = A. The better candidate is compound {{c1::A}}',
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
ESCOPO = {"objetivo": "entender no nível molecular como a célula normal vira maligna", "centrais": [["núcleo da aula: oncogene, supressor e os mecanismos do ciclo", "benigno-maligno-consequencia", "braf-melanoma", "classes-oncogenes", "doenca-genetica-epigenetica", "dominante-um-alelo", "epigenetica-silencia", "familiar-primeiro-hit", "ganho-perda-moeda", "genes-proliferacao-morte", "her2-amplificado", "imatinibe-bolso-atp", "p53-duas-saidas", "p53-mais-mutado", "philadelphia-fusao", "ras-g12v", "ras-gtp-gdp", "rb-dispensa-cdk", "receptor-sem-ligante", "resistencia-imatinibe", "smad4-tgfb", "sociedade-celulas", "src-origem-celular", "supressor-funcao", "terapia-pelo-perfil", "tradicional-x-dirigida", "tres-modos-ativacao", "two-hits", "uma-mutacao-nao-basta", "weinberg-ras"]], "exemplos": ["L36", "L37", "L38", "L39", "L40", "L41", "L42"], "outras_aulas": ["metástase (82)", "carcinogênese sequencial (79)", "telômeros e reparo (85)", "imunologia dos tumores (81)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
