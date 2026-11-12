# Relatório AnKing

Comparação com a fonte capturada no build. IDs de origem preservados.

## ak-ordem1-curva — fonte 1490066239613

**Extra** — acrescentada a curva real da lâmina 3 (item visual da aula, MODELOS C5); texto do AnKing intacto

Antes:
```html

```
Depois:
```html
<img src="u19fc02-l3.png" style="width:100%;max-width:850px;height:auto">
```

## ak-tiopental-redist — fonte 1484778178394

Sem alteração nos campos de conteúdo.

## ak-peg — fonte 1497439509366

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
<div><div>PEGylation of <b>interferons</b> allows what pharmacological property to be extended?</div></div><br><div>{{c1::<b>Half-life</b>}}</div>
```
Depois:
```html
<div><div>PEGylation of <b>interferons</b> allows what pharmacological property to be extended?</div></div><br><div>{{c1::Half-life}}</div>
```

**Extra** — acrescentada uma linha com o porquê ensinado na lâmina 23 (nuvem de hidratação reduz filtração e proteólise)

Antes:
```html
Thus warranting less frequent dosing
```
Depois:
```html
Thus warranting less frequent dosing<br><br>The PEG cloud of water slows renal filtration and proteolysis, lowering clearance.
```

## ak-vd-def — fonte 1490061652098

**Text** — lacuna reduzida a 'Volume of distribution' (sigla fora) e negrito só no fragmento que discrimina; mesma pergunta

Antes:
```html
What <u>pharmacokinetic term</u> describes the theoretical <b>volume occupied by <i>total</i> amount of drug in the body</b> relative to its <b>plasma concentration</b>? <br><br><div>{{c1::Volume of distribution (V<sub>d</sub>)}}</div>
```
Depois:
```html
What <u>pharmacokinetic term</u> describes the theoretical volume occupied by the <b>total amount of drug</b> relative to its plasma concentration?<br><br>{{c1::Volume of distribution}} (V<sub>d</sub>)
```

**Extra** — acrescentada a figura da lâmina 38 (Vd de fármacos de 1 a 100 000 L), item visual da aula

Antes:
```html

```
Depois:
```html
<img src="u19fc02-l38.png" style="width:100%;max-width:850px;height:auto">
```

## ak-vd-grande — fonte 1490066162567

Sem alteração nos campos de conteúdo.

## ak-vd-hidro — fonte 1490066171169

Sem alteração nos campos de conteúdo.

## ak-vd-lipo — fonte 1490066174929

Sem alteração nos campos de conteúdo.

## ak-vd-formula — fonte 1490066159100

**Text** — fórmula inteira na lacuna virou frase com lacuna curta no denominador (C0), a relação que a aula usa (Vd = Dose/C0)

Antes:
```html
<div>What <u>formula</u> is used to estimate <b>volume of distribution</b> (V<sub>d</sub>)?</div><br>{{c1::\(V_{d} = \frac{F\cdot dose}{C_{p0} }\)}}
```
Depois:
```html
<b>Volume of distribution</b> (V<sub>d</sub>) is estimated as F × dose divided by the {{c1::initial plasma concentration}} (C<sub>p0</sub>)
```

## ak-ataque — fonte 1490066204599

**Text** — fórmula inteira na lacuna virou frase com a lacuna na concentração-alvo; mesma fórmula

Antes:
```html
<div>What <u>formula</u> is used to calculate <b>loading dose</b>? </div><br><div>{{c1::Loading dose = \(\frac{C_{p}\cdot  V_{d} }{F}\)}}</div>
```
Depois:
```html
<b>Loading dose</b> = {{c1::target plasma concentration}} × volume of distribution / F
```

## ak-pgp-local — fonte 1518398899725

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
The <b>P-glycoprotein</b> pump is normally found in {{c1::<b>intestinal</b>}} and {{c2::<b>renal tubular</b>}} epithelial cells and the {{c3::<b>blood-brain barrier</b>}} to <u>eliminate foreign compounds</u> from the body
```
Depois:
```html
The <b>P-glycoprotein</b> pump is normally found in {{c1::intestinal}} and {{c2::renal tubular}} epithelial cells and the {{c3::blood-brain barrier}} to <u>eliminate foreign compounds</u> from the body
```

