# Relatório AnKing

Comparação com a fonte capturada no build. IDs de origem preservados.

## rpe-ag-livre — fonte 1554266343042

**Extra** — figura com crédito embaixo trocada por uma linha de texto (MEMORY §5)

Antes:
```html
<div><img src="29eae8f1506c22b306bf6fe45cc5815a.png"></div><span style="font-size: 10pt;"><i>Photo Credit: <a href="https://commons.wikimedia.org/wiki/File:Lipolysis_Mechanism.png">MHarberson</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0">CC BY-SA 4.0</a>, via Wikimedia Commons<br></i></span>
<br><div><a href="https://www.khanacademy.org/test-prep/mcat/biomolecules/fat-and-protein-metabolism/v/fatty-acid-synthesis-part-i">Khan Academy Link</a><br></div>
```
Depois:
```html
Free fatty acids travel bound to albumin.
```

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

## rpe-tag-reserva — fonte 1554265570354

**Text** — formatação tirada de dentro da lacuna (MODELOS C1); sentido igual

Antes:
```html
{{c1::Triacylglycerols}} are the {{c2::<b>storage</b>}}<b>&nbsp;form&nbsp;of fatty acids</b>.
```
Depois:
```html
{{c1::Triacylglycerols}} are the {{c2::storage}} form of <b>fatty acids</b>.
```

**Extra** — limpeza do build (crédito/link); conteúdo igual

Antes:
```html
<div>Also known as&nbsp;<u>triglycerides</u><br></div><br><div><i>When energy is needed:&nbsp;</i></div><div>Fatty acids are hydrolyzed and can undergo beta-oxidation to produce acetyl-CoA.&nbsp;</div><div>Glycerol backbone is metabolized to produce DHAP which can continue through glycolysis and produce acetyl-CoA.</div><br><div><img src="91fb5dfff223d5415c4cb55595ca6912.png"></div><span style="font-size: 10pt;"><i>Photo Credit: <a href="https://commons.wikimedia.org/wiki/File:Triglyceride-with-oleic-acid.gif">Bermoda.hossein.m</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0">CC BY-SA 4.0</a>, via Wikimedia Commons</i></span>
<br><br><div><a href="https://www.khanacademy.org/science/biology/macromolecules/lipids/v/molecular-structure-of-triglycerides-fats">Khan Academy Link</a></div>
```
Depois:
```html
<div>Also known as&nbsp;<u>triglycerides</u><br></div><br><div><i>When energy is needed:&nbsp;</i></div><div>Fatty acids are hydrolyzed and can undergo beta-oxidation to produce acetyl-CoA.&nbsp;</div><div>Glycerol backbone is metabolized to produce DHAP which can continue through glycolysis and produce acetyl-CoA.</div><br><div><img src="91fb5dfff223d5415c4cb55595ca6912.png"></div>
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

## rpe-tag-apolar — fonte 1475896642626

**Text** — pergunta “polar or non-polar?” (alternativa na frente) virou frase com o porquê (MODELOS B3, B5); sentido igual

Antes:
```html
<div><div>Are <u>triglycerides</u> polar or non-polar?</div><br><div>{{c1::Non-polar}}</div></div>
```
Depois:
```html
<b>Triglycerides</b> hide the polar groups of glycerol and fatty acids in ester bonds, so they are {{c1::nonpolar}}
```

## rpe-gpl-tag — fonte 1556476401025

**Text** — lacuna longa reduzida a “phosphate” (MODELOS B4); sentido igual

Antes:
```html
{{c1::Glycerophospholipids}} are the same as {{c2::<b>triacylglycerols</b>}}&nbsp;except {{c3::one of the fatty acids is replaced with a&nbsp;phosphate group}}.
```
Depois:
```html
{{c1::Glycerophospholipids}} are the same as {{c2::triacylglycerols}}&nbsp;except that one fatty acid is replaced with a {{c3::phosphate}} group.
```

**Extra** — figura com crédito embaixo trocada por uma linha de texto (MEMORY §5)

Antes:
```html
<div><img src="f4d2e274f3dd3da8e4359bc031884f34.jpg"><br><span style="font-size: 10pt;"><em>Photo credit:&nbsp;<a href="https://commons.wikimedia.org/wiki/File:Lipids.svg">CraigClark</a>, Public domain, via Wikimedia Commons</em></span></div>
```
Depois:
```html
The phosphate head makes it amphipathic, unlike the neutral triacylglycerol.
```

## rpe-esfingosina — fonte 1554250414297

**Extra** — figura de largura fixa (421 px) e lista longa trocadas por uma linha da própria nota (MEMORY §5)

Antes:
```html
<div><i>Protect the cell surface</i> against harmful environmental factors<br></div><br><div>Many (but not all)&nbsp;sphingolipids are also phospholipids with a&nbsp;phosphodiester bond. These are&nbsp;<u style="">sphingophospholipids</u></div><div><img src="ea5b70624b2786dec44bc66ca5929494.png" width="421"></div><span style="font-size: 10pt;"><i>Photo Credit: <a href="https://commons.wikimedia.org/wiki/File:Sphingolipids_general_structures.png">LHcheM</a> (remixed), <a href="https://creativecommons.org/licenses/by-sa/3.0">CC BY-SA 3.0</a>, via Wikimedia Commons<br></i></span>
<br><div><div><a href="https://www.khanacademy.org/test-prep/mcat/chemical-processes/nucleic-acids-lipids-and-carbohydrates/v/lipids-structure-in-cell-membranes">Khan Academy Link</a><br></div></div>
```
Depois:
```html
Many sphingolipids are also phospholipids, joined to their head by a phosphodiester bond.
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

