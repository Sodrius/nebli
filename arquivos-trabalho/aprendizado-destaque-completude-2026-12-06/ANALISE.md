# Negrito, sublinhado e deck incompleto: o que Davi quer (06/12/2026)

Pedido (F-20261206-CLAUDE-01): “aprende como é um bom negrito e sublinhado especialmente, tá tendo mt desse erro / isso e deck incompleto são os que mais há”.

Base: 130 falas de Davi sobre destaque e 71 sobre falta de card, no banco de exemplares (`flashcards/exemplares/exemplares.jsonl`), com o texto antes e depois de cada correção. Duas famílias revistas por um agente independente, que abriu os cards (`PROPOSTA-FAMILIAS.json`).

## 1. Negrito e sublinhado

### O princípio, nas palavras dele

> “o negrito deve direcionar o meu olhar para aquilo que me ajuda a acertar o card mais fácil, que não é o que tem sido feito” (1794688986933)

### O que mudou e o que continua errando

- **Até 25/11 o erro era de presença.** Faltava negrito na resposta. Em 100 das 149 versões reprovadas, alguma lacuna estava sem negrito. A causa era uma regra antiga do pipeline que proibia negrito dentro da lacuna. A trava de 26/11 (`lint_cards.check_v21_destaques`) resolveu isso.
- **Depois de 26/11 o erro passou a ser de lugar.** A trava só confere se há negrito na lacuna e *algum* destaque fora dela. As correções passavam na trava, mas o destaque caía no lugar errado e Davi remarcava:
  - linha de organizador sem pista própria (`Th1: {{c1::IFN-γ}}`, fala “sublinhado”, 1794506376871);
  - sublinhado numa oração longa (`<u>terminal portal venules and hepatic arterioles</u>`, na versão marcada de 1792659607326);
  - destaque no assunto, e não no que faz acertar (`Dois peritônios alcançam o <b>colo transverso</b>`, 1794688986933).
- **Causa que estava escondida:** a rubrica do revisor de comentários (`config/revisor-autorais.md`) ainda dizia “Não acrescentar negrito manual dentro do cloze”. O revisor aprovava, ou pedia, o padrão que Davi corrige. Corrigida hoje.

### Como é o bom destaque (das edições e elogios de Davi)

| Card | O que ensina |
|---|---|
| 1795111511021 “NEGRITO BOM CARD” | `Blood converging on one <u>central vein</u>: {{c1::<b>classic lobule</b>}}`: no organizador, cada linha tem a pista sublinhada e a resposta em negrito. O título nomeia o eixo. |
| 1791625427907 “MELHOREI O NEGRITO” (edição dele) | `<b>Lymph-node</b> homing` × `<b>Peripheral-tissue</b> surveillance`: quando a pista da linha é o qualificador que separa uma linha da outra, ela vai em negrito. |
| 1794245993191 “olha como negrito tá ruim, vou arrumar” (edição dele) | Ele sublinhou `tronco e da musculatura proximal`, o achado que leva a “medial”. A pista pode ser um sintagma nominal curto. |
| 1794322622946 “ESTOU GOSTANDO… TEM QUE JÁ SAIR ASSIM DO PIPELINE” | `{{c1::<b>anal membrane</b>}} <u>persists</u>`: um verbo isolado pode ser a pista. As estruturas que distinguem o card ficam em negrito. |
| 1793784423639 “NEGRITO ZUADO: melhorei” | A pista de cada linha virou ela mesma uma lacuna (c2), e a resposta (c1) ficou em negrito. |

### Teste do olhar (agora no revisor v22 e no de comentários)

1. Lendo só os destaques, sabe-se do que o card trata e qual é a pista?
2. Qual palavra destacada, lida sozinha, mais ajuda a acertar? Tem de ser a sublinhada.
3. A resposta está em negrito em toda lacuna? Em organizador, há uma pista por linha? O assunto não é o único destaque?

### Trava ou aviso

Nem tudo dá para medir. Qual palavra induz a resposta é julgamento, e por isso fica com o revisor. O que dá para medir virou aviso no gate 4 (`lint_cards.avisos_destaque`, com teste). O aviso aparece na corrida, mas não trava. Ele aponta três casos:

- linha de organizador sem pista destacada: aparece em 53% dos organizadores reprovados por negrito e em 0% dos editados ou elogiados por ele;
- sublinhado com mais de 5 palavras (a edição de Davi tinha 5);
- quatro ou mais destaques fora da lacuna num card que não é organizador.

O aviso não virou trava porque modelos elogiados por outros motivos também têm linha sem pista (por exemplo, listas em ordem como o ciclo viral). Uma trava reprovaria card bom.

## 2. Deck incompleto

### Que falta Davi aponta

Quase nunca é uma lâmina sem card, porque a lista página a página já cobre isso. O que falta são os **cards de ligação**:

| Tipo | Falas (nid) |
|---|---|
| Visão geral ou organizador de um conjunto já cobrido em cards soltos | hormônios gástricos (1790999836655), CRISPR (1791630174794), cerebelo (1792697440304), os 3 lóbulos do fígado (1792659607326), inervação do TGI (1795688941510) |
| Contraste de um par que se confunde | “FALTA UM CARD QUE SEPARA H1 E H2” (1791014715800); hemaglutinação × inibição (1793199678680); aferente × eferente (1792572870667) |
| O básico que a aula pressupõe e a prova cobra | simpático × parassimpático (1794791912794); o que inerva cada órgão (1795688936884, 1792697328203); anatomia dos ductos pancreáticos (1792659601976) |
| Acervo do tema e material de veterano | “puxa do anking se tiver faltado card do tema” (1794491888419); “faltando vários IOs nesse deck, de coisas que estão em apostila de veterano” (1794495628993) |
| Profundidade | “deck está raso!!! falta o porquê, não só o final” (1791780602055) |

E a regra de como corrigir: “quando digo que falta um card, não tira esse e transforma no outro, só adiciona o outro” (1791780605649).

### O que mudou

- **Pipeline, passo 2:** antes de congelar a lista, entram os cards de ligação (visão geral, contraste, básico, IO do veterano), cada um como item.
- **Revisor v22, item 3:** confere esses quatro tipos e propõe o card que falta.
- **Família `cobrir-o-que-a-prova-pede`:** sobe para prioridade 1. Modelo: 1794790684914, a inervação da língua que Davi melhorou e mandou repetir (“FAZ IGUAL FIZ NO OUTRO”).
