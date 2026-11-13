# Relatório AnKing

Comparação com a fonte capturada no build. IDs de origem preservados.

## ak-lambda-cv — fonte 1479430536066

**Text** — a frente original repetia a resposta (increased … {{increased}}) e tinha formatação na lacuna (MODELOS B3 e C1); sentido igual

Antes:
```html
<div><div><b>Conduction</b> <b>velocity</b> is <u>increased</u> when the <b>space (length) constant</b> is {{c1::<u>increased</u>}}</div></div>
```
Depois:
```html
A longer <b>space (length) constant</b> makes action potential conduction {{c1::faster}}
```

## ak-tau-cv — fonte 1479430529292

**Text** — formatação tirada de dentro da lacuna (MODELOS C1); texto igual

Antes:
```html
<div><b>Conduction</b> <b>velocity</b> is <u>increased</u> when the <b>time constant</b> is {{c1::<u>decreased</u>}}</div>
```
Depois:
```html
<b>Conduction velocity</b> is increased when the time constant is {{c1::decreased}}
```

## ak-mielina-lambda — fonte 1479430516390

**Text** — formatação tirada de dentro da lacuna (MODELOS C1); texto igual

Antes:
```html
<div><b>Myelin</b> wraps and insulates axons, thus {{c1::<u>increasing</u>}} the <b>space</b>  (<b>length</b>) <b>constant</b> </div>
```
Depois:
```html
<b>Myelin</b> wraps and insulates axons, thus {{c1::increasing}} the space (length) constant
```

## ak-mielina-tau — fonte 1479430523319

**Text** — formatação tirada de dentro da lacuna (MODELOS C1); texto igual

Antes:
```html
<div><b>Myelin</b> wraps and insulates axons, thus {{c1::<u>decreasing</u>}} the <b>time</b> <b>constant</b> </div>
```
Depois:
```html
<b>Myelin</b> wraps and insulates axons, thus {{c1::decreasing}} the time constant
```
