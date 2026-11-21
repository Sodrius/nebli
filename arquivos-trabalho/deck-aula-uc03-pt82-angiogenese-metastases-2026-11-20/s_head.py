# Especificação — 82 Angiogênese e metástases (UC03 P4, Patologia; 43 lâminas + transcrição de 87 páginas).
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
SECOES_MOTIVO = ("Seções do tema percorridas e decididas card a card em busca/varredura-anking.json (49 notas: 7 entram, 42 fora com motivo): "
                 "FirstAid Hallmarks_of_cancer *Sustained_Angiogenesis, FirstAid Neoplasia 05_Metastasis, FirstAid e Pixorize *Bevacizumab "
                 "(a farmacologia do bevacizumabe fora do mecanismo fica para a aula 76).")
SECOES_DA_AULA = ["#AK_Step1_v12::#FirstAid::04_Pathology::03_Neoplasia::04_Hallmarks_of_cancer::*Sustained_Angiogenesis",
                  "#AK_Step1_v12::#FirstAid::04_Pathology::03_Neoplasia::01_Neoplasia_and_neoplastic_progression::05_Metastasis"]
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-pt82-20261120a"
SHORT = "pt82"
LESSON = "2026-uc03-patologia-82-angiogenese-metastases"
DECK = "NEBLI::UC03::P4::Patologia::82 Angiogênese e metástases"
CRITERIOS = "MEMORY + MODELOS-AUTORAL (Partes A-G) + GUIA-4 + pipeline v20, 20/11/2026"
MEDIA = {n: f"img/{n}" for n in (
 "pt82-normal-x-tumor.png", "pt82-cd34.png", "pt82-balanca-inclinada.png", "pt82-vegf-ciclo.png",
 "pt82-leito-anormal.png", "pt82-pericitos.png", "pt82-neutralizacao-vegf.png", "pt82-necrose-cavitacao.png",
 "pt82-cascata.png", "pt82-dose-normaliza.png", "pt82-sitios.png", "pt82-angiostatina.png")}
BUSCA = ("Três caminhos (20/11/2026): seções de recurso do AnKing (5 seções do tema, decisão card a card em busca/varredura-anking.json); "
         "palavra-chave em AnKing e Referências Externas; cruzamento com as notas NEBLI vivas, em especial a UC02 Histologia 05, "
         "cujos cards de metástase entram associados a este deck por decisão de Davi em 20/11 (F-20261120-CLAUDE-03). ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'

B1, B2, B3, B4, B5, B6 = "B1", "B2", "B3", "B4", "B5", "B6"
L = lambda t: ("busquei no AnKing (seções Sustained_Angiogenesis, 05_Metastasis e Bevacizumab), nas Referências Externas e nas notas "
               "NEBLI vivas, com atenção à UC02 Histologia 05: " + t)

CARDS = [
