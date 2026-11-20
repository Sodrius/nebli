# Relatório AnKing

Comparação com a fonte capturada no build. IDs de origem preservados.

## ak-f1-avalia — fonte 1485913667420

Sem alteração nos campos de conteúdo.

## ak-f1-quem — fonte 1485913672021

**Text** — negrito reduzido: saiu de 'patients with disease of interest' (frase inteira), ficou em 'healthy volunteers'; mesmo fato

Antes:
```html
<div><b>Phase {{c1::I}}</b> of <u>clinical trials</u> uses a small number of <b>healthy volunteers </b>or <b>patients with disease of interest</b></div>
```
Depois:
```html
<b>Phase {{c1::I}}</b> of <u>clinical trials</u> uses a small number of <b>healthy volunteers</b> or patients with the disease of interest
```

## ak-f2-avalia — fonte 1485913675748

Sem alteração nos campos de conteúdo.

## ak-f2-quem — fonte 1485913680153

**Text** — negrito reduzido à palavra que discrimina ('patients'); mesmo fato

Antes:
```html
<div><b>Phase {{c1::II}}</b> of <u>clinical trials</u> uses a <i>moderate</i> number of <b>patients with a disease of interest</b></div>
```
Depois:
```html
<b>Phase {{c1::II}}</b> of <u>clinical trials</u> uses a <i>moderate</i> number of <b>patients</b> with a disease of interest
```

## ak-itt — fonte 1643653359366

Sem alteração nos campos de conteúdo.

## ak-f3-quem — fonte 1485913683821

Sem alteração nos campos de conteúdo.

## ak-f3-avalia — fonte 1485913688921

Sem alteração nos campos de conteúdo.

## ak-f4-quando — fonte 1485913693324

**Text** — negrito tirado de dentro da lacuna; mesmo fato

Antes:
```html
<div><b>Phase </b>{{c1::<b>IV</b>}} of <u>clinical trials</u> is the <b>postmarketing surveillance</b> of patients <i>after</i> a treatment is approved </div>
```
Depois:
```html
<b>Phase</b> {{c1::IV}} of <u>clinical trials</u> is the <b>postmarketing surveillance</b> of patients <i>after</i> a treatment is approved
```

## ak-f4-avalia — fonte 1485913697186

Sem alteração nos campos de conteúdo.

## ak-benzatina — fonte 1503601179202

Sem alteração nos campos de conteúdo.

## ak-espacador-candida — fonte 1523302344176

**Text** — pergunta de resposta composta virou frase com lacuna só em 'spacer' (o item da aula); bochecho fica visível

Antes:
```html
To prevent the development of <b>oral thrush</b> after using inhaled corticosteroids, what <u>two</u> interventions can be used?<br><br><div>{{c1::Spacer, rinsing mouth}}</div>
```
Depois:
```html
To prevent <b>oral thrush</b> after inhaled corticosteroids, use a {{c1::spacer}} and <u>rinse the mouth</u>
```

## ak-cegar — fonte 1495654104234

**Text** — negrito tirado de dentro da lacuna; mesmo fato

Antes:
```html
<b>Blinding</b> (the cardinal feature of RCTs) is critical in reducing {{c1::<b>measurement bias</b>}}
```
Depois:
```html
<b>Blinding</b> (the cardinal feature of RCTs) is critical in reducing {{c1::measurement bias}}
```

## ak-placebo-cegar — fonte 1495654208552

**Text** — negrito tirado de dentro das lacunas; mesmo fato

Antes:
```html
Using a <u>placebo</u> allows you to {{c1::<b>blind</b>}} the interventions, helping reduce {{c2::<b>measurement</b>}}<b> bias</b> and {{c2::<b>procedure</b>}}<b> bias</b>
```
Depois:
```html
Using a <u>placebo</u> allows you to {{c1::blind}} the interventions, helping reduce {{c2::measurement}} <b>bias</b> and {{c2::procedure}} <b>bias</b>
```

## ak-vies-proc — fonte 1495652147280

**Text** — lacuna de 7 palavras reduzida a 'differences'; negrito fora das lacunas; mesmo fato

Antes:
```html
<b>Procedure bias</b> can be reduced by {{c1::<b>blinding</b>}} and <b>minimizing </b>{{c1::<b>differences in groups </b>(besides variable of intervention)}}
```
Depois:
```html
<b>Procedure bias</b> can be reduced by {{c1::blinding}} and by minimizing {{c1::differences}} between groups other than the intervention
```

## ak-randomizar — fonte 1495653531015

**Text** — negrito tirado de dentro das lacunas; mesmo fato

Antes:
```html
<b>Randomization</b> is critical in preventing {{c1::<b>selection</b>}} <b>bias</b> and {{c1::<b>confounding</b>}} <b>bias</b>
```
Depois:
```html
<b>Randomization</b> is critical in preventing {{c1::selection}} bias and {{c1::confounding}} bias
```

## ak-bloco — fonte 1495653627957

