# Fila de regeneração dos Tabs (29/11)

Davi, 29/11: “faz uma lista para refazermos todos os feitos no padrão antigo para tudo ficar como hoje, um pouco mais aprofundado, sem só repetir o card, realmente explicando o que há ali (seguindo a lógica de primeiro parágrafo explicar o cloze, poder ter tópico, último aprofunda em algo específico lateral...)”.

Inventário de 16893 cards de estudo (`inventario-2026-11-29.json`): padrao_antigo 12959, padrao_antigo_e_card_alterado 3232, atual 523, card_alterado 93, faltando 75, revisar 11.

**Fila: 16295 cards em 1574 lotes de até 12, por deck** (`fila.json`). Ordem: cards não suspensos antes; dentro deles, primeiro os que mudaram depois do Tab (o texto pode não bater mais com o card), depois o padrão antigo; UC07 → UC03 → UC08 → UC19 → UC21 → UC02 → UC01.

| UC | ativos | suspensos |
|---|---:|---:|
| UC07 | 1464 | 1744 |
| UC03 | 2172 | 3281 |
| UC08 | 902 | 388 |
| UC19 | 571 | 18 |
| UC21 | 0 | 377 |
| UC02 | 12 | 2395 |
| UC01 | 1 | 2482 |
| ? | 455 | 33 |

Como rodar cada lote: `python3 -m nebli.explicacoes gerar "cid:<ids>" --base <base de trabalho> --refazer --backend claude`, ler os pares, publicar com `publicar-base --substituir`, marcar o lote como `publicado` em `fila.json` (GUIA-EXPLICACOES-TAB, “Regeneração integral com feedback progressivo”: primeiros lotes com amostra no chat para Davi calibrar).
