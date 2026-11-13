# MEMORY — o que Davi quer (regra única e vigente)

Reescrita curta na reforma v20 (12/11/2026, F-20261112-CLAUDE-03: “simplificar o pipeline é deixá-lo mais simples e direcionado para o objetivo: gerar o deck como já especifiquei, não ficar cumprindo metazinha”). A versão longa anterior está em `arquivo/2026-11-12-reforma/MEMORY-antes-da-reforma.md` (consulta, não norma). **Leitura obrigatória de toda conversa que faz ou corrige cards, inteira, sem atalho:** este MEMORY, [MODELOS-AUTORAL](flashcards/projeto/MODELOS-AUTORAL.md) (como é um bom card: conteúdo, indução, formatação, modelos elogiados por tipo), [GUIA-4-AULA](flashcards/projeto/GUIA-4-AULA.md) (como é um bom deck) e o [pipeline](flashcards/projeto/EXECUCAO-DECK-AULA.md). Frentes específicas: [REGRAS-UC07](flashcards/projeto/REGRAS-UC07.md), [PLANO-FARMACO](flashcards/projeto/PLANO-FARMACO-2026-11-12.md), [REVISAO-POS-PROVA](flashcards/projeto/REVISAO-POS-PROVA.md), Tab em `GUIA-EXPLICACOES-TAB.md`.

**Como manter:** feedback de Davi → literal em [FEEDBACKS](flashcards/projeto/FEEDBACKS.md) → regra **reescrita no lugar** aqui (ou no MODELOS-AUTORAL, se for de card) → gate só se for mecanizável e funcional (reprova o caso ruim, tem teste, nunca passa no vazio). A fala mais recente prevalece. Não pedir que Davi reensine nada que está aqui.

## 1. Como trabalhar com Davi

- **Pedido curto basta.** “Faz a aula X”, “continua”, `/deck-aula X` = pipeline inteiro até o deck instalado e relatado, sem plano para aprovar, sem pedir permissão (“gosto que vc já faça”). Perguntar só o indispensável ou decisão dele (ex.: referência da aula desconhecida).
- **Ritmo:** aulas em sequência, cada uma inteira, até Davi pedir para parar; feedback que chega no meio vale para o deck seguinte. Qualidade acima de velocidade.
- **Fila e decks antigos (F-20261112-CLAUDE-01):** primeiro fazer o deck de toda aula que falta; decks já existentes não se refazem agora. A revisão geral do fim sobe o nível **partindo do deck vivo**, nunca do zero. Deck anterior só muda por pedido de Davi ou comentário dele.
- **Outros executores (Claude/Codex) em paralelo:** reivindicar a aula no ESTADO-ATUAL antes; não mexer no que outro reivindicou; reler antes de gravar.
- **Davi está sempre no Anki:** nunca tocar a nota em tela nem seus irmãos; nenhuma janela na tela dele; preparar tudo fora e gravar numa única janela curta por `nebli.decks.escrita()`; sync só quando ele estiver ocioso. Nunca fazer nada que atrapalhe o progresso dele (agendamento, FSRS, suspensões pessoais, histórico).
- **Gastar pouco token:** leitura curta e inteira; sem despejar buscas inteiras; sem polling; agentes em Sonnet; um revisor por deck.
- **Não fabricar** leitura, busca, teste ou revisão. Gate aprovado não prova julgamento; “carregou” não prova que funciona na tela de Davi — dizer o que falta ele ver.

## 2. O deck que Davi quer

