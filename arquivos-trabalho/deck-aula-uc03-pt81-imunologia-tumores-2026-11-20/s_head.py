# Especificação — 81 Imunologia dos tumores / evasão do sistema imune (UC03 P4, Imunologia; 29 lâminas + transcrição de 58 páginas).
import pathlib as _pl, re as _re, sys as _sys
HERE = _pl.Path(__file__).parent
_sys.path.insert(0, str(HERE.parents[1]))
from nebli.spec_lib import ak, au, sh, ORG, finalizar, _call


def _sem_destaque_na_lacuna(nid):
    """Gate de forma (MODELOS-AUTORAL C1): tira negrito, itálico e sublinhado de dentro das lacunas."""
    v = _call("notesInfo", notes=[nid])[0]["fields"]["Text"]["value"]
    def limpa(m):
        return "{{c" + m.group(1) + "::" + _re.sub(r"</?(?:b|i|u|em|strong)>", "", m.group(2)) + "}}"
    return _re.sub(r"\{\{c(\d+)::(.*?)\}\}", limpa, v, flags=_re.S)


PIPELINE_VERSAO = 20
REESCRITA_MOTIVOS = {}
SECOES_MOTIVO = ("Seções do tema percorridas e decididas card a card em busca/varredura-anking.json (169 notas: 14 entram, 155 fora com motivo): "
                 "FirstAid Hallmarks_of_cancer *Immune_Evasion e *Warburg_Effect, FirstAid 10_Regulatory_T_cells e 07_Differentiation_of_T_cells, "
                 "FirstAid 05_Functions_of_natural_killer_cells e 12_Natural_killer_cells, FirstAid 07_Dendritic_cells, Pixorize Tregs e NK, "
                 "Bootcamp 08_Biologic_Immunotherapy e SketchyPharm General-Immunotherapy (estas duas fora: anticorpo antitumoral é da aula 76).")
SECOES_DA_AULA = ["#AK_Step1_v12::#FirstAid::04_Pathology::03_Neoplasia::04_Hallmarks_of_cancer::*Immune_Evasion",
                  "#AK_Step1_v12::#FirstAid::02_Immunology::02_Cellular_Components::10_Regulatory_T_cells::*Basics"]
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-pt81-20261120a"
SHORT = "pt81"
LESSON = "2026-uc03-imunologia-81-imunologia-dos-tumores"
DECK = "NEBLI::UC03::P4::Imunologia::81 Imunologia dos tumores"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (Partes A-G) + GUIA-4 + pipeline v20, 20/11/2026"
MEDIA = {n: f"img/{n}" for n in (
 "pt81-resposta-esquema.png", "pt81-shankaran.png", "pt81-galon.png",
 "pt81-dendritica.png", "pt81-cd83.png", "pt81-recirculacao.png", "pt81-infiltrado.png",
 "pt81-ido-mastocito.png", "pt81-balanco-sinais.png", "pt81-niveis-escape.png",
 "pt81-recirculacao-terapia.png")}
BUSCA = ("Três caminhos (20/11/2026): seções de recurso do AnKing (12 seções do tema, decisão card a card em busca/varredura-anking.json); "
         "palavra-chave em AnKing e Referências Externas; cruzamento com as notas NEBLI vivas. ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'

B1, B2, B3, B4, B5, B6 = "B1", "B2", "B3", "B4", "B5", "B6"
L = lambda t: ("busquei no AnKing (seções FirstAid Immune_Evasion, Warburg, Regulatory_T_cells, NK e Dendritic; Pixorize e Bootcamp), "
               "nas Referências Externas e nas notas NEBLI vivas: " + t)

CARDS = [
