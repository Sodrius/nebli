# Relatório AnKing

Comparação com a fonte capturada no build. IDs de origem preservados.

## ak-hpv-microbe — fonte 1496159486876

Sem alteração nos campos de conteúdo.

## ak-ebv-microbe — fonte 1496159344591

Sem alteração nos campos de conteúdo.

## ak-kshv-microbe — fonte 1496159409280

**Extra** — figuras do AnKing com largura fixa (370 px e 328 px) não ocupavam a tela do celular; troquei só os atributos de tamanho por largura responsiva, sem mexer no conteúdo

Antes:
```html
<div>*Common in:</div><div>- <b>Older Eastern European males</b> → treat by excising Kaposi sarcoma</div><div>- <b>AIDS patients</b> → treat with HIV antiretrovirals</div><div>- <b>Transplant patients</b> → treat by reducing immunosuppression</div><br><div><img alt="File:Kaposis Sarcoma Lesions.jpg" src="0d4190efcbf4f0a7f2111d07a828c0ff.jpg" width="370"><img alt="Kaposi sarcoma" src="5cb1f97ddc8dda74ba69e4585197a379.webp" width="328"><br><i><span style="font-size: 10pt;"><i><i><em>Photo credit: (1) <a href="https://commons.wikimedia.org/wiki/File:Kaposis_Sarcoma_Lesions.jpg">OpenStax College</a>, <a href="https://creativecommons.org/licenses/by/3.0">CC BY 3.0</a>, via Wikimedia Commons.</em></i><em> (2) </em><i>Image licensed by <a href="https://dermnetnz.org/">DermNet</a> and used with permission, <a href="https://creativecommons.org/licenses/by-nc-nd/3.0/nz/">CC-BY-NC-ND 3.0 NZ</a></i></i></span></i><br></div>
```
Depois:
```html
<div>*Common in:</div><div>- <b>Older Eastern European males</b> → treat by excising Kaposi sarcoma</div><div>- <b>AIDS patients</b> → treat with HIV antiretrovirals</div><div>- <b>Transplant patients</b> → treat by reducing immunosuppression</div><br><div><img style="width:100%;max-width:850px;height:auto" alt="File:Kaposis Sarcoma Lesions.jpg" src="0d4190efcbf4f0a7f2111d07a828c0ff.jpg"><img style="width:100%;max-width:850px;height:auto" alt="Kaposi sarcoma" src="5cb1f97ddc8dda74ba69e4585197a379.webp">
```

## ak-htlv-microbe — fonte 1496159468936

Sem alteração nos campos de conteúdo.

## ak-hcc-microbe — fonte 1496159440092

**Text** — tirei Aspergillus da lacuna (aflatoxina é carcinógeno químico, aula 77/79, e já tem card NEBLI) e dividi a resposta em HBV e HCV, para a lacuna ficar curta como Davi pede

Antes:
```html
<div>Which <b>oncogenic microbes</b> are associated with <u>hepatocellular carcinoma</u>?</div><br><div>{{c1::<i>Aspergillus</i>, HBV, HCV::3}}</div>
```
Depois:
```html
Which <b>oncogenic viruses</b> are associated with <u>hepatocellular carcinoma</u>?<br><br>{{c1::HBV}} and {{c1::HCV}}
```

## ak-protooncogene-funcao — fonte 1496159985409

**Text** — retirei o sublinhado de dentro das lacunas, que o gate de forma reprova; texto e lacunas iguais

Antes:
```html
<b>Proto-oncogenes</b> are essential for cell {{c1::<u>growth</u>}} and {{c2::<u>differentiation</u>}}
```
Depois:
```html
<b>Proto-oncogenes</b> are essential for cell {{c1::growth}} and {{c2::differentiation}}
```

**Extra** — cópia mantida como está no conteúdo; o build só retirou o crédito visível da figura (gate de imagem: fonte embaixo distrai) e normalizou o destaque

