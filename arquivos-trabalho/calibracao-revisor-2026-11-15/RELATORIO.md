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

---

# Segunda rodada — 15–16/11 (F-20261115-CLAUDE-03)

Pedido: pegar mais defeitos, cruzar revisores (2 Sonnet + Opus, 3), simular o gosto de Davi; meta de 80% dos defeitos com 10% de alarme; prioridade para indução, negrito e imagem; “tudo que já deixei comentado tem que ser pego”.

## Vícios do teste anterior, corrigidos

1. **Vazamento:** os exemplos da rubrica vinham do mesmo corpus do teste. O revisor holístico, que parecia pegar 61%, pega 31–41% em cards que a rubrica nunca viu. Agora os dados se dividem por nid em três partes: ensina, ajuste, prova final.
2. **Texto já corrigido como “defeituoso”:** parte dos comentários foi capturada depois do conserto. Só entram cards cujo texto ruim é certo: comentário anterior à correção (52), Antes/Depois do GUIA-3 (10), ✗ do MODELOS-AUTORAL (2). Total: **64**.
3. **Positivos de estilo diferente:** os “bons” eram AnKing originais e os “ruins”, autorais. Agora os bons são autorais que Davi viu 5+ vezes sem errar nem comentar, mais os Modelos elogiados.
4. **Negrito e imagem fora do teste:** o corpus foi salvo sem HTML. Criado o teste de card vivo: 76 notas que Davi marcou (comando de imagem/comentário/escrita ou comentário pendente) e ainda não foram consertadas, com frente, verso e figuras.

## O que foi testado (texto)

| técnica | resultado |
|---|---|
| revisor holístico só com a rubrica | 31–41% dos defeitos, 8% de alarme |
| checklist binário (8 perguntas, evidência citada) | 59–72% → **85%** com vizinhos e antes/depois |
| simulação de Davi (aluno / tempo / vizinho / comentário) | 60–85% |
| caçador de escrita, não-ensina e contexto | 40–55%, alarme 8–18% (quando reprova, quase sempre acerta) |
| 3 Sonnets, qualquer um reprova | 79–90% dos defeitos, 26–41% de alarme |
| 3 Sonnets, maioria | 52–62%, 18–26% |
| 2 ou 3 Sonnets + **Opus organizando** | 62–72% com 14–17% numa rodada; **65% com 21%** na seguinte — cortou 5 defeitos reais em 7 cortes |
| gravidade no checklist (grave/leve) | só graves: 44–50% com 3–5% de alarme |
| pares antes → depois + 4 vizinhos por card + lint | levou o checklist de ~60–72% para 85% no ajuste |

## Prova final de texto (parte nunca usada para ajustar: 25 defeitos, 40 bons)

| arranjo | defeitos | alarme | alarme em elogiados |
|---|---|---|---|
| checklist, só graves | 44% | 5% | 6% |
| checklist E simulador | 56% | 15% | 12% |
| simulador | 60% | 20% | 19% |
| checklist, graves + leves | 76% | 30% | 38% |
| checklist OU simulador | **80%** | 35% | 44% |

**Meta de 80% / 10% não atingida.** Com 25 defeitos, cada número tem margem de ±15–20 pontos.

## Card vivo inteiro (49 marcados e pendentes, 43 autorais não marcados)

| especialista | pegou do seu tema | reprovou dos não marcados |
|---|---|---|
| imagem (abre toda figura) | 15/26 (58%) | 23% |
| verso | 11/26 (42%) | 9% |
| frente: escrita 2/6, negrito 1/2 | — | 14% |
| os três juntos | 36/49 (73%) | 40% |

Medidas simples não separam o que Davi marca: verso (mediana 24 palavras nos marcados × 14 nos não marcados), card sem figura (45% × 57%), figura repetida em 3+ notas (21% × 20%). Ele marca pelo conteúdo — “o verso explica o processo?”, “esta figura mostra o que a lacuna cobra?”.

Imagem repetida, medida exata: **73 figuras em 4+ notas do mesmo deck, 503 notas** (uma em 35 cards de Hipersensibilidade, outra em 27 de Distúrbios do sistema imune).

## Por que travou, e o que destrava

- **Pouco rótulo certo:** 64 defeitos de texto com o texto ruim preservado; para imagem e verso, comandos sem a frase do porquê.
- **“Bom” é rótulo fraco:** autoral nunca comentado não é autoral aprovado. Vários “alarmes falsos” têm defeito pelas regras do próprio Davi (lacuna em adjetivo, resposta que sai sozinha).
- **O gosto tem exceções que regra não pega:** ele elogia card rápido que retoma várias coisas mesmo com defeito pequeno (nistatina, memória T).

O que destrava é rótulo: ~60 cards julgados por Davi (aprovo / comentaria + motivo), escolhidos entre os que os revisores discordam.

## O que ficou ligado

`nebli/revisor_entrada.py` (lint, figura repetida, vizinhos) · `config/revisor-casos.json` (64 reprovados com frase e conserto, 55 elogiados) · `config/revisor-calibrado.md` (verso e imagem recalibrados; organizador + avulso convivem) · `config/revisor-unico.md` (duas lentes, card inteiro, gravidade).

Fontes consultadas: Autorubric (arxiv.org/html/2603.00077), relato de checagem binária por critério (dev.to/ethanwritesai), guia de juiz LLM (futureagi.com), manual do Anki sobre leeches (docs.ankiweb.net/leeches.html), Anki Review-Finder (forums.ankiweb.net/t/71341).