## ak-pgp-atp — fonte 1518398747905

Sem alteração nos campos de conteúdo.

## ak-manutencao — fonte 1490066207488

**Text** — fórmula inteira na lacuna virou frase com lacuna no clearance; mesma fórmula

Antes:
```html
<div>What <u>formula</u> is used to calculate <b>maintenance dose</b>? </div><br><div>{{c1::Maintenance dose = \(\frac{(C_{p} \cdot CL \cdot \tau )}{F}\)}}</div>
```
Depois:
```html
<b>Maintenance dose</b> = target plasma concentration × {{c1::clearance}} × dosing interval / F
```

## ak-cl-formula — fonte 1490066192922

**Text** — as duas fórmulas inteiras na lacuna viraram uma frase com lacunas curtas (concentração plasmática, Ke)

Antes:
```html
<div>What two <u>formulas</u> are used to calculate <b>drug clearance</b>?</div><div><br><div>{{c1::CL = rate of elimination of drug / plasma drug concentration}}</div><div>=</div><div>{{c1::V<sub>d</sub> × K<sub>e </sub>(elimination constant)}}</div></div>
```
Depois:
```html
<b>Drug clearance</b> = rate of elimination / {{c1::plasma concentration}} = V<sub>d</sub> × {{c1::K<sub>e</sub>}} (elimination constant)
```

## ak-t12-vdcl — fonte 1490066195477

Sem alteração nos campos de conteúdo.

## ak-platô-infusao — fonte 1490066198198

Sem alteração nos campos de conteúdo.

## ak-renal-def — fonte 1474763194481

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
{{c1::<b>Renal clearance</b>}} is the <u>volume of </u>{{c2::<u>plasma</u>}} completely cleared of a substance by the <b>kidneys</b> <i>per unit time</i>
```
Depois:
```html
{{c1::Renal clearance}} is the <u>volume of </u>{{c2::plasma}} completely cleared of a substance by the <b>kidneys</b> <i>per unit time</i>
```

**Extra** — acrescentada a figura da lâmina 111 (plasma na artéria e veia renal), item visual da aula

Antes:
```html

```
Depois:
```html
<img src="u19fc02-l111.png" style="width:100%;max-width:850px;height:auto">
```

## ak-renal-eq — fonte 1474763204239

**Extra** — retirado só o estilo de cor branca herdado de cópia, que some no tema claro; texto igual

Antes:
```html
<div><i>C<sub>x</sub> = clearance of X (mL/min)</i></div><div><i>U<sub>x</sub> = urine concentration of X (mg/mL)</i></div><div><i style="color: rgb(255 255 255/var(--tw-text-opacity));">V = urine flow rate (mL/min)</i><br></div><div><i>P<sub>x</sub> = plasma concentration of X (mg/mL)</i></div>
```
Depois:
```html
<div><i>C<sub>x</sub> = clearance of X (mL/min)</i></div><div><i>U<sub>x</sub> = urine concentration of X (mg/mL)</i></div><div><i>V = urine flow rate (mL/min)</i><br></div><div><i>P<sub>x</sub> = plasma concentration of X (mg/mL)</i></div>
```

## ak-inulina — fonte 1474763614010

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
<div><div>{{c2::<b>Inulin</b>}} <b>clearance</b> can be used to calculate {{c1::<b>GFR</b>}} because it is <i>freely filtered</i> and is not <u>reabsorbed</u> or <u>secreted</u></div></div>
```
Depois:
```html
<div><div>{{c2::Inulin}} <b>clearance</b> can be used to calculate {{c1::GFR}} because it is <i>freely filtered</i> and is not <u>reabsorbed</u> or <u>secreted</u></div></div>
```

## ak-cx-tfg — fonte 1474763216543

Sem alteração nos campos de conteúdo.

