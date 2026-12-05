# NEBLI — entrada de toda sessão (Claude, Codex e qualquer executor)

1. [ESTADO-ATUAL.md](ESTADO-ATUAL.md): o que fazer agora e quem está com o quê.
2. **Leitura obrigatória, inteira, nesta conversa** (sem atalho): [MEMORY.md](MEMORY.md) (o que Davi quer), [CARTILHA](flashcards/exemplares/CARTILHA.md) (como é um bom card, com exemplares) e o [pipeline v22](flashcards/projeto/EXECUCAO-DECK-AULA.md). Exemplar inteiro e comentado, quando precisar: `python3 -m nebli.banco_exemplares ver <nid>` ou `buscar <assunto>`. O resto é consulta.
3. **Profundidade e cobertura (Davi, 16/11), para toda conversa:** card autoral **explica o porquê/como**; **tudo da aula planejado, página a página** antes de buscar; AnKing HY das seções do tema entra por padrão e **entra como é** (04/12). `python3 -m nebli.gates_v20 <corrida>` mostra onde a corrida está.
4. Para fazer um deck: **pipeline v22** — fontes → lista antes da busca → uma passada de busca e montagem → um revisor contra os exemplares → instalar e relatar. Cinco travas (`nebli/gates_v22.py`); o resto é aviso. Sem limite de tamanho de deck. Mudança no jeito de fazer deck = feedback → regra reescrita no lugar → gate só se reprova erro real.

## Pedido curto

“Faz a aula X”, “continua”, `/deck-aula X` ou só o nome da aula = pipeline inteiro até o deck instalado (sem Tabs por ora) e relatado (MEMORY §8), sem plano para aprovar, sem parar no meio. Aulas em sequência até Davi pedir para parar; feedback que chegar vale para o deck seguinte. **Fila atual:** UC01 inteira (plano `flashcards/projeto/PLANO-GERACAO-UC01-UC02-2026-11-12.md`).

## Limites que não mudam

- **Tabs pausados (Davi, 19/11, F-20261119-CLAUDE-01):** “não precisa rodar tabs para nenhum card sendo feito por agora”. Nenhuma conversa roda `nebli.explicacoes gerar` até Davi liberar; o gate do Tab fica pendente por `config/tabs-pausados.json`.

- Davi estuda no Anki enquanto o executor trabalha: nunca tocar a nota em tela nem irmãos; escrita só por `nebli.decks.escrita()`, numa janela curta; sync quando ele estiver ocioso; nada pesado no complemento (roda a cada 2 s).
- Outro executor trabalha em paralelo: reivindicar a aula no ESTADO-ATUAL antes; não mexer no que ele reivindicou; reler antes de gravar.
- Preservar originais AnKing, IDs/histórico, comentários, marcas e suspensões pessoais. Não apagar notas sem autorização de Davi e backup. Arquivar documento superado em `arquivo/` com hash.
- Não fabricar leitura, busca, teste ou revisão. Gate aprovado não prova julgamento.

## Outras rotas (só sob pedido)

- **Comentários de Davi:** skill `correcao-de-comentarios` (`python3 -m nebli.rodada_comentarios abrir|verificar <pasta>`); cada rodada alimenta o banco de exemplares (`python3 -m nebli.banco_exemplares incorporar <pasta>`), que muda a CARTILHA do próximo deck.
- **Revisão profunda dos decks entregues (UC02 → UC01):** [REVISAO-PROFUNDA-DECKS](flashcards/projeto/REVISAO-PROFUNDA-DECKS.md); `python3 -m nebli.revisao_profunda painel UC02`; revisor que aprende em [APRENDIZADO-REVISOR](flashcards/projeto/APRENDIZADO-REVISOR.md).
- **Revisão pós-prova:** [REVISAO-POS-PROVA](flashcards/projeto/REVISAO-POS-PROVA.md) — sugestões completas e aprovação de Davi antes de mexer no Anki.
- **UC07 / Kenhub:** começar por `./kenhub-deck --painel`; regras em [REGRAS-UC07](flashcards/projeto/REGRAS-UC07.md).
- **UC19 farmacologia:** [PLANO-FARMACO](flashcards/projeto/PLANO-FARMACO-2026-11-12.md).
- E1 só com pedido explícito (`didatica/E1.md`). Cadernos: `banco/CLAUDE.md` e `ROLES.md`. Typst: `typst-template/CLAUDE.md`. Site, liga e Etimologia: preservar. Índice: [README.md](README.md).
- Desfazer a reforma de 12/11, se der problema: tag `pre-reforma-2026-11-12` (documentos e código) e `python3 -m nebli.limpeza restaurar` (corridas compactadas).
