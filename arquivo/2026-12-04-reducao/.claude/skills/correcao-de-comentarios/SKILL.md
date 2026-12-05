---
name: correcao-de-comentarios
description: Corrigir comentários, comandos, bandeiras vermelhas e Tabs ruins de Davi no Anki NEBLI, aprender com gosteis/melhorei e atualizar MODELOS-AUTORAL e regras para os próximos decks. Use quando Davi pedir a rodada de comentários, "corrige os comentários", analisar os cards de hoje ou aprender com suas marcações; não aciona revisão pós-prova nem gera a próxima aula por conta própria.
---

# Correção de comentários NEBLI — exemplar primeiro, por família

Mesma versão em `.claude/skills/`, `skills/` e `~/.codex/skills/correcao-de-comentarios/SKILL.md`.

**O que Davi quer** (26/11): “a correção dos comentários da última vez foi mal feita, gastou mt token atoa, sem realmente compreender o problema e melhorar os cards. tem que ter uma skill que prioriza deixar como os bons exemplares e realmente ajustar os cards, além de colocar os erros como novos exemplares conforme a família de problema”; “exemplares indicam bem o que gosto e o que não”.

Então a rodada tem um só critério de sucesso: **cada card corrigido fica parecido com o Modelo elogiado da sua família**, e cada erro vira Anti dessa família no MODELOS-AUTORAL. Gate, registro e varredura servem a isso; texto que não muda card é cortado.

Projeto `/Users/davisousa/NEBLI`. Ler CLAUDE.md, ESTADO-ATUAL (não regravar nid de rodada de outro executor) e as FEEDBACKS novas. Davi está no Anki: nunca a nota em tela nem irmãos; escrita só por `nebli.decks.escrita()`. O pedido autoriza a rodada; não apagar nota nem mexer em FSRS/agenda.

## Orçamento de token (regra, não sugestão)

- **O principal lê o MODELOS-AUTORAL inteiro uma vez** (gate de leitura: `python3 -m nebli.leitura registrar <pasta>` + 2 aprendizados próprios em `exemplares-lidos.json`). Ninguém relê depois; agente nunca recebe o arquivo inteiro.
- **Até ~60 itens o principal faz sozinho.** Acima disso, no máximo 3 agentes Sonnet, cada um com **uma família** e só o pacote dela (abaixo). Nada de agente por item, por aula ou por dimensão.
- **Texto antes de figura.** Abrir imagem só quando o item é de imagem ou a correção propõe figura (≤ 2 por card).
- **Script para o que é mecânico:** pedido de deck inteiro (tradução, metatexto, número do nervo, negrito da resposta), varredura lateral (filtro por regex/lint primeiro; só o que o filtro marca é lido), lint v21 (`lint_cards.check_v21_destaques`) em toda frente reescrita.
- **Diagnóstico escrito uma vez por família**, não por item (`familias.json` + `nebli.rodada_comentarios familias`).
- Sem dump de deck, sem polling, sem relatório intermediário. Comentário novo que chega no meio entra na mesma rodada.

## Os passos

1. **Abrir.** Pasta `arquivos-trabalho/comentarios-AAAA-MM-DD[letra]`; `python3 -m nebli.rodada_comentarios abrir <pasta>` (comentário depois do último CORRIGIDO/VISTO, tag `NEBLI::comando::*`, bandeira vermelha, Tab ruim). `abrir` já marca `reincidencia` no item remarcado e grava `reincidencias.json` com o antes/depois de cada tentativa; `python3 -m nebli.historico_comentarios <nid|termo>` para o resto. Rodada vazia: registrar e fechar.
   - **Remarcação = reincidência** (Davi, 03/12): reabrir o antes e o depois da tentativa anterior e escrever `reincidencia.o_que_passou` (o que ela deixou passar) e `diferenca_agora` (a troca útil desta vez). Ex.: vertebral — a troca útil foi mostrar o vaso entrando no forame transversário, que era a relação cobrada; outra figura "mais bonita" da mesma artéria repetiria o erro.

2. **Agrupar em famílias pelo defeito, não pela aula.** Ler a fala literal, o card inteiro (frente com a lacuna tapada, irmãos, verso) e classificar: indução (lugar/tamanho/unicidade/resposta visível), descritivo sem porquê, verso, negrito/sublinhado, organizador, imagem, contexto/sigla, conteúdo faltando, aula errada/clínica, IO do Kenhub, Tab. X/gostei/“melhorei” é **elogio**: vai para Modelo, não para correção.