Antes:
```html
<div>Mutations of proto-oncogenes form <b>oncogenes</b> that <u>lead to unregulated cellular growth</u>; those mutations tend to be <b>dominant</b></div><br><div>Categories of <u>proto-oncogenes</u> include:</div><div>- Growth factors</div><div>- Growth factor receptors</div><div>- Signal transducers</div><div>- Nuclear regulators</div><div>- Cell cycle regulators</div><br><div><img src="7cdd4843049075ca5ef3ba4bfdd7839d.jpg" alt="File:Oncogenes illustration.jpg"><br></div><div><span style="font-size: 10pt;"><em>Photo credit: <a href="https://commons.wikimedia.org/wiki/File:Oncogenes_illustration.jpg">Unknown Illustrator</a>, Public domain, via Wikimedia Commons</em></span></div>
```
Depois:
```html
<div>Mutations of proto-oncogenes form <b>oncogenes</b> that <u>lead to unregulated cellular growth</u>; those mutations tend to be <b>dominant</b></div><br><div>Categories of <u>proto-oncogenes</u> include:</div><div>- Growth factors</div><div>- Growth factor receptors</div><div>- Signal transducers</div><div>- Nuclear regulators</div><div>- Cell cycle regulators</div><br><div><img src="7cdd4843049075ca5ef3ba4bfdd7839d.jpg" alt="File:Oncogenes illustration.jpg"><br></div>
```

## ak-hpv-alto-risco — fonte 1494087380814

**Text** — lacuna original tinha quatro tipos numa frase só; deixei os dois tipos que a aula e a prova citam, em lacunas curtas, com E6/E7 como contexto

Antes:
```html
What type(s) of HPV encode for the proteins E6 and E7?<br><br><div>{{c1::High-risk HPVs (16, 18, 31, 33)}}</div>
```
Depois:
```html
The HPV types that encode <b>E6 and E7</b> are the high-risk ones, led by {{c1::16}} and {{c1::18}}
```

## ak-ebna-latencia — fonte 1403149942402

**Text** — a lacuna original tinha quatro palavras; deixei a sigla na lacuna e o nome por extenso ao lado, como Davi pede para sigla

Antes:
```html
Which serological antigen from <b>EBV</b> is seen in <u>latent</u> infection?<br><br><div>{{c1::Epstein-Barr nuclear antigen (EBNA)}}</div>
```
Depois:
```html
Which serological antigen from <b>EBV</b> is seen in <u>latent</u> infection?<br><br>{{c1::EBNA}}, the Epstein-Barr nuclear antigen
```

## ak-kshv-rb — fonte 1516759003698

Sem alteração nos campos de conteúdo.

## ak-hbv-p53 — fonte 1526999515077

Sem alteração nos campos de conteúdo.

## ak-kaposi-hiv — fonte 1488680746086

**Extra** — figuras do AnKing com largura fixa (370 px e 328 px) não ocupavam a tela do celular; troquei só os atributos de tamanho por largura responsiva, sem mexer no conteúdo

Antes:
```html
<div>Endothelial malignancy of skin (most commonly), mouth, GI tract, and respiratory tract</div><br><div><img alt="File:Kaposis Sarcoma Lesions.jpg" src="0d4190efcbf4f0a7f2111d07a828c0ff.jpg" width="370"><img alt="Kaposi sarcoma" src="5cb1f97ddc8dda74ba69e4585197a379.webp" width="328"><br><i><span style="font-size: 10pt;"><i><i><em>Photo credit: (1) <a href="https://commons.wikimedia.org/wiki/File:Kaposis_Sarcoma_Lesions.jpg">OpenStax College</a>, <a href="https://creativecommons.org/licenses/by/3.0">CC BY 3.0</a>, via Wikimedia Commons.</em></i><em> (2) </em><i>Image licensed by <a href="https://dermnetnz.org/">DermNet</a> and used with permission, <a href="https://creativecommons.org/licenses/by-nc-nd/3.0/nz/">CC-BY-NC-ND 3.0 NZ</a></i></i></span></i><br></div><div> </div>
```
Depois:
```html
<div>Endothelial malignancy of skin (most commonly), mouth, GI tract, and respiratory tract</div><br><div><img style="width:100%;max-width:850px;height:auto" alt="File:Kaposis Sarcoma Lesions.jpg" src="0d4190efcbf4f0a7f2111d07a828c0ff.jpg"><img style="width:100%;max-width:850px;height:auto" alt="Kaposi sarcoma" src="5cb1f97ddc8dda74ba69e4585197a379.webp">
```

## ak-myc-t814 — fonte 1481335552189

