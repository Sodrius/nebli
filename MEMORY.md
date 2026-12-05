# MEMORY — o que Davi quer (regra única e vigente)

Enxugado em 04/12 (F-20261204-CLAUDE-01/02: “vamos reduzir o pipeline […] não perderemos qualidade […] mais destaque o que importa e menos o que não importa”). Antes: `arquivo/2026-12-04-reducao/MEMORY.md` (consulta). **Leitura obrigatória de quem faz ou corrige cards:** este arquivo, a [CARTILHA](flashcards/exemplares/CARTILHA.md) e o [pipeline v22](flashcards/projeto/EXECUCAO-DECK-AULA.md). Frente específica (anatomia, bioquímica, UC01, UC21, Tabs, revisões): [REGRAS-FRENTES](flashcards/projeto/REGRAS-FRENTES.md); UC07: [REGRAS-UC07](flashcards/projeto/REGRAS-UC07.md).

## 1. O que mais importa

1. **Deck completo DA AULA**, sem trocar de conteúdo: entender a aula antes, tudo o que apareceu em lâmina, fala, prova (com gabarito), apostila e livro tem card, e nada que a aula não deu.
2. **Card que explica.** Autoral leva na frente o porquê ou o como; a lacuna cai no nome que isso produz. Descritivo não entra.
3. **AnKing a serviço da aula e entra como é.** Muito AnKing; HY das seções do tema por padrão; cada card serve a um item da aula. Não reescrever, não reformatar. Ruim ou fora do tema fica de fora.
4. **Sempre comparado com os exemplares.** Lacuna e negrito têm de existir e ser bons como os do Modelo; não se justificam por escrito. Os três erros que ele mais cobra: **indução ruim, negrito zuado, imagem ruim** (faltando, ilegível ou repetida).
5. **Sem limite de tamanho do deck.** Cada card é pequeno; o deck tem o tamanho que a aula pede.
6. **Processos de verdade, clínica bem menos** (um card por condição que a aula ou a prova cita; tratamento, conduta e epidemiologia fora, salvo se forem a aula). Princípio antes do exemplo; exemplo nunca é carro-chefe.
7. **Entregar sem burocracia.** Passo ou registro que não muda card não existe.

## 2. Trabalhar com Davi

- **Pedido curto basta:** “faz a aula X”, “continua”, `/deck-aula X` = deck instalado e relatado, sem pedir permissão. Perguntar só o indispensável (ex.: referência desconhecida).
- Aulas em sequência até ele pedir para parar; feedback no meio vale para o deck seguinte.
- **Primeiro o deck de toda aula que falta;** deck existente só muda por pedido ou comentário dele, e a revisão parte do deck vivo, nunca do zero. Neuroimagem e Sistema límbico não serão feitos (04/12).
- **Davi está no Anki:** nunca tocar a nota em tela nem irmãos; escrita só por `nebli.decks.escrita()`, em janela curta e espaçada (≥ ~10 min); sync com ele ocioso; nada de laço consultando o AnkiConnect; nada pesado no complemento. Nunca abrir a coleção viva com `sqlite3`.
- Outro executor trabalha em paralelo: reivindicar no ESTADO-ATUAL; não mexer no que é do outro.
- **Não usar o Codex** nas tarefas do Claude (30/11). IA local nunca escreve nem julga medicina.
- **Gastar pouco token:** sem despejo de busca, sem polling, um revisor por deck.
- **Não fabricar** leitura, busca, teste ou revisão. Gate verde não prova julgamento; dizer o que falta ele ver na tela.
- Explicar em português simples; termo técnico vem com uma frase do que é.

## 3. O deck

- Na ordem dos slides, com o peso que o professor deu; ele abre o Browser e reconhece a aula.
- **Fontes amplas decidem o que entra:** lâminas, fala, todas as provas da UC, exercícios, apostila e resumo de veterano, monitoria, material extra, livro. Lista página a página antes da busca.
- Cada gabarito de prova e objetivo é reconstruível só pelas frentes e versos. Prova que pede “descreva…” ganha organizador do caminho inteiro.
- **Cada assunto mora na aula mais nova que o usa:** o que já tem card entra como associada (`sh()`), passa para o deck novo, dessuspensa, ligada à antiga pela tag. “Outra aula” não deixa fora o que esta aula ensina.
- **Card pequeno:** autoral com frente curta e verso de 1 a 3 linhas (referência: ≤ 45 palavras no total; medir e avisar). Poucos e fortes: card solto, repetido ou que não ensina é erro.
- **Organizador** onde a aula compara ou enumera, com classificação de fonte.
- Referências de proporção (avisos, não travas): autoral ≤ 50% dos cards; clínica ≤ 5% em aula de processo. Deck-modelo: UC03 70 Choque e CIVD.

## 4. Fontes

