# -*- coding: utf-8 -*-
"""Correções do revisor único — lote 1 (B1)."""
from pathlib import Path
p = Path("spec_b1.py"); s = p.read_text()
F = [
# (trecho antigo, novo)
("'In a healthy tissue a cell divides only when signalled and dies when it is damaged; a <b>cancer cell</b> ignores both, so its progeny is {{c1::selected}} over its neighbours'",
 "'Normal cells divide <u>only on signal</u> and die when damaged. A cancer cell <b>ignores both</b> and is a {{c1::selfish::social behaviour}} cell'"),
("extra='The rules are social: proliferate on demand, stop on contact, die on command.<br>Breaking them gives a growth advantage inside the tissue.',",
 "extra='Tissue cells cooperate: they proliferate on demand, stop on contact and sacrifice themselves<br>Breaking these rules gives a <b>growth advantage</b>, so the clone is selected',"),
("'About {{c1::80}}% of human cancers are <u>carcinomas</u> because <b>epithelia</b> keep dividing in the adult and meet most external agents'",
 "'About {{c1::80}}% of human cancers are carcinomas because <b>epithelia</b> <u>keep dividing</u> in the adult and meet most external agents'"),
("'A <b>PET</b> scan lights the tumour up because its cells take in far more {{c1::glucose}}, and the labelled sugar stays trapped inside them'",
 "'A <b>PET</b> scan (positron emission tomography) lights a tumour up because its cells take up <u>far more</u> of the radioactive analogue of {{c1::glucose}}'"),
("extra='The PI3K/Akt pathway raises glucose transport in the tumour.<br>FDG is phosphorylated and cannot leave the cell.',",
 "extra='The analogue, <b>FDG</b>, is phosphorylated and cannot leave the cell<br>PI3K/Akt signalling raises glucose uptake in tumours' + IMG('pt76-pet-fdg.png', 340),"),
("'A benign tumour is cured by removing the mass, while a <b>malignant</b> one can invade vessels and seed metastases, which is what makes it {{c1::lethal}}'",
 "'A benign tumour stays in place and is cured by removal; a <b>malignant</b> one <u>invades vessels</u> and seeds {{c1::metastases}}, which cause most cancer deaths'"),
("extra='Invasiveness is what turns a local problem into a systemic one.<br>Most cancer deaths follow metastasis, not the primary tumour.',",
 "extra='<b>Invasiveness</b> is what turns a local problem into a systemic one',"),
("extra='There are about 10<sup>16</sup> cell divisions in a human life.<br>What is rare is the right combination in one lineage.',",
 "extra='About 10<sup>16</sup> cell divisions occur in a human life<br>The rare event is the <b>right combination</b> in one lineage',"),
("'Reaching cancer takes about {{c1::6 to 7}} genetic and epigenetic events over <b>20 to 40 years</b>, and inheriting one of them shortens the path'",
 "'Cancer needs about {{c1::6 to 7}} <b>genetic and epigenetic events</b>, accumulated over 20 to 40 years'"),
("extra='Each event is rare and has to be selected before the next one lands.<br>Inheriting the first one means every cell already starts one step ahead.',",
 "extra='Each rare event must be <b>selected</b> before the next one lands<br>An inherited first event means every cell starts one step ahead',"),
("'Mice carrying <b>Myc</b> and <b>Ras</b> together develop tumours far earlier than mice carrying either one, because each oncogene removes a {{c1::different}} barrier'",
 "'Mice carrying <b>Myc</b> and <b>Ras</b> together develop tumours far earlier than mice with either alone: the oncogenes {{c1::cooperate}}'"),
("IMG('pt76-myc-ras-curvas.jpeg')", "IMG('pt76-myc-ras-curvas.jpeg', 340)"),
("'Every cell of a woman\\'s tumour keeps the <u>same working <b>sex chromosome</b></u>, the copy that random inactivation left active in the embryo, while normal tissue is a mosaic, so the tumour grew from a {{c1::single cell}}'",
 "'In a woman, all tumour cells keep the <u>same active X chromosome</u>, unlike mosaic normal tissue, so the tumour grew from a {{c1::single cell}}'"),
("extra='X inactivation is random in the embryo and then inherited.<br>A mosaic tissue with a uniform patch betrays a clone.',",
 "extra='Random X inactivation is <b>inherited</b> by every daughter cell<br>A uniform patch in a mosaic betrays a clone',"),
("extra='A one-step disease has a constant hazard per year.<br>The rising curve is the epidemiological face of clonal evolution.',",
 "extra='A one-step disease would have a <b>constant</b> hazard per year<br>The rising curve is the face of clonal evolution' + IMG('pt76-incidencia-idade.jpeg'),"),
("'Tumours appear <b>decades</b> after the exposure (smoking, atomic bombs, occupational agents) because the agent only supplies the {{c1::first}} step'",
 "'Tumours appear only {{c1::decades}} after the exposure (smoking, atomic bombs, occupational agents) because the agent <u>supplies one step</u> of several'"),
]
for a, b in F:
    assert a in s, a[:60]
    s = s.replace(a, b)
p.write_text(s); print("lote 1 ok")
