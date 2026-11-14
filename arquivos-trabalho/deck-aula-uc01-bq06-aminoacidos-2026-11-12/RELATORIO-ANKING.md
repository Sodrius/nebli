# Relatório AnKing

Comparação com a fonte capturada no build. IDs de origem preservados.

## bqr-essenciais — fonte 1472426412384

Sem alteração nos campos de conteúdo.

## basicos — fonte 1472426383267

**Text** — formatação tirada de dentro das lacunas (MODELOS C1); sentido igual

Antes:
```html
<div>The amino acids {{c1::<b>lysine</b>}} and {{c1::<b>arginine</b>}} are <u>positively</u> charged at body pH (<i>basic</i>) </div>
```
Depois:
```html
<div>The amino acids {{c1::lysine}} and {{c1::arginine}} are <u>positively</u> charged at body pH (<i>basic</i>) </div>
```

## his-carga — fonte 1472426393413

Sem alteração nos campos de conteúdo.

## acidos — fonte 1472426379400

**Text** — formatação tirada de dentro das lacunas (MODELOS C1); sentido igual

Antes:
```html
<div>The amino acids {{c1::<b>aspartate</b>}} and {{c1::<b>glutamate</b>}} are <u>negatively</u> charged at body pH (<i>acidic</i>)</div>
```
Depois:
```html
<div>The amino acids {{c1::aspartate}} and {{c1::glutamate}} are <u>negatively</u> charged at body pH (<i>acidic</i>)</div>
```

## histamina — fonte 1472426375356

Sem alteração nos campos de conteúdo.

## gaba — fonte 1483845072442

**Text** — formatação e sigla tiradas de dentro da lacuna (MODELOS C1, B4); sentido igual

Antes:
```html
<div>{{c1::<b>γ-aminobutyric acid </b>(GABA)}} is a <u>neurotransmitter</u> derived from the <u>amino acid</u> {{c2::<b>glutamate</b>}}</div>
```
Depois:
```html
<div>{{c1::γ-aminobutyric acid}} (GABA) is a <u>neurotransmitter</u> derived from the <b>amino acid</b> {{c2::glutamate}}</div>
```

**Extra** — revisão Bioquímica UC01 (F-20261114-CLAUDE-01): linha de abrangência acrescentada ao Extra sem apagar o original

Antes:
```html

```
Depois:
```html
Glutamate decarboxylase, which needs vitamin B6, removes the α-carboxyl of glutamate.<br>GABA comes from glutamate, not glutamine.
```

## bqr-catecolaminas — fonte 1472426367341

**Extra** — revisão Bioquímica UC01 (F-20261114-CLAUDE-01): linha de abrangência acrescentada ao Extra sem apagar o original

Antes:
```html
<img src="ca58d5d32d31b7e85f7ce486635ac329.webp" width="1350"><br><img src="93474cdadea624a21b80d394ec17a817.webp" width="975">
```
Depois:
```html
<img src="ca58d5d32d31b7e85f7ce486635ac329.webp" width="1350"><br><img src="93474cdadea624a21b80d394ec17a817.webp" width="975"><br><br>Dopamine, norepinephrine and epinephrine are catecholamines.<br>Tyrosine also gives the thyroid hormones.
```

## bqr-triptofano — fonte 1472426371617

**Extra** — F-20261113-CLAUDE-09: clínica tirada do Extra (pacientes com deficiência de di-hidrobiopterina redutase); fica só o cofator BH4 da síntese

Antes:
```html
<div>Importantly, serotonin synthesis requires <b>BH<sub>4</sub></b> (thus patients with a dihydrobiopterin reductase deficiency will present with low levels of serotonin)</div>
```
Depois:
```html
Serotonin synthesis from tryptophan needs the cofactor tetrahydrobiopterin (BH<sub>4</sub>).
```

## ph-baixo — fonte 1554070331099

**Text** — formatação tirada de dentro das lacunas (MODELOS C1); sentido igual

Antes:
```html
A {{c2::<u>low</u>}}&nbsp;pH will cause amino acids to be {{c1::fully protonated}}.
```
Depois:
```html
A {{c2::low}}&nbsp;<b>pH</b> will cause amino acids to be {{c1::fully protonated}}.
```

**Extra** — link do Khan Academy removido pela limpeza do build (não abre no celular); conteúdo igual

Antes:
```html
<div><b>Effect of pH:&nbsp;</b><br></div><div><b>-&nbsp;</b>The <i>ionization state </i>of an amino acid varies with pH cause each group has <u>its own pka</u></div><div><b>-&nbsp;</b>Amino acids at <i>physiological pH&nbsp;</i>exist as <b>dipolar </b>ions where the carboxyl group is deprotonated and the amino group is protonated&nbsp;</div><div><b>-</b>&nbsp;At an acidic pH of ~2 or below, both the amino group (-NH3+)&nbsp;and the carboxyl group are protonated (-COOH)</div><div>- As the pH is raised, the carboxylic acid gives up a proton</div><div>- The dipolar form persists until the pH approaches <b>9</b>, when the protonated amino group loses a proton</div><br><br>
```
Depois:
```html
<div><b>Effect of pH:&nbsp;</b><br></div><div><b>-&nbsp;</b>The <i>ionization state </i>of an amino acid varies with pH cause each group has <u>its own pka</u></div><div><b>-&nbsp;</b>Amino acids at <i>physiological pH&nbsp;</i>exist as <b>dipolar </b>ions where the carboxyl group is deprotonated and the amino group is protonated&nbsp;</div><div><b>-</b>&nbsp;At an acidic pH of ~2 or below, both the amino group (-NH3+)&nbsp;and the carboxyl group are protonated (-COOH)</div><div>- As the pH is raised, the carboxylic acid gives up a proton</div><div>- The dipolar form persists until the pH approaches <b>9</b>, when the protonated amino group loses a proton</div>
```

