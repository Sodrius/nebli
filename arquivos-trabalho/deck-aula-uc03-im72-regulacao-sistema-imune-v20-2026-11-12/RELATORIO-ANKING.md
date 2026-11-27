# Relatório AnKing

Comparação com a fonte capturada no build. IDs de origem preservados.

## ak-1473628103469 — fonte 1473628103469

**Text** — negrito reduzido ao sujeito (Th2 cells) e negrito retirado de dentro das lacunas, que o gate de forma reprova; conteúdo e lacunas iguais

Antes:
```html
<div><u>Asthma pathogenesis</u>: <b>Th<sub>2</sub> cells</b> secrete <b>IL-</b>{{c1::<b>4</b>}}<b> and </b><b>IL-</b>{{c1::<b>10</b>}}  which <u>stimulate</u> <b>Th<sub>2</sub> cells </b> and <u>inhibit</u> <b>Th<sub>1</sub> cells</b> </div>
```
Depois:
```html
<u>Asthma pathogenesis</u>: <b>Th<sub>2</sub> cells</b> secrete IL-{{c1::4}} and IL-{{c1::10}}, which <u>stimulate</u> Th<sub>2</sub> cells and <u>inhibit</u> Th<sub>1</sub> cells
```

**Extra** — acrescentada a linha da inter-regulação Th que a aula ensina

Antes:
```html
- <b>IL-4</b> stimulates Th<sub>2</sub> and inhibits Th<sub>1</sub><br>- <b>IL-10</b> only inhibits Th<sub>1<br><br><table border="1" class="one"><tbody><tr><th>Cell</th><th>Induced by</th><th>Inhibited by</th><th>Secretes</th></tr><tr><th>Th<sub>1</sub></th><td> IFN-γ, IL-12</td><td> IL-4, IL-10</td><td>IFN-γ, IL-2 </td></tr><tr><th>Th<sub>2</sub></th><td> IL-2, -4</td><td> IFN-γ</td><td>IL-4, -5, -6, -10, -13</td></tr><tr><th>Th<sub>17</sub></th><td> IL-1, -6, TGF-β</td><td> IFN-γ, IL-4</td><td>IL-17, -21, and -22</td></tr><tr><th>T<sub>reg</sub></th><td>TGF-β, IL-2</td><td>IL-6 </td><td>TGF-β, IL-10, -35</td></tr></tbody></table></sub>
```
Depois:
```html
- <b>IL-4</b> stimulates Th<sub>2</sub> and inhibits Th<sub>1</sub><br>- <b>IL-10</b> only inhibits Th<sub>1<br><br><table border="1" class="one"><tbody><tr><th>Cell</th><th>Induced by</th><th>Inhibited by</th><th>Secretes</th></tr><tr><th>Th<sub>1</sub></th><td> IFN-γ, IL-12</td><td> IL-4, IL-10</td><td>IFN-γ, IL-2 </td></tr><tr><th>Th<sub>2</sub></th><td> IL-2, -4</td><td> IFN-γ</td><td>IL-4, -5, -6, -10, -13</td></tr><tr><th>Th<sub>17</sub></th><td> IL-1, -6, TGF-β</td><td> IFN-γ, IL-4</td><td>IL-17, -21, and -22</td></tr><tr><th>T<sub>reg</sub></th><td>TGF-β, IL-2</td><td>IL-6 </td><td>TGF-β, IL-10, -35</td></tr></tbody></table></sub><br><br>IL-4 and IL-10 push naive cells toward Th2 and away from Th1, so an established Th2 pattern reinforces itself, as in lifelong asthma.
```

## ak-1520300403523 — fonte 1520300403523

**Text** — negrito retirado de dentro das lacunas (gate de forma) e mantido só no verbo de contexto; conteúdo igual

Antes:
```html
Differentiation of <u>helper T cells</u> to <b>{{c2::Th<sub>17</sub>}}</b> is <i>inhibited</i> by {{c1::<b>IFN-γ</b>}} and {{c1::<b>IL-4</b>}}
```
Depois:
```html
Differentiation of helper T cells to {{c2::Th17}} is <b>inhibited</b> by {{c1::IFN-γ}} and {{c1::IL-4}}
```

**Extra** — acrescentada a linha que liga Th1/Th2 ao bloqueio de Th17

Antes:
```html
<b>IFN-γ</b> from Th<sub>1</sub> &amp; <b>IL-4</b> from<b> </b>Th<sub>2<br></sub><br><table border="1" class="one"><tbody><tr><th>Cell</th><th>Induced by</th><th>Inhibited by</th><th>Secretes</th></tr><tr><th>Th<sub>1</sub></th><td> IFN-γ, IL-12</td><td> IL-4, IL-10</td><td>IFN-γ, IL-2 </td></tr><tr><th>Th<sub>2</sub></th><td> IL-2, -4</td><td> IFN-γ</td><td>IL-4, -5, -6, -10, -13</td></tr><tr><th>Th<sub>17</sub></th><td> IL-1, -6, TGF-β</td><td> IFN-γ, IL-4</td><td>IL-17, -21, and -22</td></tr><tr><th>T<sub>reg</sub></th><td>TGF-β, IL-2</td><td>IL-6 </td><td>TGF-β, IL-10, -35</td></tr></tbody></table>
```
Depois:
```html
<b>IFN-γ</b> from Th<sub>1</sub> &amp; <b>IL-4</b> from<b> </b>Th<sub>2<br></sub><br><table border="1" class="one"><tbody><tr><th>Cell</th><th>Induced by</th><th>Inhibited by</th><th>Secretes</th></tr><tr><th>Th<sub>1</sub></th><td> IFN-γ, IL-12</td><td> IL-4, IL-10</td><td>IFN-γ, IL-2 </td></tr><tr><th>Th<sub>2</sub></th><td> IL-2, -4</td><td> IFN-γ</td><td>IL-4, -5, -6, -10, -13</td></tr><tr><th>Th<sub>17</sub></th><td> IL-1, -6, TGF-β</td><td> IFN-γ, IL-4</td><td>IL-17, -21, and -22</td></tr><tr><th>T<sub>reg</sub></th><td>TGF-β, IL-2</td><td>IL-6 </td><td>TGF-β, IL-10, -35</td></tr></tbody></table><br><br>Th1 and Th2 cytokines both keep naive cells away from the Th17 path.
```

