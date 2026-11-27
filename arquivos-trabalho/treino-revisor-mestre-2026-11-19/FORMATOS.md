# Revisor Mestre — comparação de formatos

Quatro execuções novas no mesmo backend, com os mesmos 23 cards. O gabarito ficou oculto nas chamadas. A bateria já havia sido usada na rodada anterior, então os resultados são de regressão comparativa. Os 17 exemplos apresentados no primeiro formato têm IDs distintos dos casos avaliados. Taxas usam 16 críticas e sete elogios como denominadores. Abstenção não conta como acerto.

| Formato | Acertos | Defeitos detectados | Falsos alarmes | Abstenções | Tokens totais |
|---|---:|---:|---:|---:|---:|
| Exemplos reais rotulados no prompt | 12/23 (52%) | 9/16 (56%) | 4/7 (57%) | 1 | 21.360 |
| Simulação da recuperação com lacuna tapada | 11/23 (48%) | 7/16 (44%) | 3/7 (43%) | 0 | 20.196 |
| Acusação e defesa antes do veredito | 8/23 (35%) | 4/16 (25%) | 3/7 (43%) | 1 | 23.523 |
| Rubrica curta de três critérios | 10/23 (43%) | 5/16 (31%) | 2/7 (29%) | 0 | 22.896 |
| Referência anterior, dois especialistas | 12/23 (52%) | 9/16 (56%) | 4/7 (57%) | 0 | 41.327 |

**Decisão.** O formato com exemplos rotulados é o candidato de menor custo entre os empatados no melhor resultado. Usou 52% dos tokens dos dois especialistas. A rubrica curta poupou dois cards elogiados a mais, com perda de quatro detecções. Usá-la como segunda conferência de achados é uma hipótese a medir, sem assumir que o efeito se mantém caso a caso. Nenhum formato alcançou o critério de entrada no pipeline.

**Preferência em pares.** Os dois formatos retomados, recuperação e defesa, escolheram 0/4 versões preferidas em duas apresentações de cada uma de duas notas. A escolha foi consistente quando a posição mudou. Um par compara trechos de extensão e contexto diferentes na fonte histórica, o que confunde o efeito do formato. O outro par mostra que o destaque no contexto continuou sendo escolhido sobre o destaque na informação discriminante. Para calibrar preferência, recuperar a frente completa de ambas as versões, rotular a dimensão realmente aprovada e reservar casos novos.

Outputs, predições, tempos, abstenções e tokens em metricas.json e nos JSONs das chamadas. O teste novo se restringe a cards e pares. O pipeline e o Anki permanecem no estado anterior.
