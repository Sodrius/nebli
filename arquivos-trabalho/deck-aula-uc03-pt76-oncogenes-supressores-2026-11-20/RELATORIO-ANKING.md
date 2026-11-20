# Relatório AnKing

Comparação com a fonte capturada no build. IDs de origem preservados.

## ak-ras-gap — fonte 1496160431451

**Text** — negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está

Antes:
```html
<div>Mutations of <b>Ras</b> that alter the {{c1::<u>GTPase activating protein</u> (GAP)}} binding site prolong the activated state of <b>Ras</b></div>
```
Depois:
```html
<div>Mutations of <b>Ras</b> that alter the GTPase activating protein ({{c1::GAP}}) binding site prolong the activated state of <b>Ras</b></div>
```

**Extra** — a figura do AnKing vinha com largura fixa de 317 px e ficava pequena no celular; troquei por largura responsiva (100%, máximo 760 px) e tirei a linha de crédito da foto que ficava embaixo (MODELOS-AUTORAL C5), sem mexer no texto nem na imagem linha de crédito da imagem retirada de baixo da figura, que distrai na revisão (MODELOS-AUTORAL C5); texto e figura do AnKing preservados

Antes:
```html
<div>This results in increased growth signals; so do mutations that alter GAP proteins themselves (e.g., mutations in NF1)</div><br><div><em><img src="83e174141e227f387a25441412e3431e.jpg" width="317"></em><br><div><i><span style="font-size: 10pt;">Photo credit: (modified) <a href="https://commons.wikimedia.org/wiki/File:La_ruta_de_se%C3%B1al_medida_por_Ras.jpg">BQUB22-Savenkov</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0">CC BY-SA 4.0</a>, via Wikimedia Commons</span></i></div></div>
```
Depois:
```html
<div>This results in increased growth signals; so do mutations that alter GAP proteins themselves (e.g., mutations in NF1)</div><br><div><em><img src="83e174141e227f387a25441412e3431e.jpg" style="width:100%;max-width:760px;height:auto"></em><br>
```

## ak-pten-mtor — fonte 1518024093214

Sem alteração nos campos de conteúdo.

## ak-um-alelo — fonte 1517957799716

Sem alteração nos campos de conteúdo.

## ak-t11-14-ciclina — fonte 1481335477349

**Text** — negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está

Antes:
```html
<div>The <b>t(</b>{{c3::<b>11</b>}}<b>;</b>{{c3::<b>14</b>}}<b>) translocation</b> results in <u>overexpression</u> of {{c1::<b>cyclin D1</b>}}, which <i>promotes</i> the {{c2::<b>G<sub>1</sub>/S</b>}} <b>transition</b> in the cell cycle, facilitating neoplastic proliferation</div>
```
Depois:
```html
<div>The <b>t(</b>{{c3::11}}<b>;</b>{{c3::14}}<b>) translocation</b> results in <u>overexpression</u> of {{c1::cyclin D1}}, which <i>promotes</i> the {{c2::G<sub>1</sub>/S}} <b>transition</b> in the cell cycle, facilitating neoplastic proliferation</div>
```

## ak-myc-nuclear — fonte 1496161382381

Sem alteração nos campos de conteúdo.

## ak-abl-quinase — fonte 1496161158673

Sem alteração nos campos de conteúdo.

## ak-her2-receptor — fonte 1496160811848

**Text** — negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está

Antes:
```html
<div>The <b>HER2/neu</b> proto-oncogene encodes for the <b>HER2 receptor</b>, which when activated leads to <u>cell </u>{{c1::<u>proliferation</u>}}</div><div><br></div><div>This is a(n) {{c2::growth factor receptor::class}} found commonly in {{c2::breast cancer::pathology}}</div>
```
Depois:
```html
<div>The <b>HER2/neu</b> proto-oncogene encodes for the <b>HER2 receptor</b>, which when activated leads to <u>cell </u>{{c1::proliferation}}</div><div><br></div><div>This is a(n) {{c2::growth factor receptor::class}} found commonly in {{c2::breast cancer::pathology}}</div>
```

**Extra** — linha de crédito da imagem retirada de baixo da figura, que distrai na revisão (MODELOS-AUTORAL C5); texto e figura do AnKing preservados