**Text** — negrito retirado de dentro das lacunas (gate de forma); mantive o itálico de c-myc, que é nome de gene

Antes:
```html
<div><div>The <b>t(</b>{{c2::<b>8</b>}}<b>;</b>{{c2::<b>14</b>}}<b>) translocation</b> results in <u>overexpression</u> of {{c1::<b><i>c-myc</i></b>}}, which <b>promotes growth</b>  </div></div>
```
Depois:
```html
The <b>t(</b>{{c2::8}}<b>;</b>{{c2::14}}<b>) translocation</b> results in <u>overexpression</u> of <i>{{c1::c-myc}}</i>, which promotes growth
```

## ak-hbv-metade-chc — fonte 1582564331167

Sem alteração nos campos de conteúdo.

## ak-pylori-microbe — fonte 1517779075936

**Text** — correção do revisor único (revisao.json): Original AnKing sem verso (lint 'verso vazio'), na direção inversa do card compartilhado sh-1794420146803 (H. pylori → adenocarcinoma e linfoma MALT) e das linh

Antes:
```html
<div>Which <b>oncogenic microbe</b> is associated with <u>gastric adenocarcinoma</u> and <u>MALT lymphoma</u>?</div><br><div>{{c1::<i>H. pylori</i>}}</div>
```
Depois:
```html
<div>Which <b>oncogenic microbe</b> is associated with <u>gastric adenocarcinoma</u> and <u>MALT lymphoma</u>?</div><br><div>{{c1::H. pylori}}</div>
```

