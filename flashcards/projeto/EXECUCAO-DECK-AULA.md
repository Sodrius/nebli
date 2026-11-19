# PIPELINE DE GERAÇÃO DE DECK — v20 (12/11/2026; profundidade e cobertura reforçadas em 16/11, lista versão 2)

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

Lista sem `versao: 2` só vale em corrida cuja lista já estava congelada antes de 16/11; em qualquer outra, o gate 3 reprova.

Comandos com `/usr/bin/python3` (tem PyMuPDF e fastembed). Corrida: `arquivos-trabalho/deck-aula-<uc>-<curto>-<slug>-<data>`.

## 1. Abrir

1. ESTADO-ATUAL: conferir quem está com o quê e reivindicar a aula (“Com Claude: …”).
2. `python3 -m nebli.leitura lista` e **ler inteiros, nesta conversa**: MEMORY, MODELOS-AUTORAL, GUIA-4 e este pipeline; mais as FEEDBACKS novas. Sem atalho: leitura de outra conversa não vale.
3. `python3 -m nebli.corrida molde <corrida>` (spec, build, apply do v20). **Deck da aula** (Davi, 14/11): `DECK = "NEBLI::Primeiro ano::<Primeiro|Segundo> semestre::UCxx::Pn::<Componente>::NN Aula"` — UC01–02 no primeiro semestre; UC03, 07, 08 e 19 no segundo; o mapa é `nebli/rotulos.py` `SEMESTRE` (UC nova: acrescentar lá, senão o build trava). Escrito `NEBLI::UCxx::…`, o build traduz; card que cair em UC solta no topo volta para a árvore no fim de cada `escrita()`. Escrever em `exemplares-lidos.json` › `leitura_aprendizados` ≥ 2 aprendizados próprios por arquivo (≥ 50 caracteres) e rodar `python3 -m nebli.leitura registrar <corrida>`.

## 2. Fontes, amplas, Drive pessoal primeiro

1. `python3 -m nebli.fontes <corrida> --uc UC01 --componente "<matéria no Drive pessoal>" --aula "<NN>" [--turma-componente "<matéria na turma>"] [--turma-aula "Aula NN"] --slug <slug do banco>` — procura a pasta da aula e da UC no Drive pessoal, `Não compartilhar/Provas/<UC>`, a pasta da aula e o material da turma e as questões do banco; copia, extrai texto (OCR quando é imagem) e monta `fontes.json`. Sem lâmina: na UC01 a aula não é feita; nas demais, só com transcrição.
2. `python3 -m nebli.fontes buscar <corrida> "<termo>" "<termo>" "<termo>" …` — procura os termos da aula em todas as provas, compilados e resumos da UC e mostra onde aparecem.
3. Ler cada arquivo da aula e cada trecho achado; marcar no `fontes.json` cada arquivo como `"lido"` ou `"descartado"` (com `motivo`). Declarar `referencia: {livro, secao}` (bibliografia indicada pela aula; se não souber, perguntar a Davi) e ler a seção (`--livro "<nome>"` extrai o livro do Drive da turma).

## 3. Lista do que tem que ser sabido (antes de buscar)

1. `python3 -m nebli.lista esqueleto <corrida>` cria `lista.json` (versão 2) com uma linha por lâmina, por questão do banco e **por página de cada arquivo da pasta da aula** (transcrição, segundo bloco de lâminas, roteiro).
2. Preencher, pensando como professor e aluno (GUIA-4): o que a aula ensina, onde se encaixa, o que lembrar; blocos de lâminas com papel (princípio, exemplo — o que o professor chama de exemplo é exemplo); e **uma linha por coisa a saber** de cada fonte lida: lâmina, página da fala, questão de prova com o gabarito, questão de exercício, ponto da apostila/resumo, ponto do livro. `saber` = a relação que Davi tem de reconstruir (não o título); `tipo` = T1–T7 do MODELOS-AUTORAL. Item de prova/exercício/apostila/livro só fica fora se for de outra aula ou trouxer assunto que a aula não deu (F-20261112-CLAUDE-08: no deck só o que faz sentido com a aula, e tudo o que a aula deu). Lâmina sem conteúdo (capa, vídeo) vai em `laminas_sem_conteudo`. **Cobertura página a página (16/11):** página da pasta da aula sem conteúdo novo vai em `paginas_sem_conteudo` com motivo (“repete L7”); arquivo da UC, prova, exercício ou livro lido declara `trechos` (as páginas da aula) e cada página do trecho vira item (“p. N” no ref) ou motivo. **`porque`** em todo item T1–T4/T7: o mecanismo, a condição ou a consequência que a fonte dá, que o card vai ter de fazer entender (≥ 30 caracteres).
3. `python3 -m nebli.lista congelar <corrida>`. A busca recusa rodar antes disso; item congelado não some depois.

## 4. Montar, AnKing primeiro

