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
