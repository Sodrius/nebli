# Relatório AnKing

Comparação com a fonte capturada no build. IDs de origem preservados.

## ph-normal — fonte 1475177759507

**Extra** — acrescentados os limites da aula (risco de vida acima de 7,8; acidose ≤ 7,2 e alcalose ≥ 7,6, lâmina 1); o 6,8-8 do AnKing é valor de livro e fica

Antes:
```html
<img src="0e7e633ce068dc739fda90e4ffddcd3f.webp" width="950px">
```
Depois:
```html
<img src="0e7e633ce068dc739fda90e4ffddcd3f.webp" width="950px"><br><br>The lecture puts the risk to life below 6.8 or above 7.8.<br>It calls blood pH of 7.2 or lower acidosis and 7.6 or higher alkalosis.
```

## bronsted — fonte 1555639959911

**Text** — sublinhado tirado de dentro da lacuna e lacuna reduzida ao termo que se decora (MODELOS B4, C1); sentido igual

Antes:
```html
A/an {{c1::Brønsted-Lowry}} acid is a {{c2::<u>proton</u> donor}}.
```
Depois:
```html
A/an {{c1::Brønsted-Lowry}} acid is a <u>proton</u> {{c2::donor}}.
```

**Extra** — crédito de foto (OpenStax, CC BY) tirado do fim do Extra (MEMORY §5: sem fonte embaixo da imagem); figura e conteúdo iguais

Antes:
```html
<img src="2cf6062b53dd2941a675e619f59a05aa" width="757"><br><span style="font-size: 10pt;"><i>Photo Credit: <a href="https://openstax.org/books/chemistry-2e/pages/14-1-bronsted-lowry-acids-and-bases">OpenStax</a>, <a href="“https:/creativecommons.org/licenses/by/4.0/“">CC BY 4.0</a> </i></span><br><br><div><a href="https://www.khanacademy.org/test-prep/mcat/chemical-processes/acid-base-equilibria/v/acid-base-definitions-1">Khan Academy Link</a><br></div>
```
Depois:
```html
<img src="2cf6062b53dd2941a675e619f59a05aa" width="757">
```

## rpe-base-bronsted — fonte 1559946485118

**Text** — formatação tirada de dentro das lacunas (MODELOS C1); sentido igual

Antes:
```html
A/an {{c2::<b>Brønsted-Lowry</b>}}&nbsp;base is a substance that {{c1::accepts H<sup>+</sup>}}.
```
Depois:
```html
A/an {{c2::Brønsted-Lowry}}&nbsp;<b>base</b> is a substance that {{c1::accepts H<sup>+</sup>}}.
```

**Extra** — crédito ou link externo tirado pela limpeza do build (MEMORY §5); conteúdo igual

Antes:
```html
<div><div><a href="https://www.youtube.com/watch?v=ELpqyBoLZ4c">YouTube Link</a></div></div>
```
Depois:
```html
<div><div></div></div>
```

## ka-forte — fonte 1557891047292

**Text** — dica de alternativa “strong or weak” removida da lacuna (MODELOS B5, conferência final); sentido igual

Antes:
```html
{{c2::High}}&nbsp;<i>K<sub>a</sub></i>&nbsp;= {{c1::strong::strong or weak}} acid.
```
Depois:
```html
{{c2::High}}&nbsp;<i>K<sub>a</sub></i>&nbsp;= {{c1::strong}} acid.
```

## pka-log — fonte 1559952252954

**Extra** — link do Khan Academy tirado do Extra (não abre no celular e não ensina no card); fórmula Ka = 10^-pKa mantida

Antes:
```html
\(Ka=10^{-pKa}\)<br><div><a href="https://www.khanacademy.org/science/chemistry/acids-and-bases-topic/copy-of-acid-base-equilibria/v/relationship-between-ka-and-kb">Khan Academy Link</a></div>
```
Depois:
```html
\(Ka=10^{-pKa}\)
```

## pk-forte — fonte 1475178114939

**Text** — sublinhado tirado de dentro da lacuna e negrito reduzido (MODELOS C1); sentido igual

Antes:
```html
<div>A <b>strong acid</b> (e.g., HCl) has a(n) {{c1::<u>lower</u>}} <b>pK</b> than a <b>weak acid</b> </div>
```
Depois:
```html
<div>A <b>strong acid</b> (e.g., HCl) has a(n) {{c1::lower}} <b>pK</b> than a weak acid</div>
```

## rpe-poliprotico — fonte 1559946921266

**Text** — lacuna longa (“losing more than a single proton per molecule”) reduzida a “proton” e dica “doing what?” removida (MODELOS B4, B5); sentido igual

