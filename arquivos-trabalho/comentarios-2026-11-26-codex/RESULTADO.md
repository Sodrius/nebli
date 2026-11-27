# Rodada de comentários 26/11 — aberta pelo Codex, fechada pelo Claude

155 pedidos. **117 fechados no Anki e sincronizados; 38 pendentes com motivo.** Detalhe em `claude/` (planos, diários, propostas dos agentes de imagem).

## O que foi feito
- **Lote do Codex** (147 propostas): 111 notas gravadas + 2 organizadores (assoalho do hipotálamo; corte horizontal com as 7 camadas em c1). Antes de gravar, 5 reescritas voltaram a ter o porquê (Ras, NF-κB, Ras+Myc, PD-1, seleção clonal) — `propostas-aprovadas.antes-claude.json` guarda a versão do Codex.
- **Fecho do Claude** (`claude/aplicar_claude.py`): 279 notas editadas, 7 novas.
  - 187 autorais de 13 decks com a resposta em negrito dentro do cloze (padrão v21); 6 ganharam pista sublinhada.
  - 13 cards de escrita/comentário reescritos a partir do Modelo da família (polígono de Willis, simpático × parassimpático, trigêmeo, núcleo lentiforme e subtalâmico, CAR-T, alça do putâmen, plexos dos membros, BRAF com siglas, língua, basilar).
  - Deck de inervação do digestório todo em inglês: 14 caixas azuis do Kenhub refeitas com o nome em inglês, 6 comentários traduzidos; seta errada do plexo hipogástrico superior trocada pela figura sem seta.
  - ~50 figuras novas, todas abertas antes (dois agentes Sonnet + conferência em prancha): Robbins, Abbas, Alberts, Moore, Kenhub, AnKing; as 3 figuras do fígado do Docs (zonas do ácino, lóbulo/porta/ácino em 3D, lóbulo clássico).
  - Novas: 2 organizadores de origem aparente dos nervos cranianos (bulbo; fora do tronco) e 5 IOs dos recessos peritoneais (pedido “um IO para cada estrutura”).
- Aprendizado: MODELOS-AUTORAL Parte I (famílias, Anti/Modelo novos); APRENDIZADO-REVISOR com 4 lições; diagnóstico por família em `familias.json`.

## Pendentes (38)
- **Imagem sem figura que mostre o alvo** (~28): os agentes procuraram em Robbins, Abbas, Alberts, Moore, Kenhub e AnKing e não acharam (ex.: Ras-transformação, PARP, fases do choque, carcinógenos 77, MSI/Lynch, LTD, urease, poliênicos, poxvírus).
- **Base de IO** (2: sulco pré-central 1794421451974, a. cólica esquerda 1790981523773): trocar/ampliar a base exige refazer as máscaras.
- **Caixa do IO do Kenhub** (1792697132305 “a caixa muda quando respondo”; 1794688545113 “CLOZE”): é do modelo do card, frente Kenhub (F-20261126-CLAUDE-01).
- 1794688539811 (escrita no IO do gastroesplênico): máscaras conferidas e corretas; o defeito que Davi viu não foi identificado.
- Tab dos reescritos: pendente (Tabs pausados).

## Gate (`nebli.rodada_comentarios verificar`): 11 de 14
Falham: parecer de escrita card a card (`revisao_feedback`), revisão de destaques do deck inteiro com exemplar X por deck (13 decks, ~1.800 cards; feito só o lint v21 nos 331 autorais) e varredura lateral (300 notas vizinhas). Não foram simulados.
