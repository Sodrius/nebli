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