## rpe-glicoesfingo — fonte 1554251037722

**Extra** — figura de 206 px, ilegível no celular, e crédito retirados; ficou o exemplo do cerebrosídeo (MEMORY §5)

Antes:
```html
<div><u>Example</u>: <i>Cerebroside</i>, which contains 1 sugar group.<br></div><br><div><u>Cerebroside Structure:</u></div><img src="0499d9aa79d927cd13d23e81516e438f.jpg" width="206"><br><span style="font-size: 10pt;"><i>Photo Credit: <a href="https://commons.wikimedia.org/wiki/File:Sphingolipids_general_structures.png">LHcheM</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0">CC BY-SA 3.0</a>, via Wikimedia Commons</i></span><br><br><div><a href="https://youtu.be/c_RTc7aSFp4">Khan Academy Link</a></div>
```
Depois:
```html
Example: a cerebroside, which carries one sugar.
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

## sh-1794524859996 — fonte 1554249649148

**Text** — nota NEBLI viva de outra aula; esta corrida não a altera

Antes:
```html
{{c1::Glycerophospholipids}} are {{c2::phospholipids}} that contain a {{c2::<u>glycerol</u>}}<u>&nbsp;backbone</u>.
```
Depois:
```html
{{c1::Glycerophospholipids}} are {{c2::phospholipids}} that contain a {{c2::glycerol}}<u>&nbsp;backbone</u>.
```

**Extra** — nota NEBLI viva de outra aula; esta corrida não a altera

Antes:
```html
<div>Make up the <i>cell membrane</i></div><img src="1576b18d47bc7b95bafd0c171b23bce4.jpeg" width="681"><br><span style="font-size: 10pt;"><i>Photo Credit: <a href="http://creativecommons.org/licenses/by-sa/3.0/" title="Creative Commons Attribution-Share Alike 3.0">CC BY-SA 3.0</a>, <a href="https://commons.wikimedia.org/w/index.php?curid=822485">Link</a><br></i></span><i>
<br><div><a href="https://www.khanacademy.org/test-prep/mcat/chemical-processes/nucleic-acids-lipids-and-carbohydrates/v/lipids-structure-in-cell-membranes">Khan Academy Link</a><br></div></i>
```
Depois:
```html
<div>Make up the <i>cell membrane</i></div><img src="1576b18d47bc7b95bafd0c171b23bce4.jpeg" width="681"><br><br>Glycerol carries two fatty acid tails and a phosphate linked to an alcohol such as choline.<br>Tails have 14 to 24 carbons, usually one saturated and one with a cis double bond.
```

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
