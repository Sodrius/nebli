# PIPELINE DE GERAÇÃO DE DECK — v21 (26/11/2026; base v20 de 12/11, profundidade de 16/11)

**26/11 (F-20261126-CLAUDE-01), v21:** Davi: “os decks tem saído rasos: planejamento tem sido ruim […] busca dos ankings não tem sido ampla […] autorais estão descritivos de fenômenos genéricos e superficiais […] bibliografia também não parece estar entrando sempre”; “com gate para cada uma dessas coisas”; “não […] burladas com lateralidades ou defeitos, tipo gate que passa e não avalia nada”. Medido nas aulas 81, 82 e AN14: a varredura aceitava qualquer “fora: …” (82: 26 de 29 HY fora; AN14: 64 de 64), o livro passava com 3 itens (81: 2), o “explica” era declarado pelo próprio executor e o lint de negrito obrigava o padrão que Davi corrigia. As travas do v21 conferem **conteúdo contra texto** (`nebli/gates_v21.py`, `nebli/lista.py` versão 3, `nebli/lint_cards.check_v21_destaques`; testes em `nebli/tests/test_gates_v21.py`), e, rodadas sobre 81, 82 e AN14, reprovam as três. Valem para lista congelada depois de 26/11 (`lista.CORTE_V3`); entregues não reabrem. Versão anterior: `arquivo/2026-11-26-v21/` (com hash).

| O que Davi pediu (26/11) | Etapa | Trava (o que ela confere) |
|---|---|---|
| planejamento em .md, sempre, com tudo do material | 3 | `PLANEJAMENTO.md` gerado ao congelar, com o hash da lista; sem ele ou desatualizado, gate 3 reprova. `ordem_logica` ≥ 150 caracteres. Página/lâmina “sem conteúdo” só se **repete um item que existe** ou **não tem texto** (< 300 caracteres; lâmina < 150) |
| bibliografia sempre, com abrangência | 2–3 | `referencia.arquivo` (seção extraída com `--livro`) + `trechos` com ≥ 3 páginas de texto; cada página do trecho vira item `fonte: livro` ou “repete <id>” |
| AnKing e TODO deck de referência, sempre (busca ampla 27/11) | 4 | gate 13: cada item tem consulta própria em `nebli.semantica buscar` (chave = id do item; 30 AnKing + 10 de cada acervo), que roda no AnKing e em todos os acervos; `nebli.semantica sugerir` lista as seções de recurso onde caiu o ranking da aula, e toda seção sugerida vai para a varredura e é lida inteira (gate s1); recebem decisão em `busca/decisoes.json` os 5 primeiros AnKing, **todo** AnKing ≥ 0,75, **todo** externo ≥ 0,68 e **todo** card das seções (HY ou não); “outra-aula” não vale para card achado por item desta aula com similaridade ≥ 0,78 (entra como cópia ou associada puxada) |
| “fora” não pode ser desculpa | 4 | decisão só `entra` (tem de estar no plano, cópia ou associada) ou motivo fechado **conferido no texto**: `repete:<card de referência do plano>` (metade das palavras em comum; repetir autoral não vale), `clinica` (o texto é clínico), `outra-aula:<deck NEBLI que existe>`, `only-step2` (tag na nota), `nao-relacionado` (as palavras do card não estão no material da aula) |
| autoral que explica, não descreve | 4–5 | todo autoral de item T1–T4/T7 aponta em `porque_no_card` o trecho literal do card que traz o porquê, com ligação causal; o revisor só aceita “explica” com `evidencia_porque` literal do card (gate 11) |
| cards organizadores de listas | 3–4 | item que enumera (tríade, critérios, fatores, consequências, etapas…) leva `elementos` (≥ 3); a montagem exige um card que traga todos (modelo: efeitos dos vírus; tríade da inflamação crônica), ou `nao_lista` com motivo |
| negrito zuado | 4 | `check_v21_destaques`: **resposta em negrito dentro do cloze**, assunto/pista **sublinhado** fora, negrito fora só no qualificador que discrimina (padrão das correções de 25/11 que Davi aprovou). As regras antigas que exigiam o contrário saíram |
| deck de choque e CIVD como exemplo | todas | régua do deck: 75 cards, 38 AnKing (51%) + 10 associadas, 37 autorais com ~44 palavras (GUIA-4 §2) |
| “falta de anking e excesso de autoral” (27/11, deck 85) | 4 | `a1_proporcao_autoral` no gate 13: autoral ≤ 50% dos cards do deck, associadas incluídas; “outra aula” não deixa fora card cujo conteúdo esta aula ensina (vem por `sh()`) |
| “deixa só anato em português” (28/11) | 4 | gate 7: `lint_cards.idioma_problemas` — deck `::Anatomia::` tem frente PT (verso EN) mesmo sem `idioma_frente`; fora da anatomia, frente e verso em inglês |
| “uso 60% de aumento” (28/11) | 4–6 | figura do Kenhub/IO com altura explícita (vh), igual na frente e no verso; CSS em `nebli/kenhub/css/`; trava `nebli/kenhub/tamanho.py` (simula zoom de 60%) |
| prova “descreva a inervação de X” sem card (27/11) | 3–4 | item de prova “descreva…” vira um organizador por órgão com os dois lados; o revisor aponta o card que traz a resposta inteira |
| “sempre puxar pra si quando fizer novo deck” (27/11) | 6 | apply e delta movem toda associada para o deck da aula, dessuspensa, associada à aula antiga pela tag (`puxar_para_aula`); gate 12 reprova associada fora do deck ou suspensa (`fora_do_deck`); deck já instalado: `python3 -m nebli.puxar_suspensos puxar <corrida>` |

