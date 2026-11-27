# Revisor Mestre do NEBLI

Revisão final consultiva em todo deck novo após treinamento e aprovação na avaliação cega. Julga tanto o que o aluno consegue reconstruir a partir das frentes quanto a fidelidade do conjunto às fontes da aula. A qualidade do revisor é medida contra o feedback de Davi e contra faltas verificáveis em fontes.

## Arquitetura

Proposta inicial de dois agentes independentes sobre a mesma versão congelada do plano, com um relatório único para o executor.

| Papel | Entrega |
|---|---|
| Conteúdo e cobertura | Mapa fonte → relação → frente, fatos incorretos, lacunas, relações superficiais e conteúdo fora da aula |
| Didática e composição | Parecer por card, problemas na sequência, redundâncias e propostas concretas de organizadores |
| Consolidação pelo executor | Achados reunidos por evidência, resolução de conflitos pela fonte e decisão registrada |

A quantidade de agentes é uma decisão experimental. Comparar as configurações abaixo antes de integrar ao pipeline, medindo qualidade, custo e tempo. Preservar o checklist e a simulação da recuperação do fluxo vigente. As medições locais apontam perda de detecção por votação majoritária. Manter achados verificáveis mesmo quando só um papel os viu. [Contrato atual](../../config/revisor-unico.md)

### Configurações a comparar

| Configuração | Como trabalha |
|---|---|
| Atual | Linha de base com as duas lentes do revisor vigente |
| Um agente treinado | Julga conteúdo e didática em passadas separadas |
| Dois especialistas | Conteúdo/cobertura e didática/composição em paralelo, com consolidação por regras |
| Três, com organizador do deck | Acrescenta uma leitura independente da ordem, redundância e qualidade ou falta de cards organizadores |
| Três, com consolidador de pareceres | Os dois especialistas julgam primeiro e o terceiro resolve divergências com evidência e monta o relatório |
| Dois e terceiro sob demanda | Aciona a terceira leitura só em divergência relevante ou falta crítica incerta |

Um organizador **do deck** analisa a composição pedagógica. Um consolidador **de pareceres** revisa as evidências e a apresentação das conclusões. Medir o que cada um acrescenta. Comparar todos sobre as mesmas entradas e registrar chamadas, tokens e tempo. Para os finalistas, testar modelos de famílias diferentes quando disponíveis. Se dois arranjos tiverem qualidade equivalente, usar o de menor custo e latência.

## O que avaliar

- **Cobertura da fonte ao card.** O revisor atual sorteia páginas. O Mestre confere o recorte completo declarado, em lotes com manifesto. Incluir lâminas, figuras, tabelas, fala, exercícios, provas com gabaritos, apostilas, resumos e trechos da bibliografia. Extrair as relações diretamente da fonte antes de olhar a lista congelada, para achar omissões do planejamento. Para cada relação, indicar fonte/página e a frente que obriga a lembrar, com a lacuna ou o alvo do IO. Registrar se é recuperável, parcial, só verso/Tab, ausente, fora do recorte com motivo ou não verificável. Contar associados válidos. Confrontar divergências com as fontes e declarar páginas indisponíveis ou ilegíveis. Medir cobertura com denominador por tipo de fonte.
- **Conteúdo dos cards.** Percorrer autorais, AnKing, IO e compartilhados. Verificar correção, precisão, pertinência à aula, se a frente cobra o mecanismo ou apenas o nome, e se os cards permitem reconstruir o gabarito na profundidade pedida. Para preencher uma falta, verificar o acervo vivo e priorizar AnKing sobre autoral. Distinguir erro factual, falta relevante e preferência.
- **Como cada card ensina.** Mostrar a frente com a lacuna tapada, tentar responder e confrontar uma alternativa plausível. Conferir se um irmão, uma palavra repetida ou o formato entrega a resposta. Julgar se contexto, negrito e sublinhado orientam para o critério certo, se o verso agrega e se a figura mostra o alvo com legibilidade real, incluindo 390 px. Um bom card pode sair com parecer limpo.
- **O deck como conjunto.** Ler na ordem do plano. Verificar pré-requisitos, progressão de princípio a aplicação, concentração em exemplos, redundância de recuperação e formatos que viciam a resposta. Para cada organizador atual ou proposto, apontar seu eixo na fonte, quais relações ele ajuda a recuperar e quais avulsos ainda ensinam algo próprio. Verificar famílias em que falta contraste ou sequência.

Cada achado carrega dimensão, página ou chave/nid, evidência literal ou render, impacto, gravidade e proposta. O revisor pode declarar incerteza indicando qual evidência falta.

## Treinamento antes do pipeline

