#!/usr/bin/env python3
"""Corrige o lote de feedback vivo de 20/10 sem tocar na nota em revisão."""
from __future__ import annotations

import json
from pathlib import Path

from nebli.decks import Anki, escrita, em_tela

ROOT = Path(__file__).resolve().parents[2]
PENDING = "NEBLI_comentario::pendente"
DONE = "NEBLI_comentario::respondido"
MARK = "CORRIGIDO, 20, 10, 26."
A = Anki()


U = {
    1790974695882: {"Extra": "No homem, o reto relaciona-se anteriormente com a <b>bexiga</b>, as <b>glândulas seminais</b> e a <b>próstata</b>."},
    1791000310976: {"Text": "The basolateral {{c1::<b>Na⁺/K⁺-ATPase</b>}} maintains the Na⁺ gradient that drives nutrient cotransport in <b>enterocytes</b>", "Extra": "Low intracellular Na⁺ powers <b>SGLT1</b> and the Na⁺ amino acid carriers."},
    1791023298718: {"Text": "<b>Enterocytes</b> export triglycerides as {{c1::<b>chylomicrons</b>}}, which enter the <b>lacteal</b>", "Extra": "Chylomicrons are too large for blood capillaries, so they enter the lymph.<br><br><img src=\"ec2b39a8ba0085d3780674c447fb7979.webp\" style=\"max-width:100%;max-height:55vh\">"},
    1791023357394: {"Text": "The <b>serosa</b> is covered by a simple squamous epithelium called {{c1::<b>mesothelium</b>}}", "Extra": "The mesothelium is the thin outer epithelial sheet facing the peritoneal cavity; it secretes lubricating fluid.<br><br><img src=\"7622bdccaa72d53bb3fae2ccf397d414.webp\" style=\"max-width:100%;max-height:55vh\">"},
    1791575026219: {"Text": "In the <b>pharyngeal phase</b>, a peristaltic wave of the {{c1::<b>pharyngeal constrictors</b>}} pushes the bolus toward the esophagus", "Extra": "The wave runs from the superior to the middle and inferior constrictors.<br><br><img src=\"kh-musculus-constrictor-pharyngis.jpg\" style=\"max-width:100%;max-height:55vh\">"},
    1791625425207: {"Text": "<b>Naive T cells</b> recirculate through lymph nodes, whereas activated <b>effector T cells</b> home to the {{c1::<b>infected tissue</b>}}"},
    1791625434208: {"Text": "<b>IFN-γ</b> from <b>Th1 cells</b> promotes B-cell class switching to {{c1::<b>IgG</b>}}"},
    1791627548403: {"Text": "In an <b>RNA polymerase II promoter</b>, the <b>BRE</b> beside the TATA box is recognized by {{c1::<b>TFIIB</b>}}", "Extra": "TFIIB binds the BRE and helps position RNA polymerase II at the transcription start site; INR and DPE are recognized by TFIID."},
    1791627549027: {"Text": "The Gal4 DNA-binding domain recognizes one to four copies of the {{c1::<b>upstream activating sequence (UAS)</b>}}", "Extra": "The UAS is a yeast regulatory DNA sequence that functions like an enhancer."},
    1791627549276: {"Text": "The <b>Gal4 activation domain</b> recruits TFIID, Mediator and {{c1::<b>chromatin-modifying proteins</b>}}", "Extra": "Gal4 activates transcription by recruiting the machinery; it does not contact RNA polymerase II directly."},
    1791627550702: {"Text": "Phosphorylation keeps <b>FOXO1</b> out of the {{c1::<b>nucleus</b>}}, turning this transcription factor off", "Extra": "Phosphorylation creates binding sites for cytoplasmic retention proteins, so FOXO1 cannot activate its nuclear target genes."},
    1791628672497: {"Text": "{{c1::<b><i>Madurella grisea</i></b>}}, an agent of eumycetoma in Brazil, forms <b>black grains</b>", "Extra": "The color of grains recovered from drainage or biopsy helps narrow the causative fungus.<br><br><img src=\"mb48-micetoma-graos.png\" style=\"max-width:100%;max-height:55vh\">"},
    1791628676074: {"Extra": "<i>Actinomyces</i> grows in low-oxygen gingival crevices; disruption of the mucosa lets it invade contiguous tissue and form dental or cervicofacial abscesses. Unlike <i>Nocardia</i>, it is anaerobic."},
    1791629594347: {"Text": "After B-cell activation, alternative RNA processing converts membrane immunoglobulin into {{c1::<b>secreted antibody</b>}}", "Extra": "The antigen-binding variable region is unchanged; only the C-terminal form switches from a membrane anchor to a secreted tail."},
    1791629595872: {"Text": "A single antigen-bound {{c1::<b>IgM pentamer</b>}} can recruit two C1q heads and activate the classical complement pathway", "Extra": "C1q must bind at least two Fc regions. One pentameric IgM supplies them after binding antigen, whereas IgG requires two adjacent molecules; IgG4 does not activate complement."},
    1791631342791: {"Text": "The basal state of eukaryotic transcription is {{c1::<b>restrictive</b>}} because nucleosomes limit access to DNA", "Extra": "Transcription usually requires activators to expose regulatory DNA and recruit the transcription machinery."},
    1791631343592: {"Text": "Interactions between histone {{c1::<b>N-terminal tails</b>}} help compact nucleosomes into higher-order chromatin", "Extra": "The positively charged tails contact DNA and neighboring nucleosomes; their modification changes how tightly chromatin is packed."},
    1791631343842: {"Text": "ATP-dependent <b>nucleosome-remodeling complexes</b> slide, eject or restructure nucleosomes using energy from {{c1::<b>ATP</b>}}", "Extra": "They change nucleosome position or composition without covalently modifying histones, unlike HATs, HDACs and histone methyltransferases."},
    1791631344117: {"Text": "{{c1::<b>Histone acetyltransferases (HATs)</b>}} transfer acetyl groups to lysines in histone tails", "Extra": "Acetylation neutralizes lysine's positive charge, weakens histone–DNA interactions and usually marks accessible chromatin."},
    1791631344241: {"Text": "{{c1::<b>Histone deacetylases (HDACs)</b>}} remove acetyl groups from lysines in histone tails", "Extra": "Removing acetyl groups restores positive charge, favors tighter DNA binding and usually promotes condensed, inactive chromatin."},
    1791631344666: {"Text": "Histone tails can be acetylated, methylated, ubiquitinated or {{c1::<b>phosphorylated</b>}}", "Extra": "These covalent marks form a regulatory vocabulary read by proteins that open, compact or repair chromatin."},
    1791631345241: {"Text": "At the yeast <b>HO gene</b>, Swi5 first opens chromatin, allowing the second activator {{c1::<b>SBF</b>}} to bind", "Extra": "This is sequential recruitment: Swi5 recruits a remodeler and a HAT; only after chromatin opens can SBF recruit the transcription machinery."},
    1791631346241: {"Text": "{{c1::<b>DNA methyltransferases</b>}} use SAM to methylate cytosine at CpG sites, helping establish or maintain transcriptional silencing", "Extra": "Methylated CpGs recruit proteins that cooperate with HDACs and histone methyltransferases, linking the DNA mark to compact chromatin."},
    1791631346967: {"Text": "Heritable gene-expression states that do not alter the DNA sequence are called {{c1::<b>epigenetic</b>}} states", "Extra": "DNA methylation and histone marks can be restored after replication, allowing the state to persist through cell divisions."},
    1791664582151: {"Text": "Binding of the <b>Lac repressor</b> to the operator reduces transcription of the {{c1::<b>lac operon</b>}} by about 1000-fold", "Extra": "The operator-bound repressor blocks productive RNA polymerase passage; rare basal transcription still makes a few β-galactosidase molecules."},
    1791762419949: {"Text": "A {{c1::<b>full agonist</b>}} has enough efficacy to produce the maximal response of its receptor system", "Extra": "It mimics an endogenous signaling molecule, but 'full' describes maximal efficacy in that system—not necessarily stronger binding affinity."},
    1791762425325: {"Text": "<b>Safer drugs</b> generally have a {{c1::<b>higher therapeutic index</b>}}", "Extra": "TI = TD₅₀/ED₅₀: a larger separation between toxic and effective doses gives a wider safety margin.<br><br><img src=\"Screen Shot 2022-06-26 at 12.49.57 PM.jpg\" style=\"max-width:100%;max-height:55vh\">"},
    1791983679330: {"Text": "The characteristic triad of <b>chronic inflammation</b> is:<br>1. C — {{c2::<b>scarring</b>}}<br>2. I — {{c1::<b>mononuclear infiltrate</b>}}<br>3. D — {{c2::<b>tissue destruction</b>}}", "Extra": "C refers to attempted repair by fibrosis and angiogenesis, not necessarily a mature scar."},
    1792064618759: {"Text": "The main <b>cutaneous mycoses</b> are:<br>1. {{c1::<b>Dermatophytosis</b>}} (tinea)<br>2. Cutaneous {{c2::<b>candidiasis</b>}}<br>3. Infection by {{c3::<b>non-dermatophyte molds</b>}}", "Extra": "Dermatophytes are by far the most common cause."},
    1792064698883: {"Text": "<b>Superficial × cutaneous mycoses</b>:<br>1. Superficial — limited to the {{c1::<b>stratum corneum</b>}} or hair surface, with little inflammation<br>2. Cutaneous — fungi digest {{c2::<b>keratin</b>}} in skin, hair or nails and provoke inflammation", "Extra": "Subcutaneous mycoses are implanted beneath the skin; systemic mycoses are usually acquired by inhalation."},
    1792065183130: {"Text": "Agents of <b>endemic systemic mycoses</b> share three features:<br>1. Defined {{c1::<b>geographic distribution</b>}}<br>2. Environmental reservoir in {{c2::<b>soil</b>}}<br>3. Entry through the {{c3::<b>airways</b>}}", "Extra": "Their inhaled environmental propagules convert to a tissue form at body temperature; geography reflects the ecological niche of each fungus."},
    1792082171335: {"Text": "Because <b>chromatin</b> already limits access to DNA, purely negative regulation is {{c1::<b>less common</b>}} in eukaryotic transcription", "Extra": "Most eukaryotic genes require positive steps: activators expose regulatory DNA and recruit the transcription machinery."},
    1792082183634: {"Text": "After replication, {{c1::<b>reader–writer complexes</b>}} restore histone marks on new nucleosomes", "Extra": "Parental modified histones are divided between daughter DNA molecules. A reader recognizes the old mark and its linked writer copies that mark onto neighboring new histones."},
    1792166974340: {"Extra": "A gain-of-function PTPN22 variant dampens antigen-receptor signaling. Autoreactive lymphocytes may then receive too little signal for deletion or other tolerance checkpoints, increasing autoimmune risk."},
    1792261732797: {"Text": "<img src=\"kh-mesencephalon-2.jpg\"><br>{{c1::<b>Mesencéfalo</b>}}", "Extra": "Parte superior do tronco encefálico, situada entre a ponte e o diencéfalo."},
}