3. **Para cada família, o pacote do exemplar** (o coração da rodada). No MODELOS-AUTORAL, escolher **um Modelo elogiado** da seção do tipo (§T1–§T7 ou o exemplar da regra, ex.: C1 para negrito, C4/F1 para organizador, C5/G6 para imagem) cuja **relação** é a mesma do card, e **um Anti** do mesmo defeito. Escrever em `familias.json`:
   ```json
   {"negrito-no-tema": {"nids": [...], "modelo": {"tipo": "T4", "nid": "1793784423639"}, "anti": "1794491889492",
     "diferenca": "o Modelo destaca a palavra que discrimina e a resposta; o card destaca o tema igual em todo o deck",
     "causa": "≥ 40 caracteres: por que o executor errou (regra lida errado, lint antigo, pressa)",
     "prevencao": {"gate": "<função existente em nebli/>" , "indicacao": "≥ 30 car.", "exemplo": "antes → depois"},
     "criterio_lateral": {"texto": "defeito reconhecível em outro card (≥ 30 car.)", "dimensao": "negrito"}}}
   ```
   `diferenca` é a frase que importa: o que o Modelo faz que o card não faz. Sem gate possível, `prevencao.nao_mecanizavel` com o motivo. Depois `python3 -m nebli.rodada_comentarios familias <pasta>` copia isso para cada item (caso particular escrito no item não é sobrescrito).

4. **Corrigir copiando a estrutura do Modelo.** Para cada card: onde o Modelo põe o contexto, a pista, a lacuna, o que o verso acrescenta, onde vai o negrito — o card passa a fazer igual, com o conteúdo dele. Depois, lado a lado com o Modelo: tapar a lacuna e responder sem saber; contar palavras (≤ 45 frente + verso); só a resposta em negrito dentro do cloze, pista sublinhada (regra v21). Se o card ainda não se parece com o Modelo, não está corrigido.
   - **Evidência junto da proposta** (Davi, 03/12): frente reescrita leva `evidencia_proposta` = `campos` propostos (Text/Extra), `lacunas` (por ocorrência: `resposta`, `pista` que sobra com a lacuna tapada, `alternativa` plausível que ela exclui, `porque_nao`), `destaques` (`trecho`, `funcao`) e `clareza`. O revisor independente julga esse registro, não um texto à parte. Imagem leva, em `comandos_evidencias.imagem`, `alvo_visivel` (o que se vê e onde) e `melhora` (o que ganhou sobre a anterior). Em RODADA.json: `"corrigido": true`, `"reescrito": true|false`, `"modelo"` (vem da família), `"tab": "pendente: geração pausada"` enquanto os Tabs estiverem pausados.
   - **Conteúdo faltando:** recorte inteiro no vivo (inclusive associadas) → AnKing primeiro → autoral filho de Modelo; organizador só se a sequência/comparação também precisa ser lembrada. Organizador pedido em comentário é nota nova; a antiga fica.
   - **Imagem** (`comando::imagem` = ausente, poderia ter duas, inadequada, ruim): seguir a busca ampliada abaixo; escolher figura real pela relação cobrada, inspecioná-la no tamanho de estudo e conferir variedade no deck antes de aplicar.
   - **IO** com `comando::escrita` = cloze pegou o pedaço errado do nome → cloze parcial com o qualificador visível (REGRAS-UC07).
   - **r / formatação ruim** (antes Shift; grava `NEBLI::comando::destaques::<cid>::<did>`): corrigir o card e revisar o deck de origem inteiro pelo teste dos destaques, com exemplares X/gostei reais em `decks_destaques[did].exemplares` e `avaliados[cid]` = bom|corrigido + evidência.
   - Nota AnKing com conteúdo mudado: `RELATORIO-ANKING-CORRECOES.md`.

5. **Erro vira Anti da família, elogio vira Modelo.** No MODELOS-AUTORAL, na seção da família: **um** par ✗/✓ por família com a fala literal de Davi e o nid do caso mais claro, mais a linha `Mesma família (rodada <pasta>): <nids>` com os demais nids; a `indicacao` da família literal na mesma seção. Elogio novo: `Modelo <nid>` na §Tn certa. Substituir o que ficou superado (o arquivo tem de continuar legível inteiro). É isso que o gate confere no passo 5.

