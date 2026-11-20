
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
          "centrais": [["núcleo da aula: a falha da vigilância e os mecanismos de escape",
                        "resposta-ou-tolerancia", "estado-do-tecido", "ferramentas-efetoras", "shankaran-ifn",
                        "imunoedicao-fases", "galon-infiltrado", "tres-conclusoes", "sneaking-through",
                        "paralelismo-escape", "escape-dois-grupos", "perda-classe-i", "nk-resgate",
                        "warburg-acidifica", "dendritica-induz-treg", "recirculacao-adesao", "pdl1-porta",
                        "infiltrado-supressor", "mudanca-de-alvo", "balanco-de-sinais", "niveis-e-estrategias"]],
          "exemplos": ["L23", "L25"],
          "outras_aulas": ["agentes carcinogênicos (77 e 78)", "terapia pelo perfil molecular (76)", "angiogênese e metástase (82)"]}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
