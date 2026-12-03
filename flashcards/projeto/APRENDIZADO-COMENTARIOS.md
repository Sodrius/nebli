# Aprendizado das rodadas de comentários

Este é o Markdown único e cumulativo que as rodadas de correção consultam e atualizam. Cada sessão acrescenta uma seção datada, identificada pela pasta da rodada. Os registros de correção no Anki e os artefatos das rodadas sustentam a análise.

## Na abertura de cada sessão

Leia a última entrada e busque aqui os temas, dimensões e nids pertinentes. Recupere as críticas e os estados anteriores pelo histórico de comentários e pelas rodadas correspondentes, incluindo RODADA.json, readback e data efetiva de aplicação. Abra os novos comentários e confira também as marcas X/gostei posteriores às correções já aplicadas. Use o log ativo de gosteis em leitura e o estado das notas quando necessário. Um X desfeito deixa de servir como aprovação ativa. Conte cada evento uma só vez, mesmo se a nota entrar em mais de uma rodada.

Procure a sequência **crítica → correção aplicada → elogio ou coração posterior**. Confirme a ordem pelas datas, vincule o evento ao CID correto e compare a versão corrigida com a versão aprovada. Para coração, compare pelo hash e pelo índice do card quando disponíveis. Para elogio em texto, confira o teor, a versão registrada e a ordem dos eventos. Se Davi mudou o card depois, identifique a versão que ele aprovou e a autoria da mudança quando verificável. Se a data ou a versão não puder ser provada, anote como caso a verificar. Mantenha o elogio localizado na dimensão a que se refere. Silêncio preserva o estado de validação em aberto.

## O que acrescentar ao fechar

Cada seção de sessão contém, de forma sucinta:

- **Escopo e evidência:** data, pasta da rodada e intervalo de feedback examinado. Indique se a busca pelo pós-correção encontrou casos.
- **O que foi aprendido:** fala literal ou marca, nid/cid e dimensão, antes → depois, decisão aplicada e por que ela melhora a recuperação. Inclua acertos a preservar e erros recorrentes a evitar. Aponte para os campos e renders da rodada quando existirem.
- **Validação posterior:** para cada correção anteriormente criticada que recebeu elogio ou coração, registre a crítica original, a data da aplicação, a mudança, o novo evento e a dimensão validada. Indique se a aprovação corresponde à correção aplicada, a uma edição posterior ou ainda tem versão incerta. Acrescente nova evidência à seção da sessão atual e referencie a rodada original.
- **Para o Revisor Mestre:** indique quais exemplos aproveitáveis foram registrados em revisor-mestre-feedback.json, quais ficaram reservados para teste e qual regra ou exemplar vigente mudou. Correção feita pelo executor serve para explicar o antes/depois. Aprovação explícita de Davi sustenta o rótulo positivo. Registre o estado da medição e as pendências.

O relatório final no chat inclui os principais aprendizados, a contagem de aprovações posteriores confirmadas e o link para este arquivo. Rodadas sem aprendizado novo também deixam uma entrada curta.

## 19/11/2026 — comentários e IOs

- **Oclusão que aparece sem cloze.** Em 1792338878331, a frente carregava a figura do nervo oculomotor e apontava para uma máscara inexistente. A imagem-base isolada ocultou o defeito na verificação anterior. A máscara foi restaurada de uma cópia com SHA-256 idêntico. Na auditoria da coleção, 322 arquivos estavam ausentes e outros 1.951 nomes diferiam só por caixa. Nome real, carregamento dos dois lados, alinhamento e alvo são evidências diferentes.
- **A ponta exige conferência na estrutura.** Em 1792338896538, “seta no lugar errado” referia-se à seta presente fora da coluna verde do núcleo espinal do acessório. As novas máscaras localizam a ponta dentro da região verde na figura Kenhub. Em 1794688540062, a peça da lâmina mostra o alfinete verde no ligamento gastrocólico, onde a imagem anterior deixava o alvo no avental do omento.
- **Uma frente pode pedir algo que o verso só menciona.** O pedido de três modelos de fígado em 1792659607326 preserva o escoamento que a nota já cobrava e usa o card da zona 3 existente como avulso do ácino. O organizador discrimina drenagem de sangue, drenagem de bile e perfusão. Em 1791780605649, a pergunta sobre a célula M fica intacta e a ajuda às células B ganha uma frente própria.
- **Validação de versões anteriores.** Os X ativos de 18/11 em 1794747092227, 1794688532287 e 1792756972610 correspondem por CID e hash ao readback da correção de 17/11. No último, há crítica anterior explícita de excesso de negrito. Para os dois primeiros, o X vincula a versão ao resultado do QWER anterior, sem avaliar a nova marcação de imagem. O X de 1794495625017 corresponde ao estado da abertura de 19/11 e seu “bom card” aprova a ideia do organizador. Os novos pedidos de imagem/negrito/comentário continuam válidos. O X de 1794499366660 não coincidiu com o hash da versão registrada. O elogio escrito “melhorei” foi conservado e usado apenas como aprovação textual da edição.
- **Revisor Mestre.** Exemplos rotulados por dimensão, distinguindo o elogio à escrita editada das correções feitas nesta rodada. A amostra de oclusões verificou disponibilidade e anatomia em separado. Sem nova medição cega nesta rodada.

