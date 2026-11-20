# Relatório AnKing

Comparação com a fonte capturada no build. IDs de origem preservados.

## ak-zanamivir — fonte 1516324778471

**Text** — lacuna c2 de 4 palavras com negrito dentro ('influenza A and B') virou 'influenza' com dica de categoria; c1 sem itálico dentro; mesmo fato

Antes:
```html
<b>Zanamivir</b> and <b>oseltamivir</b> are drugs that inhibit {{c1::<i>neuraminidase</i>}} of {{c2::<b>influenza A</b> <i>and</i> <b>B</b>::strain(s)}}
```
Depois:
```html
<b>Zanamivir</b> and <b>oseltamivir</b> are drugs that inhibit {{c1::neuraminidase}} of {{c2::influenza::virus}} A and B
```

**Extra** — acrescentada uma linha com o exemplo da lâmina 4 (desenho racional do zanamivir); Extra original preservado

Antes:
```html
<div><div><b>-amivir</b>; <b>anamivir</b> is another neuraminidase inhibitor</div></div>
```
Depois:
```html
<div><div><b>-amivir</b>; <b>anamivir</b> is another neuraminidase inhibitor</div></div><br><br>Zanamivir was the first neuraminidase inhibitor, designed from the enzyme's 3D structure (rational drug design)
```

## ak-cinacalcete — fonte 1494990914793

**Text** — lacuna de 4 palavras com sublinhado dentro ('Ca2+ sensing (CaSR)') virou 'calcium-sensing', sigla visível depois; mesmo fato

Antes:
```html
<b>{{c2::Cinacalcet}} </b>is an <u>allosteric</u> activator of the {{c1::<u>Ca<sup>2+</sup> sensing (CaSR)</u>}}<u> receptor</u> on the <b>parathyroid gland</b>
```
Depois:
```html
<b>{{c2::Cinacalcet}}</b> is an <u>allosteric</u> activator of the {{c1::calcium-sensing}} receptor (CaSR) on the <b>parathyroid gland</b>
```

## ak-tireoide-beta1 — fonte 1462038633475

**Text** — lacuna de 4 palavras com negrito dentro virou 'β1-adrenergic' sem destaque; negrito reduzido a 'cardiac output'; mesmo fato

Antes:
```html
<div>Thyroid hormones <i>increase</i> <b>cardiac</b> <b>output </b>by <u>inducing synthesis</u> (upregulation) of {{c1::<b>β<sub>1</sub></b>-<b>adrenergic</b>}} <b>receptors</b> in the heart</div>
```
Depois:
```html
Thyroid hormones <i>increase</i> <b>cardiac output</b> by <u>inducing synthesis</u> (upregulation) of {{c1::β1-adrenergic}} receptors in the heart
```

## ak-sinergismo — fonte 1490066222678

**Text** — exemplo saiu da lacuna (resposta de 7 palavras) e foi para o Extra; negrito reduzido à palavra que discrimina ('greater than'); mesmo fato

Antes:
```html
<div><div>What type of <u>drug interaction</u> is the effect of substance A and B together being <i><b>greater than</b></i> the <b>sum of their individual products</b>?</div><br><div>{{c1::Synergistic (e.g., clopidogrel with aspirin)}}</div></div>
```
Depois:
```html
What type of <u>drug interaction</u> is it when A and B together give an effect <b>greater than</b> the sum of their individual effects?<br><br>{{c1::Synergistic}}
```

**Extra** — exemplo que estava na lacuna passou para o Extra; acrescentado o exemplo da lâmina 15 (GR + PPARα permite menos corticoide); Extra original preservado

Antes:
```html

```
Depois:
```html
Example: clopidogrel with aspirin<br>GR + PPARα together give a stronger anti-inflammatory effect, allowing lower corticosteroid doses
```

## ak-aditivo — fonte 1490066214478

**Text** — exemplo saiu da lacuna e foi para o Extra; negrito só em 'equal'; mesmo fato

Antes:
```html
<div>What type of <u>drug interaction</u> is it when the effect of substance A and B together is <i><b>equal</b></i> to the <b>sum of their individual products</b>?</div><br><div>{{c1::Additive (e.g., aspirin and acetaminophen)}}</div>
```
Depois:
```html
What type of <u>drug interaction</u> is it when A and B together give an effect <b>equal</b> to the sum of their individual effects?<br><br>{{c1::Additive}}
```

**Extra** — exemplo que estava na lacuna passou para o Extra

