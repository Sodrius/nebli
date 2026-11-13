# Relatório AnKing

Comparação com a fonte capturada no build. IDs de origem preservados.

## nomenclatura — fonte 1475896613407

**Text** — sublinhado tirado de dentro da lacuna (MODELOS C1); sentido igual

Antes:
```html
<div><div><u>Fatty Acid Nomenclature</u>: </div><br><div><b>C18:2 (9,12)</b> is a(n) {{c1::18}}-carbon fatty acid with {{c1::<u>two</u>}} double bonds </div></div>
```
Depois:
```html
<div><div><u>Fatty Acid Nomenclature</u>: </div><br><div><b>C18:2 (9,12)</b> is a(n) {{c1::18}}-carbon fatty acid with {{c1::two}} double bonds </div></div>
```

## essenciais — fonte 1475896598992

**Text** — pergunta virou frase com lacunas de uma palavra cada (MODELOS B4: lacuna longa); sentido igual

Antes:
```html
<div><div>What <u>two</u> <b>fatty acids</b> are <i>essential</i> in humans?</div><br><div>{{c1::Linoleic acid (omega-6) and linolenic acid (omega-3)}}</div></div>
```
Depois:
```html
<div><div>The two <b>fatty acids</b> <i>essential</i> in humans are {{c1::linoleic}} acid (omega-6) and {{c1::linolenic}} acid (omega-3)</div></div>
```

## cis-natural — fonte 1475896621858

**Text** — itálico tirado da lacuna e dica de alternativa “cis or trans” removida (MODELOS C1, B5); sentido igual

Antes:
```html
<div>In <i>naturally</i> occurring <u>fatty acids</u>, <b>double bonds </b>are in the {{c1::<i>cis</i>::cis or trans}} configuration</div>
```
Depois:
```html
<div>In <i>naturally</i> occurring <u>fatty acids</u>, <b>double bonds</b> are in the {{c1::cis}} configuration</div>
```

## trans-fluidez — fonte 1475896627341

**Text** — itálico tirado da lacuna e dica de alternativa removida (MODELOS C1, B5); sentido igual

Antes:
```html
<div>When membrane phospholipids are in the {{c1::<i>trans</i>::cis or trans}} configuration, they cause <u>decreased</u><b> membrane fluidity</b></div>
```
Depois:
```html
<div>When membrane phospholipids are in the {{c1::trans}} configuration, they cause <u>decreased</u> <b>membrane fluidity</b></div>
```

## ester — fonte 1475896650810

**Extra** — crédito da foto (Wikimedia) tirado de baixo da imagem e largura responsiva (MEMORY §5); figura igual

Antes:
```html
<img src="688dbbd7eb18cd48c138052a6df40d54.webp"><br><i><span style="font-size: 10pt;">Photo credit: <a href="https://commons.wikimedia.org/wiki/File:Fat_triglyceride_shorthand_formula.PNG">Wolfgang Schaefer</a>, Public domain, via Wikimedia Commons</span></i>
```
Depois:
```html
<img src="688dbbd7eb18cd48c138052a6df40d54.webp" style="width:100%;max-width:700px;height:auto">
```

## cerebrosideo — fonte 1476154217912

**Text** — negrito tirado de dentro da lacuna (MODELOS C1); sentido igual

Antes:
```html
<div>A <b>ceramide</b> attached to a <b>sugar</b> (e.g., glucose, galactose, etc.) is known as a(n) {{c1::<b>cerebroside</b>}}</div>
```
Depois:
```html
<div>A <b>ceramide</b> attached to a <b>sugar</b> (e.g., glucose, galactose) is known as a(n) {{c1::cerebroside}}</div>
```

**Extra** — quebra de linha final removida pela limpeza do build; conteúdo igual

Antes:
```html
<div>Synthesis of sphingolipids<br></div><br>- Sphingosine + fatty acyl-CoA → ceramide<br>- Ceramide + phosphatidylcholine → sphingomyelin<br>- <u><b>Ceramide + galactose or glucose → cerebroside</b></u><br>- Ceramide + sugar chains → ganglioside<br><br><img src="239e19e4b06901ca8e3eb0eac5326b75.webp" width="997"><br>
```
Depois:
```html
<div>Synthesis of sphingolipids<br></div><br>- Sphingosine + fatty acyl-CoA → ceramide<br>- Ceramide + phosphatidylcholine → sphingomyelin<br>- <u><b>Ceramide + galactose or glucose → cerebroside</b></u><br>- Ceramide + sugar chains → ganglioside<br><br><img src="239e19e4b06901ca8e3eb0eac5326b75.webp" width="997">
```

## tay-sachs — fonte 1476154248876

**Text** — formatação tirada de dentro das lacunas (MODELOS C1); sentido igual

Antes:
```html
<div>The enzyme {{c1::<b><i>hexosaminidase A</i></b>}} is <u>deficient</u> in {{c2::<b>Tay-Sachs</b>}} <b>disease</b></div>
```
Depois:
```html
<div>The enzyme {{c1::hexosaminidase A}} is <u>deficient</u> in {{c2::Tay-Sachs}} <b>disease</b></div>
```

