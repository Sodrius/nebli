# Relatório AnKing

Comparação com a fonte capturada no build. IDs de origem preservados.

## ak-F — fonte 1520710751756

**Text** — fórmula inteira na lacuna virou fórmula visível com lacuna curta no AUC IV (o termo que corrige pela via); mesma fórmula

Antes:
```html
What is the <b>formula</b> to calculate <b>bioavailability (F)</b> using graphs of <i>plasma concentration</i> vs. <i>time</i> for <u>non-intravenous</u> and <u>intravenous</u> administration?<br><br><div>{{c1::\(F = \frac {(\text{AUC}_\text{oral} \times \text{Dose}_\text{IV})}{(\text{AUC}_\text{IV} \times \text{Dose}_\text{oral})}\)}}<br></div>
```
Depois:
```html
<b>Absolute bioavailability</b> from plasma curves: F = (AUC<sub>oral</sub> × Dose<sub>IV</sub>) / ({{c1::AUC<sub>IV</sub>}} × Dose<sub>oral</sub>)
```

**Extra** — acrescentada uma linha com a conta das orientadoras (doses diferentes), cujo gabarito impresso (100%) está errado: dá 50%

Antes:
```html
- Assuming that <u>dosages are equal</u>, then simplifies to \(F = \frac {\text{AUC}_\text{oral}}{\text{AUC}_\text{IV}}\)<br><br><div>- <b>Bioavailability</b> <u>does not</u> equal absorption; it is a function of absorption plus first pass metabolism</div>
```
Depois:
```html
- Assuming that <u>dosages are equal</u>, then simplifies to \(F = \frac {\text{AUC}_\text{oral}}{\text{AUC}_\text{IV}}\)<br><br><div>- <b>Bioavailability</b> <u>does not</u> equal absorption; it is a function of absorption plus first pass metabolism</div><br><br>Different doses: oral 200 mg with AUC 60, IV 100 mg with AUC 60 → F = 0.30/0.60 = 50%.
```

## ak-nitro-sl — fonte 1472747814325

Sem alteração nos campos de conteúdo.

## ak-tetra — fonte 1489531590482

**Text** — lacuna de 6 palavras reduzida a 'chelate'; o resto da frase fica visível como consequência; mesmo conteúdo

Antes:
```html
Why should <b>tetracyclines </b>and <b>fluoroquinolones</b> be <u>avoided with milk</u>?<br><br><div>{{c1::Divalent cations will <u>chelate</u> the drug, <i>decreasing absorption</i>}}</div>
```
Depois:
```html
Why should <b>tetracyclines</b> and fluoroquinolones be avoided with milk? Divalent cations {{c1::chelate}} the drug, decreasing absorption
```

## sh-1790999836003 — fonte 1482022155210

Sem alteração nos campos de conteúdo.

## sh-1794508478784 — fonte 1518398899725

**Text** — cópia NEBLI viva da aula 02: lacunas sem negrito/sublinhado (gate de forma) naquela aula; nada mudou nesta

Antes:
```html
The <b>P-glycoprotein</b> pump is normally found in {{c1::<b>intestinal</b>}} and {{c2::<b>renal tubular</b>}} epithelial cells and the {{c3::<b>blood-brain barrier</b>}} to <u>eliminate foreign compounds</u> from the body
```
Depois:
```html
The <b>P-glycoprotein</b> pump is normally found in {{c1::intestinal}} and {{c2::renal tubular}} epithelial cells and the {{c3::blood-brain barrier}} to <u>eliminate foreign compounds</u> from the body
```

## sh-1790980910107 — fonte 1486608754106

**Extra** — cópia NEBLI viva da UC08: verso daquela aula, nada mudou nesta

Antes:
```html
<img src="50c5a616a8bf0f52dfaeb2f05ef163b9.png" width="746"><br><span style="font-size: 10pt;"><em>Photo credit: <a href="https://commons.wikimedia.org/wiki/File:Villi_%26_microvilli_of_small_intestine.svg">BallenaBlanca</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0">CC BY-SA 4.0</a>, via Wikimedia Commons</em></span>
```
Depois:
```html
<img src="50c5a616a8bf0f52dfaeb2f05ef163b9.png" width="746"><br><br>Plicae (3×), villi (10×) and microvilli (20×) together give the small intestine its huge absorptive area
```

## Revisão 13/11 (corrida `revisao-uc19-03-2026-11-13`)

| Cópia | Fonte | Campo | Antes → depois | Motivo |
|---|---|---|---|---|
| ak-nitro-oral | 1472747837737 | Text | `{{c1::<u>large</u>}}`, `{{c2::<b>first pass metabolism</b>}}` → sem destaque dentro da lacuna | gate de forma; conteúdo igual |
| ak-ic | 1489633589883 | Text | `{{c1::<b>Confidence intervals</b>}}` → sem negrito na lacuna | idem |
| ak-estatina-cyp | 1472668562134 | Text | `{{c2::<b>pravastatin</b>}}`, `{{c1::<b>cytochrome p450</b>}}` → sem negrito na lacuna | idem |
| ak-crossover | 1489633107993 | — | sem alteração | — |