Antes:
```html

```
Depois:
```html
Example: aspirin and acetaminophen
```

## ak-permissivo — fonte 1490066217772

**Text** — exemplo saiu da lacuna e foi para o Extra; negrito só em 'presence of A'; mesmo fato

Antes:
```html
<div><div>What type of <u>drug interaction</u> is it when the <b>presence of A</b> is <i style="">required</i> for the <b>full effects of substance B</b>?</div><br><div>{{c1::Permissive (e.g., cortisol on catecholamine responsiveness)}}</div></div>
```
Depois:
```html
What type of <u>drug interaction</u> is it when the <b>presence of A</b> is required for the full effect of B?<br><br>{{c1::Permissive}}
```

**Extra** — exemplo que estava na lacuna passou para o Extra

Antes:
```html
This is distinguished easily from synergistic or additive; in permissive interactions, <i>one substance </i>has <u>no direct effect</u> on physiological process when used <i>alone</i>
```
Depois:
```html
This is distinguished easily from synergistic or additive; in permissive interactions, <i>one substance </i>has <u>no direct effect</u> on physiological process when used <i>alone</i><br><br>Example: cortisol on catecholamine responsiveness
```

## ak-bzd-toler — fonte 1484768590208

**Text** — sublinhado tirado de dentro da lacuna e posto no mecanismo (downregulating); mesmo fato

Antes:
```html
<div><b>Benzodiazepines</b> can cause {{c1::<u>tolerance</u>}} by <i>downregulating </i><b>GABA<sub>A</sub> receptors</b><br></div>
```
Depois:
```html
<b>Benzodiazepines</b> can cause {{c1::tolerance}} by <u>downregulating</u> GABA<sub>A</sub> receptors
```

## ak-taquifilaxia — fonte 1490066226073

**Text** — lista de exemplos saiu da lacuna (8 palavras) e foi para o Extra; mesmo fato

Antes:
```html
<div>What type of <i>drug interaction</i> is an <u>acute<b> </b>decrease</u> in response to a drug after <b>initial</b>/<b>repeated administration</b>?</div><br><div>{{c1::Tachyphylactic (e.g., nitrates, niacin, phenylephrine, LSD, MDMA)}}</div>
```
Depois:
```html
What type of <i>drug interaction</i> is an <u>acute decrease</u> in response to a drug after <b>repeated</b> administration?<br><br>{{c1::Tachyphylactic}}
```

**Extra** — exemplo que estava na lacuna passou para o Extra

Antes:
```html
<u>Receptor internalization</u>:<div><br>- <b>Clathrin</b> <u>mediated</u> <b>endocytosis</b> of receptors<br>- Receptor <b>endocytosis</b> and <b>depletion</b> from the <u>cell surface</u></div>
```
Depois:
```html
<u>Receptor internalization</u>:<div><br>- <b>Clathrin</b> <u>mediated</u> <b>endocytosis</b> of receptors<br>- Receptor <b>endocytosis</b> and <b>depletion</b> from the <u>cell surface</u></div><br><br>Examples: nitrates, niacin, phenylephrine, LSD, MDMA
```

## ak-opioide-toler — fonte 1484950340052

**Extra** — acrescentado o porquê (tolerância seletiva por efeito), pedido do revisor; Extra original preservado

Antes:
```html

```
Depois:
```html
Tolerance is selective by effect: analgesia and euphoria fade, miosis and constipation persist
```

## ak-insulina-intern — fonte 1462128134720

**Text** — negrito e parêntese tirados de dentro da lacuna; mesmo fato

Antes:
```html
<div>After phosphorylating intracellular proteins, the<b> insulin receptor</b> is {{c1::<b>internalized</b> (via endocytosis)}} and either degraded, stored, or recycled </div>
```
Depois:
```html
After phosphorylating intracellular proteins, the <b>insulin receptor</b> is {{c1::internalized}} by endocytosis and either degraded, stored, or recycled
```

## ak-leuprolida — fonte 1489959955843

**Text** — revisor: frente com lista de quatro fármacos passou a dizer o processo (exposição contínua internaliza o receptor de GnRH); mesma resposta

Antes:
```html
<b>Leuprolide</b>, <b>goserelin</b>, <b>triptorelin</b>, and <b>buserelin</b> are <u>GnRH analogues</u> with {{c1::<i>antagonist</i>}} properties when used in a <b><u>continuous</u> fashion</b>
```
Depois:
```html
Continuous (not pulsatile) <b>GnRH analogue</b> exposure <u>internalizes</u> the pituitary gonadotropin-releasing hormone (GnRH) receptors, so leuprolide acts as an {{c1::antagonist}}
```