## sh-1791743349160 — fonte 1520715124462

**Text** — cópia NEBLI viva traduzida/reescrita na aula de origem; associada aqui sem alteração

Antes:
```html
<b>Acute inflammation</b> typically results in <u>resolution and healing</u>, which is mediated by {{c1::<b>IL-10</b>}} and {{c2::<b>TGF-β</b>}}
```
Depois:
```html
<b>Anti-inflammatory cytokines</b> that suppress macrophage activation include {{c1::IL-10}} and {{c1::TGF-β}}.
```

**Extra** — verso reescrito na aula de origem; associado aqui sem alteração

Antes:
```html
<img src="27997ca2438322a2cd84d4b3a4f8c8ef.webp" width="800px">
```
Depois:
```html
IL-10 suppresses inflammatory cytokine production. TGF-β restrains immune activation while promoting matrix deposition, linking resolution to repair.<br><br><img src="im65-m1m2.png" style="display:block;width:100%;max-width:1050px;height:auto!important;max-height:none!important;margin:18px auto 8px">
```

## sh-1792166975493 — fonte 1487470217383

**Extra** — verso reescrito na aula de origem; associado aqui sem alteração

Antes:
```html
- Fas-FasL interaction is required for <b>thymic medullary <u>negative</u> selection</b><div><br>- Failure of Fas-FasL leads to <u>failure</u> of <b>clonal deletion</b> during negative selection of T-lymphocytes</div><div><br><div>- This can eventually lead to <u>increased</u> number of <b>self-reacting lymphocytes → lymphoma</b><br><div> </div></div><br><img src="d9e71276611a864f542f4ed7c254f6af.png" height="500" style="width: 982.805px;"><br><span style="font-size: 10pt;"><em>Image licensed by <a href="https://physeo.com/">Physeo</a> and used with permission. Purchase full access <a href="https://physeo.com/#sign-up">here</a>.</em></span></div>
```
Depois:
```html
- Fas-FasL interaction is required for <b>thymic medullary <u>negative</u> selection</b><div><br>- Failure of Fas-FasL leads to <u>failure</u> of <b>clonal deletion</b> during negative selection of T-lymphocytes</div><div><br><div>- This can eventually lead to <u>increased</u> number of <b>self-reacting lymphocytes → lymphoma</b><br><div> </div></div><br><img src="d9e71276611a864f542f4ed7c254f6af.png" height="500" style="width: 982.805px;"></div>
```

## sh-1791625435108 — fonte 1487116960234

Sem alteração nos campos de conteúdo.

## sh-1791625434757 — fonte 1487116967325

**Extra** — verso reescrito na aula de origem; associado aqui sem alteração

Antes:
```html

```
Depois:
```html
- CD25 is the IL-2 receptor α chain
```

## sh-1791625423932 — fonte 1486952730716

Sem alteração nos campos de conteúdo.

## sh-1791625424057 — fonte 1486952733427

Sem alteração nos campos de conteúdo.

## sh-1791625435783 — fonte 1487815275467

**Extra** — verso reescrito na aula de origem; associado aqui sem alteração

Antes:
```html
IPEX stands for <b>I</b>mmune dysregulation, <b>P</b>olyendocrinopathy, <b>E</b>nteropathy, <b>X</b>-linked
```
Depois:
```html
FOXP3 programs regulatory T cells. Without functional Tregs, self-reactive lymphocytes escape peripheral suppression, producing the enteropathy, endocrinopathy and systemic autoimmunity of IPEX.
```

## sh-1791625435233 — fonte 1487116971703

**Text** — cópia NEBLI viva traduzida/reescrita na aula de origem; associada aqui sem alteração

Antes:
```html
<div>Activated <b>regulatory T cells</b> produce {{c1::<b>IL-10</b>}},<b> </b>{{c2::<b>IL-35</b>}}, and {{c2::<b>TGF-β</b>}} (anti-inflammatory cytokines)</div>
```
Depois:
```html
<div>Activated <b>regulatory T cells</b> produce {{c1::<b>IL-10</b>}},<b> </b>{{c1::<b>IL-35</b>}}, and {{c1::<b>TGF-β</b>}} (anti-inflammatory cytokines)</div>
```

## sh-1791625432907 — fonte 1487116955601

Sem alteração nos campos de conteúdo.

## sh-1791625433432 — fonte 1487116864321

Sem alteração nos campos de conteúdo.

## sh-1791625433608 — fonte 1487116895205

Sem alteração nos campos de conteúdo.