## colesterol-precursor — fonte 1475982717457

**Extra** — figura de 326 px fixos ilegível no celular e crédito embaixo retirados (MEMORY §5); linha da lâmina 38 no lugar

Antes:
```html
<img src="40f34b59b0af31eefc0e9f710643631e.jpg" width="326"> <br><span style="font-size: 10pt;"><em>Photo credit: Tracey TJ, Steyn FJ, Wolvetang EJ and Ngo ST (2018) Neuronal Lipid Metabolism: Multiple Pathways Driving Functional Outcomes in Health and Disease. Front. Mol. Neurosci. 11:10. doi: <a href="https://doi.org/10.3389/fnmol.2018.00010">10.3389/fnmol.2018.00010</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>
</em></span>
```
Depois:
```html
Cholesterol also supplies membranes, and it is esterified for storage or export.
```

## colesterol-ester — fonte 1475966480122

Sem alteração nos campos de conteúdo.

## sh-1794524860392 — fonte 1476154238256

**Text** — nota NEBLI viva de outra aula; esta corrida não a altera

Antes:
```html
<div>A <b>ceramide</b> attached to <u>phosphate</u> and <u>choline</u> is a(n) {{c1::<b>sphingomyelin</b>}}</div>
```
Depois:
```html
<div>A <b>ceramide</b> attached to <u>phosphate</u> and <u>choline</u> is a(n) {{c1::sphingomyelin}}</div>
```

**Extra** — nota NEBLI viva de outra aula; esta corrida não a altera

Antes:
```html
<div>Synthesis of Sphingolipids<br></div><br>- Sphingosine + fatty acyl-CoA → Ceramide<br>- <u><b>Ceramide + phosphatidylcholine → Sphingomyelin</b></u><br>- Ceramide + galactose or glucose → Cerebroside<br>- Ceramide + sugar chains → Ganglioside<br><br><img src="239e19e4b06901ca8e3eb0eac5326b75.webp" width="997"><br>
```
Depois:
```html
<div>Synthesis of Sphingolipids<br></div><br>- Sphingosine + fatty acyl-CoA → Ceramide<br>- <u><b>Ceramide + phosphatidylcholine → Sphingomyelin</b></u><br>- Ceramide + galactose or glucose → Cerebroside<br>- Ceramide + sugar chains → Ganglioside<br><br><img src="239e19e4b06901ca8e3eb0eac5326b75.webp" width="997">
```

## sh-1794524860987 — fonte 1554251620923

**Text** — nota NEBLI viva de outra aula; esta corrida não a altera

Antes:
```html
A/an {{c1::ganglioside}} is a molecule composed of a {{c2::glycosphingolipid}}&nbsp;with {{c2::one or more <i>sialic acids</i>}}&nbsp;linked on the sugar chain.
```
Depois:
```html
A/an {{c1::ganglioside}} is a molecule composed of a {{c2::glycosphingolipid}}&nbsp;with one or more {{c2::sialic acids}}&nbsp;linked on the sugar chain.
```

**Extra** — nota NEBLI viva de outra aula; esta corrida não a altera

Antes:
```html
<div>A component of the cell membrane that <b>modulates cell signal transduction</b> events, and appears to concentrate in <b>lipid rafts</b></div><div><br><div><img src="690e45ebe762df179b7e010c734116cd.png" width="577"><br></div><span style="font-size: 10pt;"><i>Photo Credit: <a href="https://commons.wikimedia.org/wiki/File:Structure_of_GM1,_GM2,_GM3.png">LHcheM</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0">CC BY-SA 3.0</a>, via Wikimedia Commons</i></span><br></div><br><div><a href="https://www.youtube.com/watch?v=-nWO63QvayI">YouTube Link</a></div>
```
Depois:
```html
<div>A component of the cell membrane that <b>modulates cell signal transduction</b> events, and appears to concentrate in <b>lipid rafts</b></div><div><br><div><img src="690e45ebe762df179b7e010c734116cd.png" width="577"><br></div><br><br>The ganglioside GM1 on intestinal cells is the receptor that cholera toxin binds.</div>
```

## sh-1794524862638 — fonte 1556428875225

**Extra** — nota NEBLI viva de outra aula; esta corrida não a altera

Antes:
```html
<div>It explains various observations regarding the structure of functional cell membranes</div><br>The cell membrane is fluid, and nonphospholipid components can migrate from side to side (laterally)<br><br><div><img src="e7cf6d93c282c0fafbbb79b04be9a359.jpg"><br><span style="font-size: 10pt;"><em>Photo credit:&nbsp;<a href="https://commons.wikimedia.org/wiki/File:Cell_membrane_detailed_diagram_en.svg">LadyofHats</a>, Public domain, via Wikimedia Commons</em></span></div>
```
Depois:
```html
<div>It explains various observations regarding the structure of functional cell membranes</div><br>The cell membrane is fluid, and nonphospholipid components can migrate from side to side (laterally)<br><br><div><img src="e7cf6d93c282c0fafbbb79b04be9a359.jpg"><br><br>Fluid: molecules move in the plane.<br>Mosaic: different components lie side by side.</div>
```
