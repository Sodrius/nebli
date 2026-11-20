# Especificação — 79 Carcinogênese sequencial (UC03 P4, Patologia; 18 lâminas + transcrição de 36 páginas).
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
SECOES_MOTIVO = ("Seções do tema percorridas e decididas card a card em busca/varredura-anking.json (67 HY 1-3: 22 entram, 45 fora com motivo): "
                 "FirstAid 30_Molecular_pathogenesis_of_colorectal_cancer (as duas vias) e 27_Polyposis_syndromes, Bootcamp 14_Colorectal_Carcinogenesis_Molecular_Pathway, "
                 "Pathoma 10_GI_09_Colorectal_Carcinoma, FirstAid Mismatch_Repair e SketchyPath Colorectal_Polyps_Cancer.")
SECOES_DA_AULA = ["#AK_Step1_v12::#FirstAid::09_Gastrointestinal::04_Pathology::30_Molecular_pathogenesis_of_colorectal_cancer",
                  "#AK_Step1_v12::#Bootcamp::Gastroenterology::09_Large_Intestine::14_Colorectal_Carcinogenesis_Molecular_Pathway"]
AUTORAL_EXCECAO = ""
MODO = "aula"
PIPELINE = "anking-primeiro"
RUN_ID = "uc03-pt79-20261120a"
SHORT = "pt79"
LESSON = "2026-uc03-patologia-79-carcinogenese-sequencial"
DECK = "NEBLI::UC03::P4::Patologia::79 Carcinogênese sequencial"
CRITERIOS = "MEMORY + MODELOS-AUTORAL + GUIA-4 + pipeline v20, 20/11/2026"
MEDIA = {n: f"img/{n}" for n in (
 "pt79-sequencia-colon.png", "pt79-percentuais.png", "pt79-genes-funcao.png", "pt79-morfologia.jpeg",
 "pt79-displasia.jpeg", "pt79-unicriptal.jpeg", "pt79-pancreas.jpeg", "pt79-adenomas.jpeg",
 "pt79-diferenciacao.jpeg", "pt79-invasao.jpeg", "pt79-adenomas-sessil.png",
 "pt79-alto-aumento.png", "pt79-morfologia.png", "pt79-pancreas.png",
 "pt79-carcinoma-parede.png")}
BUSCA = ("Três caminhos (20/11/2026): seções de recurso do AnKing (busca/secoes, 26 seções; decisão card a card em busca/varredura-anking.json); "
         "palavra-chave em AnKing e Referências Externas; cruzamento com as notas NEBLI vivas (busca/entra-vs-vivo.json). ")
EXCLUIDOS = []
FORA_DO_RECORTE = []
IMG = lambda n, w=760: f'<br><img src="{n}" style="width:100%;max-width:{w}px;height:auto">'

B1, B2, B3, B4, B5 = "B1", "B2", "B3", "B4", "B5"
L = lambda t: ("busquei no AnKing (seções FirstAid 30 e 27, Bootcamp 14, Pathoma Colorectal, Mismatch repair), nas Referências Externas e nas notas "
               "NEBLI vivas: " + t)

CARDS = [
