# Calibração do revisor NEBLI — 15/11/2026

Pedido de Davi: “roda analisando os comentários que já deixei e melhoras em cards anteriores, a partir disso calibra um revisor para rodar em todo pipeline / calibra de verdade” e “compara com vários comentários diferentes e também com cards que foram leech, para evitarmos leech”.

## De onde saiu a rubrica

| fonte | tamanho |
|---|---|
| comentários únicos de Davi | 714, em 588 cards |
| cards que ele elogiou (Modelo no MODELOS-AUTORAL) | 56 |
| cards em leech no Anki | 230 cards / 169 notas |
| cards de retenção alta (10+ revisões, 0 lapsos) | usados como positivos |

Defeitos por nº de cards afetados: imagem 222 · verso 66 · escrita 59 · negrito 51 · organizador 36 · lacuna 34 · não ensina 29 · contexto/sigla 21 · repetição 18 · fora da aula 17 · precisão 16 · resposta visível 16 · tamanho 13.

## Medição — card isolado (gabarito: frase inequívoca de Davi)

| rodada | defeitos pegos | padrão certo | falso alarme |
|---|---|---|---|
| 1 (rubrica em prosa) | 46% | 23% | 25% |
| 2 (gabarito com ruído, leech em card solto) | 37% | 50% | 29% |
| 3 (gabarito curado + casos reais na rubrica) | **61%** | **91%** | **14%** |

Correções que vieram da medição, não da intuição:
- **Negrito sozinho não reprova**: metade dos cards que Davi aprova e retém não tem negrito.
- **Radical só entrega quando a frente repete a palavra sem acrescentar relação**. `HDAC inhibitors → deacetylated` e `Dermatophytes → keratinase` são elogiados por ele; `colo transverso → mesocolo transverso` é entrega.
- **Prosa não calibra modelo; exemplo calibra.** O salto de 23% para 91% no acerto do padrão veio de embutir na rubrica o card como estava e a frase de Davi nele.

## Medição — leech (deck 58 Multiplicação viral, 97 cards, 14 leeches reais)

O que **não** prevê leech (medido entre 169 notas em leech e 106 de retenção alta): palavras na frente (16 × 15), número de lacunas (1 × 1), ter imagem (69% × 47%), ter negrito (85% × 75%), ser fato isolado (50% × 69% — os que grudam têm *mais*).

O que prevê: **cruzamento entidade × atributo**. Deck que ensina muitas entidades e cobra o mesmo atributo de cada uma produz pares que se misturam, com ou sem discriminador na frente.

| rodada | o que entregou | leeches apontados | precisão |
|---|---|---|---|
| 1 (só “família sem discriminador”) | 26 cards | 6/14 (43%) | 23% |
| 2 (+ cruzamento entidade × atributo) | 56 cards | 10/14 (71%) | 18% |
| 3 (+ priorização, 16 cards) | 16 cards | 6/14 (43%) | 38% (2,6× o acaso) |

**Leitura correta da medida:** prever *qual* card da família vira leech é quase sorte. O que importa é achar o **cruzamento**: 10 dos 14 leeches (71%) caem em cruzamentos que o revisor identifica, e a entrega útil é o organizador que os absorve — quatro organizadores propostos cobrem 8 cards de antivirais, 4 de local de replicação, 2 de polimerase e os avulsos de HA × NA.

**Achado extra:** 2 dos 14 leeches são organizadores grandes (quatro lacunas em índices cruzados). Organizador também vira leech quando cobra combinações demais.

## O que ficou ligado

- `config/revisor-calibrado.md` — a rubrica (defeitos na ordem medida, casos reais, o que não reprovar, seção 14 do leech em cinco camadas).
- `config/revisor-unico.md` — o revisor do passo 5.1 lê a rubrica antes de julgar e devolve `risco_leech` priorizado e as métricas do deck.
- MEMORY §8 e FEEDBACKS F-20261115-CLAUDE-02.

## Como recalibrar

`python3 classificar.py` (padrões) → `montar_teste3.py` (conjuntos cegos) → revisor → `medir2.py`. O corpus de comentários cresce a cada rodada de comentários de Davi; refazer quando chegar leva nova.
