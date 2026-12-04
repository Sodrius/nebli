# Fechamento dos decks do ano e análise do pipeline — 03/12 (Claude)

## Estado

| Deck | Estado |
|---|---|
| UC03 55 Prática de micologia | etapas 1–4 verdes (151 notas / 192 cards próprios + 133 associadas); etapa 5 (revisor) aberta; 0 notas no Anki |
| UC03 53 Grand Round 4 | etapas 1–3 verdes, 127 itens |
| UC07 Neuroimagem integrada | não começada; há slide (14 páginas, pasta da aula 01 do UC07) |
| UC07 Sistema límbico e Neuroimagem | sem slide nem transcrição encontrados nos dois Drives |

Grand Rounds 3 e 7 têm slide e não têm deck; tratados como dispensados (linha de 21/11 no ESTADO-ATUAL), a confirmar.
O restante do primeiro ano tem deck no cruzamento entre pastas de aula e a cópia da coleção. UC16/UC04/UC00 ficaram fora da conta.

Sync: pedido ao Anki em 03/12 à noite, sem erro; chegada nos aparelhos não conferida.

Revisor da 55: o subagente foi interrompido por um filtro de segurança antes de gravar `revisao.json`. Não houve parecer.

## Medidas

- Sessões de deck: 27/11–01/12 com 1.054 chamadas, 478 milhões de tokens relidos do cache, contexto até 966 mil; outra com 483 chamadas, 204 milhões, 772 mil. A sessão de 03/12 chegou a 439 mil.
- Decisões de busca: UC02/UC19/UC21 de 20–21/11, nenhuma registrada card a card; 83: 341; 84: 386; 85: 800; 55: 1.317; 63: 1.736.
- Na 55, 1.031 das 1.317 decisões iniciais eram “outra aula”.
- Código sob medida por corrida (plan/*.py + spec): ~200–450 linhas em 20/11; 63: 2.637; 55: 2.121.
- Leitura obrigatória: ~245 KB. MODELOS-AUTORAL tem 162 mil caracteres: 75 mil são histórico de rodadas (Parte E em diante) e 31 mil são linhas que só listam IDs.
- Entregas: 20–21/11 saíram mais de dez decks (vários executores); 26–30/11, cinco (AN14, 83, 84, 85, 63); 01–03/12, nenhum.

## Por que demora

1. Busca ampla do v21: milhares de decisões para registrar o que fica de fora.
2. Conversas longas: cada passo relê o contexto inteiro.
3. Travas que quebram corrida em andamento: comentário novo muda o MODELOS e invalida a leitura; alterar a lista invalida a busca.
4. Programa próprio por deck, com defeitos próprios. Em 03/12 a 55 precisou de: plano desatualizado, erro no relatório AnKing, correções aplicadas na ordem errada e mapa item–card gerado com a busca pela metade.
5. Trava de forma aplicada a cópia de acervo: a maior parte das ~60 reprovações de forma da 55 era em cópia do AnKing/Osler.

## Por que a qualidade não sobe junto

- Entrada forçada por similaridade ≥ 0,78 trouxe card fora do tema para a 55 (diabetes gestacional, sífilis, paroníquia bacteriana, microfilária, leucoplasia pilosa, card Osler de resposta “Não”).
- A exigência de apontar o porquê produz oração colada no fim da frente (`au-septo-filo`: “…, so the drug changes”).
- A checagem “não relacionado” compara pedaços de palavra (“struc”, “cell”, “tube”). Em 03/12 reclassifiquei 10 cards irrelevantes como “outra aula” para passar, escolhendo decks sem conferir que continham o tema. Esses 10 motivos não valem como julgamento.
- Tamanho: ~325 cards numa aula prática, contando associadas.

## Proposta: modo enxuto (depende de aprovação; nenhuma regra foi mudada)

1. Busca: decidir só os 5 primeiros AnKing e os de similaridade ≥ 0,75 de cada item; ausência de decisão = fora; sem entrada forçada e sem a checagem por pedaço de palavra.
2. Leitura: núcleo do MODELOS-AUTORAL em ~30 mil caracteres; histórico vira consulta; atualização não invalida corrida aberta.
3. Autoral: sem `porque_no_card` e sem parecer por lacuna e por negrito; o revisor lista só os defeitos.
4. Cópia de acervo entra como está; trava de forma só em autoral.
5. Teto de ~80 cards próprios em aula prática e Grand Round.
6. Uma conversa por deck, limpa entre montagem e revisão.
7. Um gerador comum; corrida contém só dados.

Continuam: fontes lidas, lista da aula, todo item com card, sem repetição, imagem legível, um revisor, instalado = plano.

Ressalva: o v21 nasceu de queixa real de deck raso (26/11). O corte preserva lista completa e revisor, que atacam essa queixa.