Antes:
```html
<div>- HER2 is also known as <u>c-erbB2</u>; this does NOT have a ligand</div><div><br>- When the EGF receptor is bound by a growth factor, this heterodimerizes with HER2 receptor and leads to activity of the MAPK (proliferation) and PI3K (growth) pathway<br><div>- Pathoma: found in subset of <u>breast cancer</u></div><br><div>Positive HER2 by FISH in gastric adenocarcinoma:<br></div><div><img src="8e27a791b611be95bdf81061e36479b3.webp" width="649"><br></div><i><span style="font-size: 10pt;"><div><div><em>Photo credit: </em><a href="https://www.flickr.com/photos/jian-hua_qiao_md/38202640304/in/album-72157622536054810/"><em>© Dr. Jian-Hua Qiao</em></a><em>, all rights reserved, via Flickr (used with permission)</em></div></div></span></i></div>
```
Depois:
```html
<div>- HER2 is also known as <u>c-erbB2</u>; this does NOT have a ligand</div><div><br>- When the EGF receptor is bound by a growth factor, this heterodimerizes with HER2 receptor and leads to activity of the MAPK (proliferation) and PI3K (growth) pathway<br><div>- Pathoma: found in subset of <u>breast cancer</u></div><br><div>Positive HER2 by FISH in gastric adenocarcinoma:<br></div><div><img src="8e27a791b611be95bdf81061e36479b3.webp" width="649"><br></div>
```

## ak-bcl2-apoptose — fonte 1496162483849

**Extra** — linha de crédito da imagem retirada de baixo da figura, que distrai na revisão (MODELOS-AUTORAL C5); texto e figura do AnKing preservados

Antes:
```html
<div>These are upregulated by <u>survival signals</u> (e.g.,<b> growth factors</b>)</div><div> </div><div><img src="960480b81ac40d202919e31f20468c23.webp" width="785"></div><div><i><span style="font-size: 10pt;">Photo credit: <a href="https://www.explorationpub.com/Journals/etat/Article/100217">OpenExploration</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></span></i><br></div>
```
Depois:
```html
<div>These are upregulated by <u>survival signals</u> (e.g.,<b> growth factors</b>)</div><div> </div><div><img src="960480b81ac40d202919e31f20468c23.webp" width="785"></div>
```

## ak-rb-germinativa — fonte 1496162437825

**Text** — negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está

Antes:
```html
<div>Patients with a <u>germline</u> <b>Rb mutation</b> will typically develop a(n) {{c2::<u>bilateral</u>::laterality}} {{c1::<b>retinoblastoma</b>}} and have an increased risk of {{c3::<b>osteosarcoma</b>}}</div>
```
Depois:
```html
<div>Patients with a <u>germline</u> <b>Rb mutation</b> will typically develop a(n) {{c2::bilateral::laterality}} {{c1::retinoblastoma}} and have an increased risk of {{c3::osteosarcoma}}</div>
```

**Extra** — linha de crédito da imagem retirada de baixo da figura, que distrai na revisão (MODELOS-AUTORAL C5); texto e figura do AnKing preservados

Antes:
```html
These patients typically manifest <b>multiple retinoblastomas</b> vs. a sporadic mutation; since they only have to mutate one Rb allele for dysfunction <br><div><br><div><img src="161293366a84419ecd6a79a4fdccad73.webp" width="800"><br></div><div><i><span style="font-size: 10pt;"><i><span style="font-size: 10pt;"><i><span style="font-size: 10pt;">Photo credit: </span></i></span></i><i><em><a href="https://commons.wikimedia.org/wiki/File:Retinoblastoma.jpg">See page for author</a>, Public domain, via Wikimedia Commons; </em></i><i><span style="font-size: 10pt;"><i><span style="font-size: 10pt;"><a href="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2873666/">Bajyeroju et al.</a>, <a href="https://creativecommons.org/licenses/by/2.0/deed.en">CC BY 2.0</a>, via NCBI; the supplementary image with overlays of the relevant areas was adapted from the image mentioned previously (© AnkiHub, LLC)</span></i></span></i></span></i><br></div><div><i><span style="font-size: 10pt;"><i><span style="font-size: 10pt;"><i><span style="font-size: 10pt;"><br></span></i></span></i></span></i></div><img src="19e002e89da7a72f8413dace01e4635d.webp" width="628"></div>
```
Depois:
```html
These patients typically manifest <b>multiple retinoblastomas</b> vs. a sporadic mutation; since they only have to mutate one Rb allele for dysfunction <br><div><br><div><img src="161293366a84419ecd6a79a4fdccad73.webp" width="800"><br></div><img src="19e002e89da7a72f8413dace01e4635d.webp" width="628"></div>
```