6. **Varredura lateral, barata.** `python3 -m nebli.varredura_lateral fila <pasta>` (300 notas mais próximas obrigatórias, resto fica na fila). Rodar primeiro um filtro por script com os `criterio_lateral` das famílias; ler só as marcadas; `varredura-decisoes.json` com bom/defeito/incerto; `varredura_lateral registrar <pasta>`. Defeito confirmado segue o passo 4 com o mesmo Modelo; o que não der agora vai em `varredura_pendentes`.

7. **Aplicar e fechar.** Backup, comparar com o vivo, **irmãos antes da escrita** (`fechamento_comentarios.conferir_irmaos(A, {nid: Text novo})`: índice de cloze sem card na coleção faria o Anki criar/recriar um irmão — a nota não é escrita sem `irmao_novo` declarado no item; o gate confere no vivo contra `cards_antes`), uma janela de `escrita()`, readback de cada nota e dos irmãos.
   - **Parecer a partir da evidência:** `python3 -m nebli.fechamento_comentarios parecer <pasta>` depois do readback amarra cada `evidencia_proposta` ao sha256 do texto vivo (só se o vivo = proposto; mudou depois → parecer de novo).
   - **Relatório de fechamento:** `python3 -m nebli.fechamento_comentarios relatorio <pasta>` → `FECHAMENTO.md`: por nota, o que mudou, se o vivo bate com o registrado, se a marcação fechou, parecer, reincidência; por deck, cards inspecionados / total e de onde (nota comentada, revisão de destaques, varredura lateral). **Tag removida não prova deck inspecionado:** relatar "deck revisado" só com alcance = deck inteiro; o resto é "parcial X/Y" no relato.
   - **Varredura lateral registrada, não só triada:** a triagem vira `varredura-decisoes.json` e `varredura_lateral registrar <pasta>` antes do `verificar` (03/12b triou 300 notas e o gate ficou vermelho por falta do registro). `CORRIGIDO, DD, MM, YY.` só após correção real; `VISTO, DD, MM, YY.` no elogio aprendido; tag de comando retirada depois de cumprida; bandeira devolvida só com histórico confiável. Sync com Davi ocioso (`"sync": true`). `python3 -m nebli.rodada_comentarios verificar <pasta>` 100%; gate vermelho no fim = pendência escrita no relato com o motivo, nunca "rodada fechada".
   - `itens[].memoria`: estado, `como_melhorou` (o que mudou e o efeito na recuperação), evidência, `validacao_davi`; `depois_campos` relido do vivo.
   - APRENDIZADO-REVISOR: o principal escreve a seção `## <data> — <pasta>` com ≥ 3 lições `(dimensão; chave)`, uma por família, priorizando escapes (defeito em card que o revisor tinha aprovado). APRENDIZADO-COMENTARIOS: seção datada curta.
   - `RESULTADO.md` e relatório no chat (MEMORY §8): por família, quantos cards, o Modelo usado, um antes → depois exemplar; a tabela de alcance por deck do FECHAMENTO; varredura (verificadas, defeitos, fila); reincidências com o que passou; pendências reais. ESTADO-ATUAL e commit do que é seu.

## Padrões fixos desde 27–29/11 (erros que não podem voltar)