1. **Montar a base.** Reconstituir a fala de Davi, a versão vista e o aspecto julgado. Usar elogios, críticas e pares antes/depois confirmados. Incluir exemplos de cards bons parecidos com cards criticados para ensinar a distinguir o defeito específico. Separar por família de notas e aula em treino, validação e teste cego.
2. **Treinar fora do fluxo de produção.** Calibrar instruções, rubricas e seleção de exemplos sobre as rodadas históricas. Em cada ciclo, julgar primeiro, revelar o gabarito apenas no conjunto de treino, explicar os desacordos e ajustar a regra ou os exemplares. Usar validação para comparar os arranjos, inclusive o organizador. Começar com aprendizado por exemplos e recuperação de casos, com versões rastreáveis. Fine-tuning de pesos é uma opção futura se o erro residual e o volume de rótulos o justificarem.
3. **Qualificar.** Congelar a melhor configuração e abrir o teste cego reservado, comparando com o revisor vigente. Se falhar, continuar fora do pipeline. Se casos do teste forem usados para corrigir a rubrica, tratá-los como regressão conhecida e reservar novos casos para a próxima qualificação.
4. **Publicar o relatório de qualificação.** Entregar no chat as taxas de acerto e erro, os pontos fracos, o resultado de cada configuração e a razão da escolha. Guardar os resultados por caso, a versão da rubrica e o conjunto avaliado na pasta da avaliação.

## Integração na geração de decks

1. **Etapa 5.** Após passar na qualificação, rodar depois da montagem e antes da instalação, usando a entrada atual de nebli.revisor_entrada acrescida do manifesto, visão em ordem e renders. Registrar hash do plano revisado, versões dos modelos e da rubrica e conjunto de exemplos usados.
2. **Piloto consultivo.** Rodar em todo deck novo do piloto em paralelo com o fluxo vigente. O agente só lê material e grava o parecer da corrida. O executor aceita, ajusta, rejeita ou adia cada achado com justificativa. A indisponibilidade do Mestre aparece no relato. Quando a configuração for promovida, produzir um parecer único compatível com revisao.json e com o gate 11 vigente. Preservar a evidência por lacuna e destaque já exigida.
3. **Versão final.** Após ajustes, conferir as relações e os vizinhos afetados por alterações de texto, figura, ordem ou associação. Vincular ao hash final e conferir a instalação. Entregar relatório completo e sucinto com fontes auditadas, cobertura e limitações, achados, decisões, verificações e pendências. Guardar o detalhe por card e por página na corrida.

## Memória progressiva

Toda skill NEBLI, ao fechar uma rodada, acrescenta a evidência nova do usuário ao histórico. Reaproveitar RODADA.json, nebli.historico_comentarios, FEEDBACKS, MODELOS-AUTORAL e relatos. Cada evento liga fala e marcação literalmente registradas à versão do card que Davi viu, antes/depois quando disponíveis, aspecto aprovado ou criticado, autoria, referência e estado da aplicação. Um card pode ter conteúdo aprovado e formatação reprovada. Um “melhorei” só entra como par de preferência quando as duas versões e a direção forem verificáveis. Ausência de comentário, suspensão e alteração pelo executor ficam como sinais distintos da aprovação de Davi.

A próxima revisão recupera exemplos próximos por disciplina, tipo e defeito. O agente propõe refinamentos da rubrica com exemplar, anti-exemplar e exceções. Feedback entra de imediato no histórico. Regras candidatas passam por regressão antes de substituir a rubrica ativa. Quando Davi mudar uma preferência, registrar contexto e data e seguir a orientação vigente. Conservar o histórico das versões para saber por que cada revisão mudou.

## Prova cega e promoção

1. **Dados.** Reconstituir versões históricas de cards criticados, elogiados e editados por Davi. Remover comentários, tags, rótulos, IDs e nomes de mídia reveladores da entrada do juiz. Preservar o contexto que existia no momento da revisão. Agrupar mesma nota, irmãos e quase duplicatas no mesmo conjunto. Tirar os casos reservados da rubrica e de toda recuperação de exemplos. Casos já conhecidos medem regressão. Separar também uma leva futura de feedback antes de incorporar seus rótulos, para medir generalização.
2. **Três tarefas cegas.** Classificar cards isoladamente, incluindo cards aprovados que o juiz deve preservar. Escolher entre antes/depois validados com ordem alternada e registrar inversões. Auditar pacotes fonte–deck com faltas reais documentadas, controles completos e cópias de teste com uma relação deliberadamente removida da frente ou deixada só no Extra. Identificar os casos construídos no gabarito. Um erro de cobertura só conta como bem detectado se a relação e o localizador estiverem corretos.
3. **Comparação.** Rodar configuração atual e candidata sobre as mesmas entradas, na mesma avaliação. Guardar versões, previsões e custo. Medir detecção de defeitos, rejeição indevida de cards bons, precisão dos achados, concordância de preferência, estabilidade e abstenções. No deck, medir faltas detectadas, falsas faltas, erros críticos que escaparam e precisão de localizador. Mostrar numeradores, denominadores e incerteza por categoria quando houver amostra.
4. **Promoção.** Usar como referência inicial de escrita a meta local de detectar 80% dos defeitos com até 10% de alarme falso. Para cobertura, congelar antes do teste os critérios e identificar as faltas críticas que a configuração precisa encontrar no piloto. Promover a variante que trouxer ganho cego emparelhado, ou menor custo com desempenho equivalente, preservando cards bons e sem perda de cobertura crítica. Com dados insuficientes, manter a configuração vigente. Registrar regressões e acompanhar o feedback novo após a promoção.

