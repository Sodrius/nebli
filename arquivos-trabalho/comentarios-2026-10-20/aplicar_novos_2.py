#!/usr/bin/env python3
import re
from nebli.decks import Anki, escrita, em_tela

A = Anki()
MARK = "CORRIGIDO, 20, 10, 26."
NEW = {
    1791625434632: {"Text": "{{c1::<b>Natural Tregs</b>}} arise in the thymus, whereas <b>induced Tregs</b> develop from naive CD4+ T cells in the periphery",
                    "Extra": "Both populations express <b>FOXP3</b>; induced Tregs arise after peripheral antigen exposure in a tolerogenic cytokine environment."},
    1791628675824: {"Text": "A <b>mycetoma</b> is defined by:<br>1. {{c1::<b>Tumor-like swelling</b>}}<br>2. {{c2::<b>Draining sinuses</b>}}<br>3. {{c1::<b>Grains</b>}}",
                    "Extra": "Grains are compact colonies of the causative organism and can be examined directly or in biopsy.<br><img src=\"mb48-micetoma-graos.png\" width=\"360\">"},
    1791762422823: {"Text": "<b>Antagonism on the dose–response curve</b>:<br>1. Competitive antagonist — {{c1::<b>increases EC50</b>}} without changing Emax<br>2. Noncompetitive antagonist — {{c2::<b>reduces Emax</b>}}",
                    "Extra": "A surmountable competitive antagonist shifts the curve right (lower apparent potency). Noncompetitive or irreversible blockade removes functional receptors and lowers maximal efficacy."},
    1792330082411: {"Text": "O <b>sistema nervoso autônomo</b> subdivide-se em:<br>1. {{c1::<b>Simpático</b>}}<br>2. {{c2::<b>Parassimpático</b>}}<br>3. {{c3::<b>Entérico</b>}}",
                    "Extra": "O sistema nervoso entérico organiza circuitos próprios na parede do trato gastrointestinal.<br><br><img src=\"kh-cap-3053.jpg\">"},
    1792330092316: {"Text": "Cada <b>nervo espinal</b> forma-se pela união de:<br>1. Raiz {{c1::<b>anterior</b>}} — axônios {{c1::<b>eferentes</b>}}<br>2. Raiz {{c1::<b>posterior</b>}} — axônios {{c1::<b>aferentes</b>}}",
                    "Extra": "O mesmo índice oculta os dois lados do contraste, evitando que um entregue a resposta do outro.<br><br><img src=\"kh-anterior-root-of-spinal-nerve.jpg\">"},
    1792330093160: {"Text": "Os <b>axônios aferentes</b> entram na medula espinal pela raiz {{c1::<b>posterior</b>}} do nervo espinal",
                    "Extra": "Aferente descreve a direção em relação ao SNC; essas fibras conduzem informação somática ou visceral da periferia ao sistema nervoso central.<br><br><img src=\"kh-nervus-spinalis.jpg\">"},
    1792330094311: {"Text": "Os <b>corpos dos neurônios motores somáticos</b> ficam no corno anterior da {{c1::<b>substância cinzenta</b>}} da medula espinal",
                    "Extra": "<img src=\"kh-anterior-horn-of-spinal-cord.jpg\">"},
    1792330246172: {"Text": "As três partes principais do <b>encéfalo</b> são:<br>1. {{c1::<b>Cérebro</b>}}<br>2. {{c2::<b>Cerebelo</b>}}<br>3. {{c3::<b>Tronco encefálico</b>}}",
                    "Extra": "<img src=\"kh-brainstem.jpg\">"},
    1792330249686: {"Text": "O <b>tronco encefálico</b> é formado por:<br>1. {{c1::<b>Mesencéfalo</b>}}<br>2. {{c2::<b>Ponte</b>}}<br>3. {{c3::<b>Bulbo</b>}}",
                    "Extra": "<img src=\"kh-brainstem.jpg\">"},
    1792330081460: {"Text": "O <b>sistema nervoso periférico</b> conduz informação {{c1::<b>eferente</b>}} e {{c2::<b>aferente</b>}} entre o sistema nervoso central e a periferia"},
    1792330092785: {"Text": "Os neurônios {{c1::<b>aferentes</b>}} levam informação da periferia ao sistema nervoso central"},
}
COMMENTED = {1791625434632,1791628675824,1791762422823,1792330082411,1792330092316,1792330093160,1792330094311,1792330246172,1792330249686}
TAGS = [
    "NEBLI::2026-uc03-imunologia-45-ativacao-linfocitos-t",
    "NEBLI::2026-uc03-microbiologia-48-micoses-subcutaneas",
    "NEBLI::2026-uc19-farmacologia-01-introducao-mecanismos",
]
CLOZE = re.compile(r"\{\{(c\d+)::(.*?)(::[^}]*)?\}\}", re.S)
def bold(m):
    if re.search(r"<(?:b|strong)>", m.group(2), re.I): return m.group(0)
    return "{{"+m.group(1)+"::<b>"+m.group(2)+"</b>"+(m.group(3) or "")+"}}"

current=em_tela(A); changed=[]; skipped=[]
with escrita(A,"comentários novos e similares 2026-10-20",sync=False):
    # Mesmo defeito de negrito nos autorais próximos.
    for tag in TAGS:
        ids=A("findNotes",query=f'tag:"{tag}" tag:NEBLI::origem::Autoral')
        for n in A("notesInfo",notes=ids):
            nid=n["noteId"]
            if nid in current: skipped.append(nid); continue
            old=n["fields"].get("Text",{}).get("value",""); new=CLOZE.sub(bold,old)
            if new!=old:
                A("updateNoteFields",note={"id":nid,"fields":{"Text":new}})
                A("addTags",notes=[nid],tags="NEBLI::feedback::negrito-proximidade-20261020")
                changed.append(nid)
    for nid,fields in NEW.items():
        if nid in current: skipped.append(nid); continue
        A("updateNoteFields",note={"id":nid,"fields":fields})
        A("addTags",notes=[nid],tags="NEBLI::feedback::comentarios-20261020b")
        changed.append(nid)
        if nid in COMMENTED:
            n=A("notesInfo",notes=[nid])[0]
            old=n["fields"]["NEBLI_Comentario"]["value"].rstrip()
            A("updateNoteFields",note={"id":nid,"fields":{"NEBLI_Comentario":old+"<br>"+MARK,"NEBLI_Resposta":"Corrigido e aplicado aos cards próximos em 20/10/2026."}})
            A("addTags",notes=[nid],tags="NEBLI_comentario::respondido")
            A("removeTags",notes=[nid],tags="NEBLI_comentario::pendente")
print({"alterados":sorted(set(changed)),"pulados_em_tela":sorted(set(skipped))})
