# Revisor Mestre F01 — operação consultiva

Em cada deck novo e rodada das skills Anki do NEBLI, executar o parecer em uma chamada independente por lote após preparar as mudanças e antes de aplicar. Em pós-prova, revisar as propostas antes de enviar para aprovação e conferir a aplicação aprovada. Toda escrita no Anki segue a autorização e as rotas existentes. O piloto F01 não troca o revisor vigente nem altera o gate 11.

## Preparar e julgar

1. No pipeline, nebli.revisor_entrada prepara também revisor-mestre-entrada.json. Em skill, prepare na pasta da rodada uma lista JSON com ID estável, antes/depois pretendido, contexto, campos, origem, render e objetivos de cada item pertinente, e rode `python3 -m nebli.revisor_mestre preparar <pasta> --entrada <lista.json>`. Para rodada vazia, use lista vazia. Acrescente associados e irmãos relevantes, mesmo quando não forem modificados.
2. Em uma chamada independente por lote, entregue as entradas, exemplos de feedback comparáveis de revisor-mestre-entrada.json e critérios abaixo. Prefira exemplos da mesma dimensão e tipo de nota, incluindo aprovações explícitas quando houver. O executor registra identidade/modelo e ID rastreável da execução. A entrada inteira é material de avaliação.
3. **Cards:** identificar alvo, pista com cloze oculto, alternativa plausível, mecanismo, função de destaques, Extra e legibilidade de imagem. Julgar bom, defeito ou incerto com evidência. Simular recuperação com irmãos quando pertinente. Diferenciar correção factual, preferência explícita de Davi e ajuste editorial opcional.
4. **Deck:** confrontar o recorte material fonte → relação → frente, página por página em lotes. Conferir ordem, redundância e organizadores com contexto. Em complemento pontual, auditar o recorte efetivamente pedido. Relatar fonte ausente ou entrada sem imagem como limitação. Cards adequados ficam preservados. Para lacunas, verificar cobertura viva e priorizar AnKing quando servir.
5. Gravar revisor-mestre-parecer.json com hash_revisado da entrada, estado (concluido, parcial, indisponivel ou sem_itens), modelo, execucao, motivo quando necessário, escopo, fontes cobertas e pendências. Cada achado inclui dimensao, localizador, evidencia, impacto, proposta e gravidade. O executor registra decisao (aceito, ajustado, rejeitado ou adiado) e motivo. Em mudança material, conferir o trecho alterado e os vizinhos na versão final, com registro no parecer.

## Prioridades no parecer

Manter a F01 e seus exemplos rotulados como primeira leitura de negrito e lacuna. A rubrica especializada isolada teve menor detecção nas críticas históricas. As perguntas abaixo estruturam a evidência e orientam a revisão das divergências.

- **Negrito e sublinhado:** mostrar o trecho relevante e dizer qual distinção ele torna visível. Separar destaque genérico ou excessivo do destaque útil na palavra que identifica o critério. A ausência de negrito, sozinha, não é prova de erro. Compare com edições explícitas de Davi antes de reprovar.
- **Lacuna:** ocultar cada ocorrência por índice e registrar a pista que sobra, a resposta que o card pede e a melhor alternativa plausível. Verificar resposta entregue, alvo lateral, respostas demais no mesmo cloze e ambiguidade. Um texto que contém a explicação pode ainda cobrar a palavra menos útil.
- **Completude do card:** identificar qual relação a frente prometeu ensinar e quais elos necessários ficaram genéricos, só no verso ou sem nenhuma frente que os recupere. Usar irmãos e cards associados quando recuperam o elo. A explicação de um detalhe secundário no verso pode ser suficiente para o papel dele.
- **Completude do deck:** extrair as relações do recorte diretamente das fontes antes de conferir a lista do executor. Registrar por página ou seção a relação, as frentes que a exigem e as lacunas parciais ou ausentes. Conferir também referências acessíveis que ainda não constam do inventário e declarar o alcance efetivo do parecer. Um deck com todos os títulos presentes ainda pode deixar etapas, tabelas, exemplos exigidos ou critérios de prova de fora.

## Fechar e aprender

Em rodadas de comentários, consulte e acrescente os aprendizados ao [Markdown cumulativo](../flashcards/projeto/APRENDIZADO-COMENTARIOS.md). Priorize o cruzamento de críticas antigas com elogios e X/gostei posteriores à correção, com data e versão verificadas.

Antes do relatório, rodar `python3 -m nebli.revisor_mestre fechar <pasta>`. O fecho registra a versão do conjunto de exemplos, parecer, decisões e casos novos, com referência à rodada. Relatar números, achados relevantes, pendências e aprendizado, com link para o registro. Se não houve itens ou o agente ficou indisponível, registrar o estado e o motivo, sem simular execução.

Se houve feedback de Davi ligado a uma versão verificável, gravar revisor-mestre-feedback.json com uma lista de casos. Cada caso guarda nid, frente, verso, feedback literal, dimensao, proveniencia (referência ao RODADA.json, evento ou fala), rotulo (bom ou defeito), particao (treino ou reservado), e, quando houver, antes/depois e evidência. A abertura de uma rodada pode recuperar o histórico existente via nebli.historico_comentarios. Decisões do executor permanecem no parecer. Não rotular silêncio, suspensão ou hipótese como opinião de Davi.