**Extra** — acrescentada a linha do mecanismo que a aula/Rang ensina (estímulo contínuo faz down-regulation do receptor de GnRH); Extra original preservado

Antes:
```html
However, this may cause an initial surge in hormones during the first few weeks of therapy, but would then lead to GnRH receptor downregulation leading to a decrease in GnRH, FSH, and estrogen levels<br><br><img src="1ded9be74ff34997198c46e3aefcb3db.webp" width="1089">
```
Depois:
```html
However, this may cause an initial surge in hormones during the first few weeks of therapy, but would then lead to GnRH receptor downregulation leading to a decrease in GnRH, FSH, and estrogen levels<br><br><img src="1ded9be74ff34997198c46e3aefcb3db.webp" width="1089"><br><br>Continuous exposure down-regulates the pituitary GnRH receptors, the opposite of physiological pulses
```

## ak-ais-lh — fonte 1463529541032

**Extra** — acrescentada a linha do caso clínico 2 (excesso de testosterona aromatizado explica a ginecomastia); Extra original preservado

Antes:
```html
- i.e., androgen insensitivity syndrome<br><br>

- Note: <i>complete</i> AIS presents with increased testosterone and LH and female external genitalia, but <i>partial</i> AIS can have male external genitalia (typically undervirilized)
```
Depois:
```html
- i.e., androgen insensitivity syndrome<br><br>

- Note: <i>complete</i> AIS presents with increased testosterone and LH and female external genitalia, but <i>partial</i> AIS can have male external genitalia (typically undervirilized)<br><br>The excess testosterone is aromatized to estradiol, which explains the gynecomastia (case 2)
```

## ak-ar-x — fonte 1517719509989

Sem alteração nos campos de conteúdo.

## ak-mdr1 — fonte 1518398979159

Sem alteração nos campos de conteúdo.

## ak-mu — fonte 1484950235435

**Text** — negrito tirado de dentro da lacuna; mesmo fato

Antes:
```html
<div>The {{c1::<b>μ</b>}}<b>-opioid receptor</b> mediates <i>most</i> of the clinical and adverse effects of opioids<br></div>
```
Depois:
```html
The {{c1::μ}}-opioid receptor mediates <i>most</i> of the clinical and adverse effects of <b>opioids</b>
```

## ak-gilbert — fonte 1486522470445

**Text** — negrito/sublinhado tirados de dentro das lacunas; mesmo fato

Antes:
```html
<div>{{c1::<b>Gilbert</b>}} <b>syndrome</b> is due to {{c2::<u>mildly low</u>}} <b><i>UDP-glucuronosyltransferase</i></b> activity</div>
```
Depois:
```html
{{c1::Gilbert}} <b>syndrome</b> is due to {{c2::mildly low}} <b>UDP-glucuronosyltransferase</b> activity
```

**Extra** — crédito da foto (Wikimedia) retirado de baixo da imagem: regra 'sem fonte embaixo'; conteúdo e figuras iguais

Antes:
```html
- Leading to <u>isolated increase</u> in <b>unconjugated (indirect) bilirubin</b><br><br>- Whereas Crigler-Najjar syndrome is due to markedly decreased or absent UDP-glucuronosyltransferase activity<br><br><div><div><img src="58acc4a712bcdb8b2bc6ab733f0cf5b5.webp" width="993"></div></div><div><br><img src="0074f8f0453a8d3dd238de79572fe4a9.jpg"><br><span style="font-size: 10pt;"><em>Photo credit: Michlwt, <a href="https://creativecommons.org/licenses/by-sa/4.0">CC BY-SA 4.0</a>, via Wikimedia Commons</em></span></div>
```
Depois:
```html
- Leading to <u>isolated increase</u> in <b>unconjugated (indirect) bilirubin</b><br><br>- Whereas Crigler-Najjar syndrome is due to markedly decreased or absent UDP-glucuronosyltransferase activity<br><br><div><div><img src="58acc4a712bcdb8b2bc6ab733f0cf5b5.webp" width="993"></div></div><div><br><img src="0074f8f0453a8d3dd238de79572fe4a9.jpg">
```

