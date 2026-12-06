# PIPELINE DE DECK — v22 (04/12/2026)

F-20261204-CLAUDE-01/02: reduzir sem perder qualidade; sem busca sem fim; sem limite de deck; AnKing como é; comparar com exemplares. Versão anterior em `arquivo/2026-12-04-reducao/` (com hash). Corridas v20/v21 abertas seguem os gates delas.

Onde a corrida está: `python3 -m nebli.gates_v20 <corrida>` (reconhece v22). Comandos com `/usr/bin/python3`.

## Antes: entender a aula (é aqui que se ganha ou perde o deck)

1. Qual é o assunto? É o título da aula, não o do maior bloco.
2. O que é princípio e o que é exemplo? O que o professor chama de exemplo é exemplo; dele sai o princípio geral. O começo da aula pesa mais.
3. O que tem de ser lembrado daqui a anos, e o que a prova pede para reconstruir (rota, etapas, comparação)?
4. As frentes lidas em ordem contam a aula como processo. Cada bloco tem ao menos um card que diz por quê.

Exemplares e anti-exemplares de **deck** inteiro: [GUIA-4-AULA](GUIA-4-AULA.md) §2–3 (abrir na dúvida).

## 1. Fontes (gate 1)

- ESTADO-ATUAL: reivindicar a aula. Ler MEMORY, [CARTILHA](../exemplares/CARTILHA.md) e este arquivo; `python3 -m nebli.leitura registrar <corrida>`.
- `python3 -m nebli.corrida molde <corrida>` (`arquivos-trabalho/deck-aula-<uc>-<curto>-<slug>-<data>`).
- `python3 -m nebli.fontes <corrida> --uc UCxx --componente "…" --aula "NN" --slug …`; `python3 -m nebli.fontes buscar <corrida> "termo" "termo" "termo"`. Ler tudo da aula; marcar cada arquivo `lido` ou `descartado` + motivo; declarar `referencia` (livro, seção, arquivo) e ler a seção.

## 2. Lista (gate 2)

- `python3 -m nebli.lista esqueleto <corrida>`: uma linha por coisa a saber, página a página; `saber` = a relação; `porque` em item de mecanismo; lista dentro do item leva `elementos`.
- **Cards de ligação, antes de congelar** (o que Davi mais marca como “falta”, família `cobrir-o-que-a-prova-pede`): visão geral ou organizador de todo conjunto que o deck cobre em três ou mais cards parecidos; contraste de cada par que se confunde (H1 × H2, simpático × parassimpático); o básico que a aula pressupõe e a prova cobra (o que inerva cada órgão); IO das estruturas que o material de veterano e a prova trazem. Cada um vira item da lista.
- `python3 -m nebli.lista congelar <corrida>` antes da busca (gera `PLANEJAMENTO.md`).
- Errou ou faltou item depois: corrigir e `python3 -m nebli.lista emendar <corrida> "motivo"`; só o item mudado é rebuscado (chave `<id>:e<n>`). Item não some; vira `fora` com motivo.

## 3. Montar (gates 3 e 4)

- **Uma passada de busca:** `python3 -m nebli.semantica buscar <corrida> "<id do item>=<frase em inglês>" …` para cada item (roda em AnKing e todos os acervos). `nebli.semantica sugerir` aponta seções; declarar em `busca/varredura-anking.json` (`secoes`) as do tema e listá-las com `nebli.semantica secoes`.
- **Escolher:** só se escreve no `spec.py` o que entra. Sem decisão para o que não entra; nenhum card entra por pontuação de semelhança. HY das seções entra por padrão (o aviso lista os que ficaram em `busca/hy-fora.txt`).
- `spec.py`, na ordem das lâminas: `ak(...)` cópia **como é** (o build recusa texto, verso ou reescrita em cópia), `sh(...)` associada, `au(...)` autoral para o que sobrou ou para o fio da aula. Todo card aponta `itens=[…]`.
- **Autoral:** abrir a CARTILHA no tipo dele, puxar o exemplar (`python3 -m nebli.banco_exemplares ver <nid>` ou `buscar <assunto>`) e fazer filho dele. Explica o porquê; lacuna de 1 a 3 palavras com uma resposta; resposta em `<b>` no cloze, pista curta em `<u>` (o nome ou atributo que, lido sozinho, puxa a resposta; nunca oração), em organizador uma pista por linha (teste do olhar, família `negrito-resposta-e-pista`); verso curto que acrescenta; figura real quando o conceito é visual, com a lâmina de origem em `imagens-vistas.json`.
- `python3 build.py` → `plan.json`. Script novo na corrida só para o que é daquela aula; o que se repete vai para `nebli/`.

## 4. Revisar uma vez (gate 5)

- `python3 -m nebli.revisor_entrada <corrida>`: autorais com os exemplares mais parecidos, cópias em uma linha, itens, avisos.
- **Um revisor** (agente Sonnet, [config/revisor-v22.md](../../config/revisor-v22.md)): compara com os exemplares, aponta cópia fora do tema e o que falta da aula. Executor aplica, escreve `resolucao`, põe `plan_hash_final`. Sem parecer do revisor não se instala, e o executor não escreve o parecer no lugar dele.

## 5. Instalar e entregar

- `python3 -m nebli.gates <corrida> --sem-anki` verde → `python3 apply.py` (uma janela; aula antiga entra suspensa: `nebli.artefatos suspender`).
- Conferência final no deck vivo com associadas contra lâminas e lista → `conferencia-final.json` (`veredito`, `itens_sem_card`). `python3 -m nebli.gates <corrida>` com o Anki.
- Cores do Drive (`nebli.cores_drive`; falha vira pendência). ESTADO-ATUAL, commit do que é seu, sync se Davi ocioso, relatório no chat com **tempo gasto**, contagens e avisos.

## As cinco travas (`nebli/gates_v22.py`, com testes)

1. Leitura curta registrada; todo arquivo da aula lido ou descartado.
2. Tudo da aula, página a página, listado antes da busca.
3. Todo item com card e com busca; seções HY do tema listadas.
4. Autoral: tem lacuna e negrito, resposta não aparece, idioma, cor, figura certa, legível e não repetida.
5. Um revisor comparou cada autoral com um exemplar e conferiu a completude; instalado = plano.

**Avisos** (aparecem, não travam): média de palavras, proporção de autoral, clínica, resposta repetida, peso do exemplo, organizador de lista, HY fora, pontos de forma, lugar do destaque (`lint_cards.avisos_destaque`). Também valem as travas de frente: relatório AnKing, estruturas de anatomia, UC07, UC19, correções vigentes, sem Only_Step_2.

Passou de **uma sessão** (4–8 h) num deck: parar, dizer onde travou e propor o corte.

## Como mudar

Feedback → literal em FEEDBACKS → reescrever a linha no MEMORY ou aqui, ou a família no banco. Gate novo só se reprova um erro real, tem teste e não pede registro paralelo.

UC19 e deck-prova: [PLANO-FARMACO](PLANO-FARMACO-2026-11-12.md). UC07: [REGRAS-UC07](REGRAS-UC07.md). Pós-prova: [REVISAO-POS-PROVA](REVISAO-POS-PROVA.md).