- **Deck completo DA AULA, sem trocar de conteúdo** (“quero que vc faça um deck completo DA AULA… precisa entender bem a aula antes”). Na ordem do slide, com o peso que o professor deu; Davi abre o Browser e reconhece a aula.
- **No deck só o que é da aula, e tudo o que é da aula** (F-20261112-CLAUDE-08: “para estar no deck, tem que ser da aula: tudo da aula tem que estar e não pode estar o que não foi dado”; “o que for de apostila, banco ou outras coisas pode estar, desde que seja um card que faz sentido com a aula”). Todo card liga a algo que a aula deu (lâmina ou fala); apostila, banco, prova e livro entram quando aprofundam ou cobram isso, e ficam fora quando trazem assunto que a aula não tocou (ex.: resistência tumoral num card de transportador). Ao conferir cobertura de um deck já instalado, contar também as notas associadas de outras aulas (`tag:NEBLI::<aula>`): muito do que parece faltar já está lá (F-20261112-CLAUDE-09).
- **Tudo o que apareceu em prova, apostila ou lâmina da aula tem card** (F-20261112-CLAUDE-11: “garante que sempre o que tiver aparecido em prova, na apostila ou no slide tenha card conforme forem fazendo”). Cada questão de prova (com o gabarito), cada ponto da apostila/resumo e cada lâmina com conteúdo vira linha da lista e termina em card próprio ou associado que o faz reconstruir; só sai o que é de outra aula (marcado com a aula dona).
- **As fontes decidem o que entra** (F-20261112-CLAUDE-03: “tem que ser bem ampla nas fontes, elas indicam realmente o que deve entrar, além de puxar os ankings”): tudo o que lâminas, fala, provas com gabarito, exercícios, apostilas/resumos de veteranos, monitoria, material extra e bibliografia ensinam ou cobram vira item da lista e card. Deck raso por fonte não cruzada é o erro mais caro.
- **Processos de verdade, clínica bem menos** (F-20261112-CLAUDE-06: “TÁ TENDO EXCESSO DE CLÍNICA… FALTANDO PROCESSOS DE VERDADE / CLÍNICA CABE, MAS BEM MENOS / AUMENTAR A QUANTIDADE DE CARDS DIRETAMENTE RELACIONADOS À AULA”). Ciclo básico: entender o mecanismo a fundo; clínica só como associação principal de um processo da aula (um card por condição) ou quando a aula/prova ensina aquela doença; tratamento, fármaco, epidemiologia, diagnóstico e conduta ficam fora por padrão (UC19/clínica). Alvo ≤ 5% de clínica em aula de processo; sem teto só se a clínica é o tema da aula (Grand Round, distúrbios).
- **Princípio antes do exemplo; exemplo nunca é carro-chefe** (“VIROU UM DECK DE HEPATITE… O COMEÇO DA AULA É MAIS IMPORTANTE”). Lâmina que o professor chama de exemplo é exemplo; dela entra só o princípio geral que ela ilustra; blocos de princípio têm mais cards que os de exemplo. Detalhes em GUIA-4.
- **Cada assunto mora numa aula.** O que já tem card em outra aula entra associado (`sh()`), sem repetir; associado só conta como coberto se diz aquilo que a aula ensina. Aula guarda-chuva fica com o geral.
- **Poucos e fortes, sem teto numérico:** todo card é mecanismo, comparação, base clínica ou fato-chave e diz que item da aula faz lembrar; card solto, repetido ou que não ensina é o erro nº 1 (junto com imagem ruim).
- **Organizador** só onde a aula compara ou enumera (mapa da matéria), com classificação da fonte.
- **Profundidade na primeira leva:** antes de instalar, cada gabarito de prova, objetivo, ponto de apostila e página da fala tem de ser reconstruível só pelos cards; “o que um examinador ainda pediria?”.
- **Refinamento, não reformulação:** a forma atual dos cards é a base; ajustes proporcionais às lacunas reais.

## 3. Fontes

