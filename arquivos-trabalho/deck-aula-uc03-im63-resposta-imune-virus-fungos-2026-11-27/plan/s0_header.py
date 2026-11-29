# -*- coding: utf-8 -*-
HEADER = '''# Especificacao — UC03 P3 Imunologia 63 Resposta imune a virus e fungos (81 laminas; refacao de 27/11).
# Ordem: laminas (ordem_logica do PLANEJAMENTO). Para cada item: copia NEBLI viva (sh) -> AnKing (ak) -> externos -> autoral (au).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak as _ak, au as _au, sh as _sh, ORG, finalizar

PIPELINE_VERSAO = 21
REESCRITA_MOTIVOS = {
    'ak-humoral-extra': {'Text': 'sublinhado dentro da lacuna trocado por negrito, pelo padrao de destaque aprovado em 25-26/11 (F-20261126-CLAUDE-01); conteudo intacto'},
    'ak-mcat-adaptativa': {'Text': 'sublinhado dentro da lacuna trocado por negrito, mesmo padrao; conteudo intacto', 'Extra': 'linha de credito da foto retirada do Extra (figura sem fonte embaixo, GUIA-4 §3b); o conteudo do card nao muda'},
    'hi-linfo-circula': {'Text': 'lacuna de quatro palavras (Mucosa-associated lymphoid tissue (MALT)) reduzida a sigla, com o nome por extenso visivel na frente (MODELOS-AUTORAL B4)'},
    'ak-anti-hbc': {'Text': 'italico dentro da lacuna retirado (destaque so no que discrimina, padrao de 26/11)'},
    'hi-mhc-tcell': {'Text': 'negrito de contexto e de dentro da lacuna reduzido ao trecho que discrimina'},
    'ak-rituximabe-hbv': {'Text': 'sublinhado dentro da lacuna retirado'},
    'ak-drift-pontual': {'Text': 'sublinhado dentro da lacuna retirado', 'Extra': 'linha de credito da foto retirada do Extra (figura sem fonte embaixo); o conteudo do card nao muda'},
    'ak-shift-reassort': {'Text': 'sublinhado e italico dentro das lacunas retirados', 'Extra': 'linha de credito da foto retirada do Extra (figura sem fonte embaixo); o conteudo do card nao muda'},
    'ak-cocci-sitios': {'Text': 'italico dentro da lacuna retirado'},
    'ak-corticoide-candida': {'Text': 'sublinhado dentro das lacunas retirado'},
    'ak-capsula-fagocitose': {'Text': 'italico dentro da lacuna retirado, negrito mantido na resposta'},
    'ak-lepromina': {'Text': 'sublinhado dentro da lacuna retirado'},
    'ak-lepra-macrofago': {'Text': 'sublinhado dentro da lacuna retirado'},
    'ak-candida-skintest': {'Text': 'italico dentro da lacuna retirado'},
    'ak-cord-factor-tnf': {'Extra': 'linha de credito da foto retirada do Extra (figura sem fonte embaixo); o conteudo do card nao muda', 'Text': 'italico e sublinhado dentro das lacunas retirados'},
    'ak-mhc1-cd8-mcat': {'Text': 'lacuna de quatro palavras reduzida a CD8 e italico tirado de dentro dela (MODELOS-AUTORAL B4 e destaque de 26/11)'},
    'ak-ctl-mata-mcat': {'Text': 'lacuna de quatro palavras reduzida ao qualificador que discrimina (virally infected)'},
    'hi-mhc-alterada': {'Text': 'excesso de destaque reduzido (negrito do contexto e italico dentro da lacuna retirados)'},
    'ak-cmv-latente-mononuclear': {'Text': 'a lacuna passou do virus para o sitio: com o nome do virus na frente, o card para de repetir a resposta de ak-cmv-classe1 (gate 9) e cobra o que o quadro de latencia ensina'},
    'osler-lepra-granuloma': {'Text': 'sublinhado dentro da lacuna trocado por negrito (padrao de 26/11: resposta em negrito dentro da lacuna)'},
    'ak-variacao-dois': {'Extra': 'linha de credito da foto retirada do Extra (figura sem fonte embaixo); o conteudo do card nao muda'},
    'ak-granuloma-mhc2': {'Extra': 'linha de credito da foto retirada do Extra (figura sem fonte embaixo); o conteudo do card nao muda'},
    'ak-cord-factor-tnf-foto': {'Extra': 'linha de credito da foto retirada do Extra (figura sem fonte embaixo); o conteudo do card nao muda'},
    'ak-na-saida': {'Extra': 'acrescentada ao Extra a relacao que a aula cobra (hemaglutinina entra, neuraminidase solta o virion), sem apagar nada do original'},
    'ak-ha-nomes': {'Extra': 'acrescentada ao Extra a razao de HA e NA serem as proteinas que mais variam (lamina 34), sem apagar nada do original'},
    'ak-vzv-drg': {'Text': 'lacuna de quatro palavras reduzida ao que discrimina (dorsal root), com ganglia visivel na frente'},
    'ak-ifn-jak': {'Text': 'lacuna de quatro itens reduzida ao IFN, que e o da aula; IL-2 e IL-6 ficam visiveis na frente (MODELOS-AUTORAL B4)'},
    'ak-ifn-mcat': {'Text': 'lacuna de quatro palavras (viral replication and dispersion) reduzida a replication, com o resto visivel na frente (MODELOS-AUTORAL B4)'},
    'ak-granuloma-caseoso': {'Text': 'destaque reduzido ao que discrimina e lacuna com a resposta em negrito (padrao de 26/11)', 'Extra': 'duas fotos de histologia lado a lado com 200 px de altura reprovavam o tamanho minimo a 390 px (gate 8); retiradas, o Extra fica com a cadeia CD4 - IFN-gama - epitelioide - celula gigante'},
    'sh-1792240188893': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1792240069346': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1792240069594': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791625429833': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1792240071869': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1792240072720': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791743339611': {'Text': 'cloze ajustado quando a nota foi feita (lacuna no que se decora); esta corrida nao tocou no campo'},
    'sh-1792240191993': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1793903756403': {'Extra': 'credito de imagem retirado do campo quando a nota foi feita (figura sem fonte embaixo); esta corrida nao tocou no campo'},
    'sh-1791743339860': {'Extra': 'tamanho da figura ajustado quando a nota foi feita (largura responsiva); esta corrida nao tocou no campo'},
    'sh-1792240189143': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791667094738': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791667093238': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1793053714022': {'Extra': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo'},
    'sh-1793053714276': {'Extra': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo'},
    'sh-1792242117919': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1792242116526': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791625433908': {'Text': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo', 'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791625422408': {'Text': 'cloze ajustado quando a nota foi feita (lacuna no que se decora); esta corrida nao tocou no campo', 'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1792242116770': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791625429957': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791625426657': {'Extra': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo'},
    'sh-1791625428533': {'Text': 'cloze ajustado quando a nota foi feita (lacuna no que se decora); esta corrida nao tocou no campo'},
    'sh-1791629588622': {'Extra': 'tamanho da figura ajustado quando a nota foi feita (largura responsiva); esta corrida nao tocou no campo'},
    'sh-1793053714521': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791593462592': {'Extra': 'credito de imagem retirado do campo quando a nota foi feita (figura sem fonte embaixo); esta corrida nao tocou no campo'},
    'sh-1791625430882': {'Text': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo', 'Extra': 'credito de imagem retirado do campo quando a nota foi feita (figura sem fonte embaixo); esta corrida nao tocou no campo'},
    'sh-1792242116095': {'Extra': 'tamanho da figura ajustado quando a nota foi feita (largura responsiva); esta corrida nao tocou no campo'},
    'sh-1793054287147': {'Extra': 'credito de imagem retirado do campo quando a nota foi feita (figura sem fonte embaixo); esta corrida nao tocou no campo'},
    'sh-1791625427059': {'Extra': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo'},
    'sh-1791625430332': {'Text': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo', 'Extra': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo'},
    'sh-1793301694840': {'Text': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo', 'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1792242117388': {'Extra': 'tamanho da figura ajustado quando a nota foi feita (largura responsiva); esta corrida nao tocou no campo'},
    'sh-1791625427358': {'Text': 'cloze ajustado quando a nota foi feita (lacuna no que se decora); esta corrida nao tocou no campo', 'Extra': 'tamanho da figura ajustado quando a nota foi feita (largura responsiva); esta corrida nao tocou no campo'},
    'sh-1791625426833': {'Extra': 'tamanho da figura ajustado quando a nota foi feita (largura responsiva); esta corrida nao tocou no campo'},
    'sh-1792753609342': {'Extra': 'tamanho da figura ajustado quando a nota foi feita (largura responsiva); esta corrida nao tocou no campo'},
    'sh-1792753624343': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1794844463397': {'Text': 'cloze ajustado quando a nota foi feita (lacuna no que se decora); esta corrida nao tocou no campo'},
    'sh-1792695029189': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1792695028840': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791630910018': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1792176897656': {'Text': 'cloze ajustado quando a nota foi feita (lacuna no que se decora); esta corrida nao tocou no campo', 'Extra': 'tamanho da figura ajustado quando a nota foi feita (largura responsiva); esta corrida nao tocou no campo'},
    'sh-1791557941758': {'Extra': 'tamanho da figura ajustado quando a nota foi feita (largura responsiva); esta corrida nao tocou no campo'},
    'sh-1792176905730': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1792166980090': {'Text': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo', 'Extra': 'tamanho da figura ajustado quando a nota foi feita (largura responsiva); esta corrida nao tocou no campo'},
    'sh-1792240187069': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1792240186820': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791625430208': {'Extra': 'credito de imagem retirado do campo quando a nota foi feita (figura sem fonte embaixo); esta corrida nao tocou no campo'},
    'sh-1791625436658': {'Extra': 'tamanho da figura ajustado quando a nota foi feita (largura responsiva); esta corrida nao tocou no campo'},
    'sh-1791716421256': {'Extra': 'credito de imagem retirado do campo quando a nota foi feita (figura sem fonte embaixo); esta corrida nao tocou no campo'},
    'sh-1791716422184': {'Extra': 'credito de imagem retirado do campo quando a nota foi feita (figura sem fonte embaixo); esta corrida nao tocou no campo'},
    'sh-1791625422039': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1792175043737': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791625435233': {'Text': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo'},
    'sh-1795223748642': {'Text': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo'},
    'sh-1791629594773': {'Text': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo', 'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791629597045': {'Extra': 'credito de imagem retirado do campo quando a nota foi feita (figura sem fonte embaixo); esta corrida nao tocou no campo'},
    'sh-1791625431383': {'Text': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo'},
    'sh-1791629592997': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791667096688': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791667094087': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791667096038': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791629595747': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791629595321': {'Extra': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo'},
    'sh-1792241813821': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791557944405': {'Text': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo', 'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791630904294': {'Text': 'cloze ajustado quando a nota foi feita (lacuna no que se decora); esta corrida nao tocou no campo', 'Extra': 'campo reescrito quando a nota foi feita, na aula de origem; esta corrida nao tocou no campo'},
    'sh-1791630903892': {'Extra': 'linha acrescentada ao campo quando a nota foi feita, sem apagar nada do original; esta corrida nao tocou no campo'},
    'sh-1791630904467': {'Text': 'cloze ajustado quando a nota foi feita (lacuna no que se decora); esta corrida nao tocou no campo', 'Extra': 'tamanho da figura ajustado quando a nota foi feita (largura responsiva); esta corrida nao tocou no campo'},
}

REESCREVER = {
    # forma do card, pelo padrao aprovado em 26/11 (resposta em negrito dentro da lacuna, pista fora dela)
    "ak-cmv-latente-mononuclear": [("{{c1::<b>CMV</b>}} is a herpesvirus that is latent in <u>mononuclear</u> cells",
                                    "CMV is a herpesvirus that stays <u>latent</u> in {{c1::<b>mononuclear</b>}} cells")],
    "osler-lepra-granuloma": [("{{c1::<u>tuberculoide</u>::tuberculoide / lepromatosa}}", "{{c1::<b>tuberculoide</b>::tuberculoide / lepromatosa}}")],
    "ak-humoral-extra": [("{{c1::<u>extra</u>}}<u>cellular</u>", "{{c1::<b>extra</b>}}cellular")],
    "ak-vzv-drg": [("{{c1::Dorsal root ganglia (DRG)}}", "the {{c1::<b>dorsal root</b>}} ganglia")],
    "ak-granuloma-caseoso": [("<b>Caseating granulomas</b> with <u>central necrosis/necrotic macrophages</u> and {{c1::<u>Langhans giant</u>::specific}}<u> cells</u> are characteristic of <b>secondary tuberculosis</b>",
                              "<u>Caseating granulomas</u> with central necrosis and {{c1::<b>Langhans giant</b>::specific}} cells are characteristic of <b>secondary tuberculosis</b>")],
    "ak-mcat-adaptativa": [("{{c2::<u>Adaptive</u>}}<u>&nbsp;immunity</u>", "{{c2::<b>Adaptive</b>}}&nbsp;immunity")],
    "ak-ifn-jak": [("{{c1::IL-2, IL-6, and IFN::3}}", "IL-2, IL-6 and {{c1::<b>IFN</b>}}")],
    "ak-mhc1-cd8-mcat": [("{{c3::<i>cytotoxic&nbsp;CD8<sup>+&nbsp;</sup>T-cells</i>}}", "cytotoxic {{c3::<b>CD8</b>}} T-cells")],
    "ak-ctl-mata-mcat": [("{{c2::kill virally infected cells::does this}}", "kill {{c2::<b>virally infected</b>}} cells"),
                         ("<b>respond to antigens on&nbsp;</b>", "respond to antigens on "),
                         ("<b>&nbsp;</b>and kill", " and kill")],
    "hi-mhc-alterada": [("&nbsp;<b>virally infected</b>&nbsp;", " virally infected "),
                        ("<i><u>altered</u></i>", "<u>altered</u>"),
                        ("{{c1::<b>gene</b> <b>mutation</b>}}", "{{c1::<b>gene mutation</b>}}"),
                        ('cells&nbsp;<b>do not recognize as "self"</b>.', 'cells do not recognize as <b>self</b>.'),
                        ("<strong>immune system's <u>elimina", "<span>immune system's <u>elimina")],
    "ak-ifn-mcat": [("{{c2::<i>viral&nbsp;replication</i>&nbsp;and dispersion}}", "viral {{c2::<b>replication</b>}} and dispersion")],
    "hi-linfo-circula": [("{{c1::<b>Mucosa-associated lymphoid tissue (MALT)</b>}}", "mucosa-associated lymphoid tissue ({{c1::<b>MALT</b>}})"),
                         ("<b>Mature B and T cells</b> circulate to <strong><u>secondary</u> lymphoid organs</strong>",
                          "Mature B and T cells circulate to <u>secondary lymphoid organs</u>")],
    'ak-anti-hbc': [['{{c1::<i>active chronic</i>}}', '{{c1::active chronic}}'], ['{{c1::<i>inactive chronic</i>}}', '{{c1::inactive chronic}}']],
    'hi-mhc-tcell': [['{{c1::<b>T lymphocytes</b>::s (immune cell)}}', '{{c1::T lymphocytes::s (immune cell)}}'], ['&nbsp;are specialized to <u>recognize</u> both presented&nbsp;<b>MHC class I and class II</b>&nbsp;proteins and the ', '&nbsp;are specialized to <u>recognize</u> both presented&nbsp;MHC class I and class II&nbsp;proteins and the '], ['{{c1::<b>T lymphocytes</b>}}', '{{c1::T lymphocytes}}'], ['{{c1::<b>T lymphocytes</b>}}', '{{c1::T lymphocytes}}'], [' indicate markers of&nbsp;<b><u>potentially harmful</u> or foreign ("non-self") cells</b>&nbsp;that need to be <u>eliminated</u>.</li></ul>', ' indicate markers of&nbsp;<u>potentially harmful</u> or foreign ("non-self") cells&nbsp;that need to be <u>eliminated</u>.</li></ul>']],
    'ak-rituximabe-hbv': [['{{c1::<u>immunosuppression</u>}}', '{{c1::immunosuppression}}']],
    'ak-drift-pontual': [['{{c1::<u>drift</u>}}', '{{c1::drift}}']],
    'ak-shift-reassort': [['{{c1::<u>shift</u>}}', '{{c1::shift}}'], ['{{c3::<i>species</i>}}', '{{c3::species}}']],
    'ak-cocci-sitios': [['{{c3::<i>Coccidioidomycosis</i>::Which fungal infection}}', '{{c3::Coccidioidomycosis::Which fungal infection}}']],
    'ak-corticoide-candida': [['{{c1::<u>candidiasis</u>}}', '{{c1::candidiasis}}'], ['{{c2::<u>reactivation of TB</u>}}', '{{c2::reactivation of TB}}']],
    'ak-capsula-fagocitose': [['{{c1::<i><b>meningitidis</b></i>}}', '{{c1::<b>meningitidis</b>}}']],
    'ak-lepromina': [['{{c1::<u>lepromin</u>}}', '{{c1::lepromin}}']],
    'ak-lepra-macrofago': [['{{c2::<u>Tuberculoid</u>}}', '{{c2::Tuberculoid}}']],
    'ak-candida-skintest': [['{{c1::<i>Candida</i> antigens}}', '{{c1::Candida antigens}}']],
    'ak-cord-factor-tnf': [['{{c2::<i>Mycobacterium tuberculosis</i>}}', '{{c2::Mycobacterium tuberculosis}}'], ['{{c1::<u>macrophages</u>}}', '{{c1::macrophages}}'], ['{{c1::<u>TNF-α</u>}}', '{{c1::TNF-α}}']],
}

STRIP_IMG = {"ak-granuloma-caseoso": ["171e57d74985ce1440f8bf44f11dca1e.webp", "0567617eac13268f31a517a145c9cf68.webp"]}
SECOES_MOTIVO = "secoes do tema (imunologia inata e adaptativa, interferons, NK, micologia, virologia) lidas inteiras na varredura"
SECOES_DA_AULA = []
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-im63-20261127a"
SHORT = "im63n"
LESSON = "2026-uc03-imunologia-63-resposta-imune-virus-fungos"
DECK = "NEBLI::UC03::P3::Imunologia::63 Resposta imune a virus e fungos"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v21, 27/11/2026"
IMG = lambda n, w=760: f'<br><br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'
IMGS = ("im63n-curva-temporal.png", "im63n-via-mhc1.jpeg", "im63n-influenza-virion.png",
        "im63n-variabilidade-ha-na.png", "im63n-inflamassoma-nod2.png", "im63n-parede-doce.png",
        "im63n-prr-fungo-lam60.png", "im63n-citocina-subtipo-lam64.png", "im63n-tlr2-treg.png",
        "im63n-rota-antifungica-lam65.png", "im63n-granuloma-pulmao.png", "im63n-subtipos-t-fungo.png")
MEDIA = {n: f"img/{n}" for n in IMGS}
BUSCA = ("Busca ampla por item (27/11, F-20261127-CLAUDE-02): 115 consultas em nebli.semantica buscar (chave = id do item da lista), "
         "30 AnKing e 10 de cada acervo externo por consulta; secoes sugeridas por nebli.semantica sugerir lidas inteiras; "
         "decisao card a card em busca/decisoes.json. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []


def ak(key, src, cod, bloco, alvo, slide, motivo, **kw):
    return _ak(key, src, cod, bloco, alvo, slide, motivo, lesson=LESSON, run_id=RUN_ID, **kw)


def au(key, text, cod, bloco, alvo, slide, motivo, busca="", **kw):
    d = _au(key, text, cod, bloco, alvo, slide, motivo, lesson=LESSON, run_id=RUN_ID, **kw)
    d["busca"] = busca      # registro da busca que provou a lacuna (gate 7, autoral acima de 15%)
    return d


def sh(nid, cor, bloco, alvo, slide, motivo, **kw):
    return _sh(nid, cor, bloco, alvo, slide, motivo, lesson=LESSON, run_id=RUN_ID, **kw)

'''

