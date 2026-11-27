# Revisor Mestre — 20 combinações

Seis leituras independentes por Codex CLI sobre 32 versões históricas. Foram pontuadas seis leituras individuais e catorze regras de união, concordância, filtro, confirmação ou voto. As regras combinadas reaproveitaram as seis saídas. Os juízes receberam frente e Extra com rótulos ocultos. Os registros confirmam ausência de chamadas de ferramenta. Os 17 exemplos do papel E têm IDs diferentes dos casos avaliados. Os 32 casos também têm IDs diferentes dos 23 avaliados na rodada anterior.

Partições de 16 cards cada, com oito rótulos de cada classe. A seleção ordenou por acerto, menos falsos alarmes, mais defeitos detectados e menos tokens. A confirmação avaliou a escolha sem reordená-la. Abstenção conta como caso sem acerto. Os tokens incluem cache e somam os braços inteiros de cada regra, inclusive filtros.

E = exemplos rotulados; R = recuperação; C = conteúdo; F = forma; A = acusação e defesa; Q = rubrica curta. D = defeitos detectados; FA = falsos alarmes; Ab = abstenções.

| ID e método | Acertos seleção | D seleção | FA seleção | Ab seleção | Acertos confirmação | D confirmação | FA confirmação | Ab confirmação | Tokens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| F01 E | 10/16 | 6/8 | 4/8 | 1 | 7/16 | 2/8 | 3/8 | 0 | 23,101 |
| F07 E+R sensível | 10/16 | 6/8 | 4/8 | 1 | 7/16 | 3/8 | 4/8 | 0 | 44,283 |
| F19 E+R+F confirmação por um | 9/16 | 5/8 | 4/8 | 1 | 7/16 | 1/8 | 2/8 | 0 | 65,488 |
| F09 E+C sensível | 9/16 | 6/8 | 5/8 | 1 | 6/16 | 2/8 | 4/8 | 0 | 44,242 |
| F15 E+C+F painel sensível | 9/16 | 6/8 | 5/8 | 1 | 7/16 | 3/8 | 4/8 | 0 | 65,447 |
| F04 F | 8/16 | 4/8 | 4/8 | 1 | 7/16 | 1/8 | 2/8 | 0 | 21,205 |
| F10 E+F concordância | 8/16 | 4/8 | 4/8 | 1 | 6/16 | 0/8 | 2/8 | 0 | 44,306 |
| F16 E+C+F painel majoritário | 8/16 | 4/8 | 4/8 | 1 | 6/16 | 0/8 | 2/8 | 0 | 65,447 |
| F06 Q | 7/16 | 2/8 | 3/8 | 1 | 6/16 | 1/8 | 3/8 | 0 | 21,150 |
| F14 E+Q filtro | 7/16 | 2/8 | 3/8 | 1 | 7/16 | 1/8 | 2/8 | 0 | 44,251 |
| F18 E+R+Q unanimidade | 7/16 | 2/8 | 3/8 | 1 | 7/16 | 1/8 | 2/8 | 0 | 65,433 |
| F05 A | 7/16 | 3/8 | 4/8 | 1 | 6/16 | 1/8 | 3/8 | 0 | 20,816 |
| F02 R | 7/16 | 3/8 | 4/8 | 1 | 7/16 | 2/8 | 3/8 | 0 | 21,182 |
| F12 C+F concordância | 7/16 | 3/8 | 4/8 | 1 | 6/16 | 0/8 | 2/8 | 0 | 42,346 |
| F13 E+A filtro | 7/16 | 3/8 | 4/8 | 1 | 6/16 | 0/8 | 2/8 | 0 | 43,917 |
| F08 E+R concordância | 7/16 | 3/8 | 4/8 | 1 | 7/16 | 1/8 | 2/8 | 0 | 44,283 |
| F17 E+R+Q painel majoritário | 7/16 | 3/8 | 4/8 | 1 | 7/16 | 1/8 | 2/8 | 0 | 65,433 |
| F20 E+C+F+A+Q painel majoritário | 7/16 | 3/8 | 4/8 | 1 | 5/16 | 0/8 | 3/8 | 0 | 107,413 |
| F11 C+F sensível | 7/16 | 4/8 | 5/8 | 1 | 6/16 | 1/8 | 3/8 | 0 | 42,346 |
| F03 C | 6/16 | 3/8 | 5/8 | 1 | 5/16 | 0/8 | 3/8 | 0 | 21,141 |

**Recomendação consultiva: F01.** Empatou com F07 em acerto nas duas partições. Na confirmação, F07 detectou um defeito a mais e gerou um falso alarme a mais, com quase o dobro de tokens. Toda a amostra F01: 17/32 acertos (53,1%), 8/16 defeitos detectados (50%), 7/16 alarmes nos controles (43,8%), uma abstenção. A referência de 80% de detecção e 10% de falso alarme ficou fora do alcance das configurações.

Em uma repetição de F01 com as mesmas entradas, 30/32 vereditos coincidiram e 15/32 acertaram o rótulo histórico.

## Limitações

Dos 16 controles históricos, 14 não têm elogio associado. Um caso elogia uma tabela e outro traz crítica a uma frente anterior, com versão posterior na entrada. Os falsos alarmes medem desacordo com os rótulos históricos, não erro confirmado em cards elogiados. Parte dos casos negativos pede complemento no deck ou comparação com um organizador ausente da entrada. As partições pequenas vêm da mesma calibração antiga e não garantem independência por família. A avaliação não mede completude, imagens nem organização de aula inteira.

[Proposta F01](proposta-F01.md) · [Resultados por caso](resultado.json)