## Relatórios e sequência de implementação

O relatório de treinamento traz uma linha por configuração e por versão, com amostra, acertos, falsos positivos, falsos negativos, abstenções, casos críticos e custo. Calcular acurácia como acertos sobre casos rotulados, com abstenção fora do numerador. Mostrar separadamente detecção de defeitos, falsos alarmes sobre cards aprovados e omissões sobre cards com defeito. Em cobertura, reportar os mesmos erros com denominadores próprios de relações realmente presentes ou ausentes. Nos pares, mostrar acerto de preferência e inversões. Reportar também o ganho marginal do terceiro agente, incluindo achados que se perderam na consolidação.

Cada deck recebe seu relatório de revisão. A precisão medida no teste pertence à versão do revisor. No deck novo, separar achados confirmados ou rejeitados pelo executor, itens ainda incertos e feedback posterior de Davi. Quando houver revisão posterior com gabarito, atualizar as taxas observadas no uso e registrar as faltas que escaparam.

Ordem de entrega: inventário e linha de base → treino e comparação de arranjos → qualificação cega e relatório → piloto consultivo em todo deck novo → aprendizado contínuo no fechamento das skills e requalificação quando mudar a configuração.

## Histórico de qualificação

- 19/11/2026. Primeira rodada executada fora do pipeline. A melhor configuração detectou 9 de 16 críticas e gerou quatro falsos alarmes em sete elogios. Sem promoção. [Relatório e dados da rodada](../../arquivos-trabalho/treino-revisor-mestre-2026-11-19/RESULTADO.md)

- Comparação adicional de quatro formatos no conjunto conhecido. Exemplos reais rotulados empataram com dois especialistas e usaram aproximadamente metade dos tokens. Nenhuma promoção. [Relatório de formatos](../../arquivos-trabalho/treino-revisor-mestre-2026-11-19/FORMATOS.md)

- Treinamento focal de negrito, lacuna e cobertura. Preservada a leitura F01 com exemplos. Evidência de cobertura estruturada por fonte e recuperação. [Relatório focal](../../arquivos-trabalho/treino-revisor-mestre-2026-11-19/foco/RESULTADO.md)

- Aprendizado por elogios e críticas, com X confirmado por hash. Acrescentar exemplos positivos reduziu falsos alarmes na amostra, com perda de detecção. Mantida a F01 como referência. [Relatório de contraste](../../arquivos-trabalho/treino-revisor-mestre-2026-11-19/contraste/RESULTADO.md)

## Pesquisa

- O estudo de MT-Bench identifica vieses de posição, extensão e preferência pela própria família do modelo. O AlpacaEval publica a randomização da ordem e avalia o efeito de extensão. No NEBLI isso vira alternância de posições e teste de preferência por versões apenas mais longas. [MT-Bench](https://arxiv.org/abs/2306.05685) · [AlpacaEval no GitHub](https://github.com/tatsu-lab/alpaca_eval) · [Estudo de extensão](https://arxiv.org/abs/2404.04475)
- O Promptfoo ilustra a combinação de verificações determinísticas e rubricas julgadas por modelo. O NEBLI pode usar seus próprios gates para verificações mecânicas e os agentes para julgamento. [Promptfoo no GitHub](https://github.com/promptfoo/promptfoo/blob/main/site/docs/configuration/expected-outputs/index.md)
- As discussões no Reddit ajudam a formular casos a testar. Uma descreve juízes que inventam defeitos em casos corretos, e outra discute frentes que admitem respostas plausíveis fora do domínio pretendido. [Regressão de juízes](https://www.reddit.com/r/LLMDevs/comments/1xgk53a/my_llm_judge_was_less_accurate_than_the_agent_it/) · [Ambiguidade de flashcards](https://www.reddit.com/r/Anki/comments/1g8hdml/)
- O estudo PoLL encontrou ganho com painéis de famílias diversas em seus conjuntos. Estudos de debate relatam resultados dependentes do modelo e da tarefa. Isso justifica comparar especialização, diversidade e arbitragem sob demanda com o fluxo de dois especialistas em casos do próprio NEBLI. [PoLL](https://arxiv.org/abs/2404.18796) · [Debate ou voto](https://arxiv.org/abs/2508.17536)