## 20/11/2026 — rodada `arquivos-trabalho/comentarios-2026-11-20` (F-20261120-CLAUDE-12)

- **Escopo e evidência:** 98 pendências (63 herdadas da rodada de 19/11, 35 novas; comentários, QWER e 1 bandeira vermelha), mais 144 cards com o mesmo defeito achados por varredura de 559 notas em 8 decks. Busca de pós-correção: dois elogios novos sobre versões editadas pelo próprio Davi (1794420124582 “melhorei, aprende”; 1795088287276 “melhorei”) e a edição dele em 1794420136378 (“economizar palavras é essencial / melhorei, aprende”), viraram Modelos §T2/§T3/§T4.
- **Reincidência:** “negrito” de novo no Mesos (1794688823157) depois da correção de 17/11: a correção pôs negrito na pista; o padrão das edições dele é pista sublinhada e nome em negrito. Organizador longo criticado três vezes na mesma aula (Pt75) depois de um Modelo dele já existir: o executor de 19/11 não aplicou o Modelo aos irmãos. Comandos de imagem herdados de 19/11 (16) resolvidos com figura do livro da UC (Abbas, Junqueira, Robbins), não com lâmina.
- **Aprendido (antes → depois):** organizador com uma palavra por aspecto (Hallmarks, TNM, crescimento); tema do deck não é destaque (deck 70: 22 autorais); sigla de fragmento entrega o sistema (C3a/C5a → complement); pista com raiz do nome (spreads → progressive); comentário de IO da UC07 repetia cloze de outro card (23/50); verso que só ressalva não cumpre comando de comentário; termo sem tradução; card autoral > 51 palavras (58 → 34 no eixo neuroendócrino). Regras na Parte F do MODELOS-AUTORAL; trava nova `qualidade_comentarios.linha_nebli_em_anking` no gate 7.
- **Validação posterior:** nenhum X/gostei novo sobre correção aplicada nas rodadas anteriores foi encontrado nesta abertura; as três aprovações acima são de edições de Davi, não de correções do executor.
- **Para o Revisor Mestre:** parecer consultivo antes da aplicação (22 achados: 20 aceitos ou ajustados, 1 rejeitado em parte por grafia com hífen, 1 adiado), 98 casos em `revisor-mestre-feedback.json` (2 bons, 96 defeitos; Imunologia 72 reservada para teste, 8 casos). Seção do agente no APRENDIZADO-REVISOR. Sem nova medição cega nesta rodada.
- **Pendências:** 5 comandos de imagem sem figura real legível (estágios do choque, fluxo coronário/cerebral, acidose lática, complemento na sepse, fibrinólise) e a bandeira vermelha de 1792328896320 sem cor anterior em backup.

## 20/11/2026 (tarde) — rodada `arquivos-trabalho/comentarios-2026-11-20b` (F-20261120-CLAUDE-13)