## ak-li-fraumeni — fonte 1517602052000

**Text** — negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está

Antes:
```html
A <i>germline mutation</i> in {{c2::<u>p53</u>}} predisposes patients to {{c1::<b>Li-Fraumeni (SBLA)</b>}}<b> syndrome</b>
```
Depois:
```html
A <i>germline mutation</i> in {{c2::p53}} predisposes patients to {{c1::Li-Fraumeni (SBLA)}}<b> syndrome</b>
```

## ak-brca-recombinacao — fonte 1517965672372

**Extra** — linha de crédito da imagem retirada de baixo da figura, que distrai na revisão (MODELOS-AUTORAL C5); texto e figura do AnKing preservados

Antes:
```html
- This is a form of double stranded break repair that requires a template strand (thus must occur after S phase)<br><br><div><div>- dsDNA breaks can be detected by ATM and the FA Core Complex, acting as a nidus to recruit BRCA enzymes, which then recruit RAD51 and others to fix the break</div></div><div><br><div><img src="paste-57011395887105.jpg"></div><div><i style="text-align: center;"><span style="font-size: 10pt;">Photo credit: <a href="https://commons.wikimedia.org/wiki/File:Recombinational_repair_of_DNA_double-strand_damage.jpg">Chaya5260</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0">CC BY-SA 4.0</a>, via Wikimedia Commons</span></i><br></div></div>
```
Depois:
```html
- This is a form of double stranded break repair that requires a template strand (thus must occur after S phase)<br><br><div><div>- dsDNA breaks can be detected by ATM and the FA Core Complex, acting as a nidus to recruit BRCA enzymes, which then recruit RAD51 and others to fix the break</div></div><div><br><div><img src="paste-57011395887105.jpg"></div>
```

## ak-knudson — fonte 1496162010080

**Text** — negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está

Antes:
```html
The <b>Knudson two-hit hypothesis</b> states that {{c1::<u>both</u>}} copy/copies of a <u>tumor suppressor gene</u> must be <i>knocked out</i> for tumor formation
```
Depois:
```html
The <b>Knudson two-hit hypothesis</b> states that {{c1::both}} copy/copies of a <u>tumor suppressor gene</u> must be <i>knocked out</i> for tumor formation
```

## ak-dois-alelos — fonte 1517957865677

Sem alteração nos campos de conteúdo.

## ak-tki-vias — fonte 1495818993477

**Text** — negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está

Antes:
```html
<div><b>Tyrosine kinase inhibitors </b>target downstream signaling pathways involved in growth, mainly:</div><div><br><div>- {{c1::<b>PI3K/Akt</b>}}, which is responsible for increased {{c9::<b>BCL-2</b>}} expression (anti-apoptosis)</div><div>- {{c2::<b>JAK/STAT</b>}}, which is responsible for increased cell {{c5::<b>proliferation</b>}}</div><div>- {{c3::<b>Ras/MAPK</b>}}, which is responsible for increased cell {{c6::<b>growth</b>}}</div><div>- {{c4::<b>Src/FAK}},</b> which is responsible for increased cell {{c7::<b>motility (invasion)</b>}} and decreased cell {{c8::<b>adhesion (migration)</b>}}</div></div>
```
Depois:
```html
<div><b>Tyrosine kinase inhibitors</b> act on the signalling pathways below the receptor, mainly:</div><div><br><div>- {{c1::PI3K/Akt}}, which is responsible for increased {{c9::BCL-2}} expression (anti-apoptosis)</div><div>- {{c2::JAK/STAT}}, which is responsible for increased cell {{c5::proliferation}}</div><div>- {{c3::Ras/MAPK}}, which is responsible for increased cell {{c6::growth}}</div><div>- {{c4::Src/FAK}},</b> which is responsible for increased cell {{c7::motility (invasion)}} and decreased cell {{c8::adhesion (migration)}}</div></div>
```

**Extra** — linha de crédito da imagem retirada de baixo da figura, que distrai na revisão (MODELOS-AUTORAL C5); texto e figura do AnKing preservados

Antes:
```html
<img src="7129827ba497f999416ba8df24ebeda0.jpg"><br><span style="font-size: 10pt;"><em>Photo credit: Jin W (2020) The Role of Tyrosine Kinases as a Critical Prognostic Parameter and Its Targeted Therapies in Ewing Sarcoma. Front. Cell Dev. Biol. 8:613. doi: 10.3389/fcell.2020.00613<br></em><em>Two red arrows and small lines were added to image</em></span>
```
Depois:
```html
<img src="7129827ba497f999416ba8df24ebeda0.jpg">
```

