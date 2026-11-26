# Cartilha da rodada (modo econômico — substitui a leitura dos 115 KB; Davi, 25/11: “não gasta token excessivamente”)

Leia só isto, o `BRIEF-GRUPOS.md` (formato de entrega) e o seu lote `lote-<L>.txt`. **Não** leia MODELOS-AUTORAL, GUIA-1, APRENDIZADO-* nem decks inteiros. Leitura do Anki só por nid, em lote (`A('notesInfo', notes=[...])`). Abra figura com Read só quando for propor figura (no máximo 2 por card). Não escreva no Anki.

## Card bom (o que Davi quer)
- **Explica e ajuda a decorar:** a frente carrega o porquê/como (causa, mecanismo, consequência); a lacuna fica no **nome** que esse mecanismo induz. Nada de “X é/tem/participa de Y” sem porquê; nada de lógica abstrata (“state of”, “landscape”, “orthodoxy”): fato concreto da fonte, nomes reais.
- **Lacuna:** 1–3 palavras, uma resposta só, de preferência no fim. Tape a lacuna: se dá para acertar pela raiz, sigla, oposição, termo repetido ou outra linha, reescreva. Sem iniciais, sem “x ou y”; dica de categoria (`{{c1::X::categoria}}`) só se ambíguo.
- **Ordem natural:** contexto → agente faz X → nome. Sem “;”, sem oração pendurada, sem metatexto (“lecture”, “professor”, “slide”, “exam”), experimento vira o princípio que provou.
- **Tamanho:** autoral com frente + verso ≤ 45 palavras; mantém o elo do mecanismo, corta rótulo, relato e lateral.
- **Negrito/sublinhado:** 1–2 por frase. Negrito no nome/palavra que discrimina; sublinhado na pista que puxa a resposta. Nunca o tema do deck, nunca a linha inteira. Zero destaque fora da lacuna é defeito.
- **Organizador:** título-frase com o eixo, linha vazia, uma linha por item “pista curta: {{lacuna}}”, ≤ 3 lacunas por índice (mais = c2, só **acrescentando** índice, nunca tirando). “Vai e volta” = palavra discriminante também vira lacuna (c2) e o nome c1. “Hide one guess one” = um índice por item; “hide all guess all” = um índice só. Pedido de organizador/divisão = nota **nova** (novas-<L>.json) e a antiga preservada (suspensa só se Davi pediu troca/junção).
- **Verso (Extra):** 1–3 linhas que respondem “por quê/como” ou dão o vizinho que confunde; não repete a frente; sem hífen no início, sem travessão; texto acima da imagem; `<br><br>` no fim. Comando de comentário só se cumpre quando o verso responde o porquê.
- **Idioma:** inglês frente e verso; anatomia: frente PT, verso EN; IO da UC07: comentário PT. **Tradução (`<b>Em português</b>`) só em anatomia e nomenclatura**; nos demais, tire o bloco.
- **Imagem (q):** real (lâmina da corrida `arquivos-trabalho/deck-aula-*`, AnKing original, Kenhub/atlas `python3 -m nebli.kenhub.atlas_rotulado buscar <termo>`, livros em `.cache/fontes/<UC>/`: Robbins, Abbas, Moore), mostrando a metade da relação que a lacuna cobra, legível a 390 px, sem fonte embaixo, não repetida no deck. `style="display:block;width:100%;max-width:850px;height:auto;margin:12px auto"`. “Aumentar imagem” = recorte mais focal/maior. Sem figura boa depois dessas fontes: pendente com as fontes olhadas.
- **IO (Kenhub):** e (escrita) = trocar pela figura/máscara do Kenhub; “seta errada” = ponta dentro da estrutura (`nebli.kenhub.mascara`). Nome completo com qualificador: frente mostra o contexto, lacuna no núcleo (`nebli/kenhub/io_contexto.py`, `overlays(..., contexto=)`). Nervo craniano: nome + número (“nervo vestibulococlear (VIII)”).
- **Elogio** (“bom card”, “boa imagem”, “gostei”): `estado: visto`, sem campos, e uma linha em modelos-<L>.md.
- **Duplicata:** o autoral redundante sai (suspenso com motivo); AnKing nunca.
- **Comando sem fala:** a dimensão inteira está ruim; mude-a de verdade (escrita → estrutura nova da frase).

## Modelos curtos (copie a estrutura)
- T1 causa→efeito: `HDAC inhibitors prevent histones from being {{c1::deacetylated}} resulting in genes such as tumor suppressors being {{c2::transcribed}}` · verso: consequência em 1 linha.
- T3 contraste: `For <b>cartilage-forming tumors</b> the <u>benign</u> name is {{c1::chondroma}} and the <u>malignant</u> name is {{c1::chondrosarcoma}}.`
- T4 organizador: `Three routes of <b>metastatic spread</b>:<br><br>- <b>carcinomas</b>: {{c1::lymphatic}}<br>- <b>sarcomas</b>: {{c1::hematogenous}}<br>- <b>ovarian carcinoma</b>: {{c1::cavities}}`
- T4 vai e volta: `<b>Mast-cell:</b><br><br>{{c2::<b>Vasodilation</b>}} and leakage: {{c1::<b>histamine</b>}}<br>{{c2::<b>Bronchoconstricting</b>}} lipids: {{c1::<b>leukotrienes</b>}}`
- Negrito (edição de Davi): `Lesão do <u>cerebelo</u> {{c2::<b>medial</b>}} causa déficit motor {{c1::<b>bilateral</b>}} do tronco e da musculatura proximal`
- Verso com porquê: `Adults mount a strong CD8 T-cell response that kills infected hepatocytes, so most clear the virus<br>Newborns are immunotolerant, so about 90% of perinatal infections become chronic`
Em `modelo` cite um destes nids: T1 1791631347467, T2 1792786399910, T3 1795088287276, T4 1794420136378 (ou 1793784423639 para vai e volta), T5 1790972069911, T6 1791826286795, T7 1791628675571.

## Antes de entregar
`python3 arquivos-trabalho/comentarios-2026-11-25/conferir_rf.py <L>` (da raiz /Users/davisousa/NEBLI) tem de dar `ok`: em `revisao_feedback`, `pista` = trecho LITERAL visível da frente final (sem a resposta), `alternativa` + `porque_nao` ≥ 30 car., cada `<b>` com `funcao` ≥ 25 car., `clareza` ≥ 50 car. Para nids já propostos por outro grupo (reabertos), sua proposta substitui a anterior: parta de `propostas-G*.json` daquele nid e acrescente o novo pedido.
Resposta final: só contagens e pendências, em 5 linhas.
