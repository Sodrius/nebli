---
name: complementar-deck
description: Completa decks que já existem com os cards avulsos que Davi pede por escrito (Docs de estudo, lista no chat, recorte de tema), sem refazer o deck. Use quando ele mandar uma lista de "criar deck de / fazer card de / completar o deck de", um link de documento com pedidos, ou um tema solto para cobrir. Não gera deck-aula novo (isso é o /deck-aula) nem corrige comentários do Anki (isso é a correcao-de-comentarios).
---

# Complementar deck — cards avulsos por pedido

Davi escreve pedidos soltos ("fazer card de anaplasia × displasia", "completar o deck de fungos com os exames", "puxar AnKing de CYP450"). Cada pedido vira **cobertura conferida no Anki vivo** e só então card novo. O deck da aula continua sendo o dono do assunto: aqui se **acrescenta**, não se refaz.

Leitura obrigatória, inteira, nesta conversa, antes de escrever qualquer card: [MEMORY](../../../MEMORY.md), [MODELOS-AUTORAL](../../../flashcards/projeto/MODELOS-AUTORAL.md), [GUIA-4-AULA](../../../flashcards/projeto/GUIA-4-AULA.md) e as FEEDBACKS novas. Vale o mesmo que no pipeline: leitura de outra conversa não conta.

## Os sete passos

### 1. Abrir e reivindicar
Pasta `arquivos-trabalho/avulsos-<origem>-<data>`. Conferir o ESTADO-ATUAL: **aula reivindicada por outro executor para deck novo não recebe escrita**; em deck com rodada de comentários aberta, só as notas daquela rodada ficam intocadas (nota nova entra; passo 4). O bloqueio vai no relatório, com o motivo.

### 2. Ler o pedido inteiro, com as imagens, e separar o novo do já feito
Documento do Drive: baixar com `curl -sL ".../export?format=zip"` (HTML + `images/`) e `?format=txt`. **Comparar com a rodada anterior** (`docs/doc.txt` e o md5 de cada imagem da última pasta `avulsos-doc-estudo-*`): o que é novo vem do `diff`, não da memória. Davi organiza o fim do Docs em duas seções: **“montar card de:”** (pedidos a gerar) e **“Já criamos card faltando disso”** (já gerados: auditar a qualidade, não refazer). Pedido acima da linha `____` é comentário geral do deck, fora deste lote salvo pedido.
**Cada imagem recebe um destino no ESCOPO** (gate: imagem sem destino ou sem motivo reprova o escopo). Três casos:
- **figura visual** (atlas, lâmina, livro, esquema real): entra no verso de um card — novo ou vivo — onde ela mostra o alvo; nunca repetida no mesmo deck;
- **print de IA com texto ou tabela** (ideia de card que Davi pegou): o **conteúdo** vira card ou linha de verso; o print não entra (Anti 1793472242503, imagem de texto). Tabela pode virar `<table>` no verso do organizador que já cobra aquilo;
- **organizativa** (lista, anotação): sem card; motivo no ESCOPO.
Vídeo do YouTube: `youtube_transcript_api` e **ler a transcrição inteira**.

### 3. Congelar o escopo antes de buscar (gate)
`ESCOPO.md` com uma linha por pedido: o que Davi quer que fique recuperável, e em que aula isso mora. Item que não tem aula viva dona espera e aparece no relatório. Congelado isso, não se acrescenta assunto no meio da busca.

### 4. Cobertura no vivo, pedido a pedido, e destino certo
Ler a coleção direto do `collection.anki2` em modo somente leitura (`arquivos-trabalho/avulsos-doc-estudo-2026-11-25/lib.py`). Para cada pedido:
- o que as frentes vivas **da aula e das associadas** já fazem recuperar, tabela por tabela, etapa por etapa;
- o que o AnKing tem e ainda não foi copiado (`secao.py` marca com ★ o que já está no NEBLI);
- o que mora em **outra aula** e deve entrar **associado**, nunca copiado de novo.
**Destino:** a aula dona é achada por uma **nota-âncora** viva do assunto; o deck e a tag da aula (`NEBLI::2026-ucNN-...`) saem dela, nunca digitados. Deck inteiro suspenso → card novo entra suspenso.
**Rodada de outro executor aberta** (RODADA.json de `comentarios-*` em andamento): as notas listadas nela não recebem edição; **nota nova** no mesmo deck pode entrar (não toca o que ele corrige). Conferir com o script antes de gravar.
**Auditoria da leva anterior** (seção “Já criamos”): reler cada autoral instalado contra o MODELOS vigente — lint v21 (`lint_cards.check_v21_destaques`: resposta em negrito dentro do cloze, pista sublinhada), conceito visual sem figura, pista que entrega a resposta, abstração “inventada por IA” — e corrigir no lugar.

### 5. Montar: AnKing primeiro, autoral só para lacuna provada
Ordem fixa: cópia NEBLI viva (associação) → AnKing → Referências Externas (Kenhub e cia.) → autoral. Cada autoral é filho de um Modelo elogiado do seu tipo e **explica** (porquê/como na frente): `REVISAO-AUTORAIS.md` com uma linha por autoral (tipo, MODELO, ANTI, semelhança, adaptação, resultado de tapar a lacuna), escrita card a card. Antes de instalar, rodar o lint do lote (`verificar.py`): ≤ 45 palavras por autoral, lacuna de 1 a 3 palavras, ≤ 3 lacunas por índice, negrito/sublinhado que dirigem o olhar, verso sem hífen, inglês (anatomia com frente em português).
Depois, **duas conferências de repetição**: contra o deck vivo (nenhum card novo pode ter a mesma resposta de um vivo da mesma aula) e dentro do próprio lote. Quando a resposta bate, ou se troca a lacuna, ou o card vira associação.
Figura pedida por Davi entra recortada no alvo, legível a 390 px, acima de nada e sem fonte embaixo; em card que já existe, acrescenta-se ao verso sem apagar o que estava lá.

### 6. Revisor, depois instalar
Um revisor (`revisor-autorais`, Sonnet) lê todos os autorais do lote com a rubrica calibrada e devolve o texto corrigido; aplicar e só então escrever. A escrita é uma janela curta por `nebli.decks.escrita()`, com `em_tela()` protegendo a nota que Davi estiver revisando, cor por alvo (verde 3 / azul 4 / rosa 5), suspensão herdada do deck de destino (deck todo suspenso → o card novo entra suspenso) e diário em `instalacao.jsonl` com readback de cada nota. Molde pronto: `arquivos-trabalho/avulsos-doc-estudo-2026-11-26/aplicar.py` (simula + lint sem `--aplicar`; edições comparadas com o vivo; notas de rodada alheia bloqueadas).

### 7. Relatar e aprender
`RESULTADO.md` com uma linha por pedido: **entrou / já estava coberto (com o nid) / ficou pendente (com o motivo)**. O relatório no chat segue o MEMORY §8. Padrão novo que Davi elogiar ou criticar depois volta para o MODELOS-AUTORAL; mudança no jeito de fazer este lote volta para cá.

## Limites

- Não refazer o deck inteiro por causa de um pedido: o que o pedido não tocou fica como está.
- Não apagar nem suspender card de Davi para dar lugar ao novo. Organizador novo **convive** com os avulsos que ele resume (precedente: lábil/quiescente/permanente).
- Nota em rodada de comentários de outro executor: não editar (inclusive acrescentar figura); declarar pendência. Deck reivindicado para deck novo: não escrever.
- Tabs seguem pausados (`config/tabs-pausados.json`).