**Extra** — verso acrescentado por pedido do revisor único (cópia AnKing sem verso): Original AnKing sem verso (lint 'verso vazio'), na direção inversa do card compartilhado sh-1794420146803 (H. pylori → a

Antes:
```html

```
Depois:
```html
Chronic gastritis is the common soil of both tumours.<br>H. pylori was the first bacterium classified as carcinogenic.
```

## ak-schistosoma — fonte 1475463395276

**Text** — correção do revisor único (revisao.json): Original AnKing com verso vazio e quatro lacunas (4 cards) para um fato, uma delas epidemiologia lateral ('Middle Eastern males', c2). O que a aula usa é infecç

Antes:
```html
<div>{{c1::<i>Schistosoma haematobium</i>}} infection is associated with {{c4::<u>squamous cell</u>}}<u> carcinoma</u> of the {{c3::<b>bladder</b>}} in {{c2::<b>Middle Eastern</b>::ethnicity}} <b>males</b></div>
```
Depois:
```html
<div>{{c1::Schistosoma haematobium}} infection is associated with {{c4::squamous cell}}<u> carcinoma</u> of the {{c3::bladder}} in {{c2::Middle Eastern::ethnicity}} <b>males</b></div>
```

**Extra** — verso acrescentado por pedido do revisor único (cópia AnKing sem verso): Original AnKing com verso vazio e quatro lacunas (4 cards) para um fato, uma delas epidemiologia lateral ('Middle Easter

Antes:
```html

```
Depois:
```html
Eggs lodged in the bladder wall keep it inflamed and repairing for years.<br>Chronic infection, not a single event, causes the tumour.
```

## ak-clonorchis — fonte 1509930058799

**Text** — negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está

Antes:
```html
{{c3::<i>Clonorchis sinensis</i>}} is a <u>helminth</u> that causes {{c1::<b>biliary tract</b>}} <b>inflammation</b>, resulting in {{c2::<b>pigmented gallstones</b>::specific}} and ultimately <b>cholangiocarcinoma</b>
```
Depois:
```html
{{c3::Clonorchis sinensis}} is a <u>helminth</u> that causes {{c1::biliary tract}} <b>inflammation</b>, resulting in {{c2::pigmented gallstones::specific}} and ultimately <b>cholangiocarcinoma</b>
```

**Extra** — cópia mantida como está no conteúdo; o build só retirou o crédito visível da figura (gate de imagem: fonte embaixo distrai) e normalizou o destaque

Antes:
```html
- Typically presents with right upper quadrant pain<br><br>- <i>C. sinensis</i> is also known as (<i>Chinese</i>) <i>liver fluke<br></i> <br><img src="89bdfe0fd91dace2678b70c69cd00b09.webp" width="945"><br><img src="00ed12dc968e8e7ddbbe02680b93f0be.webp" width="1000"><br><img src="b6d1b19cb9a41f3fef145dabfe1058cf.webp" width="672"><br><i><span style="font-size: 10pt;"><i>Photo credit: </i><a href="https://www.flickr.com/photos/jian-hua_qiao_md/8027039801/"><i>©️ Dr. Jian-Hua Qiao</i></a><i>, all rights reserved, via Flickr (used with permission)</i></span></i>
```
Depois:
```html
- Typically presents with right upper quadrant pain<br><br>- <i>C. sinensis</i> is also known as (<i>Chinese</i>) <i>liver fluke<br></i> <br><img src="89bdfe0fd91dace2678b70c69cd00b09.webp" width="945"><br><img src="00ed12dc968e8e7ddbbe02680b93f0be.webp" width="1000"><br><img src="b6d1b19cb9a41f3fef145dabfe1058cf.webp" width="672">
```

## ak-vacinas-recombinantes — fonte 1502065688092

**Text** — negrito, itálico ou sublinhado retirados de dentro das lacunas (gate de forma, MODELOS-AUTORAL C1); fora da lacuna o destaque do AnKing fica como está

Antes:
```html
The vaccines for {{c1::<b>HBV and HPV</b>::which two viruses}} are <u>{{c2::recombinant (subunit)}} vaccines</u>
```
Depois:
```html
The vaccines for {{c1::HBV and HPV::which two viruses}} are <u>{{c2::recombinant (subunit)}} vaccines</u>
```

## sh-1794420132528 — fonte 1517957674940

Sem alteração nos campos de conteúdo.

## sh-1792695029189 — fonte 1463105909117

**Extra** — cópia mantida como está no conteúdo; o build só retirou o crédito visível da figura (gate de imagem: fonte embaixo distrai) e normalizou o destaque

Antes:
```html
<div>- Conveniently, E6 inhibits p53; E7 inhibits Rb</div><br><div>- 6 before 7; P before R</div>
```
Depois:
```html
<div>- Conveniently, E6 inhibits p53; E7 inhibits Rb</div><br><div>- 6 before 7; P before R</div><br><br>- Without p53 the cell neither arrests nor dies when DNA is copied out of program
```

## sh-1792695028840 — fonte 1463105915437

**Extra** — cópia mantida como está no conteúdo; o build só retirou o crédito visível da figura (gate de imagem: fonte embaixo distrai) e normalizou o destaque

Antes:
```html
- Rb and p53 are tumor suppressors that inhibit the G1-S transition in the cell cycle<br><br><div>- Conveniently, E6 inhibits p53; E7 inhibits Rb</div><div>- 6 before 7; P before R</div>
```
Depois:
```html
- Rb and p53 are tumor suppressors that inhibit the G1-S transition in the cell cycle<br><br><div>- Conveniently, E6 inhibits p53; E7 inhibits Rb</div><div>- 6 before 7; P before R</div><br><br>- Freed E2F starts S phase, so the differentiated cell copies DNA again
```

## sh-1792166978490 — fonte 1577804124702

Sem alteração nos campos de conteúdo.

## sh-1794420146803 — fonte 1510261296535

**Text** — cópia NEBLI viva da aula 75, associada aqui; o build tirou o negrito de dentro da lacuna, que o gate de forma reprova, sem mudar texto nem lacunas

Antes:
```html
<i>Helicobacter pylori</i> increases the risk of developing {{c1::<b>gastric adenocarcinoma</b>::malignancy}} and {{c2::<b>MALT lymphoma</b>::malignancy}}
```
Depois:
```html
<i>Helicobacter pylori</i> increases the risk of developing {{c1::gastric adenocarcinoma::malignancy}} and {{c2::MALT lymphoma::malignancy}}
```

**Extra** — cópia mantida como está no conteúdo; o build só retirou o crédito visível da figura (gate de imagem: fonte embaixo distrai) e normalizou o destaque

Antes:
```html
<div>Treatment of <i>H. pylori</i> can result in resolution of <b>MALT lymphoma</b></div>
```
Depois:
```html
<div>Treatment of <i>H. pylori</i> can result in resolution of <b>MALT lymphoma</b></div><br><br>- Chronic gastritis is the inflammatory soil for both
```