**Text** — lacuna de 4 palavras reduzida a 'blocks'; negrito reduzido a 'blocked'; mesmo fato

Antes:
```html
<u>Randomization</u> can be done in a <b>blocked manner</b> where randomization is done within {{c1::<b>blocks of 4-8 subjects</b>}} in order to ensure {{c2::<b>equal balance</b>}} in number of treatment and control subjects throughout the study
```
Depois:
```html
Randomization in a <b>blocked</b> manner, within {{c1::blocks}} of 4-8 subjects, keeps an {{c2::equal}} number of treatment and control subjects throughout the study
```

## ak-estratificada — fonte 1495653722860

**Text** — negrito tirado de dentro das lacunas; frase encurtada; mesmo fato

Antes:
```html
Randomization can be done in a <b>stratified manner</b> where randomization is done within {{c1::<b>strata</b>}} in order to ensure {{c2::<b>equal balance</b>}} in number of treatment and control subjects throughout the study
```
Depois:
```html
Randomization in a <b>stratified</b> manner, within {{c1::strata}}, keeps an {{c2::equal}} balance of treatment and control subjects throughout the study
```

## ak-ocultacao — fonte 1495653950550

**Text** — negrito tirado de dentro da lacuna; mesmo fato

Antes:
```html
<b>Concealment </b>is critical in preventing {{c1::<b>selection</b>}}<b> bias</b>
```
Depois:
```html
<b>Concealment</b> is critical in preventing {{c1::selection}} bias
```

## ak-cruzado-confusao — fonte 1523210794789

Sem alteração nos campos de conteúdo.

## ak-tipo1 — fonte 1489633959231

**Text** — pergunta e lacuna com a explicação '(false positive)' inteira viraram lacuna curta 'Type I'; mesmo fato

Antes:
```html
What <u>type of error</u> <b>states that there is an effect</b> when<b> none</b> <b>exists</b>?<br><br>

{{c1::Type I error (false positive)}}
```
Depois:
```html
What <u>type of error</u> states that there is <b>an effect</b> when none exists?<br><br>{{c1::Type I}} error (false positive)
```

## ak-alfa — fonte 1489634100393

Sem alteração nos campos de conteúdo.

## ak-publicacao — fonte 1495652473199

**Extra** — acrescentada a linha do card retirado c-evidencia (lâmina 127: MBE só vale com evidência completa), que repetia este

Antes:
```html
This is a form of <b>selection bias<br></b><br><img src="12430775d58143a459557d5b32d8dd74.webp" width="1000px">
```
Depois:
```html
This is a form of <b>selection bias<br></b><br><img src="12430775d58143a459557d5b32d8dd74.webp" width="1000px"><br><br>Evidence-based medicine is only valid when the evidence is complete, negative and unpublished studies included
```

## ak-confusao — fonte 1495652212001

Sem alteração nos campos de conteúdo.

## ak-confusao-reduzir — fonte 1495652337054

**Text** — negrito tirado das lacunas, hífen inicial tirado, lacuna 'Matching / stratification' reduzida a 'Matching'; mesmo fato

Antes:
```html
<u>Confounding bias</u> can be <i>reduced</i> by <b>randomization</b>, but other important interventions include:<div><br><div>- {{c1::<b>Matching / stratification</b>}} of exposure groups</div><div>- {{c1::<b>Crossover</b>}} studies</div><div>- {{c1::<b>Restriction</b>}} of characteristics</div></div><div>- Multiple / repeated {{c1::<b>studies</b>}}</div>
```
Depois:
```html
<u>Confounding bias</u> is reduced by <b>randomization</b> and also by:<br><br>{{c1::Matching}} or stratification of exposure groups<br>{{c1::Crossover}} designs<br>{{c1::Restriction}} of characteristics
```

## ak-meta-def — fonte 1526260823854

Sem alteração nos campos de conteúdo.

## ak-meta-forca — fonte 1526260945147

Sem alteração nos campos de conteúdo.

## ak-ic-nulo — fonte 1523154017600

Sem alteração nos campos de conteúdo.

## ak-meta-limite — fonte 1526261008364

**Text** — negrito tirado das lacunas e hífen inicial tirado; mesmo fato

Antes:
```html
<b>Meta-analyses</b> are limited by:<br><br><div>- {{c1::<b>Quality</b>}} of individual studies</div><div>- Bias in {{c1::<b>study selection</b>}}</div>
```
Depois:
```html
<b>Meta-analyses</b> are limited by:<br><br>{{c1::Quality}} of individual studies<br>Bias in study {{c1::selection}}
```

## ak-placebo-mensuracao — fonte 1495651409544

**Text** — negrito tirado de dentro das lacunas; hífen inicial das linhas tirado; lacuna 'objective and standardized' reduzida a 'objective'

