# Rodada de comentários 25/11 — resultado (F-20261125-CLAUDE-01)

| Item | Número |
|---|---|
| Pendências | 366 (298 na abertura + 68 marcadas durante a rodada; 12 reabertas com fala nova) |
| Fechadas no Anki (CORRIGIDO/VISTO, tag de comando retirada) | 299: 275 corrigidas e conferidas, 13 elogios vistos, 2 já atendidas |
| Pendentes com motivo | 67 (≈55 de imagem sem figura adequada achada; a tag q continua no card) |
| Notas novas | 11 (organizadores pedidos: choque diferencial, XLA × CVID, vigilância × edição × eliminação, assoalho do hipotálamo, corte horizontal, intraperitoneais hide all guess all, VII/VIII divididos, antagonismo alvo/fora, recesso subfrênico) |
| Suspensas (não apagadas) | 2 notas que Davi pediu para dividir/trocar, mais o autoral duplicado do two-hit |
| Cards vizinhos corrigidos | 683: 378 sem a tradução fora de anatomia/nomenclatura; autorais dos decks 77 e 78 reduzidos a ≤ 45 palavras (47 + 52); 73 IO do Kenhub com nome completo; nervos cranianos com número; 44 da varredura |
| Varredura lateral | 300 notas: 206 bom, 80 defeito, 14 incerto; fila guardada de 13.684 (`python3 -m nebli.varredura_lateral fila --continuar --pasta <nova>`) |
| Revisor Mestre F01 | 19 graves (16 aceitos, 2 adiados, 1 rejeitado) e 15 leves adiados; seção 25/11 no APRENDIZADO-REVISOR |
| Bandeiras vermelhas | gastrulação → azul, septo pelúcido → verde (cor anterior pelo `flag-history.jsonl` do complemento) |
| Sync | feito |

**Mudanças gerais:** tradução só em anatomia e nomenclatura; metatexto (“lecture”, experimento relatado) proibido; autoral ≤ 45 palavras; IO do Kenhub com qualificador visível na frente (`nebli/kenhub/io_contexto.py`, `overlays(..., contexto=)`); figura dos nervos cranianos com os números I–XII e tabelas de nervos; Shift do complemento corrigido (marcava nada por entrega dupla do evento) e com aviso; Tab mostra as siglas no fim em letra pequena para todos os Tabs, novos e antigos (`config/siglas-tab.json`, 1.404 siglas); prompt do Tab: primeiro parágrafo com informação nova.

**Regras e travas:** MODELOS-AUTORAL Parte H (+ F5 reescrita), GUIA-1/2/3 por família, MEMORY §5, FEEDBACKS F-20261125-CLAUDE-01, skill `correcao-de-comentarios` com modo econômico (cópia Codex igual). Testes novos: `test_shift_destaques` (entrega dupla), `test_tab_interaction` (siglas), `test_kenhub_io_contexto`.

**Pendências reais:**
- Gate `rodada_comentarios verificar`: passos 1, 2, 4 e 6 (v19) não fecham. Os lotes econômicos não registraram, item a item, a busca de similares, o exemplo da prevenção e o Modelo de cada reescrita; preencher em lote seria fabricar, então ficou declarado. Há também 3 comentários novos marcados depois da aplicação (1795655492262, 1795655492562, 1795655512361) para a próxima rodada.
- ≈55 comandos de imagem sem figura adequada (motivo e fontes olhadas em `aplicacao.json › pendentes`).
- Figura repetida: `fi12-bile` em três cards de conjugação e `fi12-duodeno` em dois; 14 cards da UC07 com Kenhub repetido (vermis, hipotálamo, círculo arterial).
- 42 notas com “lecture/professor” fora do deck 77 (`metatexto-G3a.json`) e 14 incertas da varredura.
- UC21 (191 notas com tradução) reservada ao Codex: não mexida.
- Reiniciar o Anki para carregar o Shift novo e as siglas no Tab.

Aprendizado: [APRENDIZADO-COMENTARIOS](../../flashcards/projeto/APRENDIZADO-COMENTARIOS.md) · [APRENDIZADO-REVISOR](../../flashcards/projeto/APRENDIZADO-REVISOR.md).