**16/11 (F-20261116-CLAUDE-03):** “quero que no pipeline seja reforçada a profundidade do deck, que tem vindo com mts cards descritivos superficiais e não tem coberto de forma completa tudo”. Três mudanças: (1) o **planejamento é completo por construção**, página a página, e a revisão só confere; (2) todo item de mecanismo traz o **porquê** e todo autoral é julgado `explica|descreve`; (3) **AnKing HY das seções do tema entra por padrão**. Valem para corrida com `lista.json` de `versao` 2 (o esqueleto já cria assim); corridas abertas antes seguem a regra delas. Versão anterior: `arquivo/2026-11-16-profundidade/` (com hash).

**O que tem de ser simples é cada pedido de deck** (Davi, 12/11: “simplificar o pipeline é deixá-lo mais simples e direcionado para o objetivo: gerar o deck como já especifiquei, não ficar cumprindo metazinha”). Cinco passos, nove arquivos por corrida, doze gates que travam erros reais. A versão v19 (E0–E8, 54 arquivos, 78 gates) está em `arquivo/2026-11-12-reforma/EXECUCAO-DECK-AULA-v19.md`; corridas antigas seguem pelos gates da versão delas. O porquê de cada regra está no MEMORY; o que é um bom card, no MODELOS-AUTORAL; o que é um bom deck, no GUIA-4.

## Etapas consecutivas, travadas (16/11, F-20261116-CLAUDE-04)

Davi: “garante que isso vai acontecer sempre com gates + revisão e planejamento sempre no pipeline, que deve ocorrer em etapas”. Cada etapa só começa com as anteriores verdes; a ferramenta da etapa seguinte **recusa rodar** (`gates_v20.exigir`). Onde a corrida está e o que falta: `python3 -m nebli.gates_v20 <corrida>`.

| Etapa | O que entrega | Sai verde quando (gate) | Quem recusa se não estiver |
|---|---|---|---|
| 1 Abrir | leitura inteira, aprendizados | gate 1 | — |
| 2 Fontes | todo arquivo lido ou descartado, trechos achados | gate 2 | — |
| 3 Planejamento | lista com **tudo da aula, página a página**, `porque` em cada item de mecanismo, congelada | gate 3 | busca (`nebli.semantica`, `nebli.busca_acervos`) e `build.py` |
| 4 Montagem | varredura AnKing HY do tema, card para todo item, autoral que **explica** | gates 4–10 | `nebli.revisor_entrada` (o revisor não começa) |
| 5 Revisão | revisor único **confere** completude e profundidade (`explica|descreve`), tudo resolvido | gate 11 | `apply.py` (não instala) |
| 6 Instalar e entregar | instalado = plano, conferência final, relato (Tabs pausados desde 19/11) | gate 12 | — |