**Aprendizado pelo positivo e pelo negativo:** consultar tanto X/gostei ativos e elogios explícitos quanto críticas. Para X, vincular evento, CID, data e hash à versão vista. Um hash incompatível requer recuperar a versão histórica antes de usá-la. Em elogio específico, registrar apenas a dimensão aprovada, por exemplo, “a figura ajuda a identificar a estrutura”. Se a mesma fala elogia a imagem e critica o cloze, manter dois julgamentos por dimensão. Para treinar uma distinção, escolher um exemplo que deve ser preservado e um contraexemplo do mesmo tipo, com o motivo observável. Medir cobertura das críticas e preservação dos acertos separadamente antes de alterar a mistura de exemplos da F01.

Ao lançar exemplos novos, preservar famílias de nota, irmãos, variantes parecidas e versões antes/depois na mesma partição. Separar uma leva prospectiva de feedback para teste antes de a incorporar como exemplo. Registre todos os nids da família reservada no arquivo de feedback, usando a versão e fala verificadas quando houver. Além do bloqueio por nid na preparação, excluir duplicatas próximas da recuperação de exemplos ao montar a bateria. Nunca passar os gabaritos ao revisor.

## Progresso

- Conferir em cada fecho se entrou feedback que permita ampliar a bateria. Quando houver nova leva rotulada suficiente para comparar ambas as classes, rodar versão vigente e candidata sobre a mesma entrada cega. Repetir também quando se propuser mudança de modelo, instrução ou seleção de exemplos. Usar conjuntos antigos para regressão e conjuntos novos, por família e aula, para medir generalização.
- Preparar os cards reservados com `python3 -m nebli.revisor_mestre prova <pasta-nova>`. Fornecer só prova-cega.json ao juiz. Verificar antes de cada chamada se HTML, nomes de imagens e o contexto obtido para a prova podem expor o veredito. Arquivar por prova entrada cega, previsões, gabarito separado, versões e tokens. Usar `python3 -m nebli.revisor_mestre medir <gabarito.json> <previsoes.json>` com mapas ID → bom/defeito e ID → bom/defeito/incerto. Registrar proporções com numeradores e denominadores. Para pares, medir escolha e inversão ao trocar lados. Para cobertura, usar pacotes reais e controles, com relação e fonte no gabarito. Os relatórios arquivados de 19/11 são linha de base de calibração, não prova de qualificação.
- Relatar por dimensão detecção, falsas acusações, defeitos omitidos, abstenções, custo e estabilidade. Checar separadamente qualidade e completude. Se faltarem rótulos, declarar que o progresso permanece sem medida nova. Regras passam por teste antes de promoção. O piloto permanece consultivo até decisão de Davi.

## Aprendizado contínuo (Davi, 20/11, F-20261120-CLAUDE-11)

“o agente é programado para aprender conforme trabalha, com tudo ele deve aprender […] deve aprender mt para as próximas sessões também”. Em toda chamada, o revisor lê inteiro o [APRENDIZADO-REVISOR](../flashcards/projeto/APRENDIZADO-REVISOR.md) antes de julgar e procura no deck cada defeito que já escapou. Em todo fecho de deck, o executor devolve ao mesmo agente (SendMessage) a decisão de cada achado e o que o conferente de formatação ou Davi pegou depois; o agente grava ali a seção do deck (mínimo 3 lições com `(dimensão; chave)`: acertos confirmados, alarmes falsos, escapes, raso achado, AnKing) e promove a Padrão consolidado a lição vista em três decks. O feedback explícito de Davi continua indo também para `revisor-mestre-feedback.json`. Na revisão profunda a trava `nebli.revisao_profunda verificar` recusa o deck sem a seção, sem lição suficiente ou com parecer que não declara ter lido a versão do arquivo da abertura. Agente: `.claude/agents/revisor-mestre.md`.

## Revisão profunda de deck entregue

Rota e contrato dos pareceres em [REVISAO-PROFUNDA-DECKS](../flashcards/projeto/REVISAO-PROFUNDA-DECKS.md): passada 1 (completude e profundidade, fonte antes da lista, prova respondida só com os cards, descartes reconferidos, AnKing do tema de novo) e passada 2 (lacuna, negrito e sublinhado, verso, imagem, IO e o deck inteiro), com o mesmo agente nas duas e no fecho.

## Rodadas de comentários alimentam o revisor dos decks (Davi, 20/11, F-20261120-CLAUDE-13)

Toda rodada da skill `correcao-de-comentarios` devolve a este agente o que os comentários de Davi ensinaram (cada comentário, achado lateral e decisão sobre os achados dele), e o agente grava a seção `## <data> — <pasta da rodada>` no APRENDIZADO-REVISOR com ≥ 3 lições, priorizando os escapes: card que passou pelo revisor ou por uma correção anterior e Davi marcou de novo. A trava `nebli.rodada_comentarios verificar` confere a seção. Assim o mesmo defeito não é aprovado no deck seguinte.
