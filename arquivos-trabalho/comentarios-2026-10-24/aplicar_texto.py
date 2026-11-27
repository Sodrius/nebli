#!/usr/bin/env python3
"""Primeira leva semântica dos comentários de 24/10: indução única e gesto AnKing.

Uma única escrita, sem sync, preservando a nota em tela e irmãos. Não marca como
corrigidos os pedidos visuais ainda não resolvidos.
"""
import html
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from nebli.decks import Anki, escrita, em_tela

A = Anki()
MARK = "CORRIGIDO, 24, 10, 26."

NEW = {
    1791625431258: {
        "Text": "The <b>T-cell help signal that drives B-cell class switching</b> is binding of B-cell {{c1::<b>CD40</b>}} to T-cell {{c1::<b>CD40L</b>}}",
        "Extra": "B7–CD28 is a different costimulatory pair: it activates the T cell. CD40–CD40L then lets that helper T cell activate the B cell and induce class switching."
    },
    1791625435907: {
        "Text": "Because <b>FOXP3 represses IL-2 transcription</b>, Tregs depend on {{c1::<b>IL-2 secreted by activated conventional T cells</b>}} for survival",
        "Extra": "Tregs still express abundant CD25, the high-affinity IL-2 receptor α chain. Their consumption of nearby IL-2 also limits effector-T-cell expansion."
    },
    1792677732026: {
        "Text": "Unlike cells, virions are not produced by growth and division; separately synthesized genomes and proteins are {{c1::<b>assembled</b>}} into particles",
        "Extra": "The host cell makes the components under viral direction. Assembly brings them together only after genome replication and protein synthesis."
    },
    1792677733803: {
        "Text": "<div data-nebli-organizacao=\"true\"><b>Features that distinguish viruses from cellular infectious agents</b>:<br>genome contains {{c1::<b>DNA or RNA</b>}}, never both<br>new particles form by {{c1::<b>assembly</b>}}, not binary fission<br>{{c2::<b>antibiotics</b>}} have no direct antiviral target<br>{{c2::<b>interferons</b>}} can establish an antiviral cell state</div>",
        "Extra": "This comparison follows the criteria used in the lecture and Murray Medical Microbiology. Mycoplasma, Rickettsia and Chlamydia are cells: they contain DNA and RNA and divide by binary fission, despite unusual size or intracellular dependence."
    },
    1792677734151: {
        "Text": "<div data-nebli-organizacao=\"true\"><b>Virion morphology</b> is classified by four observable features:<br>{{c1::<b>genome type</b>}}<br>capsid {{c1::<b>symmetry</b>}}<br>presence of an {{c2::<b>envelope</b>}}<br>virion {{c2::<b>size</b>}}</div>",
        "Extra": "These features describe the particle itself. Baltimore classification answers a different question: how the genome reaches mRNA. Family names end in -viridae."
    },
    1792677738580: {
        "Text": "<div data-nebli-organizacao=\"true\"><b>Virion architecture combines capsid symmetry with an envelope</b>:<br>icosahedral, naked or {{c1::<b>enveloped</b>}}<br>helical, naked or {{c2::<b>enveloped</b>}}<br>{{c3::<b>complex</b>}}, when neither pattern describes the whole particle</div>",
        "Extra": "Poliovirus is naked icosahedral, herpesvirus enveloped icosahedral, tobacco mosaic virus naked helical, influenza enveloped helical and poxvirus complex.<br><img src=\"mb57-estruturas.jpg\" width=\"620\">"
    },
    1792677741726: {
        "Text": "<b>Organic solvents</b> such as ether disrupt a viral {{c1::<u>lipid envelope</u>}}, causing loss of infectivity",
        "Extra": "Alcohol acts by the same envelope-disrupting principle. Naked viruses lack this lipid target and are therefore more resistant to both agents."
    },
    1792677743147: {
        "Text": "The complete extracellular particle that <b>protects a viral genome and delivers it to the next permissive cell</b> is the {{c1::<b>virion</b>}}",
        "Extra": "Inside an infected cell, genome and proteins may exist separately; virion refers to their packaged infectious form."
    },
    1792695020261: {
        "Text": "<div data-nebli-organizacao=\"true\"><b>Crossing the cell membrane</b>, a virus enters by:<br>receptor-mediated {{c1::<b>endocytosis</b>}}<br>direct {{c1::<b>translocation</b>}}<br>envelope–membrane {{c2::<b>fusion</b>}}</div>",
        "Extra": "Only enveloped viruses can fuse membranes. Endocytosis can admit naked or enveloped particles; acidification then triggers capsid release or membrane fusion."
    },
    1792695023512: {
        "Text": "Because they depend on host nuclear transcription and replication machinery, most <b>DNA viruses</b> replicate in the {{c1::<b>nucleus</b>}}",
        "Extra": "Poxviruses are the major exception: they replicate in the cytoplasm and must encode or package the enzymes normally obtained in the nucleus."
    },
    1792695026715: {
        "Text": "<div data-nebli-organizacao=\"true\"><b>DNA viruses preserve the ends of a linear genome</b> by avoiding or replacing the last RNA primer:<br>circular DNA: {{c1::<b>polyoma/papilloma</b>}}<br>protein primer: {{c1::<b>adenovirus</b>}}<br>rolling circle: {{c2::<b>herpesvirus</b>}}<br>hairpin end: {{c2::<b>parvovirus/poxvirus</b>}}</div>",
        "Extra": "The shared problem is the 5′ end: conventional DNA polymerase cannot replace the terminal RNA primer without an upstream 3′-OH."
    },
    1792695031215: {
        "Text": "After entering the nucleus, <b>herpesvirus linear DNA</b> {{c1::<b>circularizes</b>}} and is copied by {{c2::<b>rolling-circle replication</b>}}, producing concatemers later cut into genomes",
        "Extra": "Circularization protects the DNA ends and creates a continuous template. Viral terminase later recognizes packaging signals and cuts one genome length for each capsid.<br><img src=\"mb58-rolling.png\" width=\"620\">"
    },
    1792695033589: {
        "Text": "Because host cells cannot copy an <b>RNA template into RNA</b>, every RNA virus must provide an {{c1::<b>RNA-dependent RNA polymerase</b>}}",
        "Extra": "Positive-sense RNA can first be translated to make the enzyme. Negative-sense and double-stranded RNA cannot, so their virions must already carry the polymerase."
    },
    1792786400257: {
        "Text": "Perfect pairing lets an <b>siRNA-loaded RISC</b> silence its target by {{c1::<b>Argonaute-mediated mRNA cleavage</b>}}",
        "Extra": "The guide is usually derived from exogenous double-stranded RNA. By contrast, most miRNAs pair imperfectly and primarily repress translation or accelerate mRNA decay without slicing at one exact site."
    },
    1792786400608: {
        "Text": "After Argonaute cleaves one target, the <b>siRNA–RISC complex</b> is {{c1::<b>reused</b>}}, allowing one guide to destroy {{c2::<b>many matching mRNAs</b>}}",
        "Extra": "The guide strand stays bound to RISC while the cleaved RNA fragments leave. This catalytic reuse amplifies silencing without amplifying the siRNA itself."
    },
    1792786402034: {
        "Text": "By recognizing double-stranded RNA from viruses and active transposons, endogenous <b>siRNA pathways</b> defend genome integrity through {{c1::<b>sequence-specific RNA degradation</b>}}",
        "Extra": "Dicer converts the double-stranded precursor into guides, and Argonaute uses their sequence to destroy matching RNA. Endogenous siRNAs that regulate ordinary host transcripts are comparatively uncommon in mammals."
    },
    1792588687068: {
        "Text": "On the <b>lateral surface of the cerebral hemisphere</b>, the ascending ramus of the lateral sulcus enters the {{c1::<b>frontal lobe</b>}}",
        "Extra": "Together with the anterior horizontal ramus, it helps bound the pars triangularis of the inferior frontal gyrus.<br><img src=\"kh-cap-358.jpg\">"
    },
    1792624465974: {
        "Text": "<b>Hepatic clearance</b> depends on extraction ratio: high-extraction drugs are limited mainly by {{c1::<b>hepatic blood flow</b>}}, whereas low-extraction drugs are limited by {{c2::<b>enzyme capacity and free fraction</b>}}",
        "Extra": "A high-extraction liver removes nearly everything delivered, so delivery by blood is the bottleneck. With low extraction, plenty of drug leaves the liver unchanged, making binding and enzyme activity the bottlenecks."
    },
}