### O que Davi quer, em que etapa acontece, o que trava (consolidado em 20/11, F-20261120-CLAUDE-01)

Davi (20/11): “quero que vc consolide bem essas coisas como etapas funcionais do pipeline”. Cada linha é uma regra viva do MEMORY/MODELOS-AUTORAL/GUIA-4; a coluna da direita diz se é **trava** (gate que reprova, com teste) ou **julgamento** (revisor, conferência; gate não prova).

| Etapa | O que Davi quer (fala) | Como se cumpre | Trava |
|---|---|---|---|
| 2 Fontes | “as fontes decidem o que entra”; Drive pessoal primeiro; slide só do Drive | `nebli.fontes`; todo arquivo lido/descartado; **todas** as provas da UC buscadas pelos termos | gate 2 |
| 3 Planejamento | “tudo da aula tem que estar e não pode estar o que não foi dado”; prova, apostila, lâmina, fala: tudo com card | lista v2 página a página; `porque` em todo item de mecanismo; exemplo ≠ princípio | gate 3 (congelada antes da busca) |
| 4 Montagem · AnKing | “puxar mais anking hy”; AnKing a serviço da aula; autoral só para lacuna provada | varredura HY das seções do tema, decisão card a card | gate 5 |
| 4 Montagem · card | “explica algo e ajuda a decorar”; porquê na frente; lacuna 1–3 palavras, uma resposta; negrito que dirige o olhar; sem hífen no verso | autoral filho de Modelo; checklist do MODELOS-AUTORAL | gates 6, 7 (forma) · profundidade e indução: revisor (gate 11) |
| 4 Montagem · tamanho | “média grande de cards grandes”; “profundos, mas pequenos” | frente curta, verso 1–3 linhas, medir o deck inteiro | **gate 7: média ≤ 45 palavras por autoral (frente + verso)** |
| 4 Montagem · imagem | imagem real, focal, legível; “não ficar repetindo entre cards” | figura olhada uma a uma **antes de entrar no card**; a lâmina de origem declarada em `imagens-vistas.json`; recorte diferente por card | gate 8 (legível, item visual com figura) **+ figura repetida reprova + lâmina declarada tem de bater com o slide do card** |
| 4 Montagem · foco | “processos de verdade, clínica bem menos”; princípio pesa mais que exemplo | ≤ 5% clínica fora de aula clínica; mais cards nos blocos de princípio | gate 10 |
| 4 Montagem · repetição | “diminui a quantidade de cards sem diminuir a informação” | associada (`sh()`) em vez de repetir; fundir c1+c1 (C4b) | gate 9 (mesma resposta) · fusão: revisor |
| 5 Revisão | “como se eu tivesse analisando os cards”: indução, negrito, imagem | revisor único + Revisor Mestre F01; falta achada volta à lista | gate 11 (explica/descreve, lacuna e negrito analisados por ocorrência) |
| 6 Entregar | “garante que o deck cabe na aula”; completude no fim de cada deck, a cada 3 e no fim da UC | apply; conferência final no deck vivo com associadas; relato em português | gate 12: instalado = plano **+ `conferencia-final.json` com veredito e nada sem card** |
| 6 Entregar | visualizar as aulas com deck pelas cores no Drive | `nebli.cores_drive` depois da instalação ou revisão | cor confirmada pela API ou pendência no relato |
| sempre | Davi está no Anki; Anki livre; Tabs pausados | `escrita()` em janela curta; sync ocioso; nada de `explicacoes gerar` | lock da escrita · `config/tabs-pausados.json` |

As três travas em negrito valem para corrida com lista congelada desde 20/11 (`gates_v20.CORTE_20_11`); entregues antes não reabrem. Medida que motivou a do tamanho: os últimos decks da UC03 (75, 77, 78) têm média de 50–55 palavras por autoral; a Histologia da UC02 (sem queixa) fica em ~38.

Lista sem `versao: 2` só vale em corrida cuja lista já estava congelada antes de 16/11; em qualquer outra, o gate 3 reprova.

Comandos com `/usr/bin/python3` (tem PyMuPDF e fastembed). **Nunca** abrir a `collection.anki2` viva com `sqlite3` (26/11: quebrou o WAL do Anki aberto); cópia para teste é `cp` ou o backup `.colpkg`. Corrida: `arquivos-trabalho/deck-aula-<uc>-<curto>-<slug>-<data>`.