## ak-cx-menor — fonte 1474763220134

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
<div>If <b>C<sub>x</sub> </b>{{c2::<b>&lt;</b>}}<b> GFR</b>, there is net tubular {{c1::<u>reabsorption</u>}} of X </div>
```
Depois:
```html
<div>If <b>C<sub>x</sub> </b>{{c2::&lt;}}<b> GFR</b>, there is net tubular {{c1::reabsorption}} of X </div>
```

## ak-excrecao-renal — fonte 1474922326239

**Extra** — retirado pelo build o crédito Wikimedia embaixo da figura (sem fonte embaixo, MODELOS C5); figura e texto do AnKing intactos

Antes:
```html
Renal excretion = filtration - reabsorption + secretion<br><br><img src="a573459e1efa3277882df87c69064b0e.jpg" width="600"><br><span style="font-size: 10pt;"><em>Photo credit: Madhero88, CC BY 3.0 &lt;https://creativecommons.org/licenses/by/3.0&gt;, via Wikimedia Commons</em></span>
```
Depois:
```html
Renal excretion = filtration - reabsorption + secretion<br><br><img src="a573459e1efa3277882df87c69064b0e.jpg" width="600">
```

## ak-creatinina — fonte 1474763658246

**Extra** — mesmo texto e mesma figura do AnKing; só a largura fixa de 493 px virou responsiva (figura legível no celular)

Antes:
```html
- Steady-state creatinine level is a result of balance between creatinine synthesis in the muscle / excretion via glomerular filtration / proximal tubule secretion; thus, serum creatinine levels depend primarily on GFR<br><br>- Nonlinear relationship; a person's serum creatinine can be essentially normal even after 50% loss of kidney function; serum creatinine levels begin to rise significantly as GFR declines to &lt; 60 mL/min <br><br>- Slightly overestimates GFR due to extra secretion of creatinine in renal tubules<br><br><img src="50123ede978badffdb59494b30d5f2f1.png" width="493">
```
Depois:
```html
- Steady-state creatinine level is a result of balance between creatinine synthesis in the muscle / excretion via glomerular filtration / proximal tubule secretion; thus, serum creatinine levels depend primarily on GFR<br><br>- Nonlinear relationship; a person's serum creatinine can be essentially normal even after 50% loss of kidney function; serum creatinine levels begin to rise significantly as GFR declines to &lt; 60 mL/min <br><br>- Slightly overestimates GFR due to extra secretion of creatinine in renal tubules<br><br><img src="50123ede978badffdb59494b30d5f2f1.png" style="width:100%;max-width:850px;height:auto">
```

## ak-creat-super — fonte 1474763662554

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
<div><b>Creatinine clearance</b> slightly {{c1::<u>over</u>}}<u>estimates</u> <b>GFR</b> because creatinine is moderately {{c1::<u>secreted</u>}} by renal tubules</div>
```
Depois:
```html
<div><b>Creatinine clearance</b> slightly {{c1::over}}<u>estimates</u> <b>GFR</b> because creatinine is moderately {{c1::secreted}} by renal tubules</div>
```

**Extra** — retirado o <br> final vazio pelo build; texto igual

Antes:
```html
Can overestimate GFR by as much as <u>10-20</u>%<br>
```
Depois:
```html
Can overestimate GFR by as much as <u>10-20</u>%
```

## ak-manut-renal — fonte 1490066212502

**Extra** — acrescentada a figura da lâmina 121 (reduzir dose × alongar intervalo); o <br> final vazio retirado pelo build; texto igual

Antes:
```html
Loading dose remains the same, while the maintenance dose is decreased<br>
```
Depois:
```html
Loading dose remains the same, while the maintenance dose is decreased<br><br><img src="u19fc02-l121.png" style="width:100%;max-width:850px;height:auto">
```

## ak-ataque-renal — fonte 1490066209783

Sem alteração nos campos de conteúdo.

## ak-bhe-juncoes — fonte 1479430599490

**Text** — negrito tirado de dentro da lacuna (gate de forma); texto igual

Antes:
```html
<div>One component of the <b>blood-brain barrier</b> is {{c1::<u>tight junctions</u>}} between <b>non-fenestrated</b> capillary endothelial cells </div>
```
Depois:
```html
<div>One component of the <b>blood-brain barrier</b> is {{c1::tight junctions}} between <b>non-fenestrated</b> capillary endothelial cells </div>
```

## ak-ph-ionizado — fonte 1490066246680

**Text** — pergunta com as duas alternativas visíveis entregava a resposta; virou frase com a lacuna em 'ionized' e o porquê visível