## sh-1794499367259 — fonte 1490066276769

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div>{{c1::<b>Efficacy</b>}} is the <u>maximal effect</u> a drug can produce</div>
```
Depois:
```html
<div>{{c1::Efficacy}} is the <u>maximal effect</u> a drug can produce</div>
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html

```
Depois:
```html
Efficacy is the plateau of the curve (Emax), set by intrinsic activity, not by dose.<br><br><img src="u19fa01-s40-curvas-abc.png" style="display:block;width:100%!important;max-width:850px!important;height:auto!important;max-height:none!important;margin:auto">
```

## sh-1794499367507 — fonte 1490066293330

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div><b>EC<sub>50</sub></b> of a drug is indicative of {{c1::<b>potency</b>::<b>potency or efficacy</b>}} </div>
```
Depois:
```html
<div><b>EC<sub>50</sub></b> of a drug is indicative of {{c1::potency::drug property}} </div>
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div><b>Inversely </b>related (potent drugs have low EC<sub>50</sub>)</div>
```
Depois:
```html
<div><b>Inversely </b>related (potent drugs have low EC<sub>50</sub>)</div><br><br><img src="u19fa01-s54-competitivo-naocompetitivo.png" style="display:block;width:100%!important;max-width:850px!important;height:auto!important;max-height:none!important;margin:auto">
```

## sh-1794499374385 — fonte 1490066320396

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div>The <b>therapeutic index</b> is calculated by {{c1::<b>TD</b><sub style="font-weight: bold;">50</sub>}}/{{c1::<b>ED</b><sub style="font-weight: bold;">50</sub>}}</div>
```
Depois:
```html
<div>The <b>therapeutic index</b> is calculated by {{c1::TD<sub style="font-weight: bold;">50</sub>}}/{{c1::ED<sub style="font-weight: bold;">50</sub>}}</div>
```

## sh-1794499374639 — fonte 1490066323578

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div><b>Safer</b> <b>drugs</b> have a(n) {{c1::<u>higher</u>}} <b>therapeutic index value</b></div>
```
Depois:
```html
<div><b>Safer</b> <b>drugs</b> have a(n) {{c1::higher}} <b>therapeutic index value</b></div>
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html

```
Depois:
```html
A higher TD50/ED50 ratio means more room between the effective and the toxic dose.<br>High: paracetamol and aspirin. Low: digoxin, warfarin and lithium.
```

## sh-1794499374885 — fonte 1490066326802

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div>Drugs with a(n) {{c1::<u>narrow</u> <b>therapeutic index</b>}} may be remembered with the mnemonic "<b>W</b>arning! <b>T</b>hese <b>D</b>rugs <b>A</b>re <b>L</b>ethal": </div><div><br><div><div class="mnemonics"><div>{{c1::<u>W</u>arfarin::<b>W</b>}}</div><div>{{c1::<u>T</u>heophylline::<b>T</b>}}</div><div>{{c1::<u>D</u>igoxin::<b>D</b>}}</div><div>{{c1::<u>A</u>ntiepileptics::<b>A</b>}}</div><div>{{c1::<u>L</u>ithium::<b>L</b>}}</div></div></div></div>
```
Depois:
```html
<div>Drugs with a(n) {{c1::narrow therapeutic index}} may be remembered with the mnemonic "<b>W</b>arning! <b>T</b>hese <b>D</b>rugs <b>A</b>re <b>L</b>ethal": </div><div><br><div><div class="mnemonics"><div>{{c1::Warfarin::<b>W</b>}}</div><div>{{c1::Theophylline::<b>T</b>}}</div><div>{{c1::Digoxin::<b>D</b>}}</div><div>{{c1::Antiepileptics::<b>A</b>}}</div><div>{{c1::Lithium::<b>L</b>}}</div></div></div></div>
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html

```
Depois:
```html
Small changes in dose or clearance push these drugs into the toxic range, so levels are monitored.
```

## sh-1791054012719 — fonte 1462327139204

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div><div>How does <b>insulin resistance</b> arise in <b>obese </b>patients (resulting in <b>type 2 DM</b>)?</div><br><div>{{c1::Obesity causes downregulation of insulin receptors}}</div></div>
```
Depois:
```html
Chronic <b>hyperinsulinemia</b> can {{c1::<b>downregulate</b>}} insulin receptors.
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
Obesity → elevated FFAs, triglycerides, adipokines → inhibit insulin signaling → downregulation of insulin receptors<br><br><img src="22993d36835f411dc6956c53337acb76.webp" width="850px">
```
Depois:
```html
- Obesity alters insulin signaling at receptor and post-receptor steps.<br>- Lipid excess and inflammatory signals interfere with insulin action in muscle, liver and adipose tissue.<br>- Receptor downregulation alone does not explain the full defect.
```