## 1. Abrir

1. ESTADO-ATUAL: conferir quem está com o quê e reivindicar a aula (“Com Claude: …”).
2. `python3 -m nebli.leitura lista` e **ler inteiros, nesta conversa**: MEMORY, MODELOS-AUTORAL, GUIA-4 e este pipeline; mais as FEEDBACKS novas. Sem atalho: leitura de outra conversa não vale.
3. `python3 -m nebli.corrida molde <corrida>` (spec, build, apply do v20). **Deck da aula** (Davi, 14/11): `DECK = "NEBLI::Primeiro ano::<Primeiro|Segundo> semestre::UCxx::Pn::<Componente>::NN Aula"` — UC01–02 no primeiro semestre; UC03, 07, 08 e 19 no segundo; o mapa é `nebli/rotulos.py` `SEMESTRE` (UC nova: acrescentar lá, senão o build trava). Escrito `NEBLI::UCxx::…`, o build traduz; card que cair em UC solta no topo volta para a árvore no fim de cada `escrita()`. Escrever em `exemplares-lidos.json` › `leitura_aprendizados` ≥ 2 aprendizados próprios por arquivo (≥ 50 caracteres) e rodar `python3 -m nebli.leitura registrar <corrida>`.

## 2. Fontes, amplas, Drive pessoal primeiro

1. `python3 -m nebli.fontes <corrida> --uc UC01 --componente "<matéria no Drive pessoal>" --aula "<NN>" [--turma-componente "<matéria na turma>"] [--turma-aula "Aula NN"] --slug <slug do banco>` — procura a pasta da aula e da UC no Drive pessoal, `Não compartilhar/Provas/<UC>`, a pasta da aula e o material da turma e as questões do banco; copia, extrai texto (OCR quando é imagem) e monta `fontes.json`. Sem lâmina: na UC01 a aula não é feita; nas demais, só com transcrição.
2. `python3 -m nebli.fontes buscar <corrida> "<termo>" "<termo>" "<termo>" …` — procura os termos da aula em todas as provas, compilados e resumos da UC e mostra onde aparecem.
3. Ler cada arquivo da aula e cada trecho achado; marcar no `fontes.json` cada arquivo como `"lido"` ou `"descartado"` (com `motivo`). Declarar `referencia: {livro, secao, arquivo}` (bibliografia indicada pela aula; se não souber, perguntar a Davi), extrair a seção (`--livro "<nome>"` extrai o livro do Drive da turma) e **ler a seção inteira**: `arquivo` é o id do texto do livro no `fontes.json` (v21).

## 3. Lista do que tem que ser sabido (antes de buscar)

1. `python3 -m nebli.lista esqueleto <corrida>` cria `lista.json` (versão 2) com uma linha por lâmina, por questão do banco e **por página de cada arquivo da pasta da aula** (transcrição, segundo bloco de lâminas, roteiro).
2. Preencher, pensando como professor e aluno (GUIA-4): o que a aula ensina, onde se encaixa, o que lembrar; blocos de lâminas com papel (princípio, exemplo — o que o professor chama de exemplo é exemplo); e **uma linha por coisa a saber** de cada fonte lida: lâmina, página da fala, questão de prova com o gabarito, questão de exercício, ponto da apostila/resumo, ponto do livro. `saber` = a relação que Davi tem de reconstruir (não o título); `tipo` = T1–T7 do MODELOS-AUTORAL. Item de prova/exercício/apostila/livro só fica fora se for de outra aula ou trouxer assunto que a aula não deu (F-20261112-CLAUDE-08: no deck só o que faz sentido com a aula, e tudo o que a aula deu). Lâmina sem conteúdo (capa, vídeo) vai em `laminas_sem_conteudo`. **Cobertura página a página (16/11):** página da pasta da aula sem conteúdo novo vai em `paginas_sem_conteudo` com motivo (“repete L7”); arquivo da UC, prova, exercício ou livro lido declara `trechos` (as páginas da aula) e cada página do trecho vira item (“p. N” no ref) ou motivo. **`porque`** em todo item T1–T4/T7: o mecanismo, a condição ou a consequência que a fonte dá, que o card vai ter de fazer entender (≥ 30 caracteres).
   **v21:** `ordem_logica` (a ordem em que o deck ensina e por quê); `trechos[<id do livro>]` com a seção inteira e itens `fonte: livro` página a página; item que enumera leva `elementos: [...]` (≥ 3, na língua em que o card vai ser escrito ajuda) ou `nao_lista`; “sem conteúdo” só com “repete <id>” ou página vazia.
