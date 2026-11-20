# -*- coding: utf-8 -*-
"""Correções do revisor único da 79 — lote A (B1 e B2)."""
from pathlib import Path
F1=[("'In <b>sequential carcinogenesis</b> the mutations arrive in a fairly fixed <u>order</u>, because each one is only selected inside the clone that the <u>earlier</u> mutation built: it is {{c1::clonal selection}}'",
 "'In <b>sequential carcinogenesis</b> a mutation <u>spreads</u> only in the clone the <u>previous</u> one created, so {{c1::selection}} sets the order'"),
("extra='A mutation that gives no advantage in the current cell is lost<br>That is why the order is <b>reproducible</b> enough to be studied',",
 "extra='A mutation with no advantage in the current cell is lost<br>That is why the <b>order repeats</b> between patients',"),
("'Every <b>carcinogenesis</b> is sequential to some degree, but the <u>genes and the percentages</u> change from one tumour to another, which is why {{c1::colon}} cancer is the model'",
 "'Many tumors follow a sequence, but the one whose <u>percentages per stage</u> are high enough to show the order is {{c1::colon}} cancer'"),
("extra='In the colon the percentages per stage are high enough to see the order<br>In the pancreas the same logic holds with <b>weaker numbers</b>',",
 "extra='In the pancreas the logic holds with about <b>half</b> the percentages<br>Genes and percentages differ between tumors',"),
("""au('fatores-envolvidos', ORG('<b>Sequential carcinogenesis</b> acts on:<br><br>'
    '<u>Cycle</u> regulators: {{c1::oncogenes}} and suppressors<br>'
    '<u>DNA replication</u>: {{c1::repair}} genes<br>'
    '<u>External</u> agents: {{c1::carcinogens}}'),""",
 """au('fatores-envolvidos', ORG('<b>Carcinogens</b> damage genes that:<br><br>'
    '<u>Accelerate</u> division: {{c1::oncogenes}}<br>'
    '<u>Brake</u> division: {{c1::suppressors}}<br>'
    '<u>Fix</u> replication errors: {{c1::repair}} genes'),"""),
("extra='The agent does not create a new gene: it damages the ones that <b>govern division and repair</b>',",
 "extra='The agent creates <b>no new gene</b><br>Chemicals, radiation and viruses (HPV, EBV) all work through these three groups',"),
("'In chemical carcinogenesis, <b>initiation</b> is the permanent DNA lesion and {{c1::promotion}} is the proliferation that lets further mutations pile up'",
 "'In chemical carcinogenesis, <b>initiation</b> is a <u>permanent</u> DNA lesion by a mutagenic agent; {{c1::promotion}} is proliferation by an agent that need not be mutagenic'"),
("extra='The initiator is <u>mutagenic</u>; the promoter needs not be<br>Without proliferation the first lesion stays in one cell',",
 "extra='Proliferation lets the initiated cell pile up <b>more mutations</b><br>Without it the first lesion stays in one cell',"),
]
p=Path("s_b1.py"); s=p.read_text()
for a,b in F1:
    assert a in s, a[:60]
    s=s.replace(a,b)
p.write_text(s); print("B1 ok")