- **Drive pessoal primeiro:** `Medicina/Material de estudo/A - Primeiro ano (2026)/UC<NN>/…`, `Medicina/Não compartilhar/Provas/UC<NN>/`; depois a pasta da turma, banco (`banco/questoes`) e bibliografia. **Slides só do Drive, nunca do Moodle.**
- Todo arquivo é lido ou descartado com motivo. PDF escaneado → OCR. Vídeo da turma dispensado.
- Livros: UC01 Lehninger/Alberts/Guyton; UC02 Junqueira/Netter; UC03 Abbas/Janeway, Robbins, Trabulsi; UC08 Guyton/Aires/Junqueira/Moore/Netter; UC07 Machado/Netter/Kenhub; UC19 Rang & Dale. Livro confirma e aprofunda, sozinho não origina autoral.
- Sem lâmina: UC01 não faz; demais, com transcrição segue. Fonte errada: usar o certo e registrar. Material NEBLI antigo confirma, não origina.

## 5. Seleção

- Ordem por item: cópia NEBLI viva → AnKing → Referências Externas (MCAT, Histology, AnatoKing, Kenhub, LLU, BlueLink, Ankisthesia, Dorian, Lab Values; Dope só sem alternativa) → autoral. `#AK_Other::Only_Step_2` não entra. Osler: acervo clínico, uso a definir.
- Ler as seções do recurso que cobrem o tema e puxar todo card de mecanismo, definição, número ou comparação que a aula ensina ou a prova cobra, mesmo pouco cobrado.
- **Autoral** só para o que o acervo não tem ou para o fio da aula; filho de um exemplar do mesmo tipo.
- AnKing que diz o mesmo substitui o autoral. Erro demonstrado em cópia: avisar no relato antes de mudar. Alteração em associada AnKing continua no `RELATORIO-ANKING.md`.

## 6. Escrita, imagem, idioma (exemplos na CARTILHA)

- Inglês na frente e no verso; **só anatomia com frente em português** (verso em inglês). Tradução (`<b>Em português</b>`) só em anatomia ou nomenclatura. Sem metatexto (“slide N”, “the professor”). Sem travessão nem rótulo no verso.
- **Imagem sempre que o conceito é visual:** real, focal, legível a 390 px com o zoom de 60% dele, altura explícita, sem fonte embaixo, sem repetir no deck, olhada uma a uma antes de entrar. Nunca esquema desenhado. Pedido sem figura depois de busca ampliada: retirar e marcar CORRIGIDO.
- Anatomia: toda estrutura nomeada nas fontes tem card, IO do Kenhub primeiro (detalhe em REGRAS-FRENTES).

## 7. Cores (por alvo, por aula, sem quota)

| Cor | Significado |
|---|---|
| Verde (3) | Núcleo para anos; pilar; central e cobrado em prova; AnKing HY 1–2 |
| Azul (4) | Essencial para a prova, menor manutenção longa; Step ligado à aula |
| Rosa (5) | Detalhe, exemplo, organizador que só reúne |
| Vermelha (1) / Laranja (2) | Marcas de Davi; nunca atribuir |

Códigos em `spec_lib`; tag `NEBLI::cor::<lesson>::<cor>`; nunca baixar bandeira. UC07: IO verde, AnKing azul, demais rosa.

## 8. Anki

- Hierarquia `NEBLI::Primeiro ano::<semestre>::UCxx::Px::Componente::NN Aula`; ordem pela tag `NEBLI::ordem::<curto>-<NN>`. Deck novo de aula antiga entra suspenso; aula nova, disponível.
- Retirar = suspender com `NEBLI::retirado::<motivo>`. Apagar só com autorização e backup. Preservar IDs, histórico, comentários, marcas e suspensões dele.
- Comandos dele: a/s/d/f respostas; 1–4 bandeiras (vermelha = consertar e devolver a anterior); q/w/e/r = imagem, comentário, escrita, vários (`NEBLI::comando::…`); Shift = corrigir destaques e avaliar o deck de origem; X = gostei. Presets e FSRS: não mexer. Etimologia: preservar.

## 9. Comentários dele melhoram os próximos decks

Rodada pela skill `correcao-de-comentarios` (`nebli.rodada_comentarios abrir|verificar`): ver os novos, corrigir copiando o exemplar, procurar os irmãos do defeito, aplicar, e **alimentar o banco** (`python3 -m nebli.banco_exemplares incorporar <pasta>`). Dez comentários iguais viram uma família com contagem; só entram como caso os que mostram outra face. Erro que volta sobe na cartilha. Nunca apagar o comentário; corrigido leva `CORRIGIDO, data.`

## 10. Entrega

- Fim do deck: gates verdes, conferência final no deck vivo (com associadas) contra lâminas e lista, ESTADO-ATUAL, commit do que é seu, sync se ele estiver ocioso, cores do Drive (pendência não segura o deck). Tabs pausados. Pacote e lâminas ao Drive só a pedido.
- **Relatório final completo e sucinto em português** no chat: o que foi feito, contagens lidas no Anki, tempo, avisos que sobraram, pendências com motivo.

## Como manter

Feedback → literal em [FEEDBACKS](flashcards/projeto/FEEDBACKS.md) → se for de card, família no banco; se for de processo, **reescrever a linha aqui** (nunca acrescentar seção datada) → gate só se reprovar um erro real. A fala mais recente prevalece. Outras frentes (pós-prova, deck-prova, UC19, cadernos, Typst, E1 só a pedido, site, Liga): preservar, não iniciar sem pedido.
