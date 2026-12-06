# Feedbacks — registro único e testes de regressão

## F-20261104-CLAUDE-03 — todo AnKing HY 1–3 das seções da aula entra (“deixar full”)

Falas literais de Davi (04/11, sobre a 64): “sinto que ainda falta coisa no deck de hipersens”; “se tiver mais card anking hy 1, 2 ou 3 puxa tb, vamo deixar full, é um conteúdo importante”; “faz isso e continua contrastes”. Aplicação: na E4/E5, toda nota AnKing com tag HY 1, 2 ou 3 das seções de recurso do assunto (FirstAid, Bootcamp etc.) entra, inclusive doença → tipo/mecanismo; só fica fora com motivo concreto (repete a mesma lacuna e resposta de outro card, farmacologia de outra UC, ou trivia sem mecanismo), registrado em EXCLUIDOS. Reescrita só quando a lacuna é longa, tem negrito dentro ou repete resposta. Na 64: +42 notas HY puxadas, 6 excluídas com motivo; E7 (verificador 78/78) antes da delta.

## F-20261104-CLAUDE-02 — Step em boa quantidade; E7 antes de instalar, instalar por último

Falas literais de Davi (04/11): “garante que cobriu bem toda a aula + puxou uma boa quantidade de coisa do step, pra deixar isso pronto”; “a e7 tem que ser pré instalar, porque daí dá tempo de trocar algo / instalar é a última coisa, até lá pode ajustar com os motivos certos, por isso tem a e7”. Aplicação: (1) o AnKing/Step HY de cada mecanismo da aula entra em boa quantidade (classificação doença → mecanismo da FirstAid/Bootcamp), reescrito só quando a lacuna é longa ou repete a resposta de outro card; (2) pipeline v14: E6 revisão com raciocínio e E7 fidelidade/verificador por casos rodam sobre o plano, antes do apply; instalar é o primeiro passo da E8 e a última mudança do deck; a formatação final do vivo é conferida logo depois, com correção por delta. Na 64 o apply veio antes deste pedido; a leva Step entrou depois da E7.

## F-20261104-CLAUDE-01 — metas do Anki: painel “quanto falta” e aviso do Claude

Falas literais de Davi (03/11): “quando eu não cumprir a meta da semana ou do mês, tem que ser avisado pelo claude”; “quero que o add-on fique melhor, especificando de forma coerente com a estétitca dele quanto falta para eu bater a meta de cards novos da semana, do mês e do ano. tanto absolutamente quanto relativo ao tempo que falta / aquele add-on que já existe e fique entre o calendário e o deck”. Aplicação: módulo `anki-addon/nebli_metas` (painel abaixo do GoalBar, cores dele) e hook UserPromptSubmit `~/.claude/hooks/nebli_metas_aviso.py`, mesmas contas em `nebli_metas/calculo.py`.

## F-20261103-CODEX-04 — deixar a próxima geração pronta

Pedido literal de Davi: “deixa tudo pronto para a próxima geração de deck que eu quiser fazer”. Aplicação: o molde passou a v13, com auditoria de cobertura aprovada em 03/11 como gate verificável no E7 usando `compreensao-aula.json` e `cards_conferidos`; E0 lê o feedback mais recente calculado, sem data fixa no roteiro. As duas pendências da rodada anterior continuam registradas como tal e não são confundidas com card corrigido. O próximo deck começa pelo pedido curto e segue E0–E8 sem nova aprovação.

## F-20261103-CODEX-02 — auditoria de cobertura aprovada e comentários recentes

Falas literais de Davi: “ÓTIMO / gostei / pode aplicar”; “também vai olhando todos os comentários recentes que tem no deck e segue o pipeline já discutido pra isso”. Decisão: a auditoria nos dois sentidos da proposta de 03/11 integra E2/E3/E7 do pipeline vigente, usando os artefatos existentes e registrando lacunas, excessos e correções antes da entrega. A rodada de comentários segue os sete passos do MEMORY §10 e `nebli.rodada_comentarios`; abertura e resultado são registrados na corrida própria.

## F-20261103-CODEX-01 — exemplar do mesmo tipo para todo autoral; auditoria de cobertura sob revisão

Falas de Davi nesta conversa, preservadas: “gostei de 1, 2 tem que ser mais desenvolvido, 3 é bom, 4 é mt trabalho pra pouco ganho e 5 é ruim”; “vou arrumar o frsr”; “também quero que vc incorpore a ideia de que cada card autoral pode ser associado a um exemplar que seja do mesmo tipo de informação (pode definir os tipos de informações que um card pode ter com base nos exemplares. assim, quando for criar, pergunta: o que ele quer ensinar? qual bom card é similar e bom? a partir disso se inspirar e seguir”; “auditoria de cobertura não aplica, desenvolve e passa por mim / o resto já aplica e deixa pronto pros próximos decks”; “deixa consolidado para toda sessao nova saber tudo issso e estar naturalmente no pipeline”. Aplicação vigente: a criação de autorais passa a partir da pergunta sobre a informação a ensinar para a escolha justificada de um exemplar aprovado do mesmo tipo, com taxonomia no GUIA-2, registro em REVISAO-AUTORAIS, instrução no pipeline e verificador. A sugestão de acompanhar amostras em 7/14 dias e a prova curta fora do baralho foram rejeitadas. O ajuste de FSRS fica com Davi. A auditoria de cobertura em dois sentidos estava em proposta separada até a aprovação registrada em F-20261103-CODEX-02.

## F-20261031-CODEX-04 — corrigir comentários, aprender com suspensões e impedir regressões

Pedido literal: “faltou arrumar os comentários, upar pros erros não mais se repetirem conforme o pipeline, ajustar os cards e estudar os que já suspendi para compreender o que vc tem mais errado e gerar sugestões para errar menos para as próximas de forma confiável, com exemplos, gates e comentários”. Aplicação verificada: 22 notas textuais corrigidas, quatro figuras trocadas e cinco adicionadas e dois cards duplicados mais três cards de listas fracas suspensos por crítica explícita, com leitura posterior e histórico preservado. Recibos em `arquivos-trabalho/comentarios-2026-10-31/`. O registro `config/correcoes-vigentes.json` guarda os campos efetivamente aplicados e as retiradas, impedindo um plano posterior de reinstalar o texto superado. O gate `nebli.lint_cards.check_v10_feedback` reprova cloze mal fechado, dois alvos genéricos rejeitados e dois contextos ausentes apontados por Davi; o gate de imagem recusa a captura de texto rejeitada. Nove testes passaram, incluindo proteção da nota em tela. Os 250 Tabs dos cinco lotes permanecem atuais; mais 46 Tabs de cards alterados foram regenerados e conferidos (46 atuais, zero pendente). A análise de suspensões em `SUSPENSOES-ANALISE.md` compara autoral/AnKing e casos com comentário e card alternativo, descontando retirada do pipeline e troca de deck. O guia gerado está com 451 casos de feedback e zero sem análise nesta leitura. A triagem viva registra 36 caudas sem marcador: 16 elogios/edições/registros, 6 pedidos de interface, 8 críticas em notas com tag de retirada e 6 críticas de conteúdo. Não marcar como corrigidas por haver registro no guia.

**Continuação 01/11:** quatro notas já etiquetadas como retiradas estavam ativas na coleção (1791627549276, 1791627549652, 1791630174545 e 1792787428653). Foram suspensas em lote curto, sem apagar ou alterar texto/comentário; as oito notas da categoria de retirada agora estão de fato suspensas. Recibo `receipt-regressao-retirados-ativos-20261101.json`. O card UC19 1793472242503 foi retirado do deck-prova pelo outro executor, conforme `ESTADO-ATUAL.md`.

## F-20261031-CODEX-03 — Caps Lock normal, Caps Lock + 9 para HY; Tabs por último

Pedido literal: “suspender tem que ser no caps lock / suspender HY tem quer ser caps lock 9 / roda os tabs dos cards que faltam também com 5 agentes de 50 cada”; sequência confirmada: “FAZ ISSO NO FINAL, QUANDO TERMINAR O QUE TE PEDI ANTES”. O código instalado diferencia Caps Lock normal de Caps Lock seguido de 9. O erro mostrado por Davi (`_guarded` não aceitava `allow_hy`) foi corrigido; o Anki registrou um carregamento às 16:01 depois dessa correção, sem novo erro no log. Uma proteção adicional que impede suspender o card seguinte após troca de tela foi instalada às 16:02 e entrará no próximo reinício. Seis fluxos simulados passaram; ainda falta a confirmação do atalho na interface real. Os cinco lotes de 50 Tabs foram gerados e os 250 passaram por validação de estilo e hash do card vivo, importação e readback; recibo em `arquivos-trabalho/comentarios-2026-10-31/tabs-import-receipt.json`. Esta leva de 250 não esgota os demais Tabs pendentes.

## F-20261031-CODEX-02 — todos os comentários e suspensões viram calibração

Pedido literal: “olha todos os comentários, ajusta o que deixei; deixa pronto no exemplares, anti-exemplares e guia o feedback também; também observa os cards que suspendo para vc compreender que tipo de coisa tenho feito e como escolher/fazer cards melhores pros próximos decks, para ficar mais próximo com o que realmente tive na aula”; complemento: “observa sempre meus comentáiros e deixa comentado no guia”. Aplicação: a rotina de comentários agora exige registrar **todo** comentário literal no guia gerado, inclusive edições que o próprio Davi fez, e anexar análise específica antes de um próximo deck. A revisão de suspensos pós-estudo é obrigatória como fonte de padrões, mas não presume reprovação sem comentário ou outra evidência. Coleta de 31/10: 435 notas comentadas, 58 caudas pendentes no retrato inicial e 670 cartões estudados suspensos (639 notas) no escopo NEBLI; o guia foi regenerado com 446 casos de feedback, os novos padrões e a lista de suspensos, todos com análise. Oito comentários adicionais surgiram durante a sessão e também entraram no guia. Duas notas desta leva foram corrigidas na coleção com readback (`1792787231967`, `1792695057693`); recibo em `arquivos-trabalho/comentarios-2026-10-31/receipt-seguros.json`. As demais pendências exigem revisão do conteúdo, das figuras e dos cards semelhantes; análise no guia não equivale a correção na coleção.

## F-20261031-CODEX-01 — suspensão em Caps Lock + 9

Pedido literal: “quero poder suspender card com caps + 9”. Alcance: atalho de revisão no Anki desktop. Esta foi a primeira implementação, depois substituída pelo pedido mais específico F-20261031-CODEX-03: Caps Lock sozinho suspende card comum, e Caps Lock seguido de 9 suspende HY. A regra vigente é a do registro F-20261031-CODEX-03 acima.

## F-20261027-CODEX-02 — novos comentários, cards próximos, guias e sync

Pedido literal: “tem novos comentários / ajusta, ajusta os cards próximos, coloca nos guias, não comete os mesmos erros, entende o pq do erro e dá sync”. Vale também o pedido anterior: “revisa, corrige, corrige os cards que tiverem o mesmo erro, coloca no exemplares e anti-exemplares (gostei vira exemplar, com elogio) também / já deixa na memória isso como pipeline de correção de cards / já aprende para não ter os mesmos erros”.

Aplicação: 32 comentários novos coletados, 35 notas tratadas (34 com campos alterados) incluindo próximos e respostas, 7 redundâncias suspensas sem exclusão, 33 Tabs refeitos, 4 figuras novas. Um card próximo de tronco encefálico tinha limite superior impreciso e foi corrigido durante a revisão da Tab. Dois cards redundantes receberam resposta explícita antes de serem suspensos. Fonte, comentário literal, antes/depois e motivo em [CORRECOES-COMENTADAS-2026-10-27-TARDE.md](CORRECOES-COMENTADAS-2026-10-27-TARDE.md). A interface de atalhos foi instalada em disco e exige reiniciar o Anki para valer; por isso os comentários sobre ela não recebem marcador de conclusão. Sync concluída via AnkiConnect após confirmar ausência de card em revisão; retorno sem erro registrado no recibo da corrida. Coletor corrigido para não registrar os marcadores de correção como 33 comentários novos; entradas duplicadas retiradas do registro e guardadas na corrida para auditoria. Nova coleta: 0 comentários novos.

## F-20261025-CODEX-01 — pesquisa, perguntas com exemplos e plano posterior para qualidade duradoura

Pedido recebido em 24/10 e retomado em 25/10. Literal:

> então faz o seguinte:
> organiza essas ideias em uma série de perguntas já com exemplos para me fazer, de forma que fique fácil de eu responder e que vá poder gerar um exemplar extenso para melhorarmos a qualidade dos cards
> daí, organiza essas ideias para serem sempre aplicadas
> ou seja, me faz perguntas para asjutar aquelas coisas em que há dúvida (ttipo melhores posições do negrito)
> depois que eu resopnder, monta um plano para ajustarmos e corrigirmos esse probleam
>
> quero que você pesquise estudos sobre estudos em medicina, anki, elite acadêmica... + reddit + yt + git
> com isso tudo, vamos ajustar o pipelien para ficar mais útil, conforme vocÊ colocou
> vários desses problemas concordo, quero que aderecemos todos
> gostei do 1 ao 7
> não sei a ordem que devemos fazer, que foi o final da sua msg, mas gostei das ideias
> vamos seguri
> quero realmente conseguir estudar com flashcard para aprender a longo prazo

Aplicação nesta etapa: pesquisa dirigida e 20 perguntas comparativas registradas em `PESQUISA-APRENDIZAGEM-2026-10-25.md` e `CALIBRACAO-QUALIDADE-2026-10-25.md`. Os sete pontos são: compreensão da aula, limites dos gates, autoria, contradições normativas, aprendizado dos feedbacks, profundidade/continuidade e imagens. Respostas pendentes; plano posterior; nenhum card, preset ou gate alterado. Integrar depois os exemplos aprovados e casos-limite ao mecanismo existente do GUIA_CARDS, preservando literal e estado de aprovação. Pesquisa não equivale a norma aceita.

Atualizado em 29/09/2026. Ler antes de produzir e antes de fechar. Preferências vigentes no MEMORY.md da raiz; aqui ficam **problema, caso e comportamento que não pode regredir**. Não apagar feedback ao corrigir um card. Corrigido localmente não significa resolvido em todo o acervo.

## Como registrar

- **F-20261012-CODEX-06 — continuar a revisão dos decks do Claude com pequenos ajustes.** Davi trouxe a conversa em que o Claude refez UC19 FA01, RD02, PT03 e MB39 e pediu “continua revisando os decks feitos pelo claude e fazendo pequenos ajustes conforme as últimas coisas que falei”; encerrou com “vai fazendo pequenos ajustes para chegarem ao ponto que queremos”. No histórico, autorizou: “sobre as notas, pode apagar / se for precisar volta”. **Executado:** revisão focal das versões vivas de FA01, RD02, PT03, MB34 e MB39; frentes dos oito gráficos passaram a exigir leitura visual; ajustes de prioridade por alvo, Extras e generalizações científicas; exclusão das 20 notas retiradas de MB39 ainda existentes, com APKG de recuperação conferido (as outras 210 notas registradas como retiradas nas quatro corridas já estavam ausentes). **Evidência:** `arquivos-trabalho/revisao-pontual-claude-2026-10-12/`, snapshots, mudanças, recibos, fontes, renderizações e relatório. Escopo é uma revisão incremental; não certifica todos os decks da campanha nem conclui RD04/RD05 ainda sem plano instalado.

- **F-20261012-CODEX-05 — fazer o pedido e entregar a revisão no chat.** Literal: “já me dá a revisão dessas coisas, o que mudar para não ocorrer de novo e tudo aqui no chat / guarda na memória que não gosto quando vc fica planejando quando eu peço algo, gosto que vc já faça”. **Ação:** preferência registrada no MEMORY; entregar nesta resposta a revisão dos critérios que causaram excesso de exemplos/detalhes e lacunas centrais, com mudanças concretas e limites da evidência. Não substituir a entrega por links, planejamento ou promessa. A revisão retroativa integral dos decks permanece adiada conforme a mensagem anterior; o pedido atual exige a análise no chat.

- **F-20261012-CODEX-04 — recorte da aula e conversa entre decks; preparar próximas gerações.** Davi relatou Genética bacteriana com muitos cards “away” e detalhes específicos acima de rosa; Diagnóstico radiológico introdutório sem objetivo claro, invadindo assuntos de aulas específicas; e UC19 FA01 com detalhes/exemplos enquanto faltam conceitos de agonistas, antagonistas, gráficos e eficácia. Pediu consultar aulas anteriores e futuras, remanejar um card antigo se nova aula revelar localização errada, tratar introdução como guarda-chuva de conceitos e integração, e aceitar que exemplo ilustrativo pode ir ao comentário de apoio ou não virar card. Acrescentou: “não precisa arrumar tudo agora, mas deixa pronto para ficar arrumado nas próximas gerações de deck, principalmente”. **Alcance atual:** padrão prospectivo; revisão geral e alterações dos decks antigos adiadas. **Ação:** MEMORY/CLAUDE/roteiro/prompt Sonnet/agente de autoria passaram a exigir mapa de aulas vizinhas, triagem explícita de exemplos e detalhes, cobertura do núcleo antes da contagem, cor rosa apenas para detalhe pertinente e registro de remanejamento sem duplicação. Código de Delete no Browse já aciona exclusão nativa de nota e renumeração; comportamento em UI ainda não foi validado nesta sessão. **Estado:** instruções preparadas; nenhuma alteração no Anki nem correção retroativa dos três decks.

- **F-20261012-CODEX-03 — deixar o padrão pronto para o Claude nas próximas aulas.** Davi: “deixa pronto para o claude fazer isso das próxiams já”. **Aplicado:** `config/explicacao-tab.md` agora é o prompt ativo com os quatro blocos obrigatórios e critério didático; versão anterior arquivada. `nebli.explicacoes` rejeita bloco ausente/vazio ou fora de ordem, oferece `ruins` para listar reprovações explícitas ainda pendentes; `nebli.gates` deixou de exigir mediana mínima de 140 palavras e exige a estrutura. `CLAUDE.md`, prompt Sonnet P1, roteiro e agente de autoria indicam prioridade do objetivo da aula, conceito organizador antes de detalhe, AnKing original preservado, pergunta/afirmação natural, cloze útil, Extra com apoio específico e inspeção renderizada. **Verificação:** 18 testes de explicações/gates passaram; piloto de 1 card real em banco temporário gerou os quatro blocos com `status=ok` via fallback Codex. Claude estava no limite da sessão no momento do piloto (reset 14h20 São Paulo); o caminho Claude foi coberto por testes, mas não houve saída real dele neste ensaio. **Estado:** pronto para a próxima geração por tag; 6.778 Tabs antigos continuam visíveis, reconhecidos como estilo anterior, sem regeneração em massa nem alteração dos cards do Anki.

- **F-20261012-CODEX-02 — perspectiva macro antes de detalhe solto.** Davi reiterou disponibilidade apenas de UC08 P1/P2, UC03 P3 e aulas novas, suspensão das demais para avaliação futura; “estudar tudo” considerando a revisão adiantada no FSRS; Delete no Browse; e indicou novamente `https://www.youtube.com/watch?v=fmq8zHEhUOg`. Esses pedidos já estavam registrados e implementados/propostos em F-20261011-CLAUDE-06; verificação desta sessão encontrou UC03 P1/P2 com zero ativos, UC08 P1/P2 e UC03 P3 parcialmente ativos conforme suspensões pessoais, e UC19 FA01 ativa. O vídeo é “T cell subtypes | Th1, Th2, Treg, Th17 | Cytotoxic T cells | exhausted T cells”, do canal Animated biology With arpan (metadados YouTube oEmbed; conteúdo não assistido). **Novo critério:** “algumas vezes sobram cards com detalhes mt pequenos de coisas que não importam muito, mas faltam cards que ajudam a compreender todos os detalhes”; exemplo: um corante específico e sua indicação sem um card geral sobre corantes. Antes de concluir a seleção, procurar a relação organizadora ensinada na aula e testar sua recuperação; manter detalhes úteis conforme importância, sem fabricar resumo genérico. **Estado:** critério registrado no MEMORY e guia de autoria; nenhuma suspensão ou card alterado nesta sessão.

- **F-20261012-CODEX-01 — autorais AnKing-like e Tab que sane a dúvida.** Davi: “priorizar o conhecimento da aula sem alterar anking”; escolheu frente em pergunta ou afirmação conforme a tarefa (2A) e Extra com apoio específico, detalhes e conexões para visão de conjunto (4A). Pediu ajustar os Tabs: “básico: explicação: na aula: não confundir:”, todos com qualidade didática, do fundamento até sanar sua dúvida e encaixar na aula. “se eu clicar no tab depois de já estar aberta a explicação, fica sinalizado que foi um tab ruim”. **Alcance:** padrão prospectivo para autorais e explicações por card; preservação dos AnKing originais. **Entendimento operacional correto:** segundo toque de Tab enquanto o balão permanece aberto marca feedback explícito de explicação ruim para aquele card; o log de abertura sozinho não marca reprovação. Os quatro blocos devem ser substantivos. **Estado:** preferência e critérios registrados no MEMORY, CLAUDE, prompt Sonnet e agente autoral. Add-on alterado e instalado no disco: segundo Tab registra `evento=tab_ruim` com card e assinatura da explicação, fecha e mostra confirmação; primeiro registra `evento=abriu`. Teste isolado passou; requer reiniciar o Anki para carregar e teste real da tecla. Prompt ativo do Tab migrado aos quatro blocos; validador e gate exigem estrutura, sem mediana mínima de palavras; comando `explicacoes ruins` lista reprovações ainda ligadas ao texto atual. Cache/cards existentes não foram regenerados: geração por tag atualiza aula a aula.

- **F-20261006-CODEX-04 — refação da aula 1 da UC19.** Davi relata que o deck entregue não segue o padrão AnKing/autoral, traz bastidores como “Slide X” no card, não cobre a aula inteira e privilegia exemplos específicos sobre os conceitos gerais de farmacodinâmica. Pede cobrir slides, Ninja Nerd e UC19/Outros, incorporar agonismo parcial e antagonismo competitivo/não competitivo, classificar bandeiras e reinstalar. A versão de 61 cards não passou pelo gate e recebeu Tabs genéricas; o Anki vivo já não contém a tag/deck UC19 na abertura desta refação. Ação: reconstruir a seleção e as explicações por card, com mapa integral dos slides, readback e gate antes de declarar entrega. Estado: em execução.

- **F-20261006-CODEX-03 — cobertura integral e economia na troca de modelo.** Davi: “foco em cobrir a aula como um todo”; pediu priorizar o trabalho mais importante antes de trocar Astra para economizar tokens. Ação: priorizada reconstrução editorial de todas as 69 lâminas, inclusive figuras/tabelas/extras, cruzamento inicial de objetivos/questões e identificação de conflitos científicos; estado de leitura distinguido de download. Evidência na corrida UC19 FA01, `inventario-aula.json` e `leitura-fontes.md`. Não usar a economia de tokens como corte de cobertura ou para declarar leitura/instalação não feita.

- **F-20261006-CODEX-02 — primeira aula UC19 P1.** Pedido: “gera o deck da primeira aula da uc19. não gera e1”, com foco em compreender o conteúdo, pouco histórico e somente se já existir no AnKing; consultar material do Drive, provas, slides e Rang & Dale, especialmente a pasta Outros; gerar Tabs e aplicar como P1. Escopo: primeira aula, sem extensão às demais aulas. Estado: fontes localizadas e preparação em andamento; instalação não efetuada neste registro. Preferência e bibliografia incorporadas ao MEMORY e ACERVOS-REFERENCIA.

- **F-20261006-CODEX-01 — comentários e generalização para o acervo.** Davi: “analisa os comentários todos do anki / aplica as mudanças em todos os cards. um comentário pode mostrar um problema padrão, que vários cards contém, daí você deve ajustar em todos o que só há comentário em um / também guarda para não cometer mais os mesmos erros e calibrar bem de acordo com o que quero”. Depois: “está acabando os tokens. termina o planejamento e aplica”. Lidos os 62 comentários vivos e varridas 1.423 notas/1.576 cards NEBLI. Plano fechado: 323 notas com ajustes de campos, 92 Tabs revistos e 77 novos alvos individuais de etimologia, com 37 alvos reaproveitados. Famílias: página de livro sem recorte/intenção, cloze extenso, várias recuperações simultâneas, resposta vazada, ênfase visual e Tab enumerado. Comentários originais, IDs, estudo e marcas pessoais preservados. Planejamento, precondições, mídia, versões anteriores e resultado efetivo em `arquivos-trabalho/correcao-comentarios-2026-10-06/`; o recibo e o readback determinam o estado aplicado, não esta previsão. Memória atualizada nesta sessão. Prévia de quatro recortes em largura 390 px; isso não certifica o AnkiDroid real.
Uma entrada com ID estável, data, escopo, pedido literal quando disponível, exemplo/identidade, ação esperada, evidência de verificação e estado. Comentário de Anki é entrada mesmo sem cor. Remoção intencional pelo usuário encerra o alvo como removido, nunca autoriza recriação.
Estados: pendente → tratado na execução X → verificado; generalização permanece ativa. Preferência vigente muda no MEMORY, procedimento em EXECUCAO-DECK-AULA; não criar blocos de override ou documentos concorrentes.

### Todo feedback, recebido por qualquer executor

**Quem recebe registra nesta mesma sessão, antes de encerrar ou passar à próxima aula.** Vale para Codex e Claude, mensagem no chat, resposta a questionário, comentário no Anki, aprovação, rejeição e ajuste de um único card. Não guardar só feedback “generalizável”. Não pedir que Davi repita para a outra IA. Se o registro for interrompido, a retomada começa por reconciliar o que ficou pendente.

Registrar: origem/executor/data → fala literal (ou declarar resumo) → aula/card/versão, quando aplicável → alcance local ou geral → entendimento e eventual dúvida → ação/critério afetado → estado/evidência. “Pelo que vi por cima” não vira aprovação integral; ausência de crítica não vira aceite. Feedback novo não precisa esperar encerramento da UC para entrar nas próximas decisões. Não marcar verificado só porque mudou um documento.

Para novas entradas, usar `F-AAAAMMDD-CODEX-NN` ou `F-AAAAMMDD-CLAUDE-NN`, conferindo existência antes de gravar. IDs históricos permanecem; colisão é desambiguada com a origem preservada. Reler o trecho vivo antes de editar; alterações pontuais, sem regravar de memória o arquivo inteiro e apagar registros concorrentes. Não usar o lock de escrita do Anki para esperar respostas ou editar documentação.

Depois de registrar: atualizar a preferência no MEMORY em seu lugar, procedimento no roteiro técnico se necessário, estado da aula na fila e evidência na corrida. Q009/Q092/Q094: aplicar o aprendizado nas próximas entregas; alterar deck anterior somente se Davi pedir. Não criar handoff ou outra lista de regras. Na entrada **e antes de fechar** uma aula, reler feedbacks acrescentados pela outra sessão e registrar os IDs efetivamente considerados. Uma dúvida nova relevante recebe exemplos; avaliar cobertura médica e número de verdes é trabalho do executor, não uma pergunta a transferir ao estudante.

Este protocolo vale para sessões com acesso ao projeto compartilhado. Não existe coleta automática de conversas privadas de outra sessão ou computador: o executor que recebeu precisa persistir o feedback. Troca de máquina exige a versão atual dos documentos; arquivos de cards/recibos privados ignorados pelo Git não substituem memória de preferências portável. Não enviar/publicar dados para sincronizar por inferência.

## Consolidação vigente — respostas de 29/09/2026

**Resultado F-20261006-CODEX-01:** aplicado e relido em 06/10: 323 notas alteradas, 77 novos cards individuais de etimologia, 92 textos de Tab revistos; 485 registros de Tab salvos/preservados. Recibo com `field_readback: ok` e `personal_state_differences: []`. Sync AnkiWeb retornou sem erro. Os 12 comentários críticos que ainda não tinham marcador receberam a data, preservando o original. Relatório e limites em `arquivos-trabalho/correcao-comentarios-2026-10-06/REVISAO.md`. Antes de novo build/delta das aulas afetadas, reconciliar specs/plans históricos com os campos vivos corrigidos; este trabalho não reescreveu os geradores históricos nem republicou pacotes.

**F-20260929-CODEX-04 — respostas incorporadas e memória unificada.** Origem: questionário salvo por Davi e esclarecimentos no chat Codex. Alcance: critérios das próximas entregas e organização documental. Pedido literal: “respondi, agora consolida tudo, junta as memórias e exclui esse tanto infinito de arquivo”; “vou continuar fazendo com o claude, quero que ele tenha memória top”. As 99 respostas estão preservadas no [questionário](CALIBRACAO-DECK-100-PERGUNTAS.md); Q093 ficou em branco, sem resposta presumida. Cópia exata recebida no ZIP indicado em HISTORICO.

Esclarecimentos que prevalecem sobre as letras iniciais:

- Q100: **“Receber o deck pronto, produzido e revisado pela IA”**.
- Q024: **“Preservar todos os irmãos pertinentes à aula”**, excluindo irmãos de outro assunto.
- Q074: **“não entendi, mantém como tá hj” / “noa entendi a 74, deixa como tá”**. Não mudar agendador/funcionamento por inferência da letra D.

Mudanças explícitas, resumidas (o literal de cada Q permanece no formulário): Q056–060 mantém novos cards em inglês; Q009/Q092/Q094 aprendizado prospectivo, deck anterior só se pedido; Q020 espera fontes importantes antes de instalar; Q028 seleção mais ampla de vídeos; Q040 permite amostra de revisão se mesmo padrão; Q044 pergunta clínica quando possível e pertinente, em conjunto com Q042/Q043/Q045 (ligação direta, compreensível, ganho, sem quota); Q048 HY do mesmo conteúdo entra verde, sem promover irmãos laterais. Q027 prefere AnKing em divergência, sem converter erro demonstrado em verdade. Q050 rejeita novos casos grandes/baterias. Q062 preserva dessuspensão pessoal de cerca de 40 conforme ele decide, sem cota de seleção/configuração automática. Q068 deseja suspensão de azuis pós-prova, função ainda por implementar/validar. Q081/Q083 explicações/relatos de sanguessugas por e-mail quando pedidos, sem monitor contínuo. Q086 aceita sair do Anki e usar chat; Q087 mantém painel; Q088–090 adiados. Q096 papéis variam; Q097 dará detalhes pelo chat, sem novo ritmo fixado. Q100 esclarecida mantém entrega pronta.

Preservado/refinado: UC03 como referência de abrangência/experiência; toda a aula com profundidade, sem corte para rotina; AnKing → outros → AnatoKing → autoria pertinente AnKing-like; storytelling que ensina/relembra sem história longa; bibliografia; imagens AnKing preferidas; fundamentos e clínica/Step no mesmo assunto; bandeiras por retenção e marcas pessoais prioritárias; preset/estudo atual. “Depende”, “mantém” e “depois” receberam tratamentos distintos; não inventamos alternativas para respostas livres ou Q093.

**Ação documental:** MEMORY passa a ser a única memória normativa; README/CLAUDE/AGENTS/comandos apenas encaminham; roteiro reúne operação/revisão/publicação; 26 documentos redundantes do projeto e o handoff da raiz retirados, com originais em um ZIP verificado. Acervos/bibliografia, fila atual, registro de feedback e respostas permanecem. Entradas secundárias em flashcards/README e agentes Claude também foram redirecionadas; guias antigos fora de projeto receberam marcação histórica para não reintroduzir quotas, E2/E3 e regras revogadas. Originais adicionais no mesmo ZIP. Não houve alterações em decks nesta consolidação, nem implementação de monitor/suspensão pós-prova/sync entre PCs. Verificação documental não aprova semanticamente o próximo deck; isso cabe à execução.

Os registros abaixo preservam a evolução e os casos. Estados “pendente”, idioma PT, gates de pares/revisão, proibição antiga de suspensão por data e preferências posteriormente substituídas devem ser lidos **na sua data**. Para decidir hoje, usar MEMORY + este evento, não somar todas as regras históricas. F-20260929-CODEX-02 (questionário pendente na criação) fica concluído quanto à incorporação das respostas disponíveis.

## Cards — casos e decisões anteriores
| ID / origem | Aprendizado e teste antes da entrega | Estado |
|---|---|---|
| F-C01 · pleural effusion / Inflamação | Não transformar exemplo em mini-aula de doença. Alvo deve apontar conteúdo ensinado, não só palavra no slide; clínica lateral sai também do Extra. | Permanente; reauditar recorte a cada aula |
| F-C02 · Q2 / Intestinos | Listas Lgr5/Ascl2/Olfm4 e Bmi1/Hopx/Tert eram ilustração, não objetivo. Não recriar perguntas sobre essas listas por estarem numa figura. Rejeição vale para o contexto da aula; não banimento científico universal dos termos. | Regressão reapareceu; uma nota removida em 25/09, com backup no recibo da auditoria |
| F-C03 · autoria evitável | “Não achei” após uma tag/campo não prova lacuna. Registrar busca AnKing reformulada, busca em externos adequados e candidatos recusados. Corrigir descoberta de raiz Anking/AnKing, pesquisar campos visuais. | Descoberta case-insensitive corrigida/testada; revisão semântica de buscas continua necessária |
| F-C04 · autorais ruins | Curto, cloze focal, modelo AnKing, contexto com vida, imagem útil; sem listas amplas, respostas óbvias ou comentário meta. Ler verso renderizado inteiro. Idioma inicialmente inglês; transição solicitada em 28/09 registrada em F-C29. | Qualidade desigual ainda pendente em parte do lote |
| F-C05 · 25/09, repetição | “não quero 2 cards pra uma informação só, a menos que agregue algo”. Comparar alvo + resposta + habilidade, inclusive autoral vs AnKing e outras aulas. Registrar ganho específico de pares mantidos; id/texto diferente não prova ganho. | Regra nova; não houve limpeza geral da coleção |
| F-C06 · Vascularização/Intestinos | Imagem não basta: precisa testar reconhecimento se esse é o objetivo. Texto+imagem só coexistem com ganho; preferir a imagem quando cumpre ambos. Nunca criar segunda imagem só para cumprir número. | Permanente |
| F-C07 · Clinical herdado | Remover clínica longa repetida sem função; apoio curto, relevante, recolhível quando maior. Rodapé de curadoria/vídeos não vai no card. | Revisar cada cópia; originais preservados |
| F-C08 · bandeiras 25/09 | Verde = recomendação de manter; azul = aprendizado válido, menor custo de esquecer; branco = incerteza real. Não depender de HY literal, nem forçar média de 50. | Política atual; somente amostra, sem migração global |
| F-C09 · origem externa | Tag AnKing não prova fonte. Conferir identidade no corpus real antes de contabilizar. | 38 cards/33 notas corrigidos na auditoria; testar futuros clones |
| F-C10 · X-gal | Frente não pode entregar resposta por outra expressão/cor visível. Verificar também renderização e irmãos. | Caso corrigido em 25/09; regra permanente |
| F-C11 · precisão | Não copiar absolutos falsos do deck-fonte. Exemplos corrigidos: vias aéreas inferiores “estéreis”; número de TLR humanos no verso; imagem do card AnKing de fígado em noz-moscada que era hepatotoxicidade por paracetamol (conferir o nome/origem da imagem, não só o texto). Contradição pede fonte verificável e alteração só na cópia. | Casos corrigidos; não auditoria científica integral |
| F-C12 · compartilhados | Uma identidade/histórico; associação por nota não seleciona cloze. Provar que seleção da aula retorna exatamente os cards previstos. Não anunciar “funcionou” só por haver tag. | Associação existe; interface por aula ainda parcial |
| F-C13 · comentários/limpeza | Ler NEBLI_Comentario independentemente da flag; só remover laranja após resolução. Não restaurar card que Davi apagou para satisfazer pendência antiga. | Permanente |
| F-C14 · controle de escopo | Não criar “além da aula” nem usar azul para esconder conteúdo lateral. Livro e Step aprofundam o assunto, não importam outros blocos. | Permanente |
| F-C15 · 24/09, Antibióticos | “coisas que ela não traz saem do repertório, pode entrar só se provavelmente for algo que realmente foi abordado, mas não tá no slide, o que não dá é sair da aula.” v1/v2 trataram Step do mesmo assunto como aula (toxicidades, espectros, inversos fora do slide). Teste: cada frente aponta para trecho da aula/prova ou algo muito provavelmente dito; o resto sai, sem azul nem subdeck. | Permanente; v3 aprovado (“agora sim gostei”) |
| F-C16 · 24/09, instalar e sincronizar | “ao ir fazendo, tem que já pôr no anki para eu poder revisar também” / “ainda não vejo a aula no anki”. Instalar e rodar `sync` no mesmo dia da seleção revisada; conferir a árvore de decks e os ancestrais. Livro/figuras/ajustes finos atualizam as mesmas notas depois. | Permanente |
| F-C17 · 24/09, trabalho manual | “o que eu precisar fazer manualmente não pede, só não vamos fazer.” Não pedir download, clique, extensão ou revisão card a card; alternativa automática ou lacuna registrada. | Permanente |
| F-C18 · 25/09, tamanho × prova | “estamos fazendo para aprender... o que importa é que o deck seja bom e de acordo com o que há na aula, se precisar de mais de 35 cards eu dou um jeito, a gnt nn diminui pra caber.” Proposta de orçamento por prova (dias × 35 ÷ aulas) e de passada de prioridade pré-prova foi **rejeitada**; não reapresentar. Volume se controla por escopo e não repetição. | Permanente |
| F-C19 · 25/09, mexer nos decks | “me dá possibilidade de mexer nos decks do nebli mais fácil, quero que mudar o menor deck mude o de cima também”. Causa: Microbiologia tinha caído num preset antigo também chamado “NEBLI” (150/dia), fora do compartilhado (35). Teste: `python -m nebli.decks status` sem “fora do preset” nem nome duplicado; pedido de suspender/dessuspender executado por ramo com `nebli.decks`, registro e sync. | 25/09: preset único a 150/dia (escolha de Davi); 65 cards de Controle microbiológico e Homem, ambiente e microrganismo dessuspensos, conferidos por ID e sincronizados |
| F-C20 · 25/09, total no deck | “quero que em cada deck sempre apareça a quantidade total de cards ali (no deck-aula, deck-conteúdo, deck-UC e NEBLI). libera todos os de microbio também.” Total entre parênteses no nome (formato escolhido por ele), mantido pelo add-on `nebli_decks`; liberar ramo = filtrado `NEBLI · <ramo>: todos os novos` fora da árvore, porque o teto do NEBLI limita aulas e filtrados aninhados (limite por deck testado e descartado). Teste: `nebli.decks status` com nomes rotulados; escrita só por `escrita()`; `liberar` conferido “ao clicar”. | 25/09: 38 decks rotulados; Micro liberado, 476 de 476 novos conferidos; sincronizado |
| F-C20 · 25/09, piloto Edema | “não ficou bom o deck, ficou excessivamente clínico. estávamos em um bom caminho, mas se perdeu. eu queria fazer pequenos ajustes pra calibrar... o outro caminho era bem melhor.” / “o foco não é adiantar clínica, é ter bons decks para cada aula realmente.” O piloto refez o deck e transformou os exemplos de doença do slide (IC, nefrótica, cirrose, SDRA) em cards sobre essas doenças — regressão de F-C01. Teste: em aula de patologia geral, a doença do slide ilustra o mecanismo; o card cobra o conceito/mecanismo/morfologia da aula, não a fisiopatologia da doença. Calibrar com **ajustes pequenos sobre o deck existente**, não reconstruir. | Deck restaurado ao estado anterior no mesmo dia (backup do piloto guardado); próximos ajustes só pontuais e aprovados |

## Feedback de manutenção recebido em 28/09

| ID | Pedido e regressão a evitar | Estado/evidência |
|---|---|---|
| F-C21 | “é melhor ter o card e eu não fazer do que não ter”, com estratificação confiável. Isso vale para conteúdo elegível da aula, não clínica lateral/duplicatas inúteis. Verde exige recomendação segura de retenção; reconhecer Godet com compreensão é exemplo. | Calibração incremental em `arquivos-trabalho/ajustes-anki-2026-09-28/`; não migração geral. |
| F-C22 | “um bom card explica algo e ajuda a lembrar”; autorais longos, muitas informações e sem fluidez. Frentes focais, verso causal curto e visível. | Comentários dos nids 1790173050491, 1790173050816, 1790190268556 e 1790190269721 arquivados no snapshot/plano; antes/depois e fontes por nota. Não apagar este registro ao limpar o comentário resolvido. |
| F-C23 | “anato king não é bom, preferir anking, depois outros de anato depois anatoking. aumentar imagem do anatoking também.” | Ordem canônica atualizada. Ajuste de tamanho/visibilidade no modelo NEBLI; originais preservados. Mídia existente não prova alvo correto: identificada confusão de canal/orifício pilórico. |
| F-C24 | “card de anato pode ter vários da mesma coisa, mas aí só um card por estrutura para manter a longo prazo.” | Exceção explícita à redundância geral; grupos e único representante em `anatomia-estruturas.json`. Comparar alvos/estruturas, não qualquer menção no texto. |
| F-C25 | Meta confirmada: **400 respostas no total + cramming à parte**. Teclado ABNT2, “depois configuramos isso, foco nos seus ajustes agora”. | Macros adiadas. Não substituir meta por 400 novos; opções vivas não foram recalibradas por palpite. |
| F-C26 | IA deve analisar sanguessugas, explicar/corrigir e dessuspender para nova tentativa. | Snapshot do perfil Mac User 1: zero `tag:leech` em toda a coleção e zero suspensos no NEBLI médico. Quando aparecerem, consultar histórico e causa antes de reativar; não fingir análise/dessuspensão de cards ausentes. |
| F-C27 | Padronizar MCAT; biblioteca acessível à IA; progressão da aula no deck e no painel; explicação via IA sem sair do card. | CSS MCAT preparado para o padrão NEBLI/AnKing. Pasta Livros já existe, incluindo Robbins confirmado; presença não prova acesso pelo Claude ou leitura. Ordem/painel e integração de IA permanecem tarefas próprias, sem afirmar implementação. |
| F-C28 | “núcleo da aula ... realmente ... bem delimitado”; aulas importantes podem ter núcleo grande, outras “mt pouca coisa importante de lembrar a longo prazo”. Steps, residência e formação geral ajudam; fisiologia/anatomia têm importância especial. | Retirada a referência de média ~50 dos documentos ativos. BANDEIRAS exige alvo, uso futuro e necessidade de recuperação própria, com conferência de lacunas/excessos. Justificativa ampla por disciplina não certifica núcleo; a aplicação anterior de 144 cores não equivale a reauditoria por este critério. Nenhuma recoloração geral nesta revisão. |
| F-C29 | “arquiteta a tradução dos cards com qualidade pro português”. | Arquitetura em TRADUCAO-DOS-CARDS; amostra textual privada da versão viva. PT-BR natural, mesmo alvo/identidade, original recuperável, sem fila duplicada por idioma. Plano não é tradutor instalado nem autorização para migração geral. Pedido atual atualiza a direção anterior EN + apoio PT. |
| F-C30 | “tem muitas perguntas que já respondi ... lembra, entenda”; “estou gostando de para onde estamos indo”, “pequenos detalhes ajustados”. | Recuperados plano/decisões de 22/09, 30 respostas literais de 23/09, feedback posterior e documento Drive indicado. Revisão de contexto em `arquivos-trabalho/nucleo-traducao-2026-09-28/ENTENDIMENTO.md`. Manter escolhas válidas e corrigir detalhes; não reconstruir decks nem transferir curadoria ao aluno. Q18/Q22 sem compreensão não viram aprovação, e preferências antigas não anulam pedidos novos. |

## Refinamento posterior de 28/09

Correções de Davi após a primeira arquitetura de tradução:

- **F-C31 — média de retenção:** “tem que ter média de uns 40 ... mas pode ter uns de 5 e uns de 80”. Corrige a interpretação do executor em F-C28 de retirar toda média desejada. Essa formulação foi posteriormente refinada nas respostas: 40 é chute de calibração, sem meta de média/cota; ver F-C35. Preservada aqui como evolução do pedido, não regra concorrente.
- **F-C32 — story teller clínico:** “te ensina e te lembra, meio fechado em si”, com algo clínico importante a partir do que já foi aprendido, sem estudar clínica diretamente; “de vez em quando”. Exceção delimitada ao recorte literal, documentada no CONTRATO. Não reeditar o piloto clínico excessivo nem proibir toda pequena aplicação nova. A nova leva esclareceu o significado, sem exigir narrativa/caso nem cota; ver F-C36.
- **F-C33 — tradução integral:** “manter tudo, inclusive formatação, negrito e tags”. TRADUCAO-DOS-CARDS exige conteúdo e estrutura preservados, tags intactas; limpeza/condensação/alteração visual são operações separadas. A comparação textual simplificada da primeira amostra não certifica preservação de HTML/template.
- **F-C34 — alinhamento:** muitas perguntas A/B/C, todas juntas no chat para resposta em conjunto. Registrar as perguntas e o estado das respostas na memória do projeto; incorporar as escolhas aos critérios sem reabrir decisões já explícitas. Alternativas/recomendações não viram preferências até resposta de Davi. Primeira leva respondida; literal e mapeamento em `arquivos-trabalho/nucleo-traducao-2026-09-28/RESPOSTAS-2026-09-28.md`. Preferência posterior: muitas perguntas **clicáveis juntas**, sem precisar escrever mensagem. Usar ferramenta disponível; texto no chat é alternativa, não preferência atual.

## Respostas da leva de 32 itens — 28/09

Registro literal e mapeamento: [RESPOSTAS-2026-09-28](../../arquivos-trabalho/nucleo-traducao-2026-09-28/RESPOSTAS-2026-09-28.md). Q5 tem correspondência de letra incerta, sem decisão dependente aplicada; Q10 foi rejeitada por premissa errada; Q31 ficou sem necessidade após escolher Q30C. Não completar lacunas com preferências inventadas nem reapresentar o questionário.

- **F-C35 — números e compartilhados:** “40 é só um chute ... a questão é marcar de verde o que importa”; esclarecimento clicável: “Cerca de 400 respostas totais/dia; 40 era apenas uma referência de calibração, sem meta separada de novos.” Observar sobretudo blocos de aulas/matérias, também UC/semestre, sem regra fixa de média. Tempo/qualidade pesam mais que 400; cramming à parte. Um card associado a duas aulas continua único e não ganha prioridade por isso. Fato facilmente dedutível tende a azul/verso. Documentos ativos atualizados, opções Anki não alteradas.
- **F-C36 — correção do story teller e estudo AnKing:** “é um card que ensina e relembra, não necessariamente uma história”; pedido de aprender tamanho, escrita, fluidez e alvos no acervo real. Qualquer pequena relação clínica diretamente ligada à aula e já compreensível pode contribuir; sem cota e sem inflar azuis com clínica nova. ESTILO-ANKING registra amostra aleatória de 1.000 notas, leitura de 80 exemplos e conferência viva de 1.046 notas, sem escrita. Medidas em inglês são descritivas. Não repetir Q10 sobre tolerância a histórias/parágrafos.
- **F-C37 — autoria e preservação:** manter bom básico; aplicação no verso salvo ganho excepcional de recuperação própria. Preservar boa frente AnKing, ajudar pelo verso; alvos independentes que merecem revisão ganham perguntas atômicas com contexto suficiente fora do deck. Negrito econômico/aparência AnKing; não inventar mnemônicos com IA. Não dividir automaticamente notas já revisadas. Critérios no CONTRATO/ESTILO, aplicação incremental nas próximas aulas.
- **F-C38 — imagem e idioma:** imagem anatômica inteira como principal, grande/legível, zoom; clareza e reconhecimento real guiam escolha. Quando detalhe e contexto forem necessários em histologia, detalhe na frente e geral no verso. Rótulos embutidos ficam EN. Tradução somente nas próximas aulas, preservando tudo; inglês completo arquivado, sem UI bilíngue agora. Futuro add-on PT/EN vinculado à mesma identidade/histórico. Arquitetura atualizada, não implementado como efeito desta resposta.
- **F-C39 — uso e tarefas futuras:** sequência do professor em novos/painel/cramming; revisões regulares seguem agendador. Relatório reúne onde aprender, objetivos/contagens/pendências e poucos exemplos. Painel simples, definir depois. Tutor profundo e sucinto; explicar a confusão da sanguessuga antes de retentar. Email semanal **quando pedir**, sem envio/agendamento agora. Macros só bandeiras/suspensão; excluir pela interface. Voltar no tablet = desfazer última resposta, conforme [manual AnkiDroid](https://docs.ankidroid.org/#_app_bar); não executar undo pelo usuário durante auditoria.

## Reconstrução UC08 — 29/09/2026

- **F-C40 — reconstrução e papéis:** “quero refazer os cards da uc08, com ajuste de qualidades que fizemos. vamos fazer tudo do 0, sem e1”; “o claude vai fazer os decks, você vai gerar o plano”; GPT administra, Claude executa. Substitui, somente para a UC08, a restrição anterior de não reconstruir e a divisão por matérias. Nova seleção desde fontes atuais, sem reaplicar APKG/planos antigos; depois de instalada, corrigir incrementalmente preservando estudo. Estado: plano/fila e handoff preparados em [RECONSTRUCAO-UC08](RECONSTRUCAO-UC08.md); na preparação inicial, nenhum deck havia sido executado e o reset ainda não estava verificado. A execução posterior e o estado atual estão em F-C43/F-C44 e na fila vigente.
- **F-C41 — Drive e prova:** “dá para puxar slide sempre do drive”; “lembra o que é p1 e o que é p2, secreção é p2”. Buscar material atual diretamente, sem exigir reenvio manual. Motilidade FI08/FI09 = P1; secreções FI05/FI06 = P2. Inventário de 14 pastas consultado; sete slides de P1 e FI05 localizados. Detectada classificação contrária em `Matérias!AB1:AI22`; pedido explícito prevalece, planilha não alterada. Teste de regressão: não escolher prova por data/título nem importar fisiologia secretória inteira nas aulas de P1. Histologia estrutura–função e efeitos motores realmente ensinados continuam elegíveis no próprio recorte.
- **F-C42 — melhorar durante a execução:** “objetivo é ir fazendo, ajustando pipeline e geração, até fazermos decks-aula com extrema qualidade”. Ciclo aula → revisão → correção → instalação → feedback de uso → ajuste documentado. Codex administra critérios e revisão; Claude corrige e executa. Não fazer lote inteiro antes da calibração, trocar de direção por causa de detalhe ou exigir fiscalização card a card de Davi. Três pilotos de tipos distintos foram planejados inicialmente; o ritmo posterior de F-C43 exige retorno a cada par. O estado desta preparação não certifica a qualidade das execuções posteriores.

- **F-C43 — ritmo de pares:** "quero que você rode o plano, parando a cada dois decks para eu ver, daí faço ajustes e vamos melhorando" (29/09, após o plano do Codex). Claude instala após a revisão própria e a revisão Codex vem sobre a versão instalada; parar a cada dois decks. Teste: não encadear o terceiro deck sem o retorno de Davi sobre o par. Estado inicial: FI08 e BT03 instaladas 29/09, pausa do par. Depois vieram F-C44 e F-20260929-CLAUDE-01; incorporar esse retorno, sem pedir a Davi que certifique quantidade/cobertura/verdes. Estado posterior na fila/handoff.

- **F-C44 — reconstrução enxuta demais (29/09, FI08+BT03):** pedido literal registrado pelo Claude: “ficaram mts poucos cards, não cobriu a aula toda. alguns cards gigantes autorais e fora do padrão claude de formatação, tamanho e estilo. gostava mais dos decks de antes”; “ficaram poucos cards, no geral, ainda mais com poucos verdes”. Os relatórios locais confirmam cortes de irmãos como “triviais”, exclusão de pares e frentes em lista. Comparação histórica registrada: FI08 33 → 23 cards; BT03 35 → 21. **Decisão segura:** reparar cobertura relevante e escrita/apresentação, preservando identidades; não cortar irmãos pertinentes em massa nem usar tamanho pequeno como mérito. A contagem antiga não é meta. Estado: correções/revisão do par pendentes de conferência da versão viva.
  **Separação de evidência, 29/09:** a redação anterior do executor acrescentava “redundância só barra repetição literal”, “verde generoso” e “autoral em uma frase” como se fossem novas regras literais de Davi. Essas generalizações não estão nas falas transcritas acima. Preservadas no snapshot de alinhamento, não substituem o julgamento por ganho real, importância e escrita AnKing dos documentos canônicos. Não converter uma crítica de cobertura em licença para inflar o deck ou mudar todas as cores.

- **F-C45 — reforço de fontes, autoria e limite (29/09):** Davi reiterou decks alternativos; autorais “anking like” com storytelling que “não é história, mas ensina algo”; imagens preferencialmente de cards AnKing; bibliografia sempre; “pode ter card infinito, mas só para COBRIR A AULA”, sem autorar coisa sem importância, e “não tentar acertar isso sozinho”. Aplicação em README/ESTILO/EXECUCAO: cobertura relevante sem teto, fontes e busca reais, autoria excepcional calibrada, comparação com exemplos; dúvidas novas relevantes trazidas em candidatos concretos antes de generalizar. Não repetir o questionário de preferências já fechadas. Pedido de confirmar qualidade da tradução não equivale a aprovação: comparar versão real, conteúdo/estrutura/visual e declarar limites.

- **F-C46 — transferência entre sessões (29/09):** “sinto que toda vez que peço pro claude rodar o deck ele não tem os detalhes de como gosto, como se tivesse que ensinar e reensinar várias vezes”; “é importante que toda nova sessão do pipeline saia com qualidade o deck-aula, na qualidade que quero, não a que vc acha, tem que ficar muito claro para as sessões isso”. Falha observada: preferências existiam, mas entrada distribuída, handoff duplicado, estado antigo e regras de instalação conflitantes permitiam interpretações incompatíveis. Ação: consolidar intenção no README; toda sessão passa pela entrada de EXECUCAO e compara decisões reais com feedbacks/exemplares; handoff único, raiz só encaminha; comando e AGENTS/CLAUDE apontam à mesma rota. Teste de resultado: a próxima versão do par precisa aplicar esses critérios sem Davi reexplicá-los. **Estado: contexto corrigido documentalmente; transferência para a qualidade de uma nova execução ainda não demonstrada.**

- **F-20260929-CLAUDE-01 — calibração é do executor (29/09, após v3 de FI08/BT03):** perguntado se cobertura/quantidade/verdes estavam no ponto: "não sei dizer, você que tem que conseguir calibrar isso com base na quantidade de conteúdo da aula (e as bandeiras com base na importância a longo prazo/step 1 daquele conteúdo)"; "não sei o que importa duma aula dessa: quero que seja completo o conteúdo da aula + que coloque bandeira no que vale levar a longo prazo". Autorais v3: "pelo que vi por cima, sim". Teste: não perguntar a Davi se a quantidade ou o número de verdes está bom; o executor audita cobertura contra o conteúdo da aula (slide + vídeos + bibliografia) e cor contra valor longitudinal/Step 1, justifica no relatório e segue. Perguntas só para preferência nova ou ambiguidade material. **Origem:** entrada do Claude anteriormente rotulada F-C45, desambiguada pelo Codex por colisão com “reforço de fontes, autoria e limite”; fala preservada. Não interpretar o comentário de autoria como validação de toda a tradução/cobertura.

- **F-20260929-CODEX-01 — UC03 é a base a melhorar:** Davi: “os decks da uc03 estão mais calibrados com o que quero, queria só fazer esses pequenos ajustes”; “para a uc03 saiu legal, não sei porque vc se perdeu agora”. Origem: chat Codex de 29/09. Alcance: direção geral, sem autorização para reconstruir UC03. Ação: usar o conjunto UC03 como referência positiva de cobertura/experiência e corrigir os problemas já apontados (autoria, lacunas, imagens, tradução, retenção), conservando o que funciona. Comparação não copia volume, cores antigas ou falhas ainda conhecidas. Evidência: README, MEMORY, ESTILO e entrada Claude atualizados; aplicação à próxima entrega ainda deve ser verificada.

- **F-20260929-CODEX-02 — memória consolidada e 100 perguntas:** Davi: “acho que sua memória precisa ser mais consolidada no memory.md das coisas que quero realmente”; “faz um arquivo .md com 100 perguntas ... tudo isso com abcd”, incluindo desejos, forma, uso, Step 1, clínica, monitor, macros e ideias antigas. Reafirmou cobrir toda a aula, bandeiras para retenção e cards clínicos storytellers. Pedido repetido após interrupções, registrado uma vez. Ação: releitura do brainstorming atual no Drive e decisões antigas; questionário em CALIBRACAO-DECK-100-PERGUNTAS, com base, leitura atual e separação de confirmação/interpretação/aberto. Estado: 100 perguntas preparadas, respostas pendentes. Nenhuma opção vira preferência por falta de resposta; esta revisão extensa é solicitada, não autorização para repetir questionários indefinidamente. Memória/handoff preparados não são garantia absoluta de qualidade de qualquer IA.

- **F-20260929-CODEX-03 — feedback compartilhado e cumulativo:** Davi: “quero que todo feedback para qualquer um de vcs dois vá sendo gravado”; quer que os ajustes sejam acatados progressivamente no pipeline. Origem: chat Codex de 29/09. Ação: protocolo comum acima, registro também de feedback local e positivo; quem recebe preserva e atualiza a regra/estado na mesma sessão; ambos recuperam antes de produzir/fechar. Evidência: entradas AGENTS/CLAUDE/comando/handoff e operação encaminhadas ao mesmo registro. Limite: não é um coletor de chats nem sincronização remota instalada. O novo feedback do Claude sobre calibração já foi reconciliado nesta rodada, com colisão de ID resolvida sem apagar a fala.

- **F-20260929-CLAUDE-02 — continuar a fila UC08 sem E1:** Davi, chat Claude de 29/09: “continua criando os decks da uc08 conforme está no pipeline, mas sem e1”. Alcance: execução da fila de RECONSTRUCAO-UC08 (P1 primeiro: AN01 → AN02 → BT04 → AN07 → FI09), só cards, critérios do MEMORY. Entendimento: pedido de produção contínua de decks prontos; sem pausa obrigatória por par (Q097 não fixou ritmo) e sem pedir a Davi certificação de volume/cores. Mensagem posterior “continua”/“continue” após interrupção: mesma instrução, retomada sem reabrir escopo. Ação: P1 completa em inglês — AN01, AN02, BT04, AN07 e FI09 instaladas (runs `uc08-*-20260929a`), cada uma com fontes, matriz de cobertura, revisão renderizada por amostra e correções aplicadas antes do sync; compartilhados associados por tag (sem duplicar identidade nem mudar cor de nota de outra UC). P2: só FI05 tem material (Aula-3 “Digestão e absorção dos nutrientes”, que também cobre o esperado de FI06); demais pastas vazias em 29/09. FI05: pasta tinha só a aula 3 “Digestão e absorção dos nutrientes”; deck instalado (72 cards); aula de secreções não localizada. Estado: P1 entregue; P2 com FI05 instalada; demais aulas aguardam material no Drive.

- **F-20260929-CLAUDE-03 — relatório final com contagens:** Davi, chat Claude de 29/09, após a entrega da P1/FI05: “sempre no final devolve um relatório com quanitdade de cards de cada deck e a origem de cada um, também quantidade de bandeiras e coisas nesse sentido”. Alcance: geral, toda entrega de deck. Ação: relatório final ao usuário passa a trazer, por deck-aula lido do Anki vivo, notas/cards, origem dos cards (AnKing, BlueLink, Dope, Histology, LLU, Dorian, AnatoKing, autoral…), bandeiras por cor, novos/estudados/suspensos e notas associadas de outras aulas, com o total do ramo. Ferramenta somente leitura: `python3 arquivos-trabalho/relatorio_decks.py "NEBLI::UC08"`. Preferência no MEMORY (Uso, entrega); roteiro §6 aponta o script. Estado: aplicado nesta sessão ao ramo UC08.

## Ferramentas de estudo — 30/09/2026

- **F-20260930-CLAUDE-01 — campo de comentário, teclas e IA por Tab:** Davi, chat Claude de 30/09: “todo card tem que ter um campo vazio com ‘comentário’, que é onde eu vou deixar o comentário enquanto faço”; “quero ajustar para ficar em asdf ao invés 1234, também quero caps lock suspenda o card e que qwer adicione bandeiras na ordem: vermelha, verde, azul, rosa”; “também quero que fique na manga o add on que vamos montar conectado direto a uma ia, porque vou querer só apertar tab e receber uma explicação daquele card, mas sem usar api para isso, temos que pensar numa maneira”; “deixa isso pronto pros próximos”. Alcance: próximas entregas e estudo diário; revoga o “depois arrumo” de atalhos (Q088). **Ação:** (1) campo `NEBLI_Comentario` (nome já usado pelos tipos AnKing, pelo preflight e por `ler_comentarios.py`) passa a existir **vazio** em todo tipo de nota instalado; clones novos nascem com ele; o executor nunca escreve curadoria ali. Faltava em 4 tipos já em uso (IO 42 cards, MCAT 35, Anatomy 22, AnatoKing 8): `flashcards/scripts/garantir_campo_comentario.py` pronto; aplicar muda o esquema (confirmação na tela + sync completo), então **aguarda Davi sincronizar os outros aparelhos e autorizar**. (2) Add-on `anki-addon/nebli_atalhos` instalado no Mac por `python -m nebli.decks instalar-addon` e carregado sem erro após reiniciar o Anki: a/s/d/f = respostas no lugar de 1–4; q/w/e/r = vermelha/verde/azul/rosa (repetir tira); Caps Lock = suspender; `c` = escrever no campo de comentário (grava e marca `NEBLI_comentario::pendente`). Consequências: atalhos globais a/s/d desligados só na revisão; `e` deixou de ser Editar (botão continua) e `r` de repetir áudio (F5 continua). **Teclas ainda não testadas por Davi**; Caps Lock no Mac também alterna maiúsculas. Windows: mesmo add-on, reinstalar lá; AnkiDroid não roda add-on (teclado físico se configura no próprio app). (3) Add-on de explicação por Tab: **planejado, não construído**, desenho no MEMORY (CLI com a assinatura, sem API). Estado: aplicado parcialmente; pendentes o campo nos 4 tipos e o teste das teclas.

- **F-20260930-CLAUDE-02 — tablet, Shift, verdes e cram de Micro:** Davi, mesmo chat: “shift tem que ser edit o card. faz isso tudo para quando usar tablet + teclado conectado, usando pelo ankidroid. quando pensarmos no tab, tem que funcionar pros dois. como é o voltar pro card anterior no teclado? suspendi um card verde, mas esses nunca quero suspensos, volta todos. hoje quero fazer só card novo de microbio, me dá um deck só com card que nunca fiz de microbio. vou usar, por enquanto, da forma mais crammável. daqui um tempo começo a fazer 40 por dia na lógica certa”. Pergunta feita: agendamento do cram. Resposta: “Treino sem agendar”. **Ação:** (1) Shift sozinho = editar no add-on desktop; Caps Lock recusa verde. (2) AnkiDroid: sem add-on; passo a passo de Controles entregue no chat. Não dá para configurar o tablet daqui, e o AnkiDroid pode não aceitar Caps Lock/Shift sozinhos: testar. (3) Voltar = desfazer (Cmd/Ctrl+Z no desktop; Desfazer mapeável no AnkiDroid). (4) **44 verdes suspensos → dessuspensos** (registro `arquivos-trabalho/deck-ops/20260930-085739-dessuspender.json`). 38 deles vieram de uma suspensão em bloco de 108 cards de Antibióticos às 08:47 de 30/09; os 70 não verdes (12 azuis, 58 sem bandeira) ficaram suspensos, como estavam. (5) Filtrado “NEBLI · Microbiologia: treino dos novos”, sem reagendar: 308 novos de UC03::P2::Microbiologia, na ordem das aulas. Os 21 novos ainda suspensos daquele bloco ficaram fora. O Anki mostra esses cards na coluna de revisão, não na de novos. Novo `liberar --treino` no `nebli.decks`, com testes. (6) Tab: desenho no MEMORY para desktop + AnkiDroid. Estado: aplicado; teclas no tablet dependem da configuração de Davi.

- **F-20260930-CLAUDE-03 — voltar em v; 30 novos/dia:** Davi, mesmo chat: “quero que o voltar seja em v, nao cmd z. a meta vai ser 30 cards diários todo dia, inclusive fds. 30 novos, sem limite de máximo, vou fazendo o que acumular”. **Ação:** `v` = desfazer/voltar no add-on desktop (substitui tocar gravação de voz; Cmd/Ctrl+Z continua nativo), carregado sem erro após reiniciar; no AnkiDroid, mapear Desfazer → v. Preset NEBLI: novos/dia 9999 → **30**, revisões 9999 mantidas (sem teto), pelo `flashcards/scripts/nebli_novos.py --dia 30` (backup `arquivos-trabalho/anki-config-backups/20260930-092037-dia-30.json`). O limite vale para a árvore NEBLI inteira e se aplica todo dia. O filtrado de treino de Micro não é afetado. Hoje já haviam entrado 54 novos, então as aulas não liberam mais novos hoje. MEMORY atualizado em seu lugar (ritmo e atalhos). Estado: aplicado.

- **F-20260930-CLAUDE-04 — F é o que acerto com facilidade:** Davi, mesmo chat, durante o treino de Micro: “F TEM QUE SER o que acerto com facilidade”. Contexto lido no Anki vivo: no filtrado sem reagendar, Bom (`d`) e Fácil (`f`) mostravam “(end)”, então card acertado com esforço saía do treino como se fosse fácil. Interpretação do executor: `f` = Fácil já estava certo nas teclas; o erro era Bom também encerrar. **Ação:** atrasos do treino gravados na configuração do filtrado, sem reconstruir: De novo 1 min, Difícil 10 min, **Bom 30 min**, só Fácil encerra (`nebli/anki_addon.py`, `TRAIN_DELAYS`). Conferido no card em tela: botões <1m / <10m / 30m / (end). Os cards já encerrados com Bom antes da mudança não voltam sozinhos; Reconstruir traz todos de volta. Estado: aplicado.

- **F-20260930-CLAUDE-05 — teclado no tablet; f sem efeito:** Davi, mesmo chat: “salva tudo isso para ter sempre e no tablet também . shift tem que abrir edição também”; esclareceu: “digo dos comandos pra teclado, tem que dar no tablet também quando for fazer”; depois: “o f não tá indo como easy, simplesmente não faz nada também”. **Ação:** (1) causa provável do `f`: o menu Ferramentas tem “Criar baralho filtrado” na tecla F, e duas donas da mesma tecla deixam o Qt sem disparar nenhuma. O add-on agora estaciona, durante a revisão, qualquer atalho global ou de menu nas nossas teclas e o devolve fora dela. Carregado sem erro após reiniciar o Anki; **falta Davi confirmar o `f`**. (2) Tablet: AnkiDroid não roda add-on e não sincroniza configurações de teclado, então o mapa (a/s/d/f, q/w/e/r, Caps Lock, Shift = editar, v = voltar) é feito uma vez em Configurações → Controles. Passo a passo entregue no chat; não há como configurar daqui (sem adb nem acesso ao aparelho). (3) Sync AnkiWeb feito às 10:07 (preset 30/dia, filtrado de treino e atrasos; chegada no tablet não conferida). Estado: `f` aguardando teste; tablet aguardando configuração de Davi.

- **F-20260930-CLAUDE-06 — plano da explicação por Tab:** Davi, mesmo chat: “planeja como faríamos pra explicação do tab funcionar com qualidade e mínimo de atrito pra minha revisão”. Ação: plano entregue no chat e registrado no MEMORY (explicação pré-gerada no campo do card; Tab mostra; `userJs1` no AnkiDroid, conferido na documentação oficial; ao vivo só como fase 2). Estado: aguardando Davi aprovar o teste de viabilidade.

- **F-20260930-CLAUDE-07 — explicação que aparece e some:** Davi: “queria que essa explicação não ficasse marcada no próprio card, fosse algo que aparece e some. me faz perguntas aqui dentro do chat para entender bem o que quero”. Respostas, 13 perguntas no chat: usa Mac e tablet igualmente; Mac às vezes desligado quando está no tablet; espera tolerável **instantânea (até 2 s)**; pode guardar fora do Anki; onde guardar: “escolha você”; internet: “no geral, sim ... podemos considerar que sim sempre”; conteúdo: porquê/mecanismo, ligação com a aula, armadilha/contraste, “o que isso tem a ver com outras coisas que já sei”; tamanho: “2 ou 3. a ver, não sei”; só no verso; “é mais para eu aprender cards que não entendi bem por trás do que para me ajudar a responder. some com tab ou resposta ou qualquer coisa”; pergunta digitada: depois; registro dos Tab: pode; idioma: português. Durante as perguntas: “queria que tivesse bem pouco atrito entre pedir a explicação, ver e voltar pros cards”; “pode ser algo, no começo, só para o mac, depois expandimos pro tablet”. Ação: plano refeito (cache fora da coleção + sobreposição no Mac) e MEMORY atualizado; o plano do campo `NEBLI_Explicacao` foi descartado. Estado: aguardando aprovação do protótipo.

- **F-20260930-CLAUDE-08 — procurar projeto aberto para copiar:** Davi: “verifica, para ajustar com o que quero, se tem essa estrutura open source ou não na internet para nos inspirarmos e puxarmos bastante coisa”; “nexora é uma possibilidade de copiar? encaixa no que queremos? git tem algo?”. Ação: busca web/GitHub; nenhum projeto junta sobreposição que some, cache fora da coleção, CLI por assinatura e contexto da aula. Ideias a reaproveitar registradas no MEMORY. Nexora não localizado como ferramenta de Anki ou de estudo médico (só projetos homônimos sem relação); pedido link a Davi. Estado: aguardando link do Nexora e aprovação do protótipo.

- **F-20260930-CLAUDE-09 — add-ons instalados por Davi:** “instalei uns add ons pra caso sejam úteis para ti”. Instalados no Mac em 30/09, 10:21–10:25, e carregados: Advanced Browser (874215009), Review Heatmap (1771074083), VS Code For Anki (1910624632), Anki GoalBar (1071423745). Conferência: nenhum tem atalho na tela de revisão nas teclas do `nebli_atalhos` (Heatmap sem hotkeys configuradas; atalhos só em diálogos próprios). Para o executor, não são necessários: AnkiConnect já dá leitura e escrita. Para Davi: Heatmap mostra constância diária; GoalBar só tem metas semanais, mensais, anuais e personalizadas (30/dia ≈ 210 novos/semana) e veio com a configuração de exemplo do autor (texto de motivação de japonês). Não configurado: oferecido a Davi. Estado: aguardando.

- **F-20260930-CLAUDE-10 — versão final do plano do Tab:** Davi: “ajusta o plano do tab para o que você encontrou na internet e me entrega a versão final, em 3 etapas: para o mac, para o tablet e para offline. garante que vai ser aplicável, pouca fricção e agregar no meu aprendizado. quero principalmente que sirva para eu aprender mais com os cards que às vezes não lembro/não aprendi o mecanismo por trás”. Ação: teste de viabilidade no Mac com 3 cards reais errados hoje, somente leitura, nada escrito no Anki. `claude -p` pela assinatura funcionou: 17 s com o prompt padrão do Claude Code; 5 s e ~40× menos cota com system prompt próprio, sem ferramentas nem MCP. Qualidade boa; ajustes achados: tamanho acima do alvo em 1 card, “Liga com” citando card não verificado e um exemplo fraco (operon lac). Plano final no MEMORY. Estado: aguardando aprovação para construir a etapa 1.

- **F-20260930-CLAUDE-11 — construir já a exibição, conteúdo depois:** Davi: “dá para criar uma explicação num padrão bom por card, não? que aparece como pop up no card através de um addon, explicação conectada de algum modo com o card, aparece com o tab e a gnt modela o estilo que quero. irmãos com explicação diferente e explicação gerada no pipeline. daí a gente ajusta o conteúdoi a explicação, o conteúdo dela, já tendo o modo como ela aparece”. Entendimento: autorização para construir a etapa 1 do Mac agora: pop-up por add-on com Tab; explicação por **card**, não por nota, então irmãos têm explicações próprias; geração no pipeline; estilo num arquivo editável para modelar depois. Ação e estado: ver entrada seguinte.

- **F-20260930-CLAUDE-12 — etapa 1 construída; tablet tem add-on?** Davi, durante a construção: “tablet tem add on? se sim, é um caminho possível”. Resposta: o AnkiDroid não roda add-ons do Anki desktop; o equivalente é função nos modelos chamada por “Ação do usuário” (etapa 2). **Ação:** `nebli/explicacoes.py` (gerador; texto do card montado pelos campos, com o cloze deste card oculto; cards já estudados com o mesmo termo; lotes de 10 via `claude -p` com system prompt próprio), `config/explicacao-tab.md` (estilo, com exemplo inicial não aprovado), pop-up no `nebli_atalhos` (Tab no verso; qualquer tecla fecha e segue valendo; aviso se o card mudou; registro em `tab-log.jsonl`), testes `nebli/tests/test_explicacoes.py`, passo no roteiro §6. Geradas 91 explicações dos cards de Micro errados em 30/09: 90 ok e 1 “revisar” (card de nomenclatura pura). Mediana de 41 palavras, máximo 65; nenhuma cita card não verificado; cota equivalente US$ 0,31. Amostra lida: 3 irmãos de tetraciclina (explicações distintas; a do irmão que esconde o nome só reafirma a pista, fraca), transdução, enzimas de restrição, ferro, respiração anaeróbia (corretas). Dois bugs achados antes do uso e corrigidos: pop-up que ficaria preso ao responder com tecla; `%` do CSS que quebraria a montagem. JS conferido por sintaxe; Anki reiniciado e add-on carregado sem erro. **Não testado:** apertar Tab de verdade (não há como teclar daqui). Estado: aguardando Davi testar e dizer o estilo.

- **F-20260930-CLAUDE-13 — explicação maior, do básico à aula:** Davi: “a dashboard do guia do pas https://dashboard.guiaflix.com/login tem um bom mecanismo de criação de explicação, podemos copiar direto, daí só ajusta para ser menor e menos personalizada para o cursinho, mas seguindo a mesma lógica ... às vezes tem um card que não prestei atenção durante a aula no assunto ... isso é mt importante para cards clínicos, os quais a explicação precisa me levar do básico ao compreender o qeu o card tem a ver com a aula e aquela coisa básica que aprendi”. Depois, interrompendo a pesquisa: “gostei de como ficou a explicação dos cards, só acho que podem ser um pouco maior em palavras e no tamanho que aparecem na tela. algo como umas 8 linhas, profundo e sucinto”. Guiaflix: app Flutter atrás de login, sem código público nem cópia local; não foi acessado nem copiado. A lógica descrita (do básico ao que o card cobra) foi incorporada. **Ação:** estilo novo em `config/explicacao-tab.md` (Base → Por quê → Na aula → Liga com → Não confundir; ~90–130 palavras; cards clínicos do fundamento ao achado); pop-up maior (900 px, fonte 17, altura máx. 66% com rolagem); 91 explicações refeitas: mediana de 111 palavras, máximo 173; todas com Base e Na aula; nenhum “como no card”; cota equivalente US$ 0,47. Amostra lida: tetraciclina, exotoxina, morfologia (corretas). A de morfologia tem um “Por quê” de vocabulário que enche linha. O pop-up maior só aparece depois de reabrir o Anki: Davi estava revisando e não foi reiniciado. Estado: aplicado; aguardando Davi reabrir o Anki e dizer se ficou bom.

- **F-20260930-CLAUDE-14 — guia na raiz e explicações de toda a Micro:** Davi: “isso pode virar algum guia próprio na raíz do nebli para quem baixar o git ter acesso a essa forma de ter explicação. refaz a explicação e coloca nos cards de microbio, para eu ver, arrumar e depois generalizarmos como algo que vc fará sempre que gerar o deck, depois passamos para o tablet”. **Ação:** `GUIA-EXPLICACOES-TAB.md` na raiz (o que é, requisitos, instalar, gerar, estilo, limites). Pop-up separado em add-on próprio `nebli_explicacoes`, para quem baixar não herdar as teclas de Davi; `nebli_atalhos` ficou só com as teclas. `python -m nebli.explicacoes instalar` instala só o Tab e moveu a base já gerada; `instalar-addon` instala os três. Estilo sem o nome de Davi (“o estudante”); “já estudados” buscados em qualquer deck. Anki reiniciado às 10:59 com os dois add-ons carregados sem erro. Geração de todos os cards de Micro com `--refazer` iniciada em segundo plano. Ordem combinada: Davi vê e arruma na Micro → vira passo fixo do pipeline (já no roteiro §6) → tablet. Estado: geração em andamento.

- **F-20260930-CLAUDE-15 — refazer Imuno P2; Tab abaixo do card:** Davi: “deletei imuno da p2 e queria que vc gerasse o deck novamente, seguindo o padrão que arrumamos. me diz também se quando eu exportar vai manter essas explicações do tab. ainda quero que as explicações do tab sejam blocos maiores (não em palavras, mas em fonte) também que fique logo abaixo do card escrito, tipo no comentário, e que quando eu clique tab ela suma. pras próximas gerações pode aplicar já o que definimos”; depois: “quero decks só, bem completos e cobrindo bem o que há nas provas também (considera as provas da uc03 do drive)”. **Ação:** bloco do Tab dentro do card, logo abaixo do texto, fonte 21; instalado, com carregamento pendente de reinício do Anki. Exportar não leva as explicações (ficam no add-on, fora da coleção). Imuno P2 = Complemento + Inflamação: início e resolução; spec do Complemento pronta; decisões da Inflamação registradas; **nada instalado** (limite de uso atingido). Estado e próximos passos em `arquivos-trabalho/deck-aula-uc03-imuno-p2-2026-09-30/ESTADO.md`. Explicações da Micro em geração em segundo plano; conferir `resumo`.

- **F-20260930-CLAUDE-16 — autoral às cegas, sem português, bandeiras, Tab para todas as IAs, analista:** Davi, após o Codex concluir a Imuno P2: “consolida as mudanças e upa pro git. já terminei o que faltava com o codex, então só foca em garantir que a qualidade das próximas vai ser como combinamos e que qualquer chat que eu abra aqui você saiba disso. analisa o que ele fez depois e me diz o que ficou melhor e o que pior. analisa tudo, especialmente o que ajustamos nessa sessão, tipo o tab, que tem que estar filé para todas as IAs que forem trabalhar nisso. cards autorais tinham um padrão de usar ponto e vírgula, mas é mt ruim. quero que autoral seja indistinguível do anking às cegas. vi cards em português também, para as próximas não, quero alto nível do card de português naquele esquema de card que ensina algo enquanto cobra algo também. olha como ficaram as bandeiras também. o sentimento que dá é que o card anking te cobra um nome específico, mas te ensina um processo inteiro em um card só, sucinto, daí toda vez você pode associar o nome ao processo e o processo ao nome de forma fácil.”; e “quero que fique também analisado para ter um analista para me dizer se, a fim de melhorar a retenção, devo passar mais tempo num card, me forçando a lembrar ... ou se preciso tentar pensar menos e fazer mais ... um mega agente ... (precisamos planejar/pesquisar na net sobre isso, no git, no mundo acadêmico, no reddit, mundo dos cards...)”. Interpretação: “alto nível do card de português” lida como “o alto nível do card AnKing”, só em inglês daqui em diante. **Achados:** AnKing (1.500 notas) 1,3% com “;”, mediana de 15 palavras, 75% com um cloze; autorais NEBLI ~23% com “;” e vários com 25–33 palavras. Imuno: 6/16 autorais de Complemento e 4/17 de Inflamação reprovam no lint (“;” ou tamanho), 29/72 cards de Complemento são autorais; frentes em português em BT03 (36/37), FI08 (35) e Edema (12), Extras antigos em português (43 no treino de Micro); Imuno sem frente em português. Bandeiras Imuno: 97/179 verdes (54%); mecanismos centrais corretos; alguns detalhes clínicos e conteúdos de outras aulas verdes que deveriam ser azuis. **Tab:** o Codex melhorou o gerador (só cita card realmente revisado; bloqueia API paga; refaz quando o card ou o estilo muda; bloco logo após o texto do card), mas a geração do Imuno usou busca que depois caiu com o Anki fechado: 0 de 179 cards cobertos até esta sessão. Nomes de deck vivos levam o total, e `deck:"NEBLI::..."` exato, que o roteiro mandava usar, volta vazio. **Ação:** `nebli/lint_cards.py` (regras medidas; sai 1 em reprovação dura); regra “autoral indistinguível” no MEMORY, roteiro §3, CLAUDE.md e AGENTS.md; calibração de bandeiras no MEMORY; gerador para quando a busca volta vazia e `resumo '<busca>'` mede cobertura (gate de entrega no roteiro §6 e nas entradas); guia público corrigido; geração do Imuno + restante da Micro retomada; plano e pesquisa inicial do analista em `flashcards/projeto/ANALISTA-RETENCAO.md`. Decks anteriores não alterados (só com pedido). Estado: aplicado; analista planejado, não construído.

- **F-20260930-CLAUDE-17 — gravar os erros:** Davi: “grava os erros para não ocorrerem de nov”. Ação: tabela “Erros já cometidos — conferir antes de entregar” no MEMORY (16 erros reais de 29–30/09, cada um com a prevenção obrigatória), lida por toda sessão; CLAUDE.md e AGENTS.md já apontam os dois gates. Estado: aplicado.

- **F-20260930-CLAUDE-18 — verde com mais clínica:** Davi: “card verde pode ter um pouco mais de clínica mesmo, especialmente se for hy”. Corrige a calibração escrita em F-16, que mandava detalhes clínicos para azul. Ação: MEMORY (Bandeiras e tabela de erros) passa a admitir clínica ligada ao alvo como verde, sobretudo HY; azul para trivial, clínica lateral sem HY e tema de outra aula. Coerente com Q044/Q048. Decks anteriores não alterados. Estado: aplicado.

- **Estado do Tab em 30/09, fim do dia (continuação de F-15/F-16):** geração retomada pela busca exata dos IDs e concluída; gate `resumo` passou: Complemento 79/79 e Inflamação 163/163 (tags das aulas, com compartilhados), Imuno 179/179, Micro 551 atuais + 2 “revisar”, 0 faltando, 0 desatualizadas. Amostra lida: CH50/AH50, LAD, urato/NLRP3, corretas e no estilo. Os dois “revisar” são defeitos reais de cards da Micro, a mostrar a Davi (corrigir só com pedido): (1) “The [...] phase of bacterial growth…” com resposta “growth”, provável cloze original “log/exponential”; (2) triagem de estreptococo B com 36–38 semanas no card × 35–37 citadas da aula no Extra.

- **F-20260930-CLAUDE-19 — autorais demais e Extra longo na Imuno; “estou gostando mais dos decks”:** Davi: “sinto que ficou muitos cards de imuno autorais, ajeita isso. também não sei se o conteúdo foi coberto adequadamente, queria ajeitar isso pros próximos, para das próximas não ter cards excessivamente coberto como autorais, de detalha nada a ver”; “também acho que a quantidade de palavras dos autorais tá alta, especialmente comentário, destoango do anking. tem que manter todo tipo de padrão”; e, positivo, “estou gostando mais dos decks”. Contexto: o Codex tinha continuado em paralelo até 19:19, fatiando autorais (35 notas/49 cards, nenhum estudado). **Ação (pedido explícito, deck atual alterado):** 18 notas/23 cards autorais retiradas (detalhe ou alvo já coberto por AnKing/associado; lista e motivos em `reduzir_autorais.py`), autoral MBL/MASP trocado pelo AnKing 1487640175721 sem o esquema errado; snapshot, lock e readback. Extra dos 17 autorais restantes reescrito em bullets AnKing (8–14 palavras; `extras_padrao_anking.py`, readback ok). Cobertura conferida: 42/42 alvos de slide e prova com card. Explicações do Tab regeneradas só onde mudou; gate `resumo` passou nas duas aulas. `lint_cards` passou a checar Extra (metacomentário, parágrafo, tamanho) e, no plano, exige `autoria` + `busca` e avisa >20% autorais; falso positivo de português corrigido. Três autorais do deck Patologia (Inflamação aguda) associados à aula reprovam no lint, um com bandeira vermelha pessoal: não alterados sem pedido. Positivo: a direção atual (menos autorais, forma AnKing, Tab) está agradando. Estado: aplicado.

- **F-20260930-CLAUDE-20 — detalhe pode ser card; bandeira rosa para o muito lateral:** Davi: “mas garante que detalhe possa ser cards, só nao vire quando realmente não vale a pena. vamos criar uma bandeira rosa para cards muuuuito laterais, tipo esses que foram excluídos. codex terminou”. Pergunta feita: aplicar já na Imuno? Resposta: “Já aplicar no Imuno”. **Ação:** 53 notas/60 cards rosa, com tag `NEBLI::lateral`: 12 autorais retirados por serem detalhe voltaram com Extra vazio (os 6 que só repetiam AnKing ficaram fora); 41 AnKing laterais antes excluídos (clínica/tratamento de HPN, extras de AEH, mastocitose, núcleo de Chédiak-Higashi, extras de LAD, SIRS, reagentes de fase aguda laterais, LTD4, lisozima, demarginação por corticoide, degranulação IgE-independente), sem os dois esquemas errados. Script `adicionar_rosas.py`; lock, snapshot, readback: 60/60 rosa, nenhum suspenso. Explicações do Tab geradas; gate passou (Complemento 94, Inflamação 186; 0 faltando). MEMORY: Rosa (5) = muito lateral; regra de autoria revisada (detalhe útil azul, lateral rosa, excluir só o que não vale). Lint aceita `autoria: lateral`; roteiro pede cor 5 no plano. Codex terminou sua sessão. Estado: aplicado.

- **F-20260930-CLAUDE-21 — cor por aula para card repetido:** Davi: “um card repetido pode ser verde numa aula e rosa na outra, saiba disso, tipo uma condição clínica específica”. Substitui “uma recomendação” de Q069 para a cor. Limite técnico: uma bandeira por card no Anki. Ação: MEMORY e roteiro definem bandeira visível = maior cor entre as aulas e tag `NEBLI::cor::<lesson_id>::<cor>` por aula, usada por suspensão pós-prova, filtros e relatórios. Prospectivo: compartilhados já instalados não receberam tags retroativamente (só com pedido). Estado: aplicado nas regras.

- **F-20260930-CLAUDE-22 — 300 cards de Imuno hoje:** Davi: “aumenta pra 300 os cards imuno de hj” (P2 em 02/10). Interpretação: estudar hoje até 300 cards novos de Imuno, acima dos 30/dia do preset (que também limita as aulas). Ação: `python -m nebli.decks liberar imunologia` → filtrado “NEBLI · Imunologia: todos os novos”, com reagendamento normal e sem limite; conferido: 217 de 217 novos (Imuno não tem 300). Preset de 30/dia inalterado. Pendente: encerrar a liberação depois da prova ou quando Davi pedir (`liberar imunologia --encerrar`, os não estudados voltam às aulas). Estado: aplicado.

- **F-20260930-CLAUDE-23 — limite e filtrados:** Davi: “aumenta o limite pra dar pra estudar” — conferido que ele já estudava no filtrado sem limite (217 novos); o limite visto era o das aulas (preset 30/dia); explicado, nada alterado. Depois: “deleta os decks de cards filtrados”. Ação: `liberar imunologia --encerrar` e `liberar microbiologia --treino --encerrar`; `config/anki-decks.json` vazio; nenhum filtrado restante e 0 cards em filtrado; cards de volta às aulas com histórico. O treino de Micro já não aparecia na lista (removido antes). O log mostrou o add-on recriando o filtrado de Imuno às 20:15 e 20:16, provável efeito de apagar à mão; regra no MEMORY: encerrar pelo comando. Estado: aplicado.

- **F-20260930-CLAUDE-24 — apagar filtrado à mão; 200 novos/dia por uns dias:** Davi: “não, eles devem poder ser deletados a mão” (corrige a regra “encerrar pelo comando” de F-23); depois: “pros próximos dias aumenta pra 200 novos por dia, depois voltamos ao normal”. Ação: `nebli/anki_addon.py` trata filtrado já criado que sumiu como apagado à mão: tira do config e não recria (log “filtrado apagado à mão”); testes em `nebli/tests/test_anki_addon.py`; lógica recarregada no Anki às 20:17. Preset NEBLI 30 → 200 novos/dia (backup `anki-config-backups/20260930-201818-dia-200.json`), revisões 9999. MEMORY: regra do filtrado corrigida; 200/dia temporário, voltar a 30 só com pedido. Estado: aplicado.

- **F-20261001-CLAUDE-01 — Tab volta ao balão flutuante:** Davi, chat Claude de 01/10: “volta a resposta do tab para aquele modelo de meio balão flutuante, que aparece e reaparece”. Entendimento: desfaz a parte “logo abaixo do card escrito” de F-15; a fonte maior (21 px) do mesmo pedido foi mantida. **Ação:** `anki-addon/nebli_explicacoes` voltou ao balão fixo na parte de baixo da tela, por cima do card (largura até 960 px, rolagem acima de 66% da altura); Tab abre e fecha, qualquer tecla fecha; fechar por clique do mouse retirado, porque deixava o estado dessincronizado e o Tab seguinte não reabria. Guia e MEMORY atualizados; add-on reinstalado. **Não testado:** Tab de verdade no Anki; vale após reiniciar o Anki. Estado: aplicado, aguardando reinício e teste de Davi.

- **F-20261001-CLAUDE-02 — só os 200 mais úteis para a P2 da UC03:** Davi: “olha o deck da uc03 e deixa dessuspenso só os 200 cards mais úteis pras provas (microbio principalmente, vou fazer microbio crammado hoje)”. **Ação:** seleção feita pela IA cruzando os 1.107 cards não suspensos com as P2 antigas (`referencias-externas/uc03/provas-questoes.json`, Micro 2017–2025): 151 Micro (curva de crescimento, Gram/parede/LPS, álcool-ácido, antibióticos e resistência, genética da resistência, esterilização, microbiota, S. aureus, E. coli, S. pyogenes, toxinas), 27 Imuno (complemento, mediadores), 10 operon lac, 6 Bioquímica (jejum), 6 Patologia; irmãos redundantes fora. Os outros 907 foram suspensos por `nebli.decks.apply` (lock, registro, readback 200/200, sync solicitado); os 176 que já estavam suspensos não foram tocados. **Exceção temporária e explícita à regra “verde nunca suspenso”:** 298 verdes ficaram suspensos. Desfazer exatamente: `python3 -m nebli.decks desfazer arquivos-trabalho/deck-ops/20261001-092353-suspender.json` (lista dos 200 ao lado, `-plano-200.json`). Agendamento, flags e conteúdo intactos. Estado: aplicado; **pendente desfazer depois da prova** (P2 em 02/10), quando Davi pedir.

- **F-20261001-CLAUDE-03 — mais 100 novos fora de Bioquímica:** Davi: “agora aumenta mais 100 das outras que não bioquímica. isso os novos, não tô falando de antigos tb”. Entendimento: +100 cards **novos** das matérias que não são Micro nem Bioquímica; a contagem pedida é de novos (ponto ambíguo, avisado a Davi: se ele quis que os já estudados ficassem todos ativos, falta dessuspender). **Ação:** 100 novos dessuspensos, escolhidos pelas P2 antigas de IM/PT/GR: 56 Imuno (38 inflamação, 18 complemento), 33 Patologia (22 inflamação aguda, 11 edema/congestão), 11 Grand Round; Biologia Molecular não tinha novos; rosas fora. Registro `arquivos-trabalho/deck-ops/20261001-093627-dessuspender.json`, readback ok. UC03 agora: 300 ativos, 203 novos, 983 suspensos. O `desfazer` do registro `20261001-092353-suspender.json` continua restaurando tudo (não rodar o desfazer deste segundo registro). Estado: aplicado.

- **F-20261001-CLAUDE-04 — suspender os “verdes” (já feitos):** Davi: “suspende os que já estão verdes todos (tipo, que já fiz e lembro mid)”. Entendimento: “verde” aqui é a cor de **revisão** na contagem do Anki (card já graduado), não a bandeira verde; ambiguidade avisada a Davi. **Ação:** 49 cards em revisão suspensos entre os 300 ativos (20 Fisiologia, 10 Genética, 9 Patogenicidade, 5 Morfologia, 4 Operon, 1 Antibióticos; intervalos de 1 a 18 dias); os 48 em aprendizagem e os 203 novos ficaram. Registro `arquivos-trabalho/deck-ops/20261001-094504-suspender.json`, readback ok. UC03: 251 ativos. Para restaurar tudo depois da prova: `desfazer` deste registro **e** do `20261001-092353-suspender.json`. Estado: aplicado.

- **F-20261001-CLAUDE-05 — 200 novos por matéria:** Davi: “deixa 200 novos de cada matéria dessuspenso, dos que mais importam na prova”. **Ação:** só Micro tinha mais de 200 novos disponíveis, então só nela houve escolha: 200 de 307 (todos os de bandeira verde + os já escolhidos pelas P2 antigas + 10 de esterilização/toxinas/parede; ficaram fora 107 azuis e sem bandeira mais laterais). Nas demais entraram todos os novos disponíveis: Imuno 198 (inclui os 60 rosa, avisado), Bioquímica 194, Grand Round 57, Patologia 54; Biologia Molecular não tem novos. Não tocados: os suspensos por Davi antes de hoje (90 novos de Patologia, 22 de Micro, 2 de BioMol). Registro `arquivos-trabalho/deck-ops/20261001-095054-dessuspender.json`, readback ok. UC03: 751 ativos (703 novos + 48 em aprendizagem). Restaurar depois da prova continua sendo o `desfazer` dos dois registros de suspensão (092353 e 094504). Estado: aplicado.

- **F-20261001-CLAUDE-06 — Biologia Molecular inteira ativa:** Davi: “dessuspende todos os de biomol”. **Ação:** `python3 -m nebli.decks dessuspender "biologia molecular"`: os suspensos do ramo (Operon em procariotos) voltaram, inclusive os 6 que Davi tinha suspendido antes de hoje, por ser “todos”. Registro `arquivos-trabalho/deck-ops/20261001-100317-dessuspender.json`, readback ok. Estado: aplicado.

- **F-20261001-CLAUDE-07 — Micro só com os 100 novos mais importantes:** Davi: “de microbio deixa desusspenso só os 100 novos mais importantes”. **Ação:** dos 200 novos ativos de Micro ficaram 100: os 73 escolhidos pelas P2 antigas + 27 verdes de maior peso na prova (toxinas, S. aureus, S. pyogenes, E. coli, parede/LPS, esterilização); os outros 100 novos foram suspensos. Os 33 em aprendizagem de Micro ficaram ativos (ponto avisado a Davi). Registro `arquivos-trabalho/deck-ops/20261001-100356-suspender.json`, readback ok. Restaurar depois da prova: `desfazer` dos três registros de suspensão de hoje (092353, 094504 e este). Estado: aplicado.

- **F-20261001-CLAUDE-08 — refazer o deck de BioMol da P2:** Davi: “refaz o deck de biomol da p2, tá mt ruim”. Contexto: Operon em procariotos (UC03 P2), versão de 24/09 (51 cards, 16 autorais com dois clozes e Extra em português, anterior aos gates de 30/09). Sem detalhe de qual card incomodou. Estado encontrado: o deck já estava vazio e os 51 cards não existiam mais na coleção (apagados fora desta sessão); nada foi restaurado. **Ação:** corrida nova `arquivos-trabalho/deck-aula-uc03-biomol-operon-2026-10-01/`, do zero: slides + exercícios + P2 antigas, busca refeita, autorais no molde AnKing. Estado: tratado nessa corrida; aguardando o estudo de Davi.

- **F-20261001-CLAUDE-09 — ordem das fontes, completude, cores e Tab:** Davi, no meio da corrida: “me dá ele com cards prerencialmente das fontes que já conversamos (anking --> outros --> anatoking e mcat --> autorais) quero completude, com verdes, azuis e rosas bem classificados resposta do tab em tudo”. Entendimento: MCAT fica no mesmo degrau do AnatoKing (último entre os acervos, antes do autoral); cobertura de toda a aula; rosa usado de fato; Tab com `faltando: 0` e sem “revisar”. **Ação:** 60 notas / 74 cards (AnKing 13, MCAT 22, autoral 39; verde 34, azul 33, rosa 7), 1 associado; Tab 75/75 atual. Autoria de 53% declarada: os acervos não têm a genética de Jacob e Monod. Amostra cega em duas rodadas, ainda parcialmente distinguível (detalhes na REVISAO-DE-QUALIDADE da corrida). Preferência da ordem registrada no MEMORY. Estado: aplicado; Tab não visto abrindo no Anki.

- **F-20261001-CLAUDE-10 — o pedido de F-09 vale para todo deck:** Davi, depois da entrega do Operon, citando o resumo do critério (AnKing → outros acervos → AnatoKing/MCAT → autorais por último, cobertura completa da aula, classificação por cores, explicação do Tab em todos os cards): “isso é para todo deck que criarmos / essa explicação com taba”. Alcance: geral, todo deck novo. Entendimento: os quatro pontos são padrão permanente, com ênfase na explicação do Tab em 100% dos cards (inclusive compartilhados, sem “revisar” pendente). **Ação:** regra consolidada no MEMORY (Busca/autoria e Tab sem falha). Não altera decks anteriores sem pedido. Estado: ativo.

- **F-20261001-CLAUDE-11 — dessuspender GR2 pelo que já caiu:** Davi: “dessuspende os de gr2 com baseno que já caiu antes”. Estado: Grand Round 2 (diabetes) tinha 67 cards, 10 suspensos, todos pelo cram de `20261001-092353-suspender.json`. As P2 antigas quase não cobram diabetes direto em GR (2025 q5.1 = IGRA/TB; 2019 q2.13 = sepse); o que bate é osteomielite do Grand Round (2024 q1.17) e dano endotelial/aterosclerose no diabético (2016 q2.9, q2.12). **Ação:** 4 dessuspensos (pé diabético → osteomielite, osteomielite polimicrobiana por contiguidade, RM na osteomielite aguda, AGEs inativam NO); 6 seguem suspensos (Kimmelstiel-Wilson, retinopatia, pericitos, HbA1c falsamente baixa, peptídeo C, sorbitol c2), dois deles de bandeira verde, dentro da exceção temporária do cram. Registro `arquivos-trabalho/deck-ops/20261001-132503-dessuspender.json`, readback ok. O `desfazer` do registro 092353 continua restaurando tudo depois da prova. Estado: aplicado.

- **F-20261001-CLAUDE-12 — Micro: suspender os já feitos e os que não caem:** Davi: “SUSPENDE OS DE MICROBIO QUE JÁ FIZ ALGUMA VEZ OU QUE NÃO CAEM EM PROVA”. Estado antes: 133 ativos (100 novos + 33 com pelo menos uma resposta). **Ação:** 54 suspensos: os 33 com `reps>0` e 21 novos de temas que nunca apareceram nas P2 de 2017–2025 (toxicidade de aminoglicosídeos, fervura/pasteurização, toxoide, sequelas do S. pyogenes: ASO, febre reumática e GNPE, toxinas tetânica/botulínica/diftérica, Pseudomonas, Shigella, Salmonella, Klebsiella, um irmão de anaeróbios). Ficaram 79 novos: mecanismos de antibióticos, esterilização/desinfecção, microbiota, Gram/LPS/Ziehl-Neelsen/cápsula, identificação de estafilo/estrepto, fatores do S. pyogenes e patotipos de E. coli. Inclui verdes, dentro da exceção temporária do cram. Registro `/Users/davisousa/NEBLI/arquivos-trabalho/deck-ops/20261001-132733-suspender.json`, readback ok. Restaurar depois da prova: `desfazer` dos registros de suspensão de 01/10 (092353, 094504, 100356 e este). Estado: aplicado.

- **F-20261001-CLAUDE-13 — só os 200 novos mais relevantes para a tarde:** Davi: “deixa só 200 cards novos mais relevantes pra p2, vou revisar agora de tarde”. Estado encontrado às 13:35, mudado fora desta sessão desde 13:27 (não por registro em `deck-ops`): Bioquímica e Biologia Molecular inteiras suspensas; Micro, Imuno e Patologia inteiras ativas; 704 novos ativos. Tratado como escolha de Davi: Bioquímica e BioMol não foram dessuspensas. **Ação:** ficaram 200 novos ativos: Micro 79 pelo filtro das P2 de F-12 (24 deles já tinham sido estudados nesse intervalo e foram repostos por 8 de Imuno + 16 de Micro; a primeira escolha desses 16, por palavra-chave, trouxe temas nunca cobrados e foi trocada por resistência/antibiograma/parede/toxinas: `20261001-133715-suspender.json` e `20261001-133717-dessuspender.json`), Imuno 60 (complemento 20, inflamação 40; escolhidos pelas P2 e verdes), Patologia 46 (inflamação aguda 22, edema 13, correlação pat-rad 11), Grand Round 15. Os outros 528 novos foram suspensos (registro `20261001-133554-suspender.json`, plano ao lado) e 24 voltaram (`20261001-133633-dessuspender.json`). Cards já estudados não foram tocados: 318 seguem ativos. **Atenção para restaurar:** como houve mudança manual no meio, os `desfazer` de 092353/094504/100356/132733 não descrevem mais o estado; depois da prova, o caminho seguro é dessuspender a UC03 inteira (`python3 -m nebli.decks dessuspender UC03`) e reaplicar as suspensões pessoais anteriores a 01/10 listadas em `092353-suspender-plano-200.json` → `ja_suspensos`. Estado: aplicado.

- **F-20261001-CLAUDE-14 — suspender também verdes e vermelhos fora dos 200:** Davi, no meio de F-13: “mas suspende os verdes e vermelhos, tirando esses 200, tb”. Entendimento: bandeira verde (3) e vermelha (1) entre os cards já estudados ainda ativos na UC03 (os 200 novos ficam intactos); “verde” como bandeira, não como cor de revisão (ambiguidade avisada). Exceção explícita à regra “verde nunca suspenso”, temporária até depois da prova. **Ação:** 124 suspensos, registro `20261001-133741-suspender.json`, readback ok. Vermelha = pedido de revisar; a bandeira e o comentário não foram alterados. Estado: aplicado.

- **F-20261001-CLAUDE-15 — correção de F-14: verde e vermelho são as cores de revisão do Anki:** Davi: “verde e vermelho é cor de rev do anki”. Eu tinha lido bandeira verde/vermelha (124 suspensos em `20261001-133741-suspender.json`). O sentido dele é o da contagem do Anki: verde = em revisão, vermelho = em aprendizagem, como já em F-04. **Ação:** os 203 cards não novos que ainda estavam ativos (em revisão ou aprendizagem, de qualquer bandeira) foram suspensos, `20261001-134034-suspender.json`; a suspensão por bandeira de F-14 ficou contida nesse mesmo conjunto, sem efeito diferente. Davi já estava estudando: 42 dos 203 tinham resposta hoje, 9 deles dos 200 (viraram aprendizagem) e voltaram em `20261001-134053-dessuspender.json`; os outros 33 estudados hoje seguem suspensos, como pedido. UC03 ativa: os 200 escolhidos (9 já em aprendizagem). Lição: “verde/vermelho” ligado a revisar, na fala de Davi, é cor de contagem do Anki, não bandeira. Estado: aplicado.

- **F-20261001-CLAUDE-16 — sem “:” nem “;” nos autorais:** Davi: “há excesso de card autoral com : e ; , anota pra não ter nas próximas”. Alcance: todo autoral novo, geral; decks já instalados só mudam se ele pedir. Entendimento: frase corrida, sem rótulo com dois pontos (“Lac Operon: …”, “Cloning: …”) e sem ponto e vírgula juntando afirmações. **Ação:** o `;` já reprovava no lint; agora `:` no texto da frente (fora de horários/razões como 3:1) também reprova (`nebli/lint_cards.py`). Preferência escrita no MEMORY e na tabela de erros. Estado: ativo.

- **F-20261001-CLAUDE-17 — Shift não abre a edição; vermelha em todo card ruim:** Davi: “o shift também não tem aberto a barra de editar o card / coloco bandeira vermelha em todo card ruim por alguma razão”. (1) Shift sozinho (F-20260930-CLAUDE-02) não está funcionando no Anki do Mac; o log só registrava “carregado”, sem erro. Hipótese: no Mac o Shift não chega como tecla ao filtro do Qt quando o foco está no card (web). **Ação:** `nebli_atalhos` agora também ouve o Shift no próprio card (JavaScript, apertar e soltar sem outra tecla em < 0,8 s → abre a edição) e registra no `user_files/log.txt` qual caminho viu o Shift; instalado, **vale após reiniciar o Anki e não foi testado na tela**. (2) Bandeira vermelha = “card ruim por alguma razão” (pedido de rever), já é o sentido da tabela de bandeiras; sem comentário, o motivo fica desconhecido: sugerir `c` para registrar a razão quando der. Estado: Shift aplicado, aguardando teste de Davi.

- **F-20261001-CLAUDE-18 — Shift abandonado; comentário em C com Enter:** Davi: “shift ainda não abre, quero só poder fazer o comentário em C e que seja sobre algo que vc vá ler depois (daí com enter salva o comentário)”. Substitui o Shift-edita de F-20260930-CLAUDE-02 (e a tentativa de F-17): **o Shift deixou de ser atalho**, removido do add-on. **Ação:** `c` abre a caixa “O que há de errado ou a melhorar neste card?”, **Enter salva** no campo `NEBLI_Comentario` (com a tag `NEBLI_comentario::pendente`), Shift+Enter quebra a linha, Esc cancela; o executor lê depois com `flashcards/scripts/ler_comentarios.py` e o preflight, como já era. Instalado, vale após reiniciar o Anki; não testado na tela. Estado: aplicado, aguardando teste.

- **F-20261001-CLAUDE-19 — Tab em todos os cards da coleção NEBLI:** Davi: “coloca explicação pra todos os cards que estão sem e upa de uma vez” / “continua com as explicações”. **Ação:** geração em lote (7 processos paralelos por grupo de decks; um caiu por reset de conexão do AnkiConnect e foi relançado), `resumo 'deck:NEBLI*'` = atual 2172, revisar 0, desatualizada 0, faltando 0. Os 48 que o gerador marcou “revisar” foram escritos à mão em `arquivos-trabalho/tab-revisar/` (`escrever.py`): 40 de oclusão de imagem e 3 AnatoKing (rótulo lido na figura original sob a máscara) e 5 de texto. **Achados de card:** GLP do Grand Round 2 escondia só “GLP” (ambíguo com GIP): corrigido para “GLP-1” na nota; rastreio de GBS diverge entre o card (36–38 sem), o Extra (aula 35–37) e a recomendação atual (36 0/7–37 6/7), **não alterado**, explicação cita a divergência; “growth phase” (Fisiologia bacteriana) é ambíguo, explicação assume fase exponencial; limiares de exsudato são da tabela da aula. **“Upa de uma vez”:** as explicações ficam na base local do Mac; não há canal para AnkiWeb/tablet ainda (pendente de decisão sobre campo no card). Estado: Mac completo; Tab não visto abrindo na tela.


- **F-20260930-CODEX-01 — continuação Imuno P2 encerrada:** pedido “compreende e termina no estilo que tava indo”, só decks, slides e provas UC03. Instalados e conferidos: Complemento 55 notas/72 cards (43 AnKing + 29 autorais; 38 verdes/34 azuis), Inflamação 79/107 (84 AnKing + 3 MCAT + 20 autorais; 59 verdes/48 azuis). Associados por IDs, sem duplicar: 5 e 56; união 168 notas/228 cards. Novos 179 sem estudo/suspensão; originais, flags pessoais e estudo preservados. Feedback autoral recente aplicado: frentes focais, lint sem falhas duras, amostra cega final 16/16 compatíveis. Tab fonte 21 abaixo do texto instalado/carregado; teclas físicas não testadas remotamente. Imuno 228/228 explicações atuais; Micro 551 ok + 2 REVISAR, zero faltando/desatualizadas. APKG local UC03 1.245 cards verificado, sem upload, sem cache Tab embutido; filtrado vivo preservado. Revisão e limites: `arquivos-trabalho/deck-aula-uc03-imuno-p2-2026-09-30/REVISAO-DE-QUALIDADE.md`. Preferências já consolidadas no MEMORY, aplicadas sem nova calibração. **Atualização no fechamento:** executor Claude aplicou pedido novo de Davi (reduzir autoria/enxugar Extras). Preservado o ajuste: Complemento 44 notas/58 cards (44 AnKing/14 autorais; 34 verdes/24 azuis), Inflamação 73/99 (84 AnKing+3 MCAT/12 autorais; 56 verdes/43 azuis). União final 151 notas/206 cards, todos com Tab atual; 157 novos físicos. Pacote regenerado: 1.223 cards. Recibos iniciais ficam como histórico e não autorizam restauração.


## Calibração de uso e estilo — 01/10/2026, Codex

- **F-20261001-CODEX-01 — compreender o projeto antes da rotina de 30/dia:** Davi: “entenda profundamente o que quero do anki, onde estamos e detalhes sobre. quero ajustar detalhe, para quando começar a fazer os 30 por dia ficar realmente filé e poder me ajudar a decorar”. Alcance: recuperar intenção, preferências e estado real; preparar ajustes finos. Leitura de MEMORY, feedbacks recentes, roteiro, plano do analista e configuração do Tab. Conferência somente leitura no perfil User 1 em 01/10: 1.774 cards médicos (UC03 1.300; UC08 474); preset 200 novos e 9.999 revisões; FSRS global ligado (config `fsrs=true`), 1.363 registros de respostas dos cards presentes distribuídos por 5 dias; 10 vermelhos; zero comentários com tag pendente, um card com comentário preenchido. Tab: 1.169 atuais, 573 ausentes, 32 em “revisar”; nenhum desatualizado no instante da consulta. Contagens são retrato, não estado permanente. Suspensões de cram e estudo foram preservados. Não voltou a 30 nem mudou agendador. Estado: contexto recuperado; ajustes específicos de rotina ainda não solicitados.

- **F-20261001-CODEX-02 — aprender estilo AnKing por discriminação adversarial:** Davi: “tá, depois analisa os cards anking e os autorais, identifica a diferença e arquiteta um agente que tenta adivinha entre cards autorais que vc criar pra entender o padrão anking e cards anking, pro agente realmente tentar descobrir de várias formas qual é qual. daí vc vai testando como fazer cards autorais até nem o agente (que deve ser treinado com uma gama de cards anking) saber quando é o que com base em padrões. no fundo, quero que você aprenda a copiar o estilo anking pra card de todo tipo de coisa”. Alcance: método de produção prospectivo, exemplos experimentais e agente crítico; não autoriza reescrever/instalar em massa na coleção. Entendimento: aprender a construção pedagógica em famílias variadas, comparar às cegas por múltiplos ataques, refinar e medir em exemplos novos; evitar vitória por metadados, tema, cópia literal ou juiz fraco. Calibração em contexto e método persistido, sem alegar treinamento de pesos. Ação em curso: corpus estratificado local com partições separadas, card-mirror v2, infraestrutura de cegamento/métricas, rodadas reais e receita de redação. Evidência em `arquivos-trabalho/calibracao-card-mirror-2026-10-01/`. Estado: em execução; só registrar convergência onde as métricas realmente sustentarem.

## E1 — preservar a qualidade na condensação

| ID / pedido | Aplicação e teste |
|---|---|
| F-E01 · 03/09, rigor científico | Linguagem tecnicamente correta, definida na mesma frase, fluida e sucinta. Toda frase ensina fato, liga causas ou define/delimita termo. |
| F-E02 · 31/08, “escrito demais ... falar pouca coisa” | Cortar anúncio de conteúdo, legenda duplicada, repetição, conclusão que reconta, paráfrase sem ganho. **Não cortar mecanismo/porquê** nem converter prosa em lista. |
| F-E03 · 29/05, E1 sem figuras | Sem slide não significa sem figura possível. Procurar representação que ensine; inspecionar legibilidade e função. |
| F-E04 · voz e exemplares | EXEMPLARES guia gesto e prosa. Sem perguntas retóricas de abertura, falsa familiaridade ou pilha de siglas. Prosa predomina sobre boxes; fluidez não é checklist rígido. |
| F-E05 · tamanho e forma | Referência de E1 até 15 páginas, 8–10 subtópicos/miolo até 6000 palavras, exceção de completude declarada. Não inflar aula pequena nem suprimir conteúdo essencial para caber. Ver didatica/E1 e verificadores. |
| F-E06 · contexto suficiente | Limpar duplicação documental sem economizar instruções úteis. Ler referências relevantes integralmente. Exemplares, ajustes didáticos, detalhes técnicos e recibos preservados. |

## Processo e limites
- Davi quer autonomia dentro do pedido, perguntas sobre dúvidas reais, relatório sucinto e correção pelo executor; não quer fiscalizar card por card.
- Checkpoint em trabalho longo; não chamar execução parcial de pronta.
- Preservar originais/histórico, uso pessoal e lock; código/teste técnico não aprova semântica nem aprendizado.
- Validação para escala: amostra de origens/tipos variados + estudar alguns dias + provas reais. Não reativar quizzes/E2/E3.
- Vascularização aprovada como formato; não prova que toda versão/cópia posterior tem qualidade igual.
- 25/09, aprovado por Davi após a avaliação da consolidação: uma aula por vez, assim que o material cair no Drive, de preferência antes da aula; prova antiga no começo, junto com o slide (UC08: procurar no Drive); cor decidida no plano com a seleção; E1 do tamanho da aula. **A calibração do tamanho da E1 pela importância da aula está sendo resolvida em outra conversa de Davi**: não alterar didatica/E1.md nem a trava do precompile-check até ele avisar.
- Detalhes anteriores de processo e todos os feedbacks literais permanecem no arquivo preservado: [índice histórico](HISTORICO.md). Nenhum feedback foi descartado para encurtar a leitura.


## Calibração de aula, cores e autoria — 02/10/2026, Codex

- **F-20261002-CODEX-01 — fidelidade docente, carga variável e teste cego.** Origem: transcrição de voz nesta sessão. Trechos literais: “os cards vão aparecer no browser na ordem X”; “o verde é aquilo que eu tenho que manter a longo prazo”; “não é que toda aula tenha que ter 50 cards verdes”; “uma aula ter 100 cards verdes e 10 cards verdes [...] é muito plausível”. Resumo do restante: total determinado pelo conteúdo útil da aula; disponibilidade média de 40/dia nos sete dias; azul essencial para a prova sem igual necessidade longitudinal; rosa útil para bom desempenho na prova, pouco duradouro. Comparar aulas com provas, Step 1 e cursinhos do Drive para aprender a seleção, sem pedir ao aluno que ainda não estudou que calibre tecnicamente. Diabetes versus operon ilustra pesos diferentes. Futuramente recuperar bases de UC1/UC2/início da UC3; preferência anatômica pelo estilo de vascularização das vísceras e incômodo com alguns Dope Anatomy/AnatoKing confusos. Autoriza agentes independentes para testes cegos iterativos dos autorais contra AnKing. **Ação nesta sessão:** MEMORY e roteiro atualizados pontualmente, preservando alterações locais anteriores. 40/dia registrado como disponibilidade, sem inferir novos versus revisões nem mudar preset. **Estado:** preferência e procedimento registrados; comparação empírica entre aulas/fontes, ordenação visível no Browser e novas rodadas cegas ainda pendentes. Nenhum card, flag, suspensão ou agendamento alterado; não alegar calibração concluída por esta atualização documental.

- **F-20261002-CODEX-02 — profundidade delimitada e núcleo sustentável.** Origem: continuação da transcrição de voz. Literais: “ele deve abarcar o mundo dentro do que cabe na aula”; “Delimita bem os cards verdes”; “Alguns detalhezinhos passam e tudo bem”; “Não dá pra tentar abraçar o mundo”. Resumo: aprofundamento voltado à prova e ao plano docente, não acúmulo de rosas/clínica; poucas relações clínicas externas de encaixe excepcional. Para recuperar muitas aulas antigas, selecionar informações centrais duradouras em vez de revisar dez mil cards. Autorais continuam grandes, estranhos, com dois pontos/ponto e vírgula e sem storytelling; usuário deixou comentários no Anki ontem, a ler na calibração. Base ampliada de residência/Step/cursinhos/livros é desejo futuro. **Ação:** refinada a memória e descritas seis etapas verificáveis de seleção/revisão no roteiro existente. **Estado:** arquitetura documentada; comentários ainda não consultados nesta sessão, calibração empírica e implementação da ordem visual pendentes. Nenhuma mudança na coleção.

- **F-20261002-CODEX-03 — imagens autorais, créditos e Tab aprovado.** Pedido literal: “por que a IA não bota imagens do anking também pra cards autorais?”, “tirar fonte da imagem dos cards, não precisa mais disso”, “gostei de como ficou o tab”. Quer iniciar outra conversa apenas pedindo E1 + deck e testar o resultado longitudinalmente. **Ação:** busca/inspeção de imagens AnKing explicitada na autoria e no roteiro; remover rodapé visível de fonte de imagem na produção nova, guardar proveniência técnica; preservar formato/funcionamento do Tab; entradas comuns e comando alinhados ao pedido simples e à precedência de E1 explícita sobre exceção histórica UC08. Nenhuma remoção em lote nos cards antigos. **Estado:** aplicado ao procedimento prospectivo; não confundir com nova aula produzida/aprovada.

- **F-20261002-CODEX-04 — comentários vivos incorporados à calibração.** Leitura AnkiConnect somente leitura em 02/10: 15 notas com NEBLI_Comentario preenchido. Nove são de etimologia; preservadas sem generalizar regras etimológicas para cards médicos. Seis médicas: 1790261620263 (estreptolisinas, contraste visível entrega resposta); 1790335383627 (AGEs/NO, contexto insuficiente); 1790266486564 (catarata, conexão positiva com sorbitol); 1790266494282 (ultrassom renal, informação demais e falta de storytelling); 1790266484343 (Tab deve explicar o exame desconhecido); 1790335382969 (sorbitol/aldose redutase, exemplar positivo de mecanismo ensinado enquanto cobra alvo). **Ação:** exemplos positivos/negativos incorporados no MEMORY e revisão; prompt do Tab recebeu apenas instrução de explicar o que o exame mede, preservando estilo aprovado. Mudança de prompt muda o hash do cache: futuras entregas regeneram sua aula pelo gate existente; não regenerada a coleção nesta sessão. Comentários, marcas e cards não alterados nem marcados resolvidos. **Estado:** feedback lido/aplicado ao pipeline, correções específicas dos cards não executadas.

- **F-20261002-CODEX-05 — seleção/cores obrigatórias e teste cego efetivo.** Pedido literal: “em especialmente sobre seleção e bandeira, faço questão que isso entre nos próximos decks”, “arquiteta e aplica o teste duplo cego [...] impossível de nem eu distinguir”, “planeja, pesquisa e arquiteta para dar bom no próximo deck”. Entendimento: melhorar método conservadoramente, demonstrar aplicação real em cada nova aula e executar avaliação de estilo com agentes independentes; objetivo de indistinguibilidade não é garantia antecipada. **Ação e resultado:** v1 e v2 de 32 autorais × 32 AnKing, juízes separados (frente / frente + Extra), calibração exclusiva de 24 nativos, chaves fora dos contextos; 28–32/32 autorais ainda identificados. Método v3 com 2–3 espelhos AnKing melhorou o piloto em fatos novos (3–4/32 identificados), mas transferência Operon e aula FI05 não convergiram. Pesquisa scikit-learn/NIST, controles e limites em arquivos-trabalho/calibracao-card-mirror-2026-10-02/METODO.md. Estado: método de espelhos integrado ao próximo deck, equivalência universal não comprovada; distinguir estilo de correção factual e cobertura.

## Ordem no Browser e autoral por espelhos — 02/10/2026, Claude

- **F-20261002-CLAUDE-01 — os cinco pontos são o norte; Browser na ordem da aula.** Davi, sobre o resumo em cinco pontos (deck que é a aula; amplo dentro da aula; total × verdes como decisões separadas; autoral indistinguível; rodar só com “E1 + deck”): “sinto que ainda não fui entendido aqui [...] que é de suma importância. garante que será possível. continua aprendendo a fazer autoral com qualidade e arrumando browse”. **Achado:** o Browser estava ordenado por “deck” (ordem arbitrária dentro da aula) e 12 das 25 aulas não têm tag de ordem; BT03 e FI08 dividem o prefixo `fi08`; o Operon já estava instalado na sequência do plano, com 1 compartilhada sem posição. **Ação:** coluna ordenável “Ordem da aula” no add-on `nebli_decks` (`nebli/ordem.py`, `nebli/anki_addon.py`), gate `python3 -m nebli.ordem verificar`, roteiro §4 e os cinco pontos no topo do MEMORY. Loader copiado para o Anki; lógica testada com 7 testes e recarregada sem erro. **Estado:** falta Davi reiniciar o Anki, adicionar a coluna e ver; aulas antigas não foram retagueadas (só a pedido); nenhum card alterado.

- **F-20261002-CLAUDE-02 — cada autoral com 2–3 espelhos AnKing.** Davi: “gostei dessa ideia de cada autoral ter 2 ou 3 espelhos”. **Achado sobre as rodadas v1/v2 do Codex:** o redator via o card AnKing de origem e tinha de escolher outro alvo, o que forçava alvos estranhos; as correções foram regras em prosa e não melhoraram (60/64 → 63/64 identificados). **Ação (v3):** alvo descrito em português por um agente, 3 espelhos AnKing vivos por alvo (`nebli/espelhos.py`), redator sem acesso ao original, juízes novos, figuras retiradas das duas origens. Treino (24+24): 7/24 e 8/24 autorais identificados. **Teste em fatos novos (32+32): 3/32 só frente (acurácia 0,53; AUC 0,70) e 4/32 frente + Extra (0,55; AUC 0,74), com 1 falso positivo em cada.** Transferência com 24 autorais reais do Operon contra 24 AnKing de biologia molecular: 24/24 identificados antes e depois (p médio 0,86 → 0,77); os juízes apontaram o agrupamento do tema e moldes repetidos, e reconheceram não separar tema de estilo. **Limites:** piloto de 32 por origem; o CLAUDE.md do projeto entra no contexto dos juízes; dois cards do teste falham no lint (`;` copiado de espelho, 28 palavras) e ficaram no lote congelado; texto sem imagem. **Pipeline:** lint exige `"espelhos"`, card-author reescrito, roteiro §3 e gates de entrada atualizados. Teste cego para o próprio Davi em `arquivos-trabalho/calibracao-card-mirror-2026-10-02/v3/teste-cego-davi.html`. **Estado:** método aplicado ao procedimento; nenhum card instalado ou reescrito; aprovação de Davi pendente.

- **F-20261002-CLAUDE-03 — campanha por UC, APKG em português no Drive e requisitos de tradução.** Davi: “os cards algum teve algum em português? porque não é objetivo”; “podemos testar todo o pipeline numa aula?”; “estou pensando em fazer toda a UC01, 02, 03, 07, 08, 19 e 21 com cards, daí queria terminar de ajustar o pipeline. A gente monta E1 dos que faltam e cards dos que já tem [...] Também vai dar pra medir quantos cards em média há nas aulas”; “quero que haja um .apkg por UC no drive que vá sendo upado a cada vez que rodamos o pipeline [...] o ideal é que o .apkg do drive fosse traduzido pro português em tudo (não haverá o comentário com o tab nesses do drive por enquanto)”; “tradução tem que manter tamanho, cloze, ideias, retriviability... o que mais?”. **Entendimento:** a coleção de Davi continua em inglês; o português é só do pacote derivado publicado no Drive, por UC, atualizado a cada corrida, sem Tab por enquanto. Isso reautoriza o upload do APKG (antes pausado), na versão traduzida. **Conferido:** nenhum dos 80 autorais das rodadas v3 saiu em português; nenhum tinha imagem (teste só de texto, reaproveitamento de figura AnKing ainda não exercitado); coluna do Browser ainda não carregada (Anki não foi reiniciado desde 08:09). **Estado:** tradução não arquitetada em código; critérios propostos no chat aguardam decisão de Davi sobre destinatários do pacote (conteúdo AnKing traduzido é derivado de material de terceiros) e sobre a aula do piloto. Inventário das UCs (aulas × E1 × deck) ainda não feito.

- **F-20261002-CLAUDE-04 — piloto E1 + deck na P2 da UC08; autoral é minoria.** Davi: “para piloto, pega p2 da uc08. faz tudo do 0. o apkg do drive é só para mim, vai ficar guardado, pode pôr tudo”; “reiniciei o anking. roda o piloto e termina a calibração do que falta, como browse e autorais”; “estamos fazendo tudo isso para os autorais, mas lembra que eles são minoria no deck. prioridade naquele esquema: anking --> outros --> mcat/anatoking/dope anatomy --> autorais”. **Feito:** a P2 só tem material de uma aula (Fisiologia, “Digestão e absorção dos nutrientes”, 12 slides); deck refeito do zero e instalado (run `uc08-fi05-20261002a`): 92 notas/106 cards, AnKing 76, MCAT 3, autoral 27; 38 verdes/57 azuis/11 rosas; 9 notas vivas associadas; ordem `fi05-NN` verificada; E1 de 19 páginas compilada e vista página a página. **Erro meu corrigido após o aviso de Davi:** os 30 autorais iniciais foram escritos sem busca nos acervos externos, embora o plano dissesse que sim; a busca foi feita depois, 2 autorais deram lugar a cards MCAT e 2 rosas de baixo ganho saíram; o lint agora exige a evidência (`busca_externos`). **Coluna do Browser:** quebrava nesta versão do Anki (campo `uneditable` inexistente); corrigida e recarregada sem erro; Davi ainda não confirmou vê-la. **Autorais:** teste cego dentro da aula identificou 27/30 em duas rodadas; gate de indistinguibilidade não atingido; lições no card-author. **Não feito:** leitura do Aires, vídeos, renderização dos cards no Anki, upload da E1 e do APKG ao Drive, tradução. Detalhe em `arquivos-trabalho/deck-aula-uc08-fi05-digestao-absorcao-2026-10-02/REVISAO-DE-QUALIDADE.md`.

- **F-20261002-CLAUDE-05 — Drive como fonte central, pipeline completo e medos sobre o deck.** Davi: “faltou upar o pdf pro drive, renomear lá no próprio drive. pipeline completo: coloco slide no drive → peço pra IA rodar → E1 + deck → upa E1 e deck pro drive → renomeia pra seguir o padrão que estabelecemos → relatório → analiso → posso pedir ou não para aprender algum feedback”; “GUARDA O DRIVE NA MEMÓRIA E SE GUIA POR ELE PARA MUITAS COISAS. TEM AULAS, TEM LIVROS”; “meu medo é ter autorais demais e com baixa qualidade, com coisa que não importa [...] ter saído do formato storytelling, de clozes com uma resposta só altamente induzível [...] não ter abordado suficientemente a parte de hormônios, também não ter calibrado conforme esse capítulo da margarida [...] usamos o livro da margarida. também não houve calibração com aulas dos canais que gosto (ninja nerd, medicosis, osmosis, professor dave, dirty medicine, shomu, professor mike, mk fisiologia...)”. **Feito:** Drive montado em `~/Library/CloudStorage/GoogleDrive-dpbdes@gmail.com/Mon Drive/`; lidos Aires caps. 62 e 63 (`Margarida.pdf` na raiz; texto em `arquivos-trabalho/livros/`): os números do slide (3×10×20, amido 3–5%/75%, pepsina 10–15%, 9/7,5/1,4 L, glicose 80%) vêm do livro, sem conflito. Transcrições de 9 aulas (Ninja Nerd ×3, MK Fisiologia ×3, Dirty Medicine, Medicosis ×2) em `arquivos-trabalho/videos-fi05/`, lidas só por contagem de termos e trechos de hormônios, não assistidas. Deck FI05 recalibrado (`update2.py`): +7 AnKing (CCK células I, secretina ×3, GIP, sais biliares no íleo, transporte ativo secundário), 3 autorais reescritos (ENaC com aldosterona, portal × linfa, pepsina não essencial), 1 autoral retirado; total 98 notas/113 cards, AnKing 84, MCAT 3, autoral 26; 42 verdes/63 azuis/8 rosas; ordem e Tab refeitos. E1 recebeu hormônios, íleo, cadeia média, aldosterona (5.999 palavras, 19 páginas). **Entrega no Drive:** `UC08/Fisiologia/05 - Esôfago e estômago — secreções/` com `Digestão e absorção dos nutrientes - E1.pdf`, `… - slides.pdf` (renomeado de `Aula-3_MED_2026.pdf`), `….apkg`; `UC08/NEBLI - UC08.apkg` (515 cards, em inglês). Comando novo `python3 -m nebli.entrega`. **Não feito:** tradução do APKG; registrar no roteiro/MEMORY/ACERVOS o passo de livro + canais + entrega e os canais novos (Professor Mike, MK Fisiologia); atualizar REVISAO-DE-QUALIDADE com o delta 2; auditoria card a card dos autorais contra os medos listados; conferência de Davi da coluna do Browser.

- **F-20261002-CLAUDE-06 — fontes de toda aula.** Davi listou a base (slides + provas antigas + exercícios + material do CAOC), a bibliografia por UC e os canais a conferir sempre; “deixa gravado a longo prazo também. também grava que sempre tem que conferir esses canais que gosto”. Gravado em ACERVOS-REFERENCIA (seção de 02/10), MEMORY e na memória do Claude.

- **F-20261002-CLAUDE-07 — refazer tudo; memória que não se perde.** Davi: “termina o deck para ele estar completo, conforme a bibliografia e o que quero. também para estar na ordem da aula [...] quero que essa calibração vá para as próximas também, não que se perca nessa infinidade de .md (temos que resolver essa perda de memória)”; depois: “grava o que foi aprendido aqui. vamos refazer tudo a partir de hoje para estudar a longo prazo. a começar da p1 da uc08, da p2 da uc03, da p3 da uc03, da p1 da uc19 e da p2 da uc08 [...] decks que utilizarei com 40 cards novos todo dia”. **Achado:** ao aplicar o terceiro delta, a coleção já não tinha nenhum deck médico NEBLI (398 cards restantes, só Etimologia); Davi confirmou que apagou para refazer. Nada foi recriado. **Solução para a perda de memória:** a calibração virou (1) um bloco de seis passos no CLAUDE.md/AGENTS.md, que toda sessão carrega sozinha, e (2) `python3 -m nebli.gates <corrida>`, que falha sem evidência de fontes (slides, livro, canais, provas/exercícios/CAOC), ordem das origens, autoral minoritário com espelhos, ordem da aula, cores justificadas, revisão, Tab e entrega no Drive. Regra nova não vai para mais um .md: vai para esse bloco ou vira checagem. **Canais lidos na FI05:** MK Fisiologia ×3 e Medicosis (absorção) na íntegra; Ninja Nerd, Dirty Medicine, Dr Matt & Dr Mike, AK Lectures, Shomu's e Armando por trechos e contagem de termos; Osler e Osmosis sem aula encontrada sobre o tema. **Não consultado:** Guyton (não está no Drive desta conta; a pasta de livros indicada é de outra conta), provas UC08, exercícios e CAOC (não localizados).


## Estudo longitudinal — 02/10/2026, Codex, transcrição de voz

- **F-20261002-CODEX-06 — dia 1, pesquisa, 40 novos, heatmap e amplitude.** Literais: “Hoje é o dia 1 que eu vou começar a estudar a longo prazo”; “arquitete essas mudanças pra depois eu gerar elas todas com uma sessão separada com o Cláudio”; “40 novos cards por dia, mais todas as revisões decorrentes disso”; “no heat map fique verde os dias que eu cumpri a meta”; “pode ter cards infinitos pra uma aula”; “Melhor colocar do que não colocar”; “um núcleo verde, depois um azul, depois um rosa”; “no geral, eu tô gostando de como o deck tá saindo, isso é só ajustes pequeno”. **Escopo:** regenerar P2 UC03/P1 UC08 e começo P3 UC03/P2 UC08, mais P1 de Farmacologia (UC19 no registro anterior). Pesquisa ampla atribuída à próxima sessão Claude: AnKing, Anki, Steps, o que cai/não cai, boas práticas, tempo por card, botões e analista para acompanhar o estudo. **Entendimento:** preservar UC03 como referência; sem teto de cobertura, favorecer inclusão de alvos pertinentes e úteis, com núcleo longitudinal seletivo e cores justificadas; meta global de novos, revisões adicionais. O pedido de analista não define nova periodicidade automática. **Ação:** MEMORY atualizado no lugar, ambiguidade antiga de 40 respostas corrigida; plano existente ANALISTA-RETENCAO ampliado com pesquisa e especificação de meta/heatmap. **Estado:** arquitetura registrada; pesquisa nova, implementação do heatmap/analista, configuração do preset e regeneração reservadas à sessão de execução. Nenhuma escrita Anki/Drive nesta sessão.

- **F-20261002-CODEX-07 — Tab em duas extensões, HY e fundamentos verdes.** Origem: continuação da voz de 02/10. Literais: “uma um pouco mais storytelling [...] 20 linhas, e uma do lado de cinco linhas”; “Todo card high yield tem que ser bandeira verde, ainda que nem todo card verde tenha que ser high yield”; “fisiologia, anatomia e clínica [...] maior propensão a serem cards verdes”; “material do Calc [...] vasculhe e descubra onde tá”. **Entendimento:** “Calc” provavelmente CAOC, consistente com documento do próprio Davi localizado no Drive; não identificação confirmada da pasta geral. Exemplo espontâneo de fórmula/IP3 é evidência de preferência por não reter minúcias, não referência científica nem exclusão automática de sinalização. **Ação:** MEMORY refinado; desenho das duas versões no guia existente do Tab; caminhos encontrados em ACERVOS-REFERENCIA. **Estado:** sem mudança de prompt/cache/add-on/cards; busca local e Drive realizada, acervo geral CAOC ainda não identificado com certeza.

- **F-20261002-CODEX-08 — bibliografia explícita, vídeos do mesmo recorte, reset e provas.** Literais: “sempre você me pergunta [...] se não tiver ficado claro”; “se tá na aula do YouTube daquele professor, e é a mesma aula bate [...] colocar também nos cards e na A1”; “apaguei todos os cards lá do Anki”; “poucos autorais [...] naquele estilo”; “arquiteta a forma de regerar os cards da UC3 e da UC8”; “Também olha a prova antiga”. **Entendimento:** A1 = E1 pelo contexto; perguntar só bibliografia realmente indefinida; usar vídeos pertinentes para aprofundar; reset já realizado pelo usuário, sem nova exclusão/restauração. **Ação:** plano de regeneração no roteiro existente; autoria minoritária e espelhos preservados. Consulta real ao índice UC03 para inflamação aguda, questões de 2023–2025, em especial P2 2025 1.2/2.2 e P2 2024 1.16; não leitura integral dos PDFs. O índice mistura alguns enunciados/gabaritos e devolve ecos de outras provas: conferir PDF original na execução, sem importar automaticamente correspondências. **Estado:** arquitetura pronta para sessão Claude; não houve regeneração ou escrita Anki/Drive.


- **F-20261002-CODEX-09 — recuperar conversa e restringir campanha.** Origem: Davi reenviou a transcrição perdida e pediu “arquiteta essas ideias [...] só os decks da uc03 p2 + decks da uc08 p1 [...] vou gerar os decks com o claude depois [...] sem coisa se perdendo na memória”. Reconfirma F-06/07/08, sem novo questionário. **Ação:** preferências atualizadas em MEMORY, plano técnico na seção 9 de EXECUCAO-DECK-AULA, entradas CLAUDE/AGENTS e fila alinhadas; provas posteriores ficam backlog. Sem criar outro handoff. **Conferência:** consulta real ao inventário UC03 P2 e ao índice de complemento P2 2024/2025; lidas também entradas P2 2025 1.1–1.4. O índice tem ecos/segmentação imperfeita e não substitui PDF. Montagem `MEGA DRIVE/Medicina/Sem compartilhar/Provas` listou UC01/02/03/21; leitura das subpastas UC03, inclusive P2, retornou timeout. Não houve leitura integral/visual dos PDFs nem localização nova da UC08/raiz CAOC. **Estado:** arquitetura documental; fontes faltantes e adaptações do gate explicitadas, nenhum deck gerado/instalado.

- **F-20261002-CODEX-10 — bibliografia/canais reconfirmados e UC08 primeiro sem E1.** Origem: mensagens durante o planejamento. Bibliografia literal em lista: UC01 Lehninger/Alberts/Guyton; UC02 os três + Junqueira/Netter; UC03 Abbas/Robbins/Lehninger/Trabulsi (MEGA DRIVE)/Netter, clínica HCFMUSP; UC08 Guyton/Margarida/Junqueira/Alberts/Netter. Canais: Ninja Nerd, Medicosis Perfectionalis, Osler, Osmosis, Professor Mike, AK Lectures, MK Fisiologia, Dirty Medicine, Shomu’s Biology. Lista coincide com a seção atual de ACERVOS, agora reconfirmada, sem apagar referências anteriores pertinentes. Literal posterior: “o claude deverá ir entregando os decks, primeiro da uc08, sem E1 e conforme a bibliografia, sem voar”. **Entendimento aplicado:** UC08 P1 → UC03 P2, só decks neste ciclo, entrega incremental por aula revisada; bibliografia aprofunda o recorte, não autoriza assuntos laterais. Tab longo pode passar um pouco de 20 linhas; curto ~5. **Estado:** memória, entradas, fila e roteiro alinhados; implementação de heatmap/Tab duplo/analista e adequação dos gates são trabalho da próxima sessão Claude, não funções declaradas prontas. Sem escrita Anki/Drive ou pesquisa nova Anki/Steps nesta sessão.


- **F-20261002-CODEX-11 — verificar acesso real e consolidação.** Davi pediu “vê o acesso ao caoc arquivos e se tudo isso tá realmente consolidado” e indicou a pasta `10URthATN63lr0GSxN9ekgQrGJ1abzxNn`; depois confirmou “meu email fmusp tem acesso, mas o dpbdes não”. Teste real: conector identificado como dpbdes@gmail.com, metadados 404 e listagem vazia (não prova pasta vazia). Não foi possível ler o acervo indicado. Busca no site oficial encontrou Med nas Nuvens, igualmente inacessível com o Gmail; não substituir o link do usuário por esse candidato. **Ação:** localizador/conta/estado em ACERVOS e MEMORY; orientação para conectar conta FMUSP. Auditoria do código confirmou funções planejadas ainda ausentes (Tab duplo, heatmap, analista, auditoria automática HY). Corrigidas brechas estruturais do gate: escopo sem E1, cobertura estruturada do Tab atual, rejeição de cobertura vazia/revisar/texto vazio/checagem inconclusiva e plano vazio. Validação local: `python3 -m unittest nebli.tests.test_gates nebli.tests.test_explicacoes`, 9 testes passaram, com cache temporário e chamadas simuladas; sem instalação no Anki, sem leitura/alteração da coleção nem escrita Drive. Consolidação documental não equivale a implementação completa nem garante qualidade sem revisão de cada aula.

- **F-20261002-CLAUDE-08 — começar a gerar a P1; fontes e CAOC pelo plugin do Drive.** Davi: “quero que você comece a gerar os cards, com foco em seguir bem o conteúdo de cada aula conforme slide + provas/exercícios antigos da matéria, quando disponível + bibliografia de cada matéria (livro no caoc arquivos sempre, tem que ter o link fácil) + aulas do yt dos canais que gosto que abordam aquilo. se eles abordam é porque deve ser importante. começa pela p1. o plugin do google drive vai ter acesso ao drive do caoc arquivos, isso deve ser salvo na memória. hoje é o primeiro dia que vou começar a usar o anki sério”. **Ação:** link e regra em ACERVOS-REFERENCIA e MEMORY (Cobertura, item 4). **Teste real:** conector ainda como dpbdes@gmail.com, 404 na pasta do CAOC; pasta ausente da montagem FMUSP. Achado novo: drive da turma `TURMA 114` montado na conta FMUSP, com slides, exercícios, práticas, monitoria e Bibliografia Básica da UC08. Provas antigas da UC08 não localizadas (pasta de provas só tem UC01/02/03/21). **Estado:** produção da UC08 P1 iniciada por AN01, corrida `arquivos-trabalho/deck-aula-uc08-an01-esofago-estomago-delgado-2026-10-02/`; CAOC pendente de acesso.

- **F-20261002-CLAUDE-09 — feedback da AN01: cobertura item a item, ordem do painel, Netter e plano de geração em massa.** Davi, depois de abrir a AN01 (89 cards): “sinto que ainda faltou coisa que está no slide, no roteiro prático e teórico. em aula de anatomia, tudo isso pode estar coberto de forma fácil com IO do próprio slide, em último caso. ex: algumas partes do duodeno, colédoco, cárdia, antro pilórico. tudo isso estava no roteiro e no slide, mas não no deck. faltou uma conferência final para ver se cobria (adiciona isso como obrigatório muito agora, gate-hard extreme)”; “também os cards no painel não ficaram na ordem que os slides seguem, indo do esôfago ao duodeno de forma sistemática. os slides ficaram numa ordem qualquer. arruma e coloca gate-hard para não ocorrer de novo. também anota nos erros”; “gostei do deck, no geral. sinto que ficou bom”; “garante que você tenha conferido também o netter (pode fazer IO de imagem dele direto do drive também, se conseguir)”. Plano: “vamos gerar cards da UC08 (P1 e P2 do que há no drive), depois UC03 (P2 depois P3 do que há no drive), depois UC21 (insf. metab depois o resto [...] dá para se guiar muito pelas perguntas e pelos slides e pelos relatórios [...] na dic pode ser bem amplo, daí em verde o que está nas perguntas oficiais do caso e de azul/rosa o que forem outras coisas. organiza a pasta da UC21 (DIC), também, porque está bagunçada), depois UC01 e UC02 [...] mais importante ainda delimitar núcleo, daí dá para usar as provas antigas [...] o que faltar de slide nessas vale avisar. [...] quando a pasta tiver o material bagunçado, renomeia conforme o padrão [...] cria a arquitetura para saber que é uma geração em massa e que estamos, enquanto fazemos o deck, calibrando detalhes, daí esses detalhes servem para ajustar os futuros decks [...] e os que já foram gerados seguindo o padrão antigo, que devem ser corrigidos”. **Leitura do executor:** parte dos itens citados existia como oclusão BlueLink/AnatoKing (porções do duodeno, cárdia, antro), mas com imagens de outro atlas e sem nome legível no Browser, então Davi não reconheceu a aula; colédoco, ducto pancreático, corpo do pâncreas e ligamento suspensor não tinham card de identificação. **Ação:** gates duros em `nebli/gates.py` e `nebli/ordem.py` (ordem estrita por slide; `cobertura.json` item a item, conferido depois de instalar); regra e erros no MEMORY; plano de campanha no roteiro §9; AN01 corrigida na mesma corrida (reordenação e oclusões feitas do próprio slide). **Estado:** AN01 corrigida em 02/10 (v2: 125 cards, 43 oclusões do slide, ordem estrita, cobertura de 92 itens, Netter conferido, gate 18/18); falta Davi ver as oclusões e a coluna de ordem na tela. AN02 em preparo.

- **F-20261002-CLAUDE-10 — AN01 v2 aprovada; Dope, duplicação autoral, planejamento e revisão como gates; plano do ano.** Davi: “sempre que eu der um feedback: corrige o que veio antes e anota pra não ter de novo no futuro de jeito nenhum, odeio repetição de erro”; “gostei mais agora, me deu mais cards para escolher quais manter a longo prazo, ótimo”; “dope anatomy é ruim, evitar, usar só quando precisa e não tem outro lugar”; “não precisa mudar, mas cuidado com não criar cloze autoral pra estruturas já cobertas pelo deck igualmente”; “gostei!!!”; “o que foi errado antes tem que ser gate hard”; “outro tipo de fonte de direcionamento para os decks são os materiais de veterano, que vou colocando no drive de forma um pouco mais desorganizada”; “especial atenção à anato da UC02, que deverá realmente cobrir todas as aulas com satisfação, passando por tudo que há nos slides e de preferência card anking (cria um .md pra esse plano de geração de todos os decks do ano inteiro …)”; “antes de criar o deck faz o planejamento do que deve haver nele com base em todas essas fontes … o slide é a base, o resto ajuda a expandir e delimitar … tanto planejar quanto a revisão final (ajusta essas duas coisas para serem gate hard 100%)”; “ordem final: P1 UC08 --> P2 UC08 --> P2 UC03 --> P3 UC03 --> P1 UC03 --> insf. metab. UC21 --> resto da UC21 --> UC02 --> UC01”; “conta do CAOC tá no usp.br, não fm.usp.br. usp.br tá no conector do drive”. **Ação:** `flashcards/projeto/PLANO-GERACAO-ANO.md` criado; MEMORY e CLAUDE.md atualizados; gates novos em `nebli/gates.py` (planejamento, revisão final, Dope justificado, autoral sem duplicar alvo); AN01 corrigida (pranchas Dope trocadas por oclusão do slide). **Teste do CAOC nesta sessão:** o conector ainda devolve 404 na pasta e lista como “compartilhados comigo” os itens do dpbdes@gmail.com; a montagem local da conta usp.br está vazia. Avisado a Davi. **Estado:** AN01 v3 e AN02 entregues em 02/10 com os gates novos (22/22 cada); aguardando feedback da AN02.

- **F-20261002-CLAUDE-11 — feedback da AN02.** Davi: “cards primeiros (aquele que tem o slide, com clozes do lado) está ruim. ensina pouco, clozes não indicam nada... não há informações. ficou jogado, melhor retirar e pensar numa forma melhor de abordar cada uma daquelas estruturas”; “gostei de vários cards de anato sem imagem, tipo os que perguntam sobre o cólon”; “cards com peça de cadáver direto do slide ficaram legais”; “cards de volvulus e divertículo ficaram daora também (nesses, é essencial que o tab funcione bem, explique o que são essas condições, nomes em português...)”; “para anato, acho que autorais tem maior valor do que para outros decks. não é que cards autorais devam ser preferência, mas, ao que parece, parecem agregar mais em anato que em outras matérias”; “senti falta de cobertura da região reto-anal nos cards, ainda que tenham tido bons cards”; “gostei muito do deck no geral, estamos evoluindo”; “constrói BT03 e vamos seguindo em frente”. **Ação na AN02 (v2):** retiradas as 6 oclusões da legenda numerada (as partes do colo ficam nos cards de peça BlueLink e nos de texto sobre mobilidade); acrescentados 8 cards de texto de reto e canal anal (comprimento, três pregas, função da ampola, relação com a vagina, junção anorretal, válvulas, seios, vasos das colunas) e a fissura anal do AnKing; total 104 cards. **Gates novos:** oclusão do slide tem de apontar estrutura na figura (`aponta`), nunca legenda ao lado; cada bloco tem cards de texto além de identificação; build com pendência não deixa aplicar. **Tab:** regra nova em `config/explicacao-tab.md` (condição clínica definida em uma frase, nome em português); AN01 e AN02 regeneradas. **Estado:** aplicado; BT03 em produção.

- **F-20261002-CLAUDE-12 — seguir até mandar parar.** Davi: “continua fazendo até eu falar pra parar, vai seguindo esse ritmo, planejando, fazendo e revisando. lembra de bater se tem tudo da aula, se bate com todos os materiais disponíveis e tudo... vai pondo também no .md de planejamento o estado do projeto”. **Ação:** registrado no MEMORY; estado por aula em PLANO-GERACAO-ANO a cada entrega; BT03 entregue (90 cards, gate 24/24) com dez cards acrescentados na conferência final para slides que tinham ficado sem card. **Estado:** em andamento, próxima BT04.

- **F-20261003-CLAUDE-13 — feedback de AN07 (vascularização) e BT03/BT04 (biologia tecidual).** Davi: “cards iniciais ficaram zuados os IO. boa ideia, mas ficou zuada a execução”; “alguns outros IO também, especialmente autoral. fica meio cortado o cloze, só aparece uma parte da resposta”; “gostei da cobertura, mas realmente os IO autorais ficaram estranho”; bio tec: “muitos IO zuados”; “tem que cobrir bem de acordo com toda a bibliografia, mais as fontes que já falei… tem que cobrir teoria + identificação, sinto que há falta de teoria”; “cards de histologia tem nos referência externa. você está usando pouco referência externa… muita coisa que pode substituir vários IO autorais”; “verifica que está seguindo a ordem: anking --> outros --> autoral (sempre verificando a qualidade…)”; “verifica sempre que o anking e externo não cobre antes de fazer autoral”; “garante principalmente isso de excesso de visualizar, sendo que o importante é realmente aprender (como demonstra o próprio junqueira…)”; “continua”. **Causa:** `slide_io` mascarava linha a linha; num rótulo de duas linhas só uma era o alvo e a outra ficava sob máscara amarela, e o verso mostrava parte do nome. Caixas lado a lado no mesmo bloco do PDF viravam uma máscara sobre a figura. Busca `search` mascarava pedaço da linha. **Ação:** `slide_io` r2 agrupa o rótulo inteiro e nunca faz alvo parcial; `nebli.io_refazer` refez e atualizou no lugar as 145 oclusões vivas de AN01 (45), AN02 (39) e AN07 (61), com readback ok e prévias vistas. Na AN07, a oclusão do tronco intestinal, que mirava uma legenda sobre foto enquanto a figura ao lado mostrava o nome, passou a apontar o rótulo da figura. Gates novos: oclusão com `rotulo` inteiro e `busca`; histologia com identificação ≤ 25% e seções do livro na cobertura. BT03 v2 (115 cards: Histology 59, oclusões 26→13, autorais 10→4) e BT04 v2 (79 cards: Histology 36, oclusões 10→8, autorais 12→8) refeitas com as notas originais do deck Histology (só os clozes da aula), cobertura com as seções do Junqueira (cap. 15 e 16), Tab 100% e gates 27/27; AN01, AN02 e AN07 com busca registrada por oclusão (AnatoKing tem as estruturas em pranchas de outro atlas, mantida a figura da aula), seções do Moore na cobertura e gates 26/26; as cinco aulas reexportadas e entregues, e o NEBLI - UC08.apkg atualizado. Nenhum card tinha sido estudado. MEMORY, CLAUDE.md (item 11), tabela de erros e PLANO atualizados. **Estado:** feito; próxima FI08.
- **F-20261003-CLAUDE-14 — feedback de BT03/BT04 (biologia tecidual) e da fisiologia; calibração pelos canais.** Davi: “bio tec: cards enormes pra algumas coisas, péssimo. melhor recortar e fazer vários menores”; “aidna tem clozes zuados”; “gostei de fisiologia”; “calibrou tudo com a aula do ninja nerd e outros canais também? importante”; “lembra que esses cards do histology vc pode cortar, porque são mt grandes. não adianta, porque daí não tem repetição espaçada”; “ajusta isso e continua fazendo (ajusta o passado e não erra assim no futuro)”; “nesses do histology, dá para desmebrar um em alguns com o que há de mais importante”. No card de papilas linguais da BT03 ele escreveu (NEBLI_Comentario): “card gigantesco, não dá”. **Causa:** na v2 da BT03/BT04 (F-13) as notas originais do Histology entraram inteiras, em formato de apostila (até 937 caracteres, vários clozes, dicas “::s”, “::x”, “::related”); só os clozes da aula ficaram ativos, mas o card continuava enorme. Os canais foram lidos quase sempre em trechos e usados para confirmar o slide; o Ninja Nerd só foi lido em trechos na AN07, na FI05 e na FI09. **Ação:** as 54 notas do Histology (BT03 34, BT04 16, FI06 1, FI08 3) viraram cards de uma frase, um fato e um cloze de palavra inteira, com o mais importante de cada nota (`nebli.hx_cortes`, recortes em `hx_cortes.py` de cada corrida), sem o glossário longo no verso; instaladas pelo novo `nebli.delta` (nada estudado; o comentário de Davi foi atendido). Gates novos: card com texto visível acima de 250 caracteres fora do AnKing reprova, nota do Histology sem recorte reprova, cloze de pedaço de palavra ou com dica “::s/::x/::related/::all/::número” fora do AnKing reprova; canais exigem o Ninja Nerd da aula (ou a busca que mostra que não há) lido inteiro e cada canal com o campo `calibracao` dizendo o que mudou ou confirmou no deck. Calibração retroativa feita em 03/10: Ninja Nerd lido inteiro (SNE, motilidade esôfago/estômago, delgado, grosso, digestão de carboidratos, lipídios e proteínas, secreção cefálica/gástrica e intestinal, salivação, artérias do abdome, circulação hepática e hipertensão portal); mudanças: CMM verde (FI09), reflexo peristáltico novo (FI08), colesterol-éster-hidrolase nova (FI05), parótida serosa verde (BT03); AN01, AN02 e BT04 sem aula do canal (busca registrada). **Estado:** feito.
- **F-20261003-CLAUDE-15 — feedback geral da campanha e atalhos.** Davi: “sinto que falta a calibração com as referências que já passei”; “sinto que ainda falta a revisão final do deck”; “gostei da ordem que eles estão no browse”; “estou gostando dos decks”; “continua”; “suspendi uC03 porque não quero fazer agora esses cards”; “deixei alguns comentários em vários cards, percebe o padrão desses comentários e arruma (os de imagem, preferência para livros/anking, slide não)”; “tira essa impossibilidade de suspender card verde: só não quero suspender hy, se tiver a tag”; “para suspender verde quero clicar 2x no caps lock”; “quero enterrar card no shift tb”. Comentários nos cards (NEBLI_Comentario, 03/10): “poderia ter imagem” (AN02 reto–vagina, autoral; varizes anorretais, AnKing; papilas filiformes e valadas, Histology recortado); “cloze mt grande: poderia ser só increase intestinal surface” (vilos, MCAT, BT04); “cloze zuado” (oclusão do slide, AN02); “gostei dos cards bluelink” (AN01). Comentários antigos do deck de etimologia: cloze de uma palavra só, nunca “x ou y”; card que não explica o que pergunta confunde; “quando for ver os comentários, não apaga eles, vai mantendo, mesmo que estejam corrigidos”; “não pode ter nenhum erro já cometido mantido”. **Padrão:** o card que ensina estrutura (anatomia, histologia, patologia) precisa de imagem no verso, de livro da UC ou do AnKing, não do slide; cloze curto e de uma ideia. **Ação:** atalhos (Caps Lock suspende qualquer card salvo tag HY `#Low/HighYield::1-HighYield` ou `NEBLI::IA::step::HY`; verde pede dois toques; Shift sozinho enterra) instalados; regras e gates de imagem, calibração e revisão final card a card; recalibração e revisão final de todas as aulas entregues da UC08; os novos cards da UC03 entram suspensos, como Davi deixou a UC03. Feito em 03/10 nas 10 aulas entregues (AN01, AN02, AN07, BT03, BT04, FI05, FI06, FI08, FI09 e aula 19 da UC03): figuras do Junqueira, Moore e Robbins (slide só nos cards de leitura radiológica da aula 19), explicação curta no verso de todos os cards, papila ileal da AN02 trocada por card de texto (a oclusão antiga, já estudada, ficou suspensa com o comentário preservado), clozes longos encurtados (vilos MCAT, AN01), revisão card a card registrada; comentários colhidos com `nebli.comentarios`. **Estado:** feito; reentrega no Drive depois do Tab.

- **F-20261003-CLAUDE-16 — seguir na UC03; etimologia sumida; prompt para outra conversa.** Davi: “continua na UC03”; “continua fazendo os da uc03”; “também volta os cards de etimologia, que se perderam”; “me dá o prompt pra continuar em outra conversa com os cards da UC03 seguindo o que já consolidamos e também mantendo o feedback da próxima já duradouro”. **Achado:** os 398 cards de etimologia estavam inteiros, mas num deck `NEBLI-deck::Etimologia` órfão, fora da árvore `NEBLI` (resto do nome antigo da raiz), e por isso não apareciam com o resto. Todos estão novos e sem revisões no revlog; 4 suspensos e 9 comentários. **Ação:** cards movidos para `NEBLI::Etimologia` com a mesma subárvore e o mesmo preset (registro em `arquivos-trabalho/etimologia-volta-2026-10-03.json`), suspensões e comentários preservados; decks antigos vazios removidos; gate novo “nenhum deck NEBLI fora da árvore”. Na conferência, os .apkg de AN01, AN07, FI05, FI06 e aula 19 tinham sumido de novo da pasta do Drive: reexportados e reentregues; BT04 com 2 explicações do Tab desatualizadas, regeneradas. UC03 retomada: a campanha segue nela (aula 21, Grand Round 2, diabetes, e depois a ordem do cronograma). Os 57 cards da aula 19 continuam suspensos como Davi deixou; card novo da UC03 entra no estado em que a UC03 estiver na hora de instalar (suspensa, se Davi não tiver reativado). Prompt de continuação entregue no chat; o feedback que vier na próxima conversa vai para este registro, MEMORY e gates na mesma sessão, como todos. **Estado:** etimologia restaurada; UC03 a seguir em outra conversa.

- **F-20261003-CLAUDE-17 — Tab para quem nunca viu o tema (feedback da sessão anterior, trazido no prompt de 03/10).** Davi: “tab tem que explicar o card para alguém que nunca viu na viu o que está sendo testado ali, tem que ir do básico ao avançado, então pode passar a ser um pouco maior”. **Alcance:** geral, todos os decks (entregues e próximos). **Ação:** `config/explicacao-tab.md` reescrito: Base do zero (define cada termo de que a resposta depende) → Por quê em 3–5 passos → Mais a fundo (ponto avançado, se sustentado) → Na aula → Liga com → Não confundir; ~10–14 linhas, 150–220 palavras (substitui ~8 linhas/90–130). Amostra de 3 cards lida (172–199 palavras) antes do lote. Mudar o estilo deixa todas as explicações desatualizadas: as 10 aulas entregues são regeneradas. Gate novo em `nebli.gates`: mediana do Tab da aula ≥ 140 palavras (`explicacoes.cobertura` passa a devolver `palavras_mediana`). **Estado:** em andamento (regeneração em lote).
- **F-20261003-CLAUDE-18 — manter a qualidade; bibliografia; buscar card de tudo e autorar só o que importa e não se achou; regras do prompt de continuação.** Davi: “vamos manter a qualidade”; “lembra de checar a bibliografia e buscar card de tudo, fazendo só pro que importa ter não achou”. No prompt de 03/10: “autoral (≤ 15%, curto, uma frase, sem ";" nem ":")”; “Cloze de palavra inteira, ≤ 3 palavras (no geral = 1 ou 2), sem "x ou y". Nada de card gigante: nota grande se desmembra.”; “figura do aAnKing e do livro prefericalemnte. Verso com explicação curta.” **Alcance:** geral, retroativo aos decks da campanha. **Ação:** gate do autoral baixado de 25% para 15% e cloze fora do AnKing de 4 para 3 palavras, com reprovação de cloze “x or y/x ou y”. Nos decks entregues: 5 clozes de 4 palavras e 6 aulas acima de 15% de autorais (AN02 21%, FI05 25%, FI06 16%, FI08 20%, FI09 24%, aula 19 16%) a corrigir com nova busca no AnKing e nos externos por autoral; o que se achar substitui o autoral, e autoral de detalhe sem ganho sai (estudado fica suspenso com comentário). **Estado:** em andamento.
- **F-20261003-CLAUDE-19 — enterrar no `'`; imagens de livro ruins; fontes abertas de histologia.** Davi: “coloca o enterrar pro botão de '”; “estou gostando dos cards de bio tec do intestino, que estou estudando agora”; “único problema é que sinto que as imagens do livro não são boas, isso você poderia identificar sempre e trocar por melhores ou, o que ajudaria nesse caso, cortar aquele texto ao lado das imagens, deixando só a imagem mesmo. ou então pegando dos diversos sites ope source da internet (aka https://histologyguide.com, https://histology.leeds.ac.uk e https://histology.leeds.ac.uk). guarda essas ideias tanto para histologia quanto para outras matérias que o mesmo tipo de técnica pode ser aplicada: qualidade da imagem importante e intencionalidade também.” **Alcance:** atalho (desktop; no AnkiDroid o mapa é manual) e todas as imagens de todos os decks, entregues e próximos. **Ação:** `nebli_atalhos`: `'` enterra (Shift sozinho deixa de enterrar), instalado; vale depois de reiniciar o Anki. Imagens: cada figura de livro/acervo é vista e julgada por qualidade e intenção (mostra o alvo do card?); figura do livro entra recortada, só a imagem, sem o bloco de legenda/título ao lado (`nebli.img_figura`); se continuar ruim, trocar por imagem de fonte aberta (Histology Guide, Leeds Histology Guide) ou AnKing. Gate novo: toda imagem de card fora do AnKing tem registro em `imagens-vistas.json` da corrida (qualidade, recorte, intenção) e figura do deck Histology não entra sem recorte. BT03/BT04 (e FI06/FI08, que usam o Histology) corrigidos. **Estado:** em andamento.
- **F-20261003-CODEX-20 — três comentários novos da BT04, lidos em 03/10.** Literais preservados no Anki: `migracao` — “gostei muito dessa imagem!!!! porém, cloze pode ser mais curto, ficou ruim de lembrar cloze também fica melhor, quando dá, no fim da frase”; `enterocito-borda` — “cloze mt grande, ruim de lembrar”; `grosso-mucosa-haustros` — “isso é mais de anato, não desse deck”. **Regra geral:** cloze curto (preferir 1 palavra) e, quando natural, no fim da frase; não fazer card de anatomia macroscópica sem objetivo histológico em um deck de biologia tecidual. A imagem aprovada da migração permanece. **Ação:** cards vivos corrigidos por delta, com comentários, estudo e flags preservados; haustros já têm cobertura na AN02. Checagem automática do cloze ≤ 3 palavras já existe; regressão de escopo da BT04 adicionada ao gate. **Estado:** cards corrigidos; imagens e reentrega da BT04 ainda em andamento.
- **F-20261003-CODEX-21 — próxima aula após GR02.** Davi: “feedback deck gr02: depois que terminar tudo desse deck, roda o primeiro da p3 da uc03, de fungos, que tá no drive. mb dos fungos.” **Ação:** exceção explícita à ordem anterior da fila: só depois de concluir a GR02 com gate verde e entrega, seguir para a primeira aula da UC03 P3, Microbiologia dos Fungos, usando o Drive; não começar outra aula da P2 antes dela. Sem E1, cards em inglês e suspensão da UC03 preservadas.
- **F-20261003-CODEX-22 — não pedir permissão repetidamente.** Davi: “nunca mais pede permissão”. **Preferência operacional:** usar as autorizações já existentes e executar ações em escopo sem interrupções; se a sandbox exigir uma nova aprovação para uma ação indispensável, o executor não pode contornar essa exigência e deve explicar o bloqueio com precisão. Não pedir briefing ou confirmação desnecessária.

- **F-20261004-CODEX-01 — concluir Microbio e seguir por toda a UC03.** Davi: “termina o deck de microbio no anki, com os tabs, depois já continua pra fazer todos os da UC03”; “confere pra ver se microbio bate com conteúdo da aula + capítulos correspondentes do trabulsi + prova antiga + material de veterano que está no drive (em outros, dentro de UC03)”; “vai caminhando até eu pedir pra parar de fazer deck, no final dou feedback de tudo”. **Escopo:** concluir Biologia geral dos fungos já instalada, conferir as fontes indicadas e os Tabs, depois continuar UC03 aula a aula, sem E1 e sem pedir confirmação por aula. **Estado:** retomada em 04/10; apostilas localizadas em `UC03/Outros/Apostilas de veteranos ` (há espaço final no nome da pasta); revisão ainda em curso.

- **F-20261004-CODEX-02 — continuidade após conflito cobertura × autoria em Fungos.** Pergunta do executor: cobrir nutrição por absorção, micélio e etapas da reprodução sexuada sem equivalentes nos acervos ultrapassa 15%; pediu exceção só nesta aula. Resposta literal de Davi: “continua”. **Interpretação explicitada no chat:** seguir completando a aula com exceção local de autoria, sem inflar o total para baixar a proporção. Teto geral de 15% permanece para as demais aulas. Estado: ampliação em preparo, proporção real será informada.

- **F-20261004-CODEX-03 — Tabs e sincronização ao concluir Microbio.** Davi: “depois já cria os tabs e coloca no anki”; “continua e dá sync quando terminar no ankiweb”. **Aplicação:** Tabs completos são instalados antes da entrega da aula; ao concluir o lote autorizado, sincronizar pelo Anki aberto e registrar a resposta da integração. Em Fungos: 66/66 Tabs atuais e `sync` aceito pelo AnkiConnect sem erro em 04/10.

- **F-20261004-CODEX-04 — planejamento completo precede cada deck, e Edema precisa de correção.** Davi: “continua fazendo de tudo, até eu pedir pra parar”; “lembra de seguir a ordem: planeja, executa, revisa, para cada deck”; no deck de Edema faltou calibrar com prova antiga, material de veterano do Drive oficial, Robbins, capítulo de edema, exercícios e vídeo-aulas dos canais que acompanha. **Correção:** não considerar uma fonte ‘consultada’ por busca, excerto, transcrição parcial ou referência indireta. Para cada aula: primeiro plano com leitura integral e localizadores de slides, capítulo da bibliografia especificamente pertinente, provas originais, exercícios, material de veterano do Drive oficial e transcrições de canais; só então selecionar e escrever cards. Edema entra em refação de curadoria antes de avançar Patologia Ambiental. Aplicar a mesma sequência aos próximos decks; continuar sem pedir confirmação até Davi mandar parar.

- **F-20261004-CODEX-05 — cobertura recente inferior à UC08.** Davi: “sinto que nesses últimos decks não ficou tudo coberto; os decks da UC08 estão de melhor qualidade; analisa e entende a diferença que o Claude tinha.” Auditoria dos artefatos: UC08 AN01/BT03/FI05 têm 89–116 itens de cobertura atômica, 95–123 cards e uma referência ampla aos slides; Ambiental ficou em 41 cards para 35 slides, com referências a 11 slides e 27 Extras genéricos repetidos; Morfologia ficou em 36 cards para 45 slides, com 17 slides referidos. Causa: a produção recente selecionou alguns temas e usou `cobertura.json` para espelhar essa seleção, em vez de usá-lo para verificar cada elemento da aula; também aceitou cópias AnKing pouco recortadas e versos genéricos. **Ação prospectiva:** usar o método UC08: inventário atômico de slide/figura/roteiro/exercício antes da seleção, mapeamento a card ou exclusão explícita, revisão do inventário contra o Anki instalado, verso contextual para cada cópia e imagem de AnKing/livro quando a estrutura pede reconhecimento. Os últimos três decks não serão alterados sem pedido explícito, mas entram em fila de refação.

- **F-20261005-CODEX-01 — refação de Edema: correções verificadas e bloqueio real de Tabs.** A corrida `deck-aula-uc03-pat05-edema-congestao-refacao-2026-10-04` passou de 60 para 67 cards após a revisão viva: retenção renal primária agora cobra dano glomerular, queda da GFR e retenção de sódio/água; o conjunto renal separa mecanismo primário de hipoalbuminemia; a sequência de dano por neutrófilos à barreira alvéolo-capilar recebeu card. Há 46 alvos atômicos, 55 notas, 41 verdes, 26 azuis, 57 cards AnKing e 10 autorais (14,9%). Campos, ordem e cobertura foram relidos contra o Anki vivo; o gate está em 38/40. A assinatura Claude continua em limite semanal. Um gerador pelo CLI Codex autenticado em ChatGPT, sem `ANTHROPIC_API_KEY` nem API paga, validou 31 Tabs atuais de 150–220 palavras; o restante não foi instalado quando ficou curto ou demorou sem saída válida. **Estado:** entrega, `.apkg`, Drive e sync final permanecem bloqueados de forma explícita até 67/67 Tabs e a revisão final deles; não declarar Edema completo antes disso.


- **F-20261008-CODEX-01 — plano com Astra, Codex maestro e Claude executor.** Davi pediu analisar pipeline, decisões anteriores, cards e comentários antes de propor plano para aprovação. Três frentes: corrigir cards atuais, corrigir pipeline para próximos decks e renomear slides fora do padrão do Drive. Literais centrais: “a boa imagem deve embasar diretamente o conteúdo do card, sem excesso de informação”; “card com informação que já há em outro card não há necessidade, a menos que ajude a entender algo de maneira mais profunda”; “todo HY tem que ser verde”; “não vamos gerar E1”; “apagar decks da UC03, que foram feitos pelo codex, exceto por GR02”. Reafirma aula completa e em ordem, bibliografia conhecida recuperada da memória, provas/exercícios/CAOC, Step e material de veteranos; canais indicados no MEMORY. UC17: Machado, Neuroanatomia Funcional, 3ª ed., Manole; UC19 Rang & Dale/Outros. UC21 introdutória, caso guia cobertura, perguntas/HY guiam verde. E1–E3 opcionais, acessíveis na raiz; padrão só deck. Tab longo (~20 linhas) e curto (~5), narrativa causal com visão macro. Créditos de imagem fora da revisão. Pesquisa delimitada pelo Claude sobre AnKing e estatísticas integra o plano.
  **Esclarecimentos diretos no chat:** (1) “B — Só as UCs médicas; Etimologia fica para depois.” (2) “B — Incluir nesta rodada a reconstrução pelo Claude, já no novo padrão.” (3) Heatmap, Tab e ordem entram agora, mas “so suspensão por prova nãi. isso faço na mão”. Esta última resposta revoga suspensão automática pós-prova prevista antes.
  **Evidência:** leitura viva em `arquivos-trabalho/plano-ajustes-2026-10-08/`: 1.178 cards médicos/1.025 notas; 88 comentários médicos dos 98 totais, dez com crítica depois do último CORRIGIDO. UC08 798; UC03 380. PR02 foi feita por Claude conforme revisão da corrida e será preservada junto de GR02; quatro reconstruções propostas: Morfologia, Edema, Ambiental, Fungos. UC19 ausente na árvore atual. Exemplo visual conferido: card sobre reto/vagina usa prancha completa com pelve masculina e feminina, dispersando o alvo. Elogios a BlueLink, vascularização e imagens direcionadas também calibram.
  **Estado:** proposta em `PLANO-AJUSTES-ANKI-2026-10-08.md`, aguardando aprovação. Só leituras externas e artefatos locais de planejamento; nenhuma alteração Anki/Drive aplicada. Ajustes de código, revisão integral e validação móvel ficam para execução do Claude.


- **F-20261008-CODEX-02 — Geração 2026 como última etapa do plano.** Davi: “vamos gerar deck-aula de todas as aulas que tive em 2026 e estão no drive”, abrangendo UC01, UC02, UC03 inteira, UC19 com o que há e UC21; “primeiro: qualidade do deck, para cobrir bem a aula, depois vamos gerar os decks”; “não vai ser em um dia, é um plano a longo prazo”. Reitera exclusão/reconstrução dos decks Codex UC03 exceto GR02. Fontes checadas são essenciais para determinar cobertura, quantidade, profundidade e direção; E1 existente é fonte possível, não geração de nova E1. UC02 exige identificação de lâminas conforme materiais e prova; Davi ainda adicionará apostilas próprias. UC21: caso guia cobertura, perguntas/HY guiam verde, amplitude introdutória integrando básico e clínico, fisiopatologia antes de manejo especializado. Reitera fidelidade extrema à aula, seus objetivos e ordem pedagógica. Propõe “10 cards por dia da UC01, UC02, começo da UC03” para retomar o antigo em paralelo ao atual. **Interpretação proposta, não confirmada:** 10 novos totais desse conjunto dentro dos 40 globais, não 10 por UC. **Ação:** plano atualizado com campanha final, inventário vivo, rechecagem das fontes, espera por material essencial e reaproveitamento dos decks já conformes. MEMORY atualizado. **Estado:** planejamento para aprovação; nenhuma geração, exclusão, escrita no Drive ou configuração Anki executada. Usuário pediu versão integral no chat.


- **F-20261008-CODEX-03 — levas, raiz organizada, fontes e refinamento do plano.** Davi gostou da direção e da regra de que fontes influenciam o que entra, cobrança, profundidade e prioridade; aprovação parcial, pediu plano revisado para aprovação integral. Autoriza organizar a raiz e arquivos de entrada, concentrando obsoletos numa pasta sem perder conteúdo. Bibliografia toda no Drive; poderá copiá-la à raiz. Explorar “Outros” e “Materiais complementares” por UC. Extras docentes/de veteranos são ESSENCIAIS nas matérias anteriores. Apostila de lâminas já no Drive; Histology Guide também serve; identificação foi grande parte da UC02. Muitos CORRIGIDO antigos são de correções ruins. Novo protocolo literal: “depois de corrigir o card, dessuspende ele se estiver suspenso e coloca no comentário essa mensagem de CORRIGIDO, DD, MM, YY.” Preservar texto original e revalidar todas as correções. “o plano tem que ser pôr levas: vai ajustando e eu vou dando feedback”. Cancelou Tab duplo: manter o atual e garantir qualidade. Ordem final: **UC03, UC19, UC21, UC02, UC01**. Rejeitou integralmente a proposta de rotina 10/dia, divisão 10/30 e entrada do acervo antigo: “vou definir depois”. Deduplicação de conceitos obrigatória salvo ganho real/nova visão. Browser deve contar a história da aula/mecanismos. Pede poucos cards de conexão, rosas, para reconstruir a lógica da aula, mantendo padrão AnKing em TUDO; interpretar como recuperação focal de relações, não resumos extensos nem repetição de conceitos já cobrados.
  **Ação nesta sessão:** plano e memória revistos; README/ESTADO-ATUAL e entradas Claude/Codex alinhados; 14 versões integrais preservadas com hashes em `arquivo/2026-10-08-organizacao/`; PENDENCIAS de julho transferido ao arquivo, filas históricas substituídas por apontadores; pasta bibliografia preparada sem copiar livros. Tab proposto cancelado no guia/roteiro, sem mudar prompt/cache/código. **Estado:** organização documental aplicada; plano de execução ainda aguardando aprovação; nenhum card, suspensão, arquivo do Drive ou configuração Anki alterado.


- **F-20261008-CLAUDE-01 — plano aprovado, execução contínua e perguntas ao fim de cada deck.** Origem: chat com Claude, 08/10/2026, após colar a versão integral do plano revisado pelo Codex. Literais: “entenda o que quero”; “gera a estrutura para toda sessão saber onde paramos da sessão anterior”; “começa a rodar e só para quando eu te pedir”; “quero qualidade, ainda que levemos mais tempo”; “quero que você me faça pergunta quando tiver dúvidas (ao final de gerar um deck)”; “teremos cumprido o objetivo desse plano elaborado pelo codex se, ao final, tivermos bons decks-aula + uma forma de gerar decks sempre a partir do material que possuíamos”; “para só quando eu pedir”; “depois disso, começa a rodar e vai indo, conforme a ordem do plano”. **Entendimento:** (1) plano de 08/10 aprovado integralmente; (2) execução contínua na ordem do plano, sem parar entre levas à espera de retorno — Davi interrompe quando quiser; feedback dele, quando vier, é incorporado imediatamente e aplicado às entregas seguintes e às já feitas da mesma família; (3) dúvidas não bloqueiam: ao fim de cada deck/leva, listar perguntas objetivas no chat e em ESTADO-ATUAL, seguir com a melhor decisão fundamentada e registrar a suposição para revisão; (4) qualidade acima de velocidade; (5) critério de sucesso: bons decks-aula **e** pipeline reproduzível que gere deck a partir do material disponível. **Substitui** a regra “não avançar à próxima leva sem retorno de Davi” do plano/CLAUDE.md; continua valendo não tratar silêncio como aprovação de conteúdo específico. **Ação:** ESTADO-ATUAL reestruturado como ponteiro de retomada (leva, aula, etapa, corrida, próximo comando), fila completa e perguntas pendentes; CLAUDE.md/MEMORY ajustados. **Estado:** execução iniciada nesta sessão.

- **F-20261008-CLAUDE-02 — Davi usa o Anki durante a execução; isso não pode travar o ritmo.** Literal: “anota no plano que vou estar fazendo e usando anki mts vezes enquanto vc trabalha, mas que isso não pode atrapalhar seu ritmo toda hora / anota pras próximas sessões saberem tb”. **Entendimento:** revisão ativa deixa de ser bloqueio. Preparar tudo fora do Anki; aplicar em lotes curtos mesmo com Davi revisando; nunca alterar a nota em exibição (`guiCurrentCard`) nem seus irmãos — adiar só essas para o lote seguinte; não abrir Browser/editor nem mudar a tela dele; não pedir sync no meio da revisão (escrita com `sync=False`, sincronizar quando `guiCurrentCard` vier vazio ou ao fim da sessão); readback depois de cada lote. **Substitui** “não aplicar durante revisão ativa”. **Estado:** registrado em CLAUDE.md, AGENTS.md, MEMORY, plano e ESTADO-ATUAL.

- **F-20261008-CLAUDE-03 — comentários no Anki durante a leva 1 (08/10, ~17:00–17:35).** Literais (campo NEBLI_Comentario): an01-59 “imagem não explica”; an01-92 (positivo) “bom exemplo de card que conjuga duas informações: não precisa de um card pro ileum ser distal three-fifths, porque se sei o card do jejunum já sei o outro”; an02-72 “imagem com mt info”; bt03-64 “card estranho / não ensina algo”; bt03-98 “escrita estranha / sem storytelling” (somado a “imagem zuada”); bt03-100 “imagem”; bt04-46 “card com informação não storytelling: não aprendo nada, só decoro algo meio inutil”; an07-51/fi05-53 “card com cloze num lugar mt fácil / o cloze cairia melhor em [thoracic duct]”; an07-89 “aqui poderia ter uma dica, tipo: vaso”; fi08-41 “card sem negrito”; fi06-31 “card com escrita estranha: acid releases secretin”. **Entendimento:** (1) storytelling = o card ensina uma relação/processo/função enquanto cobra um nome; fato isolado decorado sem ganho deve ser reescrito ou sair; (2) deduplicação por implicação: se um card permite deduzir o outro (jejuno 2/5 proximais ⇒ íleo 3/5 distais), o segundo é redundante; (3) cloze no termo mais importante/difícil, não no fácil; (4) dica curta de categoria no cloze de anatomia quando a resposta é ambígua (ex.: “vessel”); (5) negrito AnKing obrigatório; (6) imagem com pouca informação e direcionada. **Erro do executor registrado:** no bt03-98 o marcador `CORRIGIDO, 08, 10, 26.` foi anexado depois de crítica nova que o lote não tratou; corrigido na sequência (reescrita do card) — prevenção: `nebli.corrige` passa a recusar marcar CORRIGIDO quando o comentário vivo mudou desde o snapshot do lote. **Estado:** em aplicação na leva 1.

- **F-20261008-CLAUDE-04 — feedback de Davi às correções da leva 1 (08/10, ~17:50).** Literais: an02-68 (válvula anal, oclusão refeita sobre Netter limpo com caixa vermelha e linha) “card ficou estranho a IO”; an07-91 (artérias sigmóideas, oclusão refeita) “seta não aponta certo”; bt03-93 (canalículo intracelular, frase nova) “card não induz a resposta, nem explica bem”; an01-68 “poderia ter dica aqui: parte do duodeno / part of the duodenum”. **Entendimento:** (1) caixa vermelha no meio da imagem ligada por linha fina não parece IO AnKing; preferir seta amarela na própria figura apontando a estrutura, com a caixa de pergunta no início da seta, ou rótulo real do atlas ocultado; (2) ponto da seta precisa vir de fonte (fim da linha-guia do atlas), não estimativa visual; (3) frente precisa conduzir à resposta (contexto que torna o termo recuperável) e Extra explicar; (4) dicas curtas de categoria em IO de partes. **Estado:** sendo corrigido na sequência; marcador CORRIGIDO desses três foi seguido de crítica nova, então voltam à revisão.

- **F-20261008-CLAUDE-05 — retorno de Davi durante a leva 1 e nova ordem da fila.** Literais: “estou gostando, só algumas coisas para os próximos”; “pode continuar fazendo até eu falar para parar. faz todos os ajustes e começar a fazer os decks da P3 da UC03 que tiverem com slide no drive”; “quero que siga realmente a ordem da aula no browse, o que não tem ocorrido”; “sinto que ainda há mt card autoral, tenta pegar mais dos decks de referência”; “tem mt card autoral que fica com lacuna feia e sem dica nunca, o que daria para pôr em alguns”; “termina os ajustes e vai regerar os decks da p3 da uc03, depois p2 da uc03, depois p2 da uc08 e depois a ordem planejada”. **Entendimento:** (1) fila nova: concluir os ajustes da leva 1 → **regerar decks-aula da UC03 P3** (aulas com slide no Drive) → **UC03 P2** → **UC08 P2** → ordem do plano (UC19 → UC21 → UC02 → UC01; correções UC08 P1 e reconstruções restantes encaixadas onde couberem); (2) a ordem no Browser não está reproduzindo a sequência da aula: investigar a causa (coluna, tag, ordenação por deck, `due`, slides) e corrigir de verdade, verificando como Davi vê; (3) reduzir autorais: busca mais ampla nos acervos de referência antes de autorar; (4) cloze autoral precisa de dica (`::hint`) quando a lacuna sozinha é ambígua/feia — critério AnKing de dica curta de categoria. **Estado:** registrado; aplicado a partir desta sessão.

  **Complemento (mesmo dia):** “dica nos clozes só em alguns, poucos”. Dica é exceção: só quando a lacuna sem ela é realmente ambígua; a maioria dos clozes fica sem dica.


- **F-20261008-CODEX-04 — auditoria factual e Browse.** Davi: “vê como tem ido o plano que fizemos para arrumar os decks no anki / me diz se os decks saíram completos e com cards de qualidade / aponta só defeito real, sem alucinar / considera o que poderíamos melhorar / também olha para ver se o browse tá em ordem e coloca para ao invés de suspender ser no ctrl + j ser só no j / também quero que o card suspenso realmente apareça como suspenso, mesmo com bandeira, poderia ser uma coluna a mais no browse”. Depois: “continua”. **Aplicado:** J no Browse com foco na tabela; coluna Suspenso independente da bandeira, contagem por irmãos no modo Notas; ordem da aula como padrão com cabeçalho coerente. Testado na interface real e com sete testes. **Auditoria:** 137 notas corrigidas/20 dessuspensos comprovados pelos recibos; ainda há Tabs ausentes, versos genéricos, duplicação e lacunas de cobertura. Evidências e limites em `arquivos-trabalho/auditoria-browse-2026-10-08/REVISAO.md`. Nenhum card alterado pela auditoria.


- **F-20261008-CODEX-05 — add-on único ao final e provas UC08.** Davi: “no final, quero que você junte todos os add-ons que tenho e que não são feitos por outra pessoa (tipo o heat map) e coloque eles num mega add-on só, chamado add-on NEBLI,porque vou querer compartilhar com meus amigoss”; “o claude só mexeu na uc08, me evidencia aqui no chat os problemas que podemos ainda ter no pipeline + ajustes. coloquei duas provas também da UC08 no drive e queria saber se os decks que geramos, mesmo sem ter prova antiga disponível, batem bem com o que foi cobrado na prova”. **Entendimento:** consolidação dos próprios como etapa final; terceiros separados. Auditar UC08/provas e pipeline sem atribuir os defeitos UC03 à leva de correções UC08. Provas localizadas: P1 UC8 TA.pdf e P1 UC8 TB.pdf em Medicina/Não compartilhar/Provas/UC08.

- **F-20261008-CODEX-06 — ordem só numérica e documento do add-on.** Davi: “no ordem da aula, deixa só os números, tira esse bt03, an07... isso não tem sentido a longo prazo, porque o nome de cada aula está já no card e porque cada card pode ter amis de uma aula”; “também coloca o nosso add-on NEBLI num .md e inclui isso que mudamos do browse”; “também coloca no memory para os cards serem sempre salvos com essa nomenclatura de ordem da aula”. **Aplicado:** coluna com números, posição contextual para compartilhados, regra em MEMORY e escopo em ADD-ON-NEBLI.md. Tags internas de associação preservadas para manter posições distintas por aula; não aparecem no rótulo. Pacote único fica ao final, conforme pedido anterior.

- **F-20261009-CLAUDE-01 — ordem confirmada e pedido de pesquisa de acervos.** Literais: “sim, ordem aparece certa”; “estou gostando de para onde estamos indo”; “faz uma pesquisa na internet + reddit e me diz outros decks que posso baixar para pôr em referência (deve ter decks em outras línguas [...] anking equivalente na frança ou na china, mas no mesmo estilão: atômico, bem-feito, amplo, organizado... daí baixo e você pega os cards e traduz os que quiser usar [...] podem ser decks de coisas que vc sente falta ou sente falta de cards bons. também me fala se vc usa os decks além do anking e se consegue procurar bem nele”; “pode continuar depois para P3 da UC03”. **Entendimento:** ordem padrão no Browser validada por Davi (mudança de 08/10 no `nebli/anki_addon.py`); pesquisa delimitada de decks de referência (inclusive outras línguas), com recomendação e diagnóstico honesto do uso atual dos acervos; depois seguir para UC03 P3. **Estado:** pesquisa em execução.

- **F-20261009-CODEX-01 — prosseguir auditoria em paralelo ao Claude:** Davi: “continua fazendo a análise / o claude está trabalhando continuando o plano”. Interpretação: preservar o executor e fila; finalizar o confronto das provas UC08 recém-adicionadas com decks vivos, apontar problemas de pipeline com evidência e registrar recomendações. Ação desta sessão: PDFs TA/TB examinados; auditoria em `arquivos-trabalho/auditoria-uc08-provas-2026-10-08/REVISAO.md`. Anatomia/histologia amplamente representadas; lacunas focais de FI09 destacadas. Nenhum card alterado.

- **F-20261009-CLAUDE-02 — completude e fidelidade ao material de base (regra permanente).** Literais: “sinto que a aula de fungo fugiu do que era para ser / recompara com todo o material de base, especialmente os slides e provas antigas/apostila de veterano de microbio (que já tem as aulas separadas) e ajusta para o deck cobrir realmente o que é dado na aula, não outra coisa qualquer / tá faltando coisa que teve e tem coisa que não foi dada, o que é ruim”; “mesma coisa para as aulas de microbio: tá faltando coisa que foi dada / shomu + trabulsi + slide + prova antiga + apostila de veterano podem ser a base firme aqui para determinar / lembra de sempre aprofundar com os detalhes, mas isso não significa fugir do conteúdo dado”; “aula de pato também acho que algumas coisas fugiram do que deveria”; “o grande problema tem sido não relacionar corretamente o card com o material de base: é essencial planejar o deck com o material de base (gate-hard) e revisar, no fim, o deck, novamente, com o material de base (outro gate-hard) […] Se tiver detalhe muito pequeno, (não MUITO MUITO MUITO MUITO pequeno) ele vira card com bandeira rosa”; “completude + fidelidade ao material de base é essencial, porque o deck é aquilo que vou levar a longo prazo, e tenho que levar uma história: a história de cada aula”; “o que mais tá faltando é essa completude, realmente / deixa isso como feedback pros próximos sempre também”. Junto, colou auditoria (Codex) das lacunas UC08: FI09 deglutição (fase faríngea: constritores, relaxamento e fechamento do EES, slide 6), ondas lentas (limiar contrátil × elétrico, Ca²⁺, espículas e força, slide 3; conferir o Extra da nota 1790999833029), defecação (musculatura abdominal e respiratória, slide 13), esvaziamento gástrico (integração retropulsão–piloro–feedback duodenal); padrão: ter cards sobre o tema não cobre as relações ensinadas; menção no verso não é cobertura; conferir o que o aluno precisa explicar/distinguir/ordenar/identificar; reaproveitar cards antes de criar; sem listas longas. **Entendimento/regra:** (1) material de base de cada aula = slides + transcrição/material docente + apostila de veteranos e monitoria (já separadas por aula) + provas antigas + livro da UC + canal indicado (Micro: Shomu, Trabulsi); (2) **gate de planejamento**: cada item do material de base vira alvo antes de selecionar; (3) **gate de revisão final contra o material de base**: todo item ensinado tem pergunta que exige recuperá-lo (sequência: cada transição; comparação: a diferença decisiva; imagem: reconhecer sem legenda) e **todo card aponta para um item do material de base** — card sem item é fuga e sai (ou vira Extra/Tab); (4) aprofundar com detalhe é bom, mas dentro do conteúdo dado; detalhe pequeno e útil = rosa, não exclusão; (5) o deck conta a história da aula, em ordem. **Ação:** refazer Fungos; revisar Micro (Morfologia bacteriana), Pato (Edema, Ambiental, PR02) e GR02; corrigir lacunas FI09; revisão de completude de todos os decks; só então retomar a geração UC03 (as que já estavam em curso + P3 já dada). Gate implementado em `nebli.gates` (cards órfãos de material de base).
- **F-20261009-CLAUDE-03 — fechamento da leva e passagem de bastão (09/10, noite).** Literal: “continua / dá sync com o anki web / compacta o contexto, mas mantém o que importa e o que quero (mantém meus prompts claros na memória) / vai trabalhando / no final, me entrega os decks da uc03 já refeitos / plano pros erros não acontecerem de novos / decks-anking like que vc pesquisou e podem ser úteis (só se realmente forem, se não só aumentamos a qtd de autorais para refletir melhor a aula) / depois me deixa um prompt pra continuar a geração do resto dos decks em outra conversa”. **Entendimento:** sincronizar; seguir a leva de completude; ao fim entregar os decks UC03 refeitos (Fungos, Morfologia, Edema, …) com .apkg; escrever um plano de prevenção dos erros; recomendar acervos AnKing-like só se de fato cobrirem a aula (senão aceitar mais autorais para refletir a aula — isto responde em parte a pergunta do teto de autorais: completude prevalece); deixar prompt de continuação para outra conversa.
- **F-20261009-CLAUDE-04 — UC08 boa; seguir UC03 (09/10, noite).** Literais: “uc08 está boa / vai da UC03 pra frente”; “continua criando os decks que faltam / vamos seguir: quero criar logo os decks da UC03, ir ajustando o pipeline e os decks anteriores”. **Entendimento:** cancelada a varredura de completude das 8 aulas UC08 restantes (AN01, AN02, AN07, BT03, BT04, FI05, FI06, FI08), que estavam com gates antigos falhando por migração de evidência, não por conteúdo; elas ficam como estão. Prioridade: gerar os decks UC03 que faltam (fila P3 a partir de Ativação de linfócitos T, depois P2 restante), ajustando pipeline e decks anteriores conforme surgir. **Estado:** aplicado; registrado em ESTADO-ATUAL.
- **F-20261010-CLAUDE-01 — consolidar pipeline e aliviar o plano (10/10).** Literal: “depois que terminar de rodar esse deck, consolida o pipeline para sempre ser feito com as correções que já fizemos / depois ajusta o plano para sair já mais fácil das provas, sem tanto estresse e sem tanto gasto de token / dpeois segue fazendo os outros”. **Entendimento:** (1) terminar Ativação de linfócitos T; (2) consolidar no pipeline (roteiro, gates, molde de corrida) as correções acumuladas, para que cada deck já nasça certo sem redescoberta; (3) ajustar o plano para entregar mais rápido e mais barato em tokens, preparando as provas com menos atrito; (4) continuar a fila UC03. **Estado:** em execução.
- **F-20261010-CLAUDE-02 — Astra em paralelo; mais qualidade e um pouco mais rápido (10/10).** Literal: “continua / vou tocar pro astra rodar junto contigo / tentar fazer o deck com mais qualidade e um pouco mais rápido dessa vez”. **Entendimento:** outro executor (Astra) trabalhará em paralelo; dividir a fila sem sobreposição (aula reivindicada no ESTADO-ATUAL antes de começar; escrita no Anki só pelo lock `ANKI-ESCRITA.lock` via `nebli.decks.escrita`); seguir o Roteiro enxuto, priorizando qualidade e menos retrabalho. **Estado:** Claude com Micoses superficiais e cutâneas; próxima aula livre na fila P3 fica para quem estiver disponível.

- **F-20261010-CODEX-01 — uma aula em paralelo ao Claude.** Literal: “estou rodando isso / faz uma aula em paralelo com o claude, seguindo bem o que quero, sendo amplo e direto na cobertura, cobrindo tudo que há na aula e só”. **Execução:** Codex assume PT Inflamação granulomatosa (UC03 P3), sem sobrepor MB44 ou a consolidação do pipeline do Claude. Cobertura integral e restrita à aula, conforme MEMORY; uso do lock comum na escrita.

- **F-20261010-CODEX-02 — aprofundamento de Inflamação granulomatosa.** Literal: “robbins é insuficiente nessa, aprofunda bem e seja completo, sem fugir do tópico”. **Entendimento:** Robbins é apoio, não limite de profundidade; explorar integralmente fontes docentes, complementares e referências pertinentes aos mecanismos/morfologia da aula. Profundidade sem expandir para outros tópicos. **Estado:** incorporado antes da seleção.

- **F-20261010-CLAUDE-03 — respostas às perguntas e virada para a UC03 P2 (10/10).** Literais: “sim, pode deixar azul um hy que repete”; “tranquilo isso da autoria, só lembra de sempre manter muita qualida de nos autorais, para serem ankign like”; “não precisa dessas fotos clínicas”; “continua gerando os da P2 da UC03 com qualidade máxima”; “a partir de agora vou começar a suspender vários cards, porque não tem como manter tudo dessuspenso, seria tempo demais para fazer tudo / por isso, é essencial que as bandeiras verdes, azuis e rosas sejam devidamente classificadas”. **Entendimento:** (1) HY que repete o alvo de outro card do deck pode ficar azul (o verde fica no representante); (2) autoria alta aceita quando o AnKing não cobre, desde que cada autoral tenha qualidade AnKing; (3) sem cards de foto clínica; (4) fila passa para a UC03 P2 (regeração com qualidade máxima); (5) Davi vai suspender por cor: a classificação verde/azul/rosa decide o que ele estuda, então rever cor card a card é gate de entrega, inclusive nos decks já entregues hoje.

- **F-20261010-CLAUDE-04 — repetição entre decks, foco em compreensão, canais novos (10/10).** Literais: “repetição de card entre deck: card deve ficar em um só, não quero ter que fazer 2x o mesmo card / mantém no primeiro feito e sinaliza”; “o foco hoje não pode ser clínica: tem que ser compreensão. clínica pode vir como consequência de alguma poucas coisas / mais clínica no deck só se a aula realmente pedir”; “(por exemplo, nas aulas de micoses a parte fisiopatológica importa mais que a parte clínica, conforme segue o resumo + slide + provas antigas)”; canais: “Corporis / Dr Matt e Mike / Anatomy Hero (eg. this playlist: https://docs.google.com/document/d/1rjKakxLy3gzviqzA4ip_ks5zqlBe7g4a/edit)”; “site bom para quizes de histo: https://digitalhistology.org/”. **Entendimento:** (1) nota igual em duas aulas fica só no deck da aula feita primeiro; a segunda aula a associa (tag de aula e de cor) e sinaliza, sem cópia nem segundo card; (2) cor e seleção privilegiam mecanismo/fisiopatologia; clínica só onde slide/monitoria/provas cobram, senão azul/rosa ou fora; (3) canais e site entram nas fontes.

- **F-20261010-CLAUDE-06 — sem transcrição de aula nem YouTube (10/10).** Literais: “para de tentar transcrever a aula / não precisa seguir aula, nem yt / o que temos de resto já é suficiente / gera o resto do deck e já vai seguindo pros próximos”. **Entendimento:** não transcrever videoaulas nem buscar/transcrever vídeos do YouTube; material de base = slides, material escrito da turma, monitoria/apostilas, provas e livro. Registrar canais como dispensados por Davi.

- **F-20261010-CLAUDE-05 — P2 dessuspensa e ritmo contínuo (10/10).** Literais: “pode entrar dessuspenso / continua / chat vai continua també / para só quando eu pedir / no final, dá sugestão do que mais poderia melhorar para ficar top os decks (tanto em qualidade quanto forma de fazê-los). / também dá sugestão de como contornar isso do yt / vai fazendo decks até eu pedir para parar”. **Entendimento:** decks novos da UC03 P2 entram dessuspensos; seguir a fila sem parar até Davi pedir; ao parar, entregar sugestões de melhoria (qualidade e processo) e de contorno do bloqueio do YouTube.

- **F-20261010-CODEX-03 — continuar com qualidade (10/10).** Literal: “continua com qualidade”. **Alcance:** campanha vigente e PT Inflamação granulomatosa assumida pelo Codex. Ação: continuar a seleção aula a aula, sem declarar pronto o que ainda é shortlist; conferir cada alvo contra o material e os cards vivos, preservar a ordem e justificar verde/azul/rosa. Ajustes pontuais: autoria acima de 15% exige evidência de busca externa e espelhos AnKing por card, sem corte numérico que sacrifique completude; o molde `build.py` deriva o prefixo da UC real em vez de gravar UC08 para toda aula; lint e instrução de autoria seguem a mesma regra; `corrida fontes` preserva o pedido explícito `e1+cards` e o plano deixa de declarar E1 ausente por frase fixa. Evidência: `nebli/gates.py`, teste focado em `nebli/tests/test_gates.py`, `nebli/molde/build.py`, `nebli/corrida.py`, roteiro e MEMORY; corrida PT em `arquivos-trabalho/deck-aula-uc03-pt-granulomatosa-2026-10-10/`. **Estado:** pipeline ajustado; deck PT em produção, sem instalação.

- **F-20261011-CLAUDE-01 — protocolo de correção de comentários aprovado (11/10).** Literais: "aprovado, mede o padrão do AnKing para o negrito e aplica"; "sobre clínica, deixa sem padrão fixo [...] um ou dois cards por doença é suficiente / os cards mais importantes"; "roda tudo isso e me devolve o deck já pronto"; "também termina o que está parado no meio do caminho (o codex tá realizando algumas coisas também)"; "me dá uma noção de quantos cards faltam para terminarmos a p2 e se o sonnet dá conta ou devo ir para o opus". Estado: em execução; ver `arquivos-trabalho/correcao-comentarios-2026-10-11/`.

- **F-20261011-CLAUDE-02 — todos os decks; Sonnet gera, Opus revisa; ideias de add-on, Drive e estudos (11/10).** Literais: "segue fazendo todos os decks / a partir de agora, vamos gerar com o sonnet e revisar com o opus depois"; "queria um add-on para só clicar e fazer todos os cards daquele deck, sem ter que mexer em nenhuma config [...] fazer todos os dessuspensos de uma vez, possivelmente para revisar para uma prova"; "quando gerarmos todos os decks vou suspender e dessuspender só o deck que deve ser"; "tem que parar de upar o .apkg pro drive / quero que sempre um só .apkg por uc (não em matéria nem em aula) fique no drive"; "estudo comparando autorais com anking com os cards que tive mais facilidade de acertar"; "pesquisa ampla de ciência cognitiva para melhorar os tabs, que sinto que não explicam a dúvida que tenho"; "nome tem que ser aula (qtd total|qtd ativa|qtd de novos)". Estruturado em `PLANO-MELHORIAS-2026-10-11.md`; Drive e gate já alterados.

- **F-20261011-CLAUDE-03 — respostas ao plano de melhorias (11/10).** Literais: "sim, pode apagar os .apkg"; "é os dois [o Tab deve explicar causa e definição], também indo pro lado errado"; "reagenda tb [o cram reagenda pelo FSRS]"; "roda o plano, especialmente focado em fazer com sonnet e revisar com opus + ajustar add-on". **Ações:** 29 `.apkg` por aula/matéria apagados do Drive (lista em `arquivos-trabalho/correcao-comentarios-2026-10-11/apkg-removidos-drive.txt`; ficam `NEBLI - UC03.apkg` e `Deck completo da UC08 pro anki.apkg`); cram do add-on reagenda; Tab: causa + definição, e a pesquisa vai investigar o que "lado errado" significa nos Tabs reais; Opus revisa cada deck gerado.

- **F-20261011-CLAUDE-04 — fungos, nomes em negrito, revisão geral, rosa e apagar no Browser (11/10).** Literais: "para revisão com opus: decks de fungos não cobriram o que era da aula, cobriram coisas de fora e deixaram o que era para ter de lado. faltou a parte introdutória, dos conceitos iniciais"; "queria que o nome de cada aula ficassem com negrito no nome, para destacar dos números que indicam infos do deck / tudo isso tem que entrar no add-on nebli mestre"; "no final teremos que fazer um revisão geral para ver se os decks estão batendo, tem mt coisa que sinto que não ficou legal"; "o deck de genética bacteriana, por exemplo, incorporou um monte de coisa away, uns cards de detalhe específico que deveriam ser rosa e não são"; "o botão de apagar, no browse, deveria excluir o card e atualizar o número dos outros da aula para manter a ordem". **Ações:** revisão Opus dos decks de fungos com foco no que a aula deu (inclusive conceitos iniciais); nome da aula em negrito na tela de baralhos; renumeração da ordem ao apagar no Browser; detalhes específicos → rosa (Genética e regra geral); revisão geral de todos os decks no fim da P2.

- **F-20261011-CLAUDE-05 — UC19 depois da aula em curso (11/10).** Literal: "depois roda o deck da uc19". **Alcance:** fila de geração. Ação: fechar MB35 Patogenicidade (Tab, revisão, gates, Opus) e então gerar a UC19 (FA01 refeita conforme F-20261006-CODEX-04); 38 Inflamação aguda, 39 Homem-ambiente e GR3 voltam depois. Reafirma o pedido anterior "depois de rodar tudo isso, faz o deck da uc19".

- **F-20261011-CLAUDE-06 — Patogenicidade = 4 lâminas; suspensão por prova; FSRS automático; Delete no Browse; fila UC03 → UC21 → UC02 (11/10, noite).** Literais: "a aula de patogenicidade envolve os quatro slides que há no drive"; "por enquanto vou deixar só a P1 da uc08 disponível, p2 da uc08, p3 da uc03 e as novas aulas que forem sendo geradas / o resto entra suspenso, porque daqui um tempo analiso para ver se tá bão ou não / o deck já nem sempre reflete exatamente o que foi a aula"; "ao fazer os cards com o estudar tudo do deck, quero que já recalcule o FSRS sem eu pedir / se eu deveria fazer o card só amanhã, mas fiz ele hoje, isso tem que ser considerado / às vezes não vou seguir o FSRS, pela faculdade"; "outro canal bom: https://www.youtube.com/watch?v=fmq8zHEhUOg"; "quero que o botão de excluir do teclado exclua o card no browse, assim a aula pode ter mais coisa e eu que decido o que sai e o que entra"; "depois que terminar essa aula, vai fazendo os decks das aulas anteriores da uc03, depois da uc21 seguindo que combinamos (perguntas e caso entram como verde, o resto azul e rosa. cobertura ampla, mas sem entrar em todos os detalhes possíveis. foco em me ajudar a entender o caso como um todo e alguns casos imediatamente similares). depois roda uc02, que tem que ter mt ênfase em fazer como as provas e mostrar bastante coisa de lâmina + toda a teoria. foco em ser completo". **Ações:** (1) mb35 amplia para as 4 lâminas da pasta 35 (Taddei geral + staphylo/strepto + bacilos Gram+ + bacilos Gram−), respondendo à pergunta aberta; (2) estado vivo conferido: UC03 P2 já toda suspensa, UC03 P3 e UC08 P1/P2 ativos; decks novos de aulas antigas (UC03 P1/P2, UC02, UC01) entram suspensos, aulas novas (UC19) ativas; sem suspensão em massa de deck existente; (3) add-on: passada automática de memória FSRS nos cards respondidos no "estudar tudo" (o filtrado já reagenda com o intervalo real, revisão adiantada conta como adiantada); (4) Delete/Backspace na tabela do Browse apagam a nota (desfazer nativo) e a ordem renumera; (5) canal anotado em ACERVOS; (6) fila depois da UC19 FA01/mb35: aulas anteriores da UC03 → UC21 (caso + perguntas = verde; resto azul/rosa; amplo sem esgotar detalhes; entender o caso e casos imediatamente similares) → UC02 (estilo das provas, muita lâmina + toda a teoria). Estado: em execução.

- **F-20261012-CLAUDE-01 — aula introdutória é guarda-chuva; cobrir o núcleo da aula; exemplo ilustrativo não vira card; olhar aulas passadas e futuras (12/10).** Literais: "é necessário avaliar as aulas passadas e futuras para ver o que terá"; "na aula de diagnóstica radiológico não ficou compreendido do que era o objetivo da aula, então ela ficou com mt card away"; "no fundo, tem que ver se realmente aquela é a aula do card e não há uma específica para aquilo no cronograma (os decks conversarem entre si é melhor do que tentar pôr tudo de uma matéria numa aula introdutória a vários temas)"; "caso sejam feitos erros nisso, é só mudar um card anterior de lugar"; "se vir que uma aula introdutória tem cards excessivamente aprofundados quando for fazer outra aula (algo que vc pode ficar atento) vc remaneja os cards"; "no fundo, é para que você entenda o que quero e me ajude a chegar lá, não só para sairmos fazendo decks feito loucos"; "nem tudo que é exemplo da aula precisa virar card, às vezes é só uma ilustração e pode passar batido ou virar um pequeno comentário dum card"; "observa isso, faz os ajustes nas aulas e reaplica no anki / essas aulas, algumas, saíram do que deveriam / aula introdutória é guarda chuva pra conceito geral e integração / ficou com mt io de exemplo que era só ilustrativo também / perdeu um pouco a mão"; "deck da uc19 teve o mesmo problema: focou em detalhes específicos que não era da aula e deixou de lado compreensão de conceitos pedagógicos importantes que estavam na aula / o foco do deck é cobrir a aula / esses detalhes, se quiser colocar, me pergunta / provavelmente há uma aula mais pra frente que abordariam eles / não é ruim que tenha algumas coisas a mais, desde que o núcleo seja extremamente bem coberto / um exemplo seria cobrir bem tudo de agonistas, gráficos, antagonistas, eficiência...". Reafirma F-20261011-CLAUDE-04 (genética bacteriana com detalhe que deveria ser rosa; revisão geral no fim; apagar no Browse renumera). **Ações:** regra no MEMORY; antes de cada aula ler o cronograma da UC e mapear aulas passadas/futuras; refazer UC19 FA01 e Diagnóstico radiológico (núcleo conceitual, exemplos ilustrativos fora ou no Extra, IO de exemplo fora); revisão de escopo das aulas introdutórias já feitas. Estado: em execução.

- **F-20261012-CLAUDE-02 — "continua e deixa gravados problemas que tivemos"; "sobre as notas, pode apagar / se for precisar volta" (12/10, noite).** Resposta à pergunta sobre as notas retiradas (suspensas com `NEBLI::retirado::*` dentro dos decks das aulas). **Ações:** problemas da sessão gravados no MEMORY (§ Erros já cometidos, 11 linhas novas); notas retiradas apagadas do Anki após backup integral (campos, tags, cards, revlog) em `arquivos-trabalho/retirados-apagados-2026-10-12/`; seguir gerando as aulas.


- **F-20261013-CODEX-01 — generalizar a revisão para próximas gerações.** Davi: “deixa isso gravado para as próximas ser assim tb”. Confirma os critérios da rodada de 60 notas, não uma quota nem aprovação integral dos decks. Gravado no MEMORY e referenciado no CLAUDE, executor, prompt Sonnet e agente autoral. Nenhuma nova alteração no Anki por este registro.

- **F-20261013-CLAUDE-01 — sem agente; economizar tokens; fluxo curto e vídeos dispensados nos gates (13/10).** Literais: “continua, mas não vai gerando com agente / vai metendo bala até terminar cada deck, pra economizar token / vê o que vale mais para podermos economizar token pras próximas”; “chat tá fazendo essa” (a 07 estava com o Codex); “faz o 2 e o 4 / concordo com o 3, mexe nos arquivos pra ajustar isso / pode deixar pronto para as próximas rodadas, para economizarmos tokens”. **Ação:** decks feitos direto pelo executor, sem subagente; `nebli/artefatos.py` (pre/suspender/tab/despejo/pos/entrega) gera os arquivos de controle e mostra só falhas; `nebli.package_uc` imprime resumo; gates e `corrida fontes` aceitam vídeos dispensados sem busca de vídeos. Registrado em EXECUCAO-DECK-AULA (Fluxo curto) e MEMORY.

- **F-20261013-CLAUDE-02 — organizar as regras para um pedido curto já sair certo (13/10).** Literais: “ajusta os arquivos para organizar, tirar coisas antigas e deixar mais como quero os próximos decks que serão gerados, para os feedbacks serem realmente acatados, sem ficar caindo em outros erros / quero só pedir e já sair mais de acordo das próximas”. **Ação:** versões anteriores arquivadas com SHA-256 em `arquivo/2026-10-13-reorganizacao/`; MEMORY reescrito como regra única sem camadas contraditórias (removidos “Sonnet gera/Opus revisa”, “Codex coordena”, Tab antigo, vídeos obrigatórios, “na dúvida rosa” anterior ao escopo de 12/10); roteiro EXECUCAO-DECK-AULA reescrito em passos 0–6 com o fluxo `nebli.artefatos`; ESTADO-ATUAL só com estado vivo, divisão entre executores, fila e perguntas abertas; CLAUDE/AGENTS/READMEs/`/deck-aula`/prompt-padrão apontam para isso; planos de 08/10 e 11/10 e PREVENCAO-ERROS saíram da raiz; `nebli.artefatos pre` passa a exigir `spec.ESCOPO` e reprova conceito central sem card. Regra de manutenção: feedback novo reescreve a regra no lugar, sem nova camada.

- **F-20261013-CLAUDE-03 — exemplo é ilustração; P2 com cards demais; z = Ctrl+Y; análise do deck-prova/UC; ciclo básico; princípio antes do detalhe; Tab mais didático (13/10).** Literais: “nem tudo que é exemplo da aula precisa virar card, às vezes é só uma ilustração e pode passar batido ou virar um pequeno comentário dum card”; “P2 ficou com mais card do que deveria: coisa repetida / detalhe que não era para entrar”; “o z tem que ser o ctrl y” (confirmado: z refaz o que o v desfez); “tem que ter uma análise pós deck para ver se toda a P1, por exemplo, segue uma ordem + cobre tudo + não está redundante / […] deck-prova e deck-UC tb / […] cobertura / ordem lógica / se princípios muito importantes tem card / se os detalhes se complementam / se os tabs estão de qualidade / às vezes a ordem das aulas do curso é bagunçada […] a IA pode tentar fazer as aulas seguirem uma progressão”; sobre a progressão: “só há a colocação de alguns cards em cada deck para corrigir isso, cobrindo as informações importantes progressivamente e didaticamente quando formos revisar o deck-prova todo”; “radio da p1 e pato da p1 tá com mt detalhe que não é necessário: é mais sobre entender bem o básico, não é aula de clínica é aula de ciclo básico […] não compreender semiologia e fisiopatologia elevadíssima”; “o deck cobre a aula, na ordem da aula […] + alguns aspectos do step 1 associados, em especial os HY […] 50min por dia + crammado préprova […] memória de curto prazo […] e memória de longo prazo […] 40 novos + revisões”; “os tabs não ajudam tanto a entender profundamente aquilo, estão pouco didáticos” (escolhas: “Mais explicação, menos rótulo” e “Começar do princípio”); “é essencial que os princípios fiquem claros, para aí sim aprofundar o detalhe / não adiantar perguntar em que situação uso gentamicina se não sei o que é um antibiótico […] os dois tem que ser cobertos numa ordem lógica”; decks feitos: “Analisar P1 agora e corrigir”. **Ação:** MEMORY §2/§3/§9/§12/§12b/§13 reescritos; Tab em texto corrido do princípio ao card (`config/explicacao-tab.md`, validador e testes); `z` = refazer no `nebli_atalhos` (instalado; reiniciar o Anki); `nebli.analise_prova` (deck-prova/UC); `ESCOPO` com princípio antes do detalhe checado pelo `pre`; roteiro §7.

- **F-20261013-CODEX-02 — mecanismo geral antes das especificidades; clínica como ilustração.** Literal: “o deck de inflamação granulomatosa ficou com mt coisa específica e faltou explicar mais sobre o mecanismo geral, para eu poder entender pros vários casos
é melhor quando há sobre o mecanismo geral e os detalhes ajudam a entender mais
clínica para dar uma exemplificada só”. **Aplicação:** revisar Inflamação granulomatosa; priorizar recuperação do mecanismo transferível entre etiologias, detalhes que expliquem esse mecanismo e clínica apenas ilustrativa. Revisão em andamento; registro não equivale a alteração no Anki.

- **F-20261013-CODEX-03 — concluir a 62 após revisão da granulomatosa.** Davi trouxe o trabalho interrompido do Claude e reiterou: “lembra de explicar bem o mecanismo geral, para eu poder aplicar para vários cards diferentes
não quero ficar preso em detalhezinho de clínica, prefiro entender o mecanismo e a clínica ilustra, como já conversamos várias vezes”; pedido ao Codex: “depois, termina de montar o deck de infl crônica
claude tava montando, mas acabou os tokens”. **Ação:** Codex assume a corrida da 62 após a revisão da 47; regra vigente no MEMORY §2.4.

- **F-20261013-CODEX-04 — revisão da granulomatosa reprovada durante a execução.** Literal: “ficou zuado o de granulomatosa
pensa se está dando para realmente passar por toda a aula com esse deck, para rever os conceitos e manter a longo prazo
ficaram coisas away, faltaram outro conceitos centrais, não excluiu os cards, só suspendeu, e não mudou os números de cada card”. **Correção exigida:** reconstruir a progressão e cobertura dos conceitos centrais contra todas as lâminas, excluir de fato as notas descartadas com backup e sem apagar compartilhadas, e conferir numeração viva após as exclusões. A redução anterior 125→67 não foi aceita nem entregue.

  **Conclusão em 13/10:** granulomatosa foi reconstruída para 42 notas próprias/45 cards e 5 compartilhadas/6 cards, com 68 notas próprias removidas de fato e backup de notas, cards e revisões; associações compartilhadas foram retiradas sem apagar a origem. Ordem viva, Tabs 51/51 e gates 56/56 conferidos. A 62 foi concluída em seguida com 27 notas próprias/30 cards e 6 compartilhadas/9 cards, Tabs 39/39 e gates 56/56. Em ambas, a progressão começa pelo mecanismo que explica os casos; exemplos clínicos ficaram nos Extras, exceto aplicação explicitamente cobrada em prova.

- **F-20261013-CODEX-05 — nova revisão da Inflamação crônica.** Literal: “crÔnica sobrou algumas coisas, faltou outras, alguns cards mal escritos / revê / ajusta para ter lógica e para me ajudar a realmente decorar o que mais importa”. **Aplicação:** reler fontes e deck vivo como uma sequência de aprendizagem; juntar causas repetitivas pelo mecanismo, preencher relações centrais ausentes, reescrever frentes vagas e retirar de fato notas redundantes com backup. A revisão só fecha após leitura da ordem viva e Tabs atualizados.

- **F-20261013-CODEX-06 — auditoria completa da Inflamação crônica contra as fontes.** Literal: “revê se tudo foi coberto, com qualidade e reveja para ver se bate com os materiais extras, como prova, slide e robbins”. **Aplicação:** confronto item a item com as duas versões de lâminas, exercícios, provas antigas, monitoria, apostila e Robbins; correção de lacunas reais em sistema fagocítico mononuclear, longevidade do macrófago, mastócitos, eotaxina, neutrófilos no tabagismo e MALT; releitura da ordem viva e regeneração dos Tabs. Resultado documentado em `arquivos-trabalho/deck-aula-uc03-pt62-inflamacao-cronica-2026-10-13/REVISAO-DE-QUALIDADE.md`.


- **F-20261014-CODEX-01 — X para avaliar Tab; percurso completo e cards organizadores.** Literal:

> ideia: ao invés de clicar duas vezes no tab, quero marcar um tab ruim com x quando o tab estiver aberto (x duas vezes tira a marcação de ruim)
>
> para planejar:
> também quero explorar outra ideia: cards + tabs devem ser uma explicação completa e contínua da aula
> quero ver a videoaula, ler os tabs, fazer os cards e sair com boa noção de tudo. digo, o tab pode ir um pouco mais fundo que o card e tem que haver um planejamento para que o deck + tab me ajude a ter passado por tudo com mais profundidade na parte do ciclo básico do que a própria aula (+ alguns detalhes do clínico)
>
> ideias: às vezes, sei o processo e preciso saber o nome de estruturas importantes. exemplo:
> na inflamação crÔnica destaca-se
> Cicatriz
> Infiltrado mononuclear
> Destruição tissular
>
> Nesse tipo de situação, em que há uma tríade de informações relacionadas, cabe bem um card assim:
>
> A tríade característica da inflamação crônica é constituída por:
>
> C {{c2:cicatriz}}
> I {{c1:infiltrado mononuclear}}
> D  {{c2:destruição tissular}}
>
> entenda que isso é um card que vai me ajudar a organizar as ideias da aula na cabeça, além de saber o processo, o que é importante também
> ajuda a ter uma visão geral e a decorar coisa
> ENTENDA PROFUNDAMENTE O QUE QUERO DIZER, APLICA AS IDEIAS E PLANEJA O PLANO PARA REALMENTER SER ALGO VIÁVEL

**Aplicação:** atalho X reversível no leitor e cancelamento reconhecido pelo comando `ruins`; preferências reescritas no MEMORY, prompt e roteiro. Plano operacional em `PLANO-CARDS-TABS.md`, com piloto proposto na 62 e limites técnicos explícitos. Nenhuma reescrita em massa de decks ou geração de Tabs por este planejamento.

- **F-20261014-CLAUDE-01 — replanejar a continuação; 62 apagada; revisão final.** Literal: “replaneja a continuação da geração de decks do anki, para seguirmos fazendo vários / integra os vários feedbacks que dei em sessões anteriores, erros recorrentes e coisas que são prioridade (completude do deck, organização das ideias, profundidade e qualidade dos cards autorais) / […] deixa pronto para eu continuar a geração com qualidade de outra sessão / adiciona no plano uma revisão final depois de geramos todos os decks / a próxima aula que deve ser gerada é inflamação crônica, que ficou ruim e apaguei”. **Aplicação:** `flashcards/projeto/PLANO-CONTINUACAO-DECKS.md` (diagnóstico com evidência da 62 apagada: cloze de paráfrase, nomes no Extra, repetição, falta de organizadores; controles C1–C7 por aula; briefing da 62; fila com a P3 antes das aulas antigas, como suposição; revisão final do conjunto). ESTADO-ATUAL aponta para o plano. Nenhuma alteração no Anki nesta sessão.

- **F-20261014-CODEX-02 — ajustes do plano pelo chat.** Respostas literais: ao piloto na 62, “não, claude tá trabalhando em outra sessão”; profundidade, “Cards também cobram parte do aprofundamento extra”; coexistência de organização e mecanismo, “Sim, quando houver ganho claro, sem quota”; critério do extra (explicar/prever fenômenos, distinguir conceitos importantes ou fixar estrutura/nome essencial; curiosidades no Tab ou fora), “Sim, esse critério”. Não iniciar piloto concorrente; preparar prompt para a sessão Claude respeitando sua aula reivindicada. Ordem e agrupamento de clozes ainda em consulta neste registro.

**Complemento F-20261014-CODEX-02:** ordem, “Prefiro seguir estritamente a ordem dos slides”; clozes, “Sim, decidir pelo que preciso recuperar”. Sobre o critério do aprofundamento: “respondi isso, mas pode ir um pouco mais, na realidade”. O critério anterior não é limite exaustivo; amplitude adicional em calibração.

- **F-20261014-CLAUDE-02 — refinamento, não reformulação; aprofundamento extra mais amplo; casos de fronteira.** Literal (trechos):

> IMPORTANTE: REFINAMENTO, NÃO REFORMULAÇÃO. Estou gostando dos resultados atuais e quero manter muito do que construímos: estilo dos cards, seleção, mecanismos, organização, fontes e critérios de qualidade. Este pedido não é motivo para reescrever tudo, aumentar indiscriminadamente os decks ou transformar cada Tab em um capítulo. Use a forma atual como base e faça mudanças proporcionais às lacunas reais.
>
> Quero também APRENDER com o deck e os Tabs, complementarmente à videoaula: compreender, organizar as ideias, memorizar nomes importantes e aprofundar o ciclo básico.
>
> Cards + Tabs devem formar um percurso completo e contínuo, seguindo ESTRITAMENTE A ORDEM DOS SLIDES. Não antecipe nem reagrupe blocos. Retome brevemente os pré-requisitos no ponto de uso. Completude é propriedade do conjunto. Cada card pode continuar pequeno e focal. Aprofunde o ciclo básico além da exposição oral, com apoio nas fontes. Inclua alguns detalhes clínicos pertinentes, mantendo o foco no básico.
>
> O extra não precisa se limitar ao que tem aplicação imediata, explica outro fenômeno ou cai em prova. Também quero conhecer bem o assunto. Pode haver detalhes básicos relevantes que completem essa formação. Isso não significa esgotar o livro. Avalie pertinência, importância e custo de revisão. Evite curiosidades isoladas, enumerações sem propósito e invasão de temas com aula própria. Registre casos de fronteira para calibrarmos a profundidade.
>
> Cards de organização podem coexistir com cards de mecanismo quando houver ganho próprio, sem quota. Entender um processo não garante lembrar os nomes das partes nem a composição de um conjunto.

**Aplicação:** MEMORY §2 (“Para que serve” reescrito: quatro funções de card, completude do conjunto, critério do extra ampliado com filtro de pertinência/importância/custo, casos de fronteira, refinamento e não reformulação) e §3 (bullet do detalhe reescrito no lugar); PLANO-CARDS-TABS (resultado desejado e seção “Casos de fronteira” no `percurso-aula.md`); roteiro passos 2 e 5; `config/explicacao-tab.md` (Tab não vira capítulo; muda a versão do estilo, Tabs antigos seguem válidos). Check novo: `nebli.gates` exige a seção “Casos de fronteira” quando a corrida tem `percurso-aula.md`. A corrida da 62 (outra sessão Claude ativa) não foi tocada; aviso no ESTADO-ATUAL. Nenhuma alteração no Anki.

- **F-20261014-CLAUDE-03 — cloze onde decoro; organizador em tópicos.** Literal: “deixei um comentário no deck / os card organizadores tem que ser com cloze no local certo / os clozes estão ficando inadequdos / cloze é para ser onde DECORO, guarda isso na memória / tô tendo que mudar mt cloze de lugar”. Comentário na 62 (`ic-duracao`): “quando falei de card organizador, era para o cloze ser aquilo que deve ser lembrado / também é essencial que fosse em tópicos / C I D”. **Aplicação:** regra no MEMORY §6; corrigidos pelo protocolo de comentários `ic-duracao` e `ic-causas` (62) e os organizadores da 61 antes da entrega; controle C3 do PLANO-CONTINUACAO-DECKS passa a perguntar primeiro “o que Davi decora aqui?”.

- **F-20261014-CLAUDE-04 — comentários desde 13/10; anti-exemplares em vez de regras.** Literais: “olha os comentários que deixei desde a última revisão, ajusta os cards e cria um anti-exemploares de cards para ajustar tudo / vc coloca mt regra / não gera regra a partir do padrão: entenda o que há de ruim neles, de bom nos ankings e melhora como sairão os autorais daqui para frente”; “o importante é vc entender que esses cards abstratos, com um conceito solto e cloze no lugar ruim são cards ruins / card bom ensina algo e cobra lembrar de algo específico, não uma possibilidade abstrata ou uma palavra que pode ter mais sinÔnimos / lembra atômico, nuclear, não ambíguo é o melhor card / aprende o tamanho do anking, entende mais a forma dele de apresentar ideias e ajusta para os próximos autorais saírem assim / o autoral tem que me ajudar a decorar as coisas da forma como são, não uma maneira didática ruim sua”. **Aplicação:** 28 comentários novos lidos; 17 notas reescritas, 2 apagadas com backup (sick building; anel de T do granuloma), 1 suspensa (colo retroperitoneal, como Davi indicou), 1 movida para Micoses cutâneas (queratinase), 3 elogios mantidos, 3 notas que Davi já havia ajustado marcadas; imagens novas (árvore dos fungos com o filo oculto; curva dose-resposta; pelve do Gray's no lugar das setas erradas); Tabs refeitos; correções gravadas em correcoes-vivas.json de cada corrida. `flashcards/projeto/ANTI-EXEMPLARES-CARDS.md` com pares reais e o padrão observado do AnKing; MEMORY §6 aponta para ele (sem regra nova). Backup e lista em `arquivos-trabalho/comentarios-2026-10-14/`.

- **F-20261015-CLAUDE-01 — revisão por prova: tudo o que deve estar, nada do que não deve; decks conversam; deck para a vida.** Literal: “me dá o prompt pro codex no chat e começa a rodar uma revisão nos decks: eles tem que ter o que devem ter e não devem ter o que não devem / essa deve ser uma revisão para ver por prova, se os decks estão satisfatórios internamente e entre eles / regra: os decks-aula também "conversam" entre si, não adianta eles serem desconexos. eles não conversam diretamente, mas tem que haver progressão lógica / vai revisando para que tudo que deva estar esteja e que realmente o aluno possa pegar o deck para aprofundar a aula para além do que foi dado, quero que ele vá reconstruíndo tudo e se preparando para a prova e para a vida / também quero autorais de qualidade, como já conversado, com os cards de conexão no modelo que quero / os comentários devem ser lidos e seguidos para compreender isso / considera que o deck é o que o aluno vai levar paara vida”. **Aplicação:** MEMORY §12b reescrito no lugar (revisão por prova com os dois sentidos, progressão entre aulas por cards-ponte/conexão, aprofundamento para a vida, comentários como calibração); revisão iniciada pela UC03 P3 (prova de 06/11, decks em estudo), depois P2 e P1, saída em `arquivos-trabalho/revisao-prova-uc03-<Pn>-2026-10-15/`. Prompt dos Tabs do Codex ajustado para coexistir com a revisão.

- **F-20261015-CLAUDE-02 — aulas novas com peso trocado.** Literal (durante a revisão): “sobre as aulas novas, senti que está faltando coisa, voce deu importância mt para coisa boba e importância pouca para o que deveria”. **Aplicação:** a revisão por prova começa pelas aulas feitas em 14–15/10 (UC03 P1 08–22 e 40), medindo cada uma pelas provas antigas e pelo núcleo das lâminas: o que é central e cai sem card (ou só no Extra) entra; detalhe bobo verde/azul é rebaixado ou retirado.

- **F-20261015-CLAUDE-03 — organizadores de mapa mental (essencial); P1 com falta e radiologia com excesso; cobertura longitudinal.** Literais (durante a revisão): “ajusta em especial os decks da p3 de microbio para irem na ordem, teres os cards organizadores (tipo: quais as principais micoses superficiai, qual a diferença entre micose superficial e cutânea, quais as principais cutâneas... coisas que me ajudam a criar um mapa mental da matéria / isso é essencial, deixa gravado na memória / esses são cards principalmente para serem feitos emt tópico”; “cards da p1 ficaram faltando informação, exceto em radio, que ficou com excesso”; “decks não ficaram cobrindo longitudinalmente toda a aula”. **Aplicação:** MEMORY §2 (cobertura longitudinal: cada bloco da aula tem recuperação própria, do primeiro ao último slide) e §6 (organizadores de mapa mental obrigatórios, em tópicos) reescritos no lugar; revisão segue pela micro da P3 (43, 44, 48, 50: ordem dos slides + organizadores), depois P1 não radiológica (lacunas longitudinais) e radiologia da P1 (enxugar).

- **F-20261015-CODEX-01 — o principal problema é falta de planejamento integral da cobertura.** Literal: “o principal problema tem sido falta de planejamento de tudo da aula que tem que ser coberto, tá ficando com falta de cards para algumas informações”. **Aplicação:** MEMORY §§2–3 reescritos no lugar: antes de buscar ou selecionar cards, inventariar toda a aula na ordem das fontes e decidir, para cada informação ensinada, se exige recuperação em card, se é apoio de Tab/Extra ou se sai com motivo; toda informação que Davi precisa lembrar, explicar, distinguir, organizar ou reconhecer precisa de card verificável. Contagem total, gates e presença de Tabs não substituem a conferência dessa matriz de cobertura.

- **F-20261015-CLAUDE-04 — a aula inteira, em ordem, com cards de conexão e de compreensão; planejar-fazer-revisar de verdade.** Literal: “ajusta os decks para cobrirem a aula toda, em ordme, com cards de conexão (cards que conectam os conceitos, mantendo-se atômicos) e cards de compreensão (que ajudam a organizar a ideia na cabeça), ambos os quais já deixei na sua memória / os decks desceram de qualidade, volta ela para um nível maior / sinto que faltou informação e progressão: você não cumpriu realmente o planejar-fazer-revisar, porque o fazer não cobriu tudo planejado ou o planejado foi mt pouco / falta informação e progressão: um aluno não poderia aprender toda a aula com o deck”. Veio junto com o prompt e a auditoria do Codex (`PROMPT-CLAUDE-COMPLETUDE-CORRIDAS-2026-10-15.md`, `auditoria-cobertura-corridas-13-15-10-2026/AUDITORIA.md`). **Aplicação:** MEMORY §5 reescrito no lugar (conexão deixa de ser “poucos, rosas”); cada corrida da auditoria refeita com inventário por informação (lâminas + transcrição) → cards para todo o inventário, inclusive conexões e organizadores → leitura integral da ordem viva perguntando se um aluno aprenderia a aula só com o deck.

- **F-20261015-CLAUDE-05 — decks UC03/UC21 com falta de informação e excesso de tópicos/conexão; gate-hard de fontes; comparar com UC08.** Literal: “seguinte, estamos tendo problema com os atuais decks do anki / há falta de informação em alguns decks, com poucos cards / há mts cards em tópicos, cards de conexão, que deveriam ser poucos e só quando realmente úteis (quando me ajudam de verdade a organizar uma ideia) / há falta de cobrir a aula toda / isso tudo principalmente para a UC03 e UC21, UC08 está bem melhor, compara / preciso que vc analise tudo isso e crie um plano para realmente deixar os decks todos no ponto / estávamos caminhando bem, mas sinto que falta cuidado para cobrir tudo da aula e verificar todos os materiais disponíveis (coloca gate-hard nisso de verificar slide + bibliografia + apostila de veterano + o que mais houver na pasta ou em outras pastas, tipo outros) / quero que você ajuste cada deck individualmante para eles serem amplos e cobrirem tudo da aula de verdade, mas sem fugir do que é o conteúdo da aula / também deixei vários comentários, dá uma olhada e segue / tudo que eu disser coloca na meória / continua”. **Aplicação:** MEMORY §5 reescrito (tópicos/conexão voltam a ser poucos, só com ganho real de organização; substitui o “fazem parte do padrão” da F-20261015-CLAUDE-04) e §4 (gate duro de fontes: lâminas + bibliografia + apostila de veteranos + tudo da pasta da aula e de `Outros`); UC08 vira referência de calibração de densidade e cobertura; plano de reajuste deck a deck em `flashcards/projeto/PLANO-AJUSTE-DECKS-2026-10-15.md`; comentários lidos pelo protocolo do §10.

- **F-20261015-CLAUDE-05 (comentários lidos durante o ajuste, 15/10 noite).** Literais nos cards: onicomicose “já pontuei 300 cards nesse estilo, que são ruins / ajustei” (contraste complementar em dois índices → mesmo índice); *Cryptococcus* “o comentário deveria dar uma ideia do porquê / todos os comentários que deixo aqui tem que ir para os exemplares e antiexemplares dos cards”; urease “tab não explicou o porque ele tem urease”; infecção viral “tópicos mal escritos, tem que ficar em pé, tipo os cards de constrição esofágica do deck de anato da p1 da uc08”; LT “card do conteúdo errado” / “card era para ser de outro deck”; células gigantes “palavras mt abstratas… simplicidade e rigor valem mais”; subcutâneas “cloze em algo que não é para ser decorado, mas entendido”; hifas “bom exemplo de card de mecanismo… é isso que espero”. **Aplicação:** MEMORY §6 (contraste no mesmo índice; aviso no lint), ANTI-EXEMPLARES §14 e elogios; 13 contrastes convertidos na UC03 sem perder histórico (edição viva + remoção do cartão vazio); comentários marcados CORRIGIDO 15/10 após a correção.

- **F-20261015-CLAUDE-06 — autoral demais e ruim; P1 apagada; AnKing primeiro; calibrar deck a deck.** Literal (sessão interrompida por limite de uso, reenviada; trechos): “decks estavam saindo ruins / lê os últimos comentários e entenda / vamos refazer os da P1 progressivamente, daí vou dando feedback e vamos calibrando a mão / o deck cobre a aula, na ordem da aula, me ajudando a decorar os conceitos e fixar aquilo que está sendo visto no curso + alguns aspectos do step 1 associados, em especial os HY e mais importantes / faço o deck com 50min por dia + crammado préprova […] memória de curto prazo […] e memória de longo prazo […] (40 novos + revisões) / é essencial que os princípios fiquem claros, para aí sim aprofundar o detalhe […] gentamicina […] / visual clues ajudam mt a decorar e organizar ideias / pra uc07 seria mt útil um deck diretamente de neuroanato, ou puxar do kenhub, ou do netter, ou do machado (que é a bibliografia oficial) / ainda está tendo cards de baixa qualidade, com cloze no local errado / é necessário seguir mais o exemplar e anti-exemplar / quero autorais mais anking like, que ensinam e cobram, no cloze, algo a decorar, não uma palavra que é mais abstrata / a abstração vem de entender, o cloze é para decorar uma resposta única / as aulas estão com excesso de card autoral por deck, o que é ruim / precisamos voltar a ter mais a ideia de que o foco é puxar anking cards / progressão: ver material (slide + bibliografia + prova antiga + material de veterano […] amplo e profundo, mas se atendo à aula) → procurar cards disso com afinco → criar autoral SÓ PARA LACUNAS REAIS, que serão poucas → revisar / apaguei tudo do deck da p1, decks estavam basicamente só autoral / autoral é para detalhe / no fundo, anking tem mt coisa que pode ir bem / autoral é fácil de se perder / quero um nível ainda mais alto que da UC08 / no fundo, quero bons decks, ainda que leve mais tempo para cada / o tab o codex vai gerar depois / pergunta aqui no chat 10 coisas que vc sentiu que tem dado problema / todos os decks estão com excesso de autoral e os autorais estão ruins, esse é o principal problema / guarda isso na memória, ajeita para os próximos saírem bons e monta a fila / dá push pro git tb”. Com a pesquisa do GPT sobre reaproveitar o AnKing (anki-semantic-search, Umeboshi, ankify, pdf-anki, anki-api, “Anki Tagger”): “analisa o quê daqui podemos aplicar para deixarmos o pipeline de gerar decks filé / vamos gerar os decks um a um, eu dando feedback para cada um […] para o deck seguinte sempre sair melhor que o anterior”. Por voz: “em muitos cards de microbio você puxou cards nada a ver, de coisas que não eram importantes, de detalhes que você meio que inventou assim com base de algo que tinha no livro / esses da P1 tinham ficado terríveis / faz uma pesquisa para ver quem na internet já faz um trabalho como o nosso”. **Aplicação:** diagnóstico medido (UC08 4–17% autoral × UC03 Micro/Biomol 50–84%) e pipeline novo em `flashcards/projeto/PLANO-ANKING-PRIMEIRO-2026-10-15.md`; MEMORY §4 (UC07) e §5 (AnKing primeiro, autoral só para lacuna real com busca registrada, livro não origina autoral) reescritos no lugar; ANTI-EXEMPLARES §15; ESTADO-ATUAL aponta para o plano. Gate de % autoral e busca semântica: a construir antes do piloto.

- **F-20261015-CLAUDE-07 — respostas às 10 perguntas; gates duros; sem Tab; todos os acervos.** Literal: “pode começar pela 09 / deixa tudo isso bem estabelecido na memória, para não ter conflito entre ideias / coloca gate-hard onde for necessário também para realmente seguir esse fluxo: certas coisas são obrigatórias / sem teto de autoral, mas com certeza não será mt na média, só para lacuna e em último do último caso (gate-hard nisso) / pode entrar se tiver card do anking dele, com certeza / pro step 1 puxa os mais cobrados, pode coloca mais se for coisa realmente de base, mas cuidado para não puxar card excessivo de clínica / pode ir colocando coisa do step 1, te aviso se for excessivo / se for coisa hy e básica, do ciclo básico, realmente ligado à aula, com certeza coloca / ligação clínica coloca algumas, mas sem extrapolar, só os cards que mais agregam e são hy, não quero decorar detalhezinho de fisiopatologia para ficar com uma informação solta da doença; card de clínica são poucos e dos que são mais amplos sobre a condição / pode puxar todos os irmãos, eu suspendo / 6. sim / 7. os dois, por enquanto espera meu feedback. vou dar o feedback no final de cada deck. pode fazer o primeiro já, quando terminar para e espera o feedback, mas nunca para no meio / 8. refaz a p1, porque daí consigo julgar mais a qualidade (olha todos os decks a serem refeitos e lista eles) / 9 não tenho / 10 pode, com certeza / vou dormir, roda até terminar / seja mt fiel a isso que vc falou na msg anterior”. Depois: “não gera com tab ainda, vou pedir pro codex gerar depois / lembra de aplicar os gates hards para sempre ser seguido o pipeline adequadamente sem erros (tem que ter direcionamento e rechecagem no pipeline sempre…)” e “lembra também que tem outros decks além do anking e sempre tem que buscar neles também (SEMPRE BUSCA EM TODOS ESSES DECKS DE REF EXTERNA - GATE HARD, UM DECK NÃO PODE TERMINAR SEM PASSAR POR TODOS ESSES GATES HARDS)”. **Aplicação:** MEMORY §1 (calibração: um deck, espera feedback; sem Tab) e §5 (sem teto; gates duros; irmãos todos; Step 1 e clínica) reescritos no lugar; CLAUDE.md/AGENTS.md; EXECUCAO §3; `nebli/semantica.py` (índice local de AnKing + 9 acervos externos); `gates.cobertura_anking` (duro, também no `apply` do molde); `NEBLI_SEM_TAB=1`; lista de decks a refazer no PLANO-ANKING-PRIMEIRO §5.

- **F-20261016-CLAUDE-01 — feedback do piloto 09; indução de clozes; diversidade de cores; radiologia sem repetição.** Literal: “pode seguir / diagnóstico radiológico e as aulas específicas tem que ter cuidado para não se repetir mt / gostei como ficou o deck como um todo / garante que os próximos saiam desse nível para cima / só dois feedbacks: quando for mais de 2 clozes por card garanta que a indução está boa / em cards organizadores tipo os de tipos de necrose dá para deixar a primeira letra de cada tipo de necrose, daí a partir disso segue, porque aí melhora a indução / também é necessário prestar mais atenção às cores das bandeiras, porque não pode ser tudo verde, tem que ter mais diversidade nisso, realmente diversificando, porque com certeza nem tudo é tão importante (ou é e eu estou errado?) / dá uma pesquisada em sites, pesquisas, repos e reddit para descobrir como fazer bem a classificação do que é importante (tinha pensado em criar uma base de dados com prova de residência, para caminharmos a partir disso, que acha?) / conserta essas coisas, faz essa pesquisa, monta o próximo deck / depois que terminar tudo dou o feedback de todas essas coisas juntas / lembra que o feedback é cumulativo e tem que ir realmente virando gate-hard / gostei desse sumário no final / sobre 10 organizadores, acho que está bom, mas eles tem que ser rosa ou azul alguns”. **Aplicação:** ver MEMORY §6 (indução: dica com a primeira letra quando o card esconde 3+ itens), §8 (rubrica de cores com código por card, não “HY 1–2 = verde”), §3 (aula guarda-chuva × aulas específicas); gates duros `inducao_clozes`, `cores_rubrica`; 09 corrigida por delta; pesquisa em `flashcards/projeto/PESQUISA-IMPORTANCIA-2026-10-16.md`.

- **F-20261016-CLAUDE-02 — prompt de Tab ao fim de cada entrega.** Literal: “pode continuar / sempre que terminar me dá o prompt para os cards que tem que gerar tab, vou pedir pro codex (sempre dá todos os cards que precisam)”. **Aplicação:** MEMORY §11 (relato termina com o prompt do Codex listando todas as tags e contagens sem Tab, via `nebli.explicacoes resumo`); prompt de 16/10 em `flashcards/projeto/PROMPT-CODEX-TABS-2026-10-16.md`.

- **F-20261016-CLAUDE-03 — HY sempre verde; cards menores; sem repetição entre decks; consolidar o pipeline.** Literal: “deixa sempre todos os HY como verdes, mesmo que passe o limite de 50% / esse é o último deck dessa sessão (o próximo, no caso). depois vou abrir outra conversa, para salvar tokens / portanto, tudo isso tem que estar mt bem consolidado na memória e nos .mds, como uma sequência de passos reais para serem feitos em ordem no pipeline / gostei bastante do deck / pode seguir para os próximos / lembra que é bom que os decks não se repitam nas informações, em especial porque esse é introdutório então nos slides seguintes algumas coisas vão se repetir, mas não quero que isso seja um impecilho / também acho que os cards ficaram um pouco grandes, toma cuidado com isso. é importante manter os autorais, na maior parte dos casos, num tamanho um pouco menor, com uma indução de qualidade”. **Aplicação:** código V-hy automático (`spec_lib`) e gate duro “todo HY 1–2 é verde”, limite de 50% só para o resto; lint: frase autoral ≤ 20 palavras (aviso > 16), organizador ≤ 26; busca semântica inclui os decks NEBLI vivos (acervo NEBLI-vivo, gate duro na versão 2 do pipeline) para associar em vez de repetir; EXECUCAO-DECK-AULA reescrito como passos em ordem; 09 e 02 recoloridas (HY) e encurtadas.

- **F-20261016-CLAUDE-04 — excesso de autoral na 03; autoral só em caso especial (gate duro); deixar o pipeline pronto para outra sessão.** Literal (colado por Davi do fim da sessão anterior; trechos cortados na colagem marcados com […]): “ficou bom, mas saiba qu está com excesso de autoral, o que é algo a ser […] ssim, especiais. no geral, sempre decks outros, anking e os outros,prioridade máxima para eles (gate-hard) / deixa pronto para eu gerar em outra conversa o resto dos cards já confor[…] arquivos para isso ficar realmente funcional, seguir a ordem correta e[…] manter o feedback na memória (excluí da memória e dos .mds o que tiver errado) / vou pedir para outra sessão continuar enquanto . o codex gera o tab / quero continuar pelas da p1”. **Aplicação:** `PIPELINE_VERSAO = 3` obrigatório em toda corrida nova; gate duro em `gates.cobertura_anking`: autoral ≤ 20% dos cards, até 35% só com `AUTORAL_EXCECAO` (≥ 80 caracteres) e nunca acima; “aula introdutória” não justifica (a 03, com 68%, é o exemplo do excesso). As exceções que a sessão anterior escrevera nos specs da 02 e da 03 foram desfeitas (eram essa justificativa); 09, 02 e 03 ficam como legadas. Retirado de MEMORY §5, CLAUDE.md, AGENTS.md, PLANO-ANKING-PRIMEIRO e memória pessoal o “sem teto de autoral”.

- **F-20261016-CLAUDE-05 — 51 Distúrbios do sistema imune sem slides; feedback a cada deck; o ajuste do pipeline tem de ser cumprido.** Literal: “continua isso, fazendo conforme quero / continua do deck de doenças do SI / vou te dando feedback a cada deck que vc gerar, para mantermos qualidade / para a aula de Distúrbios do SI: pegar janeway + abbas + aulas + resumos + provas antigas: não há slide para isso, é necessário criar a lógica da aula, focando nos princípios desses conteúdos, sem se ater tanto na parte de doenças específicas. o principal é entender o formato de doenças autoinflamatórias, autoimunes, imunodeficiências, as características dessas condições e principais síndromes associadas (por cima), foco no mecanismo molecular e celular. O objetivo é saber classificar as doenças, não conhecer várias / quero que seja com mt qualidade, conforme estava fazendo com o claude na outra sessão (lê a memória e o que estava fazendo e tinha pedido na outra conversa para entender, porque teve outras conversas que não me entendiam”; e, durante o trabalho: “o mais importante é qu estamos ajustando o pipeline e quero que o que ajustei na outra conversa seja efetivo cumprido”. **Aplicação:** MEMORY §4 (aula sem lâminas: a lógica da aula é montada a partir de livro da UC + aulas vizinhas + resumos/monitoria + provas antigas, registrada em `percurso-aula.md`; o livro passa a originar o recorte, mas não autoral sem acervo) e §3 (aula de classificação: princípio e critério de cada grupo antes de doenças; doenças só como exemplo HY de cada grupo). Corrida da 51 com `PIPELINE_VERSAO = 3`.

- **F-20261016-CLAUDE-06 — todo AnKing do conteúdo entra, sem limite; deck sem teto de cards.** Literal: “continua / novos gate-hards: Se tiver um card anking daquele conteúdo, pode entrar, sem limite de quantos, quanto mais melhor, se realmente for da aula. Só cuidado para não ir para outros conteúdos. Deck não tem limite de cards: quanto mais, seguindo o padrão de qualidade (e sem estourar no autoral), melhor / lembra, pode entrar todos os ankings do conteúdo, mas sem fugir do conteúdo”. **Aplicação:** MEMORY §2 (tamanho) e §5 (todo card de acervo do conteúdo entra; o limite é o conteúdo, não a contagem); `PIPELINE_VERSAO = 4`: o spec declara `SECOES_DA_AULA` (seções de recurso cujo assunto é o da aula) e o gate duro exige que cada nota dessas seções esteja no deck (`ak`, ou `sh` da cópia NEBLI) ou em `EXCLUIDOS` com motivo de estar fora do conteúdo; o build registra a nota-fonte de cada compartilhado.

- **F-20261016-CLAUDE-07 — seguir fazendo os decks; cada deck numa conversa nova; deixar tudo pronto para retomar.** Literal: “continua fazendo os decks / o próximo deck eu farei em outra conversa, saiba disso / já deixa tudo pronto para continuar em outra, porque talvez os tokens dessa acabem no meio”. (Sem feedback específico sobre a 51.) **Aplicação:** MEMORY §1 (cada deck numa conversa; ao fim, o próximo fica preparado: corrida aberta com as fontes extraídas e `flashcards/projeto/PROMPT-PROXIMA-SESSAO.md` atualizado); 04 Radiografia e ultrassom pré-aberta em `arquivos-trabalho/deck-aula-uc03-rd04-radiografia-ultrassom-v2-2026-10-16` (nada lido nem declarado).

- **F-20261016-CLAUDE-08 — refazer a Micro da P3 pelas regras novas; antigas retiradas.** Literal: “vou querer refazer principalmente microbio da p3 conforme regras novas, porque há excesso de autoral baboseira e falta do que importa”. Medido no Anki vivo (16/10): 43 Fungos 67/87 notas autorais (77%), 44 Cutâneas 50/75 (67%), 48 Subcutâneas 31/41 (76%), 50 Sistêmicas 41/82 (50%). Respostas no chat: notas antigas que não ficam são **retiradas** (`nebli.retira`, tag `NEBLI::retirado::refacao-v2`, histórico e comentários preservados); ordem 43 → 44 → 48 → 50, uma aula por conversa, antes da 04 RX/US. **Aplicação:** corridas v2 (`PIPELINE_VERSAO = 4`) para as quatro aulas; notas AnKing antigas que continuam na aula são reaproveitadas (mesmo nid, histórico mantido); comentários de Davi nas notas antigas lidos como calibração antes do inventário; ESTADO-ATUAL › Fila atualizada.

- **F-20261016-CODEX-01 — X passa a ser elogio do card; vermelho marca ruim.** Literal: “também quero com o X dar um gostei para o card, para vc saber que ele ficou lega como um todo / os ruins marco com bandeira vermelha, daí é algum motivo pra tar ruim, vc refaz ele quando eu pedir”. **Aplicação:** `X` marca/desmarca “gostei” para o card inteiro, com ou sem o Tab aberto; consulta por `python3 -m nebli.explicacoes gostados`. A bandeira vermelha, mesmo sem comentário, entra como pedido futuro de investigação e correção quando Davi solicitar. MEMORY §§9, 10 e 12 e o guia do add-on foram reescritos no lugar.

- **F-20261016-CLAUDE-09 — feedback da 43: conceitos do verso viram card; autoral até 30% com reticência; apagar retiradas; refazer agora toda a Micro P3; micoses pelo Trabulsi.** Literal: “esses podem virar card / autoral até 30% é razoável, mas sempre seja reticente quanto a isso, bom trabalho / pode apagar as notas retiradas / faz isso agora para todos os decks de mb da p3 / pode seguir o trabulsi para quantas micoses serão cobradas, mas as que não estão no slide coloca cobertura mínima”. **Aplicação:** 43: os casos de fronteira listados (septada × cenocítica, micélio vegetativo × aéreo, pseudo-hifa/clamidoconídio, micetismo × micotoxicose, mesófilos, pH, atividade de água, esporos por filo, Asco/Basidio, melanina, pleomorfismo, absorção…) viram card com `AUTORAL_EXCECAO`; teto de autoral da Micro P3 = 30% (gate: exceção até 35% continua exigindo justificativa, e 30% é o alvo máximo declarado); notas `NEBLI::retirado::refacao-v2` apagadas com backup; 44, 48 e 50 refeitas nesta mesma conversa (exceção explícita ao “um deck por conversa”); escopo de micoses = capítulo do Trabulsi; micose fora das lâminas entra com cobertura mínima (1–3 cards: agente, forma e quadro principal, de preferência AnKing).

- **F-20261016-CLAUDE-10 — corrigir os comentários e aprender o padrão (sobretudo imagem); planejar a UC07; Kenhub.** Literal: “agora segue para ajustar o que coloquei nos comentários / ajusta o card do comentário + coloca nos exemplares ou anti-exemplares, se o comentário for bom ou ruim / aprende, principalmente, sobre o padrão de coisa que há nos comentários, como imagem, para você acertar das próximas / também planeja como faremos os decks da uc07 / é uma matéria sem slides, mas seguimos o neuroanatomia funcional do machado / […] como é só uma prova cada aula deve virar um deck, com tamanho de acordo com bibliografia + resumo de veterano + aulas / queria saber se vale a pena tentar conectar vc ao kenhub para tirar imagens de lá […] tendo a preferir o kenhub, se for baixo atrito, porque as imagens dele são bons / pesquisa no github, no reedit e no anki hub […] / foco em realmente aprender também dos comentários, para compreender o que quero dizer, o porquê vc nn fez e como fazer da próxima”. Depois: “nao quero usar esse deck de neuroanato do machado que temos, achei ruim / queria realmente conseguir puxar deck do kenhub, um deck por módulo de estudo que eles tem, com todas as estruturas […] uma forma de vc fazer isso automatizada, compreendendo como eles fazem, daí puxa as imagens e monta IO e cloze normal / no próprio kenhub, dentro dos testes e revisões, já há imagens prontas (limpas, sem 300 setas […]) / termina o que te pedi e cria o plano para conseguir gerar deck a partir do material do kenhub / […] será basicamente um deck por módulo de neuroanato (e pros outros, porque é um pipeline que uma vez configurado é reaproveitável para outras matérias, especialmente porque ano que vem terei mt anatomia e fisiologia)”. Comentários lidos: 50 (12 elogios, 4 pedidos de imagem já atendidos, 5 de negrito, 17 de escrita, 6 de verso/Tab, 4 retirados/refazer). **Aplicação:** 43 notas corrigidas (lote `arquivos-trabalho/corrige-comentarios-2026-10-16.json`) e 6 com figura real no lugar do esquema que eu desenhei (`arquivos-trabalho/corrige-imagens-2026-10-16/`: Moore 5.48 B–C, Guyton 8-4 ×2, localização das salivares, Rang 2.5A, Goodman 4-2); ANTI-EXEMPLARES §16 e elogios; MEMORY §7 (nunca desenhar; conceito visual já sai com figura real; Kenhub só uso pessoal); deck de referência do Machado descartado para a UC07; plano Kenhub em `flashcards/projeto/PLANO-KENHUB-2026-10-16.md`. Tabs ruins (cadeia invariante, C1q/IgM) foram para o prompt do Codex.

- **F-20261016-CLAUDE-11 — plano Kenhub em espera; rodar as aulas em sequência até ordem de parar.** Literal: “ok, deixa o plano em standby e continua criando decks ou atualizando decks antigas, seguindo o que tínhamso ajustado / lembra de seguir bem os gates-hard, obrigação, pipeline não termina sem” e, durante a 04: “pode rodar as aulas seguindo o pipeline até eu pedir para parar”. **Aplicação:** PLANO-KENHUB em espera; MEMORY §1, CLAUDE.md, AGENTS.md e EXECUCAO passo 0.3 reescritos no lugar (sem pausa entre decks; feedback aplicado antes do deck seguinte); gates duros continuam obrigatórios em cada deck.

- **F-20261017-CLAUDE-01 — UC07 = deck de neuroanatomia completo organizado pelo Kenhub; pipeline para todos os módulos.** Literal: “uma imagem por estrutura / kenhub entra como padrão, anking e anatoking para complementar com peças de cadáver quando for útil (outros decks da ref também) / card em português / estruturas sem figura vc avisa, mas pode puxar de outros decks ou do netter / primeiro módulo quero de tronco encefálico / quero que a gnt faça, pelo momento, um deck chamado NEBLI::UC07::(nome do módulo)::(nome do submódulo) / depois que terminamso neuroanato vamos para outros temas de anatomia que também quero / deck sem limite de quantidade de cards: todas as estruturas cobertas no módulo recebem no mínimo um card / pode ter card também de fisiopatologia associada à neuroanatomia (ex: num avc hemorrágico que o nervo trigêmeo foi afetado, o que acontece...) / esses de fisiopato com neuroanatomia tme que ser anking, sem autoral / complementa com machado + o que os veteranos colocam para realmente termos tudo no nosso deck da uc07 / a uc07 não segue a lógica de prova: é para ser realmente um deck de neuroanato completo organizado conforme o kenhub com card de outros”; depois: “quero que isso seja um pipeline que vamos fazer para todos os módulos do kenhub, progressivamente, para gerar um mega deck bolado de anatomia / isso, vamos suspendendo / para outross temas a gnt decide depois o nome do deck / isso vai servir para eu estudar neuroanato a longo prazo, para realmente saber”. **Aplicação:** MEMORY §2 (UC07), §6 (idioma), §5 (fisiopato só acervo); plano `flashcards/projeto/PLANO-UC07-KENHUB-2026-10-17.md`; pipeline `nebli/kenhub/`. Recusado e registrado: acesso ao Kenhub sem assinatura e coleta do catálogo inteiro de uma vez (módulo a módulo, uso pessoal).

- **F-20261017-CLAUDE-02 — deck UC07 aprovado; cards do Kenhub: só a imagem na frente, nome em português no verso sem rolar; renderizar o deck todo; gate duro em todo feedback.** Literal: “vi o deck / é exatamente isso que quero / a busca, a captação de imagens, a definição do nome e a ordem dos cards foi ótimo / melhora somente o card em si, para aparecer só a imagem marcada e quando eu abrir realmente aparecer o nome, que não tem aparecido / card não renderizaram bem / guarda na memória, aprende o que tem que aprender dessa rodada e coloca gate-hard em todos feedbacks que eu te der / ficou legal, mas sempre tem que renderizar o deck todo no final para ver / prioridade para imagens kenhub sempre foi cumprido, o que é ótimo / o nome tem que vir em português no verso do card, no anatoking pode vir os dois, port e inglês / gostei de como vc puxou de outros decks de referência / grava tudo na raíz, deixa pronto para eu rodar sempre já com os gates-hards / arruma o deck para os cards renderizarem melhor (e coloca gate-hard olhar a renderização deles, sempre) / depois, cria um plano para gerarmos deck assim para tudo de neuroanato, um por um”; e, no meio: “a forma como os cards tem saído do kenhub é tenso / tenho que descer com o mouse para ver a resposta, o que perde mt tempo”. **Medido no Anki vivo e na renderização:** o IO genérico mostrava cabeçalho e legenda na frente e o nome só abaixo da figura (fora da tela, no PC e no celular); 17 das 36 cópias do AnatoKing não tinham a imagem na mídia local de Davi e 2 notas do AnKing/AnatoKing apontavam para `http://127.0.0.1:<porta>` de sessão antiga. **Aplicação:** tipo de nota próprio `NEBLI Kenhub IO v1` (frente só a figura mascarada; verso com nome em PT no topo e figura ajustada à altura da tela), nome em PT + EN nas cópias do AnatoKing, gates G1–G6 em `nebli/kenhub/render.py`, gate de mídia do acervo e de nome em PT em `nebli/kenhub/deck.py`, comando único `./kenhub-deck`, MEMORY §15, plano `PLANO-UC07-NEUROANATOMIA-COMPLETA-2026-10-17.md`. **Erro meu corrigido na rodada:** o gate de renderização passou no vazio (busca pelo nome do deck, que o Anki mostra com contagens); agora reprova se renderizar 0 cards ou notas diferentes das planejadas.

- **F-20261017-CLAUDE-03 — Davi está sempre no Anki.** Literal: “anota na memória: sempre estou usando o anki, age de acordo com isso para me atrapalhar menos”. **Aplicação:** MEMORY §1; navegador do Kenhub e renderização sempre invisíveis; o instalador espera o Anki ficar livre (“Collection lifecycle operation is active”), é retomável (nada é apagado ao falhar) e testa antes de escrever se o Anki aceita gravar bandeira (janela de edição aberta bloqueia).

- **F-20261017-CLAUDE-04 — comentário em toda nota; cloze só com o nome em PT; nada de escolher entre cadáver e imagem; direcionamento explícito; seta + IO; resposta no lugar do “ID”; gate duro em todo feedback; painel de sessão; commit.** Literal: “tem nota que não dá para pôr comentário / deixei comentário em algumas da uc07, para melhorar em todas que tem o mesmo erro, marcar como feedback futuro na forma de gate-hard pro futuro / também alguns cards tem múltiplas palavras no cloze, o que é ruim: só o nome e em português / tem que tirar isso de escolher entre cadáve e imagem / tem card que não tá explícito qual a estrutura que precisa ser visualizada, não dá direcionamento / ajusta essas coisas, deixa o deck pronto e ajusta como gate-hard para os próximos não virem assim / pesquisa uma forma de ter uma seta apontando e um IO com o card. isso / pode deixar a marca / pesquisa repos e reddit de como deixar bão o deck e seguirmos para as próximos com menos atrito e resultado final melhor / deixa pronto no plano também para toda sessão que eu abrir ter o feedback de tudo (tanto na memória como gate-hard no pipeline) que mando + onde estamos / marca do kenhub pode deixar, fechei o browse / pode dar comitt / ajeita tudo isso”. Comentários nos cards: Nervo vestibulococlear (Kenhub) “de novo, mesma coisa, quero que já puxa a imagem com o cloze no local que está verde também quero que tenha só o nome em português”; ID the structure: Cerebral peduncle (AnKing) “quero que o IO fique já onde está ID, para eu não ter que olhar para outro lugar”. **Medido:** 21 notas sem campo de comentário (17 AnatoKing, 4 Machado); AnatoKing com o modelo (seta) escondido atrás de botão e a peça com 32 números; 11 clozes do AnKing com frase longa; cards de nível do tronco com a figura LEGENDADA na frente (resposta vazada — achado ao olhar a renderização, nenhum gate pegava); Netter com camada de texto deslocada do desenho (máscara fora do rótulo). **Aplicação:** tipos próprios da UC07 com comentário (`NEBLI Kenhub IO v1` com seta + nome escrito na figura; `NEBLI UC07 Cloze v1`, sem botões, tudo à vista), conversão no lugar (`updateNoteModel`, histórico e comentários preservados), Netter para as estruturas sem figura no Kenhub (rótulo achado pelo reconhecimento de texto do macOS), AnKing “ID” com a máscara no ID, AnKing conceitual traduzido com só o nome no cloze; gates G7–G13 + registro `nebli/kenhub/feedbacks.json` + `teste_gates` + `./kenhub-deck --painel` (`flashcards/projeto/UC07-PAINEL.md`). Pesquisa: não existe add-on de seta para IO; quem faz anatomia assa a seta na figura (fórum do Anki); é o que o pipeline faz.

- **F-20261017-CLAUDE-05 — IO padrão AnKing; uma figura; Kenhub sempre; sem fonte; tamanho adequado; ordem pelo cronograma.** Literal: “gostei mt de como ficou / só acho que o IO com seta ainda tá meio tosco / quando o IO for só em uma figura, quero bater o olho e já saber onde está a estrutura que o card pergunta / para isso, pode modificar alguns anking para tirar quando tem 2 imgs mas só usa uma no card / também deixa sem aparecer em cima o nome da estrutura quando já tem seta apontando / também deixa sempre kenhub como gate-hard / gostei dos cards finais do deck, com informação realmente sendo puxada / arruma essas coisas e parte para fazer os próximos do plano (no plano, a ordem de geração deve seguir meu cronograma de aulas da uc07 que tá na planilha mestra) / vou pedir pro codex gerar tab enquanto isso / sempre tira as fontes do campo fonte também do deck / deixa só as que não der para tirar / deixa a imagem dum tamanho adequado também para fazer os cards, nem mt grande nem mt pequeno / quando for do kenhub e o IO ficar mt evidente, nem precisa de frase tipo "que estrutura é essa?" quero só a seta e o IO padrão anking”. **Aplicação:** máscara em retângulo(s) vermelho(s) com borda #2D2D2D + seta vermelha com halo, sem “?”; verso sem nome em cima quando há seta (nome na ponta); AnatoKing com só o modelo (seta) na frente e a peça no verso; AnKing “ID” com uma figura; Kenhub sem exclusão (núcleos olivares voltaram); Fonte vazia e nenhum crédito em texto; figura até 760 px de altura; ordem do plano pelo cronograma da UC07 Turma B (PDF no Drive — a planilha mestra é atalho do Google Sheets que não abre daqui); estrutura já existente em outra unidade é associada, não repetida. Gates: [kenhub-sempre], G14, G15, G16, G2 com seta; registro e testes atualizados; o comando espera janela de edição fechar (Codex gerando Tab ao mesmo tempo).

- **F-20261018-CLAUDE-01 — cobrir o quiz todo da unidade (estruturas + texto); AnatoKing com uma figura.** Literal (comentários de Davi nas notas): “esse deck aqui não cobriu tudo do quiz, todos tem que cobrir o quiz todo da unidade” (card do plexo braquial, unidade 2) / “faltou tirar uma image” (AnatoKing “Raiz posterior”). **Aplicação:** MEMORY §15; `coleta_texto.py`; gates `[cobertura-quiz]` e `[G20 uma figura]` em `deck.py`; cards `texto` e `cobre_texto` nas 5 unidades.

- **F-20261018-CLAUDE-02 — tradução oficial.** Literal: “pega tradução oficial de algum lugar”. **Aplicação:** `glossario.py` (Kenhub PT + Ângelo Machado + aceitos com fonte); gate `[G18 tradução oficial]`; “lâmina quadrigêmea” → “lâmina do teto” (Machado).

- **F-20261018-CLAUDE-03 — revisar card a card e o deck inteiro; fazer em sequência pelo cronograma, qualidade sem decair.** Literal: “todo deck confere card a card + deck como um todo, se cobre o que deve / vai fazendo e deixando pronto no anki / continua rodando para os próximos e deixando ajustado para saber como melhorar a cada rodada / garante completude, não quero que vc faça em massa e decaia qualidade / segue fazendo na ordem do cronograma até eu pedir para parar / ajusta os que já tem e deixa pronto pros próximo”. **Aplicação:** `revisao.md` por corrida, `./kenhub-deck --revisado`, estado “AGUARDANDO REVISÃO” no painel; uma unidade por vez, com “o que melhorar” anotado em cada rodada (`RODADAS-UC07.md`).

- **F-20261018-CLAUDE-04 — sem IO nas estruturas; formatação AnKing e figura nos cards de texto; gravar no Anki em lote.** Literal: “não quero IO nas estruturas / se tiver a imagem + seta, já sei onde está a estrutura; vai ser só lembrar daí / quero também os cards todos na formatação anking-like que sempre mantemos / codex tá gerando os tabs / não fica atualizando o anki toda hora, porque quero manter fazendo os cards / deixei comentários em alguns cards / corrige o que coloquei em todos que tiverem o mesmo problema, ajusta a formatação e me dá um relatório de como estamos indo + como poderíamos fazer isso agora em massa para tudo do kenhub com qualidade”. Comentários nas notas: “cloze me atrapalha de novo, não sei qual a estrutura” (parte superior do bulbo); “o cloze obstrui minha visualização… o próprio kenhub deixa-a destacada de verde, basta colocar a seta e o cloze próximos” (glândula pineal); “não precisa ter cloze escondendo a estrutura da imagem, basta que haja uma seta e um cloze no nome dela” (gânglio espinal); “card fora da formatação anking clássico” (espaço subaracnóideo); “IMAGEM NO CLOZE” (nervos C1–C7). **Aplicação:** MEMORY §15; `mascara.overlays(cobrir=False)` nos cards do Kenhub; gates G21, G17 (agora seta evidente), G5 (destaque verde visível), G22, G23 e `[sem regravar à toa]`.


- **F-20261018-CLAUDE-05 — mesma estrutura em sequência; uma só verde por estrutura; formato AnKing nos cards de texto; figuras maiores.** Literal: “cards que cobram a mesma estrutura tem que vir juntos na ordem da aula, para eu saber sempre que há dois cards para uma estrutura e que posso suspender um (gate-hard) / as imagens podem ficar um pouco maiores nos cards da uc07, com uma renderização melhor / a formatação dos que não são cards primariamente de imagem tem que ser anking like, com fonte, fundo, forma de escrita... tudo isso bem anking, para eu me acostumar com um só tipo de card e diminuir o atrito / coloca gate-hard nisso tudo / de 2 cards de uma mesma estrutura só um pode ser bandeira verde / isso que estou falando é para o deck de neuroanato, mas serve para todos os outros / coloquei alguns comentários no deck de neuroanato, depois dá uma olhada / depois de ajeitar tudo, continua montando outros decks, seguindo o cronograma da uc07 / estou gostando bem de como saíram os decks agora”. **Aplicação:** MEMORY §15; gates G25, G26, G24 (`modelo.py`), tipo `NEBLI UC07 AnKing v1`, overlays 2x, figuras até 960 px.
- **F-20261019-CODEX-01 — ordem dos decks pelo Kenhub; nota suspensa migra; auditar tudo antes das últimas unidades.** Literal: “a ordem dos decks deve ser a ordem do kenhub também / quando tem um card suspendo e uma aula nova é criada que usa aquele card, pode mudar pra aula nova, sem linkar mesmo, porque ÀS vezes não era importante para a outra aula, por isso suspendi, mas é para essa / olha todas as unidades, garante que tá tudo certinho e depois passa para terminar as últimas de neuroanato (depois vamos fazer de outros unidades, seguindo a ordem)”. **Aplicação:** módulos/subdecks e execução na ordem oficial do Kenhub; nota UC07 já existente e totalmente suspensa migra para a unidade nova, preservando ID/histórico/comentário, em vez de receber associação; auditoria integral das 41 unidades existentes antes das dez restantes.

- **F-20261020-CODEX-02 — UC07 ativa calibrada pelas aulas e pelos veteranos; HY exato; detalhes ficam em reserva.** Literal: “termina de transcrever / analisa as aulas + resumos e dessuspendo o que tem relação com isso / pode ser amplo, mas garante que cada card dessuspenso é de algo que realmente estava na aula ou intimamente relacionado / os cards do step que entram pega uns hy do assunto exato que vão ajudar / isso vai ser meu guia e o que vou levar de neuroanato a longo prazo / estruturas menos importantes nn precisa dessuspender todos os cards que há”. **Aplicação:** as 51 unidades e a cobertura integral dos quizzes continuam instaladas e preservadas, mas a seleção de estudo ativo passa a ser uma camada separada: só dessuspende card com evidência registrada nas quatro aulas locais ou nas duas apostilas de veteranos, ou relação anatômico-funcional imediata declarada; Step/AnKing entra em pequena quantidade, no assunto exato e com prioridade HY; estruturas secundárias não exigem todos os cards redundantes ativos. O restante fica suspenso como reserva, nunca apagado. Manifesto e gate da seleção devem reprovar card ativo sem fonte/justificativa e conferir o estado vivo por ID.

- **F-20261020-CODEX-03 — corrigir todos os comentários e transformar comentários + X/gostei em referências concretas.** Literal: “depois olha todos os comentários, conserta o que sinalizei (não só na uc07) e anota tanto os comentários quantos os com gostei no exemplares e anti-exemplares / não precisa fazer análise sobre, basta deixar a instrução para tentar ser similar sempre quando montar um deck autoral e que as referências boas e ruins estão ali”. **Aplicação:** 44 comentários acionáveis corrigidos no Anki vivo, 3 organizadores criados, 2 cards movidos para a aula correta, comentários preservados e marcados como corrigidos; 28 `X/gostei` e elogios registrados em `EXEMPLARES-CARDS.md`; reprovações e pares corrigidos registrados em `ANTI-EXEMPLARES-CARDS.md`; MEMORY §6 reescrita no lugar com a instrução simples de comparar com essas referências antes de qualquer autoria.

- **F-20261020-CODEX-04 — dicotomia estrita bom/ruim; gates literais dos comentários; corrigir a vizinhança.** Literal: “a versão dos anti-exemplares deve ser a versão ruim / a versão certa fica no exemplares / assim criamos uma dicotomia de bom e ruim / lembra de avaliar e colocar gate-hard para o que indico nos comentários que tem que ter gate-hard e corrigir os outros cards que tenham o mesmo problema em proximidadade”. **Aplicação:** `ANTI-EXEMPLARES-CARDS.md` passou a guardar somente as versões ruins e `EXEMPLARES-CARDS.md` as boas; `gates.past_errors` agora reprova autoral sem sujeito e respostas em negrito; `cobertura_anking` exige a decisão final documentada “Organizadores necessários: sim|não — motivo” e compara cada autoral com Exemplares + Anti-exemplares. Testes automatizados aprovados.

- **F-20261020-CODEX-05 — comentários novos: organizadores densos, terminologia direcional e correção por proximidade sempre.** Literal: “tríade assim tem que vir em tópicos com c1 c2 c1”; “gostei dos cards organizadores, mas pode ter mais cloze por card”; “card entrega a resposta em si mesmo”; “ao invés de sensitivo é bom usar aferente”; “imagem fora de contexto”; “pode ter mais de um cloze por card estilo tópico assim economizamos cards”; e “isso é o padrão para todo comentário, saiba disso sempre”. **Aplicação:** 9 comentários corrigidos e marcados, 2 similares de terminologia e os autorais próximos com o mesmo defeito corrigidos; itens independentes em organizador usam irmãos/índices distintos, contraste complementar usa um índice; direção usa aferente/eferente; imagem precisa mostrar o alvo. Versões ruins e certas foram registradas nos arquivos de referências; `inducao_clozes` agora reprova organizador sem tópicos verticais ou índices coerentes e possui testes negativos.

- **F-20261020-CODEX-06 — Referência Kenhub: raiz correta, visual mais simples, módulos e levas completas de 25.** Literal: “troca o nome para Referências::Referências Externas / gostei das cores dos clozes, mas ficou mt informação / deixa a caixa e a seta mais simples / toma mais cuidado com o posicionamento da letra dentro da caixa também, está meio jogado / gostei da fonte, mas pode ser um pouco maior / faltou organizar por módulo / ficou top / deixa pronto para começar a fazer todas e saindo de 25 módulos em 25 módulos, com checkpoint de completude / tem que ter tudo / em outra leva faremos o que há de texto”. **Aplicação:** raiz `Referências::Referências Externas::Kenhub`; hierarquia domínio → módulo → unidade; overlay sem contorno escuro, haste/cabeça menores, caixa menor, texto centralizado e fonte maior; produção configurada em 25 unidades e `checkpoint_gate` reprova vazio, tamanho errado, alvo sem card/exceção, unidade não verificada ou ordem oficial ausente; texto separado para fase 2.

- **F-20261020-CODEX-07 — toda interação de escrita com o Anki deve acontecer de uma vez.** Literal: “sempre que mexer no anki, vai de uma vez, porque muitas vezes fico usando junto”. **Aplicação:** mídia, campos, IDs, destinos, backup e ações são preparados integralmente antes do lock; cada leva usa uma única janela curta de `nebli.decks.escrita()`, ações vetorizadas/`multi`, nenhuma chamada de escrita por card, `sync=False` durante o estudo e um único readback final. O gate G44 reprova planos que violem qualquer parte disso.

- **F-20261020-CODEX-08 — tema definitivo ciano, organização por módulo e remoção das duplicatas.** Literal: “vai fazendo só os em ciano / vai deixando organizado conforme o módulo / apaga o que tá duplicado”. **Aplicação:** produção aceita somente `ciano`; árvore obrigatória domínio → módulo oficial → unidade oficial; notas âmbar do piloto são removidas após backup, preservando as ciano. G36 reprova qualquer tema de produção diferente de ciano e G43 mantém módulo e ordem obrigatórios.

- **F-20261020-CODEX-09 — checkpoints de feedback a cada 10 unidades.** Literal: “deixa tudo organizado e vai fazendo os módulos, para de 10 em 10 para eu dar feedback”. **Aplicação:** o lote de produção passa de 25 para 10 unidades, preservando a ordem e o agrupamento por módulo; cada dezena exige completude, instalação suspensa e relatório, e a fila pausa para feedback antes da próxima.

- **F-20261020-CODEX-10 — não abrir telas durante a automação.** Literal: “para de ficar abrindo tela no meu pc / não quero ficar sendo incomodado”. **Aplicação:** após a autenticação indispensável, navegador e coleta ficam exclusivamente invisíveis; nenhum processo pode abrir, focar ou trazer janela para a frente. G45 exige o modo de produção em segundo plano.

- **F-20261020-CODEX-11 — ordem lógica, seções oficiais, piloto integrado e texto quando não houver figura.** Literal: “gostei / lembra de colocar uma ordem lógica para aula e de organizar também os 10 módulos como o kenhub faz dentro deles, com os nomes nos decks / também encaixa o piloto nesse lógica / quando não tiver figura faz card escrito anking like”. **Aplicação:** árvore obrigatória `domínio → módulo → seção oficial do Kenhub → aula`, com nomes e numeração lógica; piloto movido para sua posição definitiva; qualquer alvo sem figura vira card curto no modelo AnKing-like. G43 exige a seção e sua ordem; G46 reprova exceção `sem_figura` sem card escrito.

- **F-20261020-CODEX-12 — sem marca visível, completude viva e levas de 50.** Literal: “nos cards escritos só tira a marcação KENHUB / não coloca mais isso / garante que houve completude: tudo do quiz entrou pro deck / pode fazer de 25 em 25 agora” e, em seguida, “roda de 50 em 50 na verdade”. **Aplicação:** cards escritos não mostram “Kenhub”; a fonte permanece apenas em metadado. A escala passa a 50 aulas. O checkpoint compara cada alvo bruto do quiz com a etiqueta viva de sua aula no Anki, incluindo reusos, e não aceita apenas a contagem do manifesto.

- **F-20261020-CODEX-13 — repetir 50, melhorar o modelo e cobrir todo o Kenhub aproveitável.** Literal: “garante que puxou tudo de todos os quizzes e rodas as próximas 50 / faz conforme o feedback da leva anterior para ser melhor / garante que o plano que estamos seguindo cobre que iremos puxar tudo que é possível aproveitarmos para fazer card do kenhub inteiro / para só quando terminar”. **Aplicação:** deduplicação global ocorre antes de renderizar; mídia usa caminho local em vez de base64; fallback escrito precisa ensinar relação anatômica e não apenas enumerar a estrutura; G47 confere no Anki vivo cada alvo de cada aula. O plano explicita duas camadas integrais: todos os alvos dos quizzes agora e todo texto aproveitável depois, em Anatomia + Histologia + Fisiologia, excluindo apenas neuro já coberta pela UC07.

- **F-20261021-CODEX-01 — UC07 por aula; Kenhub integral em Referências Externas; menção textual obrigatória.** Literal: “sinto que o deck da uc07 ficou mt away / move tudo do kenhub para referências externas, como estamos fazendo com tudo do kenhub / deixa duplicado (como fazemos com o anking) só o que realmente for o deck da aula / deixa de acordo com cada aula / se baseia na transcrição + nas apostilas / estruturas mencionadas diretamente nas apostila (não basta ter aparecido numa imagem delas, porque imagem tem coisa em excesso) / a estrutura do deck é por aula, como sempre fazemos / pode olhar o cronograma”. **Aplicação:** a cobertura Kenhub de neuroanatomia passa a viver integralmente em `Referências::Referências Externas::Kenhub`; `NEBLI::UC07` volta à árvore do cronograma e recebe somente cópias com evidência textual explícita por aula. O OCR/rótulo de prancha não seleciona estrutura. Originais, IDs, histórico, comentários e suspensões são preservados; escrita agrupada porque Davi usa o Anki. O planejamento conservador fica em `arquivos-trabalho/uc07-recura-por-aula-2026-10-21/` e o gate deve reprovar cópia sem aula/evidência e original Kenhub remanescente na UC07.

- **F-20261021-CODEX-02 — UC07 completa no padrão dos decks-aula, organizada e com bandeiras; coexistir com o uso do Anki.** Literal: “deixa conforme as aulas do cronograma, organizado, deck completo, com divisão entre bandeiras, conforme fazemos os outros deck” e “usa bem o anki, estou usando junto”. **Aplicação:** a árvore final da UC07 contém 13 aulas do cronograma e reúne as cópias Kenhub pertinentes com AnKing/Netter/texto selecionados; após a regeneração correta de uma cópia cloze, o total vivo definitivo é 394 cards, divididos em 90 verdes, 292 azuis e 12 rosas. As cópias históricas não selecionadas foram retiradas da árvore de estudo sem exclusão e ficaram suspensas em reserva externa. Toda mutação foi agrupada, sem sync, sem tocar a nota em tela; após um falso negativo do query de readback, a retomada foi exclusivamente de leitura e não repetiu a escrita.

- **F-20261021-CODEX-03 — mesmo com uma prova, a UC07 deve seguir a hierarquia das outras matérias.** Literal: “deck da uc07 ainda não está realmente organizado por aula, seguindo um padrão lógico e completo / quero que fique que nem os das outras matérias, mesmo que só tenha 1 prova”. **Aplicação:** a árvore visível foi reestruturada para `NEBLI::UC07::P1::Neuroanatomia::01…13`, na ordem do cronograma; datas saíram dos nomes e a sequência ficou explícita por numeração. Os 13 contêineres anteriores vazios foram removidos. Readback: 366 notas / 394 cards, sem perda, sem sync.


- **F-20261021-CLAUDE-01 — deck 58: excesso de cards, autoral fraco, aula virou clínica; novos gates de escopo.** Literal: “ficou com excesso de cards / clínica lateral, que não é diretamente agregada da aula, mas ajuda, deve representar no máximo 7% do deck (a menos que a própria aula tenha realmente clínica como tema importante, constando em apostilas e livros. se for só ilustração ou aplicação de princípios, no máximo 5%) / houve excesso de autoral (e com baixa qualidade, sem parecerem os exemplares: excesso de cloze único, falta de negrito, escrita estranha) / o deck não seguiu bem a aula, se perdeu, indo para um lado muito específico / faltou explicar os princípios, virou ciclo clínico / coloca como gate-hard: isso é ciclo básico ou clínico? a resposta deverá ser básico, criar a base para aprofundar em patologia, não o contrário / não precisa gerar prompt pro codex toda vez / aprende a fazer mais rápido e com menos tokens / o deck não é para ser feito com agentes, mas por você, seguindo o passo a passo”. **Aplicação:** 58 enxugada de 258 para 140 cards (115 notas retiradas: drogas por nome, toxicidade, esquemas, covid, detalhes de vírus específicos); gates novos em `gates.escopo_basico` (escopo.json: ciclo básico + justificativa, clínica lateral ≤ 5% ou ≤ 7% com clínica como tema, autoral de cloze único ≤ 50%); sem prompt de Tab por deck.

- **F-20261021-CLAUDE-02 — decks de imuno: mecanismo raso, fontes e provas sem garantia; novos gates de fontes, linha lógica e calibragem.** Literal: “garante que você tem usado aula + prova + bibliografia + apostilas (gate-hard) / confere para que as de imuno tenham ficado completas / gate-hard também a seguinte pergunta: os decks explicam a aula numa linha lógica? há a progressão para compreender e decorar profundamente o mecanismo? / gostei das aulas, mas hipersens acho que cobriu pouco o mecanismo mesmo das reações e as de resposta imune a vírus e fungo também ficou superficial / faltou calibrar com as provas (gate-hard também, mais um) / ajusta tudo isso e segue fazendo deck de microbio”. **Aplicação:** `nebli/gates.py::linha_e_provas` lê `escopo.json` (`uso_das_fontes`, `linha_logica` ≥4 passos em ordem no deck, ≥3 de mecanismo, `provas` com toda questão não-eco do índice ligada a cards ou com “fora” justificado); 63 e 64 refeitas com o mecanismo passo a passo; enxugar não é tirar o mecanismo (o corte vale para clínica, fármaco e exemplo, não para a cadeia causal da aula).

- **F-20261021-CLAUDE-03 — o deck conta uma história (storytelling), com poucos cards de conexão.** Literal: “é como se o deck devesse ter um story telling (por isso os cards de conexão também, em baixa quantidade) / os decks contam uma história em si (gate-hard)”. **Aplicação:** `gates.py::linha_e_provas` exige em `escopo.json` uma `historia` (≥200 caracteres), `liga_ao_proximo` em cada passo da `linha_logica` (menos o último) e `cards_de_conexao` (autorais que ligam um passo ao seguinte; 2 a 10% dos cards, cada um dentro de um passo).

- **F-20261021-CLAUDE-04 — hipersensibilidade com excesso de cards de doença; a aula é mecanismo geral.** Literal: “tá com excesso de card de clínica no deck de reação de hipersensibilidade / a aula não foi sobre doenças, foi sobre mecanismo geral, aprende isso”. **Aplicação:** nome de doença no alvo do card (pênfigo, lúpus, artrite, Graves, GNPE, diabetes, asma etc.) é contado por `gates.py::escopo_basico` e limitado a 10% dos cards, sem depender de declaração; a doença entra só como exemplo único do mecanismo, nunca uma por tipo; 64 refeita sem a lista de doenças por tipo.

- **F-20261021-CLAUDE-05 — decks de imuno 63 e 64 reprovados: o deck tem de acompanhar a aula.** Literal: “esses decks de imuno novos ficaram zuados, vou apagar e vc refaz, indo atrás realmente do que quero, que é um deck que acompanha a aula”. **Aplicação (a executar):** refazer 63 e 64 partindo da **transcrição e dos slides na ordem em que o professor ensina** (cada bloco da fala vira cards na mesma ordem), com o mecanismo que ele explica; AnKing entra para cobrir cada passo, não para formar a lista; sem lista de doenças; Davi apaga os decks antigos antes da reinstalação (não escrever no Anki até ele avisar).

- **F-20261021-CLAUDE-06 — lista de gates-hard revista por Davi.** Literal: “a tirar: 4 (tem que buscar algum do yt, não só ninja nerd, de preferência os que gosto) / 27 (autoral pode ter 2 ou 3 clozes também, varia. segue os exemplares para saber) / o que achar que tem que juntar pode / coloca ler exemplares e anti-exemplares como gate-hard / segue para refazer os decks, garantindo que sairão com qualidade”. **Aplicação:** saiu o gate do Ninja Nerd e a dispensa de vídeos (F-20261010-CLAUDE-06) foi revogada: ≥ 1 vídeo lido de canal que Davi acompanha (`MIN_CANAIS = 1`); saiu o teto de autoral com cloze único (vale o padrão dos EXEMPLARES); clínica lateral, ciclo básico e doenças viraram um gate só; novo gate `exemplares_lidos` (`exemplares-lidos.json` com sha256 vigente + ≥ 5 aprendizados).

- **F-20261022-CLAUDE-01 — gate duro: a imagem do card bate com a pergunta/cloze.** Literal: “outro gate hard: se a imagem do card bate com a pergunta/cloze dele (ver isso) / QUANDO for fazendo os decks, vai mandando no chat por onde está / segue com a UC19 / qualquer dúvida pergunta”. **Aplicação:** `nebli/imagens_cards.py` gera `visual/imagens-cards-NN.png` (cada imagem ao lado do texto do card) e `gates.py::imagens_batem` exige `imagens-batem.json` com veredito “ok” e o porquê (≥ 40 caracteres) em todo card com imagem, depois de eu olhar a folha; “trocar” ou “retirar” reprovam. Informar o andamento no chat a cada etapa dos decks.

- **F-20261022-CODEX-01 — todo Tab vai do básico básico a um aprofundamento além do card.** Literal: “regra para todos os tabs: sempre ir do básico básico, até um pouco mais aprofundando que o card, para eu ir me aprofundando cada vez masi / pode deixar os 3 parágrafos, mas passa a aprofundar um pouco mais no terceiro, ainda que fique maior / faz isso pros próximos a serem gerados e volta consertando os que já foram feitos”. **Aplicação:** MEMORY §9 e `config/explicacao-tab.md` reescritos no lugar: três parágrafos obrigatórios; o primeiro funda no básico básico, o segundo chega à resposta e o terceiro aprofunda um degrau além do card, podendo ser maior. Todos os Tabs NEBLI de estudo serão regenerados; Referências Externas ficam fora conforme pedido explícito imediatamente anterior.

- **F-20261022-CODEX-02 — usar os gostados como modelo e aprofundar além deles.** Literal: “usa os que dei gostei como modelo, mas aprofundando um pouco mais do que há neles ainda”. **Aplicação:** os cards/Tabs vivos com X entram automaticamente no prompt como referências positivas de clareza, tom e progressão; conteúdo não é copiado entre assuntos, e o terceiro parágrafo deve avançar além do nível das referências. Referências Externas continuam excluídas da geração.

- **F-20261021-CODEX-02 — IA local não transfere a responsabilidade de qualidade.** Literal: “mesmo com IA local, o orquestrador tem que garantir qualidade de tudo”. **Aplicação:** modelo local só gera candidatos; não pode aprovar nem instalar. O orquestrador exige evidência local, nome oficial exato, atomicidade, ausência de vazamento/enumeração/pergunta genérica, reconciliação de cada alvo e auditoria viva global. Candidato reprovado permanece pendente até reescrita e nova validação; gates G48/G50/G51 e testes cobrem os casos mecanizáveis.

- **F-20261022-CLAUDE-02 — farmacocinética: pouca fórmula, muito raciocínio sobre ela; clearance bem feito. UC08: usar todo o material e contar a história dentro do deck.** Literal: “segue até o fim da uc19, quero que deixe pouca fórmula e mt o pensamento sobre elas, também com a parte de clearence bem feita / para a uc08, usa todo o material e faz o storytelling dentro do deck, para me ajudar a aprender e a decorara” e “depois que terminar segue para fazer todos os que faltam”. **Aplicação:** na UC19, a fórmula entra uma vez, como consequência; os cards perguntam o que acontece quando a variável muda (se o clearance dobra, a meia-vida…); clearance como cadeia (conceito → órgão → fluxo × extração → alto × baixo → soma → renal → dose); na UC08, usar todas as fontes da pasta (slides, apostilas, livros, provas) e a história no deck. Depois: fazer todas as aulas que faltam, em sequência.

- **F-20261022-CLAUDE-03 — slides só do Drive, nunca do Moodle.** Literal: “não puxa slide do moodle, só o que coloco no drive”. **Aplicação:** material de aula vem apenas da pasta da turma e da pasta pessoal do Drive; não baixar arquivos do e-Disciplinas (o MCP do Moodle fica só para consulta de avisos e prazos, nunca como fonte de slide).

- **F-20261022-CLAUDE-04 — PROFUNDIDADE como gate duro; planejamento e revisão com raciocínio (não checklist); clínica 7%; autoral calibrado.** Literal (22/10): “sinto que não temos aprofundando tanto, no sentido que não temos realmente aprendido e decorado, do ponto de vista de coisas, básicas, de forma profunda profunda profunda a aula. como resolver isso? novo gate-hard: profundidade maior do que estávamos fazendo, mas sem transformar isso num ok para deixar o deck mt clínico. para isso, acho que melhorar o planejamento deck e a revisão, para serem feitos de forma mais completa e menos checklist, com um raciocínio por trás, pode agregar.” Respostas ao plano: “o teto de clínica é 7%. se for clínica o tema da aula, não tem limite / não tem máximo aceitável, mas tem que ter variedade adequada ao tamanho da aula de forma adequada, para não estourar / tenta também colocar cards que ensinam várias coisas, tem mts formas de fazer isso (vários clozes, bom comentário, imagem... card que puxa outros conceitos, criando linha lógica... com isso é possível passar mt informação com poucos cards anking-like, sem também deixar o card um franknstein / pode passar do teto de autoral, mas calibra para saírem melhor, porque não tem saído tão bons / não precisa tudo que o professor citar virar card, só aquilo a lembrar (que é mt coisa, mas coisa ilustrativa, por exemplo, não) / analisa os exemplares para compreender isso bem / [extra fora da aula] pode, mas tem que conferir se não é de outra aula o assunto (checando cronograma + analisando como um todo o planejamento do curso, gate hard). TOMA CUIDADO PARA NÃO SAIR DA AULA / faz sozinho / aplica o gate já / não há outro material, só o drive + transcrições / vale para o kenhub / um exemplo do que fugiu da aula = aqueles cards de qual HLA tem a ver com doença nas aulas de imuno. foram vários e fugiram, o que atrapalha o deck / organização segue em português / quero um deck para aprender e manter a longo prazo. quero cobrir tudo com profundidade (PROFUNDIDADE) e depois eu mesmo dessuspenso o que quero / já corrige os comentários e coloca pros exemplares/anti-exemplares / tem mt deck bom (ex. decks de inflamação granulomatosa um 8/10) / garante que os autorais sairão anking like tb, com negrito como gate + ensinando algo + todos autorais tem que ter motivos / o que tiver de feedback mt importante aqui vira gate”. UC07: “completa com os ankings que cabem, sem estourar demais / também os cards de texto e outros do kenhub que faltaram para cobrir como um todo as apostilas + transcrições das aulas de neuroanatomia / se foi mencionada, tem que estar; se não, não: a menos que seja extremamente importante. ps: não basta estar numa foto da apostila para cobrir, mas sim escrito textualmente / pode ter uns cards de organização também / a bibliografia são os 11 primeiros capítulos do machado / sinto que o deck ainda está incompleto / saiba que tudo dali é o que vou levar para vida”. **Aplicação:** `mapa-de-profundidade.json` antes dos cards (itens decorar/explicar/distinguir/e-se/organizar com fonte e termos), gate duro `profundidade` (cobertura textual dos termos, por quê e e-se em cada passo, extra fora da aula com checagem de cronograma) e gate duro `revisao_raciocinio` depois de instalar; teto de clínica 7% (sem teto se tema); autoral acima de 30% só se cada autoral estiver no mapa; todo autoral com negrito, Extra com o porquê e motivo em decisoes.json.

- **F-20261022-CLAUDE-05 — EXEMPLARES = só os X/gostei; ANTI-EXEMPLARES = só os comentários negativos.** Literal: “os cards que dei gostei sempre devem entrar para os exemplares (quando tivermos mts exemplares vamos estudar o que deu certo neles) os que não gostei (deixo um comentário ruim) vira anti-exemplar / precisamos limpar o que desses documentos for fora disso”. **Aplicação:** os dois arquivos são regenerados por `python3 -m nebli.exemplares` (X/gostei do tab-log com o texto vivo; comentários não-elogio com o texto do card na hora do comentário); nada escrito à mão neles; versões anteriores arquivadas em `arquivo/*-antes-20261022.md`. Rodar a cada sessão antes de ler os exemplares.

- **F-20261022-CLAUDE-06 — compreensão da aula antes do planejamento; o deck segue o slide; exemplo clínico não é carro-chefe; autoral sem teto, mas só depois de todos os acervos.** Literal: “sobre os últimos decks feitos: há uma pergunta no planejamento que não está sendo feita: o que essa aula busca ensinar? o que o professor está ensinando com esse slide? a E1 cobria essa etapa antes, de fazer essa pergunta / a partir dessa pergunta deve-se fazer o planejamento do deck, o que deverá entrar / os decks últimos viajaram demais / o deck é feito para acompanhar minha aula / [...] o pipeline deve ser: ver slide + resto do material de base todo (provas, bibliografia, apostila, vídeos do YT) (gate hard em ver todo esse material) → montar planejamento e compreensão da aula → buscar anking + montar autorais para lacunas e cards de conexão → fechar deck → revisar se bate em ordem + conteúdo com o slide / não quero um deck com cards aleatórios de vírus, mas sim um deck que acompanha em ordem e conteúdo a aula / isso é gate-hard, essas perguntas e planejamento / quero fidelidade sempre ao conteúdo da aula / um erro recorrente que tem ocorrido: pegar uma coisa clínica da aula que está para exemplificar um processo e transformar isso como carro-chefe do deck ou dar excessiva importância / isso não pode ocorrer: é essencial saber que o deck deve seguir o que foi dado da aula de forma pensada, sabendo que estou no ciclo básico, e não ficar pondo coisa específica da doença do anking no deck / é mais importante dar o básico, depois os exemplos, como é feito na aula / isso é gate- hard também / é essencial esse pensamento a partir do slide + outros materiais: do que é a aula, onde ela se encaixa no todo, o que deve ser lembrado, o que deve ser ensinado… / o deck segue o slide e não o deck é um coisa similar a uma aula / pode tirar limite de autoral, mas prioridade sempre por buscar cards no referências externas (gate-hard: depois que garantir que não há no referências externas, pode gerar autoral para aquilo) / apaguei os decks para refazermos / [...] isso tudo é importante que siga como algo duradouro toda vez que fizermos um deck, garante isso / não vai demais para o outro lado tb, de deixar tudo rígido”. Respostas no chat (57): videoaula .mp4 dispensada; abertura histórica só no que define vírus (1–3 cards, nomes e datas no verso); exemplo de cada estrutura depois do princípio, card só quando a aula pede reconhecer; depois da 57, “segue fazendo os decks da uc03 que não tem deck-aula ainda”. **Aplicação:** `compreensao-aula.json` (molde em `nebli/molde/`) escrito depois de ler todo o material e antes da busca: o que a aula ensina, onde se encaixa, o que lembrar e, bloco a bloco das lâminas, o que o professor ensina e o papel do bloco (motivação, princípio, exemplo, resumo, repetição); gate duro `compreensao_aula` (todo card cai num bloco, bloco de princípio/exemplo tem card ou motivo, exemplo depois do princípio e não mais numeroso sem motivo) e gate duro `fidelidade_ao_slide` na revisão final (cada bloco conferido contra os cards vivos). `PIPELINE_VERSAO = 5`: teto de autoral removido; vale a prova de lacuna por autoral em AnKing e em todas as Referências Externas. Sem quotas novas.

- **F-20261022-CLAUDE-07 — o pipeline da 57 vira o pipeline fixo de geração de deck.** Literal: “gostei / deixa isso fixo como pipeline de geração de de deck, daí quando formos mudar algo, mudamos um pipeline já estruturado / deixa na memória ,no claude.md ... em tudo fixo esse pipeline / já roda o de multiplicação e antivirais”. **Aplicação:** `EXECUCAO-DECK-AULA.md` reescrito como PIPELINE DE GERAÇÃO DE DECK v5 (etapas E0–E8 com entrada, saída e gate; seção “Como mudar o pipeline”; histórico de versões; versão anterior em `arquivo/2026-10-22-pipeline-v5/`); CLAUDE.md, MEMORY, `/deck-aula` e memória pessoal apontam para ele.

- **F-20261022-CLAUDE-08 — 58 rasa: faltaram processos, autorais fracos; não é para estourar em cards.** Literal: “não gostei, sinto que ficou raso, faltou coisa, autorais de baixa qualidade / isso não significa que deva esoturar em quantidade de cards / entenda o que deu ruim, o que podemos melhorar, porque não cobriu bem vários processos e refaz. depois me dá um relatório / sinto que vc nn entendeu bem o que era a aula: vendo a transcrição + prova + bibliografia de novo vai ajudar”. **Diagnóstico:** compreensão no nível do título das lâminas (não do processo); blocos de família tratados como “exemplo” quando eram o conteúdo (cada um resolve um problema de replicação); nada permitia reconstruir o ciclo de cada tipo de genoma, que é o que as provas pedem; clozes em palavras genéricas (encode, toxic, DNA, protein); medo de “fármaco” cortou o mecanismo dos antivirais, que é metade da aula. **Aplicação:** pipeline v6 — E2 exige `processo` (como e por quê, ≥ 120 caracteres) em cada bloco de princípio ou exemplo e `reconstrucoes` (o que as provas pedem para reconstruir, com cards); lint duro contra cloze em palavra genérica; 58 refeita.


- **F-20261022-CLAUDE-09 — UC07: deck por aula completo, na linha da aula, AnKing + Kenhub, bandeira certa, AnKing traduzidos consertados.** Literal (22/10): “agora vamos consertar o da uc07: deixei comentários em algumas coisas / o problema maior é falta de estruturas com card, falta de cards anking, falta de cobertura da aula como um todo / se baseia na apostila e volta complementando so decks com os detalhes que faltam, para realmente cobrir bem tudo / preferência para anking + kenhub / quero que o deck seja completo e siga uma linha de raciocínio / há apostila + transcrições / por enquanto, faz deck somente para as aulas que tem transcrição. o resto deixa / analisa no cronograma também para ver o que são as aulas / no drive tem várias apostilas / quero anking + kenhub nesses decks + bandeira de forma correta + consertar os ankihubs que vieram zuados, conforme já apontei para alguns”. **Aplicação:** aulas com transcrição = 14/10 (Jácomo): 02 Medula, 03 Tronco, 04 Nervos cranianos, 05 Cerebelo. Fontes: apostila guia (Aulas 2–3), transcrições MSP2061 01–04, apostila dos veteranos, monitoria e prática da base do encéfalo. Plano por aula em seções na ordem da aula (`nebli/uc07_aula.py`): Kenhub (estrutura e texto) e AnKing traduzido primeiro, autoral só com busca registrada; o que não é da aula sai (move para a aula certa do cronograma ou é retirado, suspenso e etiquetado). Gates duros: todo termo do texto da aula com card; toda carta com bandeira; uma verde por estrutura; AnKing traduzido com figura do próprio AnKing ou figura justificada; deck inteiro na ordem do plano.

- **F-20261022-CLAUDE-10 — anatomia: nomenclatura oficial conferida; UC08 anatomia com Kenhub + AnKing, tudo do slide, perguntas e roteiro.** Literal (22/10): “gate-hard: deck de anatomia sempre checar se a nomenclatura oficial está batendo com a do deck / ok, agora roda o de anato da uc08 mantendo kenhub + anking / coloca tudo que há no material do slide + perguntas + roteiro, a menos que seja realmente uma estrutura minúscula que só tá numa foto / analisa o que é importante / coloca em ordem, é principalmente com o deck que vou aprender”. **Aplicação:** `nebli/nomenclatura.py` (com teste): o nome que o deck mostra para cada estrutura tem de ser o da aula (lâminas, roteiro, perguntas, transcrição, apostila) ou de livro brasileiro (Moore, Gray, Machado); o Kenhub não atesta; se a aula usa outra grafia conhecida da mesma estrutura, o deck mostra a da aula. Gate em `nebli/gates.py` (`nomenclatura_oficial`, decks de anatomia) e em `nebli/uc07_aula.py`; renomear regera a seta e o rótulo da figura do Kenhub. Primeira aplicação: 12 nomes corrigidos na UC07 (ex.: aqueduto cerebral, filamentos radiculares, sulco lateral anterior do bulbo, pirâmide do bulbo).

- **F-20261023-CLAUDE-01 — corrigir os comentários pendentes e pôr gate nos erros apontados; gate de consultar a referência (perguntar antes se não souber); próximo deck: 61 Patologia da infecção viral.** Literal (23/10): “faz de patologia da infecção viral (pt) / lembra de colocar gate em consultar a referência (se não souber, perguntar antes de rodar o deck) / antes, porém, corrige os comentários que há e coloca gate para os erros que mencionei”. **Aplicação:** (em andamento) 33 comentários pendentes corrigidos no lugar com `CORRIGIDO, 23, 10, 26.`; gates novos para os erros dos comentários; gate `referencia_consultada` na E1.

- **F-20261023-CLAUDE-02 — 59 com conteúdo lateral demais e pouco aprofundamento no que é a aula; gate para seguir o passo a passo de verdade; leva de revisão (negrito, custo-efetividade); exemplares analisados.** Literal (23/10): “no deck de patogênese ficou muito conteúdo lateral e faltou aprofundar no que realmente é o conteúdo da aula. ajustar isso (problema recorrente: não pensou sobre o que é a aula e nem seguiu o step by step com gates-hards, como definimos. por isso, faltou entender realmente o que era a aula, compreender o que era para aprender de verdade (conferir slide pensando: o que essa aula ensina?). já definimos como isso deve ser feito em outra sessão, tá na memória. coloca gate para seguir o passo a passo e fazer o planejamento e revisão de verdade, sem só fazer um deck com base no que vc acha que é a aula. ainda assim anking e referências externas como referência primeira / ajusta isso antes do deck de pt e coloca gate hard. antes de rodar pt, vamos também fazer uma leva revendo pequenos ajustes em outros cards já criados que tem os mesmos problemas, especialmente negrito, card que não tem custo-efetividade vantajoso (custo-efetividade bom: um card me ajuda a carregar algo importante, de forma compreensível, a longo prazo, entendendo e relembrando bem um processo. a maior parte dos que gostei são bons nisso, identifica) / sobre todos esses comentário, coloca especial ênfase nas próximas gerações em não repetir erros passados (gate para todos e leitura dos exemplares e anti-exemplares sempre para calibrar. mais para frente faremos um estudo sobre os exemplares para aprendermos a fazer cards melhores) / os dois principais erros tem sido: deck que não entende a aula porque a ia não seguiu o passo a passo de verdade e autorais de baixa qualidade (compreende bem o que é alta qualidade e baixa qualidade a partir dos exemplares e anti-exemplares: deixa anotado em cada exemplar uma análise sobre ele, porque é bom ou ruim, como pode funcionar pros próximos) / organiza tudo isso numa lista para fazer e faz quando terminar”. **Aplicação:** lista em `flashcards/projeto/LISTA-2026-10-23.md`.

- **F-20261023-CLAUDE-03 — um guia só: GUIA_CARDS.md com exemplares, anti-exemplares e análise; antes, depois e todos os comentários.** Literal: “deixa os três .md: exemplares, anti-exemplares e análise num .md só chamado GUIA_CARDS.md, assim toda vez tem que ler e vai guiar a geração de cards conforme o que já falei / tem que ter: o card antes, o card depois e o meu comentário todas as vzes (se eu tiver posto comentário 4 vezes coloca o processo inteiro de ajustarmos)”. **Aplicação:** `nebli.exemplares` gera `flashcards/projeto/GUIA_CARDS.md` (exemplares com análise; anti-exemplares com o card antes, cada rodada de comentário com o card daquela vez, o card depois e a análise); análises em `exemplares_analise.py`; gate `exemplares_lidos` lê o sha do guia e reprova item sem análise; os dois .md antigos foram para `arquivo/2026-10-23-guia-cards/`.


- **F-20261023-CLAUDE-04 — autoral só nasce de uma motivação (necessidade de manter um conceito a longo prazo); qualidade rigorosa; refazer os três de Biomol, começando pelo de RNA.** Literal (23/10): “autorais ainda estão fracos, vários / a sequência de cada deck, quando há mts autorais, tem sofrido / decks de biomol são exemplo / há cards avulsos. suspendi boa parte do deck por serem card ruins, que não me ajudam a gravar os mecanismos da aula a longo prazo / queria consertar isso: que cada autoral tivesse uma motivação para existir (a ordem é: identificação de motivação para existência de um card autoral → criação do card → garantia que está nos padrões e com bom custo-efetividade). (ISSO TEM QUE VIRAR GATE-HARD, não termina sm) / a necessidade de manter um conceito a longo prazo gera o autoral, o autoral não é justificado depois de feito (ISSO É GATE-HARD TAMBÉM) / também a análise de qualidade do autoral deve ser rigorosa, passando por gate de escrita, didática, indução e quantidade de conteúdo. ele tem que realmente ser útil a longo prazo e encaixar no deck (ISSO É GATE-HARD TAMBÉM) (todo card, na realidade, vem de uma demanda da aula, mas no anking há mais flexibilidade, SEM SAIR DO ESCOPO DA AULA ou NÃO ENTENDER DO QUE A AULA SE TRATA, CLARO) / analisa os decks, o que suspendi, para compreender o que estou dizendo. ficaram decks fraquíssimos / o claude tem que ser proativo e, seguindo o passo a passo, identificar, definir e cumprir no deck o que realmente preciso seguir de conteúdo / isso para os três de biomol / refaz os de biomol, começando pelo de RNA e implementa essas mudanças no pipeline” e “GOstei mt do deck de patologia novo!!!!!!”. **Análise dos suspensos (46 e 52):** Davi suspendeu moldura genérica sem mecanismo (mesmo genoma, níveis de controle, regulação na iniciação, dezenas de fatores), nomes soltos de uma cadeia picada em vários cards (TFIID, TFIIB, BRE, cauda), detalhe de experimento (Gal4/UAS, LexA, Pho4, geleia real, gêmeos, iPS), número ou definição isolada (80% CpG, HAT/HDAC como definição, constitutiva × facultativa, HP1, bromodomínio) e repetidos; manteve o que carrega mecanismo com consequência e se encaixa na história (acetilação abre, inibidor de HDAC, metiltransferase de manutenção, repressor recruta HDAC, domínios do ativador, FOXO1 com desfecho). **Aplicação:** pipeline v8 — `motivacoes.json` na E3 (congelado pelo `nebli.etapa`), cada autoral aponta para uma motivação congelada; toda motivação é atendida no deck (AnKing ou autoral); `qualidade-autorais.json` com escrita, didática, indução, quantidade de conteúdo, longo prazo e encaixe, mais checagens mecânicas; suspensos de Davi entram no GUIA_CARDS. A 61 nova é o modelo positivo.

- **F-20261023-CLAUDE-05 — verso do autoral melhor, sem travessão; organizador com todos os clozes no mesmo índice.** Literal (23/10): “gostei, só sinto que os comentários do verso ainda não vem tão bons / tira o travessão dos comentários também, não tem porquê / tem como pôr mais clozes por autoral organizador (1 1 1 ao invés de 1 2 3) / arruma isso e continua no que estava fazendo, ficou bom”. **Aplicação:** (1) lint v8 `check_v8`: o Extra do autoral não leva “—”, “–” nem tópico com “- ”; escreve-se em frases curtas, uma por linha, com o porquê, a consequência ou um gancho (analogia, prova, aula vizinha) que a frente não tem; (2) gate `inducao_clozes` v8: organizador com todos os clozes no índice 1, com a 1ª letra de dica em cada lacuna, em vez de c1, c2, c3; (3) refeitos o verso e o organizador da 54, e tirados travessão e índices das 59 e 61 por delta (nota já estudada fica como está).
# F-20261024-CODEX-01 — comentários primeiro, correção por família, mega add-on e zoom

Literal de Davi: “faz um plano para eu conseguir upar tudo dos add-ons que usamos num mega add-on de forma fácil para alguém só baixar do git ou ela usar um código / mínimo de trabalho possível / pesquisa no git e no reddit como fazer / também ajusta todos os comentários com mt qualidade, anota os erros e arruma os cards similares que tem o mesmo tipo de problema, para termos um deck de alto nível / faz primiero esse segundo pedido com qualidade / estou usando mt o anki, não fica mexendo / também adiciona no add-on para eu mudar o zoom do anki com ctrl + ou ctrl -”.

Aplicação: comentários acionáveis serão agrupados por família, corrigidos junto dos similares e gravados numa única janela curta por `nebli.decks.escrita()`, excluindo nota em tela e irmãos, sem sync. `Ctrl +` e `Ctrl -` passam a controlar o zoom da revisão no add-on consolidável. Depois da correção, pesquisa GitHub + Reddit fundamentará um plano de instalação do conjunto de add-ons com o menor atrito possível.

# F-20261024-CODEX-02 — comentários novos, revisão dos similares, Tabs profundos e autorais AnKing-like

Literal de Davi: “olha os novos, ajeita tudo, deixa guardado nos exemplares, faz a análise para o tipo de erro que está acontecendo, corrige os outros cards do mesmo deck que tem o mesmo defeito ou que vc vê que pode melhorar e aplica / já regera o tab para cada uma das modificações / também sinto que os tabs ficaram pouco aprofundados / o principal erro dos autorais é não serem anking like”.

Aplicação: a unidade de correção é a família no deck, não só a nota comentada. Todo autoral dos decks atingidos será revisto contra o gesto AnKing (contexto discriminante, alvo atômico, indução única, linguagem natural e Extra que aprofunda sem repetir); os erros e versões ruins vão para ANTI-EXEMPLARES, as boas e corrigidas para EXEMPLARES. Toda nota modificada invalida e regenera todos os seus Tabs, com terceiro parágrafo mais aprofundado e mecanismo/relação além da resposta. Escrita em uma única janela curta, sem sync e excluindo a nota em tela e irmãos.


## F-20261025-CODEX-02 — calibração, revisor e correção ampla

Fala literal de Davi:

> 1 C, fica bem melhor
> 2 A
> 3 C
> 4 C
> 5 C
> 6 B, a c facilita demais
> 7 B, mas os organizadores tem variado em qualidade, observa nos próprios cards que marquei e fiz
> 8 A
> 9 C, no geral; para esse caso específico seria A, porque explica mais informações
> 10 B, depois A
> 11 B
> 12 tudo isso
> 13 B e C. às vezes A (isso é bem importante de resolver, mas não sei como)
> 14 não entendi a pergunta e nem sei a respsota. acho que essa pergunta é ruim, porque não é clara
> 15 B e C
> 16 A
> 17 A, no geral. excesso de informação só me faz não olhar a imagem
> 18 A
> 19 D
> 20 A e C
>
> faz um estudo de tudo que já deixei de feedback no anki + meus dados sobre os cards, para compreender como fazer bons cards
> aprende também com as melhoras que fiz nos cards
> monta um agente que avalia o card autoral para ver se tá com a qualidade que quero (faz teste cego para treiná-lo e calibrá-lo). assim, ele pode entrar no pipelien como revisor dos autorais todos, para subir o nível de qualidade deles
> estamos melhorando os autorais, mas lembra que anking e referências externas são PRIORIDADE SUPREMA (GATE HARD DISSO É ESSENCIAL, SEMPRE CONFERIR ESSES DECKS COM AMPLITUDE)
> também deixei vários comentários no anki para serem corrigidos. corrige o que deixei + todos os cards com o mesmo defeito, faz uma busca ampla
> deixa evidente nos exemplares, anti-exemplares e comentários sobre eles o que está funcionado e o que não está
> pode fazer uma organização na memória conflitante para parar de ser conflitante
> não fica mexendo no anki, porque estou usando
> mexe só uma vez, no final
>
> com tudo isso, depois termina o que estávamso fazendo para realmente suprir os defeitos que conversamos no início

Aplicação em andamento, sem declarar correções vivas antes de readback. Q14 não é decisão; corrigido pelo executor não equivale a aprovado por Davi. Memória §1/5/6/7/10 e pipeline v9. Pesquisa distingue estudos, relatos e material de implementação; calibração do agente ajusta rubrica, não pesos de modelo.


## F-20261026-CODEX-01 — comentários novos durante a revisão

Falas literais do campo NEBLI_Comentario, com histórico preservado; corte de coleta em 26/10. Não indicam aplicação concluída.

### note 1791625429033
TEM UM CARD PARA IL2 E UM PARA IL12 QUE FICAM SE CONFUNDIDO, ALTERA OS DOIS PARA FAZEREM MAIS SENTIDO<br><br>OS CARDS AUTORAIS PODEM IR MAIS PROFUNDOS TAMBÉM

### note 1791625431383
MELHOREI O CARD

### note 1791625435907
poderia ser um card que explica mais<br>CORRIGIDO, 23, 10, 26.<br><br>card obviamente dá a resopsta nela mesma<br>ficou mal escrito<br>tirar esses travessões de todos os comentários e deixra eles diretos<br>CORRIGIDO, 24, 10, 26.<br>cloze mt grande<br><br>card mal escrito

### note 1791628675198
COMENTÁRIO PODE AGREGAR ALGO SOBRE A DOENÇA REALMENTE

### note 1791629587148
tem que ter um card detalhado com toda a sequeência do que tem numa cél b e o que não tem, para aposentar esse tanto de card avulso sobre isso

### note 1791629593971
FOTO<br>CORRIGIDO, 22, 10, 26.<br><br>falta mencionar a diferença de folículo e germinal center

### note 1792487516279
FALTA QUE ESSE CARD TENHA MAIS DETALHES DE CADA TIPO, PODE REALMENTE SER DIFERENTE + FALTA COMENTÁRIO QUE AGREGUE

### note 1792659587475
NEGRITO<br>pode aprofundar e melhorar escrita<br><br>gate-hard: cada autoral tem que ser inspirado num exemplar específico, para tentar sair como modelo, mas mudando o conteúdo<br>gate-hard: cada autoral deve ser revisto no fim para boa escrita, cloze no local adequado, aprofundamento grande e negrito<br>CORRIGIDO, 23, 10, 26.<br><br>CARD mal escrito<br>imagem pequena, arruma toda as imagens desse tamanho<br>tá faltando renderizar o card após fazê-lo<br><br>aumentar imagem

### note 1792659588301
melhorei o negrito<br>imagem

### note 1792659591802
IMAGEM<br>CORRIGIDO, 24, 10, 26.<br><br>aumenta as imagens e dá um espaço entre comentário e imagem

### note 1792659592051
imagem<br>CORRIGIDO, 23, 10, 26.<br><br>imagens podem aumentar<br>CORRIGIDO, 24, 10, 26.<br><br>ESSE DECK DE EMBRIO DO INTESTINO E ESTÔMAGO TÁ TOP!!!

### note 1792659592302
IMAGEM

### note 1792659597673
IMAGEM<br>CORRIGIDO, 23, 10, 26.<br><br>imagem pequena<br>CORRIGIDO, 24, 10, 26.<br><br>imagem tem que aumentar e ter espaço

### note 1792659600805
imagem

### note 1792659606977
ficou mt simples e bobo<br>o que esse card quer ensinar

### note 1792695034865
imagem


## F-20261026-CODEX-02 — correção por família e exemplares comentados

Literal de Davi: “arruma os comentários que tem no anki seguimos o que já conversamos: tudo vira exemplar comentado e cards similares também são corrigidos + gate para aquilo que for mensurável”.

Aplicação: reconciliar propostas anteriores com a coleção viva, analisar cada feedback e os similares; registrar antes/depois e a razão da correção sem confundir proposta com aprovação. Gate duro para propriedades objetivamente verificáveis; julgamento pedagógico continua por leitura.

## F-20261027-CODEX-01 — pipeline de correção e elogios

Fala literal de Davi:

> revisa, corrige, corrige os cards que tiverem o mesmo erro, coloca no exemplares e anti-exemplares (gostei vira exemplar, com elogio) também
> já deixa na memória isso como pipeline de correção de cards
> já aprende para não ter os mesmos erros

Aplicação: MEMORY §10 e E0 exigem consulta dos comentários/X, busca e correção de similares, registro do antes/depois e aprendizado antes do próximo deck. O `GUIA_CARDS.md` passa a mostrar explicitamente “gostei” nos 75 exemplares vivos marcados com X; outros quatro X históricos ficam identificados, sem inventar análise para cards ausentes. Na consulta de 27/10 após este pedido, zero comentários novos desde a coleta das 08h48; o lote anterior de 14 notas já tinha readback sem divergências.

## F-20261028-CLAUDE-01 — embriologia do digestório é a referência; verso dos autorais com profundidade

Fala literal de Davi:

> deck de embrio do digestório é referência, ficou ótimo!!!!!!
> faltou só falar um pouquinho de hormônios
> faltou ajustar algumas imagens e uns engritos também, mas isso vamos ajustando aos poucos
> estuda o deck e entende o que deu certo, para guardarmos para as próximas
> pode aprofundar mais nos autorais, em especial no verso. isso digo para todos os decks. não é sobre tamanho, mas sobre profundidade
> não muda no anki ainda, só deixa pronto para gerarmos depois os próximos decks

Aplicação: referência = `NEBLI::UC08::P2::Biologia Celular::Embriologia do digestório, fígado e pâncreas` (corrida `deck-aula-uc08-bc10-figado-pancreas-embriologia-2026-10-21`). Funcionou: ordem da aula, cadeia causal entre cards (rotação do estômago → fígado/baço → bolsa omental), porquê em duas camadas (herniação do intestino médio porque o abdome é pequeno e o fígado é grande; fígado grande porque é hematopoético), verso que liga ao adulto (vago esquerdo anterior; septo transverso → tendão central e área nua), figura real do Langman. Lacuna: hormônios das ilhotas. Nenhuma alteração no Anki.

## F-20261028-CLAUDE-02 — revisor aprova 90%; economia de tokens sem sair do pipeline

Fala literal de Davi (28/10, depois do deck 60):

> deixa o que foi aprendido na memória de forma exemplificada, para ficar mais fácil nas próximas
> sinto que foi gasto mts tokens, ainda que a qualidade tenha ficado ótima
> foi basicamente 10% do limite semanal para um só deck, acho que é viável diminuir isso, de alguma maneira, mas sem sair do pipeline
> coloca que o revisor tem que aprovar 90%. então instala e pronto, fechamos

Aplicação: gate `revisor_autorais.verificar` exige ≥ 90% dos autorais aprovados (`MIN_APROVACAO`); os demais ficam com problema acionável e o executor os julga em `revisao-executor-autorais.json`. Economia: gravar `fontes` (trecho + localizador) em todo `au()`, um script único para os arquivos de evidência, um só ciclo de revisor e não editar mapa/compreensão depois de preparar o pacote (o hash inclui esses arquivos). Lições com antes/depois na memória pessoal (`nebli-licoes-deck-60-e-economia-de-tokens`).

## F-20261029-CLAUDE-01 — ler o guia inteiro; guia em três arquivos; deck da FC03 incompleto

Fala literal de Davi (29/10):

> leia sempre o guia cards inteiro, é das coisas mais importantes
> depois vamos agrupar os exemplares para o guia ficar melhor, sem repetição e guiando mais diretamente
> sinto que faltou buscar anking e que ficou incompleto o deck
> pode colocar no anki: quando for assim, coloca no anki e se eu quiser trocar peço, para economizar token de ter que pedir para vc continuar
> seguinte, você tá preguiçoso / vamos arrumar o guia cards e revisar o deck, porque faltou coisa / você não vestiu a camisa, poderia ter trabalhado melhor / O deck ainda não está bom, o guia cards pode melhorar (transforma em 3 arquivos mais direcionados diretamente para o que quero)

Aplicação: `GUIA-1-REGRAS.md` (regras com a fala literal e exemplo real), `GUIA-2-EXEMPLARES.md` (modelos por padrão) e `GUIA-3-ANTI.md` (erros por família, antes → depois), escritos a partir das 418 falas únicas de `comentarios-cards.jsonl` e dos X. Gate `exemplares_lidos` (v9): sha256 de cada um dos três + aprendizados por guia. Quando só o julgamento do revisor reprova, instalar e Davi pede a troca.

## F-20261029-CLAUDE-02 — cobertura da aula vem antes do teto de 30%; gravar os erros

Fala literal de Davi (29/10, depois da entrega da FC03):

> grava para não ter os mesmos erros e avalia se a aula toda tá coberta, que é mais importante que o teto de 30%

Aplicação: MEMORY §5 (0), EXECUCAO, AGENTS e GUIA-1 reescritos: o teto (20%, 30% com exceção) nunca corta conteúdo; ordem = nova busca com sinônimos em todos os acervos → organizador → autoral, acima de 30% se preciso. Gate `autoral = X% dos cards` (v9) aceita acima de 30% com `AUTORAL_EXCECAO` ≥ 80 caracteres e todo autoral ligado a item do mapa. Erros gravados: busca curta, corte de conteúdo pelo teto, repetição (três cards de estudo cruzado), parar antes da E8.

## F-20261029-CLAUDE-03 — 61 virou deck de hepatite; deck completo DA AULA; leitura obrigatória ampliada como gate duro

Fala literal de Davi (29/10), feedback da sessão anterior sobre a 61 Patologia da infecção viral:

> VIROU UM DECK DE HEPATITE, MAS ISSO ERA SÓ PARA ILUSRTAR
> AJUSTA O DECK INTEIRO PARA DEIXAR DE SER DE HEPATITE E VIRAR REALMENTE DE PATOLOGIA DA INFECÇÃO VIRAL
> O COMEÇO DA AULA É MAIS IMPORTANTE
> decks não tem entendido o que é realmente a aula, patologia e patogênese da infecção viral são exemplos

E nesta sessão:

> vc também não tem entendido bem o que quero: quero que vc faça um deck completo DA AULA, sem torcar de conteúdo. para isso, precisa entender bem a aula antes, por isso o pipeline todo criado, porém muitas vezes vc nn entende
> entenda o que quero e ajusta isso, tambêm coloca como gate-hard ler os exemplares, anti-exemplares e mais coisas que tiver nos arquivos e forem importantes para o padrão de qualidade alta

Diagnóstico: na 61 v2 (23/10) as lâminas 14–29, que o professor intitula "A combinação de tudo… o exemplo da hepatite", foram marcadas como `principio` em `compreensao-aula.json`; por isso o gate "exemplo ≤ princípio" nunca disparou e metade dos cards saiu com hepatite B na frente. A lição do deck 60 ("reclassificar os vírus do estudo dirigido como princípio") foi generalizada errado. Os GUIAS 1–3 só ensinam o card, nenhum arquivo ensinava o deck.

Aplicação: pipeline v10. (1) `GUIA-4-AULA.md`: compreensão da aula com exemplares e anti-exemplares de deck inteiro. (2) Gate `exemplo_da_aula` + `nebli.etapa E2` recusa: lâmina rotulada como exemplo pelo slide é papel `exemplo` (saída só com trecho literal da transcrição); cada card de bloco de exemplo declara o princípio geral que carrega (`principios_ilustrados`); blocos de princípio com mais cards que os de exemplo. (3) Leitura obrigatória v10 (`LEITURA_OBRIGATORIA`): GUIA-1 a 4, MEMORY, EXECUCAO-DECK-AULA, rubrica do revisor e CALIBRACAO-QUALIDADE inteiros (sha256 + aprendizados) e FEEDBACKS até a mais recente; `nebli.etapa E0` recusa sem isso. Testes em `nebli/tests/test_gates.py`. (4) 61 refeita no v10.

## F-20261029-CLAUDE-04 — deck-prova de Farmacologia independente das aulas; principalmente AnKing; cobrir tudo e um pouco mais

Falas literais de Davi (29/10):

> monta um plano para fazermos um deck-prova de farmáco independente das minhas aulas, mas cobrindo tudo da apostila e tudo dos materiais extras
> quero descartar o que já temos, tá ruim

> ótimo
> vou querer principalmente anking
> também quero que seja realmente cobridno tudo e um pouco mais

> registra o plano com mais detalhe para seguir essas duas especificações
> planeja bem como irá fazer

> pode usar lâmina de vez em quando e pode suspsneder e marcar

Diagnóstico: os decks-aula da UC19 (FA01 Introdução, FC02, FC03; 258 cards, 112 autorais) ficaram ruins para a prova; Davi quer um deck único organizado pelo assunto da prova, com base na apostila e nos materiais extras, não nas lâminas.

Aplicação: [PLANO-DECK-PROVA-UC19-2026-10-29](PLANO-DECK-PROVA-UC19-2026-10-29.md). Pipeline v11 com modo prova: base da prova (excertos literais da apostila e dos extras, em ordem de assunto) no lugar das lâminas, para os gates de compreensão, ordem e fidelidade valerem; gate duro `deck_prova` — `matriz-prova.json` 100% (todo item de objetivos, apostila, De Nucci, resumo e toda questão com card ou `fora` com motivo de lista fechada), todas as notas das seções AnKing de farmacologia geral decididas (entra, ou `duplica`/`clinico-especifico`/`autonomico`/`toxicologia-especifica`) — o "um pouco mais" —, autoral ≤ 20% sem exceção (acima disso, perguntar a Davi), uso de lâmina só com motivo. Deck antigo suspenso e marcado `NEBLI::retirado::deck-prova` por lote, com backup, sem apagar; decks-aula futuros da UC19 não são feitos.

## F-20261030-CLAUDE-01 — deck-prova: cobertura ampla do AnKing e do Step, além da prova

Fala literal de Davi (30/10), ao autorizar o lote 2 do deck-prova UC19:

> vai
> garante sempre cobertura ampla e que vc esteja cobrindo bem as coisas do anking e step + as coisas da prova

Diagnóstico: o lote 1 cobriu 100% da matriz da prova, mas a regra de exclusão permitia tirar nota HY do AnKing por `clinico-especifico` ou `outra-uc` sem distinguir o que o Step cobra no assunto. "Cobertura ampla" pede que o núcleo Step (HY 1–2) das seções do assunto entre sempre.

Aplicação: gate `deck_prova` (modo prova): nota AnKing HY 1–2 das seções da prova só fica fora por `duplica <nid no deck>` ou `lote-N` (vai noutro lote); `autonomico`, `clinico-especifico`, `toxicologia-especifica` e `outra-uc` valem só para HY 3–5. A busca de cada lote lê as seções do First Aid, B&B, Bootcamp, Sketchy, Physeo, Pixorize, OME e Ninja Nerd do assunto e as de AnKing-MCAT/Ankisthesia. Teste em `nebli/tests/test_gates.py`.

## F-20261030-CLAUDE-02 — interações de CYP450: um só organizador amplo, com a lista completa

Fala literal de Davi, no campo NEBLI_Comentario do card 1792624477502 (deck Farmacocinética I; primeira parte em 27/10, ainda pendente a segunda), lida em 30/10 ao montar o lote 2 do deck-prova UC19:

> card de CYP450 inibição e estímulo tem que virar um só organizador e suspender os outros
> um só amplo
>
> NEGRITO RUIM + FALTA AINDA OUTROS EXEMPLOS
>
> lista tem que ter tudo, se não atrapalha

Diagnóstico: o organizador de 27/10 listava só três indutores e dois inibidores, com negrito nos rótulos; o AnKing tem um card por fármaco ("X is an inducer of CYP450"), e a regra do Step (F-20261030-CLAUDE-01) traria todos de volta, contra o pedido.

Aplicação: o organizador vivo foi reescrito com todos os indutores e inibidores do AnKing das seções de farmacocinética, com negrito só no título, e o comentário foi marcado "CORRIGIDO, 30, 10, 26.". Os cards soltos "X induz/inibe CYP" saem por `duplica 1792624477502` (a regra do Step aceita `duplica`). Ficam os cards que dizem mais do que isso (rifampicina no HIV, ritonavir o mais potente, azitromicina não inibe, fenitoína e osteopenia). Gate `deck_prova`: card de acervo cuja frente só diz que um fármaco induz ou inibe o CYP450 não entra quando o deck tem o organizador de CYP.

**Atualização 31/10 (mesmo card, rodada 4):** depois da reescrita com a lista completa, Davi comentou literalmente:

> VOLTAR PRO QUE ERA ANTES

Junto com F-20261031-CLAUDE-01 ("não me dar lista de farmaco para decorar sem compreender"), a lista exaustiva fica revertida: o organizador volta à versão curta anterior (exemplos comuns de indutores e inibidores), e o "lista tem que ter tudo" deixa de valer. Continua valendo o organizador único (os cards soltos "X induz/inibe CYP" seguem fora por `duplica`, e o gate continua).

## F-20261031-CLAUDE-01 — deck-prova: princípio no deck principal, fármacos específicos em subdecks; ensinar, não listar

Fala literal de Davi (31/10), durante o lote 3 do deck-prova UC19:

> no final vamos separar o que for funcionamento geral e farmacologia do que é efeito de drogas específicas, vamos gerar um deck, com subdecks para os cards de drogas específicas que foram se metendo no meio
> no fundo, cada deck deve ensinar o conteúdo, não me dar lista de farmaco para decorar sem compreender

Diagnóstico: a regra do Step (F-20261030-CLAUDE-01) trouxe para os lotes 1 e 2 muitos cards AnKing de fármaco específico (antivirais, anticonvulsivantes, antineoplásicos, anestésicos) misturados aos de princípio; o deck passa a parecer lista de fármacos em vez de ensinar a farmacologia geral.

Aplicação: (1) no fim do deck-prova UC19 (depois do lote 3), cada lote ganha subdeck "Fármacos específicos" para os cards cujo alvo é um fármaco particular e não o princípio; o deck principal fica com o funcionamento geral, na ordem da base; (2) card de fármaco específico só entra quando ilustra um princípio do deck, e o verso diz qual princípio; lista de fármacos sem o porquê não entra como alvo; (3) gate no modo prova: todo card em subdeck de fármaco específico liga a um item do mapa com princípio, e o deck principal não tem card cujo alvo seja só o nome de um fármaco.

## F-20261031-CLAUDE-02 — Caps Lock + 9 suspende com um só toque, mesmo no card verde

Fala literal de Davi (31/10):

> TÔ TENDO QUE PRESSIONAR CAPS + 9 2x, quero que seja só uma
> tá duplicando opr ser verde

Diagnóstico: a confirmação de dois toques para card verde (F-20261003-CLAUDE-15, "para suspender verde quero clicar 2x no caps lock") também era aplicada ao Caps Lock + 9, que já é uma combinação deliberada.

Aplicação: `nebli_atalhos` — Caps Lock + 9 suspende na hora, inclusive card verde; Caps Lock sozinho no verde continua pedindo dois toques. Copiado para `addons21/nebli_atalhos` (diferença conferida: só esta mudança); vale depois de reiniciar o Anki.

## F-20261031-CLAUDE-03 — estudar tudo, grande resumo como fonte, menos cards "away", cards pedidos

Fala literal de Davi (31/10), colada no chat:

> quero que no estudar tudo eu poss a fazer todos os cards não suspensos do deck e quando eu exclua o deck gerado artificialmente seja recalculado o FSRS para a próxima repetição ideal daquele card
> é para poder introduzir cards novos, mas também revisar antigos
> no geral vou fazer isso para crammar pré-prova, mas daí é bom que já adianto uns cards que faria no futuro
>
> o grande resumo da matéria x é uma boa fonte de conteúdo e organização da progressão do deck, porque está tudo bem dividido
>
> também é essencial que pare de ter quantos cards que vou ter que suspendere, porque ficaram mt away
> o planejamento do deck tem que ser melhor, também a justificativa de cada card como etapa algo do pipeline
>
> fazer card de:
> onde está a cél tronco gástrica e  como é a diferenciação
> EECs →
> L-cells: Produce GLP-1 and PYY to slow digestion and promote fullness.
> I-cells: Produce CCK to trigger bile and enzyme release for fat breakdown.
> K-cells: Produce GIP to stimulate insulin secretion.
> Enterochromaffin cells: Produce serotonin to influence gut movements.
> A-cells: Produce ghrelin to stimulate hunger.
> histoplasmose x cryptococcose x paracoccodioidomicose. card integrador

E em seguida: "roda isso tudo e aplica o deck no anki".

Aplicação:
- **Estudar tudo:** o filtrado de estudo já reúne os não suspensos do ramo, reagenda pelo FSRS a cada resposta (revisão adiantada conta como adiantada) e recalcula a memória dos respondidos; ao apagar o filtrado os cards voltam com a próxima repetição calculada. Acrescentado: cards enterrados do ramo são desenterrados antes de montar o filtrado (antes ficavam de fora), e ao apagar um filtrado de estudo a memória FSRS dos cards que passaram por ele é recalculada na hora.
- **Grande resumo da matéria:** fonte de conteúdo e de ordem/progressão na E1/E2 de cada deck quando existir para a UC (localizar no Drive e declarar em fontes-decl).
- **Menos cards "away":** card de fármaco/doença/detalhe que não ensina o princípio da aula não entra (F-20261031-CLAUDE-01 generalizada a todas as UCs); cada card carrega no plano a justificativa (item do mapa + fonte), e o planejamento (E3) é a etapa que decide o que entra.
- **Cards pedidos:** célula-tronco gástrica (istmo) e diferenciação; organizador das EECs com o hormônio e a função; card integrador das três micoses sistêmicas.

Estado (31/10, Claude): `nebli/anki_addon.py` › `study_deck` desenterra os cards do ramo antes de montar o filtrado (recarrega sozinho no add-on nebli_decks quando o arquivo muda). Cards pedidos instalados por correção pontual: BT03 1793476863707 (célula-tronco no istmo e diferenciação) e 1793476864207 (organizador das EECs; ghrelina em células X/A-like, que no roedor se chamam A), MB50 1793476864632 (integrador histoplasmose × PCM × criptococose pela levedura no tecido). As aulas antigas não passam nos gates de fontes posteriores; por isso não houve delta.

## F-20261031-CLAUDE-04 — análise geral: custo-efetividade baixo, deck não guia para a aula

Fala literal de Davi (31/10):

> quero que vc analise todo o feedback que já deixei em comentários no anki + o que já suspendi e faça uma análise sobre os principais problemas que estamos tendo hoje
> sinto que há um custo-efetividade baixo, que não me guia para realmente aquilo da aula
> faz uma análise geral e me diz o que há de ruim com o pipeline e como melhorá-lo de forma realista

Aplicação: análise em [ANALISE-CUSTO-EFETIVIDADE-2026-10-31.md](ANALISE-CUSTO-EFETIVIDADE-2026-10-31.md) (772 falas únicas de comentário, 2.137 cartas estudadas, 478 suspensas após estudo fora de decks suspensos inteiros). Propostas aguardam a decisão de Davi antes de virar regra.

## F-20261031-CLAUDE-05 — plano para os principais problemas

Fala literal de Davi (31/10):

> me dá um plano para ajeitar os principais problemas e que mais tive problema, para seguirmos mais o que quero
> seja proativo, entenda o que preciso para estudar e me ajuda a chegar lá

Aplicação: [PLANO-CUSTO-EFETIVIDADE-2026-10-31.md](PLANO-CUSTO-EFETIVIDADE-2026-10-31.md), a partir da análise F-20261031-CLAUDE-04.

## F-20261101-CLAUDE-01 — respostas de Davi sobre o pipeline que ele quer

Davi rejeitou o plano F-20261031-CLAUDE-05 ("não gostei dessas ideias / quero deixar mais como quero / monta perguntas ... para termos um pipeline mais adequado, entendendo o que quero"). Respostas literais (01/11):

- Deck que vale a pena: "Entendo a aula, AnKing/Step junto, Poucos e fortes, sinto que levar esses cards para a vida vão me agregar".
- O que mais faz suspender/comentar: "Não ensina, Imagem ruim".
- Participação: "Só no fim" (eu faço o deck inteiro, instalo e ele comenta no Anki).
- Autoral: "lacuna e fio da aula, poucos, mas muito bons".
- AnKing que a aula não ensinou: "Entra se ensina" (se ajuda a entender o princípio da aula, independente do HY).
- Card para a vida: "Mecanismo, Comparação, Base clínica, Fato-chave".
- Imagem: "Sempre que visual" (todo conceito visual leva figura, mesmo que precise procurar muito).
- Decks atuais: "Deixo como está" (ele suspende e comenta; eu corrijo pelos comentários).

Aplicação: MEMORY regra 6 e regra do autoral reescritas no lugar; PLANO-CUSTO-EFETIVIDADE substituído; propostas de orçamento rígido, piloto, rosa proibido e enxugamento dos decks atuais descartadas.

## F-20261101-CODEX-01 — envelope e modo de saída na aula correta

Comentário literal da nota 1792677739602:

> falta um card sobre relação de modo de visão x envelope ou não
> tipo:
> sem envelope = lise

Aplicação: o organizador 1792695055212 já foi corrigido para vírus nus geralmente saírem por lise e envelopados adquirirem envelope por brotamento. Seu irmão c1 foi movido para a aula 57, que mostra brotamento na lâmina 68; c2 sobre sincícios ficou na aula 58. IDs, histórico, agendamento e bandeiras conferidos. O comentário foi marcado `CORRIGIDO, 01, 11, 26.` e seu Tab refeito. Regra de posição de irmãos reescrita no MEMORY §3; `nebli.correcoes_vigentes` bloqueia reaplicação que reuniria os irmãos em um único deck.

## F-20261101-CLAUDE-02 — tudo como gate, com agente verificador por casos que deram certo

Fala literal de Davi (01/11), sobre F-20261101-CLAUDE-01 e o ajuste do gate "todo AnKing entra":

> isso
> e deixa tudo isso como gate e com um agente para verificar tudo baseado em casos que deram certo

Aplicação: pipeline v12. `nebli/casos.py` (banco `CASOS-QUE-DERAM-CERTO.json`: X, elogio literal, GUIA-2, verde estudado sem comentário), `nebli/verificador_casos.py` (gates `tipos.tsv`, imagem quando visual, sem resposta repetida, parecer do agente atual e aprovado), rubrica `config/verificador-casos.md`, E3/E7 no pipeline, molde `PIPELINE_VERSAO = 12`, testes `test_verificador_casos`.

## F-20261101-CLAUDE-03 — puxar para a aula nova o card que ele suspendeu em outro deck

Fala literal de Davi (01/11):

> nova regra:
> se tem um card de uma aula que acabamos de criar e ele já está em outro deck, mas suspenso, puxe-o para a aula nova, porque daí reavalio se vou suspendê-lo ou não
> isso é para não perdermos bons cards porque suspendi há mt tempo, quando o certo era suspender, mas quero rever agora

Aplicação: `nebli/puxar_suspensos.py`. Gate v12 (toda nota NEBLI de outra aula achada na busca por significado, com todos os cards suspensos por Davi e sem `NEBLI::retirado`, entra por sh() ou vai a EXCLUIDOS com motivo; cópia nova do mesmo AnKing no lugar da suspensa reprova). O molde `apply.py` move a nota puxada para o deck novo, dessuspende e marca `NEBLI::reavaliar::<aula>` (nunca a nota em tela). Retirada do pipeline não é suspensão de Davi e não volta.

## F-20261101-CLAUDE-04 — tirar o rodapé de bandeira/comando; ler comentários em sete passos

Fala literal de Davi (01/11):

> tira a mensagem que fica lá embaixo sempre pequena dizendo o .  signifcado ba bandeira e dos comandos que deixei
> também aprende a sempre ler os comentários seguindo o seguinte passo a passo:
> ver os novos
> reavaliar cards com problemas similares
> pensar porque teve aquele problema
> pensar como não ter mais esse problema de forma definitiva, mesmo em outra conversa (no geral com gates + indicações precisas e exemplos)
> anotar nos exemplares, anti-exemplares e guia
> corrigir os cards todos com problema, seja comentário seja comando
> aplicar tudo de volta

Aplicação: (1) `anki-addon/nebli_atalhos` não mostra mais rótulo no rodapé (instalado em addons21; vale depois de reiniciar o Anki); supera os pedidos de rodapé nos comentários 1790974690103 e 1790999271207. (2) `nebli/rodada_comentarios.py`: `abrir` lista as pendências vivas (fala depois do último CORRIGIDO/VISTO, comando q/w/e/r, bandeira vermelha) e `verificar` é o gate dos sete passos. MEMORY (pipeline de correção) e GUIA-1 §9 reescritos no lugar; CLAUDE.md aponta o comando.

## F-20261101-CLAUDE-05 — NEBLI no tablet, no celular e no controle

Fala literal de Davi (01/11): "planeja como deixar tudo, desde os tabs até os comentários até uma forma de fazer o que faço no pc pelo tablet, pelo celular e pelo controlezinho de anki". Respostas: celular "Android (AnkiDroid)"; controle "deixa isso para depois"; no celular e tablet "Ler o Tab, Comentar, Bandeira e comandos, Suspender e enterrar, tudo que der no mac, com usabilidade adaptada"; no controle "Responder, Suspender e enterrar, Bandeira vermelha, Desfazer, tudo menos comentar porque não tem como".

Aplicação: [PLANO-NEBLI-MOBILE-2026-11-01.md](PLANO-NEBLI-MOBILE-2026-11-01.md), aguardando o início.

## F-20261102-CLAUDE-01 — tudo por gesto

Fala literal de Davi (02/11): "quero tudo por gesto, especialmente o que mais uso". Aplicação: mapa de gestos por frequência de uso no PLANO-NEBLI-MOBILE; card de teste F0 no deck `NEBLI Teste gestos`.

## F-20261104-CODEX-01 — comentários novos e gate do alvo

Falas literais de Davi nos cards: 1791630905957 "o coração da marcação do lado da bandeira está tampando a bandeira deixa ele um pouquinho mais à esquerda"; 1792695020938 "já tem um card disso organizador, então vou suspender esse"; 1793199677071 "tirar fonte sempre de debaixo da imagem (gate-hard) porque isso distrai"; 1793476864207 "boa ideia, mas mal escrito, não dá foco não precisa das iniciais também, entrega mt"; 1793784421465 "indução fraca, tem que induzir o mais importante".

Aplicação: GUIA-1/2/3 atualizados; o alvo essencial do organizador é conferido no verificador por casos, inicial de sigla curta e fonte visível sob figura têm bloqueio automático. Add-on do coração deslocado à esquerda no perfil local, a conferir após reinício.

## F-20261104-CODEX-02 — gate do alvo essencial

Davi: “coloca gate e integra isso no pipeline”. Aprova a pergunta sobre o que lembrar em seis meses, revisão de cada linha de organizador, busca de avulsos cobertos e verificação de recorrência nos próximos comentários. Aplicação: pipeline e molde v15; gate `verificador_casos.alvos_essenciais`, antes da instalação.


## F-20261104-CODEX-03 — revisão pós-prova com controle dos acréscimos

Fala literal de Davi (04/11):

> quero que vc crie uma estrutura para, após cada prova, voltarmos vendo o que faltou nos decks, para agregarmso
> pega os resumos, provas e todo o material disponível para tentar puxar os ankings do assunto que faltaram, algum organizador que faltou, algo assim... coisas que poderiam agregar, pequenos detalhes no deck
> daí depois da prova eu peço, vc sugere as mudanças ou os cards a entrar pro deck ficar MUITO completo e eu aprovo ou não
> isso ajuda para eu poder ter controle sobre o deck, porque quando fazemos ele no geral ainda não estudei o assunto

Aplicação: MEMORY §12b, rota de entrada em AGENTS/CLAUDE/README e procedimento + molde REVISAO-POS-PROVA. Investigação e propostas prontas precedem a decisão; escrita somente dos itens aprovados. Estrutura documental, sem afirmar gate automático ou revisão de prova já executada.


## F-20261104-CODEX-04 — estudar suspensos temporariamente

Davi: “os cards que faço no fazer todo o deck quero que não sejam dessuspensos, mas apareçam também os suspensos para eu fazer”; “quando eu apagar, tudo volta ao normal”; “eles devam continuar suspensos quando eu apagar o deck e for recalcular o fsrs”; “isso para aquele estilo que fica quando faço só uma parte”.

Aplicação: `nebli/anki_addon.py` inclui suspensos no estudo do ramo, com registro persistente e restauração ao retornar; o Anki requer liberação durante o estudo. Registro local no perfil. Testes de restauração/reinício e proteção durante revisão em `test_study_suspensions.py`; teste vivo ainda pendente.

## F-20261104-CODEX-05 — planejar UC07 e Farmacologia antes do Claude gerar

Davi: “a uc07 será organizada conforme o conteúdo de material de veterano + prova + bibliografia, seguindo o cronograma e aprofundando um pouco mais do que esses materiais, com boa estratificação de bandeira”. Também pediu “boa quantidade de organizadores, imagem kenhub + anking first e uma parte de função + clínica associada a cada deck”, planejar Farmacologia considerando materiais de veteranos/provas acumulados, transcrever aulas já baixadas com Whisper e deixar tudo salvo no Git para continuar em outra pasta. Claude será o executor dos decks, após o planejamento com Davi.

Aplicação: MEMORY §2 atualizado no lugar; plano UC07/Farmacologia de 04/11 registra diretrizes, propostas e decisões pendentes. Transcrição e auditoria dos materiais novos ainda não executadas.

## F-20261104-CLAUDE-03 — 64 Hipersensibilidade v3 é exemplar de deck

Davi: “coloca essa de hipersensibilidade como exemplar, gostei mt do deck”.

Aplicação: GUIA-4-AULA §2 ganha o deck como exemplar de deck inteiro (corrida `deck-aula-uc03-im64-hipersensibilidade-v3-2026-11-04`: 78 notas/91 cards novos, pipeline v13, AnKing HY 1–3 de todas as seções, 12 autorais por lacuna provada, cada um moldado num exemplar e numa motivação). Os autorais continuam entrando no GUIA-2 pelo X/gostei no Anki.

## F-20261105-CODEX-01 — UC07 por aula, Anatomia/Fisiologia e integradores

Falas literais de Davi:

> planeja, de acordo com o cronograma da uc07, como serão os decks
> seguinte, quero decks de acordo com as aulas da matéria
> um deck por aula
> decks de qualidade, com kenhub e anking, cobrindo tudo que foi passado e um pouco (pouco) a mais
> quero que tenha tanto card de análise quanto card de clínica do anking quanto card integrador e de pergunta mais teórica
> todas as perguntas devem estar batendo com as imagens dos comentários
> quero qualidade máxima
> tem bibliografia + aulas + resumos dos veteranos para se embasar
> planeja só por enquanto

Ajuste literal:

> tira as práticas, coloca um deck para anato e outro para fisiologia e tira o discussão integrada

Idioma literal:

> as frentes em português, comentário em ingl~ês
> gerado com qualidade

Pedido literal:

> planeja os integradores, como eles vão estar e para que servem com base no que já fazemos

Aplicação documental: MEMORY §§2,6,15 reescritos e plano UC07 por aula de05/11. Anatomia/Fisiologia como agrupadores e subdeck por aula, sem decks próprios de práticas/discussão integrada; todos os assuntos da mesma aula ficam no mesmo subdeck. Frente/resposta em português e comentário explicativo (Extra) em inglês; comentários pessoais preservados. Integradores partem dos exemplares aprovados por função de recuperação, com fonte, papel, ganho, posição, imagem correspondente e decisão sobre avulsos redundantes. Esta etapa é somente planejamento: nenhuma geração/reescrita/movimentação no Anki e nenhum novo gate executável implementado. Os controles já existentes de cobertura e imagem continuam exigidos na produção; o plano especifica verificações adicionais sem declará-las implementadas.

## F-20261105-CODEX-02 — plano fixado, autorização futura e primeiro deck completo

Davi, literal:

> agora deixa o plano estabelecido na memória, me diz por onde vai começar e termina, deopis que eu autorizar, só quando vc realmenteterminar o primeiro deck

Aplicação: MEMORY §2 e plano UC07 por aula atualizados. Ainda não é autorização de geração. Quando Davi autorizar, Codex executa o primeiro deck do cronograma (Anatomia01, Construção morfofuncional do sistema nervoso, 13/10, Gerson) até entrega completa pelo pipeline, sem parar em rascunho/instalação parcial e sem iniciar automaticamente o segundo. Essa instrução específica substitui a fila contínua nesta retomada e a passagem anterior da geração ao Claude. Os gates de produção já vigentes permanecem exigidos; nenhum novo gate executável foi implementado no planejamento.

## F-20261105-CODEX-03 — execução autorizada e reserva da UC07 atual

Davi, literal:

> pode começar
> os cards que já fiz guarda a informação
> mas pode mexer em tudo dos decks lá, só mover pra um outro deck, daí no final apagamos o que já há para a uc07

Aplicação: execução autorizada do primeiro deck. Preparar backup consistente e manifesto por card/nota da UC07 antes de mover para reserva histórica; preservar IDs, conteúdo/comentários, histórico/revisões, bandeiras e suspensões. Reusar notas pertinentes com o histórico. A limpeza da árvore antiga é posterior à substituição/conferência, sem apagar agora notas estudadas. Escritas seguem `nebli.decks.escrita()` e proteção da nota em tela/irmãos. O executor encerra após o primeiro deck completo, sem iniciar automaticamente o segundo.

## F-20261105-CLAUDE-01 — pareceres dos revisores viram sugestão depois da terceira rodada

Davi, literal:

> ficou raso / essa é uma aula da P4 já / faltou card de fases da cicatrização, por exemplo / gastou mt token sem cobrir bem a aula
> deixa o parecer dos revisores, após a terceira vez, como sugestão / porque tá refazendo e predendo mt coisa, só gastando token a toa

Aplicação: a 65 Reparo tecidual v3 foi encolhendo a cada rodada do revisor cego e do verificador (de 54 para 29 notas) e saiu rasa. Depois da 3ª rodada o parecer do revisor de autorais, do verificador por casos e da formatação final deixa de bloquear: o executor registra `pareceres-como-sugestao.json` (rodadas ≥ 3 e pendências) e o gate (`sugestao_apos_tres_rodadas`) mostra a reprovação sem bloquear. Cortar card para passar no revisor não é mais motivo; o deck cobre a aula.

## F-20261105-CODEX-04 — rodada diária,retomadaUC07 e aprendizado por stats

Davi,literal:

> gostei
> deixa salvo na memória para eu continnuar com os próximos já adequadamente e com tudo que pedi só falando
> continua a uc07 de onde paramos
> fiz os cards de hoje, segue o pipeline: analisa os que gostei, os que não gostei. arruma o que deixei a melhorar, entende bem o porquê e grava nos arquivos de exemplares correspondentes, realmente ajustando tudo que há para ficar melhor os próximso decks gerados, em especial o negrito e os integradores/organizadores, que ainda saem zuados
> aprende realmente com esses comentários, todo dia vou seguir esse pipelien de pedir para vc anotar o que deixei, mais o que deixei de comando, mais ver o que gostei e entender o padrão para cada dia ficarem melhores
> aprende também sempre com o tipo de card que lembro mais fácil, fazendo essa análise pelas stats (deixa tudo isso pronta na skill correção de comentários, como já conversamos)
> manda o que fará a skill aqui para eu ter certeza, depois roda ela e deixa ela pronta pra sempre que eu pedir

Ordem posterior,literal:

> termina o que estava fazendo e executa o comando anterior
> TERMINA O DECK E CONTINUA O QUE TINHA PEDIDO

Aplicação: Anatomia01 entregue antes da rodada. Skill dedicada,fluxo de sete passos,análise positiva/negativa/estatística com limites,atualização efetiva de regras,exemplares e gates. Retomada curta salva no MEMORY e ESTADO-ATUAL. Não inferir aprovação de um card específico a partir desta fala geral; usar X e comentários vivos.


## F-20261105-CODEX-05 — pistas,negrito,figuras eescopoStep2

Falas literais coletadas no Anki nesta rodada:

1791628675571:

> esses cards de micoses podem receber, em vários, uma tabela que diz quais são cutâneas, quais subcutâneas, quais susperficiais, oportunistas e sistêmicas tabela organizada tipo a das citocinas para o dekc de ativação das céls. t e b

1792713410206:

> negrito (gate-hard)

1793784421465:

> mt grande, pensar como deixar bem melhor

1793784423639:

> tirar iniciais nesse caso

1793803589750:

> card step 2 não precisa entrar ainda na realidade: gate-hard, não entra step 2 only

Aplicação: negrito visível por critério,alvo essencial,exceção local que preserva retirada de dicas,sigla curta sem inicial,novas seleções sem fonteOnly_Step_2,tabelas medidas no CSS real e fontes científicas rechecadas quando o acervo generaliza. Correções de conteúdo não viram aprovação de Davi. Rodada em `arquivos-trabalho/comentarios-2026-11-05/`.


## F-20261105-CODEX-06 — reabrir cobertura da UC07 e Kenhub primeiro

Davi,literal:

> sinto que o deck da uc07 não cobriu a aula realmente + as coisas da bibliografia e outras fontes
> também não ficou kenhub fisrt
> faltaram algumas estruturas, ainda que elas possam entrar depois
> depois que terminar o que tinha pedido antes, averigua isso e deixa tudo pornt para quando eu voltar só reiniciar o anki e estar top

Aplicação autorizada: fechar primeiro a rodada diária; depois reabrir a auditoria material da Anatomia01 contra a aula inteira, bibliografia, veteranos e fontes pertinentes, verificando Kenhub primeiro e estruturas omitidas sem adiamento automático. Gates mecânicos aprovados não encerram a crítica de cobertura. Preservar estudo e aplicar os complementos/correções; não aguardar nova aprovação nem iniciar a aula seguinte antes de resolver esta.


## F-20261105-CODEX-07 — básico agora; IO aprofundado na aula própria

Davi: “lembre-se que o básico entra agora, io mt aprofundado entra no deck próprio de cada aula, mas no fim temos que garantir que cobrimos tudo com qualidade”

Aplicação: a auditoria da primeira aula recupera divisões, estruturas maiores e relações introdutórias. Não converter todo rótulo de atlas em IO agora. IOs de núcleos individuais, feixes e marcos regionais detalhados recebem destino explícito na aula correspondente; o mapa global da UC07 distingue previsto de entregue. A postergação não dispensa cobertura integral ao final do curso.


## F-20261106-CLAUDE-01 — gate contra deck raso; 65 refeita; P1–P4 pelo Moodle

Davi, literal:

> quero continuar criando os decks da uc03 / vamos continuar dos da p4 / sinto que os últimos ficaram rasos: coloca um gate para isso ser verificado / primeiro entra no moodle e observa o que é p1, p2, p3 e p4 para reajustar a posição dos decks de acordo no anki. isso para a uc03 por enquanto / segundo, vamos rodar o deck da aula 69
> antes ajusta o deck da aula de cicatrização, que ficou raso, não abordou tudo (ex é o gráfico com fases da inflamação)
> depois de ajustar o deck, segue nessa ordem: pôr gates para não repetir mais esse erro de ser raso / ajustar a ordem das aulas e dos decks no anki de acordo com o moodle / fazer o deck da 69
> continua / termina só quando parar tudo que pedi / também, no final, me dá uma forma de gastarmos menos tokens e condensarmos os arquivos

Aplicação: causa da 65 v3 rasa = 13/43 lâminas em `fora_do_recorte` com texto genérico (inclusive os gráficos das lâminas 16, 24 e 30). Pipeline v16: gate duro `gates.cobertura_por_lamina` (≤ 10% fora do recorte, motivo próprio por lâmina, toda lâmina de conteúdo com card, lâmina visual com figura), testes em `nebli/tests/test_gates.py`; MEMORY §2.2 e EXECUCAO reescritos no lugar. 65 refeita como v4 (`deck-aula-uc03-pt65-reparo-tecidual-v4-2026-11-06`).


## F-20261108-CODEX-01 — indução sem iniciais automáticas e rodada integral

Davi, literal no Anki (1792064618158):

> PODE TIRAR INICIAIS TIRA ISSO DE PÔR INNICAL DO PIPELINE TB, MESMO QUANDO É MAIS D E3 CLOZES

1792756972610:

> indução ruim, mas caminho bom sempre que peço um ajuste, pensa como manter o conteúdo, mas cobrar de forma a induzir melhor, como fazem os organizadores que elogio

1792787231967:

> COMEÇA A POR ESSE ESPAÇO NOS ORGANIZADORES

Pedido no chat:

> quando terminar roda o pipeline de comentários: ver, identificar problemas, corrigir de acordo com os exemplares, corrigir erros próximos em outros, colocar nos .mds as instruções e exemplares para não repetir os problemas
> Já corrige tudo também, mesmo os que só tem comando e deixa prontos
> só aplica no final, porque estou fazendo cards

Aplicação: preparar antes da escrita; comentários, comandos e elogios juntos, sem confundir aprovação da frente com aprovação do verso. Retirar inserção automática de iniciais de `spec_lib.dicas` e sua exigência dos gates; a pista vem do critério semântico. Testar geração preservando ausência de iniciais e gate que reprova inicial em nova autoria v16. Conservar o conteúdo dos organizadores ao refazer indução; título separado dos itens por uma linha vazia. Correções e comparação com semelhantes em `arquivos-trabalho/comentarios-2026-11-08/`.

## F-20261108-CLAUDE-01 — UC07 só Anatomia; transcrição substitui slide; aplicar só no fim

Davi, literal (08/11):

> QUERO CONTINUAR MONTANDO O deck da uc07 com as aulas que já tive de acordo com o cronograma
> vamos seguir montando deck e fazendo assim: puxando transcrição, resumo, bibliografia e material complementar para cobrir tudo que deve ter em cada deck-aula e no deck-prova final
> sempre kenhub first, com anking vindo para clínica e decks seguindo uma progressão para ter completude
> também acho que no deck neuroanatomia já tem mt coisa pronta, só conferir e garantir que tá seugindo como quero em completude, kenhub e anking
> vamos fazer só para anatomia / as que não tem material ainda pode deixar / se não tem slide mas tem transcrição segue
> ok, começa / aplica só no fim, porque estou usando o anki

Aplicação: UC07 Anatomia 03, 04 e 06 + deck-prova de Anatomia; 07 Cortes e Fisiologia ficam sem deck até haver material/pedido. Aula sem lâminas no Drive com transcrição = roteiro da aula montado das transcrições (unidades minuto a minuto) mais monitoria/apostila/Machado em `fontes/slides.txt`, declarado em `fontes.json › sem_laminas`. Reserva histórica UC07 reaproveitada com ID e histórico (Kenhub primeiro, AnKing para relação e clínica). Escrita no Anki só no fim, numa janela única para as três aulas e o deck-prova.

## F-20261109-CLAUDE-01 — UC07: todas as estruturas por IO do Kenhub, mais AnKing, subdecks por estrutura

Davi, literal (09/11, sobre a Anatomia 03 instalada):

> na aula 3 faltou card anking, alguns cards autorias de baixa qualidade e faltou puxar direto vários IO do kenhub, que são cards para eu decorar a estrutura, entender a neuroanatomia e as funções com alguns cards
> è mt importante para essa matéria que eu decore todas essas estruturas
> pode fazer subdecks dentro do deck-aula da aula 3 para cada estrutura também
> corrige isso e aprende para as próxiams seguir nesse padrão

Também em 09/11: "o deck prova é a soma dos deck-aula, isso é padrão do nebli" (UC › matéria › prova › aula); "a cada aula pronta deixa no anki, quero já começar a usá-las"; "instalando, vai tudo de uma vez, mesmo que eu esteja usando, só faz rápido".

Aplicação: em todo deck-aula de anatomia da UC07, **toda estrutura do assunto da aula entra por IO do Kenhub puxado direto** (a nota `NEBLI Kenhub IO v1` da Referência/Reserva migra para o deck-aula com histórico, sem cópia autoral), não só as que o professor nomeou; o deck-aula ganha **subdecks por estrutura** (ex.: Medula espinal, Tronco encefálico, Nervos cranianos, Cerebelo), com as identificações primeiro e os cards de função/relação logo depois; **AnKing HY 1–3 das seções da estrutura entra** salvo motivo concreto; autoral só para o fio da aula e, quando houver AnKing/Kenhub equivalente, o acervo substitui o autoral. Instalação de cada aula assim que pronta, numa janela curta, mesmo com Davi no Anki (sem tocar a nota em tela).

Davi, literal (09/11, complemento):

> deck de neuro, principal é io do kenhub, em segundo lugar ankin, em terceiro organizador e mt em último card normal com cloze perguntando algo, pode ter, mas menos

Aplicação: composição do deck-aula de neuroanatomia por prioridade — (1) IO do Kenhub (maioria), (2) AnKing, (3) organizador, (4) cloze de texto, poucos.

Davi, literal (09/11, tarde):

> pode continuar, ao fim de cada aula aplica, isso que signficia aplicar no final, daí vc continua pra próxima aula qando aplica, assim é o melhor esquema
> lembra de não permitir dois cards para uma estrutura, porque isso faz com que infle demais a quantiadde de cards

Aplicação: “aplicar no fim” = aplicar ao terminar cada aula (uma janela curta), depois seguir para a próxima. **Uma estrutura = um card de identificação** no deck-aula (IO do Kenhub, ID AnKing ou “Qual estrutura a seta indica?” contam como o mesmo tipo): duplicatas por nome normalizado saem, fica a que tem mais histórico.


## F-20261109-CODEX-01 — nomes mínimos precisos, qualidade do conjunto e identificação única

Davi, literal:

> roda a correção de todos os comentários e regera os tabs
> quero especial atenção para o erro de neuroanato de colocar nome a mais
> para anatomia dá muito trabalho decorar alguns nomes, tipo funículo posterior da medula espinal
> só funículo posterior é mais fácil
> ajusta isso pra tudo do deck de neuranato, garante que as coisas estruturas não se repetem, para não inflar demais o deck e aplica
> depois olha todo o deck do kenhub para ver esse erro e arrumar
> o deck da aula 3 ficou bem ruim: as bandeiras não ficaram adequadas, ficou com uma quantidade absurda de card, mt card do kenhub tá com nome genérico ou nome enorme, não foi pensado como o nome deveria ser opsto no card
> também acho que pode ser mais bem pensado o deck como um todo
> garante a qualidade do deck, pareando com exemplares e realmente tentando entender o que quero
> a quantidade de cards que deve aparecer nos títulos dos decks é a quantidade de cards diferentes
> um card repetido entra só uma vez
> cards de etimologia não tem entrado no deck

Aplicação em andamento: menor nome anatômico inequívoco no contexto da figura, sem eliminar qualificadores que distinguem estruturas. Identificação repetida não soma cobertura. Parear pelo tipo de informação com exemplares aprovados e conferir sequência, custo e função do conjunto. Títulos contam IDs de cards únicos, incluindo compartilhados uma vez; investigar entrada dos cards de etimologia. Recibo da execução em arquivos-trabalho/comentarios-2026-11-09.

Complementos literais de Davi durante a rodada:

> foco no seguinte: que o deck de neuroanato chegue no seguinte ponto: cards de boa qualidade, especialmente IO dos cards com nome adequado tanto de acordo com manuais de anatomia, quanto conferido que a IA que os criou identificou certo a estrutura. o foco do deck é IO, mas os organizadores (que tem saído de baixa qualidade) e anking são essenciais para fechar o deck
> deixei vários comentários sobre o deck, considera eles
> no geral, menos palvras é mt melhor nos clozes

Critério de entrega: identificação visual validada no alvo anatômico, nomenclatura mínima precisa de manual e organizadores/AnKing complementares, com lacuna no termo essencial e explicação no verso/Tab. Rodada acompanha comentários posteriores antes da escrita.

## F-20261110-CODEX-01 — rodada integral, tamanho real das imagens e Extra por mecanismo

Davi, literal no chat:

> corrige todos os comentários que tem no anki, os cards que tem o mesmo erro e aplica no fim de deixar tudo pronto, para não me atrapalhar mt
> ocloca o que tiver que pôr pra exemplar e anti exemplar como já fazemos tb
> pode fazer tudo, te dou permissão, só para de pedir permissão
> continua sem pedir permissão

No Anki,1793986752415:

> TAMANHO DA IMAGEM EM CADA CARD TEM QUE SER GATE: TÁ SENDO MT PEQUENO

1792170504428:

> TAMANHO DAS IMAGENS TEM QUE SER AVALIADO COM GATE

1793301692919:

> TEM MTS COMENTÁRIOS VINDO ZUADOS ESTUDA OS DO ANKING, ENTENDA O PADRÃO E COLOCA ISSO BEM ANALISADO NOS EXEMPLARES E NOS QUE GOSTEI, porque tá mts zuados vindo nos autorais

Aplicação: preparar fora do Anki e aplicar ao terminar a rodada, com proteção da tela, comparação viva e backup. O mesmo defeito de largura é buscado em todas as notas adaptadas, inclusive acervo. `imagens_cards.imagens_legiveis` verifica também AnKing e CSS max-width pequeno; `layout_imagens.verificar_arquivo` exige medição atual por hash para corridas novas desde10/11, usando CSS vivo e390px; gate em `gates.imagens_legiveis`. Testes de vazio, mídia ausente, figura pequena apesar de arquivo grande, overflow e acervo. Extra comparado com exemplos originais: condição/sinal→mecanismo→consequência, contraste ou exemplo específico. X aprova a dimensão observada, sem transformar correção posterior do executor em elogio. Recibos na corrida `arquivos-trabalho/comentarios-2026-11-10/`.

## F-20261110-CLAUDE-01 — cobertura total cruzando todas as fontes; um agente maior no lugar de tantos gates; sem Drive

Davi, literal (10/11, sobre a 67 Imunidade de mucosas e a pergunta de eficiência):

> como podemos fazer para ter mais qualidade, mais rápido e com menos tokens no deck de forma concreta
> VÊ SE ESSE MONTE DE AGENTE TEM SIDO EFETIVO, O QUE PODEMOS COMPENSAR
> ótimo, vamos aplicar a sugestão 1 e 2
> também quero que ao invés de penar com tantos gates vire só mais uma coisa dentor desse agente maior
> também quero maior garantia que vc conseguirá fazer de primeira bem os cards, para o revisor ajustar detalhe
> para essa última aula, sinto que faltou cobertura, um erro recorrente: deck tem ficado pouco aprofundado, sem cobrir tudo da aula (pelo menos buscar cobrir todas as lâminas de forma consciente). além disso, sinto que não precisa mais ir upando pro drive, depois upamos tudo. também faltou cruzar todas as fontes (provas, slides, aula, material, livro, resumos...) para garantir profundidade e cobertura total, puxando do anking e fazendo autorais com qualidade
> isso é o erro que mais já corrigi, queria que ele parasse de acontecer, com gate, agente ou qualquer cousa confiável

Sugestões aprovadas (relato de 10/11): (1) um revisor só, com as rubricas do revisor de autorais e do verificador por casos, reaproveitando o veredito de todo card com o mesmo conteúdo; (2) leitura obrigatória por diferença: reler inteiro só o que mudou desde a última leitura registrada.

Aplicação: E3 ganha a matriz de fontes cruzadas (`matriz-fontes.json`, gate duro): uma linha por lâmina, por página/ideia da fala, por ponto da apostila/resumo, por item de gabarito de prova e por seção do livro, cada uma com o card que a recupera ou motivo próprio; profundidade medida contra a matriz, não contra a contagem. O agente único (`config/revisor-unico.md`) faz primeiro a auditoria de completude contra a matriz e as fontes e depois a qualidade dos cards; os gates mecânicos viram a lista que ele confere e relata. O executor escreve os autorais já conferindo a lista de defeitos que os revisores mais acharam (sigla visível junto da lacuna, resposta por oposição, título que entrega item, lacuna binária, negrito dentro do cloze) para o revisor só ajustar detalhe. Slides e pacote não sobem mais para o Drive a cada deck (sobem todos depois).

## F-20261110-CLAUDE-02 — decks de embriologia e anatomia da UC08 P2 como referência

Davi, literal (10/11):

> continua / ajusta o que falei e deixa pronto para eu poder fazer o deck com qualidade
> deixa o deck de embrio e anato da p2 como referência até o momento: gostei dos dois, ainda que ache que eles ainda podem ter cards para alguns detalhes que faltaram, mas estão ótimos
> anato tem uns problemas com nomenclatura qeu não sei se tá certo e embrio faltou falar um pouco mais de hindgut, fora isso tá lindo
> isso pode corrigir depois de terminar o deck de agora, para aqueles virarem referência de verdade
> depois faremos o outro deck da uc08 que tá faltando

Aplicação: os decks de embriologia e anatomia da UC08 P2 entram no GUIA-4 como exemplares de deck, com as ressalvas literais (anatomia: conferir nomenclatura; embriologia: completar o intestino posterior) e alguns detalhes que faltaram. Depois da 67: corrigir os dois (nomenclatura oficial com o gate de nomenclatura; cards do intestino posterior pelo pipeline) e então fazer o deck da UC08 que falta.

## F-20261110-CLAUDE-03 — associado suspenso vem sempre para o deck novo; cobertura total e profundidade sempre

Davi, literal (10/11):

> quando vc puxa um associado de outro deck que estava suspenso, quero que o procedimento padrão sempre seja o seguinte agora: deixa ele como principal do deck novo e associado ao antigo, dessuspenso no deck novo para eu decidiir o que farei com ele ao revê-lo
> ajeita essas questões dos decks da uc08, aprende que realmetne tem que cobrir tudo e ser bem profundo nos decks (isso tem que coorrer sempre.
> depois, prepara para rodar o deck de biologia e crescimento dos tumores
> quero que sempre seja feito no nível de profundidade elevada que os melhores decks chegaram perto: completude e profundidade
> sobre o deck de imunidade de mucosas, por exemplo, acho que ficou um pouco raso: faltou passar por agumas coisas
> corrige também para ficar completo (Sei que tem mt coisa associada às outras aulas, mas ainda há como ir nas fontes [bibliografia, resumos, yt, slide, provas...] e puxar coisa de verdade do anking ou criar alguns poucos e certeiros autorais, organizador ou não]
> arruma o da uc08, arruma o de imuno e segue pro da uc03. se eui quiser que pare vou avisar

Aplicação: (1) `puxar_suspensos`: nota com qualquer card suspenso por Davi que a aula usa vem por sh(): os cards suspensos mudam para o deck novo, dessuspensos, com `NEBLI::reavaliar::<aula>`; a etiqueta da aula antiga fica (associação). EXCLUIDOS só aceita “outro assunto:”. (2) Associado de outra aula não substitui card desta: o que a aula ensina e já está em outro deck conta como coberto só se o card associado diz aquilo; o resto vem das fontes (bibliografia, resumos, YouTube, slide, provas) como AnKing real ou poucos autorais certeiros (organizador quando é conjunto). (3) Correções: UC08 P2 Anatomia (nomenclatura) e Embriologia (intestino posterior + detalhes), 67 aprofundada, depois a aula de biologia e crescimento dos tumores, em sequência, até Davi mandar parar.


### F-20261110-CODEX-02 — negrito, fontes e organizador preservado

Davi, literal: “NEGRITO”; “imagem pode melhorar: para decks de anato, variedade de imagens ajuda quando tiver card teórico, vale colocar imagens de outras fontes também, ir variando”; “cria e mantém o organizador”; “lindo card”; “esse deck de anato tem que virar referência para os próximos decks de anatomia”.

Aplicação: restaurar destaque perdido nas traduções, gate contra perda completa, preservar organizador hepático e criar cinco IOs separados, registrar UC08 como referência com ressalvas de nomes/setas individualmente conferidos. O coletor agora preserva quebras de linha para ler fala nova depois de justificativa atribuída ao executor. Exemplos e limites em GUIA-2/3 e recibo comentarios-2026-11-10.

## F-20261110-CLAUDE-04 — profundidade na primeira leva, provas primeiro; agentes em Sonnet; hemostasia depois

Davi, literal (10/11):

> continua até terminar
> também há o que melhorar no deck de hemostasia: faz isso quando acabar o que já há
> no fundo, o deck tá saindo sem a profundidade que quero, tá ficando mais raso
> quero que vc reconsidere prova, bibliografia, resumos, materiais extras, transcrições. especialmente provas. quero que o deck saia sempre mais aprofundado do que o que tem saído agora, garantindo que estamos cobrindo tudo, o que só tem acontecido na segunda leva, porém sempre acabo tendo que pedir pra vc refazer o deck
> também coloca pros agentes serem em sonnet a partir de agora

Aplicação: (1) `.claude/agents/*.md` com `model: sonnet`. (2) Pipeline E3/E5: a "segunda leva" vira parte da primeira — antes de instalar, rodar uma passada de aprofundamento própria: cada questão de prova (enunciado E gabarito, frase a frase), cada objetivo da aula, cada seção da bibliografia e do resumo e cada página da transcrição viram linha da matriz e o gabarito inteiro precisa ser reconstruível só com os cards; depois perguntar, bloco a bloco, "o que um examinador ainda poderia pedir aqui?" e cobrir com AnKing ou autoral. (3) Depois da 75: melhorar o deck de hemostasia (65/hemostasia da UC03) pelo mesmo critério.


## F-20261111-CODEX-01 — UC07 por origem e estudo direcionado; novas provas; Tabs adiados

Davi, literal:

> para toda a uc07, o que já foi e o que não: para a UC07: deixar IO verde, anking azul e outros rosas
> também quero que fique dessuspenso somente aquilo que está marcado nos resumos
> tudo que é mencionado nos resumos deve ser dessuspenso, o resto pode suspender
> muito cuidado com essa de dessuspender, seja cuidadoso
> também deixa dessuspenso aquilo que está na apostila, no resumo ou na prova, o que é resto pode suspender, porque quero direcionar meu estduodo
> deixa na sua memória que mais pra frente passaremos ajustando o nome de todos os cards do kenhub para tirar coisas que são ruins, como esse "da medula espinal", esse tipo de padrão. cards kenhub tem boas imagens, mas o cloze ainda tá zuado em vários, mt coisa ruim
> não precisa regerar os tabs por enquanto, quando quiser vou pedir
> quero que vc entregue as 3 aulas da uc07, depois siga para outras coisas. pode ser generoso na dessuspensão, mas foco nessas coisas que realmente indicam como arrumar, tipo prova e resumo
> pode terminar as 3 aulas antes disso

Aplicação: três aulas AN03/AN04/AN06; cores por origem em toda a UC07 passada/futura; seleção temporária generosa por apostila/resumo/prova, com evidência por alvo/relação e backup. Novas provas localizadas na pasta pessoal UC07 em 11/11. Sem Tabs; revisão global futura dos nomes/clozes Kenhub registrada no MEMORY §15. Não confundir deck completo com fila de estudo temporária.

## F-20261111-CLAUDE-01 — agentes em Sonnet; cicatrização aprovada; epidemiologia dentro da 75; choque e CIVD

Davi, literal (11/11):

> quero que todo agente rode em sonnet
> gostei do deck de cicatrização, acho que agora está melhor (acho que ainda poderia puxar mais anking diretamente relacionado com a aula, mas ok)
> agora vamos rodar a aula de choque e civd
> dentro do deck de bio e crescimento tumoral já adiciona os que vc conseguir do anking e os principais autorais do que seria aula de epidemiologia de tumores, que é tão pequena que não merece deck próprio

Aplicação: (1) `.claude/agents/*.md` com `model: sonnet` e toda chamada de Agent com model sonnet. (2) 65 Reparo tecidual v4 vira exemplar no GUIA-4, com a ressalva de puxar mais AnKing diretamente da aula. (3) A 75 absorve a aula 74 (Epidemiologia dos tumores): AnKing de epidemiologia/rastreamento e poucos autorais centrais, num bloco próprio. (4) Próximo deck: Choque e CIVD; hemostasia depois.

## F-20261111-CLAUDE-02 — revisor mais eficiente, menos rodadas

Davi, literal (11/11):

> continua
> pensa como o corretor pode ser mais eficiente, para termos menos rodadas
> vai até o fim de entregar essa aula e fechar a de hemostasia, daí já começa choque

Aplicação: `nebli/precheck_revisor.py` (pré-checagem mecânica obrigatória antes de mandar ao revisor) e `config/revisor-unico.md` › "Menos rodadas" (uma passada com todas as faltas e todos os revisar, cada um com texto corrigido pronto; rodadas seguintes só no que mudou). Ordem: entregar a 75, fechar hemostasia, começar choque e CIVD.

## F-20261111-CODEX-02 — deck completo da aula; estudo dirigido por prova e veteranos

Davi, literal (11/11):

> lembra de deixar dessuspenso só o que está em prova ou resumo de veterano, o resto pode suspender
> pode ser generoso, mas ão inventar regra. isso não tem saído tão bom: tem faltado coisa ou ficado em excesso outras
> mt card com imagem errada tb
> termina o deck que está fazendo e corrige isso
> segue o pipeline consolidado para montar deck já
> DECK TEM QUE SER O MAIS COMPLETO POSSÍVEL, MAS DAÍ VC DESSUSPENDE SÓ O QUE REALMENTE FOR IMPORTAR MTTT
> toma cuidado para não puxar coisas de outras aulas também: seja específico para a aula que está trtando, que no caso já tem transcrição e é a aula

Aplicação: completar AN04 dentro do recorte da transcrição; seleção de estudo exige relação identificável em prova ou resumo de veterano, sem usar presença do órgão como licença para toda clínica. Cobertura completa e fila dessuspensa são conferidas separadamente. Imagens precisam mostrar o alvo perguntado. Sem começar outra aula antes de entregar esta.

## F-20261111-CODEX-03 — farmacologia por aula, relatório AnKing, cards únicos e projeção

Davi, literal (11/11):

> quero que o deck seja principalmente anking, com poucos autorais
> seja um deck de teoria, mas que ajude para a prática
> tenha também conta, mas só conta que eu possa fazer de cabeça, relembrar fórmula ou compreender um assunto, não realmente parar e fazer conta na mão
> quero que seja organizado de forma similar à apostila, mas com uns a mais do anking para algumas coisas, porque pode ser útil pros steps
> quero realmente aprender esse conteúdo
> ao invés de ir colocando fármacos específicos a cada deck aula, vamos fazer um deck só com os principais fármacos que preciso conhecer o mecanismo
> o deck vai ser como nos outros, então, um deck aula por aula, mas com um deck aula extra com conteúdo dos principais fármacos
> também quero que, a partir de agora, tenha sempre um relatório com o que do anking foi reescrito e porquê depois de criar cada deck. isso é importante que fique para vc e pro claude pras próximas.
> também a quantidade de cards que deve aparecer nos títulos dos decks é a quantidade de cards diferentes
> um card repetido entra só uma vez
> cards de etimologia não tem entrado no deck
> quero um add on que adicione um gráfico nas stats de cada deck, seguindo o padrão que já há nessa área, que adicione a seguinte informação:
> fazendo a projeção do que já fizemos até aqui, quantos cards vc vai ter acumulados caso faça todas as revisões diárias em x tempo (vai até um ano, mostrando no mesmo esquema do gráfico future due)
> vai servir para eu saber se devo fazer mais ou menos cards novos diariamente a fim de conseguir aguentar todas as revisões
> quando for fazer deck da prova toda tem que ser aleatória a ordem dos cards novos e a revisão dos velhos tem que seguir o padrão que o deck nebli já segue (tipo, primeiro por mais antigos, depois sorteio…)
> deixa o add-on pronto e o que for mudança de pipeline deixa pronto para as próximas vezes qeue eu pedir deck

Esclarecimentos literais:

> opde manter só o drive
> etimologia é isso mesmo, quero 2 por dia só, mas quero que sempre enrte os dois como os dois primeiros

Aplicação: plano e prompt em PLANO-FARMACO-2026-11-12; plano29/10 arquivado com hash. Molde v18 e gate relatorio_anking exigem diff e porquê. Add-on conta união por origem+ordinal no ramo e mantém irmãos. Estudo para prova usa novos aleatórios e revisão por vencimento. Gráfico empírico até365dias carregado e visto no Anki, sem modificar FSRS. Etimologia é rotina separada de2novos/dia primeiro na fila geral; foi retirada a interpretação anterior de associação obrigatória em cada aula.

## F-20261112-CODEX-01 — comentários e Tabs completos; exemplares de verdade

Davi, literal:

> corrige todos os comentários e regera todos os tabs também
> nos comentários, se atém bem aos exemplares
> vc tem sempre lido todos os exemplares?

Aplicação em andamento: rodada comentarios-2026-11-12, leitura integral dos quatro guias e confronto por tipo/operacão de recuperação, com hashes e exemplares concretos por proposta. Regeneração geral de Tabs explicitamente autorizada nesta rodada; depois das correções, atualizar os afetados. Não alegar leitura antiga que não esteja comprovada.

## F-20261112-CLAUDE-01 — UC01 agora; decks prontos primeiro, revisão geral no fim partindo do que existe

Davi, literal (12/11), depois de saber que toda a UC03 P1 já tem deck (v2 de 16–17/10):

> vamos rodar uc01, então
> vamos deixando os decks prontos, no final vamos revisar tudo para subir o nível conforme o pipeline que foi melhorando, mas daí a gnt nn precisa realmente começar do 0, opde partir de onde estava

Aplicação: (1) fila atual = UC01 P1 na ordem do calendário (`banco/aulas_uc01.yml`), uma aula por vez pelo pipeline vigente, em sequência até Davi parar; deck novo de aula antiga entra suspenso (MEMORY §10). (2) Decks antigos (UC03 P1 v2 etc.) não são refeitos agora; a revisão geral no fim parte do deck vivo (preserva IDs/histórico) e só sobe o nível pelo pipeline atual — nunca recomeçar do zero. (3) Lâminas: Drive pessoal primeiro; aula sem slide na pasta pessoal usa a pasta da aula no Drive da turma (`TURMA 114/1º ano/UC01 - Fundamentos da Ciência Médica`).

## F-20261112-CLAUDE-02 — parar; planejar a UC01; exemplares/anti lidos de verdade; decks com falta de informação

Davi, literal (12/11), durante a E1 da UC01 Bioquímica 01:

> para, não tô gostando
> vamos planejar como será a criação de deck da uc01
> também vamos ajustar para vc realmente conseguir ler o exemplares e antiexemplares sempre (pORQUE ELES SÃO OS ARQUIVOS MAIS IMPORTANTES PARA GUIAR OS AUTORAIS QUE SERÃO FEITOS)
> também precisamos ajustar, porque os decks não tem tido tudo que deveriam, no geral falta info

Estado: corrida `deck-aula-uc01-bq01-reacoes-quimicas-v2-2026-11-12` parada na E1 (fontes extraídas, nada registrado, nada instalado). Aplicação: em planejamento com Davi (ver chat de 12/11).

> essa aula a gnt nn vai cobrir

Aplicação: UC01 Bioquímica 01 Reações químicas fica fora da UC01 (sem deck). Corrida `deck-aula-uc01-bq01-reacoes-quimicas-v2-2026-11-12` arquivada como não usada.

## F-20261112-CLAUDE-03 — leitura sem atalho, MODELOS-AUTORAL, lista do que cobrir no pipeline, limpeza do repo

Davi, literal (12/11), respondendo às propostas 1–3:

> TIRA ISSO DE PODER PULAR ESSA LEITURA PQ OUTRA CONVERSA LEU
> ÓTIMO, PODE APLICAR A PROPOSTA 1 COM VÁRIOS EXEMPLARES, PARA TODA CONVERSA LER E SE GUIAR
> PROPOSTA 2 É BOA E TEM QUE FAZER PARTE DO PIPELIEN, UMA LISTA COM TUDO QUE TEM QUE SABER, CONFORME AS FONTES, ISSO PDOE ESTAR MAIS INTEGRADO AO PIPELIEN QUE JÁ EXISTE, EM ALGUMA ESTPA. DEIXA ISSO FIXO NO PIPELINE, UM PLANEJAMENTO PRÉ-BUSCA DE CARDS, CONFORME A AULA, QUE COLOCA TUDO QUE O DCK TEM QUE COBRIR CONFORME AS VÁRIAS FONTES
> isso tudo tem que entrar em todo o pipeline
> sinto que estamos com excesso de arquivo e falta de direcionamento: inflamos os arquivos aqui do repo, o que tem atrapalhado, falta direcionament
> planeja uma limpa de coisa inútil também

> o modelos autoral tem que ser realmente amplo, abordar os vários tipos de feedback que já deixei no anki, sem ficar metendo migué e colocando pouca coisa
> já deixei feedback de mt coisa, o que é essencial ser analisado pra toda conversa o claude saber fazer autoral em conteúdo, forma da indução e formatação (negrito, tamanho comentário e sublinhado)

> tem que ter bem analisado para compreender realmente o que quero a partir do cross over de vários comentários, para identificar o que é bom, o que é ruim, o que quero
> também coloca no pipelien como obrigatório que haja modelos apra autorais, a depender do que será ensinado, daí cada autoral é filho de um modelo já consolidado que eu já elogiei
> modelos .  por tipo de card
> identifica como fazer isso e apica

> quero tirar burocracia do pipeline e deixar ele mais simples também, especialmente esse monte de arquivo que tá confuso e os gates, os quais tem que ser funcionais
> também quero que sempre veja o meu drive pessoal para realmete observar o que há de arquivo fonte
> também quero que as fontes todas que já enunciei (prova, material extra, bibliografia, slides...) sejam sempre cobertos para gerar o que tem que ser sabido da aula, indo com anking fisrt

> quero melhroar qualidade, diminuindo gasto de token e deixando mais como quero

## F-20261112-CLAUDE-04 — UC19 farmaco: tirar o deck-prova antigo e deixar fontes e qualidade prontas para rodar

Davi, literal (12/11):

> tira o deck prova antigo, ajuta o estado antigo e deixa tudo pronto para começar a rodar
> daí deixa pronto todas as fontes e a garantia de que sairão com qualidade (formatação dos cards, completude e alta profundidade)

Achado: a árvore UC19 inteira (441 notas/545 cards, 117 estudados) já tinha sido apagada da coleção entre 08/11 13h10 e 09/11 16h25, sem recibo de executor; restavam só etiquetas UC19 em 11 notas compartilhadas da UC03/UC08, removidas com recibo. Retrato do backup de 08/11 guardado. Aplicação: fontes por aula prontas em `arquivos-trabalho/uc19-farmaco-fontes-2026-11-12/` (Drive da turma e pessoal conferidos; compilados do NEBLI isolados como não-lâminas; OCR e páginas PNG; pptx convertidos; 360 questões/objetivos por aula). Qualidade: os gates gerais (formatação do vivo, cobertura por lâmina, matriz de fontes, profundidade, revisor) mais o gate duro novo `nebli/uc19_farmaco.py` com testes. Plano e MEMORY reescritos no lugar.


> simplificar o pipeline é deixá-lo mais simples e direcionado para o objetivo: gerar o deck como já especifiquei, não ficar cumprindo metazinha

Aplicação: proposta em `flashcards/projeto/PLANO-SIMPLIFICACAO-2026-11-12.md` (aguarda aprovação de Davi). Já aplicado (v19): leitura sem atalho, MODELOS-AUTORAL.md, autoral filho de modelo elogiado, lista do que cobrir congelada na E3.

## F-20261112-CLAUDE-04 — estatísticas do add-on e projeção pelo uso real (pedidos que ficaram com o Codex sem cota)

Davi, literal (12/11), colado de uma sessão do Codex que parou no limite de uso:

> deixa a usabilidade do add on mais próxima à do que já há em stats, com formatação igual, poder passar o mouse por cima, designa mais inteligente
> projeção de revisões pega o que já fiz, independente do que falei que ia fazer ou planejo, pega realmente me upadrão de uso e projeta pro futuro, me dando informações ssobre, especialmente quantas revisões por dia vou ter se mantiver esse padrõa de uso (não quantas revisões acumuladsa se parar de fazer, quantas revisões se eu continuar revisando todos os dias adequadamente e seguindo .  oque já faço
> qualquer dúvida pergunta
> adiciona isso ao plano / plano tem que ser mandado no chat, sucinto

Aplicação: seção 6 do PLANO-SIMPLIFICACAO-2026-11-12.

> v19 tem que ser bem ampla nas fontes, elas indicam realmente o que deve entrar, além de puxar os ankigns

Aplicação: PLANO-SIMPLIFICACAO etapa 3 (passos 2–4) e gates 2–5: as fontes decidem o que entra; AnKing é puxado para cada item e das seções do assunto.

> ótimo, vale para tudo
> as conversas outras estão rodando, conversa com elas para que elas sigam fazendo o que pedi + o que vc está tentando fazer
> não vai ter piloto, garante que funciona direto
> só quero que vc ajuste que o que tem que ser simpels é cada vez ue eu pedir pra criar um deck
> vc vai rodr isso quando as outras conversa acabarem

Aplicação: plano APROVADO (vale para Claude e Codex). Sem corrida-piloto: testes de cada gate e do fluxo inteiro antes de liberar. O alvo da simplificação é o pedido de deck (“faz a aula X” → 5 passos). Execução começa quando as outras conversas terminarem; elas foram avisadas para seguir o que Davi pediu + as regras v19 já vigentes.

> deixa o plano pronto para eu só pedir
> roda a simplificação de pipeline, daí vc roda
> vou deixar à noite
> tem que manter e subir a qualidade, sem baixar ou perder coisa a cada vez que gerar o deck
> garante isso, pensando bem no que quero

> avisa as outras que elas podem continuar para fazer o que pedi sguindo os padrões de qualidade, daí quando eu quiser rodarei o plano de simplificar

Aplicação: a reforma só roda quando Davi pedir (“roda a simplificação de pipeline”); sem congelamento das outras conversas, que seguem o que ele pediu com os padrões de qualidade (MODELOS-AUTORAL, autoral filho de modelo, lista de todas as fontes, AnKing primeiro).

> por enquanto roda o ajuste de add on e o que não for mudança de pipeline só

## F-20261112-CLAUDE-05 — UC07: rever os decks feitos, suspender o lateral, completar lacunas, nomes curtos sempre

Davi, literal (12/11):

> antes, volta vendo os decks já feitos e suspende o que nã ocabe para prova ou não está no resumo veteranos, tem mt coisa que é lateral
> seja consciete para isso
> dessuspende o que for realmente importante para essas coisas e identifica lacunas também
> elmbra de sempre ir arrumando os clozes que vc achar e estiverem inadequados conforme o que já conversamos de padrão (tipo o da medula espinal)
> o que for lacuna já complta

Aplicação: seleção card a card contra provas e resumos de veteranos (não por palavra solta), suspensões pessoais de Davi preservadas, lacunas das provas completadas na mesma rodada (AnKing primeiro), nome mínimo dos IO corrigido sempre que encontrado (rótulo e seta regerados por `nebli.kenhub.renomear`). Recibo `arquivos-trabalho/uc07-selecao-2026-11-12/`.

> planeja também, depois disso, a geração em massa que faremos dos decks da uc01 e uc02

## F-20261112-CLAUDE-05 — Anki lento; decisões da geração UC01

Davi, literal (12/11):

> anki tá mt lento / não sei pq / arruma isso
> vamos uc01 inteira / 3 conversa / decks suspensos / aula de integração fora / aula sem lâmina não faz / p4 foi cancelada, usa o calendário novo

Aplicação: (1) Lentidão: o tick do add-on (a cada 2 s) rodava `relabel` com `contagem_unica`, puxando cards + texto completo das notas (`n.flds`, não usado) da árvore NEBLI inteira; Anki a 84% de CPU parado. Corrigido: sem `n.flds` e `relabel` só quando a coleção muda (col.mod + último revlog) ou a cada 2 min; Anki caiu para 0–14% (top). (2) PLANO-GERACAO-UC01-UC02: só a UC01 agora, 3 conversas em paralelo, decks suspensos, aulas de integração básico-clínica fora, aula sem lâmina não é feita, UC02 P4 cancelada e calendário novo.

## F-20261112-CLAUDE-06 — excesso de clínica, faltam processos da aula

Davi, literal (12/11):

> TAMBÉM QUERO REPORTAR UM PROBLEMA: TÁ TENDO EXCESSO DE CLÍNICA, QUE NÃO É O FOCO DE MTS AULAS, MSA FALTANDO PROCESSOS DE VERDADE
> CLÍNICA CABE, MAS BEM MENOS
> AO QUE ESTOU VENDO, TEMOS QUE AUMENTAR A QUANTIDADE DE CARDS DIRETAMENTE RELACIONADOS À AULA
> TÁ ENTRANDO UNS NADA A VER SÓ POR SEREM CLÍNICAI

> analisa isso e me fala o que acha, ainda não vamos mudar nada

Aplicação: nenhuma mudança de regra ainda (as edições em MEMORY e MODELOS-AUTORAL feitas antes desta fala foram desfeitas); só análise.

> quero manter a ideia de que o anking tem que servir para algo específico da aula, de verdade

Aplicação: entra no PLANO-SIMPLIFICACAO como princípio da seleção (seção “AnKing a serviço da aula”), junto das propostas da análise de clínica de 12/11.

> roda toda a reforma, as conversas podem terminar como estão
> estou usando o anki, então ajeita tudo, mas evita realmente zuar meu progresso

Aplicação: reforma do PLANO-SIMPLIFICACAO executada em 12/11 sem nenhuma escrita no Anki (só leitura para validar); compactação de corridas com prioridade baixa.

## F-20261112-CLAUDE-07 — rodagem da UC01 e UC02: fidelidade à aula, base do ciclo básico

Davi, literal (12/11):

> quando vc terminar já vamos fazer a rodagem dos decks da uc01 e uc02
> prioridade para fidelidade à aula, especialmente na uc02, que tem mt coisa que quero levar pra vida
> menos clínica, portanto, mais foco em puxar a base do ciclo básico
> planeja começar pela uc01
> sem slide = sem deck
> Seguindo a ordem e entrando organizado suspenso no anki conforme o cronograma

Aplicação: PLANO-GERACAO-UC01-UC02 (mapa aula × lâmina, ordem do cronograma, árvore e suspensão), UC01 primeiro e UC02 em seguida.

> manda todas as conversas pararem quando criarem o deck que estão fazendo

Aplicação (12/11): todas as conversas terminam o deck em andamento e param, sem abrir o próximo (avisadas por mensagem; nebli-34 termina a UC01 Fisiologia 02).


## F-20261112-CODEX-02 — todos os Tabs faltantes; profundidade maior permanente

Davi, literal:

> roda todos os tabs faltantes
> quero que vc suba um nível de profundidade nos tabs
> pode deixar bem mais profundo, mantendo tamanho e fluidez a partir de agora
> padrão pros próximos sempre

Aplicação: preencher ausentes e pendentes dos cards NEBLI, preservando Tabs válidos existentes. Padrão permanente no config/explicacao-tab.md, GUIA-EXPLICACOES-TAB e MEMORY: mais elos causais e consequências dedutíveis dentro da extensão habitual e dos mesmos três parágrafos, sem perder fluidez. Mudança de estilo não autoriza regeneração global automática.

## F-20261112-CLAUDE-08 — no deck só o que é da aula; tudo da aula dentro

Davi, literal (12/11):

> roda a próxima
> tira o que não tiver sido dado na aula do deck anterior e não coloca no próximo
> para estar no deck, tem que ser da aula: tudo da aula tem que estar e não pode estar o que não foi dado

> o que for de apostila, banco ou outras coisas pode estar, na realidade, desde que seja um card que faz sentido com a aula

Aplicação: regra reescrita no MEMORY §2 e no pipeline (passo 3). UC19 02 conferida card a card contra as lâminas: tudo liga a uma lâmina; `ak-pgp-atp` (resistência tumoral, além do efluxo já coberto por `ak-pgp-local`) retirado (suspenso com `NEBLI::retirado::fora-da-aula-uc19-02`, sem apagar). UC19 03 montada com a regra desde a lista.

## F-20261112-CLAUDE-09 — Tabs faltantes de novo; fisiologia só com o que é da aula

Davi, literal (12/11):

> roda todos os tabs faltantes
> quero que vc suba um nível de profundidade nos tabs
> pode deixar bem mais profundo, mantendo tamanho e fluidez a partir de agora
> padrão pros próximos sempre
>
> também melhora todas a de fisiologia para ser mais realmente cobrindo .  oque for do material e deixando de lado o que não tiver sido dado na aula. completo, mas não voado
>
> o que for de apostila, banco ou outras coisas pode estar, na realidade, desde que seja um card que faz sentido com a aula

Aplicação: profundidade do Tab já era regra permanente (F-20261112-CODEX-02, `config/explicacao-tab.md`); gerados todos os ausentes com `--pendentes` (preserva Tabs válidos). Fisiologia conferida deck a deck contra lâminas, apostila, provas e livro da aula, **contando as notas associadas de outras aulas** (`tag:NEBLI::<aula>`), não só o deck: corrida `arquivos-trabalho/revisao-fisiologia-2026-11-12` (plano.json, journal.jsonl). Fora da aula: suspenso com `NEBLI::retirado::fora-da-aula-<aula>`; nota compartilhada volta só para a aula dona (`NEBLI::retirado::de-<aula>`); nada apagado. Regra já escrita em F-20261112-CLAUDE-08 (MEMORY §2).

## F-20261112-CLAUDE-12 — No fim, conferir que o deck cabe na aula (todos os já feitos)

Davi, literal (12/11):

> garante que o deck realmente cabe pra aula quando acabar. isso para todos os que já foram feitos. tem que ajudar pra aula e pro longo prazo

Aplicação: depois de instalar, uma conferência final do deck vivo (notas da aula + associadas, `tag:NEBLI::<aula>`) contra as lâminas e a lista: (1) cada card liga a algo que a aula deu e ajuda a lembrar a aula; (2) cada card vale a pena guardar por anos (processo, mecanismo, princípio, não trivia de propaganda ou número solto); (3) nada que a aula deu ficou sem card. O que falha sai (suspenso com `NEBLI::retirado::<motivo>`, nada apagado) ou é corrigido; falta vira card. Regra em MEMORY §8 e EXECUCAO passo 5.4 (era -10, renumerada por colisão com a sessão nebli-34); aplicada aos decks UC19 01–03 (Claude) e pedida às sessões da UC01.

## F-20261112-CLAUDE-11 — tudo o que apareceu em prova, apostila ou slide tem card; UC01 até o fim

Davi, literal (12/11):

> os que estão fazendo a uc01 devem rodar até terminarem a uc01
> vai rodando mesmo, seguindo padrão de qualidade
>
> garante que sempre o que tiver aparecido em prova, na apostila ou no slide tenha card conforme forem fazendo, avisa todas as conversas que deve ser assim

Aplicação: regra reescrita no MEMORY §2 (“Tudo o que apareceu em prova, apostila ou lâmina da aula tem card”). Já é mecanizada pelos gates 3 e 4 (lista com linha por lâmina, questão de prova/banco e ponto de apostila, congelada antes da busca; todo item termina em card; prova/exercício só sai por ser de outra aula). Avisado a todas as sessões da UC01 (pistas A, B, C, D). Divisão por matéria no ESTADO-ATUAL; cada pista roda a matéria inteira até a UC01 acabar.

## F-20261112-CLAUDE-13 — completude como foco, reavaliada no fim de cada deck, a cada 3 decks e no fim de tudo; formatação e indução boas

Davi, literal (12/11):

> avisa para todas que completude deve ser foco: que tudo das fontes esteja no deck, com prioridade sendo seguida
> isso deve ser reavaliado a cada final de deck, de 3 decks e no fim de tudo, para não ficar fora coisa
> também formatação e indução boa

Aplicação: regra reescrita no MEMORY §8 (“Completude reavaliada em três momentos”). (1) Fim de cada deck: conferência final (F-12) refaz a lista contra o deck vivo; item sem card vira card. (2) A cada 3 decks da mesma sessão: reler a lista e o deck vivo dos três (com as associadas) procurando o que ficou de fora e o que se sobrepõe entre eles; registrar em `conferencia-3-decks.json` na última corrida. (3) Fim da UC: passada única em todos os decks da UC. Em todas, prioridade segue o peso da aula (princípio > exemplo, começo da aula) e cada card passa no checklist de formatação e indução do MODELOS-AUTORAL. Avisado a todas as sessões.

## F-20261113-CLAUDE-01 — decks rasos: revisar um a um, todos os gates, cobrir tudo da aula, antes de seguir

Davi, literal (13/11):

> fala para todos os chats que os decks tem ficado rasos, tem faltado coisa neles e é necesdsáirio revisa los antes de partir pros próximos
> revisar um a um,a até passar por todos os gates, cobrir todo o conteúdo e realmente abordar tudo da aula

Aplicação: regra reescrita no MEMORY §8 (“Revisão dos decks já entregues antes do próximo”). Cada sessão para de abrir aula nova e revisa, um a um, os decks que entregou: (1) gates v20 com Anki 16/16 (inclui Tab); (2) auditoria de completude independente contra TODAS as fontes da corrida (lâmina por lâmina e a fala, cada questão de prova/exercício com gabarito, cada ponto de apostila/resumo/livro), procurando item faltando, card raso (relação só no verso, tema citado sem o processo) e “o que um examinador ainda pediria?”; (3) cards novos ou corrigidos pela nebli.delta/escrita, nova formatação final, gates de novo; (4) registro em `revisao-pos-entrega.json` na corrida. Só depois de todos revisados volta a fila. Avisado a todas as sessões.


## F-20261113-CLAUDE-02 — todos os Tabs novos com grande profundidade; subir um nível no pipeline

Davi, literal (13/11):

> roda tods os tabs novos com grande profundidade, coloca no pipelien para subir um nível da explicação dos tabs

Aplicação: (1) gerados os Tabs dos 731 cards NEBLI sem Tab (decks UC01 entregues em 12–13/11 e UC19 01–03), com `--pendentes`, preservando os existentes. (2) `config/explicacao-tab.md` ganhou o nível acima do de 12/11: fundamento pelo nível de baixo, cadeia causal sem saltos (com a relação quantitativa quando houver), previsão dedutível e passagem ao nível seguinte de organização, tudo conferível em livro do ciclo básico; profundidade pelos elos, não por palavras. (3) Gerador em Opus, lotes de 10 (`nebli/explicacoes.py`, `--modelo` para trocar). (4) Pipeline: o executor gera os Tabs da aula no passo 5.3 e lê a sequência card+Tab; o “Codex gera depois” foi revogado (MEMORY §8, CLAUDE.md, GUIA-EXPLICACOES-TAB). Numerada -02 porque nebli-34 registrou -01 no mesmo dia.

## F-20261113-CLAUDE-03 — revisão de cada deck contra as fontes, em especial resumo de veterano, prova e lâmina; aprofundar

Davi, literal (13/11):

> organiza para que cada deck seja revisado, comparado com as fontes, em especial resumo de veterano, prova e slide
> quero que eles se aprofundem mais, para realemnte cobrir tudo da aula e ter cards das principais coisas

Aplicação: complementa a F-20261113-CLAUDE-01 (MEMORY §8, “Revisão dos decks já entregues”). A auditoria de completude de cada deck passa pelas três fontes prioritárias, nesta ordem e por inteiro: (1) lâminas, uma a uma; (2) provas e banco, questão a questão, com o gabarito (o deck tem de deixar resolver cada uma); (3) resumos de veteranos da UC, ponto a ponto da seção da aula. Depois apostila, livro e lista. Aprofundar = cada processo principal com as etapas e o porquê na frente dos cards (não só o nome), e card para cada coisa principal que essas três fontes trazem. Registro por fonte em `revisao-pos-entrega.json` (lâminas, provas, resumos: coberto/criado/raso corrigido). Avisado a todas as sessões.

## F-20261113-CLAUDE-04 — procurar bem o AnKing do tema; excesso de clínica na UC01; ajustar em tudo

Davi, literal (13/11):

> também sinto que tá faltando procurar bem o anking para card do tema e que tá com excesso de clínica na uc01, ajusta isso em tudo

Aplicação: MEMORY §4 e §2 reescritos. (1) Busca AnKing do TEMA da aula, não só por palavra de item: percorrer as seções do recurso que cobrem o tema (First Aid/B&B/Pathoma/MCAT da bioquímica, fisiologia ou biologia celular correspondente) com `nebli.semantica secoes|buscar` e palavra-chave com sinônimos, ler os candidatos e puxar todo card de MECANISMO/base que serve a um item da aula; autoral só depois de provar que o AnKing não tem. (2) UC01 é ciclo básico de fundamentos: clínica fica quase zero (doença só se a lâmina/prova da aula a ensina, e mesmo assim como mecanismo); antídoto, tratamento, sinal clínico, causa de morte, epidemiologia, diagnóstico e associação de doença que a aula não deu saem (retirar sem apagar: suspender com `NEBLI::retirado::clinica-uc01`). Vale para todos os decks UC01 já feitos (revisão pós-entrega) e os próximos. Avisado a todas as sessões.

## F-20261113-CLAUDE-05 — puxar bem os AnKing, amplos, sem fugir da aula

Davi, literal (13/11):

> avisa pra ter especial atenção pra puxar bem os ankings, tentar ser amplos, mas sem fugir da aula

Aplicação: reforça a F-20261113-CLAUDE-04 no MEMORY §4. Amplo = ler as seções inteiras do recurso que cobrem o tema da aula (First Aid, Costanzo/B&B/Pathoma, Sketchy, MCAT) e puxar todo card de mecanismo, definição, número ou comparação que corresponda a algo que a aula ensina ou que a prova/resumo cobra, inclusive os que parecem óbvios ou LowYield; sem fugir = card de doença, tratamento, fármaco, sinal clínico ou assunto de outra aula fica fora, mesmo sendo HY. Avisado a todas as sessões.

## F-20261113-CLAUDE-06 — Tabs pendentes por enquanto; depois da revisão, cada sessão monta deck até acabar a UC01

Davi, literal (13/11):

> quando terminar a revisão, organiza para cada conversar continuar montando um deck até terminarmos a uc01 com qualidade máxima
> vou gerar tab com o codex / avisa elas que codex gera tab
> na verdade não, codex tá sem crédito, cada uma deixa os tabs pendentes mesmos por enquanto

Aplicação: (1) Tabs ficam pendentes por enquanto em todas as sessões: não gerar Tab (nem --pendentes nem --refazer); o gate de Tab é conferido com `NEBLI_SEM_TAB=1` (gates.py: "Tab pendente por decisão de Davi"), e o relato diz que os Tabs ficaram pendentes. Suspende o passo 5.3 da F-20261113-CLAUDE-02 até Davi liberar. (2) Depois da revisão pós-entrega, cada sessão volta à sua pista e monta deck até a UC01 acabar, com qualidade máxima (F-01/03/04/05 valendo em todo deck novo). Avisado a todas as sessões.

## F-20261113-CLAUDE-07 — UC19 03: mais fiel, AnKing amplos, completa, sem coisa fora; provas e questões direcionam

Davi, literal (13/11):

> revisa a aula de farmaco ii
> quero que fique mais fiel ao conteúdo, que puxe uma gama de ankings que talvez nn tenha sido vista, fique completa e sem coisa fora

> provas e questões tem que direcionar bem, mesmo que o deck não tenha que focar na parte matemátic

Aplicação: regra já escrita (MEMORY §2 “tudo o que apareceu em prova… tem card”; §4 AnKing amplo pelas seções). Nuance nova reescrita no PLANO-FARMACO (Critérios): cada questão com gabarito tem de ser resolvível pela FRENTE dos cards, inclusive as de conta simples, com a conta posta como raciocínio (não só a fórmula). UC19 03 revista em `arquivos-trabalho/revisao-uc19-03-2026-11-13`.

## F-20261113-CLAUDE-08 — Davi vai usar o Anki: não deixar lento, Anki livre boa parte do tempo

Davi, literal (13/11):

> avisa para todas as sessões ativas que vou usar o anki e que não quero ele lento, pode fazer mudanças, mas prioridade para deixar boa parte do tempo livre

Aplicação (MEMORY §1 “Davi está sempre no Anki”): escritas pequenas e espaçadas; uma sessão por vez (o lock já serializa) e, depois de cada janela de escrita, pelo menos ~10 min sem escrever; nada de laço que fique consultando o AnkiConnect (gates com Anki, buscas semânticas e preparações de formatação também pesam: agrupar e espaçar); sync só com Davi ocioso. Avisado a todas as sessões.

## F-20261113-CLAUDE-09 — Bioquímica: completude e muito AnKing; nada de clínica ainda

Davi, literal (13/11):

> avisa para todas que bioquímica tem que ser prioridade completude e puxar mt coisa do anking
> também que não é para ter clínica ainda

Aplicação: MEMORY §2 e §4. Nos decks de Bioquímica (UC01 e seguintes), completude é a prioridade e o AnKing entra em volume: ler as seções inteiras do tema (First Aid Biochem, B&B, Bootcamp, Physeo, MCAT) e puxar todo card de mecanismo, enzima, regulação, número e comparação que serve à aula, mesmo LowYield. Clínica: nenhuma por enquanto (nem um card por condição): doença, deficiência enzimática, fármaco, antídoto, sinal e tratamento ficam fora; o que já entrou é retirado sem apagar (`NEBLI::retirado::clinica-uc01`). Avisado a todas as sessões.


## F-20261114-CLAUDE-01 — Bioquímica da UC01 em altíssima qualidade: revisão por agentes Opus

Davi, literal (14/11):

> bioquímica como um todo, a ser analisada por agentes opus, para determinar aonde podemos puxar anking para substituir autoral, aonde cabe organizador para organizar ideias e o uqe mais cabe ter card ou o que deve ser retirado
> prioridade para material extra de veterano, material de prova antiga e material não autoral, tipo apostila
> também pode puxar alguns hy que vão valer a pena
> bioquímica da uc01 tem que ter altíssim qualidade
> quero que alguém que faça todos os decks consiga se dar mt bem tanto nas provas quanto para compreender
> também várias coisas podem entrar como comentário, para dar abrangência ao deck: o comentário acrescenta uma informação que não seria tratada, para conseguir realmente ser mais ampla a passagem do conteúdo

Aplicação: MEMORY §2 e §4. Revisão da Bioquímica inteira da UC01 por agentes Opus, deck a deck: (1) AnKing que diz o mesmo que um autoral substitui o autoral; (2) card organizador onde várias ideias soltas precisam de um quadro (comparação, sequência, regulação de uma via); (3) o que falta ter card, com prioridade para resumo/material de veterano, provas antigas e material não autoral (apostila, lista), e AnKing high-yield que valha a pena mesmo um pouco além da lâmina, sem clínica (F-09); (4) o que deve sair. Abrangência pelo verso: informação útil que não vira card entra no Extra como complemento curto (não no NEBLI_Comentario, que é de Davi). Meta: quem fizer todos os decks vai bem na prova e entende a matéria.

## F-20261114-CLAUDE-02 — Anatomia: variar a imagem (Kenhub + cadáver dos acervos + lâmina da aula) nos cards teóricos

Davi, literal (14/11):

> dá para colocar, nos cards teóricos, imagem do kenhub + imagem de cadáver dos decks de referência + imagem do próprio slide
> assim, há variância na forma de ver a estrutura, melhorando o deck
> aplica essa forma como padrão: ir variando conforme houverem imagens boas para cards de referência (alguns IOs pode variar também)
> isso para agora e outros decks de anato, vamos fazer esse teste

Aplicação (MEMORY §5 e MODELOS-AUTORAL C5): em deck de anatomia, o card teórico (autoral ou AnKing traduzido) de uma estrutura leva figura no verso, e a **origem da figura varia** entre as três formas de ver a mesma estrutura — esquema do Kenhub, foto de cadáver dos acervos de referência (BlueLink, AnatoKing, prancha de atlas) e a figura/foto da peça da própria lâmina. Um card por forma, não três figuras no mesmo card: a variância está no deck, não no verso. Escolher sempre a figura boa (focal, legível a 390 px, sem crédito embaixo); quando só existe uma forma, usa-se essa, sem forçar. Vale também para alguns IO, que podem alternar entre a figura do Kenhub e a peça da aula. Começa no deck UC08 an13 (peritônio) e vale para os próximos decks de anatomia, como teste combinado com Davi.

## F-20261115-CLAUDE-01 — cards grandes demais, imagem ruim e IO do Kenhub faltando na cobertura

Davi, literal (15/11, sobre o deck UC08 an13 Peritônio):

> achei uma média grande d ecards grandes, alguns com imagem zuada e faltando alguns io do kenhub, que deve ter uma cobertura abrangente das princiapsi esturturas nesse formato

Aplicação (MEMORY §2, §4 e §5; MODELOS-AUTORAL A2 e C5):
1. **Tamanho médio do card.** Não basta nenhum card estourar o limite: a média tem de ser baixa. Frente curta (o contexto mínimo que situa + a lacuna) e verso de uma a três linhas. Organizador com mais de cinco linhas vira dois. Antes de entregar, medir frente e verso de todo card próprio e encurtar os maiores, não só os reprovados.
2. **Imagem conferida uma a uma, vendo a figura.** Recorte de lâmina que entra com título, texto do slide, moldura ou caixa de texto em vez da figura é imagem ruim e não entra: recortar a figura dentro da lâmina. Toda figura é aberta e olhada antes de ir para o card, inclusive as do próprio slide.
3. **Cobertura abrangente de IO do Kenhub.** Em anatomia, toda estrutura principal da aula que exista no acervo Kenhub entra como identificação visual nesse formato, mesmo quando já há IO da peça da aula ou card de texto sobre ela; o IO do slide complementa o Kenhub, não o substitui. A regra de "uma identificação por estrutura" vale contra duplicar o mesmo formato, não contra ter o Kenhub e a peça da aula. Varrer o acervo Kenhub pelo tema inteiro (não só pelos nomes que a lâmina escreve) antes de fechar o deck.

## F-20261115-CLAUDE-02 — revisor calibrado nos comentários e nos leech, para todo o pipeline

Davi, literal (15/11):

> roda analisando os comentários que já deixei e melhoras em cards anteriores, a partir disso calibra um revisor para rodar em todo pipeline
> calibra de verdade, para ele revisar os piores padrões e deixar como gosto dos cards/decks

> compara com vários comentários diferentes e também com carsd que foram leech, para evitarmos leech

Aplicação: nasceu `config/revisor-calibrado.md`, rubrica tirada do corpus real — 714 comentários únicos de Davi em 588 cards, os 56 Modelos que ele elogiou e os 230 cards que viraram leech no Anki. Os defeitos estão na ordem de frequência medida (imagem 222 cards, verso 66, escrita 59, negrito 51, organizador 36, lacuna 34, não ensina 29, contexto/sigla 21, repetição 18, precisão 16, fora da aula 17, tamanho 13, resposta visível 16) e cada um traz caso real: o card como estava e a frase que Davi escreveu nele.

Calibração medida, não declarada, em `arquivos-trabalho/calibracao-revisor-2026-11-15/` (corpus, conjuntos, resultados e scripts): **card isolado** passou de 46% para **61%** dos defeitos pegos, de 23% para **91%** de acerto do padrão e de 25% para **14%** de falso alarme, em três rodadas cegas contra gabarito curado. Duas correções vieram da medição: falta de negrito sozinha não reprova (metade dos cards que ele aprova não tem negrito) e radical só entrega quando a frente repete a palavra sem acrescentar relação (HDAC → deacetylated é aprovado).

**Leech (seção 14):** medir mostrou que formato não prevê leech — tamanho, nº de lacunas, imagem e negrito são iguais nos dois grupos. O que prevê é **cruzamento entidade × atributo**: deck que ensina muitas entidades e cobra o mesmo atributo de cada uma (onde replica, qual enzima, qual alvo) produz pares que se misturam, mesmo com discriminador. No deck 58 (14 leeches reais), o critério levou de 6 para **10 de 14** apontados. Organizador não imuniza o avulso: avulso que repete organizador vira linha de verso ou é suspenso. A saída útil é o organizador que absorve o cruzamento, não a lista de reprovações.

O revisor único do pipeline (passo 5.1, `config/revisor-unico.md`) agora lê a rubrica calibrada antes de julgar e devolve também `risco_leech` priorizado e as métricas do deck.

## F-20261115-CLAUDE-03 — rodar os Tabs que faltam, com mais profundidade que o padrão de 13/11

Davi, literal (15/11):

> roda os tabs que faltam
> aprofunda bem, tem que ser mais do que tem sido

Aplicação: (1) Revoga a F-20261113-CLAUDE-06 (Tabs pendentes): o executor volta a gerar os Tabs (passo 5.3) e os gates rodam sem `NEBLI_SEM_TAB`. (2) `config/explicacao-tab.md` ganha um nível acima do de 13/11: fundamento dois níveis abaixo (causa física/química/estrutural), nenhum elo implícito no segundo parágrafo e número de referência do livro quando houver, duas previsões opostas no terceiro (perturbação experimental/fisiológica antes de doença; UC01 sem clínica), o experimento clássico quando o livro o conta, e ligação com a matéria vizinha. O Tab pode crescer, mas só por elo, previsão ou ligação. (3) Gerados os Tabs faltantes (ausentes, alterados, marcados revisar) de `deck:NEBLI*` com `--pendentes --backend claude`, Opus, lotes de 10; Tabs válidos antigos preservados. MEMORY §5 e §8 reescritos.

## F-20261115-CLAUDE-03 — revisor: pegar mais defeitos, cruzar revisores, simular o gosto; prioridade indução, negrito e imagem

Davi, literal (15–16/11):

> pode manter organizador e avulso, isso não é tão ruim
> confere com mais, para o agente ficar melhor / pesquisa no reddit e no github como fazer melhor / quero que aumente quantidade de defeitos pegos / testa cruzar dois revisores sonnet e um opus organiza / testa 3 / testa formas para relmente ser uma forma de revisar que simula o que gosto e deixa próximo aos dekcs que já elogiei

> trabalha em melhorar eles, vai testando várias coisas que a internet diz que podem ajudar até chegar a uma boa configuração / pdoe tentar ensinar eles melhor, com mais exmeplo... sei lá / dá seus pulos para chegar em 80% dos defeitos e falso alarme só em 10%

> principal que tem pegar: indução ruim, negrito zuado e imagem ruim (imagem repetida em mts cards, deixando de agregar, imagem ruim, faltando imagem...)

> tudo que já deixei comentado tem que ser pego pelos revisores, tem que ser como se eu tivessse analisando os cards

Aplicação: (1) organizador e avulso convivem (rubrica §14 corrigida). (2) Revisor passa a julgar o card inteiro — frente, verso, negrito no HTML e toda figura aberta — com duas lentes (checklist binário com evidência + simulação de Davi), gravidade grave/leve em vez de organizador cortando, e entrada medida por `nebli.revisor_entrada` (lint, figura repetida, 4 vizinhos de `config/revisor-casos.json`). (3) Medido e registrado em `arquivos-trabalho/calibracao-revisor-2026-11-15/RELATORIO.md`: **a meta de 80% / 10% não foi atingida**; prova final de texto 80% dos defeitos com 35% de alarme, ou 44% com 5%; card vivo 73% dos marcados. Faltam rótulos de Davi para "este eu aprovo" e para o motivo de cada comando de imagem/comentário; com eles a calibração continua.

## F-20261115-CLAUDE-04 — UC02 começa pela Anatomia: Kenhub IO de toda estrutura, AnKing, cloze do slide por último; imagens sem repetir

Davi, literal (15/11):

> quero começar a uc02 planejando-a
> vamos fazer primeiros os decks de anato
> para eles, quero que sigamos na seguinte linha: se possível, não repetir imagens, para dar variedade
> cobrir cadáver quando for útil
> prioridade para kenhub (tem que ter IO de todas as estruturas que estão na aula)
> em segundo lugar, anking (pode ter também um pouco de clínica e uma boa quantidade de coisas que conseguir puxar diretamente relacionadas)
> em último, cloze do slide
> imagem do slide, quando útil, pode entrar como organizadora?
> quero completude também em todos os decks e que vc nn crie autoral para algo que é anking puxável

Aplicação: plano proposto a Davi na mesma conversa (ordem 01 → 06, suspensos); regra no MEMORY §5 a reescrever depois da resposta dele sobre os pontos abertos (o que conta como imagem repetida no IO; teto da clínica; imagem do slide como organizadora).

Davi, literal (15/11, resposta aos pontos abertos):

> não, mas gosto quando vc adapta uma imagem para ela ter vários destaques, digo, várias setas que apontam para coisas diferentes, para assim podermos realmente dar sentido às coisas de uma vez
> nesse sentido, cria um deck do kenhub em referência externa com as imagens do kenhub que já tem esse sistema de vária setas https://www.kenhub.com/pt/dashboard para poder puxar. vai ser útil para de vez em quando entrar no verso de um card
> clínica pode ser um pouco mais, desde que jseja algo extremamente central e associado à aula e não uma coisa específica de uma doença um pouco relacionada
> pode criar o deck do kenhub, garantir que puxou essas imagens faltantes, garantir que sairá bom e começar

Aplicação: (1) mesma ilustração de base com destaque diferente não conta como imagem repetida; (2) figura com várias setas/rótulos é desejada (dá sentido ao conjunto de uma vez) e pode entrar no verso de card; (3) deck de referência das figuras de atlas do Kenhub com vários rótulos em Referência externa, para puxar; (4) clínica em anatomia da UC02: um pouco acima de 5%, só o que é central e ligado à aula, nunca detalhe de doença apenas relacionada; (5) começar a UC02 Anatomia pela aula 01.

## F-20261115-CLAUDE-05 — Calibrar negrito e imagem: variedade, e negrito que dá importância ao que importa

Davi, literal (15/11, depois do resultado 50%/19% da calibração v7 e da oferta de uma página para ele rotular cards):

> não, tenta calibrar negrito e imagem
> é importante variedade e que dê importância para o que importa com negrito

Aplicação feita e **descartada no mesmo dia** (ver abaixo): régua de negrito contra o AnKing e painel de variedade de figura no `nebli/revisor_entrada.py`, com regra no MODELOS-AUTORAL C1, no `config/revisor-calibrado.md` e no MEMORY.

Davi, literal (15/11, ao ver o resultado):

> tira isso do revisor, descarta, não ficou bom

Aplicação: tudo revertido — `nebli/revisor_entrada.py`, `config/revisor-calibrado.md`, MODELOS-AUTORAL e MEMORY voltaram ao estado do commit `e3c69ce`; nenhum `revisor-painel.json` no pipeline. As medições ficam só como registro em `arquivos-trabalho/calibracao-revisor-2026-11-15/RELATORIO.md`, sem virar regra. Não reintroduzir régua de contagem de negrito nem painel de figura por deck sem pedido novo de Davi.

## F-20261115-CLAUDE-06 — Anatomia: várias setas para relação, destaque individual para estrutura; Kenhub em IO antes de cloze do slide

Davi, literal (15/11):

> tem que avaliar quando é melhor várias setas (imagens do kenhub) e quando é melhor dar destaque numa estrutura
> varia do objetivo pedagógico do card
> para ensinar uma estrutura é melhor individual, para ensinar relação é melhor com várias setas
> NÃO TÁ DANDO CERTO ENTRAR NO KENHUB
> prefira cloze do kenhub em io do que cloze do slide, sempre

Aplicação: MEMORY §5. (1) A figura segue o objetivo do card: identificar uma estrutura = figura com um destaque só (IO do Kenhub); ensinar relação, conjunto ou comparação = figura com várias setas (Atlas rotulado). (2) Onde o Kenhub tem a estrutura ou o termo, entra o card do Kenhub em IO, sempre, no lugar de cloze ou IO feito do slide; o slide só cobre o que o Kenhub não tem. (3) Login do Kenhub falhou na tentativa de Davi: diagnosticar o comando.


## F-20261116-CLAUDE-01 — rodada de comentários de 15–16/11: IO com comentário AnKing, sem hífen no verso, negrito que discrimina, imagem sem repetir

Davi, literal (pedido, 15/11): “roda corrigindo todos os comentários / Observa bem os exemplares anterior e cadastra esse como novos, o que for bom e ruim / quero qualidade / ajusta o que falei dos comentários no kenhub também, é importante”; (16/11) “os de imuno da p4 pode deixar, tem outra conversa arrumando”.

Falas nos cards (todas literais em `arquivos-trabalho/comentarios-2026-11-15/RODADA.json`): “TODOS OS IO TEM QUE TER COMENTÁRIO EMBAIXO, FAZER PARA OS QUE JÁ ESTÃO NO NEBLI E PARA OS QUE SÃO KENHUB AINDA”; “esse tipo de card pode ter um comentário sobre a funcionalidade daquela estrutura, umas 5 palavras embaixo, coisa pouca, agregaria; coloca para todos os do kenhub com IO, na formatação anking”; “OS COMENTÁRIOS DOS IOS TEM QUE SER PADRÃO ANKING, EM FORMATAÇÃO E CONTEÚDO”; “TROCAR POR IMAGEM KENHUB: PARA IO, O ‘E’, DE ESCRITA RUIM, SIGNIFICA TROCAR PRO KENHUB”; “tirar esse - dos comentários sempre”; “EXCESSO DE NEGRITO, COLOCA GATE CONTRA ISSO”; “NEGRITO ZUADO: melhorei”; “trocar imagem, para não ficar repetindo entre cards”; “nesses cards que fala de percurso, dá para colocar imagem do kenhub indicando cada nome… faz isso para todos do deck”; “tá faltando vários IOs nesse deck, de coisas que estão em apostila de veterano, tipo vascularização”; “poderia agregar um conhecimento melhor no comentário, explica o porquê… coloca como exemplar”.

Aplicação: MODELOS-AUTORAL C1 (negrito na palavra que discrimina, inclusive a lacuna como nas duas edições de Davi; gate `excesso_negrito` também por linha), C3 (verso sem hífen, gate `verso_com_hifen` no gate 7 do v20; exemplar do porquê do número), C3b novo (comentário embaixo de todo IO: `nebli/io_comentario.py` gera, aplica e verifica), C5 (imagem repetida, percurso com atlas rotulado, “E” em IO = Kenhub), §T1 e §T4 com Modelos novos. Deck UC07 aula 06 recebeu os IO do Kenhub que faltavam (seios e veias, cisternas, abertura lateral) e a ordem foi refeita.

## F-20261115-CLAUDE-07 — mucosas raso; engordar os exemplares de card e de deck; revisar o deck inteiro contra as provas P3/P4

Davi, literal (15/11):

> deixei vários comentários no deck de imunidade das mucosas, que é um deck que sinto que ficou raso: faltou coisa nele, aprofundar alguns mecanismos, alguns assuntos laterais, puxar ankins e realmente abordar bem o que cai na prova
> mt negrito zuado, imagem ruim, card superficial, comentário mal escrito também
> revisa o deck inteiro e ajusta para subir a qualidade dele, fazendo-o ser mais completo, coerente, aprofundado como deck e com cards melhores individualmente
> sinto que poucos exemplares tem sido lidos no pipeline também, engorda esse arquivo com vários feedbacks que já dei para vc e deixei no anki, de coisas que gostei, não gostei
> tanto para o deck ocmo um todo quanto para o card individual
> foco em engordar os exepmlares, deixar mais completa a indicação do que é um bom deck/card, como era antes, mas não tanto - ainda generoso.
> depois arrumar o deck de imunidade das mucosas
> olha todas as provas da p3 e p4 para compara também e adicionar coisa s que podem ser adicionadas

Comentários dele no deck (literal): “deck ficou raso / faltou coisa no deck que cai na prova também, relações de livro/material de veterano/ prova / é essencial complementar” (1791780602055); “AO INVÉS DE ESTATAR UM FATO, SERIA MELHOR EXPLICAR COM UM CLOZE DE QUALIDADE” (1794313585305); “OS CARDS DESSE DECK FICARAM RUINS, PODERAIM EXPLICAR E PÔR CLOZE, AO INVÉS DE PUXAR UMA FRASE E POR ISSO PÔR CLOZE” (1794313585558); “não precisa ser organizador, só um car dnormal para explicar o mecanismo serviria perfeitamente” (1794313584255); “card não fica claro, tem que ser mais explicativo, tá saindo zuado” (1794313587358); “não ficou nada claro aqui” (1794313587889); “não ficou claor” (1791780605649); “negrito ruim / / bom conteúdo” (1794313586606); mais comandos de imagem, comentário e escrita em 14 notas.

Aplicação: (1) MODELOS-AUTORAL engordado com os X e comentários ainda não registrados (Parte E: exemplares e anti-exemplares novos por defeito, com fala literal e nid) e GUIA-4 com exemplares e anti-exemplares de deck (mucosas raso como anti; cicatrização, embrio e anato UC08 e hipersensibilidade como modelos). (2) Deck 67 revisto inteiro a partir do vivo: todas as P3/P4 de UC03 (2015–2025) lidas; cinco questões de mucosa (2017 P3 1.4, 2018 P3 5.6, 2024 P3 1.7, 2025 P3 2.2 e 2.4/2.5) e o flashcard de veterano viram itens; cards que só estatavam fato reescritos com mecanismo + lacuna; duplicados retirados; figuras repetidas trocadas. Corrida `arquivos-trabalho/revisao-im67-mucosas-2026-11-15`.

## F-20261116-CLAUDE-02 — UC07 para a prova: deck vasto, liberado = o que as fontes cobram; todo o Kenhub de neuro; organizador ≤ 3 lacunas; comentário PT em todo IO; IO cabe na tela

Davi, literal (16/11):

> quero ficar bem preparado para a prova da uc07
> quero que façamos uma varredura em todo o material de veteranos + exercícios que achei e estão no drive + provas anteriores + imagens que deixei no drive de esturturas importantes
> o que for mencionado nessas coisas quero que tenha card e esteja dessuspenso
> quero que o deck da uc07 seja extremamente vasto em abragência e o nosso filtro do que estudar por enquanto, até a prova, seja o que está dessuspenso, que é isso desses materiais que devo aprender logo
> o que for detalhe do detalhe dessas coisas deixaremos suspensos
> para estruturas que preciso conhecer, sempre é bom que tenha elas como IO do kenhub, com o que vier do ankign e com o que mais for útil para aprender (até autoral para algumas, para compreender certas coisas mencionadas na aula/apostila)
> uma das coisas é: tudo de neuroanato do kenhub tem que estar no nosso deck + aquilo do anking útil ocnforme a aula + autoral para o que mais sobre que é necessário para provas/exercícios/material de veterano
> segue a lógica dsa bandeiras / verde - io / azul - anking / Rosa - autoral
> organizador também vamos limitar para 3 clozes por card, mais que isso quebra em vários cnotasnotasards com quantidade similares de cards
> também quero adicionar um comentário sobre algo não tratado em nenhum card do deck para cada IO do kenhub, assim aumentamos a área de conteúdo coberta por deck
> manter comentário simples, padrão naking, de algo só

Respostas às perguntas (16/11): escopo = tudo dado até agora + Sistemas neurovegetativos (SNA); Kenhub = figuras (IO) + frases dos quizzes, tudo no deck, liberado só o que as fontes cobram; comentário no Extra, em português (“para comentário no kenhub lembra de manter a formatação”); sem IO feito das figuras do Machado das mesas; sobre o comentário em inglês gravado em 15–16/11: “troca pra pt e ajusta a formatação para sempre aparecer sem eu ter que descer o card com mouse / quero só ver a imagem e o comentário na tela inteira o maior possível”.

Aplicação: REGRAS-UC07 § “Preparação para a prova (16/11)”.

## F-20261116-CLAUDE-03 — UC02 Anatomia: fundir clozes (c1 + c1), imagem do Kenhub nos cards, cobrir tudo do slide, do material guia e da prova (com gate)

Davi, 16/11, com as aulas 01 a 05 de Anatomia da UC02 instaladas e a 06 em montagem (literal):

> para a uc2, ainda sinto que mts clozes poderiam sre alocados de forma mais esperta, para que possamos ter a mesma quantidade de informação com menos cards, deixando menos tempo.
> portanto, duas coisas principais para os cards da uc02: que funda alguns clozes (c1 + c1 ao invés de c1 + c2), nos casos que cabe
> alguns cards faltam imanges, coloca em vários card de anatomia alguma imagem, de preferência kenhub, de acordo com o que o card precisa
> também acho que faltou algumas estrututras em certos decks, o material guia além do slide e o slide devem ter tudo que está ali + tudo que há na prova de anato coberto
> o kenhub cobre tudo, mas às vezes o deck não aborda realmente tudo desses materiais (tem que ter gate contra isso)
> continua até o fim o que estava fazendo e adereça isso

Aplicação: MODELOS-AUTORAL §C4b (índice único por padrão na frase de duas lacunas); MEMORY §5 (imagem em card de anatomia, Kenhub primeiro) e §3 (toda estrutura do slide, do material guia e da prova de anatomia tem card); gate funcional `nebli.estruturas` (estrutura do Kenhub citada nas fontes da aula e ausente do deck reprova, salvo motivo declarado). Vale para a aula 06 antes de instalar e, em seguida, para as aulas 01 a 05 já instaladas.


## F-20261116-CLAUDE-04 — deck de peritônio não cobriu tudo do slide, das notas e do material extra

Davi, literal (16/11):

> ajusta o deck de peritônio, que não abordou tudo do slide + notas + material extra

Aplicação: revisão pós-entrega do deck UC08 Anatomia 13 (Cavidade abdominal e peritônio) partindo do deck vivo, pela regra já escrita (MEMORY §8 e F-20261113-CLAUDE-01/03): reler lâmina a lâmina o slide da aula, as perguntas orientadoras e o roteiro (as "notas" da aula), o material extra (Prática de Anatomia II e Moore) e cobrir o que ficou de fora, com o gate `nebli.estruturas` (F-20261116-CLAUDE-03) rodado na corrida de revisão. Nada de regra nova: o que faltou foi cumprir a cobertura por fonte que o pipeline já exige; o caso entra no GUIA-4 §3 como anti-exemplar de deck de anatomia com fonte lida por alto.

## F-20261116-CLAUDE-05 — UC02 Anatomia: classificações morfológicas dos músculos e principais artérias e veias com card do Kenhub

Davi, literal (16/11):

> para musculo faltou também mencionar as classificações morflógicas dos músuclos, tipo circular, forma ads estriações, ... esse tipo de coisa, que tem no slide e material extra
> para vasos, faltou mencionar as principais artérias e veias, para ter card do kenhub disso, pelo menos as principais (tipo a umeral...)
> continua e faz isso depois

Aplicação: (1) Anatomia 04 (músculos): toda classificação morfológica do slide e do material extra (forma do músculo, arranjo e direção das fibras, número de ventres e de cabeças, tipo de inserção, músculo circular) tem card, com um músculo de exemplo em IO do Kenhub por classe; (2) Anatomia 05 e 06 (vasos): as principais artérias e veias de cada região têm IO do Kenhub, mesmo quando o slide só as mostra na figura (a "umeral" de Davi é a artéria braquial); (3) regra escrita no MEMORY §3, junto da cobertura de anatomia. Interpretação do executor: "principais" = os troncos de cada segmento (aorta e ramos do arco, eixo do membro superior e do inferior, ramos viscerais da aorta abdominal, cavas, braquiocefálicas, jugulares, eixo venoso dos membros, safenas, porta e ázigo), não todos os ramos.


## F-20261116-CLAUDE-03 — profundidade: card que explica o porquê; cobertura completa no planejamento; mais AnKing HY

Davi, literal (16/11):

> quero que no pipeline seja reforçada a profundidade do deck, que tem vindo com mts cards descritivos superficiais e não tem coberto de forma completa tudo
> pé pra ser mais que realmetne epxlica, quando autoral. é necessário isso. card superficial não me agrega entendimento do pq
> pode puxar mais anking hy tbm
> também não tá cobrindo todo o material da aula (arrumar isso no planejamento e na revisão, para o planejamento ser completo e a revisão só garantir), deixando coisas de fora

Medido no deck 78 Carcinógenos biológicos (16/11): transcrição de 110 páginas → 11 itens; segundo bloco de lâminas (52 páginas) → 3 itens; 17 AnKing × 56 autorais; o gate 3 só exigia ≥ 1 item por arquivo lido.

Aplicação: (1) `nebli/lista.py` versão 2: esqueleto com uma linha por página dos arquivos da aula; gate 3 exige cada página da aula e de cada `trechos` declarado (UC, prova, livro) com item ou motivo em `paginas_sem_conteudo`, e `porque` (≥ 30 caracteres) em todo item T1–T4/T7. (2) Gate 5: `busca/varredura-anking.json` com as seções do tema e decisão de todo HY 1–3 (entra por padrão; fora com motivo). (3) Gate 11: todo autoral com `profundidade: explica|descreve`, descritivo corrigido. (4) Revisor único passa a conferir a completude (falta sai com a página pulada) e a julgar a profundidade. (5) MEMORY §2 e §4, MODELOS-AUTORAL A1b, GUIA-4 §3b, pipeline. Testes em `nebli/tests/test_gates_v20.py` (4 novos). Corridas abertas antes (lista sem `versao`) seguem a regra antiga. Pipeline e revisor anteriores em `arquivo/2026-11-16-profundidade/`.

## F-20261116-CLAUDE-04 — sempre: gates + planejamento + revisão, em etapas consecutivas; avisar todas as conversas

Davi, literal (16/11):

> garante que isso vai acontecer sempre com gates + revisão e planejamento sempre no pipeline, que deve ocorrer em etapas
> avisa para todas as conversas o nível de profundidade que quero, que quero sempre planejado e revisado tudo da aula, para cobrir bem tudo e que quero isso em etapas consecutivas sempre no pipeline, organizadas já o que são e de forma funcional

Aplicação: (1) lista versão 2 obrigatória: só escapa corrida com lista congelada antes de 16/11 (`lista.CORTE_V2`); gates 5 e 11 seguem a mesma regra. (2) `gates_v20.ETAPAS` + `exigir()`: busca e build recusam sem etapas 1–3 verdes; `revisor_entrada` recusa sem 1–4; `apply.py` já recusava sem 1–5. `python3 -m nebli.gates_v20 <corrida>` mostra a etapa e o que falta. (3) Tabela das etapas no topo do pipeline; CLAUDE.md (lido por toda conversa) e `/deck-aula` com o nível de profundidade. (4) Aviso enviado às conversas abertas. Testes: `nebli/tests/test_gates_v20.py` (16).


## F-20261117-CODEX-01 — todos os comentários e QWER, aplicar no fim

Davi: “conserta os comentários do anki todos e adicionar gates para tudo que sinalizei, especialmente negrito e escrita ruim”; “CORRIGE TODOS OS FEEDBACKS PENDENTES, SEJA COMENTÁRIOS SEJA COMANDO DE QWER, QUE DEIXO PARA VC SE GUIAR”; “aplica no fim, depois de deixar tudo pronto, porque estou suando o claude também”; “continua até o fim sem pedir permissão”.

Regra no MODELOS-AUTORAL B3/C1 e GUIA-1; implementação em `nebli.revisao_feedback`, qualidade_comentarios, gates_v20 e rodada_comentarios. Parecer vinculado ao texto final, alternativa plausível por lacuna e função de cada destaque; comandos exigem evidência da dimensão cumprida. Propostas preparadas fora do Anki e comparação do vivo antes da janela final de escrita. Correção do executor não é aprovação de Davi.

## F-20261119-CODEX-01 — profundidade nos avulsos

Davi: “quero que sejam realmente bastante cobertos, não necessariamente criar só um card do asssunto, cobrir o assunto todo com profundidade / se necessário, fazer organizar também / além disso, quero que anking seja prioridade sempre”. Exemplos: toda a tabela de Virologia, processo inteiro de CRISPR, cada impressão do fígado em IO e nomenclatura conforme o slide.

Aplicação: regra em MEMORY §2 e na skill completar-deck-por-temas. Conferência desta rodada em `arquivos-trabalho/avulsos-doc-estudo-2026-11-19/retorno/RESULTADO.md`.

## F-20261119-CODEX-02 — memória progressiva de comentários e comandos

Davi: “também tem que ter uma memória progrssiva, para nas próximas conversas vc saber precisamente o que falei, o que vcj á corrigiu, como era nates e como melhoroou...”.

Aplicação na skill de correção de comentários e no MEMORY §8. A abertura registra o comentário original e os campos antes da correção. A rodada documenta o depois conferido, a melhoria, a evidência por marcação e a validação de Davi. A consulta `python3 -m nebli.historico_comentarios <NID ou termo>` recupera o histórico das rodadas disponíveis, mantendo lacunas onde o registro antigo é incompleto.

## F-20261119-CLAUDE-01 — Tabs pausados para os cards que estão sendo feitos agora

Davi, literal (19/11):

> não precisa rodar tabs para nenhum card sendo feito por agora
> deixa isos para todas as conversas

Aplicação: nenhuma conversa gera Tab (`nebli.explicacoes gerar`) para card novo ou refeito até Davi liberar; revoga, por ora, a F-20261115-CLAUDE-03 (“roda os tabs que faltam”). O gate do Tab fica “pendente por decisão de Davi” enquanto existir `config/tabs-pausados.json` (`nebli/gates.py`, o mesmo efeito do `NEBLI_SEM_TAB=1`, sem depender da variável); a entrega não espera Tab. Regra no CLAUDE.md (lido por toda conversa), no MEMORY §8, no pipeline (etapa 6) e no UC02-JANELAS. Para liberar: apagar `config/tabs-pausados.json`.


## F-20261119-CODEX-03 — IOs que não aparecem

Davi: “roda a correção de comentários conforem as skills” e “conserta todos os Ios que não estão aparecendo também”.

Aplicação: confrontar a grafia das referências de mídia com o nome real na coleção, recuperar arquivos idênticos quando faltam e testar a sobreposição nos dois lados. O instalador do Kenhub gera máscaras com nomes em minúsculas e confere o nome devolvido pelo Anki. Caso 1792338878331 em MODELOS-AUTORAL §C5.

## F-20261120-CODEX-01 — cada Tab ensina a fundo o que aquele card cobra

Davi, literal (20/11):

> seguinte: os tabs tem ficado ruins
> quero que o foco de um tab seja o seguinte: ao lê-lo compreendo profundamente em específico aquele card
> quero que tenha, portanto, uma revisão do contexto prévio, explicação do mecanismo do card e aprofundamento em temas relacionados diretamente com o card
> pode aprofundar muito
> grava isso como padrão sempre que for gerar cards

Aplicação em MEMORY §5 e §8, MODELOS-AUTORAL §C3, pipeline §5.3 e GUIA-EXPLICACOES-TAB. O prompt compartilhado de Claude e Codex em `config/explicacao-tab.md` orienta os três parágrafos para os pré-requisitos, o mecanismo ou a relação exata e os desdobramentos diretamente ligados ao alvo de cada card. A extensão acompanha o raciocínio. Previsões, experimentos, números e conexões entre disciplinas entram pela contribuição ao alvo. A conferência lê o par card+Tab e julga se dá para reconstruir a resposta e explicar o seu porquê. A pausa de geração automática segue vigente.

## F-20261120-CLAUDE-10 — UC02: sem esperar o Kenhub, figura de outra fonte

Davi, literal (20/11), sobre a pendência do login do Kenhub (38 unidades sem figura de atlas, rótulos em português, marca d'água):

> pode deixar kenhub com imagens de outras fontes, então

Aplicação: a pendência do Kenhub sai da fila. Ninguém pede login nem tenta contornar o reCAPTCHA. Estrutura sem figura no Kenhub local ganha figura de outra fonte real e focal (lâmina da aula, livro, atlas aberto, Histology Guide), com a mesma barra de imagem. Os Kenhub já instalados ficam como estão, com a marca preservada.

## F-20261120-CLAUDE-01 — recapitular o que Davi quer e consolidar como etapas funcionais; seguir a UC03

Davi, literal (20/11):

> seguinte, quero continuar os decks da uc03 pelos últimos que tive
> primeiro faz uma recaptulação para essa conversa e para as próximas para compreender o uqe quero, o padrão o nível de qualidade, onde estamos e os principais feedbacks que mandei atualmente
> no fundo, quero que vc conolide bem essas coisas como etapas funcionais do pipeline
> depois, vamos seguir com a uc03
> daí vc me dá um recap do que fez, do que compreendeu, do que irá fazer para uc03 e eu aprovo

Aplicação: tabela “o que Davi quer → etapa → trava” no topo do pipeline (EXECUCAO-DECK-AULA). Três regras que só existiam no texto viraram trava funcional, com teste, para corrida com lista congelada desde 20/11 (`gates_v20.CORTE_20_11`): média do deck ≤ 45 palavras por autoral (gate 7; F-20261115-CLAUDE-01), figura repetida entre autorais (gate 8; GUIA-4 §3b.5) e conferência final registrada sem item sem card (gate 12; F-20261112-CLAUDE-12). Testes em `nebli/tests/test_gates_v20.py` (19/19). UC03 P4 restante aguarda aprovação de Davi.

## F-20261120-CLAUDE-03 — negrito/sublinhado que chamam atenção ao bater o olho; UC03 aprovada; oncogenes profundo; muito AnKing

Davi, literal (20/11, em resposta ao recap):

> aprende que o negrito e sublinhado devem direcionar o olhar para aquilo mais importante do card, que deve me chamar atenção ao bater o olho. porém, não pode ter em excesso
> já tem vários exemplares que ensinam isso, aprende
> o que for de metástase deixa associado na uc02 e puxa pro deck atual, cabe mais
> pode entrar liberado
> pode manter a ordem que está sendo dita
> para oncogenes, pega bibliografia de BM e aprofunda bem em todos os mecanismos, quero que tenha tanto cards para levar para a vida com o que é importante (anking e organizadores do processo, por exemplo), qunato cards para decorar bem mecanismos específicos.
> ainda não vamos encurtar os longos, só daqui um tempo
> para todos os decks tenta puxar mt anking

Aplicação (código -03: o -02 ficou com a outra conversa): MODELOS-AUTORAL C1 (teste “ao bater o olho”, com as edições dele como modelo); MEMORY §2 (metástase da UC02 mora no deck 82 e segue associada à UC02) e §4 (muito AnKing em todo deck). UC03: 76 → 79 → 81 → 82, liberadas. 76 com bibliografia de Biologia Molecular lida e duas camadas de card: os de levar para a vida (AnKing, organizadores do processo) e os de mecanismo específico. 75/77/78 não se encurtam agora.

## F-20261120-CODEX-02 — fechar o Tab aprofundando o alvo oculto

Davi, após ler as sete propostas:

> ótimo, adiciona só um parágrafo no final que aprofunda especificamente na palavra/estrutura do cloze (se tiver mais de um pode ser mais de um)

Os três parágrafos anteriores ficam como aprovados. O fechamento acrescenta um detalhe específico da palavra, estrutura ou resposta ocultada. Vários alvos do mesmo card podem receber parágrafos próprios. Prompt, MEMORY, guia e pipeline atualizados. O gerador aceita a partir de quatro parágrafos corridos.

## F-20261120-CODEX-03 — abrir no cloze, com mecanismo ou contexto específico

Davi, após o lote de dez:

> primeiro parágrafo ruim
> tab mt genérico, é bom quando explica o mecanismo todo e os detalhes mecanísticos
> às vezes a explicação boa está mais em dar contexto que forçar lógica causal
> queroq ue sempre o primeiro parágrafo seja o do cloze específico
> faz mais 5 para eu aprovar, esses tão fracos. foco em ajustar isso do genérico e lógica causal fraca
> pode usar mais tópicos em vários tabs

A abertura agora nomeia e situa o alvo exato. O desenvolvimento percorre os elos do mecanismo quando há causalidade pertinente e dá contexto específico quando a resposta é anatômica, descritiva ou quantitativa. Tópicos são aceitos no desenvolvimento. O fechamento sobre o alvo continua em prosa. Padrão aplicado ao prompt, à memória, ao guia, ao pipeline e ao validador.

## F-20261120-CLAUDE-11 — revisão profunda deck a deck (UC02, depois UC01), revisor que aprende

Davi, literal (20/11):

> prepara uma revisão deck a deck que vai cruzar todo o mateirla, avaliar completude do deck (sinto que vários decks ficaram rasos) e consertar tudo
> também vai avaliar autoral para os problemas mais comuns, vai se usar do agente revisor que já temos razoavalmente consolidado como consultor (lembra que o agente é programado para aprender conforme trabalha, com tudo ele deve aprender, algo que deve estar nas instruções dele e deve ser erealizado. deve aprender mt para as próximas sessões stambém).
> ou seja, vamos avaliar: qualidade dos clozes, negrito e sublinhado, qualidade do deck como um todo, qualidade dos IOs, se dá para puxar mais anking daquilo e qualidade das imagens
> prepara para rodar com profundidade para todos os decks da uc02 (e depois da uc01)
> foco nisso da profundidade

Aplicação: rota [REVISAO-PROFUNDA-DECKS](REVISAO-PROFUNDA-DECKS.md) (passos 0–9, contrato dos pareceres, ordem UC02 → UC01, prompt de sessão); regra no MEMORY §8; ferramenta `nebli/revisao_profunda.py` (`abrir`, `mesclar`, `verificar`, `painel`) com testes (`nebli/tests/test_revisao_profunda.py`); `rpe_instalar` recusa instalar plano refeito sem a mescla de três vias (spec antes × spec depois × vivo), porque o rebuild desfazia correção feita só no vivo (testado na Histologia 09: 7 campos preservados). Aprendizado do revisor: agente `.claude/agents/revisor-mestre.md`, seção “Aprendizado contínuo” em `config/revisor-mestre.md` e arquivo cumulativo [APRENDIZADO-REVISOR](APRENDIZADO-REVISOR.md), semeado com as 15 correções da formatação final de 20/11; a trava exige a seção do deck com ≥ 3 lições e o parecer ligado à versão lida. Números -10 e -11 para não colidir com a outra conversa do mesmo dia.

## F-20261120-CODEX-04 — aprofundamento lateral pontual e tópicos opcionais

Davi, após o lote de cinco:

> gostei bem mais, só não força tópico onde não dá, ligação casual zuada e tira esse parágrafo final, dando espaço para sempre aprofundar em algo pontual lateral (aprofundar é diferente de ser abragente, foca em uma pequena coisa lateral e explica bem

O aprofundamento escolhe um detalhe lateral diretamente ligado ao cloze e o desenvolve. A ligação pode ser espacial, comparativa ou contextual. Causalidade exige sustentação. Os tópicos entram quando ajudam. O aprofundamento pode ser o último bloco. A regra substitui o fechamento obrigatório da F-20261120-CODEX-02. Aplicação no prompt, MEMORY, guia, pipeline e validador.

## F-20261120-CLAUDE-12 — rodada de comentários: corrigir tudo, os mesmos defeitos em outros cards, aprender; revisor aprende junto

Davi, literal (20/11):

> ARRUMA TODOS OS COMENTÁRIOS, COMANDOS E PENDÊNCIS QUE DEIXEI NO ANKI USANDO A SKILL DE CORRIGIR COMENTÁRIOS E JÁ PASSANDO PARA O AGENTE DEVIDO O FEEDBACK PARA ELE MELHORAR
> APLICA NO FINAL, TÔ USANDO O ANKI
> pode corrigir tudo bem, inclusive os mesmos defeitos em outros cards que vc perceber
> também aprende para não errar mais isso
> pode aplicar no anki, não estarei usando

Aplicação: rodada `arquivos-trabalho/comentarios-2026-11-20` (98 pendências: 63 da rodada de 19/11 + 35 novas), varredura dos mesmos defeitos além dos nids comentados, padrões novos no MODELOS-AUTORAL e lições do revisor no APRENDIZADO-REVISOR (agente revisor-mestre).

## F-20261120-CODEX-05 — imagem no Tab quando ela ajudar a explicação

Davi, após a rodada de cinco:

> queria que desse para colocar imagem também, tiop para a do forame intervertebral
> ajusta para ser possível no tab
> gostei de como ficou a explicação agora

O Tab aceita imagens conferidas da mídia do Anki, com texto alternativo e legenda opcional depois da abertura. O vínculo é por card e hash dos campos. O exemplo é o card 1792697136054, com o próprio destaque do Kenhub da nota. Operação no GUIA-EXPLICACOES-TAB.

## F-20261120-CODEX-06 — modelo aprovado e geração dos Tabs faltantes

Davi: “deixa isso padronizado como modelo para todos os tabs / se precisar melhorar algo aviso / já gera todos os que faltam”.

O Tab do forame intervertebral fica como modelo no prompt, no MEMORY e no guia. Imagens entram quando ajudam diretamente a explicação. Geração pontual dos pendentes do NEBLI, incluindo associados, com os válidos preservados.

## F-20261120-CLAUDE-13 — remover o painel de projeção; skill de comentários com varredura lateral e feedback ao revisor

Davi (20/11): “não é para ter limite, porque vou colocar mais cards com o tempo / ficou ruim, só apaga o addon de stats como um todo do anki / depois, corrige todos os comentários com a skill de corrigir comentários e adiciona para ela sempre dar feedback ao revisor consultivo do pipeline de criação de deck e que ela sempre verifique cards próximos que podem ter o mesmo erro (verificação de uma ampla gama de cards. um card pode passar até 3 vezes por uma verificação dessa, depois pode dá-lo como pronto. pode rodar para todos os cards não prontos a cada vez que rodar a skill e quiser ver os erros laterais. caso sejam muitos, prioriza os mais próximos e deixa organizado para as próximas sessões conseguirem ir passando por todos de uma vez / continua”.

Regra reescrita no lugar: skill `correcao-de-comentarios` (seções Varredura lateral e Fechar), `nebli/varredura_lateral.py` (registro `flashcards/projeto/VARREDURA-LATERAL.json`), travas em `nebli.rodada_comentarios.verificar` (rodadas com `"varredura_lateral": 1`). Painel de projeção: `arquivo/2026-11-20-projecao-removida/`.

## F-20261120-CODEX-07 — Tabs nas férias e complemento NEBLI para outras pessoas

Davi pediu exemplos dos Tabs no chat, a regeneração de todos conforme o novo modelo nas férias e um plano para desenvolver e publicar um complemento NEBLI com os módulos próprios, os comandos e acesso aos Tabs para outras pessoas.

Regeneração geral registrada no MEMORY §8. Proposta para computador, pacotes por UC e acesso em celulares no ADD-ON-NEBLI. Publicação fica para depois do piloto.

## F-20261120-CODEX-08 — Tabs mais longos e precisos, calibrar antes de regenerar

Davi pediu primeiro parágrafo exatamente sobre o cloze, fatos afirmados diretamente, relações causais apenas quando sustentadas, tópicos conforme a necessidade e profundidade com cerca de quatro parágrafos por Tab em média. Pediu reescritas no chat para aprovar e usar como exemplares, seguidas da regeneração de todos os Tabs existentes.

Aplicação no prompt, MEMORY §5 e §8, guia e instruções anexadas pelo gerador. Quatro parágrafos são uma referência editorial, com extensão variável e tópicos opcionais. Registrar como exemplar apenas o texto que Davi aprovar.

## F-20261120-CODEX-09 — aprofundamento lateral no fim, destaques e referências

Davi pediu a abertura diretamente sobre a palavra do cloze, desenvolvimento do mecanismo inteiro e de associações próximas, e um último parágrafo que aprofunde muito um único tema lateral. A explicação deve dizer o que ocorre, com causalidade sustentada. Usar negritos breves distribuídos pelos parágrafos, referências em fonte reduzida no fim e imagens explicativas com a curadoria dos cards.

Padrão atualizado no prompt, no MEMORY §5 e no guia. A skill `gerar-tabs` orienta calibração, preparação de lotes e publicação conferida. As reescritas do chat são candidatas a exemplares.

## F-20261120-CODEX-10 — quatro exemplares aprovados, mais negrito e regeneração progressiva

Davi aprovou condroblasto, circulação esplênica aberta, regeneração dos três tipos de músculo e eficácia/Emax. Pediu “mais negrito também nos parágrafos” e que, quando houver tokens, a regeneração dos Tabs avance “aos poucos, para eu poder ir dando feedback progressivo”.

Os quatro textos entram no prompt com destaques adicionais nos termos, elos e achados importantes. O padrão e a skill passam a orientar a escrita e a retomada em lotes, com pausa para feedback entre as rodadas. O início da campanha fica para quando Davi liberar.

## F-20261120-CODEX-11 — aplicar o padrão aos Tabs faltantes sob pedido

Davi aprovou a continuidade e pediu “aplica isso para todos os tabs que faltam e consolida a skill para eu poder sempre pedir quando quiser”. A invocação direta de preenchimento está na skill `gerar-tabs` e no guia. Ela usa um inventário vivo, distingue os irmãos vazios e preserva explicações existentes. A regeneração integral mantém sua campanha progressiva.

## F-20261120-CODEX-12 — Shift marca negrito e sublinhado ruins

Davi pediu que Shift sinalize “negrito e sublinhado nesse card está ruim, corrige esse e avalia todos os outros do deck para verificar a qualidade”. Os cards marcados com X/gostei são a referência. A marca identifica o card e o deck de origem, e a rodada registra a revisão integral do deck e corrige os demais defeitos confirmados.

## F-20261120-CLAUDE-14 — figura entra no card só depois de aberta (lição do executor, não fala de Davi)

**O que aconteceu.** Na UC03 82 Angiogênese e metástases, as 12 figuras foram renderizadas do PDF das lâminas por número, a partir de um mapa que escrevi antes de ver as imagens. O revisor único descobriu que **8 dos 11 cards com figura estavam com imagem de outra lâmina**: a que eu chamei de "normal × tumor" era a imuno-histoquímica de CD34, a do "equilíbrio" era a balança equilibrada em vez da inclinada, a do "bevacizumabe" era a tabela de drogas, e assim por diante.

**Por que os gates não pegaram.** O gate 8 mede largura, altura e render a 390 px — pixels, não assunto. Uma figura da lâmina errada passa por todos eles desde que seja grande e legível. O nome do arquivo, que eu mesmo escolhi, dava a falsa impressão de conferência.

**A trava.** `gates_v20.figura_sem_lamina` (gate 8, corridas congeladas a partir de 20/11 à noite): cada figura declara em `imagens-vistas.json` a **lâmina de onde saiu**, e essa lâmina tem de bater com a evidência (`Slide N`) do card que a usa. Declarar é o ato de ter olhado. Três testes em `nebli/tests/test_gates_v20.py` (figura de outra lâmina reprova, figura sem declaração reprova, figura certa passa); 22/22 passam.

**A regra, em uma linha:** figura extraída por número de lâmina tem de ser aberta antes de entrar no card, e a lâmina de origem fica declarada.

## F-20261120-CODEX-13 — cores das pastas de aula do primeiro ano no Drive

Davi, em transcrição de voz:

> Se não tiver nada, não tem deck ainda, deixa de vermelho. Se não tiver slide dentro da pasta, pode deixar vermelho também. E aí, quando a gente criar o deck, fica azul e depois de uma semana fica branco a pasta no Drive. Eu quero que sempre mude isso depois de rodar qualquer pipeline de gerar deck de forma automática, já você sabendo qual tá criado há mais de uma semana.

Regra em MEMORY §8 e no passo 5 de EXECUCAO-DECK-AULA. `nebli.cores_drive` consulta as pastas reais e o Anki vivo, conta sete dias desde a primeira instalação e reconcilia as cores após instalação ou revisão. O resultado da API ou a falha de acesso fica registrado na corrida.

## F-20261120-CLAUDE-15 — UC21 (DIC): deck-guia por caso; preparar todos; AnKing sempre

Davi, literal (20/11):

> vamos começar a montar os decks da dic (uc21)
> vou querer que seja um deck guia para o caso específico que foi tratado, ajudando principalmente a criar uma visão geral da doença, compreensã da fisiopatologia como um todo e diferenciação dos aspectos mais importantes das diferentes formas de apresentação de cada forma. o que acha?
> analisa a matéria e me diz como poderíamso montar bons decks para ela

Depois da análise (formato em camadas, prova que junta as cinco insuficiências num paciente novo, proposta de deck de integração):

> deixa preapardo para conseguir fazer de todos
> se não tiver o caso no drive, não faz ainda, começa outros
> prioriza anking sempre

Aplicação: [PLANO-UC21-DIC](PLANO-UC21-DIC.md) (forma em seis camadas, como o pipeline v20 lê a UC21, casos, eixos de diferenciação, conferência própria); regra no MEMORY §2; `nebli/rotulos.py` com UC21 no primeiro semestre; `nebli/fontes.py` acha a pasta `Não compartilhar/Menores/UC21` e usa o texto oficial do caso como lâminas. Pasta da UC21 no Drive pessoal organizada por caso (`Caso 0N - …`, arquivos soltos renomeados; cópia idêntica do relatório do Caso 5 foi para a Lixeira do Mac). Caso 1 espera o texto oficial; fila 02 → 03 → 04 → 05. O deck de 15/10 do Caso 5 não existe mais no Anki (19 notas próprias ausentes), então entra na fila como deck novo. Deck de integração: proposto, sem resposta.

## F-20261121-CLAUDE-01 — UC21: visão geral do mecanismo e comparações; rodar todos os casos

Davi, literal (21/11, depois do Caso 02 entregue):

> ótimo
> lembra sempre que o mais importante é dar uma visão geral do mecanismo, não ficar focando em detalhes, por isso cards comparativos são também essenciais. comparar ICC e IC não congestiva, por exemplo
> roda o próximo, vai rodando até terminar todas, depois revisaremos

Aplicação: PLANO-UC21-DIC §2 (prioridade: visão geral do mecanismo; contraste entre formas de apresentação é camada obrigatória, com no mínimo um card comparativo por eixo da §4; detalhe numérico ou de Step do AnKing só entra se serve ao mecanismo); MEMORY §2 (linha da UC21). Caso 02: acrescentados cards comparativos (IC congestiva × não congestiva; anterógrada × retrógrada). Fila: 03 → 04 → 05 sem parar; revisão conjunta depois.


## F-20261121-CLAUDE-02 — UC21: fechar o Caso 01 e revisar todos os casos (completude, prova, ordem do mecanismo, organizador causa → desfecho)

Davi, literal (21/11, depois dos Casos 02–05 entregues):

> quantos decks faltam para fecharmos todas as psatas no drive? de todas ass aulas que já tive
> coloquei o último caso que faltava
> roda para fechra
>
> depois, roda uma revisão de todos os decks para garantir completude do deck, negrito, cards comparativos para o que é principal ao aluno que está aprendendo
> considera a prova que há como modelo de tipos de coisas que é bom saber e complementa de acordo também
> lembra de puxar bem anking
> coloca cada deck na ordem mais intenressante para compreender o mecanismo fisiopatológico de cada insuficiência
> coloca um card organizador com causa --> mecanismo --> desfecho tratamento para cada. card sucinto pro aluno ter noção só
>
> garante que tem card para a resposta de todas as perguntas de cada caso também
> faz a revisão de trás para frente, começando por metab

Aplicação: PLANO-UC21-DIC §2 e §6. (1) Toda pergunta orientadora do caso tem card que dá a resposta (a lista já tem um item por pergunta; a revisão confere pergunta a pergunta). (2) A prova única da UC21 é modelo do tipo de conhecimento cobrado: a revisão lê as questões e acrescenta o que, no mesmo estilo, valeria para cada insuficiência. (3) AnKing de novo nas seções do órgão, com as seções Bootcamp/B&B/Pathoma do tema. (4) Ordem do deck = ordem de compreensão do mecanismo (normal → causa → mecanismo → achados → formas comparadas → complicações e desfecho → ética), não a ordem das páginas do caso. (5) Um organizador por caso, sucinto: causa → mecanismo → desfecho → tratamento (o tratamento entra aqui só como noção, uma linha; o resto da conduta segue fora). (6) Negrito e comparativos conferidos card a card. Ordem da revisão: 05 → 04 → 03 → 02 → 01.

## F-20261122-CODEX-01 — Osler como deck de referência

> guarda na memória que tem um novo deck de referência: do osler
> esse é principalmente para clínica, depois te digo como ele vai entrar

Registrado em MEMORY §4. A forma de consultar e usar o Osler fica a definir com Davi.

## F-20261125-CLAUDE-01 — rodada de comentários 25/11: corrigir tudo, varredura ampla, regras gerais novas

Davi, literal (25/11, no chat): “corrige os comentários todos do anki / já deixa anotado para não ocorrer de noov, de acordo com os parâmetros da skill / quando terminar aplica e dá sync em tudo / corrige todos os cards laterais que tem o mesmo probleam, de forma ampla / em especial do mesmo deck”.

Falas gerais deixadas nos comentários do Anki (literais):
- 1794420140579: “TIRA TRADUÇÃO DE TODOS QUE NÃO ANATO E NOMENCLATURAS”; 1794491894709: “tira as traduções dos cards que não são de anatomia ou ensino de nomenclatura”; 1795223742940: “tira a tradução de todos os cards que não são de anatomia ou sobre nomenclatura”.
- 1794491895718: “ANOTAÇÃO PARA TODOS OS TABS QUE FOR GERAR: NÃO ADIANTA SÓ REPETIR, NO PRIMEIRO PARÁGRAFO, O QUE FALA O CARD. É ESSENCIAL EXPLICAR O QUE É O CLOZE COM INFORMAÇÕES NOVAS”.
- 1795185242805: “nova regra para todo tab e para todos os que já tiveram até agora: colocar no fim do comentário, em letras pequenas, o significado e breve explicação de cada sigla. algo para eu reconhecer sempre que a vir novamente”; 1794491902517: “todas as siglas tem que ser especificadas sempre no fim do tab”.
- 1794499370409: “quero que o shift apareça a mensagem com a bandeira amarela lá embaixo como comando também falando a sinalização do negrito”.
- 1792572870679: “tem que voltar para todos os clozes do kenhub a ter tipo globo palido interno do putâmen / funículo anterior da medula espinal / ao invés de só funículo anterior”; 1792696998307: “TINHA QUE SER {{c1::plexo corioide}} do terceiro ventrículo / vamos mudar a arquitetura de elaboração dos IOs para permitir isso”.
- 1795119230459: “"In the lecture's view" esse tipo de termo tem que ser proibido dos cards!!!”; 1795119151604: “NÃO FALAR DIRETAMENTE DO EXPERIMENTO, MAS SIM DO RESULTADO DELE”.
- 1795119154454 (77): “AUTORAIS DESSE DECK FICARAM MT GRANDES DEIXAR MAIS SUCINTO”; 1794878304032 (78): “CARDS DO DECK FICARAM MT GRANDES REDUZIR TUDO”; 1794500231434 (Fisio 12): “cards autorais tem vindo mt grande”.
- 1795223741879 (81): “o deck como um todo tem que ser mais direto e me dar mais diretamente card com conteúdo para eu levar para vida, fica me dando lógica abstrata inventada por IA”.
- 1795185227182 (76): “ESSES QUE ESTOU MARCANDO PARA ESCREVER FICARAM POUCO EXPLICATIVOS, É BOM QUE ELES CONTINUEM APROFUNDADOS E ME AJUDEM A ENTENDER O MECANISMO”.

Regras reescritas no lugar: MEMORY §5 (idioma/tradução, Tab), MODELOS-AUTORAL F5 e Parte H, `config/explicacao-tab.md` (primeiro parágrafo com informação nova; siglas no fim), complemento `nebli_explicacoes` (glossário de siglas `config/siglas-tab.json` mostrado em letras pequenas no fim de todo Tab, novo ou antigo), complemento `nebli_atalhos` (Shift marca e avisa como os comandos), gerador de máscaras do Kenhub com contexto visível (`nebli/kenhub/mascara.py`). Rodada: `arquivos-trabalho/comentarios-2026-11-25`.

## F-20261126-CLAUDE-01 — pipeline v21: deck raso, busca ampla verificada, livro, porquê, organizador, negrito; IO do Kenhub; V, r, q; Tab

Falas literais de Davi (26/11, documento de estudo, trechos em vermelho): “os decks tem saído rasos: planejamento tem sido ruim, não tem colocado no planejamento pré deck (que deve ser um .md por pipeline, sempre, com gate para quando não há) tudo que há no material fonte e deve estar no deck. busca dos ankings não tem sido ampla também, colocando realmente tudo que há (anking e todo deck de referÊncia, sempre!!! devem sser sempre buscados)”; “por fim, autorais estão descritivos de fenômenos genéricos e superficiais, ao invés de realmente me ajudar a decorar e compreender os aspectos da aula com qualidade ao mesmo tempo”; “bibliografia também não parece estar entrando sempre, com qualidade e abrangência”; “quero que o pipeline, que deve ser em steps, incorpore essas ideias sempre, de forma já integrada nas instruções do pipeline e com gate para cada uma dessas coisas”; “para aulas com listas de diversos fatores ou consequências […] cards organizadores com essas listas”; “negrito tem vindo zuado nos decks como um todo”; “deck de choque e civd ficou de extrema qualidade: exemplo!!!”; “os tabs tem repetido exatamente o que o card fala no primeiro parágrafo […] regra para o tab: não pode ficar repetindo o card. não pode criar lógica falsa que não existe. não precisamos regerar agora”; “O “V” tem que desfazer minhas última ação e me voltar para onde estava […] tem que ser cumulativo também […] quando suspendo uma nota e clico v ela não tem voltado, tem somente mudado o nome do deck […] V nunca pode apagar uma nota que escrevi”; “ao invés do shift para marcar negrito ruim, podemos usar o r”; “r tem que virar para sinalizar formatação zuada (e deve servir para IO também)”; “Imagem inadequada (ausente, poderia ter duas, a imagem é inadequada ao card, qualidade ruim da imagem…). Daí o Claude lê com base no contexto”; “escrita ruim para IO indica que o que o cloze puxa não tá bom”; Kenhub: “colocar fundo cinza, melhorar comentário […] ajustar tamanho da imagem para sempre caber imagem + comentário direto na tela […] setas prontas, tipo as que tem no canvas […] ALTAMENTE vísivel […] caixas […] só um paralelepípedo azul com a escrita em preto dentro, centralizada, como faz o anking […] cloze parcial, tipo “{{c1::recesso subfrênico}} da cavidade peritoneal maior” […] comentários […] com exemplares, ajusta no chat e aplica em massa […] sumário de todas as estruturas que há imagem”. Na conversa: “pode deixar sem o r [dois ou mais problemas], usarei o c”; “tem que mostrar caixa com o cloze parcial. ele não deve vir como título. tem que vir já dentro da caixa […] “da bolsa omental” tem que já aparecer dentro da caixa azul e com espaço para o cloze antes”; “aplica de forma que vá ser assim realmente e que essas mudanças serão cumpridas e não escanteadas para depois ou burladas com lateralidades ou defeitos, tipo gate que passa e não avalia nada”.

Aplicação: pipeline v21 (EXECUCAO-DECK-AULA, tabela no topo; `nebli/gates_v21.py`, lista versão 3 com PLANEJAMENTO.md, `lint_cards.check_v21_destaques`, `config/revisor-unico.md` com `evidencia_porque`); travas rodadas sobre 81, 82 e AN14 reprovam as três (busca sem consulta por item; 26/29, 85/95 e 64/64 motivos de “fora” que o texto não sustenta). Trava do porquê por palavras foi testada e descartada (reprovava card bom em inglês); ficou o trecho literal apontado + citação do revisor. Negrito: a causa era o próprio lint (exigia o contrário do que Davi aprova). Complemento: V com pilha própria (causa medida: renomear deck com a contagem entrava no desfazer), r = formatação ruim (Shift livre), q com o texto novo. Tab: `explicacoes.problema_abertura` (calibrado em 80 Tabs) + regra sem lógica falsa; sem regerar. Kenhub: prévia antes da aplicação em massa.

## F-20261126-CLAUDE-02 — cortar burocracia; IA local onde dá com certeza

Davi, literal (26/11, no chat, durante a UC03 BQ83): “O QUE FOR BUROCRACIA CORTA CORTA / IA LOCAL ONDE DÁ COM CERTEZA”.

Regra no MEMORY §1. Aplicado na BQ83: arquivos de papelada gerados por script a partir do spec (REVISAO-AUTORAIS, cobertura.tsv, motivos do relatório AnKing das associadas), Revisor Mestre F01 consultivo e cores do Drive fora do caminho do deck; triagem dos achados da busca (decisoes.json) pela IA local (Ollama qwen3.5:9b), conferida pela trava de texto do gate 13.


## F-20261126-CODEX-01 — regeneração dos Tabs e skill no Claude

> depois vamos regerar os tabs conforme novo padrão: sem inventar lógica, sem repetir o card no primeiro parágrafo, se atendo ao parágrafo todo...
> deixa essa skill pronta pro claude tb

Aplicação no prompt `config/explicacao-tab.md`, no guia e na skill `gerar-tabs` compartilhada com o Claude. Conferir cada frase da abertura e sustentar cada relação do texto na fonte. A regeneração sucede a rodada de comentários.

## F-20261126-CLAUDE-03 — manter o REVISAO-AUTORAIS; IA local sem baixar qualidade

Davi, literal (26/11, no chat): “revisão autorais tem que ser mantido / nao baixa qualidade usando ia local, quero manter bom nível, cnoforme exemplares”.

Regra reescrita no MEMORY §1 (substitui o trecho da F-20261126-CLAUDE-02 sobre o REVISAO-AUTORAIS). Na BQ83 o REVISAO-AUTORAIS gerado por script foi refeito à mão, card a card; a triagem local dos achados é só pré-triagem conferida por Claude.

> exemplares indicam bem o que gosto e o que não

A skill de correção compara um exemplar aprovado e um anti-exemplar da mesma família antes de editar e volta a eles na conferência da indução.

## F-20261126-CLAUDE-04 — avulsos do Docs: qualidade, imagens no card, skill de comentários barata e por exemplar

Davi, literal (26/11, chat): “garante que temos cards do que coloquei para grar card lá no fim e que as imagens foram incorporadas”; “que já atribui para o deck correto o card onde ele deve entrar, que pega as imagens que eu coloco quando elas são imagens visuais, não puramente organizativas, ou que vem, sei lá, da IA que eu peguei para me dar uma ideia de card, que essas imagens também sejam postas em algum card no deck”; “deixa consolidada esse skill para das próximas vezes já ir assim, gerando com qualidade e puxando sempre dos exemplares”; “ajuste a skill de correção de comentários para ela gastar menos token, porque está gastando muito, e tem que bater mais com os exemplares. O que eu quero no fundo são os exemplares.” No Docs: “sinto que a correção dos comentários da última vez foi mal feita, gastou mt token atoa, sem realmente compreender o problema e melhorar os cards. tem que ter uma skill que prioriza deixar como os bons exemplares e realmente ajustar os cards, além de colocar os erros como novos exemplares conforme a família de problema”.

Aplicação: skill `complementar-deck` (destino de cada imagem, diff com a rodada anterior, nota-âncora para o deck, auditoria da leva anterior); skill `correcao-de-comentarios` reescrita por família com `nebli.rodada_comentarios familias` (teste em `test_rodada_comentarios.FamiliasTests`). Rodada: `arquivos-trabalho/avulsos-doc-estudo-2026-11-26`.

## F-20261127-CLAUDE-01 — deck 85: autoral fora dos exemplares, AnKing de menos, incompleto; associada sempre puxada para o deck novo

Davi, literal (27/11, no chat, sobre UC03 BM85 Telômeros e reparo do DNA): “autorais ficaram fora do padrão dos exemplares, ficou com falta de anking e excesso de autoral e deck ficou incompletoo”. Perguntado sobre as cópias NEBLI suspensas por fase (UC02 12 DNA mutação, 18 V(D)J, 09 Lesão celular, 13 Envelhecimento): “sempre puxar pra si quando fizer novo deck, é essa a regra. se está dessuspensa no deck anterior, deixa como principal desse deck e associada ao deck anterior, ao invés de ao contrário, para eu saber que novamente está sendo importante para nova aula / ajusta nesse e deixa como gate e algo que sempre entra”.

Causa medida: 50 de 54 HY da varredura saíram como “fora”, a maioria “outra aula (12 DNA mutação, lesão e reparo)” ou “(09 Lesão celular)”, numa aula que é justamente de reparo e apoptose; 21 não-HY das mesmas seções nem foram decididos; 9 seções do tema não foram abertas (B&B Apoptosis, Physeo/Sketchy/Pixorize DNA repair, p53, Bcl-2, follicular lymphoma, chromatin). No lugar, 48 autorais (56 de 75 cards, 75%; deck-modelo 70: 49%), vários repetindo AnKing (BAX/BAK, glicosilase e sítio AP, NHEJ propenso a erro, MSH2/MLH1). As associadas suspensas não aparecem no estudo do deck.

Regra reescrita: MEMORY §2 (cada assunto mora na aula mais nova que o usa) e §4 (associada puxada). Travas: `gates_v21.a1_proporcao_autoral` (autoral ≤ 50% dos cards do deck, associadas contam) e, depois de instalar, `puxar_suspensos.fora_do_deck` no gate 12; instalação e delta movem e dessuspendem toda associada (`puxar_para_aula`); deck já instalado: `python3 -m nebli.puxar_suspensos puxar <corrida>`. Testes em `test_gates_v21.ProporcaoAutoralTests` e `AssociadaNoDeckTests`.

## F-20261127-CLAUDE-02 — busca ampla: todo AnKing do conteúdo e todos os decks de referência

Davi, literal (27/11, depois da refação da 85): “ajustar para a busca nos decks de referência ficar maior. Está tendo um problema que não está buscando todos os rankings [AnKing] daquele conteúdo. Quero que busque os rankings, busque dos outros decks o que tiver, deixe o deck completo. Prioridade sempre para os de referência e que essa seja uma busca muito completa.”

Causa medida na 85: só os 3 primeiros AnKing de cada consulta e o 1º de cada acervo externo exigiam decisão; nas seções, só HY 1–3; e 241 decisões “outra aula” passavam com qualquer deck NEBLI existente. 39 delas tinham sido achadas por um item da própria aula com similaridade ≥ 0,78, como deficiência de MMR → Lynch, UV → NER, BCL-2 no linfoma folicular, E6/E7 → p53/Rb e acetilação de histona.

Regra reescrita: pipeline §4 (tabela e passo 0). Busca com 30 AnKing e 10 por acervo externo. `nebli.semantica sugerir` lista as seções onde caiu o ranking. Travas em `gates_v21`:
- `exigidos`: top-5 AnKing, todo AnKing ≥ 0,75, todo externo ≥ 0,68 e toda a seção;
- `conferir_motivo`: “outra-aula” proibida para achado ≥ 0,78;
- `s1_secoes_sugeridas`.

Testes em `test_gates_v21`.

## F-20261128-CLAUDE-01 — zoom de 60%; só anatomia em português

Davi, literal (28/11, no chat, respondendo se o zoom do Anki era 60% ou 160%): “60% / corrige tudo e deixa só anato em português, o que não for não deixa. se for, deixa.” No Anki (1794688530885): “imagens várias ficaram com tamanho em desacordo / lembra que uso 60% de aumenot”.

Causa medida: o CSS de 27/11 foi calibrado para 160% e deixava a figura no tamanho do arquivo (`width:auto`); com zoom de 60% as figuras recortadas (menos pixels) apareciam menores que as outras. Aplicação: altura explícita da figura (`height` em vh, igual na frente e no verso, `object-fit: contain`) nos modelos Kenhub Referência, Kenhub IO e IOE v2; trava `nebli/kenhub/tamanho.py` simulando 60% e exigindo altura explícita (teste com o CSS de 27/11 reprovando). Idioma: 87 cards de fora da anatomia passaram ao inglês (Fisiologia UC07 quase toda); anatomia segue frente PT, verso EN; o detector de inglês do lint contava o artigo “a” como inglês (corrigido, com teste). Cópias AnKing de anatomia continuam em inglês.

## F-20261129-CLAUDE-01 — pedido de imagem sem figura sai; tudo como padrão

Davi, literal (29/11, no chat): “tira os pedidos desses que vc nn achou imagem, deixa como que corrigido”; “deixa sempre tudo isso como padrão para as próximas, pra não ter os mesmos erros”.

Aplicação: 28 pedidos de imagem sem figura retirados e marcados CORRIGIDO (`retirado_por_davi`). Padrões fixados na skill `correcao-de-comentarios` (seção “Padrões fixos desde 27–29/11”), no pipeline (tabela do topo), no MEMORY §5 e em travas: `revisao_feedback.imagens_perdidas` (figura que some sem troca reprova), `comandos_cumpridos` aceita pedido retirado por Davi, `kenhub.tamanho.verificar_vivo` no `verificar` da rodada, CSS vigente versionado em `nebli/kenhub/css/` (a constante antiga de `kenhub/modelo.py` desfazia o zoom de 60%). Testes em `test_rodada_comentarios.ImagemPerdidaTests`.

## F-20261129-CLAUDE-02 — Tabs liberados: regenerar todo o primeiro ano no padrão atual

Davi, literal (29/11, no chat): “roda todos os tabs que faltam e faz uma lista para refazermos todos os feitos no padrão antigo para tudo ficar como hoje, um pouco mais aprofundado, sem só repetir o card, realmente explicando o que há ali (seguindo a lógica de primeiro parágrafo explicar o cloze, poder ter tópico, último aprofunda em algo específico lateral...)”; “roda todos e começa a rodar para gerar com 5 agentes todos os que faltam do primeiro ano conforme o padrão novo / deixa pronto isso na fila”; “pode ir gerando até eu pedir para parar e conforme o padrão novo, sem repetir o card inicial / se precisarmos mudar algo, vou pedir para ser em cima disso, sempre agora”.

Aplicação: pausa dos Tabs (F-20261119-CLAUDE-01) revogada — `config/tabs-pausados.json` arquivado em `arquivo/2026-11-29-tabs-liberados/`. Fila de 16.295 cards em 1.574 lotes (`arquivos-trabalho/tabs-regeneracao/FILA.md`, `fila.json`), executor `rodar.py` (5 lotes em paralelo, lotes internos de 2, limite de 45 min por lote, publicação serializada com `--substituir`, retomável). Mudança de padrão pedida daqui em diante se aplica a partir do estado atual (nunca recomeçar do zero).

## F-20261130-CLAUDE-01 — não usar o Codex

Davi, literal (30/11, no chat): “não usa o codex”.

Contexto: a geração de Tabs do deck 63 rodou com `--backend auto`, que cai no Codex CLI quando o Claude bate o limite de 5 horas; 44 dos 200 Tabs gerados saíram do Codex e 44 deles foram publicados.

Aplicação: o padrão de `nebli.explicacoes gerar` passou de `auto` para `claude` (o Codex só sai por pedido explícito, e nenhum pedido existe); a campanha de regeneração já chamava `--backend claude`. Os 44 Tabs de origem Codex ficaram listados em `arquivos-trabalho/deck-aula-uc03-im63-resposta-imune-virus-fungos-2026-11-27/tabs-codex-refazer.json` para serem refeitos pelo Claude. Quando o limite do Claude fecha, a regra é **parar e esperar**, não trocar de executor.


## F-20261201-CODEX-01 — comentários: qualidade pelos exemplares, aprendizado persistente e aplicação no final

Davi, literal: “corrige os comentários do anki com qualidade usando a skill pra isso, grava pra não ter mais esses problemas e aplica no final, porque estarei usando o anki”.

Rodada `arquivos-trabalho/comentarios-2026-12-01`. Diagnóstico por família, propostas fora do Anki, escrita só após revisão, com nota em tela e irmãos excluídos. Aprendizado na Parte K do MODELOS-AUTORAL: elogio localizado preserva a relação aprovada; modelo de formato não valida anatomia; índices com histórico permanecem ao separar as frentes. Gate de destaques recupera deck eliminado somente quando todos os CIDs marcados apontam para um mesmo deck atual e exige inventário completo desse deck (testes `DeckOrigemMovidoTests`).

## F-20261201-CODEX-02 — comentários: ampliar busca de imagens, variedade e qualidade na primeira entrega

Davi, literal: “roda a skill de correção de comentários / amplia para abuscar de imagem dela melhorar e já sair bom dessa vez / variedade e qualidade conforme o que já indiquei”.

Aplicação na rodada `arquivos-trabalho/comentarios-2026-12-01b`: busca pelo significado e pela relação, mídia do AnKing, livros/atlas/lâminas do Drive, Kenhub rotulado, cadáver e fontes externas identificáveis conforme autorização de 1794790688963. A skill passou a exigir comparação das melhores candidatas, inspeção do painel final a 390 px/zoom 60% e prancha por deck para verificar repetição e variedade útil. Ausência de figura depois da busca é retirada do pedido pela autorização de 29/11, sem ser contada como imagem melhorada. As três cópias da skill foram atualizadas; antigas arquivadas com hash em `arquivo/2026-12-01-skill-imagens`.

Complemento funcional F-20261201-CODEX-02: `revisao_feedback.comandos_cumpridos` recusa inspeção de imagem explicitamente pendente; regressão positiva/negativa em `InspecaoImagemPendenteTests`. Não mecaniza a qualidade do alvo: ela continua na inspeção visual real.

## F-20261203-CODEX-01 — formatação, escrita e revisão futura da UC01

Davi, na nota 1794790689063: “saiba e guarda na memória que quando coloco formatação não é escrita, é sobre a disposição dos elementos na maior parte das vezes é sobre negrito e sublinhado zuados em IO pode ser um erro de seta, quadrado mal posicionado ou falta de completar o trecho em que há o texto”.

Formatação de cloze: verificar a disposição dos elementos e a função do negrito e do sublinhado. Formatação de IO: inspecionar o painel, a ponta da seta, a posição da caixa e se a máscara cobre o trecho de texto inteiro. Usar o comando de escrita para revisar a formulação da pergunta.

Davi pediu que as correções individuais informem a futura revisão da UC01 para a prova e o Step. Na revisão, separar as falhas de recuperação dos cards das lacunas de cobertura do deck. Conferir o que cada questão exige contra os cards vivos, incluindo as associadas, e cruzar com lâminas, fala e apostilas. Buscar AnKing do mecanismo onde a cobertura do Step estiver fraca. Usar organizador quando a prova ou a compreensão exigir reconstruir relações ou sequências.

Rodada aberta em `arquivos-trabalho/comentarios-2026-12-03`. O levantamento desta rodada ainda não constitui uma auditoria dos decks da UC01.

## F-20261203-CODEX-02 — tabela para comparar mecanismos e medidas

Davi, 1795655493587: “FAZ ESSE CARD COM BASE EM TABELA ÓTICA IDEIA!!!! FICOU ÓTIMO, MAS COLOCA COMO TABELA ORGANIZADA PARA MELHORAR VISUALIZAÇÃO”. Na nota 1793875232776: “coloca em tabela”.

Quando itens partilham os mesmos eixos, colocar os eixos no cabeçalho, uma linha por item e manter juntos os alvos que são recuperados no mesmo irmão. As tabelas de choque e de macrófagos foram conferidas em 390 px com as lacunas tapadas. Regra incorporada no MODELOS-AUTORAL junto dos exemplos de organizador.

## F-20261203-CLAUDE-01 — comentários: fechamento com evidência por nota e alcance real por deck; ESTADO curto

Davi, 03/12, depois da 03/12b (74/74 corrigidas, Anki sem marcação aberta, gate com parecer, destaques e varredura em aberto): “O relatório precisa mostrar, por nota, o que foi corrigido e conferido no Anki e, por deck, o alcance real da revisão. Assim, uma tag removida nunca vira prova de que o deck inteiro foi inspecionado.”

Regra no lugar: skill `correcao-de-comentarios`, passos 1, 4 e 7. Trava funcional em `nebli/fechamento_comentarios.py`, ligada ao `rodada_comentarios verificar` para as rodadas abertas com `"fechamento": 1`, com 10 testes. A trava cobre cinco pontos:
- **Evidência junto da proposta:** para a frente, a pista que sobra, a alternativa excluída e o motivo; para a imagem, o alvo visível e a melhora. Depois do readback, `parecer` amarra esse registro ao texto vivo.
- **Remarcação:** é tratada como reincidência. `abrir` reabre o antes e o depois, e o gate exige `o_que_passou` e `diferenca_agora`. Na vertebral, a troca útil foi o vaso entrando no forame transversário.
- **Irmãos:** são conferidos antes da escrita (`conferir_irmaos`), e o gate confere no vivo contra `cards_antes`.
- **FECHAMENTO.md:** mostra, por nota, o que mudou, o vivo, a marcação, o parecer e a reincidência e, por deck, os cards inspecionados sobre o total, com a fonte de cada inspeção.
- **Varredura:** a triagem só vale com `registrar`.

ESTADO-ATUAL: de 89 KB para menos de 8 KB, só com as frentes ativas. As entregas foram para `arquivo/2026-12-03-estado/`, com índice e hash. Próximo passo proposto: piloto da UC01 por questão real (ESTADO-ATUAL).

## F-20261204-CLAUDE-01 — reduzir o pipeline e a pasta; banco de exemplares pelos comentários

Davi, 04/12: “vamos reduzir o pipeline; planeja como limparmos a pasta nebli, movendo tudo que pode ser movido para uma única pasta (inclusive outras pastas que estão há mt tempo sem uso; também enxugar regras e lições desnecessárias; planeja para não perdermos qualidade, somente diminuirmos. quero também que a parte de correção de comentário que eu deixe no anki vá aos poucos melhorando o pipeline [...] A gente vai ter que refazer ela [a 55], tirando essa regra de buscar infinita [...] Não quero que tenha limite do tamanho. Também quero que o card King realmente entre como é. E quero que a gente diminua essa quantidade de regras e que a lacuna e o negrito não precisa ser justificado. O que precisa realmente é que tenha e que seja de boa qualidade, sempre comparado com os exemplares. [...] cada vez que eu rodar a skill de arrumar comentários, seja feito um feedback para um banco que vai [...] influir nos próximos decks [...] nem sempre todos esses precisam virar parte do banco [...] mas uma parte sim [...] um banco progressivo em tamanho e em qualidade.” E: “não vamos fazer deck de neuroimagem e nem de sistema límbico”.

Plano para aprovação, ainda não aplicado: [PLANO-REDUCAO-2026-12-04](PLANO-REDUCAO-2026-12-04.md).

## F-20261204-CLAUDE-02 — aplicar a redução, com destaque no que importa e banco de exemplares na íntegra

Davi, 04/12: “pode aplicar; nessa de enxugar o pipeline garante que vai ter mais destaque o que importa e menos o que não importa; também que não perderemos qualidade nos decks e nem nos exemplares e que os exemplares ficarão também em um banco na íntegra comentados todos para podermos puxar quando precisar”.

Aplicadas as fases 1 e 2: pipeline v22 (`nebli/gates_v22.py`), MEMORY e pipeline curtos, CARTILHA, banco em `flashcards/exemplares/`, rodada de comentários alimentando o banco. Originais em `arquivo/2026-12-04-reducao/` (hash) e tag `pre-reducao-2026-12-04`. Teste cego (30 cards já julgados por Davi): revisor só com a CARTILHA pegou 20/20 reprovados (alarme em 2/10 aprovados); com o MODELOS-AUTORAL inteiro, 16/20 (1/10). Amostra pequena, uma rodada; 9 dos 30 cards apareciam no acervo antigo.

## F-20261206-CLAUDE-01 — aprender o bom negrito e sublinhado e o deck incompleto

Davi, 06/12: “corrige os comentários todos que há no nebli usando a skill e aproveita e já deixa tudo como feedback pros próximos / aprende como é um bom negrito e sublinhado especialmente, tá tendo mt desse erro / isso e deck incompleto são os que mais há”.

As 59 pendências do Anki eram todas da rodada de 05/12 do Codex, em andamento; ficaram com ele. Aprendizado tirado de 130 falas sobre destaque e 71 sobre falta de card: [ANALISE](../../arquivos-trabalho/aprendizado-destaque-completude-2026-12-06/ANALISE.md). Mudanças: famílias `negrito-resposta-e-pista` e `cobrir-o-que-a-prova-pede` reescritas (a segunda sobe para prioridade 1); rubrica do revisor de comentários (`config/revisor-autorais.md`) ainda mandava tirar o negrito da lacuna, corrigida; teste do olhar e cards de ligação no revisor v22 e no passo 2 do pipeline; aviso `lint_cards.avisos_destaque` no gate 4 (não trava, com teste).