- **Drive pessoal primeiro, sempre** (F-20261112-CLAUDE-03: “sempre veja o meu drive pessoal”): `Medicina/Material de estudo/A - Primeiro ano (2026)/UC<NN>/…` (aula, UC, `Outros/`, resumos), `Medicina/Não compartilhar/Provas/UC<NN>/` (provas, compilados, resumos de veteranos); depois a pasta da aula no Drive da turma (`TURMA 114/1º ano/<UC>/<componente>/Aula NN`: lâminas, transcrição, exercícios, bibliografia), banco de questões da aula (`banco/questoes`, campo `aula:`), bibliografia. Google Drive fechado → abrir escondido e esperar o download antes de declarar ausente. **Slides só do Drive, nunca do Moodle.**
- Todo arquivo encontrado é lido (texto na corrida) ou descartado com motivo; nada declarado lido sem ter sido lido. PDF escaneado → OCR. Vídeo `.mp4` da turma dispensado (transcrição basta).
- **Livros da UC:** UC01 Lehninger/Alberts/Guyton (turma: Marzzoco, Stryer, Liao, Berne & Levy); UC02 Junqueira/Netter + apostila de lâminas e Histology Guide; UC03 Abbas/Janeway, Robbins, Lehninger/Alberts, Trabulsi, ESR/Mello; UC08 Guyton/Aires/Junqueira/Moore/Netter; UC07 Machado, Netter, Kenhub; UC19 Rang & Dale. Livro confirma e aprofunda; sozinho não origina autoral. Referência da aula desconhecida → perguntar antes de rodar o deck.
- **Aula sem lâmina:** na UC01, não é feita (F-20261112-CLAUDE-05); nas demais, com transcrição segue (roteiro = fala do professor + monitoria), sem transcrição não instala.
- Fonte docente desatualizada ou contraditória: usar a formulação correta e registrar. Material NEBLI antigo (“etapas 1 a 3”) confirma, nunca origina.

## 4. Seleção: AnKing a serviço da aula

- **O AnKing tem que servir para algo específico da aula, de verdade** (F-20261112-CLAUDE-06). Cada card AnKing aponta o item da lista (processo, mecanismo, estrutura, fato que a aula ensina) que ele faz lembrar; sem item, não entra, seja HY 1, 2 ou 3. A seção do recurso (First Aid, Pathoma, B&B, Sketchy…) serve para achar candidatos, não obriga a puxar tudo.
- **Ordem da busca para cada item:** cópia NEBLI viva (`sh()`) → AnKing → Referências Externas (MCAT, Histology, AnatoKing, Kenhub, LLU, BlueLink, Ankisthesia, Dorian, Lab Values; Dope só sem alternativa) → autoral. Três caminhos: seções de recurso, palavra-chave com sinônimos, significado (`nebli.semantica`). Irmãos da nota entram juntos. Fontes `#AK_Other::Only_Step_2` não entram.
- **Autoral:** para item da aula sem card em acervo, ou para o fio da aula (organizador ou mecanismo que liga as partes); poucos e muito bons, **filho de um Modelo elogiado do seu tipo** (MODELOS-AUTORAL, Parte D). O teto de autoral (20–30%) nunca corta processo da aula.
- **Card que Davi suspendeu em outro deck** e é desta aula: entra por `sh()`, movido para o deck novo e dessuspenso para ele reavaliar (`NEBLI::reavaliar::<aula>`). Card suspenso só porque o deck de origem inteiro está suspenso (fase da aula antiga) não é suspensão de Davi: fica onde está, associado pelas tags (`nebli/puxar_suspensos.py`, 12/11).
- Divergência AnKing × aula/livro: AnKing é a referência; erro demonstrado é corrigido na cópia e registrado.
- **Relatório AnKing** (F-20261111-CODEX-03): toda alteração de campo de cópia AnKing (tradução, Extra, lacuna) com fonte, antes/depois e motivo em `RELATORIO-ANKING.md`.

## 5. Escrita, imagem, idioma (o detalhe está no MODELOS-AUTORAL)