POSITIVE_ONLY = {1790972067261, 1790999833029, 1791631346842, 1791631347092}
TAB_ONLY = {1791629593422}
CHECKED = {1791629593848}
MOVE = {
    1791716408660: "NEBLI::UC03::P3::Imunologia::Distúrbios do sistema imune",
    1792241811997: "NEBLI::UC03::P3::Imunologia::Distúrbios do sistema imune",
}

ORGANIZERS = [
    {
        "key": "b-cell-stages",
        "deck": "NEBLI::UC03::P3::Imunologia::Ativação de células B",
        "text": "<b>B-cell maturation</b>:<br>1. Bone marrow precursor — {{c1::<b>pro-B → pre-B</b>}}<br>2. Surface IgM only — {{c2::<b>immature B cell</b>}}<br>3. Surface IgM + IgD — {{c3::<b>mature naive B cell</b>}}<br>4. After antigen and T-cell help — {{c4::<b>activated B cell</b>}}<br>5. Antibody-secreting effector — {{c5::<b>plasma cell</b>}}",
        "extra": "The sequence separates developmental age (immature/mature), antigen experience (naive/activated) and effector fate (plasma or memory cell).<br><br><img src=\"2ed48de586dceb80416a8eeb128fc496.webp\" style=\"max-width:100%;max-height:55vh\">",
    },
    {
        "key": "euk-transcription-activation",
        "deck": "NEBLI::UC03::P3::Biologia Molecular::Expressão gênica em eucariotos I",
        "text": "<b>Activation of a eukaryotic gene</b>:<br>1. Regulatory DNA is recognized by a {{c1::<b>sequence-specific activator</b>}}<br>2. Chromatin is opened by {{c2::<b>remodelers and histone modifiers</b>}}<br>3. Activators recruit {{c3::<b>Mediator and general transcription factors</b>}}<br>4. RNA polymerase II forms the {{c4::<b>preinitiation complex</b>}}",
        "extra": "This is a functional order, not a rigid universal sequence: different activators can recruit several components cooperatively.",
    },
    {
        "key": "chromatin-regulators",
        "deck": "NEBLI::UC03::P3::Biologia Molecular::Expressão gênica em eucariotos II",
        "text": "<b>Major chromatin regulators</b>:<br>1. Move or eject nucleosomes — {{c1::<b>ATP-dependent remodelers</b>}}<br>2. Add histone acetyl groups — {{c2::<b>HATs</b>}}<br>3. Remove histone acetyl groups — {{c3::<b>HDACs</b>}}<br>4. Add DNA methylation — {{c4::<b>DNA methyltransferases</b>}}<br>5. Copy existing marks after replication — {{c5::<b>reader–writer complexes</b>}}",
        "extra": "The organizer distinguishes changing nucleosome position, covalently modifying histones, modifying DNA and propagating an existing epigenetic state.",
    },
]