Antes:
```html
{{c1::Polyprotic acids}}&nbsp;are specific&nbsp;acids&nbsp;that are capable of {{c2::losing <b>more than a single proton</b> per molecule::doing what?}}.
```
Depois:
```html
{{c1::Polyprotic acids}}&nbsp;are acids that can lose <b>more than one</b> {{c2::proton}} per molecule.
```

**Extra** — crédito ou link externo tirado pela limpeza do build (MEMORY §5); conteúdo igual

Antes:
```html
<div><a href="https://www.youtube.com/watch?v=h2qdrfrgWEw">YouTube Link</a></div>
```
Depois:
```html
<div></div>
```

## tampao-def — fonte 1559953450602

**Extra** — link do Khan Academy tirado do Extra, que ficou vazio; conteúdo da frente igual

Antes:
```html
<div><a href="https://www.khanacademy.org/test-prep/mcat/chemical-processes/acid-base-equilibria/v/buffer-solutions">Khan Academy Link</a></div>
```
Depois:
```html

```

## hh — fonte 1475178112018

**Text** — lacuna da equação inteira reduzida à razão [A-]/[HA] (MODELOS B4: 1–3 palavras); equação igual

Antes:
```html
<div>The <b>Henderson-Hasselbalch equation</b> for <i>any</i> <u>buffer</u> states that:</div><br><div>{{c2::pH}} = {{c1::\(pK_a\space +\space log \left(\frac{[A^-]}{[HA]}\right)\)}}</div><br>
```
Depois:
```html
<div>The <b>Henderson-Hasselbalch equation</b> for <i>any</i> <u>buffer</u> states that:</div><br><div>{{c2::pH}} = pK<sub>a</sub> + log ({{c1::[A<sup>-</sup>]/[HA]}})</div>
```

## ph-igual-pk — fonte 1475178130947

Sem alteração nos campos de conteúdo.

## faixa-1 — fonte 1475178138461

Sem alteração nos campos de conteúdo.

## bicarb-pk — fonte 1475178187786

**Text** — negrito reduzido ao tampão (MODELOS C1: só o fragmento que discrimina); sentido igual

Antes:
```html
<div>The <b>pKa</b> of the <b>HCO<sub>3</sub><sup>-</sup>/CO<sub>2</sub> buffer</b> is {{c1::6.1}}</div>
```
Depois:
```html
<div>The pKa of the <b>bicarbonate</b> buffer (HCO<sub>3</sub><sup>-</sup>/CO<sub>2</sub>) is {{c1::6.1}}</div>
```

**Extra** — revisão Bioquímica UC01 (F-20261114-CLAUDE-01): mecanismo/abrangência acrescentado ao Extra sem apagar o original

Antes:
```html
- \(pH = pKa + log(\frac{\left[ A^{-} \right]}{\left[ HA \right]}) \)<br><br> - \(pH = 6.1 + log(\frac{\left[ HCO_{3}^{-} \right]}{0.03\cdot P_{CO_{2}}})\)
```
Depois:
```html
- \(pH = pKa + log(\frac{\left[ A^{-} \right]}{\left[ HA \right]}) \)<br><br> - \(pH = 6.1 + log(\frac{\left[ HCO_{3}^{-} \right]}{0.03\cdot P_{CO_{2}}})\)<br><br>Carbonic acid itself has a pKa near 3.6.<br>6.1 is the apparent pKa that counts dissolved CO2 as the acid, since dissolved CO2 outnumbers H2CO3 by hundreds to one.
```

## bicarb-ha — fonte 1475178170007

Sem alteração nos campos de conteúdo.

## rpe-tampoes-lec — fonte 1475178146449

**Text** — sigla e negrito tirados de dentro da lacuna (MODELOS B4, C1); sentido igual

Antes:
```html
<div>The major buffers of the <u>extracellular fluid</u> are {{c1::<b>bicarbonate (HCO<sub>3</sub><sup>-</sup>)</b>}} and {{c2::<b>phosphate</b>}}</div>
```
Depois:
```html
<div>The major buffers of the <u>extracellular fluid</u> are {{c1::bicarbonate}} (HCO<sub>3</sub><sup>-</sup>) and {{c2::phosphate}}</div>
```

## rpe-bicarb-sangue — fonte 1555792610095

**Extra** — crédito ou link externo tirado pela limpeza do build (MEMORY §5); conteúdo igual