1. Para cada item: cópia NEBLI viva → AnKing → Referências Externas → autoral, pelos três caminhos — `python3 -m nebli.semantica secoes|buscar <corrida> …` e `python3 -m nebli.busca_acervos <corrida>/busca/anking.txt "rótulo=termos"`. **Varredura HY do tema (16/11, “pode puxar mais anking hy tbm”):** em `busca/varredura-anking.json` declarar `secoes` (as tags do recurso que cobrem o tema da aula) e decidir **todo** card HY 1–3 delas: `"entra"` (padrão: mecanismo, definição, número ou comparação do tema, mesmo um pouco além da lâmina, apontando o item mais próximo) ou `"fora: <motivo>"` (clínica/conduta/fármaco fora de aula clínica, outra aula, repete, Only_Step_2). Autoral que diz o que um HY já diz é trocado pelo HY.
2. `spec.py`, na ordem das lâminas: `ak("chave", nid, "A-aula", bloco, alvo, lâmina, motivo, itens=["L3"])`, `sh(nid, cor, bloco, alvo, lâmina, motivo, itens=[…])`, `au("chave", "texto", código, bloco, alvo, lâmina, motivo, extra="…", itens=[…], lacuna="o que foi buscado e por que nada serve")`. Todo card aponta os itens que faz lembrar. Autoral: **explica** (a frente carrega o porquê/como do item, a lacuna o nome que ele produz; MODELOS-AUTORAL A1b), filho de um **Modelo** elogiado do seu tipo; no `REVISAO-AUTORAIS.md`, uma linha por autoral com `<chave> — par: §T — tipo: Tn — MODELO <nid> — ANTI <nid> — modelo: "trecho" — anti: "trecho" — semelhança: … — adaptação: …`.
3. `python3 build.py` (na corrida) → `plan.json`; antes do revisor, `python3 -m nebli.gates <corrida> --sem-anki` e corrigir o que é mecânico.

## 5. Revisar uma vez, instalar, relatar

1. **Um revisor** (agente Sonnet, `config/revisor-unico.md`), uma passada, com lista + fontes + plano + MODELOS-AUTORAL: **confere** a completude que o planejamento já garantiu (falta achada sai com a página que o planejamento pulou e volta à lista como item), a varredura HY, a **profundidade** de cada autoral (`explica|descreve`) e a qualidade de cada autoral, devolvendo o texto corrigido pronto. O executor corrige e grava em `revisao.json` o parecer, a `resolucao` de cada apontamento e `plan_hash_final` (= `selection_hash` do plano depois das correções).
2. `python3 -m nebli.gates <corrida> --sem-anki`: os 11 gates de antes da instalação verdes → `python3 apply.py` (uma janela de escrita, sem tocar a nota em tela; aula antiga entra suspensa: `python3 -m nebli.artefatos suspender <corrida>`).
3. **Tabs pausados desde 19/11 (F-20261119-CLAUDE-01): não gerar.** O gate do Tab fica pendente enquanto existir `config/tabs-pausados.json`. Quando Davi liberar (apagar o arquivo), volta o passo: **Tabs da aula, no nível de 15/11 (F-20261113-CLAUDE-02 e F-20261115-CLAUDE-03):** `python3 -m nebli.explicacoes gerar '"tag:NEBLI::<aula>"' --pendentes --backend claude` (Opus, lotes de 10); padrão em `config/explicacao-tab.md` (fundamento dois níveis abaixo, nenhum elo implícito, duas previsões opostas, experimento clássico quando o livro conta, matéria vizinha). Ler a sequência card+Tab da aula; Tab raso ou paráfrase → `--refazer` daquele card. `python3 -m nebli.explicacoes resumo '"tag:NEBLI::<aula>"'` sem falta. Depois `python3 -m nebli.gates <corrida>` (com o Anki: gate 12, instalado = plano, e Tab em 100%).
4. **Conferência final (F-20261112-CLAUDE-12):** ler o deck vivo, notas da aula e associadas (`tag:NEBLI::<aula>`), contra lâminas e lista: cada card ajuda a lembrar a aula e vale guardar por anos; nada da aula sem card. Falha → retirar (suspender com `NEBLI::retirado::<motivo>`) ou corrigir pela `nebli.delta`; falta → card novo. Registrar em `conferencia-final.json`.
5. Relato curto (MEMORY §8), ESTADO-ATUAL, commit do que é seu, sync se Davi estiver ocioso.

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
12. Instalado = plano (ordem, texto vivo, árvore).

Também valem, em qualquer versão: relatório AnKing (antes/depois/porquê de toda cópia alterada), UC07, UC19, correções vigentes, sem fonte Only_Step_2. Métricas de cada deck no relato: % de lâminas, de páginas da fala e de questões com card, faltas achadas pelo revisor (meta zero), autorais descritivos corrigidos, HY do tema entra/fora, % AnKing/autoral, % clínica, figuras em itens visuais.

## Como mudar o pipeline

Feedback de Davi → literal em FEEDBACKS → regra reescrita no lugar (MEMORY ou MODELOS-AUTORAL) → gate só se for mecanizável e funcional (reprova o caso ruim, tem teste, nunca passa no vazio). Mudança de estrutura → subir `PIPELINE_VERSAO` no molde e arquivar esta versão em `arquivo/` com hash.

## Modo prova e frentes

Deck-prova independente das aulas (UC19): `PLANO-FARMACO-2026-11-12.md`. UC07: `REGRAS-UC07.md` e `./kenhub-deck --painel`. Revisão pós-prova: `REVISAO-POS-PROVA.md`.