Antes:
```html
<div>Which type of drug, <b>ionized</b> or <b>uncharged</b>, is <u>cleared more </u><i style="text-decoration: underline;">quickly</i>?</div><br><div>{{c1::Ionized (trapped in urine)}}</div>
```
Depois:
```html
In <b>urine</b>, the {{c1::ionized}} form of a drug is cleared more quickly because it is trapped and not reabsorbed
```

## ak-ph-base — fonte 1474922592292

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
<div>At {{c1::<u>low (acidic)</u>}} urine pH, the<b> BH<sup>+</sup></b> form of a <b>weak base</b> exists, thus {{c3::<u>increasing</u>}} excretion </div>
```
Depois:
```html
<div>At {{c1::low (acidic)}} urine pH, the<b> BH<sup>+</sup></b> form of a <b>weak base</b> exists, thus {{c3::increasing}} excretion </div>
```

## ak-ph-acido — fonte 1474922575831

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
<div>At {{c1::high (<u>alkaline)</u>}} urine pH, the A- form of a <b>weak acid</b> exists, thus {{c3::<u>increasing</u>}} excretion</div>
```
Depois:
```html
<div>At {{c1::high (alkaline)}} urine pH, the A- form of a <b>weak acid</b> exists, thus {{c3::increasing}} excretion</div>
```

## ak-probenecida — fonte 1504365355577

Sem alteração nos campos de conteúdo.

## ak-teofilina-cyp — fonte 1474580933087

Sem alteração nos campos de conteúdo.

## ak-varfarina-cyp2c9 — fonte 1488765308661

**Text** — lacuna de 6 palavras reduzida à sigla VKORC1 com o nome por extenso fora; negrito tirado da lacuna

Antes:
```html
<div>Metabolism of <b>warfarin</b> is affected by <i>polymorphisms</i> in the genes for {{c1::<b>vitamin K epoxide reductase complex</b> (<i>VKORC1</i>)}} and {{c2::<b>CYP2C9</b>::specific P450 enzyme}}<b> </b></div>
```
Depois:
```html
<div>Metabolism of <b>warfarin</b> is affected by <i>polymorphisms</i> in the genes for {{c1::VKORC1}} (vitamin K epoxide reductase complex) and {{c2::CYP2C9::specific P450 enzyme}}</div>
```

## ak-rifampicina — fonte 1503259126424

Sem alteração nos campos de conteúdo.

## ak-codeina — fonte 1525889378661

Sem alteração nos campos de conteúdo.

## ak-imipenem-dhp — fonte 1505265548040

Sem alteração nos campos de conteúdo.

## ak-fase1 — fonte 1490066261471

Sem alteração nos campos de conteúdo.

## ak-fase1-produto — fonte 1490066263554

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
<div><b>Phase</b> {{c1::<b>I</b>}} <u>drug metabolism</u> usually yields <b><i>slightly</i> polar</b>, water-soluble metabolites (often still <b>active</b>)</div>
```
Depois:
```html
<div><b>Phase</b> {{c1::I}} <u>drug metabolism</u> usually yields <b><i>slightly</i> polar</b>, water-soluble metabolites (often still <b>active</b>)</div>
```

## ak-fase2 — fonte 1490066265387

**Extra** — retirados pelo build a figura do metabolismo do paracetamol (fora desta aula) e o crédito Wikimedia embaixo (sem fonte embaixo, MODELOS C5); texto igual

Antes:
```html
- e.g., this is the process by which the majority of acetaminophen is metabolized (small amounts get metabolized by CYP450 into toxic NAPQI)<br><br><div>- Geriatric patients have <b>M</b>ore <b>GAS </b>(phase II)</div><br><img src="999a91063dc8921916870ef29950b736.jpg" width="381"><div><i><span style="font-size: 10pt;">Photo credit: <a href="https://commons.wikimedia.org/wiki/File:Acetaminophen_metabolism.png">Andrew Murkin</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0">CC BY-SA 3.0</a>, via Wikimedia Commons</span></i></div>
```
Depois:
```html
- e.g., this is the process by which the majority of acetaminophen is metabolized (small amounts get metabolized by CYP450 into toxic NAPQI)<br><br><div>- Geriatric patients have <b>M</b>ore <b>GAS </b>(phase II)</div>
```

## ak-fase2-produto — fonte 1490066268966

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
<div><div><b>Phase</b> {{c1::<b>II</b>}} <u>drug metabolism</u> usually yields <b><i>very</i> polar</b>, water-soluble metabolites (<b>inactive</b>)</div></div>
```
Depois:
```html
<div><div><b>Phase</b> {{c1::II}} <u>drug metabolism</u> usually yields <b><i>very</i> polar</b>, water-soluble metabolites (<b>inactive</b>)</div></div>
```