def main():
    data = json.loads((ROOT / "arquivos-trabalho/comentarios-2026-10-20/pendentes.json").read_text())
    targets = {x["nid"]: x for x in data if x.get("ultimo")}
    current = em_tela(A)
    skipped = sorted(set(targets) & current)
    done = []
    with escrita(A, "comentários 2026-10-20", sync=False):
        created = []
        for item in ORGANIZERS:
            tag = f"NEBLI::feedback-organizador::{item['key']}"
            if A("findNotes", query=f'tag:"{tag}"'):
                continue
            nid = A("addNote", note={
                "deckName": item["deck"],
                "modelName": "NEBLI AnKing independente - v3",
                "fields": {"Text": item["text"], "Extra": item["extra"], "NEBLI_Comentario": ""},
                "options": {"allowDuplicate": False},
                "tags": [tag, "NEBLI::autoral", "NEBLI::feedback::2026-10-20"],
            })
            created.append(nid)
        for nid, row in targets.items():
            if nid in current:
                continue
            if nid in U:
                A("updateNoteFields", note={"id": nid, "fields": U[nid]})
            if nid in MOVE:
                A("changeDeck", cards=row["cards"], deck=MOVE[nid])
            comment = row["fields"]["NEBLI_Comentario"].rstrip()
            A("updateNoteFields", note={"id": nid, "fields": {
                "NEBLI_Comentario": comment + "<br>" + MARK,
                "NEBLI_Resposta": "Corrigido e incorporado às referências de autoria em 20/10/2026.",
            }})
            A("addTags", notes=[nid], tags=DONE)
            A("removeTags", notes=[nid], tags=PENDING)
            done.append(nid)
    out = {"corrigidos": done, "pulados_em_tela": skipped, "campos": sorted(U), "movidos": MOVE,
           "organizadores_criados": created,
           "positivos_sem_edicao": sorted(POSITIVE_ONLY), "tab_conferido": sorted(TAB_ONLY),
           "duplicata_conferida": sorted(CHECKED)}
    (Path(__file__).with_name("resultado.json")).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