## sh-1794828447823 — fonte 1477011377426

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div>The {{c1::<b>α<sub>2</sub></b>}} <b>adrenergic</b> <b>receptor</b> is coupled to {{c2::<b>G<sub>i</sub></b>}}<br></div>
```
Depois:
```html
O receptor <b>adrenérgico</b> {{c1::α<sub>2</sub>}} é acoplado à proteína {{c2::G<sub>i</sub>}}
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html

```
Depois:
```html
G<sub>i</sub> inhibits adenylyl cyclase and lowers cAMP.<br><br>
```

## sh-1794828450214 — fonte 1477011451449

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div><u>Activation</u> of the {{c2::<b>α<sub>2</sub></b>}} adrenergic receptor causes {{c1::<u>decreased</u>}} levels of intracellular <b>cAMP</b><br></div>
```
Depois:
```html
A <u>ativação</u> do receptor adrenérgico {{c2::α<sub>2</sub>}} {{c1::diminui}} o <b>AMPc</b> intracelular
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html

```
Depois:
```html
On the presynaptic terminal this lowers norepinephrine release (negative feedback).<br><br>
```

## sh-1794828452902 — fonte 1477011463650

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div><u>Activation</u> of {{c2::<b>α<sub>2</sub></b>}} adrenergic receptors on <i>pancreatic islet cells</i> causes {{c1::<u>decreased</u>}} <b>insulin release</b><br></div>
```
Depois:
```html
A <u>ativação</u> de receptores {{c2::α<sub>2</sub>}} nas <i>ilhotas pancreáticas</i> {{c1::diminui}} a <b>liberação de insulina</b>
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html

```
Depois:
```html
In stress, sympathetic activity keeps glucose high by holding insulin back.<br><br>
```

## sh-1791054014447 — fonte 1482021958480

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div><b>Glucagon-like peptide-1 </b>(GLP-1) <u>stimulates</u> <b>{{c1::insulin}} secretion</b> and <u>inhibits</u> <b>{{c1::glucagon}} secretion</b></div>
```
Depois:
```html
GLP-1 stimulates {{c1::<b>insulin</b>}} secretion and inhibits {{c1::<b>glucagon</b>}} secretion.
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html

```
Depois:
```html
GLP-1 comes from intestinal L cells after a meal
```

## sh-1792166976595 — fonte 1488418525490

Sem alteração nos campos de conteúdo.

## sh-1791668523865 — fonte 1503602269788

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
Hence methicillin resistant staph aureus (MRSA) with alteration of PBPs
```
Depois:
```html
Hence methicillin resistant staph aureus (MRSA) with alteration of PBPs<br><br>- Two routes: destroy the drug or change its target
```

## sh-1791668525639 — fonte 1505670365051

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div>Pump tetracyclines out of the bacterial cell</div>
```
Depois:
```html
<div>Pump tetracyclines out of the bacterial cell</div><br><br>- Efflux is a common route of multidrug resistance
```

## sh-1794499370759 — fonte 1490066300391

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div>What effect does a <u>competitive antagonist</u> have on <b>potency</b>?</div><br><div>{{c1::Decrease (curve shifts right)}}</div>
```
Depois:
```html
<div>What effect does a <u>competitive antagonist</u> have on <b>potency</b>?</div><br><div>{{c1::Decrease}}</div>
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html

```
Depois:
```html
The curve shifts right.<br>Example: propranolol competes with catecholamines at β receptors.<br><br><img src="coment1911-antagonismo-competitivo.png" style="display:block;width:100%!important;max-width:850px!important;height:auto!important;max-height:none!important;margin:auto">
```

## sh-1794499371537 — fonte 1490066311609

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div><div>What effect does a <u>non-competitive antagonist</u> have on <b>efficacy</b>?</div><br><div>{{c1::Decrease (curve shifts down)}}</div></div>
```
Depois:
```html
<div><div>What effect does a <u>non-competitive antagonist</u> have on <b>efficacy</b>?</div><br><div>{{c1::Decrease}}</div></div>
```

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html

