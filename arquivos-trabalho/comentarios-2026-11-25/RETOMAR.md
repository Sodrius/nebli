# Retomar a rodada 25/11 (parada por limite de uso)

**Nada foi escrito no Anki.** Leitura registrada (exemplares-lidos.json). RODADA.json aberto: 298 pendências.

Feito:
- 13 executores lançados (BRIEF-GRUPOS.md; lotes itens-G*.txt; grupos.json): G1 76, G2 75/Hi05 (+ nomenclatura-G2.json), G3a 77 (deck inteiro ≤ 45 palavras), G3b 78 (idem), G4 81 (deck mais direto), G5 70/69 (organizador de choque), G6 Fisio 12, G7 GI/embrio, G8 peritônio, G9 UC07 An03, G10 variados, G11 UC07 An04/06, G12 arquitetura do IO do Kenhub (contexto visível na máscara + inventário), G13 glossário `config/siglas-tab.json`. Conferir quais entregaram `propostas-G*.json` (faltando = relançar só aquele grupo com o mesmo prompt do BRIEF).
- Complemento `nebli_atalhos`: Shift desarmava por entrega dupla do KeyPress (0 tags de destaques desde 20/11); corrigido, aviso igual aos comandos, teste novo; copiado para addons21 (Anki precisa reiniciar).
- Complemento `nebli_explicacoes`: `_render_siglas` mostra o glossário em letras pequenas no fim de todo Tab (novo e antigo); teste novo; `nebli.explicacoes install` copia `config/siglas-tab.json`. Falta: glossário pronto (G13) → `python3 -m nebli.explicacoes instalar` → reiniciar Anki.
- Regras escritas: FEEDBACKS F-20261125-CLAUDE-01; MEMORY §5 (tradução só anatomia/nomenclatura, metatexto proibido, Tab); MODELOS-AUTORAL F5; config/explicacao-tab.md; GUIA-EXPLICACOES-TAB.
- `traducao_fora.py` → similares-TR.json (427 notas; rodar de novo depois do nomenclatura-G2.json; UC21 fica fora, reservada ao Codex).
- `aplicar.py` adaptado (nome de deck canônico, suspensão em similar, TR cede a grupo).

Falta, nesta ordem: (1) juntar entregas dos grupos, rodar `traducao_fora.py`; (2) copiar `criterio_lateral` para RODADA.json, `python3 -m nebli.varredura_lateral fila <pasta>`, verificar as 300 → `varredura-decisoes.json`, `registrar`; (3) Revisor Mestre F01 (montar lista como `../comentarios-2026-11-20b/montar_revisor.py`, `nebli.revisor_mestre preparar`); (4) `python3 aplicar.py --seco` e depois `python3 aplicar.py` com Davi ocioso; bandeiras; (5) fundir modelos-G*.md/licoes-G*.md no MODELOS-AUTORAL (Parte H), GUIA-1/2/3, APRENDIZADO-COMENTARIOS e APRENDIZADO-REVISOR (SendMessage ao revisor-mestre), `revisor_mestre fechar`; (6) sync, `rodada_comentarios verificar`, RESULTADO.md, ESTADO-ATUAL, commit.
