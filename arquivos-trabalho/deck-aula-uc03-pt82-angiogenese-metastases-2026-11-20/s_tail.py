
for _nid in (1794420129778, 1795138023464, 1795115396796, 1794420118303, 1794420119603, 1794420125127,
             1794420133328, 1794420133581, 1795138022717, 1794420134078, 1795138021644, 1794420133831,
             1794420134329, 1794896552986, 1795108631531, 1795138020634, 1795115396793, 1795138018493,
             1795138018244, 1794420135880, 1795138017993, 1794420134577, 1794420136631, 1795138020069,
             1795115396795, 1794547838231, 1795115396794, 1795138024218, 1794420138528, 1794420138778,
             1795138024465, 1794420128731, 1794420137031, 1794420138029, 1795221305899):
    for _campo in ("Text", "Extra"):
        REESCRITA_MOTIVOS.setdefault(f"sh-{_nid}", {})[_campo] = (
            "diferença herdada da cópia NEBLI já instalada na UC02 Histologia 05 (ou na UC03 75 e UC19 06); "
            "esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags, preservando ID, histórico e marcas, "
            "conforme a regra de Davi de 20/11 de que o que é de metástase mora neste deck e é puxado para cá")

finalizar(CARDS, HERE, BUSCA)

VERSO = {}
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {"pt82-normal-x-tumor.png": "dois painéis, vaso de tecido normal e de tumor, para o card da arquitetura", "pt82-cd34.png": "imuno-histoquímica com os vasos marcados em marrom", "pt82-balanca-inclinada.png": "balança pendendo para o pró, com as listas dos dois lados", "pt82-vegf-ciclo.png": "o VEGF presente ao longo de todo o ciclo tumoral", "pt82-neutralizacao-vegf.png": "o anticorpo neutralizando o VEGF antes do receptor", "pt82-necrose-cavitacao.png": "tomografia antes e depois, com a seta da necrose e cavitação", "pt82-pericitos.png": "PDGFB e NO recrutando pericitos; ANG2 alto inibindo a maturação", "pt82-leito-anormal.png": "os defeitos do leito tumoral rotulados um a um", "pt82-dose-normaliza.png": "normalização de um lado, ruptura vascular com centro necrótico do outro", "pt82-cascata.png": "a cascata metastática rotulada, do tumor primário ao depósito", "pt82-sitios.png": "os sítios preferenciais de metástase", "pt82-angiostatina.png": "o experimento de angiostatina depois da retirada do tumor primário"}
REVISAO = {}
ESCOPO = {"objetivo": "entender como o tumor resolve nutrir-se, pela angiogênese, e sair do lugar, pela invasão e metástase",
          "centrais": [["núcleo da aula: a angiogênese obrigatória e a cascata da invasão à metástase", 'limite-2mm', 'mesma-maquinaria', 'arquitetura-do-vaso', 'saldo-pro-anti', 'vegf-evento-inicial', 'vaso-nasce-imaturo', 'leito-defeituoso', 'vaso-ruim-ajuda', 'nao-destruir-o-vaso', 'porque-invadir', 'ressecabilidade', 'duas-mutacoes-invadir', 'caderina-e-polaridade', 'etapas-invasao', 'metastase-ineficiente', 'sitios-preferenciais', 'homing-territorio', 'quimiocina-cxcr4', 'assinatura-metastatica', 'perfil-invasao-prova', 'mmp2-colageno-iv']],
          "exemplos": ["L14", "F3p34"],
          "outras_aulas": ["imunologia dos tumores (81)", "terapia pelo perfil molecular (76)", "carcinogênese sequencial (79)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
