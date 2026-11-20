# -*- coding: utf-8 -*-
"""Correções do revisor — lote 2 (B2: descoberta, Ras, modos de ativação)."""
from pathlib import Path
p = Path("spec_b2.py"); s = p.read_text()
F = [
("'Rous showed that a <u>cell-free filtrate</u> of a chicken <b>sarcoma</b> gives the same tumour in another bird, so the cause was a transmissible {{c1::virus}}'",
 "'Rous showed that a <u>cell-free filtrate</u> of a chicken sarcoma gives the same tumour in another bird, so the cause was a {{c1::virus}}'"),
("extra='The filter holds back cells, so the agent is smaller than a cell.<br>For decades this made cancer look like an infectious disease.',",
 "extra='The filter holds back cells, so the agent is <b>smaller than a cell</b><br>It was the first tumour virus found',"),
("'The transforming gene of the <b>avian sarcoma virus</b> has a <u>copy in normal bird DNA</u>, so the virus did not invent it: it {{c1::captured}} it from a host genome'",
 "'The <b>avian sarcoma virus</b> transforming gene has a <u>copy in normal bird DNA</u>: the virus captured a host gene, the cellular {{c1::proto-oncogene}}'"),
("extra='v-Src came from the host c-Src and mutated on the way.<br>This turned cancer from an infection into a disease of our own genes.',",
 "extra='v-Src came from the host <b>c-Src</b> and mutated on the way<br>Cancer became a disease of our own genes',"),
("'Weinberg put fragments of human <b>bladder-tumour DNA</b> into normal fibroblasts, and the single fragment that transformed them carried a mutant {{c1::Ras}}'",
 "'Weinberg put fragments of human <b>bladder-tumour DNA</b> into <u>mouse</u> fibroblasts; the one fragment that transformed them carried a mutant {{c1::Ras}}'"),
("extra='Each cell takes up about one gene, so the transformed colony marks the culprit.<br>It proved the proto-oncogene hypothesis in human cells.',",
 "extra='Each cell takes up about <b>one gene</b>, so the transformed colony marks the culprit<br>It proved the proto-oncogene hypothesis in human cells',"),
("'The fibroblasts of that assay were already <b>immortalised</b>; in a fully normal cell, mutant Ras alone drives {{c1::senescence}} instead of transformation'",
 "'Mutant <b>Ras</b> transforms immortalised fibroblasts, but in a <u>fully normal</u> cell it alone triggers {{c1::senescence}} instead'"),
("extra='An oncogene alone is read by the cell as stress.<br>It is the clearest proof that one mutation is not enough.',",
 "extra='Excess oncogenic signal is read as <b>stress</b> and raises p53<br>It is the clearest proof that one mutation is not enough',"),
("'An oncogene acts <b>dominantly</b>: the altered protein signals on its own, so the normal copy that remains cannot {{c1::compensate}}'",
 "'A mutated <b>oncogene</b> signals on its own, so the remaining normal copy cannot switch it off: one altered allele is enough, a {{c1::dominant}} effect'"),
("'<b>Ras</b> is only active while it holds GTP: the GEF loads it and the GAP speeds up the hydrolysis that {{c1::switches it off}}'",
 "'<b>Ras</b> is active only while it holds GTP: the {{c1::GEF}} loads it, and the GTPase-activating protein <u>speeds up GTP hydrolysis</u>, switching it off'"),
("extra='Ras hydrolyses its own GTP, so the signal is a pulse.<br>GEF turns it on under the receptor; GAP ends it.'",
 "extra='GEF is the <b>guanine nucleotide exchange factor</b><br>Ras hydrolyses its own GTP slowly, so the signal is a pulse'"),
("'The <b>G12V</b> mutation leaves Ras unable to hydrolyse its GTP, so the growth signal stays on with no {{c1::growth factor}} bound'",
 "'The <b>G12V</b> mutation stops Ras from hydrolysing its GTP, so it cannot return to the inactive {{c1::GDP}}-bound state, even with no growth factor bound'"),
("extra='Losing the off-switch is enough: no extra signal is needed.<br>That is why quinases downstream stay active in the tumour.',",
 "extra='Losing the <b>off-switch</b> is enough: no extra signal is needed<br>Downstream kinases stay active in the tumour',"),
("'Ras sits under the receptor and turns a membrane signal into the <b>MAPK cascade</b>, which ends by switching on {{c1::transcription}} of cycle genes'",
 "'The adaptor Grb2 brings the Ras activator {{c1::SOS}} to the activated receptor, which loads <b>Ras</b> with GTP and starts the <u>MAPK</u> kinase cascade'"),
("extra='Grb2 and SOS link the receptor to Ras.<br>The receptor never talks to the nucleus directly.',",
 "extra='The receptor never talks to the nucleus <b>directly</b><br>The cascade ends by switching on transcription of cell-cycle genes',"),
("'<b>Three accidents</b> make an oncogene: a point mutation gives a hyperactive protein in normal amounts, while {{c1::amplification}} and chromosomal {{c1::rearrangement}} give too much protein or a fusion one'",
 "'Three accidents make an oncogene: a point mutation gives a hyperactive protein in normal amounts, while {{c1::amplification}} and chromosomal {{c1::rearrangement}} give <u>too much protein</u> or a <u>fusion</u> one'"),
("'A proto-oncogene receptor only signals while its <b>ligand</b> is bound; the oncogenic version signals without it, so the cell never {{c1::stops}} proliferating'",
 "'A normal receptor signals only while its <u>ligand</u> is bound, but the oncogenic receptor is {{c1::constitutively}} active even with no ligand'"),
("extra='The protein is not new, the dependence is gone.<br>EGFR with a truncated external domain is the classic case.',",
 "extra='The protein is not new, the <b>dependence</b> is gone<br>EGFR with a truncated external domain is the classic case',"),
]
for a, b in F:
    assert a in s, a[:70]
    s = s.replace(a, b)
p.write_text(s); print("lote 2 ok")