## ak-bcr-abl-fusao — fonte 1481330704958

**Text** — negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está

Antes:
```html
<div>The<b> t(</b>{{c3::<b>9</b>}}<b>;</b>{{c3::<b>22</b>}}<b>) translocation</b> generates a(n) {{c1::<b>BCR-ABL fusion</b>::specific}}<b> protein</b> with <u>increased</u> {{c2::<i>tyrosine kinase</i>}} activity</div>
```
Depois:
```html
<div>The<b> t(</b>{{c3::9}}<b>;</b>{{c3::22}}<b>) translocation</b> generates a(n) {{c1::BCR-ABL fusion::specific}}<b> protein</b> with <u>increased</u> {{c2::tyrosine kinase}} activity</div>
```

## ak-philadelphia — fonte 1481477282577

**Text** — negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está

Antes:
```html
The <b>t(9;22) translocation</b> (BCR-ABL) is also known as the {{c1::<b>Philadelphia</b>}} <b>chromosome</b> most commonly seen in {{c1::<b>chronic myeloid leukemia</b> (CML)::disease}}
```
Depois:
```html
The <b>t(9;22) translocation</b> (BCR-ABL) is also known as the {{c1::Philadelphia}} <b>chromosome</b> most commonly seen in chronic myeloid leukemia ({{c1::CML}})
```

## ak-her2-super — fonte 1517968031086

**Text** — negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está

Antes:
```html
Mutations that cause {{c2::<u>overexpression</u>}} of the <b>HER2/neu receptor</b> can precipitate development of certain <u>breast* and gastric* cancers</u> by {{c1::<u>amplifying</u>}} the <b>signal transduction</b>
```
Depois:
```html
Mutations that cause {{c2::overexpression}} of the <b>HER2/neu receptor</b> can precipitate development of certain <u>breast* and gastric* cancers</u> by {{c1::amplifying}} the <b>signal transduction</b>
```

**Extra** — linha de crédito da imagem retirada de baixo da figura, que distrai na revisão (MODELOS-AUTORAL C5); texto e figura do AnKing preservados

Antes:
```html
- *a subset of breast and gastric cancers that are HER2+; this is overexpressed in 20 - 30% of breast cancers and is associated with poorly differentiated, rapidly growing tumors<br><br>- These can then be treated by HER2 blocking agents, like <u>trastuzumab<br></u><br>Positive HER2 by FISH in gastric adenocarcinoma:<br><img src="8e27a791b611be95bdf81061e36479b3.webp" width="649"><br><i><span style="font-size: 10pt;"><i><em>Photo credit: </em><a href="https://www.flickr.com/photos/jian-hua_qiao_md/38202640304/in/album-72157622536054810/"><em>© Dr. Jian-Hua Qiao</em></a><em>, all rights reserved, via Flickr (used with permission)</em></i></span></i>
```
Depois:
```html
- *a subset of breast and gastric cancers that are HER2+; this is overexpressed in 20 - 30% of breast cancers and is associated with poorly differentiated, rapidly growing tumors<br><br>- These can then be treated by HER2 blocking agents, like <u>trastuzumab<br></u><br>Positive HER2 by FISH in gastric adenocarcinoma:<br><img src="8e27a791b611be95bdf81061e36479b3.webp" width="649">
```

## ak-braf-ganho — fonte 1508612489372

**Text** — negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está

Antes:
```html
Gain of function mutations in the <b>BRAF oncogene</b> result in <b>melanoma</b>, <b>non-Hodgkin lymphoma</b>, <b>papillary thyroid carcinoma</b>, and {{c4::<b>hairy cell</b>}} <b>leukemia</b>
```
Depois:
```html
Gain of function mutations in the <b>BRAF oncogene</b> result in <b>melanoma</b>, <b>non-Hodgkin lymphoma</b>, <b>papillary thyroid carcinoma</b>, and {{c4::hairy cell}} <b>leukemia</b>
```

## sh-1794420112829 — fonte 1517720363511

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
Both terms <u>generally</u> imply malignancy
```
Depois:
```html
<b>Em português</b><br>carcinoma = carcinoma epitelial maligno<br>sarcoma = sarcoma mesenquimal maligno<br><br>Both terms <u>generally</u> imply malignancy
```

## sh-1794420125127 — fonte 1518219030992

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html

```
Depois:
```html
- Breaching the basement membrane makes it invasive carcinoma
```

