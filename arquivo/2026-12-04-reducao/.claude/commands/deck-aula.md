---
description: Faz o deck-aula inteiro com as preferências vigentes de Davi (pipeline v20)
argument-hint: <nome, número ou pasta da aula> [observações]
---

Argumentos: $ARGUMENTS

Faça o deck desta aula do começo à entrega, sem pedir aprovação, pelo pipeline v20 (`flashcards/projeto/EXECUCAO-DECK-AULA.md`):

1. `ESTADO-ATUAL.md`: conferir se a aula está livre e reivindicar (“Com Claude: <aula>”). Sem argumento, pegar a próxima da fila.
2. Ler inteiros, nesta conversa: `MEMORY.md`, `flashcards/projeto/MODELOS-AUTORAL.md`, `flashcards/projeto/GUIA-4-AULA.md`, o pipeline e as FEEDBACKS novas; registrar aprendizados próprios (`python3 -m nebli.leitura registrar <corrida>`).
3. Fontes amplas, Drive pessoal primeiro (`python3 -m nebli.fontes …` e `… buscar …`), cada arquivo lido ou descartado.
4. Lista do que tem que ser sabido de todas as fontes (`python3 -m nebli.lista esqueleto|congelar`), antes de buscar.
5. Montar: AnKing a serviço de cada item da aula (clínica fora salvo a aula cobrar), autoral filho de Modelo elogiado; um revisor; gates v20 verdes; instalar (aula antiga suspensa); relatar (MEMORY §8); ESTADO-ATUAL; seguir para a próxima até Davi mandar parar.

**Etapas consecutivas, travadas (16/11):** abrir → fontes → planejamento (lista v2: tudo da aula página a página, com o porquê) → montagem (varredura AnKing HY, autoral que explica) → revisão (confere completude e profundidade) → instalar. Antes de cada passo, `python3 -m nebli.gates_v20 <corrida>`; as ferramentas recusam pular etapa.

Observações do pedido prevalecem sobre a fila. Feedback recebido durante o trabalho: FEEDBACKS (literal) → regra reescrita no lugar (MEMORY ou MODELOS-AUTORAL) → aplicar já.
