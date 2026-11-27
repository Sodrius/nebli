# Suspensões estudadas e decisões para os próximos decks — 31/10/2026

## Método e limite da inferência

Fonte congelada: `snapshot/cards.json`, `snapshot/notes.json`, `snapshot/reviews.json` de 31/10 às 11h09, mais os comentários vivos lidos em `live-review.json`. Comparei apenas cards com `reps > 0`, sem atribuir a autoria da suspensão. `queue = -1` indica card suspenso; as tags `NEBLI::retirado...` identificam retiradas explícitas do pipeline. Uma suspensão, isoladamente, não diz se a razão foi qualidade, carga, prova ou preferência. Os exemplos abaixo só sustentam uma lição quando existe comentário direto ou par correspondente.

| Grupo | Estudados sem tag de retirada | Suspensos | Proporção descritiva |
| --- | ---: | ---: | ---: |
| UC03, autorais | 335 | 119 | 35,5% |
| UC03, AnKing | 630 | 210 | 33,3% |
| UC08, autorais | 138 | 40 | 29,0% |
| UC08, AnKing | 381 | 32 | 8,4% |
| UC19, autorais | 15 | 14 | 93,3% |
| UC19, AnKing | 47 | 41 | 87,2% |

No total, 670 cards estudados estavam suspensos; 79 tinham tag de retirada do pipeline. As proporções não controlam aula, dificuldade, idade do card ou reorganização. Em especial, a UC19 teve substituição por deck-prova: sua taxa alta não serve como indicador de escrita ruim. A diferença UC08 autoral × AnKing justifica inspecionar os autorais, mas não condena os 40 individualmente.

## Casos com evidência direta

| Suspensão e comentário | Par ou estado ativo | Lição verificável |
| --- | --- | --- |
| 1791629587272 (B imatura) e 1791629587023 (pró-B) foram estudados e suspensos; Davi escreveu “tem que ter um card que organiza isso progenitor immature naive ... mt nome sem agrupar eles”. | 1792487516279 reúne as etapas da maturação B com marcador de cada uma; os avulsos têm tag de retirada por duplicação. | Para uma sequência de estados, planejar primeiro um organizador com critério visível. Conferir cobertura de cada avulso antes de aposentá-lo. |
| 1792677734151, lista de “symmetry / Envelope / Size”, está suspenso após 11 revisões; Davi escreveu “indução raca”. | 1792695019413, marcado X, explica ligação ao receptor → tropismo em uma cadeia causal curta. | Rótulos sem relação não induzem bem. Para um princípio viral, usar ação, mecanismo e consequência; preservar apenas os detalhes estruturais que a aula de fato cobra. |
| 1792713410554, veias paraumbilicais e cabeça de medusa, está suspenso após 8 revisões; Davi escreveu “seria melhor se fosse mais específico nas veias”. | 1792713409954, marcado X, organiza quatro regiões de anastomose portossistêmica e liga cada uma à manifestação. | Antes de outro card vascular, conferir se a pergunta nomeia os vasos e se o organizador existente já cobre o fato. Não inferir que o X aprovou todos os cards vizinhos. |
| 1792787428653, fatores de padrão da infecção viral, suspenso com “card ruim, indução fraca”, recebeu tag de duplicação. | 1792787420154, editado por Davi e elogiado, organiza padrões agudo, latente, persistente e progressivo pelo comportamento do vírus. | Não criar uma segunda lista genérica de fatores quando o card ativo já dá categorias úteis e critérios de distinção. |
| 1791557943483, card de pseudo-hifas de Candida, suspenso com reclamação de que outro card cobra a mesma coisa. | 1791630907544, ativo com 14 revisões em Micoses sistêmicas, cobra a morfologia de Candida; 1792173499620, novo na aula de fungos, cobra o que é pseudo-hifa. Os dois últimos têm alvos próximos, mas a definição da estrutura é distinta do diagnóstico. | Busca AnKing não basta: comparar as notas NEBLI vivas, distinguir alvo morfológico de alvo diagnóstico e justificar cada card no mapa de cobertura. |

## Mudanças no pipeline

1. Antes de um deck novo, mapear o conjunto da lâmina e procurar card ativo equivalente na aula; a tabela de cobertura precisa dizer se o novo card acrescenta uma recuperação diferente. Os casos de célula B e Candida são exemplos de aceitação e reprovação.
2. Toda frente deve funcionar fora do deck. Os comentários “não fica claro que é de gastro”, “faltou falar ... granuloma” e “cenário de invasão viral” viraram correções textuais e gate para os padrões objetivos de granuloma e desnudamento viral.
3. O alvo do cloze precisa ser um termo ou relação que a aula pede, não palavra inferível. O gate v10 recusa `scarcest`, `viral material` e cloze mal fechado; o revisor deve conferir o restante.
4. Figura só conta quando mostra o alvo cobrado e é legível no celular. “IMAGEM” ou q/w/e/r continua pendente até conferir o arquivo e renderizar o card, mesmo se o texto tiver sido corrigido.
5. Para usar uma suspensão como exemplo de qualidade, anotar o comentário literal, a nota alternativa ativa, o trecho da aula e o estado de retirada. Sem esses quatro elementos, ela entra apenas como pista para investigar.

Comentário adicional em 1792695055212 (“card meia boca”): o card misturava saída de vírions livres com fusão entre células. Foi reescrito para ligar vírus sem envelope à lise usual, envelopados ao brotamento e sincícios à propagação direta; ambos os irmãos mantiveram ID e estado. A qualificação “usual” é necessária: há saída não lítica de vírus sem envelope, descrita em [revisão de virologia](https://www.microbiologyresearch.org/content/journal/jgv/10.1099/jgv.0.001557). O pedido em 1792677739602 foi atendido em 01/11: o irmão c1 que cobra envelope × modo de saída passou para o deck 57, cuja lâmina 68 mostra brotamento; o c2 sobre sincícios permaneceu no deck 58. O histórico, as bandeiras e o agendamento foram conferidos iguais. Não criar cópia nem deslocar ambos os irmãos numa reaplicação.

O gate automatizado está em `nebli.lint_cards.check_v10_feedback`; testes em `nebli/tests/test_feedback_31.py`. A comparação semântica de duplicatas, a fidelidade à aula e a utilidade da figura continuam exigindo revisão humana com evidência registrada na corrida.

## Decisões após a análise

- **1792677734151:** a crítica à indução fraca atingia uma nota com dois irmãos ainda ativos. Conferidos cards específicos de simetria, capsídeo e envelope no mesmo deck, os dois irmãos ativos foram suspensos; a nota recebeu tag de retirada. O conteúdo de estrutura permanece em perguntas que cobram uma relação, não uma enumeração de rótulos.
- **1792695054792:** a lista de inclusões virais por localização não era exaustiva, como Davi exigiu. O irmão que ainda estava ativo foi suspenso; o card de princípio sobre local de montagem permanece. Não tratar uma lista de exemplos como universo completo.
- **1792786400257/0608:** o pedido de integrador foi atendido no card 1792786399910 do mesmo deck, agora com Dicer, RISC/Argonauta, corte do mRNA e reuso da fita guia. A mesma figura foi conferida nos dois versos comentados, sem criar uma nota duplicada.

Essas decisões foram aplicadas em lotes curtos, com backup, lock de escrita, leitura posterior e sem sincronização enquanto Davi usava o Anki. A análise global e as perguntas para o próximo piloto estão em `ANALISE-GERAL-E-PERGUNTAS.md`.