- **Escopo e evidência:** 57 pendências (52 na abertura + 5 marcadas por Davi durante a rodada, UC07). 11 delas em cards que a rodada da manhã tinha dado como corrigidos: comando repetido sem fala = a dimensão continuava errada (imagem 6, escrita 2, comentário 1, “descritivo” 1, “COLOCA O CERTO / ARRUMA O N” 1). Primeira rodada com a **varredura lateral persistente** (`nebli/varredura_lateral.py`): 300 notas mais próximas contra 39 critérios, 117 com defeito, 121 correções aplicadas, 17 pendências com motivo, fila de 13.083 notas guardada.
- **Aprendido (antes → depois):** corrigir outra dimensão do card não fecha o comando (a manhã trocou figura onde Davi pedia escrita, ou o negrito onde pedia imagem); comando de escrita se cumpre mudando a estrutura (1794323273167); “uma palavra por aspecto” é o que a fonte mede (N do TNM: regional → number); tampar a lacuna e contar os destaques que sobram (deck 70); figura tem de mostrar a metade da relação que a lacuna cobra e não contradizer o verso (secretina, turbulência); tabela pedida conta como imagem. Regras na Parte G do MODELOS-AUTORAL; gate `revisao_feedback.comandos_cumpridos` aceita `<table>` nova com inspeção.
- **Erros desta própria rodada pegos antes de aplicar:** correção em massa pôs negrito no tema “Septic shock” em 4 cards; linha nova de IO repetindo cloze de outro card ou ausente da figura; verso novo factualmente errado (vírus agudo eliminado “antes de T e B”); card vizinho com origem errada do epineuro (pia → perineuro, corrigido). Lição: a varredura também gera escape — passar o que ela corrige pelo revisor.
- **Validação posterior:** nenhum X/gostei novo sobre correção aplicada encontrado nesta abertura; as 11 remarcações são reprovações da correção da manhã.
- **Para o Revisor Mestre:** parecer F01 em dois lotes (39 + 4 achados; decisões no parecer), 57 casos em `revisor-mestre-feedback.json` (4 reservados, UC08 Anatomia 13), seção da rodada no APRENDIZADO-REVISOR. Sem medição cega nova.
- **Pendências:** imagem legível da secretina agindo no ducto (1792659602979); 3 comandos de imagem do Choque sem figura real legível; 17 pendências laterais em `RODADA.json › varredura_pendentes` (figura repetida do Kenhub no Diencéfalo, duplicatas para Davi decidir, 4 linhas de IO sem fato visível/duas fontes).

## 25–26/11/2026 — rodada `arquivos-trabalho/comentarios-2026-11-25` (F-20261125-CLAUDE-01)

- **Escopo e evidência:** 366 pendências (68 chegaram no meio e entraram na mesma rodada); 299 fechadas, 67 pendentes (quase todas de imagem); 683 vizinhos corrigidos; varredura de 300 notas. Busca de pós-correção: nenhum X/gostei novo sobre correção do executor; os 13 elogios são de cards já existentes (viraram Modelos na Parte H).
- **Aprendido:** pedido de deck inteiro (tamanho, tradução, metatexto, número do nervo) se resolve por script ou lote do deck, não card a card; Davi reverteu a regra de 20/11 (tradução em todo termo) para “só anatomia e nomenclatura”; IO do Kenhub precisa do qualificador visível (nova arquitetura); “vai e volta” = hide one guess one, “juntar tudo” = um card; Modelo elogiado alterado depois (1792697136054) volta ao texto aprovado.
- **Custo:** 12 grupos que reliam 115 KB cada estouraram o limite duas vezes; o modo econômico (cartilha de 5 KB, 6 lotes, imagens num passo só, varredura em um agente) fechou a rodada. Preço: registro por item (similares, exemplo, modelo) mais raso, declarado como pendência do gate.
- **Para o Revisor Mestre:** lacuna que sai pela raiz traduzida; autoral > 45 palavras em série; metatexto; lógica abstrata no 81 (seção 25/11 no APRENDIZADO-REVISOR). Sem medição cega nova.

## 27/11/2026 — rodada `arquivos-trabalho/comentarios-2026-11-27` (Claude)