3. `python3 -m nebli.lista congelar <corrida>` — confere, congela e gera **`PLANEJAMENTO.md`** (o planejamento legível que Davi pode abrir). A busca recusa rodar antes disso; item congelado não some depois.

## 4. Montar, AnKing primeiro

**27/11 (F-20261127-CLAUDE-02), busca ampla:** Davi: “não está buscando todos os ankings daquele conteúdo. Quero que busque os ankings, busque dos outros decks o que tiver, deixe o deck completo. Prioridade sempre para os de referência e que essa seja uma busca muito completa.” Depois das buscas por item, rodar `/usr/bin/python3 -m nebli.semantica sugerir <corrida>`, ler com `secoes` toda seção sugerida e declará-la na varredura. Os limiares estão em `nebli/gates_v21.py` (TOP_ANKING, SIM_ANKING, SIM_EXTERNO, SIM_PROPRIO, SECAO_MIN).

0. **v21, busca por item (gate 13):** `python3 -m nebli.semantica buscar <corrida> "<id do item>=<frase em inglês do que o item ensina>" …` para **todo** item que vira card (a chave é o id do item; um item pode ter mais de uma consulta, `L3:2=…`). Cada consulta roda no AnKing e em todos os acervos de referência. Depois, `busca/decisoes.json` = `{"decisoes": {"<nid>": "entra" | "repete:<chave ou nid de card de referência do plano>" | "clinica" | "outra-aula:<nome do deck>" | "only-step2" | "nao-relacionado"}}` para os 3 primeiros AnKing de cada consulta, o 1º de cada acervo externo com similaridade ≥ 0,68 e todo HY das seções da varredura. Entrar é o padrão: a cópia NEBLI viva associada conta como “entra”.
1. Para cada item: cópia NEBLI viva → AnKing → Referências Externas → autoral, pelos três caminhos — `python3 -m nebli.semantica secoes|buscar <corrida> …` e `python3 -m nebli.busca_acervos <corrida>/busca/anking.txt "rótulo=termos"`. **Varredura HY do tema (16/11, “pode puxar mais anking hy tbm”):** em `busca/varredura-anking.json` declarar `secoes` (as tags do recurso que cobrem o tema da aula) e decidir **todo** card HY 1–3 delas: `"entra"` (padrão: mecanismo, definição, número ou comparação do tema, mesmo um pouco além da lâmina, apontando o item mais próximo) ou `"fora: <motivo>"` (clínica/conduta/fármaco fora de aula clínica, outra aula, repete, Only_Step_2). Autoral que diz o que um HY já diz é trocado pelo HY.
2. `spec.py`, na ordem das lâminas: `ak("chave", nid, "A-aula", bloco, alvo, lâmina, motivo, itens=["L3"])`, `sh(nid, cor, bloco, alvo, lâmina, motivo, itens=[…])`, `au("chave", "texto", código, bloco, alvo, lâmina, motivo, extra="…", itens=[…], lacuna="o que foi buscado e por que nada serve")`. Todo card aponta os itens que faz lembrar. Autoral: **explica** (a frente carrega o porquê/como do item, a lacuna o nome que ele produz; MODELOS-AUTORAL A1b), filho de um **Modelo** elogiado do seu tipo; **v21:** todo `au()` de item de mecanismo (T1–T4, T7) leva `porque_no_card="<trecho literal do card com a ligação causal>"`; resposta do cloze em `<b>`, pista/assunto em `<u>`. No `REVISAO-AUTORAIS.md`, uma linha por autoral com `<chave> — par: §T — tipo: Tn — MODELO <nid> — ANTI <nid> — modelo: "trecho" — anti: "trecho" — semelhança: … — adaptação: …`.
3. `python3 build.py` (na corrida) → `plan.json`; antes do revisor, `python3 -m nebli.gates <corrida> --sem-anki` e corrigir o que é mecânico.

