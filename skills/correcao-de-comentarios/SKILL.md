---
name: correcao-de-comentarios
description: Corrigir comentários, comandos, bandeiras vermelhas e Tabs ruins de Davi no Anki NEBLI, aprender com gosteis/melhorei e atualizar MODELOS-AUTORAL e regras para os próximos decks. Use quando Davi pedir a rodada de comentários, "corrige os comentários", analisar os cards de hoje ou aprender com suas marcações; não aciona revisão pós-prova nem gera a próxima aula por conta própria.
---

# Correção de comentários NEBLI (pipeline v19)

Cópia idêntica em `/Users/davisousa/NEBLI/.claude/skills/correcao-de-comentarios/SKILL.md` (Claude) e `~/.codex/skills/correcao-de-comentarios/SKILL.md` (Codex); mudar as duas juntas.

Entregar os pedidos corrigidos e conferidos no Anki e o aprendizado persistido, com evidência do que mudou e por quê. O pedido de Davi autoriza a rodada: não pedir nova aprovação para correções abrangidas; não excluir notas nem alterar FSRS/agenda.

Projeto: `/Users/davisousa/NEBLI`. Ler CLAUDE.md (ou AGENTS.md), ESTADO-ATUAL (Retomar aqui / Quem está com o quê: não regravar nids de outra rodada ativa) e as FEEDBACKS novas. Davi está no Anki: nunca tocar a nota em tela nem irmãos; escrita só por `nebli.decks.escrita()`.

## Passos (gate: `python3 -m nebli.rodada_comentarios abrir|verificar <pasta>`)

0. **Ler antes de corrigir, nesta conversa, sem atalho** (F-20261112-CLAUDE-03, F-20261112-CODEX-01 "nos comentários, se atém bem aos exemplares"). `python3 -m nebli.leitura lista`; ler **inteiro** o `flashcards/projeto/MODELOS-AUTORAL.md` (Partes 0, A conteúdo, B indução, C formatação e D com os Modelos/Anti por tipo §T1–§T7) e o GUIA-1. Depois `python3 -m nebli.leitura registrar <pasta>` e escrever em `<pasta>/exemplares-lidos.json › leitura_aprendizados` ≥ 2 aprendizados próprios por arquivo (copiado de outra conversa reprova). Leitura de outra conversa não vale.
1. **Ver os novos.** Pasta nova `arquivos-trabalho/comentarios-AAAA-MM-DD[letra]`; `nebli.rodada_comentarios abrir <pasta>` (comentário com fala depois do último CORRIGIDO/VISTO, tag `NEBLI::comando::*`, bandeira vermelha, Tab marcado como ruim de card existente) e `python3 -m nebli.comentarios` (novos desde a versão anterior, X/gostei, notas movidas para a reserva). Rodada vazia: registrar e fechar, sem escrita.
2. **Reavaliar similares.** Ler frente, todos os irmãos, Extra, figura e contexto. Classificar crítica, elogio, comando e edição de Davi sem supor autoria; preservar fala literal e o antes integral. Por família, buscar similares no NEBLI inteiro e registrar `similares.busca/nids/corrigidos`.
3. **Causa** concreta: alvo que deve durar, contexto, indução, mecanismo, carga, posição na aula, imagem. X/elogio é aprovação; correção do executor não é. Suspensão isolada não prova card ruim.
4. **Prevenção definitiva**: gate testado em `nebli/` quando mecanizável, senão `nao_mecanizavel` com motivo; indicação precisa e exemplo antes → depois.
5. **Anotar.** Padrão novo (elogio ou erro) entra **no MODELOS-AUTORAL.md, na seção certa** (Modelo novo em §Tn para elogio de card que ensina um tipo; Anti com par ✗/✓ para erro), substituindo o que ficou superado; o nid e a análise também vão para GUIA-2 (elogio) / GUIA-3 (erro) e a indicação para o GUIA-1, que continuam como histórico. Atualizar as fontes geradoras (`comentarios-cards.jsonl`, `exemplares_analise.py`), não só o Markdown. Respeitar reforma em andamento descrita no ESTADO-ATUAL (se outra sessão reservou esses arquivos, deixar o texto pronto no RESULTADO e avisar).
6. **Corrigir tudo** fora do Anki. Cada card reescrito é **filho de um Modelo elogiado do seu tipo**: no RODADA.json `"reescrito": true` + `"modelo": {"tipo": "Tn", "nid": "<Modelo da §Tn>"}`; com a estrutura herdada (onde fica o contexto, a lacuna, o que o verso acrescenta, onde vai o negrito) e tapando a lacuna para conferir que não se acerta pelo contexto, oposição, sigla ou irmão. Edição só de imagem/tag: `"reescrito": false`. Mudança de conteúdo em nota AnKing vai para `RELATORIO-ANKING-CORRECOES.md/.json` (fonte, antes/depois, motivo; v18). Organizador pedido em comentário cria nota adicional (`qualidade_comentarios.organizador_adicional`) e preserva o anterior e os avulsos pedidos. Figura: conferir alvo e tamanho no CSS real a 390 px. Sem iniciais automáticas; preferir AnKing/Kenhub achados.
7. **Aplicar de volta**: backup, conteúdo vivo comparado antes da escrita, uma escrita curta por `escrita()`; preservar IDs, revisões, comentários, marcas e suspensões. Readback e render. `CORRIGIDO, DD, MM, YY.` só após correção real; `VISTO, DD, MM, YY.` no elogio aprendido; tag de comando retirada só depois de cumprida; bandeira devolvida só com histórico confiável. **Tab** dos cards reescritos: `python3 -m nebli.explicacoes gerar 'nid:…' --pendentes` e `"tab": "atual"` (o gate confere no vivo) ou `"tab": "pendente: motivo"`. Sincronizar com Davi ocioso, `"sync": true`, e `verificar <pasta>` 100%.