## rpe-anfotero — fonte 1554069794495

Sem alteração nos campos de conteúdo.

## pi-def — fonte 1554070429016

**Text** — sigla tirada de dentro da lacuna e formatação fora (MODELOS B4, C1); sentido igual

Antes:
```html
{{c1::Isoelectric point (pI)}} is the&nbsp;<i>pH</i>&nbsp;at which an amino acid is in {{c2::<u>zwitterion</u>}}&nbsp;form.
```
Depois:
```html
{{c1::Isoelectric point}} (pI) is the&nbsp;<i>pH</i>&nbsp;at which an amino acid is in {{c2::zwitterion}}&nbsp;form.
```

**Extra** — revisão Bioquímica UC01 (F-20261114-CLAUDE-01): nota sobre uma figura que não está na nota tirada; definição estrita do pI (carga líquida média zero, lâmina 12) acrescentada

Antes:
```html
<div>The charges cancel out to make a neutral molecule.</div><br><div><u>Note ↓:</u>&nbsp;Here we see the isoelectric point being horizontal, but look at the axes, they aren't how they usually are. Usually the pH is the Y-Axis while the acid/base equivalents located on the X-Axis.</div><br>
<a href="https://www.khanacademy.org/test-prep/mcat/biomolecules/amino-acids-and-proteins1/v/isoelectric-point-and-zwitterions">Khan Academy Link</a><div><a href="https://www.youtube.com/watch?v=HL1qx8bTDnA">YouTube Link</a></div>
```
Depois:
```html
<div>The charges cancel out to make a neutral molecule.</div><br>Strictly, the pI is the pH of zero average net charge, where the zwitterion predominates.
```

## rpe-apolar-interior — fonte 1554076676784

**Extra** — revisão Bioquímica UC01 (F-20261114-CLAUDE-01): linha de abrangência acrescentada ao Extra sem apagar o original

Antes:
```html
<div>When multiple <b>hydrophobic molecules</b> are in water, the molecules group together spontaneously.</div><div>&nbsp;</div><div>As the protein folds, it takes on an organized structure and, thus, its entropy decreases.</div><div>&nbsp;</div><div>The <u>combined</u> molecules have <u>less surface area</u> touching water, so fewer water molecules are needed to interact with the hydrophobic surface.</div><div>&nbsp;</div><div>This means <i>more water molecules can roam freely,</i> which is an <i>increase</i> in entropy, while for the molecule itself, there is less entropy since it becomes an ordered structure.</div><div><img src="ec7bef46c0d97c480651e5a338d99aa4.jpg" style="width: 608px;"></div><div><span style="font-size: 10pt;"><i>Photo credit: <a href="https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Supplemental_Modules_(Physical_and_Theoretical_Chemistry)/Physical_Properties_of_Matter/Atomic_and_Molecular_Properties/Intermolecular_Forces/Hydrophobic_Interactions">LibreTexts</a>, <span class="cc-license-identifier">CC BY-SA 4.0</span></i></span></div>
```
Depois:
```html
<div>When multiple <b>hydrophobic molecules</b> are in water, the molecules group together spontaneously.</div><div>&nbsp;</div><div>As the protein folds, it takes on an organized structure and, thus, its entropy decreases.</div><div>&nbsp;</div><div>The <u>combined</u> molecules have <u>less surface area</u> touching water, so fewer water molecules are needed to interact with the hydrophobic surface.</div><div>&nbsp;</div><div>This means <i>more water molecules can roam freely,</i> which is an <i>increase</i> in entropy, while for the molecule itself, there is less entropy since it becomes an ordered structure.</div><div><img src="ec7bef46c0d97c480651e5a338d99aa4.jpg" style="width: 608px;"></div><br><br>It is the main force behind the compact fold of a protein: an effect of the water around it, not an attraction between nonpolar groups.
```

## ligacao-peptidica — fonte 1554077765117

**Extra** — link do Khan Academy removido pela limpeza do build; conteúdo igual

Antes:
```html
<div><img src="239ed10b7e56ee467dd63b2c0b0f3375.jpg"><span style="font-size: 10pt;"><br></span></div><div><span style="font-size: 10pt;"><i>Photo credit:&nbsp;<a href="https://commons.wikimedia.org/wiki/File:Peptide_Bonds_Tetrapeptide_V.1.png">Jü</a>, CC0, via Wikimedia Commons</i></span></div>
```
Depois:
```html
<div><img src="239ed10b7e56ee467dd63b2c0b0f3375.jpg"><span style="font-size: 10pt;"><br></span></div>
```

## sh-1792240362581 — fonte 1461852700804

Sem alteração nos campos de conteúdo.

## sh-1794532249760 — fonte 1475178130947

Sem alteração nos campos de conteúdo.