```
Depois:
```html
Blocking outside the agonist site removes response that no amount of agonist can restore.<br>The curve shifts down.
```

## sh-1794499363008 — fonte 1509274655517

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div>Thus act <u>throughout</u> the cell cycle</div>
```
Depois:
```html
<div>Thus act <u>throughout</u> the cell cycle</div><br>Doxorubicin, an anthracycline, is the other antineoplastic of the lecture that acts on DNA.
```

## sh-1794534364534 — fonte 1468101797682

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
Liver hepatocytes and steroid hormone-producing cells of the adrenal cortex and gonads are rich in SER<br><br><img src="1f160393e881f8b10d0e843aa5e06960.webp"><br><i><span style="font-size: 10pt;">Photo credit: <a href="https://openstax.org/details/books/anatomy-and-physiology">OpenStax</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></span></i>
```
Depois:
```html
Liver hepatocytes and steroid hormone-producing cells of the adrenal cortex and gonads are rich in SER<br><br><img src="1f160393e881f8b10d0e843aa5e06960.webp">
```

## sh-1794508490882 — fonte 1490066261471

Sem alteração nos campos de conteúdo.

## sh-1794508491136 — fonte 1490066263554

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div><b>Phase</b> {{c1::<b>I</b>}} <u>drug metabolism</u> usually yields <b><i>slightly</i> polar</b>, water-soluble metabolites (often still <b>active</b>)</div>
```
Depois:
```html
<div><b>Phase</b> {{c1::I}} <u>drug metabolism</u> usually yields <b><i>slightly</i> polar</b>, water-soluble metabolites (often still <b>active</b>)</div>
```

## sh-1794508491382 — fonte 1490066265387

**Extra** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
- e.g., this is the process by which the majority of acetaminophen is metabolized (small amounts get metabolized by CYP450 into toxic NAPQI)<br><br><div>- Geriatric patients have <b>M</b>ore <b>GAS </b>(phase II)</div><br><img src="999a91063dc8921916870ef29950b736.jpg" width="381"><div><i><span style="font-size: 10pt;">Photo credit: <a href="https://commons.wikimedia.org/wiki/File:Acetaminophen_metabolism.png">Andrew Murkin</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0">CC BY-SA 3.0</a>, via Wikimedia Commons</span></i></div>
```
Depois:
```html
- e.g., this is the process by which the majority of acetaminophen is metabolized (small amounts get metabolized by CYP450 into toxic NAPQI)<br><br><div>- Geriatric patients have <b>M</b>ore <b>GAS </b>(phase II)</div><br>Glucuronidation is carried out by UGT enzymes (phase II); CYP oxidation is phase I.
```

## sh-1794508491634 — fonte 1490066268966

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div><div><b>Phase</b> {{c1::<b>II</b>}} <u>drug metabolism</u> usually yields <b><i>very</i> polar</b>, water-soluble metabolites (<b>inactive</b>)</div></div>
```
Depois:
```html
<div><div><b>Phase</b> {{c1::II}} <u>drug metabolism</u> usually yields <b><i>very</i> polar</b>, water-soluble metabolites (<b>inactive</b>)</div></div>
```

## sh-1794508488658 — fonte 1488765308661

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<div>Metabolism of <b>warfarin</b> is affected by <i>polymorphisms</i> in the genes for {{c1::<b>vitamin K epoxide reductase complex</b> (<i>VKORC1</i>)}} and {{c2::<b>CYP2C9</b>::specific P450 enzyme}}<b> </b></div>
```
Depois:
```html
<div>Metabolism of <b>warfarin</b> is affected by <i>polymorphisms</i> in the genes for {{c1::VKORC1}} (vitamin K epoxide reductase complex) and {{c2::CYP2C9::specific P450 enzyme}}</div>
```

## sh-1794508494982 — fonte 1503257887579

**Text** — cópia NEBLI viva de outra aula (alterada lá, em correção registrada daquela corrida); associada sem mudar nada nesta aula

Antes:
```html
<b>Isoniazid</b> is metabolized by the <u>hepatic enzyme</u> {{c1::<b>N-acetyltransferase 2</b> (NAT2)}}
```
Depois:
```html
<b>Isoniazid</b> is metabolized by the <u>hepatic enzyme</u> {{c1::N-acetyltransferase 2}} (NAT2)
```

## sh-1794508495234 — fonte 1503257926878

Sem alteração nos campos de conteúdo.

## sh-1794508479237 — fonte 1518398747905

Sem alteração nos campos de conteúdo.