## 5. Revisar uma vez, instalar, relatar

**Revisor Mestre F01 (piloto consultivo):** rodar antes da instalação e fechar conforme [config/revisor-mestre.md](../../config/revisor-mestre.md) em toda corrida nova. O preparo de revisor_entrada monta a entrada. Registrar o resultado no relatório e preservar o gate 11 vigente.

1. **Um revisor** (agente Sonnet, `config/revisor-unico.md`), uma passada, com lista + fontes + plano + MODELOS-AUTORAL: **confere** a completude que o planejamento já garantiu (falta achada sai com a página que o planejamento pulou e volta à lista como item), a varredura HY, a **profundidade** de cada autoral (`explica|descreve`) e a qualidade de cada autoral, devolvendo o texto corrigido pronto. O executor corrige e grava em `revisao.json` o parecer, a `resolucao` de cada apontamento e `plan_hash_final` (= `selection_hash` do plano depois das correções).
2. `python3 -m nebli.gates <corrida> --sem-anki`: os 11 gates de antes da instalação verdes → `python3 apply.py` (uma janela de escrita, sem tocar a nota em tela; aula antiga entra suspensa: `python3 -m nebli.artefatos suspender <corrida>`).
3. **Tabs pausados desde 19/11 (F-20261119-CLAUDE-01).** O gate do Tab fica pendente enquanto existir `config/tabs-pausados.json`. Quando Davi liberar, gerar os Tabs da aula com `python3 -m nebli.explicacoes gerar '"tag:NEBLI::<aula>"' --pendentes --backend claude`. **Padrão de 20/11 (F-20261120-CODEX-01):** ler cada par card+Tab e conferir se o primeiro parágrafo abre no cloze específico e se o desenvolvimento explica os elos do mecanismo ou dá o contexto concreto que o alvo pede. Usar tópicos quando ajudarem a acompanhar etapas, percursos e comparações. Conferir se o aprofundamento explica bem um detalhe lateral diretamente ligado ao alvo e se as relações causais são sustentadas. Se estiver genérico ou raso, selecionar o card e usar `--refazer`. Conferir cobertura com `python3 -m nebli.explicacoes resumo '"tag:NEBLI::<aula>"'` e rodar `python3 -m nebli.gates <corrida>` com o Anki.
4. **Conferência final (F-20261112-CLAUDE-12):** ler o deck vivo, notas da aula e associadas (`tag:NEBLI::<aula>`), contra lâminas e lista: cada card ajuda a lembrar a aula e vale guardar por anos; nada da aula sem card. Falha → retirar (suspender com `NEBLI::retirado::<motivo>`) ou corrigir pela `nebli.delta`; falta → card novo. Registrar em `conferencia-final.json`.
5. Conferir `cores-drive.json` no fim da instalação ou revisão (F-20261120-CODEX-13). A rotina reavalia todas as pastas de aula do primeiro ano pelo Anki vivo, fora do lock de escrita. Vermelho para aula sem deck próprio com cards, inclusive se falta slide. Azul para deck com menos de sete dias e branco a partir de sete dias da primeira instalação, mesmo após uma revisão. O branco usa o tom mais próximo na paleta do Drive. Entregar no chat o relatório final completo e sucinto, com métricas, situação das cores e link do registro (MEMORY §8). Atualizar ESTADO-ATUAL, commit do que é seu, sync se Davi estiver ocioso.

### Cores no Drive

O molde de `apply.py`, a delta, a revisão profunda e as rotas de aula da UC07 chamam a rotina automaticamente. Em corrida antiga cujo `apply.py` foi copiado antes dessa integração, rodar `python3 -m nebli.cores_drive --aplicar --relatorio <corrida>/cores-drive.json` depois de conferir a instalação. O comando sem `--aplicar` simula o resultado. O relatório registra cada pasta e o primeiro dia detectado no Anki. `config/cores-drive-aulas.json` resolve os vínculos legados cuja numeração ou nomes diferem entre o Drive e o Anki.

A escrita usa a conta pessoal que contém `A - Primeiro ano (2026)`. A credencial OAuth de usuário com renovação e escopo `https://www.googleapis.com/auth/drive` deve estar no caminho de Application Default Credentials do Google Cloud ou no arquivo local apontado por `GOOGLE_APPLICATION_CREDENTIALS`. A rotina renova o acesso, confere a conta e altera somente as pastas inventariadas. Falhas do Drive entram no relato para retentar a atualização sem reinstalar o deck.