# Pedido explícito: a informação do álcool passa ao verso do card de solventes.
SUSPEND_DUPLICATE = {1792677742080}


def append_mark(raw):
    text = raw or ""
    if MARK in text:
        return text
    return text + ("<br>" if text else "") + MARK


if __name__ == "__main__":
    ids = sorted(set(NEW) | SUSPEND_DUPLICATE)
    notes = {n["noteId"]: n for n in A("notesInfo", notes=ids)}
    if set(notes) != set(ids):
        raise SystemExit(f"notas ausentes: {sorted(set(ids) - set(notes))}")
    protected = em_tela(A)
    changed, skipped, cards_to_suspend = [], [], []
    with escrita(A, "comentários 24/10 — gesto AnKing e indução", sync=False):
        for nid, fields in NEW.items():
            if nid in protected:
                skipped.append(nid)
                continue
            fields = dict(fields)
            fields["NEBLI_Comentario"] = append_mark(notes[nid]["fields"].get("NEBLI_Comentario", {}).get("value", ""))
            A("updateNoteFields", note={"id": nid, "fields": fields})
            changed.append(nid)
        for nid in SUSPEND_DUPLICATE:
            if nid in protected:
                skipped.append(nid)
                continue
            cards_to_suspend.extend(A("findCards", query=f"nid:{nid}"))
            A("updateNoteFields", note={"id": nid, "fields": {
                "NEBLI_Comentario": append_mark(notes[nid]["fields"].get("NEBLI_Comentario", {}).get("value", ""))}})
            changed.append(nid)
        if cards_to_suspend:
            A("suspend", cards=cards_to_suspend)
        if changed:
            A("addTags", notes=changed, tags="NEBLI::feedback::comentarios-20261024 NEBLI_comentario::respondido")
            A("removeTags", notes=changed, tags="NEBLI_comentario::pendente")
    print({"alteradas": changed, "suspenso_redundante": cards_to_suspend, "adiadas_tela": skipped})