# 29/11: retirados pelo revisor unico (foco, repeticao, clinica/farmaco). Motivo de cada um em RETIRADOS_MOTIVO;
# as copias de acervo tambem viram decisao 'fora' em busca/decisoes.json, as associadas nao exigem decisao.
RETIRADOS = ['au-barreira-quebrada', 'org-sitio-fungo', 'org-net-enzimas', 'ak-anti-hbc', 'ak-anti-tnf-granuloma', 'ak-capsula-fagocitose', 'ak-corticoide-candida', 'ak-drift-epidemia', 'ak-hhv6-cd4', 'ak-lepromina', 'ak-rituximabe-hbv', 'ak-vacina-pneumo', 'hi-ctl-memoria', 'osler-hiv-tarv']
RETIRADOS_ASSOCIADAS = ['1791625422783', '1791625425933', '1791629592372', '1791630910143', '1791667095538', '1791667095913', '1792240068270', '1792240068598', '1792240068844', '1792240069094', '1792240069844', '1792240071619', '1793053714152', '1793784425565', '1795221308078']
RETIRADOS_MOTIVO = {'ak-vacina-pneumo': 'only-step2', 'ak-rituximabe-hbv': 'clinica: farmaco, vacina ou conduta fora de aula de processo (revisor 29/11)', 'osler-hiv-tarv': 'clinica: farmaco, vacina ou conduta fora de aula de processo (revisor 29/11)', 'ak-lepromina': 'clinica: farmaco, vacina ou conduta fora de aula de processo (revisor 29/11)', 'sh-1791625425933': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1791746129426': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'ak-capsula-fagocitose': 'clinica: farmaco, vacina ou conduta fora de aula de processo (revisor 29/11)', 'ak-anti-tnf-granuloma': 'clinica: farmaco, vacina ou conduta fora de aula de processo (revisor 29/11)', 'ak-corticoide-candida': 'clinica: farmaco, vacina ou conduta fora de aula de processo (revisor 29/11)', 'ak-anti-hbc': 'only-step2', 'ak-hhv6-cd4': 'clinica: farmaco, vacina ou conduta fora de aula de processo (revisor 29/11)', 'ak-drift-epidemia': 'clinica: farmaco, vacina ou conduta fora de aula de processo (revisor 29/11)', 'sh-1791667095913': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1791667095538': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'hi-ctl-memoria': 'repete: hi-ctl-cd8', 'sh-1792240188893': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1792240068598': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1792240068270': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1792240068844': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1792240069844': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1792240069094': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1791625422783': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1792240071619': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1793903756403': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1795221308078': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1791630910143': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1792176904256': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1792176897656': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1793053714152': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1792241813821': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1793784425565': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1791629592372': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1791625427358': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'sh-1791716422184': '(sem decisão exigida: nota NEBLI, fora do índice de acervo)', 'org-sitio-fungo': ('autoral', 'descritivo e lateral: localizacao sem porque (revisor 29/11); os sitios passam para o verso de org-oportunista-primario'), 'org-net-enzimas': ('autoral', 'lista de nomes de enzimas sem funcao (revisor 29/11); as quatro enzimas passam para o verso de au-net-hifa'), 'au-barreira-quebrada': ('autoral', 'repete o passo 1 de org-tolerancia-cerebro, mesma lacuna (segundo parecer, 29/11); o organizador absorve')}
