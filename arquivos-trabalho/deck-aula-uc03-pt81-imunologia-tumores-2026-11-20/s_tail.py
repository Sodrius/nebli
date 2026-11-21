
REESCRITA_MOTIVOS['ak-treg-foxp3'] = {'Text': "negrito do AnKing retirado de dentro das lacunas (MODELOS-AUTORAL C1 e gate de forma); fora da lacuna o destaque original fica como está"}

for _nid in (1793053714521, 1792242116095, 1792242116770, 1793054287147, 1792241988721,
             1794420130280, 1792242117388, 1794420130030, 1792166971792, 1791625432907,
             1791625435108, 1791625435233, 1791625422291):
    for _campo in ("Text", "Extra"):
        REESCRITA_MOTIVOS.setdefault(f"sh-{_nid}", {})[_campo] = (
            "diferença herdada da cópia NEBLI já instalada na aula de origem (UC02 Histologia 05, UC03 Imunologia 08 e 22); "
            "esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags, preservando ID, histórico e marcas")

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
ESCOPO = {"objetivo": "entender por que o sistema imune, que reconhece e molda o tumor, falha no paciente com câncer",
          "centrais": [["núcleo da aula: a falha da vigilância e os mecanismos de escape", 'resposta-ou-tolerancia', 'estado-do-tecido', 'ferramentas-efetoras', 'burnet-vigilancia', 'shankaran-ifn', 'imunoedicao-fases', 'tres-conclusoes', 'sneaking-through', 'paralelismo-escape', 'escape-dois-grupos', 'perda-classe-i', 'nk-resgate', 'warburg-acidifica', 'dendritica-induz-treg', 'pdl1-porta', 'infiltrado-supressor', 'mudanca-de-alvo', 'ak-treg-foxp3', 'treg-ganha-apc', 'quatro-estrategias', 'heterogeneidade-peso']],
          "exemplos": ["L23", "L25"],
          "outras_aulas": ["agentes carcinogênicos (77 e 78)", "terapia pelo perfil molecular (76)", "angiogênese e metástase (82)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