## Varredura de erros similares no deck

No passo 2, derive do comentário um critério concreto para reconhecer o mesmo defeito em outros cards. Para cada avaliação, inventarie por ID os cards já existentes no deck em avaliação, incluindo suspensos e irmãos que pertençam ao deck. Quando vários comentários do mesmo deck puderem ser avaliados juntos, reúna seus critérios para aproveitar a mesma leitura. Mantenha a busca NEBLI por similares em outros decks conforme o passo 2.

- **Primeira passada.** Confira cada card do inventário contra os critérios e registre se está bom, tem defeito confirmado ou precisa de nova avaliação. Card bom sai da fila. Erro confirmado vai diretamente para a correção em lote, mesmo sem comentário individual.
- **Segunda e terceira passadas, se necessárias.** Volte apenas aos cards com dúvida concreta. Use na nova passada a evidência que faltou, como fonte, renderização ou comparação com um irmão. Encerre a avaliação de cada card assim que houver decisão. O limite é de três avaliações por card para a mesma varredura. Se ainda houver dúvida após a terceira, registre a pendência e o motivo. A conferência da correção aplicada no passo 7 continua valendo.
- Registre por CID o número de avaliações e a decisão. Em retomadas, use esse registro para continuar na fila de pendências. Consolide erros confirmados por nota em `similares` no RODADA.json e aplique as correções em lote pelos passos 6 e 7, preservando os originais AnKing conforme AGENTS.md. No RESULTADO.md, informe quantos cards foram conferidos, quantos precisaram de nova passada e quais erros similares foram corrigidos.

## Fechar

`<pasta>/RESULTADO.md`: corrigidos, positivos/negativos, similares, Modelos/Anti e gates alterados, pendências reais. Atualizar ESTADO-ATUAL e commit do que é seu. No chat: contagens e principais aprendizados, separando observação de hipótese. Rodada só fecha com todos os pedidos cumpridos ou pendência concreta registrada; nunca fabricar leitura, estatística, aprovação ou teste para passar o gate.
