# Especificação — <AULA> (<UC> <Pn>, <componente>; <N> lâminas). Pipeline v20: todo card aponta os itens da lista.json que faz lembrar.
# Ordem = lâminas. Para cada item: cópia NEBLI viva (sh) → AnKing (ak) → Referências Externas (ak origin=…) → autoral (au, filho de Modelo).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar  # todos os irmãos, cor pela rubrica, dica de 1ª letra, busca por autoral

PIPELINE_VERSAO = 21  # 26/11: v20 + planejamento .md, busca verificada, livro, porquê, organizador, negrito aprovado (nebli/gates_v21.py)
REESCRITA_MOTIVOS = {}  # {chave: {campo: motivo concreto}}; inclusive tradução, Extra e limpeza de créditos
SECOES_MOTIVO = ""  # v20: opcional; a seção do recurso só serve para achar candidatos
SECOES_DA_AULA = []  # v20: opcional (o AnKing entra porque serve a um item da lista, não por estar na seção)
AUTORAL_EXCECAO = ""  # só corridas com PIPELINE_VERSAO < 5; na 5 o autoral não tem teto, mas cada um prova lacuna em todos os acervos
MODO = "aula"  # "prova" = deck-prova independente das aulas (EXECUCAO › Modo prova)
PIPELINE = "anking-primeiro"  # F-20261015-CLAUDE-06: liga os gates duros (cobertura_anking, cores_rubrica, inducao_clozes); não remover
RUN_ID = "<ucNN-curto-AAAAMMDDa>"
SHORT = "<curto>"
LESSON = "2026-<ucNN>-<componente>-<NN>-<slug>"
DECK = "NEBLI::Primeiro ano::<Primeiro|Segundo> semestre::<UC>::<Pn>::<Componente>::<NN Aula>"  # mapa em nebli/rotulos.py SEMESTRE
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, <data>"
MEDIA = {}
BUSCA = ("Três caminhos (<data>): seções de recurso do AnKing (busca/secoes); palavra-chave em AnKing e Referências Externas (busca/anking.txt); "
         "significado em todos os acervos (busca/semantica.jsonl). ")
EXCLUIDOS = []  # (nid, motivo) de candidatos lidos e recusados
FORA_DO_RECORTE = []
A_ = "A-<bloco>"

CARDS = [
 # Código de rubrica (MEMORY §6): V-pilar | V-prova | A-aula | A-step | R-detalhe | R-org — a cor sai daqui.
 # ak("chave", nid, "A-aula", A_, "alvo", lâmina, "por quê", itens=["L3"], origin="MCAT" se externo, extra_add="linha"),
 # sh(nid_nebli, "azul", A_, "alvo", lâmina, "motivo", itens=["L4"]),
 # au("chave", "Frase com <b>contexto</b> e {{c1::nome}}", "A-aula", A_, "alvo", lâmina, "por quê", extra="porquê",
 #    itens=["L5", "Q0073"], lacuna="busquei X, Y, Z em AnKing/externos; nenhum card cobra a relação do item"),
]

finalizar(CARDS, HERE, BUSCA)

VERSO = {}  # chave: "- linha curta" para nota de acervo sem Extra (gate de verso)
for c in CARDS:
    if c["key"] in VERSO and c["kind"] != "autoral":
        c["extra_add"] = VERSO[c["key"]] + ("<br>" + c["extra_add"] if c.get("extra_add") else "")
DUPLICACAO = {}  # chave autoral: "ganho: ..." quando a resposta coincide com outro card
for _k, _v in DUPLICACAO.items():
    next(c for c in CARDS if c["key"] == _k)["duplicacao_ok"] = _v
IMAGENS_VISTAS = {}  # arquivo: "o que mostra e por que ensina" (toda imagem fora do AnKing, depois de ver)
REVISAO = {}
ESCOPO = {"objetivo": "", "centrais": [], "exemplos": [], "outras_aulas": []}
CARDS.sort(key=lambda c: int(_re.search(r"\d+", c["evid"]).group()))