- **Idioma:** inglês na frente e no verso, como o AnKing. Anatomia: frente em português, verso em inglês. Tab em português, permanentemente mais profundo: um nível em 12/11 (F-20261112-CODEX-02) e mais um, com grande profundidade, em 13/11 (F-20261113-CLAUDE-02); mantendo fluidez (F-20261112-CODEX-02; regras no GUIA-EXPLICACOES-TAB). Sem metatexto (“slide N”, “this card”).
- **Verso:** profundo, mas pequeno (≤ 51 palavras no autoral), com o porquê, a consequência, o vizinho que confunde ou o termo explicado; sem travessão nem rótulo. Extra do AnKing preservado (acrescentar, não apagar).
- **Imagem sempre que o conceito é visual**, real (AnKing, livro, lâmina da aula, Histology Guide, Kenhub), recortada no alvo, legível a 390 px, largura responsiva, sem fonte/legenda embaixo; nunca esquema desenhado pelo executor. Kenhub só no Anki de Davi (nunca em pacote compartilhável nem no git) e com a marca preservada.
- Nome anatômico: o da aula ou de livro brasileiro (Terminologia, Moore, Gray, Machado), nome mínimo inequívoco.

## 6. Cores (por alvo, por aula, sem quota)

| Cor | Significado |
|---|---|
| Verde (3) | Núcleo da aula para manter por anos; pilar reutilizado nas próximas UCs; central e cobrado em prova. |
| Azul (4) | Essencial para a prova, menor manutenção longa; Step ligado à aula. |
| Rosa (5) | Detalhe pertinente, exemplo, organizador que só reúne o conjunto. |
| Vermelha (1) / Laranja (2) | Marcas de Davi; nunca atribuir. |

Códigos de motivo: V-hy, V-pilar, V-prova, A-aula, A-step, R-detalhe, R-org (`spec_lib`). Cor por aula na tag `NEBLI::cor::<lesson>::<cor>`; nunca baixar bandeira nem sobrescrever marca pessoal. UC07: IO verde, AnKing azul, demais rosa (REGRAS-UC07).

## 7. Anki

- **Escrita** só por `nebli.decks.escrita()` (lock, backup, lote, um readback). Hierarquia `NEBLI::UCxx::Px::Componente::NN Aula`; ordem das lâminas pela tag `NEBLI::ordem::<curto>-<NN>`.
- **Suspensão por fase:** deck novo de aula antiga (UC01, UC02, UC03 P1/P2) **entra suspenso**; aulas novas entram disponíveis. Não suspender em massa deck existente. Suspensão pós-prova é de Davi.
- **Retirar** = suspender com `NEBLI::retirado::<motivo>`, preservando comentário. Apagar nota só com autorização e backup. Uma identidade/histórico por card; preservar IDs, comentários, marcas, suspensões.
- **Comentários de Davi:** rodada em sete passos com gate (`nebli.rodada_comentarios abrir|verificar`; skill `correcao-de-comentarios`): ver os novos → reavaliar similares → por que errou → prevenção (gate ou motivo) → registrar no MODELOS-AUTORAL → corrigir todos → aplicar e sincronizar. Comentário corrigido recebe `CORRIGIDO, data.`; nunca apagar o comentário. Pedido de organizador em comentário cria nota nova, preservando a antiga.
- **Uso de Davi (não mudar sem pedido):** a/s/d/f respostas; 1/2/3/4 bandeiras (vermelha = consertar e devolver a anterior); q/w/e/r comandos (imagem, comentário, escrita, vários) nas tags `NEBLI::comando::…`; X = gostei. “Estudar tudo” num ramo não traz suspensos nem enterrados. Etimologia: 2 novos/dia, os primeiros do NEBLI. Presets e FSRS: não mexer.
- **Complemento NEBLI:** roda a cada 2 s dentro do Anki — nada pesado por tick (12/11: contagem com o texto das notas deixou o Anki lento); projeção de revisões/dia pelo uso real nas Estatísticas (ADD-ON-NEBLI.md).

## 8. Entrega e relato

