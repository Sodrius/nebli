# NEBLI

**Um método para criar flashcards de medicina no Anki a partir das suas aulas.**

[Comece aqui](#como-criar-seu-primeiro-deck) · [Veja um flashcard](#exemplo-de-flashcard) · [Materiais para compartilhar](#materiais-para-compartilhar)

![Da aula ao flashcard. Um esquema indica os nós de Ranvier e um exemplo mostra como ocultar o termo “condução saltatória” para praticar a lembrança.](.github/media/nebli-readme.png)

## O que o NEBLI faz

O NEBLI transforma os objetivos de uma aula em um deck de revisão. Os cards acompanham o raciocínio da aula, dos mecanismos centrais às comparações e aos fatos-chave. Cada card tem um objetivo de aprendizagem e deve fazer sentido mesmo quando aparece sozinho, meses depois.

## Como criar seu primeiro deck

Escolha um bloco de uma aula e abra o Anki. Para começar, você só precisa dos seus materiais de estudo.

1. **Leia as fontes da aula.** Comece pelos slides e pelas anotações ou transcrição. Use apostilas, exercícios, provas com gabarito e bibliografia para completar o que a aula ensina.
2. **Faça uma lista em ordem.** Para cada bloco, anote o que você precisa conseguir explicar, comparar ou identificar. Registre a página ou o slide de cada objetivo.
3. **Reaproveite os cards que já existem.** Procure primeiro nos seus decks e, se tiver acesso, nas seções do AnKing sobre o tema. Crie cards próprios para os objetivos que continuarem sem cobertura.
4. **Escreva o card.** Na frente, situe o assunto e deixe visível a relação que leva à resposta. Oculte um termo curto e inequívoco. No verso, acrescente o porquê ou uma consequência em poucas linhas. Se a tarefa for identificar uma estrutura ou interpretar um gráfico, use uma figura focada e legível.
5. **Confira o deck.** Responda às prévias antes de revelar o verso. Cheque se cada objetivo da lista tem um card, se há duplicatas e se as revisões permitem reconstruir as respostas às questões da aula.

### Exemplo de flashcard

**Objetivo da aula.** Identificar o modo de propagação do potencial de ação em fibras mielinizadas.

No Anki, clique em **Adicionar**, escolha o tipo de nota **Cloze** (lacunas) e cole o texto abaixo no campo principal.

```text
Nas fibras mielinizadas, o potencial de ação é regenerado nos nós de Ranvier.
Esse modo de propagação é chamado de {{c1::condução saltatória}}.
```

<details>
<summary>Ver o verso para copiar no campo extra</summary>

**Condução saltatória.** A mielina reduz a perda de corrente entre os nós. A despolarização chega ao nó seguinte, onde um novo potencial de ação é gerado.

</details>

A lacuna pede o nome do mecanismo. O verso explica como a despolarização chega ao próximo nó. [Manual do Anki sobre lacunas](https://docs.ankiweb.net/manual/editing#cloze-deletion).

<details>
<summary>Usar o método com um assistente de IA</summary>

Envie os materiais da aula e este guia com o pedido abaixo. Se tiver cards sobre o tema, envie também uma lista deles.

> Use o método NEBLI para montar um deck desta aula. Primeiro, liste em ordem o que preciso explicar, comparar ou identificar e indique a fonte de cada item. Depois, aponte quais objetivos os cards que enviei já cobrem e escreva cards para as lacunas. Deixe a relação principal visível na frente e acrescente uma explicação breve no verso. Confira se o conjunto permite responder às questões da aula.

</details>

## Materiais para compartilhar

O [guia acima](#como-criar-seu-primeiro-deck) já pode ser usado para montar seu próprio deck. Os **add-ons do NEBLI**, o **arquivo de referência** e o **deck NEBLI completo** ficam para uma publicação futura.

## Documentação do projeto

- [Modelos de flashcards](flashcards/projeto/MODELOS-AUTORAL.md) com exemplos de mecanismo, comparação e identificação visual.
- [Guia de decks por aula](flashcards/projeto/GUIA-4-AULA.md) com critérios de cobertura e organização.
- [Pipeline de produção e revisão](flashcards/projeto/EXECUCAO-DECK-AULA.md) com as etapas e checagens usadas no projeto.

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
