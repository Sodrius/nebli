# NEBLI

O NEBLI é um método para transformar aulas de medicina em decks de flashcards para o Anki. Cada deck segue o fio da aula e ajuda a lembrar seus mecanismos, comparações e fatos-chave.

## Como criar seu primeiro deck

Você pode aplicar o método com os materiais de uma aula e o Anki. Comece com um único bloco da aula para testar o formato.

1. **Reúna as fontes.** Leia os slides e suas anotações ou a transcrição. Use apostilas, exercícios, questões com gabarito e a bibliografia para completar os pontos que a aula ensina.
2. **Liste o que precisa ser lembrado.** Percorra o material em ordem. Escreva cada objetivo como algo que você precisa conseguir explicar, distinguir ou identificar. Registre a fonte de cada item.
3. **Procure cards que já cobrem a lista.** Comece pelos seus decks. Se você tiver acesso ao AnKing, consulte as seções do tema e aproveite os cards que cobrem um objetivo da aula. Crie cards próprios para as lacunas.
4. **Escreva perguntas curtas.** Situe o assunto e mostre a relação que leva à resposta. No Anki, escolha o tipo de nota com lacunas (Cloze) e use `{{c1::resposta}}` para ocultar o termo a lembrar. Prefira uma resposta inequívoca de uma a três palavras. No verso, acrescente uma explicação curta ou uma consequência. Use uma figura focada e legível quando o objetivo for identificar uma estrutura ou interpretar um gráfico.
5. **Revise no Anki.** Abra as prévias e tente responder de memória. Compare o deck com a lista para encontrar lacunas e duplicatas. Se houver questões da aula, tente reconstruir as respostas com o que os cards cobram.

### Exemplo de flashcard

**Texto da nota**

> Em uma fibra nervosa mielinizada, o potencial de ação é regenerado nos nós de Ranvier. Esse modo de propagação é chamado de `{{c1::condução saltatória}}`.

**Verso**

> A mielina reduz a perda de corrente entre os nós. A despolarização chega ao nó seguinte, onde um novo potencial de ação é gerado.

Se você usar um assistente de IA, envie os materiais da aula e este guia junto com o pedido.

> Use o método NEBLI para montar um deck desta aula. Primeiro, liste o que preciso saber em ordem e indique a fonte de cada item. Depois, escreva cards curtos para os itens que ainda não estão cobertos, com a relação principal visível na frente e uma explicação breve no verso. Confira se o conjunto permite responder às questões da aula.

## Materiais para compartilhar

Os add-ons, o arquivo de referência e o deck NEBLI completo estão previstos para uma publicação futura.

## Documentação do projeto

- [Como escrever um bom flashcard](flashcards/projeto/MODELOS-AUTORAL.md)
- [Como estruturar um deck por aula](flashcards/projeto/GUIA-4-AULA.md)
- [Pipeline de produção e revisão dos decks](flashcards/projeto/EXECUCAO-DECK-AULA.md)

<details>
<summary>Índice de trabalho do NEBLI</summary>

Entrada do executor em [CLAUDE.md](CLAUDE.md) e [AGENTS.md](AGENTS.md).

| Preciso saber | Documento |
|---|---|
| Onde estamos, quem faz o quê, próxima aula | [ESTADO-ATUAL.md](ESTADO-ATUAL.md) |
| O que Davi quer (regra única) | [MEMORY.md](MEMORY.md) |
| Como fazer um deck, passo a passo | [EXECUCAO-DECK-AULA](flashcards/projeto/EXECUCAO-DECK-AULA.md) |
| Completar decks após a prova, com minha aprovação | [REVISAO-POS-PROVA](flashcards/projeto/REVISAO-POS-PROVA.md) |
| Falas de Davi, com data | [FEEDBACKS](flashcards/projeto/FEEDBACKS.md) |
| Onde estão fontes, livros e modelos | [ACERVOS-REFERENCIA](flashcards/projeto/ACERVOS-REFERENCIA.md) e [bibliografia/](bibliografia/README.md) |
| Explicação por Tab | [Guia](GUIA-EXPLICACOES-TAB.md) e `config/explicacao-tab.md` |
| Add-on próprio para compartilhar ao final | [ADD-ON-NEBLI.md](ADD-ON-NEBLI.md) |
| Documentos superados, preservados | [arquivo/](arquivo/README.md) |

Deck é a entrega padrão. E1–E3 só sob pedido: [didatica/](didatica/), [exemplares](EXEMPLARES.md), [anti-exemplares](ANTI-EXEMPLARES.md).

Código em `nebli/`, add-ons em `anki-addon/`, evidências por aula em `arquivos-trabalho/deck-aula-*`, backups técnicos em `backups/`. Esses diretórios não são lixo.

</details>