## sh-1794420119603 — fonte 1518402560522

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html

```
Depois:
```html
- Basement membrane invasion is the defining criterion of malignancy in epithelial tumors<br>Top: fibroadenoma, a fibrous capsule (right) separates tumor from breast. Bottom: invasive carcinoma cords spreading through the stroma<br><br><img src="coment2011-capsula-invasao-micro.jpg" style="display:block;width:100%;max-width:850px;height:auto;margin:12px auto"><br><br>
```

## sh-1792240571243 — fonte 1496110605566

Sem alteração nos campos de conteúdo.

## sh-1794420132528 — fonte 1517957674940

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
This increases the risk of cancer.  You only need a mutation in ONE allele
```
Depois:
```html
This increases the risk of cancer. You only need a mutation in ONE allele<br>The mutant protein is overactive or always on, so it signals whatever the normal allele does (dominant effect)<br>Tumor suppressors are the opposite: both alleles must be lost<br><br>
```

## sh-1794420134830 — fonte 1496162192905

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
- <b>Cyclin D</b> / <b>CDK4</b> monophosphorylate <b>Rb</b>, which is followed by hyperphosphorylation by <b>Cyclin E</b> / <b>CDK2</b><br><br><div>- This causes a <u>conformational change</u> that <u>releases</u> sequestered <b>E2F</b> from Rb</div><div><br><div> <img src="8a6a0355c0c1aaeda35022dcd576d8f5.png" width="258"><em><img src="63c140f5dbc0f9737c3144831a3d27ac.jpg" alt="File:0332 Cell Cycle With Cyclins and Checkpoints.jpg" width="422"></em></div><div><div><span style="font-size: 10pt;"><em>Photo credit: <a href="https://commons.wikimedia.org/wiki/File:0332_Cell_Cycle_With_Cyclins_and_Checkpoints.jpg">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0">CC BY 4.0</a>, via Wikimedia Commons</em></span></div></div></div>
```
Depois:
```html
- <b>Cyclin D</b> / <b>CDK4</b> monophosphorylate <b>Rb</b>, which is followed by hyperphosphorylation by <b>Cyclin E</b> / <b>CDK2</b><br><br><div>- This causes a <u>conformational change</u> that <u>releases</u> sequestered <b>E2F</b> from Rb</div><div><br><div> <img style="width:100%;max-width:850px;height:auto" src="8a6a0355c0c1aaeda35022dcd576d8f5.png"><em><img style="width:100%;max-width:850px;height:auto" src="63c140f5dbc0f9737c3144831a3d27ac.jpg" alt="File:0332 Cell Cycle With Cyclins and Checkpoints.jpg"></em></div></div>
```

## sh-1794420135631 — fonte 1496161616847

**Text** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
The <b>G<sub>1</sub> checkpoint</b> of the cell cycle is regulated by the <u>tumor suppressors</u> {{c1::<b>p53</b>}} and {{c1::<b>Rb</b>}}
```
Depois:
```html
The <b>G<sub>1</sub> checkpoint</b> of the cell cycle is regulated by the <u>tumor suppressors</u> {{c1::p53}} and {{c1::Rb}}
```

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
<div>AKA <b>restriction point</b></div><br><div>This allows the cell to verify:</div><div>- Should I be going into S phase?</div><div>- Would I be carrying any mutations into S phase?</div><br><div><img alt="File:0332 Cell Cycle With Cyclins and Checkpoints.jpg" src="63c140f5dbc0f9737c3144831a3d27ac.jpg" width="544"><br><i><span style="font-size: 10pt;">Photo credit: <a href="https://commons.wikimedia.org/wiki/File:0332_Cell_Cycle_With_Cyclins_and_Checkpoints.jpg">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0">CC BY 4.0</a>, via Wikimedia Commons</span></i><br></div>
```
Depois:
```html
<div>AKA <b>restriction point</b></div><br><div>This allows the cell to verify:</div><div>- Should I be going into S phase?</div><div>- Would I be carrying any mutations into S phase?</div><br><div><img style="width:100%;max-width:850px;height:auto" alt="File:0332 Cell Cycle With Cyclins and Checkpoints.jpg" src="63c140f5dbc0f9737c3144831a3d27ac.jpg"></div>
```

## sh-1794544517667 — fonte 1517958608575

**Text** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
The <u>tumor suppressor</u> <i>proteins </i>encoded by the <b>CDKN2A</b> <i>gene</i> enforce the<b> G1 → S</b> checkpoint (restriction point) by:<br><br>(1) - Inhibiting <b>CDK</b>{{c1::<b>4</b>::#}}/{{c1::<b>6</b>::#}}<br><br>(2) - Relieving inhibition of {{c2::<b>p53</b>}}
```
Depois:
```html
The <u>tumor suppressor</u> <i>proteins </i>encoded by the <b>CDKN2A</b> <i>gene</i> enforce the<b> G1 → S</b> checkpoint (restriction point) by:<br><br>(1) - Inhibiting <b>CDK</b>{{c1::4::#}}/{{c1::6::#}}<br><br>(2) - Relieving inhibition of {{c2::p53}}
```

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
(1) The <b>p16 </b>protein encoded by CDKN2A inhibits <b>CDK4</b>/<b>6</b><br><br>(2) CDKN2A also encodes the <b>p14arf </b>protein, which inhibits <b>MDM2 </b>(the regulator of p53), allowing for <b>p53 </b>to become active<br><br>CDKN2A gene mutations are implicated in <b>melanoma</b>, <b>dysplastic nevus syndrome</b>, and <b>pancreatic cancer<br><br><img src="edd4ce28ec93c49d2939c863f8c6bef0.webp" height="400"> <img src="63c140f5dbc0f9737c3144831a3d27ac.webp" height="400"></b> <br><i><span style="font-size: 10pt;">Photo credit: <a href="https://commons.wikimedia.org/wiki/File:0332_Cell_Cycle_With_Cyclins_and_Checkpoints.jpg">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0">CC BY 4.0</a>, via Wikimedia Commons</span></i>
```
Depois:
```html
(1) The <b>p16 </b>protein encoded by CDKN2A inhibits <b>CDK4</b>/<b>6</b><br><br>(2) CDKN2A also encodes the <b>p14arf </b>protein, which inhibits <b>MDM2 </b>(the regulator of p53), allowing for <b>p53 </b>to become active<br><br>CDKN2A gene mutations are implicated in <b>melanoma</b>, <b>dysplastic nevus syndrome</b>, and <b>pancreatic cancer<br><br> <img src="63c140f5dbc0f9737c3144831a3d27ac.webp" height="400"></b>
```

## sh-1794844468849 — fonte 1481335552189

**Text** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
<div><div>The <b>t(</b>{{c2::<b>8</b>}}<b>;</b>{{c2::<b>14</b>}}<b>) translocation</b> results in <u>overexpression</u> of {{c1::<b><i>c-myc</i></b>}}, which <b>promotes growth</b>  </div></div>
```
Depois:
```html
The <b>t(</b>{{c2::8}}<b>;</b>{{c2::14}}<b>) translocation</b> results in <u>overexpression</u> of <i>{{c1::c-myc}}</i>, which promotes growth
```