## ak-ritonavir — fonte 1506796939961

Sem alteração nos campos de conteúdo.

## ak-carbamazepina — fonte 1485127272816

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
<div><b>Carbamazepine</b> is a(n) {{c2::<u>inducer</u>}} of {{c1::<b>cytochrome P450</b>}} and thus may have many drug interactions<br></div>
```
Depois:
```html
<div><b>Carbamazepine</b> is a(n) {{c2::inducer}} of {{c1::cytochrome P450}} and thus may have many drug interactions<br></div>
```

## ak-erva — fonte 1490137927528

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
<div><b>St. John's wort</b> is a(n) {{c1::<u>inducer</u>}} of <b>CYP-450</b></div>
```
Depois:
```html
<div><b>St. John's wort</b> is a(n) {{c1::inducer}} of <b>CYP-450</b></div>
```

## ak-alcool — fonte 1490137911734

Sem alteração nos campos de conteúdo.

## ak-claritro — fonte 1505674705547

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
Clarithromycin and erythromycin {{c1::<u>inhibit</u>}} <b>cytochrome P-450</b>
```
Depois:
```html
Clarithromycin and erythromycin {{c1::inhibit}} <b>cytochrome P-450</b>
```

## ak-nat2 — fonte 1503257887579

**Text** — negrito/sublinhado tirados de dentro das lacunas (gate de forma; o template já destaca a resposta); texto igual

Antes:
```html
<b>Isoniazid</b> is metabolized by the <u>hepatic enzyme</u> {{c1::<b>N-acetyltransferase 2</b> (NAT2)}}
```
Depois:
```html
<b>Isoniazid</b> is metabolized by the <u>hepatic enzyme</u> {{c1::N-acetyltransferase 2}} (NAT2)
```

## ak-acetilador-inh — fonte 1503257926878

Sem alteração nos campos de conteúdo.

## sh-1792241003542 — fonte 1575660680597

**Extra** — cópia NEBLI viva de aula anterior: a linha sobre dose renal no idoso foi acrescentada naquela aula; nada mudou nesta

Antes:
```html
eGFR declines by ~8-10 mL/min/1.73 m<sup>2</sup> <u>per decade</u> starting around age 40-50 years <br><br><u>Normal aging</u><br>↓ Number of functional glomeruli<br>↓ Renal mass<br>↓ Renal blood flow<br>↓ Response to hormones (e.g., renin, PTH)<br>- However, solute excretion is <b>unaffected</b>
```
Depois:
```html
eGFR declines by ~8-10 mL/min/1.73 m<sup>2</sup> <u>per decade</u> starting around age 40-50 years <br><br><u>Normal aging</u><br>↓ Number of functional glomeruli<br>↓ Renal mass<br>↓ Renal blood flow<br>↓ Response to hormones (e.g., renin, PTH)<br>- However, solute excretion is <b>unaffected</b><br><br>- Renally cleared drugs need lower doses in the elderly
```

## sh-1794499373940 — fonte 1484778245242

**Text** — cópia NEBLI viva da aula 01: negrito/sublinhado tirados de dentro das lacunas naquela aula (gate de forma)

Antes:
```html
<div><b>Barbiturates</b> are a(n) {{c2::<u>inducer</u>}} of {{c1::<b>cytochrome P450</b>}} and thus may have many drug interactions<br></div>
```
Depois:
```html
<div><b>Barbiturates</b> are a(n) {{c2::inducer}} of {{c1::cytochrome P450}} and thus may have many drug interactions<br></div>
```

**Extra** — cópia NEBLI viva da aula 01: verso de uma linha acrescentado naquela aula

Antes:
```html
<img src="7fec2cad2bab269d1d771d9addad7a0c.webp" width="650px">
```
Depois:
```html
<img src="7fec2cad2bab269d1d771d9addad7a0c.webp" width="650px"><br><br>More CYP activity speeds metabolism of other drugs such as warfarin, lowering their levels.
```
