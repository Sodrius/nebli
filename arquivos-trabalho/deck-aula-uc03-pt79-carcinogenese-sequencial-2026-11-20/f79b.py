# -*- coding: utf-8 -*-
"""Correções do revisor da 79 — lote B (B3, B4, B5), incluindo os dois erros científicos."""
from pathlib import Path
import re
F3=[("""    extra='APC and β-catenin work as a <b>pair</b> in the same suppression<br>Losing p53 is what lets the later mutations pile up' + IMG('pt79-sequencia-colon.png'),""",
 """    extra='APC in 80% of adenomas, β-catenin in half of the rest: <b>same WNT pathway</b><br>p53 loss lets later mutations pile up' + IMG('pt79-sequencia-colon.png'),"""),
("""au('sequencia-genes', ORG('<b>Colon sequence</b>, step by gene:<br><br>'
    'Mucosa <u>at risk</u>: {{c1::APC}}<br>'
    'Adenoma <u>forms</u>: {{c1::β-catenin}}<br>'
    'Adenoma <u>grows</u>: {{c2::KRAS}}<br>'
    'Carcinoma <u>appears</u>: {{c2::p53}}'),""",
 """au('sequencia-genes', ORG('Colon sequence, step by gene:<br><br>'
    'Mucosa <b>at risk</b>: {{c1::APC}}<br>'
    'Adenoma <b>forms</b>: {{c1::β-catenin}}<br>'
    'Adenoma <b>grows</b>: {{c2::KRAS}}<br>'
    'Carcinoma <b>appears</b>: {{c2::p53}}'),"""),
("""au('percentuais-sequencia', ORG('<b>Colon sequence</b>, how often:<br><br>'
    'APC in adenomas: {{c1::80}}%<br>'
    'KRAS in <u>large</u> adenomas: {{c1::50}}%<br>'
    'p53 in adenocarcinomas: {{c2::80}}%<br>'
    'p53 in adenomas: {{c2::rare}}'),""",
 """au('percentuais-sequencia', ORG('Colon sequence, how often:<br><br>'
    '<b>APC</b>: {{c1::80}}% of adenomas<br>'
    '<b>KRAS</b>: 10% of small, {{c1::50}}% of large adenomas<br>'
    '<b>p53</b>: rare in adenomas, {{c2::80}}% of carcinomas'),"""),
("extra='Each gene shows up in the stage where it acts, not before: that is the <b>evidence</b> of order' + IMG('pt79-percentuais.png'),",
 "extra='Each gene appears in the stage where it <b>acts</b>, not before: evidence of order' + IMG('pt79-percentuais.png'),"),
("'<b>p53</b> is rare in the adenoma and present in 80% of colon cancers, which marks it as the {{c1::turning point}} of the sequence'",
 "'The step that frees the clone to accumulate advantageous mutations, <u>rare in adenomas</u> but present in 80% of colon cancers, is loss of {{c1::p53}}'"),
("extra='As the central suppressor, losing it lets <u>advantageous mutations</u> accumulate under selection',",
 "extra='p53 is the <b>central suppressor</b>: losing it opens the way to metalloproteinases and angiogenesis<br>It acts indirectly, by allowing further mutations',"),
("'Metastatic colon tumours add <b>telomerase</b> activity and loss of SMAD: less repair and no {{c1::senescence}}'",
 "'In <b>metastatic</b> colon tumors <u>telomerase</u> keeps the telomeres long, so the clone escapes {{c1::senescence}}'"),
("extra='Telomerase keeps the telomeres, so the clone escapes the normal limit<br>Losing repair leaves the genome <u>unstable</u>',",
 "extra='Telomerase blocks the <b>normal division limit</b><br>Loss of SMAD (18q, TGF-β pathway) is also seen in metastases',"),
("""au('genes-por-funcao', ORG('<b>Colon genes</b> by the function lost:<br><br>'
    '<u>Proliferation</u>: {{c1::KRAS}}, c-myc and Rb<br>'
    '<u>Differentiation</u>: {{c1::APC}} and erbB<br>'
    '<u>Repair</u>: p53, {{c2::MLH1}} and {{c2::MSH2}}'),""",
 """au('genes-por-funcao', ORG('Genes by function lost:<br><br>'
    '<u>Proliferation</u>: K-ras, c-myc, p53, {{c1::Rb}}<br>'
    '<u>Differentiation</u>: {{c1::APC}}, K-ras, erbB<br>'
    '<u>Involution</u>: p53, {{c2::bcl-2}}<br>'
    '<u>Repair</u>: p53, {{c2::MLH1}}, {{c2::MSH2}}'),"""),
("extra='The same gene appears in more than one row, which is why <b>p53</b> weighs so much in the sequence' + IMG('pt79-genes-funcao.png'),",
 "extra='<b>p53</b> sits in three rows: it halts the cycle so repair genes can act<br>MLH1 and MSH2 are mismatch repair genes' + IMG('pt79-genes-funcao.png'),"),
("'Losing a <b>mismatch repair</b> gene leaves errors in repetitive sequences, instability in those repeats, which by itself does not push proliferation but {{c1::multiplies}} the chance of a driver mutation'",
 "'<b>Microsatellite instability</b> from lost mismatch repair does <b>not</b> drive {{c1::proliferation}} itself: it only raises the chance that a growth gene is hit'"),
("extra='Microsatellites are <u>repeating non-coding</u> stretches, where polymerase slips most<br>Instability multiplies the chance of a driver mutation',",
 "extra='Slips happen mostly in <b>repeating non-coding</b> stretches (microsatellites), where polymerase errors go uncorrected',"),
("'Losing a <b>repair</b> gene is carcinogenic without touching the cycle: the <u>mutation rate</u> rises and errors in oncogenes and suppressors are {{c1::inherited}} by the daughter cells'",
 "'Losing a <b>repair</b> gene is carcinogenic <u>without touching the cell cycle</u>: it raises the {{c1::mutation rate}}, so errors in oncogenes and suppressors are copied to daughter cells'"),
("'In colon cancer the <b>accumulation</b> of altered genes counts more than their exact {{c1::order}}'",
 "'In colon cancer the <b>accumulation</b> of altered genes counts more than their exact {{c1::order}}'"),
("'The Robbins stresses that what counts is the <b>number</b> of altered genes: tumours with the same genes in a different {{c1::order}} do occur'",
 "'In colon cancer the <b>accumulation</b> of altered genes counts more than their exact {{c1::order}}'"),
("extra='The typical order is <u>statistical</u>, not obligatory<br>The model still predicts progression well enough to guide practice',",
 "extra='The typical order is <b>statistical</b>: the clone needs the full set of hits<br>So the same genes can fall in a different order',"),
]
p=Path("s_b3.py"); s=p.read_text()
for a,b in F3:
    if a in s: s=s.replace(a,b)
# remove cruzadas-sintese (suspenso pelo revisor)
i=s.find(" au('cruzadas-sintese'")
if i>=0:
    j=s.find("\n au(", i+5); j=j if j>0 else s.find("\n ak(", i+5)
    s=s[:i]+(s[j+1:] if j>0 else "")
p.write_text(s); print("B3 ok")