## sh-1794544519092 — fonte 1496162213476

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
<img src="8a6a0355c0c1aaeda35022dcd576d8f5.png" width="271"><img src="76d3addf7edc90802635e45e20878225.webp" width="597"><br><i><span style="font-size: 10pt;">Photo credit: <a href="https://openstax.org/books/biology-2e/pages/10-3-control-of-the-cell-cycle">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></span></i>
```
Depois:
```html
<img src="76d3addf7edc90802635e45e20878225.webp" width="597">
```

## sh-1794420135127 — fonte 1496162245188

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
<div>E2F upregulates:</div><div>- <b>Cyclin A</b> and <b>cyclin E</b> → helps <u>push through the cell cycle</u></div><div>- <b>PCNA</b> → speeds <u>DNA replication</u> and <u>repair</u> by helping attach DNA pol to template DNA</div><div>- <b>Nucleotide synthesis enzymes</b> (thymidine kinase, DHFR, thymidylate synthase)</div><div>- <b>DNA polymerase alpha</b> / <b>delta</b></div><br><img src="8a6a0355c0c1aaeda35022dcd576d8f5.png" width="270"><div><br><em><img alt="File:0332 Cell Cycle With Cyclins and Checkpoints.jpg" src="63c140f5dbc0f9737c3144831a3d27ac.jpg" width="600"></em></div><div><i><span style="font-size: 10pt;">Photo credit: <a href="https://commons.wikimedia.org/wiki/File:0332_Cell_Cycle_With_Cyclins_and_Checkpoints.jpg">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0">CC BY 4.0</a>, via Wikimedia Commons</span></i><br></div>
```
Depois:
```html
<div>E2F upregulates:</div><div>- <b>Cyclin A</b> and <b>cyclin E</b> → helps <u>push through the cell cycle</u></div><div>- <b>PCNA</b> → speeds <u>DNA replication</u> and <u>repair</u> by helping attach DNA pol to template DNA</div><div>- <b>Nucleotide synthesis enzymes</b> (thymidine kinase, DHFR, thymidylate synthase)</div><div>- <b>DNA polymerase alpha</b> / <b>delta</b></div><br><img style="width:100%;max-width:850px;height:auto" src="8a6a0355c0c1aaeda35022dcd576d8f5.png"><div><br><em><img style="width:100%;max-width:850px;height:auto" alt="File:0332 Cell Cycle With Cyclins and Checkpoints.jpg" src="63c140f5dbc0f9737c3144831a3d27ac.jpg"></em></div>
```