## Os 12 gates (`nebli/gates_v20.py`, com testes)

1. Leitura inteira nesta conversa, com aprendizados próprios.
2. Fontes amplas: Drive pessoal, provas, turma, banco e bibliografia procurados; todo arquivo lido ou descartado; trecho achado na busca da UC lido.
3. Lista completa (lâmina, fala, prova, exercício, apostila, livro), página a página na versão 2, com o porquê de cada item de mecanismo, e congelada antes da busca.
4. Lista cumprida: todo item termina em card; prova/exercício só sai por outra aula.
5. AnKing a serviço da aula: todo card aponta o item que faz lembrar; autoral com lacuna registrada; todo HY 1–3 das seções do tema decidido (versão 2).
6. Autoral filho de Modelo elogiado do seu tipo (trechos literais do MODELOS-AUTORAL).
7. Forma: lacuna curta e única, sem inicial, negrito fora da lacuna, sigla com nome, verso curto, cor pela rubrica.
8. Imagem real, focal, legível a 390 px, sem fonte embaixo; item visual com figura.
9. Sem card repetido.
10. Foco: princípio pesa mais que exemplo; clínica ≤ 5% fora de aula clínica (medida automática na frente).
11. Revisor único, apontamentos resolvidos, ligado ao plano final; todo autoral com `profundidade`, descritivo corrigido (versão 2). Listas criadas desde 17/11 levam `revisao_feedback: 1`: cada ocorrência de lacuna tem pista visível, alternativa plausível e motivo para excluí-la; cada negrito de frente/verso tem função explicada; julgamento da clareza e hash dos campos finais (`nebli.revisao_feedback.conferir`). Não basta declarar “sem ambiguidade” ou contar destaques.
12. Instalado = plano (ordem, texto vivo, árvore); desde 20/11, conferência final registrada sem item sem card.
13. (v21, 26/11) Busca ampla por item em todos os acervos; toda decisão sustentada pelo texto; autoral de mecanismo aponta o porquê; organizador para cada lista.

No v21 o gate 3 cobra também `PLANEJAMENTO.md` em dia, livro página a página e motivos conferidos; o gate 7 cobra o negrito aprovado (`check_v21_destaques`); o gate 11 cobra `evidencia_porque` literal em todo “explica”. Métricas novas no relato: achados da busca, quantos entraram, externos decididos, itens do livro.

Desde 20/11 o gate 7 mede também a média do deck (≤ 45 palavras por autoral) e o gate 8 reprova figura repetida entre autorais (`figura_repetida_ok` só com ganho declarado). Na noite de 20/11 o gate 8 passou a exigir também que **cada figura declare a lâmina de onde saiu** e que ela bata com a evidência do card (`figura_sem_lamina`, F-20261120-CLAUDE-14): na UC03 82 oito de onze cards com figura tinham imagem de outra lâmina, porque as imagens foram renderizadas por número sem ninguém abrir o arquivo, e os gates de pixel não enxergam assunto.

Também valem, em qualquer versão: relatório AnKing (antes/depois/porquê de toda cópia alterada), UC07, UC19, correções vigentes, sem fonte Only_Step_2. Métricas de cada deck no relato: % de lâminas, de páginas da fala e de questões com card, faltas achadas pelo revisor (meta zero), autorais descritivos corrigidos, HY do tema entra/fora, % AnKing/autoral, % clínica, figuras em itens visuais.

## Como mudar o pipeline

Feedback de Davi → literal em FEEDBACKS → regra reescrita no lugar (MEMORY ou MODELOS-AUTORAL) → gate só se for mecanizável e funcional (reprova o caso ruim, tem teste, nunca passa no vazio). Mudança de estrutura → subir `PIPELINE_VERSAO` no molde e arquivar esta versão em `arquivo/` com hash.

## Modo prova e frentes

Deck-prova independente das aulas (UC19): `PLANO-FARMACO-2026-11-12.md`. UC07: `REGRAS-UC07.md` e `./kenhub-deck --painel`. Revisão pós-prova: `REVISAO-POS-PROVA.md`.