Antes:
```html
<div><img src="6eb9e77e211d33aa9aee0db0dba4ac18.jpg"></div><div><em><span style="font-size: 10pt;">Photo credit:<a href="https://commons.wikimedia.org/wiki/File:Buffer_Part_1.png">BruceBlaus</a>,&nbsp;<a href="https://creativecommons.org/licenses/by-sa/4.0">CC BY-SA 4.0</a>, via Wikimedia Commons</span></em></div><br><div><a href="https://www.youtube.com/watch?v=ArmELNEfXs0">YouTube Link</a></div>
```
Depois:
```html
<div><img src="6eb9e77e211d33aa9aee0db0dba4ac18.jpg"></div>
```

## hh-bicarb — fonte 1475178177038

**Text** — lacuna da equação inteira reduzida à PCO2 do denominador e negrito só em “bicarbonate” (MODELOS B4, C1); equação igual

Antes:
```html
<div>The <b>Henderson-Hasselbalch equation</b> for the <b>HCO<sub>3</sub><sup>-</sup> / CO<sub>2</sub> buffer</b> states that: </div><br><div>{{c2::pH}} = {{c1:: \(6.1 + log\left(\frac{[HCO_3^-]} {(0.03 * P_{CO_2})}\right)\)}}</div>
```
Depois:
```html
<div>The Henderson-Hasselbalch equation for the <b>bicarbonate</b> buffer (HCO<sub>3</sub><sup>-</sup>/CO<sub>2</sub>) states that:</div><br><div>{{c2::pH}} = 6.1 + log ([HCO<sub>3</sub><sup>-</sup>] / (0.03 × {{c1::P<sub>CO2</sub>}}))</div>
```

## bqr-hco3-normal — fonte 1475200506347

Sem alteração nos campos de conteúdo.

## macid-prim — fonte 1475203888674

**Text** — formatação tirada de dentro das lacunas (MODELOS C1); sentido igual

Antes:
```html
<div><div>The <i>primary disturbance</i> in <b>metabolic acidosis</b> is a(n) {{c2::<u>decrease</u>}} in {{c1::<b>HCO<sub>3</sub><sup>-</sup></b>}}</div></div>
```
Depois:
```html
<div>The <i>primary disturbance</i> in <b>metabolic acidosis</b> is a(n) {{c2::decrease}} in {{c1::HCO<sub>3</sub><sup>-</sup>}}</div>
```

## macid-comp — fonte 1475203892902

**Text** — “Decreased” arterial pH trocado por “Low”, que não entrega a resposta “decreased” (MODELOS B3); negrito fora da lacuna; sentido igual

Antes:
```html
<div><div><u>Decreased</u> arterial pH (metabolic acidosis) causes <i>compensatory</i> {{c1::<b>hyper</b>}}<b>ventilation</b> with consequent {{c1::<u>decreased</u>}} <b>P<sub>CO2</sub></b></div></div>
```
Depois:
```html
<div><u>Low</u> arterial pH (metabolic acidosis) causes <i>compensatory</i> {{c1::hyper}}<b>ventilation</b> with consequent {{c1::decreased}} <b>P<sub>CO2</sub></b></div>
```

**Extra** — revisão Bioquímica UC01 (F-20261114-CLAUDE-01): mecanismo/abrangência acrescentado ao Extra sem apagar o original

Antes:
```html
<img src="0e7e633ce068dc739fda90e4ffddcd3f.webp" width="950px">
```
Depois:
```html
<img src="0e7e633ce068dc739fda90e4ffddcd3f.webp" width="950px"><br><br>Less CO2 pulls CO2 + H2O ⇌ H2CO3 ⇌ H+ + HCO3- to the left, so less H+ forms and pH rises toward normal.
```

## racid-prim — fonte 1475203952057

**Text** — formatação tirada de dentro das lacunas (MODELOS C1); sentido igual

Antes:
```html
The <i>primary disturbance</i> in <b>respiratory acidosis</b> is {{c1::<u>hypo</u>}}<u>ventilation</u>, which results in {{c1::<u>increased</u>}} <b>CO<sub>2</sub></b>
```
Depois:
```html
The <i>primary disturbance</i> in <b>respiratory acidosis</b> is {{c1::hypo}}<u>ventilation</u>, which results in {{c1::increased}} <b>CO<sub>2</sub></b>
```

## racid-massa — fonte 1475204002830

**Text** — “Increased” CO2 trocado por “Raised”, que não entrega “increase” (MODELOS B3); formatação fora da lacuna; sentido igual

Antes:
```html
<div><div><div><u>Increased</u> CO<sub>2</sub> (respiratory acidosis) causes a(n) {{c1::<u>increase</u>}} in <b>HCO<sub>3</sub><sup>-</sup> </b>by mass action</div></div></div>
```
Depois:
```html
<div><u>Raised</u> CO<sub>2</sub> (respiratory acidosis) causes a(n) {{c1::increase}} in <b>HCO<sub>3</sub><sup>-</sup></b> by mass action</div>
```

