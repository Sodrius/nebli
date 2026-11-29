# Onde parei — UC03 P3 Imunologia 63 (29/11, limite de uso atingido)

**Nada foi escrito no Anki.** O deck ainda não foi instalado; a coleção de Davi está intacta.

## Feito
1. Etapas 1–3 verdes (leitura registrada, 71 fontes decididas, lista de 115 itens congelada).
2. Montagem fechada e **revisada pelo revisor único** (`revisao.json`: 8 faltas, 92 `corrigir`, 26 riscos de leech).
3. Correções aplicadas: 42 autorais reescritos pelo texto que o revisor entregou (`plan/aplicar_revisao.py`),
   20 cópias de acervo corrigidas na forma (`plan/forma_copias.py` + `REESCREVER`), 2 organizadores descritivos
   suspensos com o conteúdo movido para versos, 7 cards novos para as faltas (2 autorais + 4 organizadores de rota
   e latência + 1 do interferon atacado), 5 figuras re-recortadas da lâmina a 3x (curva temporal sem o rodapé de
   crédito, PRR pela faixa da lâmina 60, subtipos da 75, circuito da 64 e rota da 65), 13 cópias e 15 associadas
   retiradas por foco/repetição com motivo válido em `busca/decisoes.json`.
4. `p1_porque_no_card` verde: os 62 autorais de mecanismo apontam um trecho literal do próprio card com elo causal.

## Falta (nesta ordem)
1. **Gate 9**: `au-latente-citolitico` repete a resposta de `au-balanca-desfecho` (as duas caem em "latent") e
   `ak-cmv-latente-mononuclear` repete `ak-cmv-classe1` — mudar a lacuna de um de cada par ou retirar com motivo.
2. **Gate 7**: `osler-lepra-granuloma` (puxado em 29/11) tem itálico dentro da lacuna — rodar `plan/forma_copias.py`
   e colar a troca em `REESCREVER`.
3. **Gate 8**: medir de novo (`python3 -m nebli.layout_imagens <corrida>`) depois da última reconstrução.
4. **Gate 11**: `revisao.json` ainda está sem `resolucao` nos 100 apontamentos e sem `plan_hash_final`; preencher
   com o que foi feito (o motivo de cada retirada está em `plan/s0_header.py`, `RETIRADOS_MOTIVO`), recalcular
   `evidencia_porque` e os hashes de `revisao_feedback` dos 44 autorais alterados, e pôr o `selection_hash` final.
   **14 retiradas que o revisor pediu ficaram no deck**: o gate b2 só aceita motivo da lista fechada e o texto delas
   não é clínico nem repete card do plano (bactéria de outra aula, convertases, trivia de Step). Isso precisa de
   decisão de Davi: ou a lista fechada ganha um motivo ("outro agente"), ou elas ficam e ele comenta no Anki.
5. Instalar (`apply.py`, deck entra suspenso), conferência final, cores do Drive, relato, ESTADO-ATUAL, commit.
6. **Tabs**: liberados em 29/11 (F-20261129-CLAUDE-02) — gerar os Tabs deste deck no padrão novo depois de instalar.