## sh-1794544523666 — fonte 1496162289144

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
This means cells will grow in an uncontrolled fashion<br><br><img src="76d3addf7edc90802635e45e20878225.webp" width="672"><div><br><em><img alt="File:0332 Cell Cycle With Cyclins and Checkpoints.jpg" src="63c140f5dbc0f9737c3144831a3d27ac.jpg"></em></div><i style="max-width: 100%; font-family: Arial; font-size: 16px;"><span style="max-width: 100%; font-size: 10pt;"><i style="max-width: 100%;">Photo credit: <a href="https://openstax.org/books/biology-2e/pages/10-3-control-of-the-cell-cycle" style="max-width: 100%;">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0/" style="max-width: 100%;">CC BY 4.0</a><br style="max-width: 100%;"></i><i style="max-width: 100%;">Photo credit: <a href="https://commons.wikimedia.org/wiki/File:0332_Cell_Cycle_With_Cyclins_and_Checkpoints.jpg" style="max-width: 100%;">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0" style="max-width: 100%;">CC BY 4.0</a>, via Wikimedia Commons</i></span></i>
```
Depois:
```html
This means cells will grow in an uncontrolled fashion<br><br><img src="76d3addf7edc90802635e45e20878225.webp" width="672"><div><br><em><img alt="File:0332 Cell Cycle With Cyclins and Checkpoints.jpg" src="63c140f5dbc0f9737c3144831a3d27ac.jpg"></em></div>
```

## sh-1794844458224 — fonte 1496159985409

**Text** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
<b>Proto-oncogenes</b> are essential for cell {{c1::<u>growth</u>}} and {{c2::<u>differentiation</u>}}
```
Depois:
```html
<b>Proto-oncogenes</b> are essential for cell {{c1::growth}} and {{c2::differentiation}}
```

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
<div>Mutations of proto-oncogenes form <b>oncogenes</b> that <u>lead to unregulated cellular growth</u>; those mutations tend to be <b>dominant</b></div><br><div>Categories of <u>proto-oncogenes</u> include:</div><div>- Growth factors</div><div>- Growth factor receptors</div><div>- Signal transducers</div><div>- Nuclear regulators</div><div>- Cell cycle regulators</div><br><div><img src="7cdd4843049075ca5ef3ba4bfdd7839d.jpg" alt="File:Oncogenes illustration.jpg"><br></div><div><span style="font-size: 10pt;"><em>Photo credit: <a href="https://commons.wikimedia.org/wiki/File:Oncogenes_illustration.jpg">Unknown Illustrator</a>, Public domain, via Wikimedia Commons</em></span></div>
```
Depois:
```html
<div>Mutations of proto-oncogenes form <b>oncogenes</b> that <u>lead to unregulated cellular growth</u>; those mutations tend to be <b>dominant</b></div><br><div>Categories of <u>proto-oncogenes</u> include:</div><div>- Growth factors</div><div>- Growth factor receptors</div><div>- Signal transducers</div><div>- Nuclear regulators</div><div>- Cell cycle regulators</div><br><div><img src="7cdd4843049075ca5ef3ba4bfdd7839d.jpg" alt="File:Oncogenes illustration.jpg"><br></div>
```

## sh-1794544522568 — fonte 1496161844947

**Text** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
In response to <b>DNA damage</b>, p53 initially attempts to {{c1::<u>halt</u>}}<u> the cell cycle</u> and <u>facilitates the activity of </u>{{c2::<u>DNA repair</u>}}<u> enzymes</u><br><br><div><i>*Bonus: what does it <u>induce</u> that inhibits the cell cycle?</i></div>
```
Depois:
```html
In response to <b>DNA damage</b>, p53 initially attempts to {{c1::halt}}<u> the cell cycle</u> and <u>facilitates the activity of </u>{{c2::DNA repair}}<u> enzymes</u><br><br><div><i>*Bonus: what does it <u>induce</u> that inhibits the cell cycle?</i></div>
```

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
- *<u>Induces p21</u>, which inhibits CDK complexes important for release of E2F from RB<br><br>- Facilitates NER, BER, mismatch repair, dsDNA repair pathways<br><br><img src="edd4ce28ec93c49d2939c863f8c6bef0.png" width="509"><br><img src="0b0189b1f5388a010e24133eb7e50763.webp"><i><span style="font-size: 10pt;">Photo credit: <a href="https://openstax.org/books/biology-ap-courses/pages/10-4-cancer-and-the-cell-cycle">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></span></i>
```
Depois:
```html
- *<u>Induces p21</u>, which inhibits CDK complexes important for release of E2F from RB<br><br>- Facilitates NER, BER, mismatch repair, dsDNA repair pathways<br><br><img src="edd4ce28ec93c49d2939c863f8c6bef0.png" width="509">
```

## sh-1792117387647 — fonte 1496161914384

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
<img src="0b0189b1f5388a010e24133eb7e50763.webp"><br><i><span style="font-size: 10pt;">Photo credit: <a href="https://openstax.org/books/biology-ap-courses/pages/10-4-cancer-and-the-cell-cycle">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></span></i>
```
Depois:
```html
<img src="0b0189b1f5388a010e24133eb7e50763.webp"><br><br>- This keeps mutated cells from dividing, protecting against cancer
```