## ralk-prim — fonte 1475204019349

**Text** — formatação tirada de dentro das lacunas (MODELOS C1); sentido igual

Antes:
```html
<div><div><div>The <i>primary disturbance</i> in <b>respiratory alkalosis</b> is {{c1::<u>hyper</u>}}<u>ventilation</u>, which results in {{c1::<u>decreased</u>}} <b>CO<sub>2</sub></b></div></div></div>
```
Depois:
```html
<div>The <i>primary disturbance</i> in <b>respiratory alkalosis</b> is {{c1::hyper}}<u>ventilation</u>, which results in {{c1::decreased}} <b>CO<sub>2</sub></b></div>
```

## malk-prim — fonte 1475203905213

**Text** — formatação tirada de dentro das lacunas (MODELOS C1); sentido igual

Antes:
```html
<div><div><div>The <i>primary disturbance</i> in <b>metabolic alkalosis</b> is a(n) {{c2::<u>increase</u>}} in {{c1::<b>HCO<sub>3</sub><sup>-</sup></b>}} OR a(n) {{c2::<u>decrease</u>}} in {{c1::<b>H<sup>+</sup></b>}}</div></div></div>
```
Depois:
```html
<div>The <i>primary disturbance</i> in <b>metabolic alkalosis</b> is a(n) {{c2::increase}} in {{c1::HCO<sub>3</sub><sup>-</sup>}} OR a(n) {{c2::decrease}} in {{c1::H<sup>+</sup>}}</div>
```

**Extra** — F-20261113-CLAUDE-09: clínica tirada do Extra (causas de alcalose metabólica por cloreto urinário: vômito, diuréticos, fibrose cística, Bartter, Gitelman etc.); figura AnKing igual

Antes:
```html
<i> </i><div>When separated by urinary chloride levels:</div><br><div><u>Chloride responsive (low = &lt;10 mEq/L)</u></div><div>- <b>Vomiting</b></div><div>- Contraction alkalosis (e.g., diuretics)</div><div>- Cystic fibrosis (resembles loop diuretics)</div><div>- Milk-Alkali syndrome</div><br><div><u>Chloride resistant (high = &gt;20 mEq/L)</u></div><div>- Hypokalemia</div><div>- Hyperaldosteronism / Liddle / SAME</div><div>- Bartter and Gitelman syndromes</div><br><div><img src="0e7e633ce068dc739fda90e4ffddcd3f.webp" width="950px"><br></div>
```
Depois:
```html
<div><img src="0e7e633ce068dc739fda90e4ffddcd3f.webp" width="950px"><br></div>
```

## malk-comp — fonte 1475203917075

**Text** — “Increased” arterial pH trocado por “High”, que não entrega “increased” (MODELOS B3); negrito fora da lacuna; sentido igual

Antes:
```html
<div><div><div><u>Increased</u> arterial pH (metabolic alkalosis) causes <i>compensatory</i> {{c1::<b>hypo</b>}}<b>ventilation</b> with consequent {{c1::<u>increased</u>}} <b>P<sub>CO2</sub></b></div></div></div>
```
Depois:
```html
<div><u>High</u> arterial pH (metabolic alkalosis) causes <i>compensatory</i> {{c1::hypo}}<b>ventilation</b> with consequent {{c1::increased}} <b>P<sub>CO2</sub></b></div>
```

**Extra** — revisão Bioquímica UC01 (F-20261114-CLAUDE-01): mecanismo/abrangência acrescentado ao Extra sem apagar o original

Antes:
```html
<img src="0e7e633ce068dc739fda90e4ffddcd3f.webp" width="950px">
```
Depois:
```html
<img src="0e7e633ce068dc739fda90e4ffddcd3f.webp" width="950px"><br><br>Retained CO2 pushes the equilibrium to the right, forming H+ and bringing pH back down.
```

## rpe-quimiorreceptor — fonte 1473462274943

**Text** — “(hyperventilation)” e sublinhado tirados da lacuna (MODELOS B4, C1); sentido igual

Antes:
```html
<div>In response to {{c2::<u>decreased</u>}} <b>pH</b> sensed by<b> chemoreceptors</b>, the breathing rate {{c1::<u>increases</u> (hyperventilation)}}</div>
```
Depois:
```html
<div>In response to {{c2::decreased}} <b>pH</b> sensed by <b>chemoreceptors</b>, the breathing rate {{c1::increases}} (hyperventilation)</div>
```