- **Zoom do Anki de Davi = 60%.** Figura com altura explícita em vh, igual na frente e no verso, nunca no tamanho do arquivo (`width:auto` faz figura recortada parecer menor: “tamanho em desacordo”). CSS vigente em `nebli/kenhub/css/`; trava `nebli/kenhub/tamanho.py` (também no `verificar`, no vivo). Ferramenta que reescreve CSS lê desses arquivos.
- **Só anatomia em português** (“deixa só anato em português, o que não for não deixa. se for, deixa”): anatomia = frente PT, verso EN; todo o resto em inglês. Trava `lint_cards.idioma_problemas` (deck `::Anatomia::` é PT mesmo sem `idioma_frente`). Cópia AnKing de anatomia continua em inglês.
- **Pedido de imagem sem figura real** depois da busca (AnKing da coleção primeiro, depois livro e Kenhub): retirar a tag, marcar `CORRIGIDO` e registrar `retirado_por_davi` com onde procurou (Davi, 29/11: “tira os pedidos desses que vc nn achou imagem, deixa como que corrigido”). Nunca deixar pendurado.
- **Nunca perder figura ao reescrever verso.** Reescrita de Extra começa do Extra vivo e mantém os `<img>`; correção de revisor que traz só texto é mesclada, não colada. Trava `revisao_feedback.imagens_perdidas` (figura que some sem `troca` reprova).
- **Prova que pede “descreva a inervação/irrigação de X”** vira um organizador por órgão com os dois lados (simpático × parassimpático); pedido de visão geral vira organizador do caminho inteiro.
- **Uma informação por card, mais lacunas no mesmo fato, o eixo também como lacuna** (edições de Davi 1795688945810, 1795688943633, 1795688938258; Parte J do MODELOS).
- **Escrita no Anki em lote** quando passa de ~100 notas: `multi` de `updateNoteFields` + um `notesInfo` antes e depois, 100 por vez; mídia nova copiada para `collection.media` com nome novo. Nota a nota levou 70 min para ~900 notas. O plano é recalculado contra o vivo, então retomar é seguro.
- **Revisor independente** (agente `revisor-autorais`) em toda frente reescrita ou nova, antes de gravar; a versão que for para o Anki é a que tem parecer (corrigiu depois do parecer = parecer de novo).
- **Comentário que chega durante a rodada** entra nela até a hora de fechar; depois disso fica para a próxima (dizer no relato).
- **Agentes de figura e de Kenhub** recebem os brief desta rodada como molde (`arquivos-trabalho/comentarios-2026-11-27/BRIEF-*.md`); a prancha é conferida pelo principal antes de aplicar (figura repetida no deck ou ilegível a 390 px é recusada).

## Busca ampliada de imagens (Davi, 01/12)

Pedido: “amplia para a busca de imagem dela melhorar e já sair bom dessa vez / variedade e qualidade conforme o que já indiquei”.

- Antes de buscar, explicitar o que a figura precisa mostrar: estrutura isolada, percurso completo, relação entre estruturas, mecanismo ou comparação. Procurar pelo significado e por sinônimos em português e inglês; uma figura do mesmo tema que não mostra a relação não atende.
- Começar pela mídia do AnKing da coleção e seus recursos; ampliar para livros da UC, Kenhub/atlas rotulado, lâminas e atlas do Drive e acervos de cadáver (BlueLink, AnatoKing e outros disponíveis). Na vascularização, o pedido 1794790688963 inclui internet e YouTube: consultar atlas institucionais, publicações e vídeos de anatomia identificáveis quando trouxerem uma vista melhor. Guardar origem e página/figura ou instante do vídeo no registro, sem fonte embaixo da imagem do card.
- Comparar candidatas de origens/vistas diferentes quando a atual for genérica, repetida ou remarcada. Abrir só as melhores candidatas, até duas por card; se ambas falharem, refinar a busca antes de abrir outras. Não encerrar no primeiro resultado apenas por conter o nome.
- Variedade é do deck: alternar esquema focal, atlas rotulado, cadáver/peça, corte ou exame conforme o objetivo e a disponibilidade. Uma figura por card em regra; múltiplas apenas quando a comparação precisar delas. Recorte diferente só conta como variedade se mostrar outra relação útil. Não criar quota nem trocar uma figura ótima por uma pior para variar.
- Conferir visualmente alvo, vista, lado, rótulos/setas e coerência com frente/verso. Inspecionar a 390 px e, para Kenhub/IO, no zoom de 60%; recortar margens inúteis, manter contexto espacial e preservar a marca Kenhub. Ampliar arquivo pequeno não recupera detalhe.
- Antes de aplicar, montar prancha por deck com os painéis finais e seus alvos, recusar duplicações sem ganho, imagem que exige ler texto minúsculo, alvo fora do recorte e figura de tema vizinho. Registrar candidatas rejeitadas com motivo e a inspeção efetivamente feita; não declarar tela conferida a partir de dimensões de arquivo.
- Pedido sem figura adequada só pode ser retirado pela autorização vigente de 29/11 depois da busca ampliada registrada. Retirado não significa figura melhorada; separar as contagens no relato. Preservar imagens existentes até haver troca explicitamente conferida.

## O que não fazer (foi onde a rodada de 25/11 gastou)

- Reescrever causa/prevenção/indicação item a item quando 40 itens têm o mesmo defeito.
- Mandar agente reler os 115 KB do MODELOS ou varrer deck inteiro com figura aberta.
- “Corrigir” trocando palavras sem mudar a estrutura (Davi repete o comando: G1). Comando repetido sem fala = a dimensão continua errada.
- Fechar item corrigindo outra dimensão (só a imagem quando a fala era escrita).
- Aprovar a própria correção como se fosse elogio de Davi.