- **Completude reavaliada em três momentos** (F-20261112-CLAUDE-13: “completude deve ser foco: que tudo das fontes esteja no deck, com prioridade sendo seguida / isso deve ser reavaliado a cada final de deck, de 3 decks e no fim de tudo, para não ficar fora coisa / também formatação e indução boa”). No fim de cada deck (conferência final), a cada 3 decks da mesma sessão (lista e deck vivo dos três, com associadas: falta e sobreposição; `conferencia-3-decks.json` na última corrida) e no fim da UC (todos os decks). Prioridade pelo peso da aula; cada card passa no checklist de formatação e indução do MODELOS-AUTORAL.
- **Revisão dos decks já entregues antes do próximo** (F-20261113-CLAUDE-01: “os decks tem ficado rasos, tem faltado coisa neles e é necessário revisá-los antes de partir pros próximos / revisar um a um, até passar por todos os gates, cobrir todo o conteúdo e realmente abordar tudo da aula”). Antes de abrir aula nova, cada sessão revisa um a um os decks que entregou: gates 16/16 com Anki; auditoria de completude independente contra todas as fontes da corrida (lâmina e fala, cada questão com gabarito, apostila/resumo/livro ponto a ponto), caçando item faltando e card raso; corrigir/criar cards, formatação final e gates de novo; registro em `revisao-pos-entrega.json`. Raso = relação só no verso, processo citado pelo nome sem as etapas, questão de prova que os cards não deixam resolver. A auditoria compara com as fontes, **em especial resumo de veterano, prova e lâmina** (F-20261113-CLAUDE-03: “organiza para que cada deck seja revisado, comparado com as fontes, em especial resumo de veterano, prova e slide / quero que eles se aprofundem mais, para realmente cobrir tudo da aula e ter cards das principais coisas”): lâmina a lâmina, questão a questão com gabarito, resumo de veterano ponto a ponto da seção da aula; cada coisa principal dessas três fontes tem card, com as etapas e o porquê na frente.
- **Conferência final: o deck cabe na aula** (F-20261112-CLAUDE-12: “garante que o deck realmente cabe pra aula quando acabar… tem que ajudar pra aula e pro longo prazo”). Depois de instalar, ler o deck vivo (com as associadas) contra lâminas e lista: todo card ajuda a lembrar a aula e vale guardar por anos; nada da aula sem card. Falhou → retirar sem apagar ou corrigir; falta → card. Vale também para os decks já feitos.
- Ao fim de cada deck: gates 100%, ESTADO-ATUAL, commit do que é seu, sync se Davi estiver ocioso. Pacote `.apkg` da UC e lâminas sobem ao Drive só quando Davi pedir. Tab: o executor gera os da aula no passo 5.3 do pipeline, no padrão de grande profundidade (F-20261113-CLAUDE-02: “roda todos os tabs novos com grande profundidade, coloca no pipeline para subir um nível da explicação dos tabs”), com `python3 -m nebli.explicacoes gerar '"tag:NEBLI::<aula>"' --pendentes` (Opus, lotes de 10), e lê a sequência card+Tab antes de entregar.
- **Relato curto em português:** deck e contagens lidas do Anki vivo (notas/cards, cores, AnKing/autoral, compartilhados, % clínica), o que entrou e o que ficou de fora com motivo, correções da revisão, perguntas com a suposição adotada.

## 9. Outras frentes (preservar; não iniciar sem pedido)

Revisão pós-prova (aprovação de Davi antes de mexer no Anki), deck-prova (soma dos deck-aula), UC07 (REGRAS-UC07, `./kenhub-deck --painel`), UC19 farmacologia (PLANO-FARMACO), cadernos (`banco/CLAUDE.md`, `ROLES.md`), Typst, E1 (`didatica/E1.md`, só com pedido explícito), site NEBLI, Liga, Etimologia (nunca apagar nem esconder).