## sh-1792117386797 — fonte 1496161930377

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
- This leads to <b>cytochrome C</b> spilling out and initiating apoptosis<br><br>- Additionally, proteins like <b>BAD</b> and <b>BIM</b> sense cellular stress / damage and inhibit BCL-2/BCL-xL while also activating BAX/BAK<br><br><div><img src="960480b81ac40d202919e31f20468c23.webp" width="785"></div><div><i><span style="font-size: 10pt;">Photo credit: <a href="https://www.explorationpub.com/Journals/etat/Article/100217">OpenExploration</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></span></i><br></div>
```
Depois:
```html
- This leads to <b>cytochrome C</b> spilling out and initiating apoptosis<br><br>- Additionally, proteins like <b>BAD</b> and <b>BIM</b> sense cellular stress / damage and inhibit BCL-2/BCL-xL while also activating BAX/BAK<br><br><div><img src="960480b81ac40d202919e31f20468c23.webp" width="785"></div>
```

## sh-1794544523419 — fonte 1496162073167

**Extra** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
e.g., in sporadic endometrial carcinoma, <b>Li-Fraumeni syndrome, etc.</b><br><br><img src="0b0189b1f5388a010e24133eb7e50763.webp" width="661"><br><i><span style="font-size: 10pt;">Photo credit: <a href="https://openstax.org/books/biology-ap-courses/pages/10-4-cancer-and-the-cell-cycle">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></span></i>
```
Depois:
```html

```

## sh-1795138022968 — fonte 1517957951509

**Text** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
<div>The<b> APC</b> tumor suppressor regulates the <b>Wnt signaling pathway</b> by destroying {{c1::<b>β</b>-<b>catenin</b>}} in the <u>absence</u> of a Wnt receptor-ligand interaction</div>
```
Depois:
```html
<div>The<b> APC</b> tumor suppressor regulates the <b>Wnt signaling pathway</b> by destroying {{c1::β-catenin}} in the <u>absence</u> of a Wnt receptor-ligand interaction</div>
```

## sh-1794420132781 — fonte 1517957746836

**Text** — diferença herdada da cópia NEBLI já instalada na aula de origem; esta corrida não altera campo nenhum dela, só associa a nota a esta aula por tags

Antes:
```html
A(n) {{c1::<b>loss</b>}} <b>of function</b> mutation to a tumor suppressor gene <u>increases</u> the risk of cancer
```
Depois:
```html
A(n) {{c1::loss}} <b>of function</b> mutation to a tumor suppressor gene <u>increases</u> the risk of cancer
```