F2=[("'A <b>pedunculated</b> adenoma hangs on a stalk and comes out whole at colonoscopy, while the {{c1::sessile}} one has a broad base and is harder to resect'",
 "'A <b>pedunculated</b> adenoma hangs on a <u>stalk</u> and comes out whole at colonoscopy; the one with a <u>broad base</u> is {{c1::sessile}} and harder to resect'"),
("extra='An adenoma is a <u>benign</u> tumour of glandular epithelium<br>The shape decides how easily the lesion is removed' + IMG('pt79-adenomas.jpeg', 620),",
 "extra='An adenoma is a benign tumor of <b>glandular epithelium</b><br>A stalk makes complete removal easier' + IMG('pt79-adenomas-sessil.jpeg', 490),"),
("""au('graus-diferenciacao', ORG('<b>Colon adenocarcinoma</b> by differentiation:<br><br>'
    '<u>Clear glands</u>: {{c1::well}} differentiated<br>'
    '<u>Branched, basophilic</u> glands: {{c1::moderately}} differentiated<br>'
    '<u>No gland, cell still epithelial</u>: {{c1::poorly}} differentiated<br>'
    '<u>No recognisable lineage</u>: {{c1::undifferentiated}}'),""",
 """au('graus-diferenciacao', ORG('Colon adenocarcinoma by differentiation:<br><br>'
    '<b>Clear</b> glands: {{c1::well}}<br>'
    '<b>Branched</b> glands: {{c1::moderately}}<br>'
    'Gland <b>unclear</b>: {{c2::poorly}}<br>'
    '<b>No</b> lineage: {{c2::undifferentiated}}'),"""),
("extra='Losing the architecture follows the <b>accumulation</b> of mutations, so the grade marks how far the sequence went' + IMG('pt79-diferenciacao.jpeg', 630),",
 "extra='Losing the architecture follows the <b>accumulation</b> of mutations, so the grade shows how far the sequence went<br>Panels read left to right, top to bottom' + IMG('pt79-diferenciacao.jpeg', 630),"),
("'<b>Dysplasia</b> in the colonic epithelium shows up as a higher <u>nucleus-to-cytoplasm ratio</u> and {{c1::pseudostratification}}, losing the single regular layer with goblet cells'",
 "'<b>Dysplasia</b> of the colonic epithelium: the nucleus fills more of the cell and the <u>single regular layer</u> with goblet cells becomes {{c1::pseudostratified}}'"),
("extra='The same lesion is the polyp seen at colonoscopy<br>It is the <b>first visible</b> step of the sequence' + IMG('pt79-displasia.jpeg'),",
 "extra='Nuclei stack at different heights because proliferating cells <b>outgrow</b> the single layer<br>It is the microscopic face of the colonoscopy polyp' + IMG('pt79-displasia.jpeg', 520),"),
("'In the <b>unicryptal adenoma</b> the neoplastic lesion sits in a single {{c1::crypt}}, so taking out that fragment removes the whole clone'",
 "'In the earliest adenoma the clone has not <u>expanded</u> or gained the <u>next mutations</u>, so removing that fragment would {{c1::cure}} the patient'"),
("extra='The clone has not expanded nor picked up the <u>next mutations</u><br>It is the earliest point of the whole sequence' + IMG('pt79-unicriptal.jpeg', 560),",
 "extra='<b>Unicryptal adenoma</b>: the neoplastic lesion occupies a single crypt<br>It is the earliest point of the whole sequence' + IMG('pt79-unicriptal.jpeg', 560),"),
("'As the <b>adenoma</b> grows it loses <u>goblet cells</u> and piles up bizarre nuclei, reaching {{c1::high-grade}} dysplasia just before invasion'",
 "'As the <b>adenoma</b> grows, <u>bizarre nuclei</u> pile up and goblet cells fade: {{c1::high-grade}} dysplasia, just before invasion'"),
("extra='Continued proliferation raises the chance of a <b>new mutation</b>, and the phenotype follows' + IMG('pt79-displasia-alto-grau.jpeg', 600),",
 "extra='Continued proliferation raises the chance of a <b>new mutation</b>, and the phenotype follows' + IMG('pt79-alto-aumento.jpeg', 294),"),
("""au('sequencia-morfologica', ORG('<b>Colon adenoma</b> to cancer, by shape:<br><br>'
    'A single crypt: {{c1::unicryptal}}<br>'
    'Simple glands, no fronds: {{c1::tubular}}<br>'
    'Finger-like fronds: {{c1::villous}}<br>'
    'Through the wall: {{c1::invasive}} carcinoma'),""",
 """au('sequencia-morfologica', ORG('Adenoma to cancer, same clone:<br><br>'
    '<u>One</u> gland: {{c1::unicryptal}}<br>'
    '<u>Glands</u> only: {{c1::tubular}}<br>'
    'Glands + <u>fronds</u>: {{c2::tubulovillous}}<br>'
    '<u>Fronds</u> only: {{c2::villous}}<br>'
    'Beyond the mucosa: <b>invasive</b> carcinoma'),"""),
("extra='The constancy of this order is the <b>first argument</b> for the sequential model' + IMG('pt79-morfologia.jpeg', 560),",
 "extra='The constancy of this order is the <b>first argument</b> for the sequential model' + IMG('pt79-morfologia.png'),"),
("'The <b>villous</b> adenoma malignises more often than the tubular one because its fronds give a far larger {{c1::surface}} of epithelium at risk'",
 "'The <b>villous</b> adenoma malignizes more often than the tubular one because its <u>fronds</u> give a far larger {{c1::surface}} of epithelium at risk'"),
("extra='More exposed cells mean more chances of the <u>next mutation</u> landing',",
 "extra='More exposed cells mean more chances of the <b>next mutation</b> landing' + IMG('pt79-adenomas.jpeg', 620),"),
("'What separates adenoma from carcinoma is crossing the <b>muscularis mucosae</b>: in the villous adenoma the submucosa and muscularis stay {{c1::intact}}'",
 "'A colon lesion is carcinoma only after it crosses the <b>muscularis mucosae</b> into the {{c1::submucosa}}'"),
("extra='Before that the lesion is still an <u>adenoma</u>, however ugly it looks<br>Invasion is the <b>last step</b> of the sequence' + IMG('pt79-invasao.jpeg', 580),",
 "extra='Before that it is still an adenoma, however ugly it looks<br>Invasion is the <b>last step</b> of the sequence' + IMG('pt79-invasao.jpeg', 580),"),
]
p=Path("s_b2.py"); s=p.read_text()
for a,b in F2:
    assert a in s, a[:60]
    s=s.replace(a,b)
p.write_text(s); print("B2 ok")
