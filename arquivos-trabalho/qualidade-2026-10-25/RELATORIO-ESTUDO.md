# Estudo de feedback e qualidade — 25/10/2026 (em andamento)

## Evidência disponível

Snapshot somente de leitura: 5.504 notas, 6.474 cards, 364 notas com comentários, 579 registros históricos, 10.104 eventos de estudo. X ativo: 65 registros, 61 cards ainda presentes. Há 35 textos depois do último CORRIGIDO, mas parte é anotação do executor após o marcador; não são 35 novas reclamações. O relatório mantém estes estados separados.

As versões antigas dos comentários guardavam frente sem HTML e truncada em 200 caracteres. Não é possível atribuir todas as mudanças de formatação nem reconstruir um antes/depois completo. “Melhorei/ajustei” é evidência explícita de edição de Davi; X não identifica o aspecto elogiado e suspensão não demonstra reprovação. O coletor foi alterado para preservar campos completos e hash nas próximas coletas, inclusive mudanças de conteúdo sem novo comentário.

## Dados de revisão: o que permitem dizer

| Grupo | Eventos de revisão | Again | Mediana do tempo |
|---|---:|---:|---:|
| Todos | 4.526 | 22,76% | 4,86 s |
| Autorais | 1.070 | 25,14% | 5,46 s |
| AnKing | 2.503 | 21,77% | 4,79 s |
| Cards com X | 180 | 23,33% | 5,58 s |

São associações descritivas, não efeitos causais de qualidade. Matéria, novidade, intervalo, dificuldade, seleção e suspensões diferem entre grupos; X não é teste de retenção. A amostra não contém revisão com intervalo prévio ≥21 dias. Não permite afirmar melhora de memória a longo prazo, nem ajustar FSRS por esta comparação. Não se alteraram opções de estudo.

## O padrão de qualidade

O ganho principal vem da relação recuperável: contexto que discrimina uma resposta, alvo que vale guardar, Extra que explica uma transição e posição no conjunto. Tipografia facilita localizar contexto/ação; não resgata alvo trivial, vazado ou frase que completa expressão. Um conjunto aprovado pode usar índices diferentes ou polos visíveis por escolha explícita de Davi. O revisor precisa receber essa preferência local sem receber elogios/rótulos do teste.

Casos comentados dimensão por dimensão em `flashcards/projeto/CALIBRACAO-CASOS-2026-10-25.md`, incorporados ao guia único. O guia passou a distinguir registro histórico, versão atual e aprovação. 19 análises específicas de X que faltavam foram acrescentadas; imagem não vista não é descrita como validada.

## Teste cego real

Primeira rubrica: 8 casos, 5 concordâncias com preferência histórica; deixou passar 2 críticas e rejeitou 1 elogio. Ajustes gerais de alvo completo e cloze longo foram feitos antes da reserva.

Reserva sem rótulos: 8 casos, 4 concordâncias; deixou passar 3 críticas e rejeitou 1 edição elogiada. Não editar a rubrica olhando a reserva e depois anunciar estes mesmos casos como novo teste independente. Os gabaritos históricos também não são ouro científico: versão atual e versão elogiada podem diferir, e um organizador elogiado pode ter precisão melhorável.

**Conclusão: revisor implementado, ainda insuficientemente calibrado para ser aprovador único.** É uma segunda leitura obrigatória, junto ao julgamento do executor. Testes de integridade dos pareceres não medem desempenho pedagógico. Não houve fine-tuning de pesos.

## Busca ampla por famílias

Varredura offline em todas as notas do snapshot: 25 autorais com possível resposta visível, 28 com dicas de alternativas, 1 cloze acima de cinco palavras e 552 notas com largura fixa de imagem ≤620 px. São candidatos, não 606 defeitos confirmados; perguntas de comparação podem mostrar legitimamente os candidatos, nomes anatômicos podem repetir radicais, e largura pequena pode ser adequada a uma imagem simples.

Auditoria de mídia: 758 referências, 422 imagens nativas ≥900 px exibidas a ≤620 px. A família de figuras Langman da aula BC10 e a replicação em círculo rolante têm resolução para exibição maior. Imagens/legendas precisam de inspeção e render; largura nativa sozinha não demonstra qualidade.

Correções propostas estão em `correcoes-propostas.json`, ainda sem instalação. Comentários sobre cobertura da P1 e a aula BM46 são tarefas de conjunto, não se encerram com retoque da nota onde o comentário foi escrito.