Antes:
```html
<u>Measurement bias</u> can be reduced by:<br><br><div>- using a(n) {{c1::<b>placebo</b>}} <b>group</b> </div><div>- using {{c1::<b>objective and standardized</b>}} methods of <u>data collection</u></div>
```
Depois:
```html
<u>Measurement bias</u> can be reduced by:<br><br>Using a(n) {{c1::placebo}} <b>group</b><br>Using {{c1::objective}} and standardized methods of <u>data collection</u>
```

## ak-poder — fonte 1489634191520

Sem alteração nos campos de conteúdo.

## ak-poder-n — fonte 1489634219015

**Text** — 'increased' estava visível na frente ('is increased with increased'); reescrito com a mesma relação

Antes:
```html
The <b>power</b> of a study is <u>increased</u> with {{c1::increased}}<b> sample size</b>
```
Depois:
```html
The <b>power</b> of a study rises with a {{c1::larger}} sample size
```

## ak-erro-ii — fonte 1489634064968

**Text** — pergunta virou afirmação e a resposta saiu de 4 palavras para 'type II' (cloze curto); mesmo fato

Antes:
```html
What <u>type of error</u> <b>states that there is NO effect</b> when<b> one DOES</b> <b>exist</b>?<br><br>{{c1::Type II error (false negative)}}
```
Depois:
```html
Stating there is <b>no effect</b> when one does exist is a {{c1::type II}} error (false negative)
```

## ak-beta — fonte 1489634163206

Sem alteração nos campos de conteúdo.

## sh-1794530051647 — fonte 1472747814325

Sem alteração nos campos de conteúdo.

## sh-1794225824498 — fonte 1479515702236

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div><b>Lumbar puncture</b> is usually performed between {{c1::L3}} and {{c1::L5}}</div>
```
Depois:
```html
A <b>punção lombar</b> costuma usar os espaços {{c1::L3–L4}} ou {{c1::L4–L5}}.
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
- At the level of the cauda equina; the goal is to sample the CSF without damaging the spinal cord<br> <br><div>- Place the patient in the recumbent position, then draw a line between the highest points of the iliac crests to identify the L4 vertebral body, then typically insert the needle into the L4/L5 space</div><br><div>"To keep the cord alive, keep the needle between L3 and L5"</div><br><br><img src="7eb2771dcda1c43a7ed2be2313fe1e67.webp" width="678"><br><i><span style="font-size: 10pt;">Image licensed by <a href="https://physeo.com/">Physeo</a> and used with permission. Purchase full access <a href="https://physeo.com/#sign-up">here</a>.</span></i>
```
Depois:
```html
These interspaces lie below the usual adult conus level at L1–L2. CSF is collected from the lumbar subarachnoid cistern; level selection reduces cord-injury risk, while roots and vessels still require appropriate technique.<br><br><img src="7eb2771dcda1c43a7ed2be2313fe1e67.webp" style="display:block;width:100%;max-width:1050px;height:auto!important;max-height:none!important;margin:18px auto">
```

## sh-1790974697781 — fonte 1486771359798

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div>Does the rectum <u>ABOVE the pectinate line</u> drain into the <b>portal </b>or <b>systemic circulation</b>? </div><br><div>{{c1::Portal}} </div>
```
Depois:
```html
Above the pectinate line, superior rectal venous drainage reaches the {{c1::<b>portal</b>}} circulation.
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
Superior rectal vein → inferior mesenteric vein → splenic vein → portal vein<br><br><img src="0a3ffb5f3213ca179081e2d2bdfbf314.png" width="682"><br><i><span style="font-size: 10pt;">Image licensed by <a href="https://physeo.com/">Physeo</a> and used with permission. Purchase full access <a href="https://physeo.com/#sign-up">here</a>.</span></i>
```
Depois:
```html
Superior rectal vein → inferior mesenteric vein → splenic vein → portal vein<br><br><img src="0a3ffb5f3213ca179081e2d2bdfbf314.png" width="682">
```

## sh-1790974698282 — fonte 1486771390217

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div><div>Does the rectum <u>BELOW the <b>dentate</b> line</u> drain into the <b>portal </b>or <b>systemic circulation</b>? </div><br><div>{{c1::Systemic}} </div></div>
```
Depois:
```html
Below the pectinate line, inferior rectal venous drainage reaches the {{c1::<b>systemic</b>}} circulation.
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
- AKA <b>pectinate line</b><br><br>- Inferior rectal vein → internal pudendal vein → internal iliac vein → common iliac vein → IVC<br><br><img src="0a3ffb5f3213ca179081e2d2bdfbf314.png" width="682"><br><i><span style="font-size: 10pt;">Image licensed by <a href="https://physeo.com/">Physeo</a> and used with permission. Purchase full access <a href="https://physeo.com/#sign-up">here</a>.</span></i>
```
Depois:
```html
- AKA <b>pectinate line</b><br><br>- Inferior rectal vein → internal pudendal vein → internal iliac vein → common iliac vein → IVC<br><br><img src="0a3ffb5f3213ca179081e2d2bdfbf314.png" width="682">
```