- **Pedido:** “corrige os comentários que faltam todos / corrige os que tem o mesmo problema mas eu ainda não mencionei”. 105 pendências (sobras de 25 e 26/11 + comentários novos no deck de inervação do digestório), em 12 famílias (`familias.json`).
- **Aprendido:** Davi reverteu a tradução da AN14 (“deck anato tem que vir sempre em português”); as edições dele na AN14 (“MUDEI UNS CARDS, APRENDE”) ensinam uma informação por card, mais lacunas no mesmo fato e o sistema também como lacuna; prova que pede “descreva a inervação de X” exige um organizador por órgão; o zoom do Anki dele é 160% (tamanho de figura e texto calibrados para isso).
- **Custo:** três agentes Sonnet, um por família (figuras dos cards de texto, visual do Kenhub, parecer dos reescritos); o principal escreveu os textos e o diagnóstico uma vez por família.

## 01/12/2026 — rodada `arquivos-trabalho/comentarios-2026-12-01`

- Escopo: 78 notas na abertura e seis novas durante a rodada, com três marcações alteradas. Diagnóstico por família e aplicação reservada para o final. Edição posterior de Davi em 1795859798230 preservada com seus novos índices.
- Aprendido: modelo de formato não valida anatomia (língua IX sensibilidade/gustação; XII motor salvo palatoglosso X); verso responde ao porquê específico; figura real não basta se a seta aponta para fundo ou título; separar duas frentes sem esvaziar os irmãos com histórico. Parte K do MODELOS-AUTORAL e dois bloqueios funcionais com testes.
- Validação anterior: 1794491899516 tem crítica → correções de 20/25/26 de novembro → “AGORA FICOU TOP” nesta abertura; o elogio aprova o organizador atual, sem prova de autoria exclusiva da versão intermediária. 1791000307177 (“TOPPPPPPP”) e 1794500223206 (“TOPPP SÓ ESPECIFICA QUE É NO PÂNCRAS”) foram preservados na dimensão aprovada. Não houve validação posterior às correções de hoje.
- Varredura: triagem de 300 notas, leitura textual das 130 sinalizadas e das frentes restantes; casos de IO e figuras sem inspeção integral ficaram incertos. Suspeitas factuais não encerradas por simples negrito permanecem na fila com motivo.
- Revisor: 37 notas de texto com parecer independente; sete ajustes iniciais e um verso extra incorporados. CLI Claude/Sonnet retornou limite429; não se simulou esse parecer nem nova medição cega. Registro F01 parcial declara o alcance real.

## 01/12/2026 — rodada `arquivos-trabalho/comentarios-2026-12-01b`

- Pedido: ampliar busca de imagens para variedade e qualidade já na entrega. Aprendizado persistido na skill e no MODELOS-AUTORAL, sem tratar figura retirada como figura melhorada.
- Revisão independente textual: 51 propostas; 18 preservadas, 31 ajustadas, duas pendentes (limites de intumescências e agrupamento três de três com quatro irmãos estudados). Dois comentários de IO revistos à parte. Exemplos concretos: superior ainda visível no destino entregava grupo venoso; alvo indesejados na via hiperdireta era genérico apesar do mecanismo corrigido.
- Varredura: 300 notas; 181 sem defeito no alcance textual da triagem, 75 defeitos, 44 incertas. Suspeitas visuais não inspecionadas não viram aprovação. Pendências e vínculos com correções de destaques guardados na rodada. Sem validação posterior das correções de hoje e sem nova medição cega F01.

## 03/12/2026 — comentarios-2026-12-03

- Separar a revisão de destaques da intervenção de escrita, inclusive nos IOs. Ajustar a disposição de acordo com a dimensão marcada.
- Procurar duplicatas por relação recuperada, com cada índice dos clozes avaliado separadamente. No seio reto, o lado que Davi aprovou recupera a união em três direções.
- Organizar conjuntos anatômicos pelos seus componentes. Quando dois livros usam nomes próximos para conjuntos diferentes, explicitar a convenção nas linhas e no verso.
- Na UC01, cruzar cada questão de prova com os cards vivos e associados. Para o Step, buscar AnKing que ensine a mesma relação ou uma lacuna de mecanismo. Julgar cobertura por relação reconstruível.

## 03/12/2026 — comentarios-2026-12-03b

- Transformar lista em tabela quando os itens compartilham eixos e Davi pede comparação visual. Preservar os índices e conferir a frente com lacunas tapadas a 390 px.
- Trocar a lacuna de direção quando a frente já anuncia qual será o sentido. A pista visível deve exigir o nome da forma ou do mecanismo que explica o efeito.
