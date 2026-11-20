# Varredura lateral da rodada 20/11b — instrução comum (verificadores V1–V3)

Pedido de Davi (20/11): “sempre verifique cards próximos que podem ter o mesmo erro”. Você confere um lote de notas NEBLI vizinhas dos cards comentados contra **todos** os critérios de defeito da rodada, decide cada nota e prepara a correção do que estiver errado. **Nada é escrito no Anki** (sem `escrita()`, `updateNoteFields`, tags, sync). Leitura: AnkiConnect em lotes (`from nebli.decks import Anki; A=Anki(); A('notesInfo', notes=[...])`; se responder "Collection lifecycle operation is active", espere 20 s) — ou cópia de leitura da coleção via sqlite `mode=ro`.

Leia antes, inteiros nesta execução: `flashcards/projeto/MODELOS-AUTORAL.md` (pelo menos Partes 0, B, C e F inteiras; consulte A, D e E para os pares) e a seção **Padrões consolidados** do `flashcards/projeto/APRENDIZADO-REVISOR.md`. Limites do projeto em `CLAUDE.md`.

Entrada: `varredura-lote-V<k>.json` (critérios com id e as notas por deck). Para cada nota, leia frente, todos os irmãos (cada índice com só ele oculto), Extra e figura quando o critério for de imagem (abra com Read: `~/Library/Application Support/Anki2/User 1/collection.media/<arquivo>`).

## Entregas (nesta pasta)

1. `varredura-decisoes-V<k>.json` — **toda** nota do lote: `{"<nid>": {"decisao": "bom|defeito|incerto", "evidencia": "o que viu (≥ 20 car. em defeito/incerto)", "criterios": ["<id do critério ferido>"]}}`. `bom` = nenhum critério ferido; não precisa de evidência longa. Não decida por amostra: cada nota lida.
2. `similares-V<k>.json` — correção de cada `defeito` corrigível: lista `{"nid", "campos": {"Text"/"Extra"/...: valor inteiro novo}, "motivo", "criterio": "<id>"}`. Mude só o que o critério pede; **nunca** remova índice de cloze existente (esvazia card com histórico), nunca toque `NEBLI_Comentario`, tags, bandeira. Teste cada campo novo com `from nebli.qualidade_comentarios import excesso_negrito, verso_com_hifen` (se existirem; senão conferir à mão) e tape cada lacuna. Cópia AnKing (tag `NEBLI::source::*`): só a linha NEBLI acrescentada e destaque/forma; conteúdo do AnKing só com fonte, e registre em `relatorio-anking-V<k>.json` (antes/depois/motivo).
3. `pendentes-V<k>.json` — `{"<nid>": "motivo concreto"}` para defeito que não dá para corrigir agora (ex.: precisa de figura nova que você não achou). Figura nova só se aberta e conferida a 390 px, em `img/` com nome `coment2011b-v<k>-<slug>.png`.

Barra de qualidade: a das propostas (BRIEF-GRUPOS.md, “Barra de qualidade”). Na dúvida entre ‘defeito’ e preferência, prefira `bom` e preserve: alarme falso custa tanto quanto escape. Edições do próprio Davi e Modelos elogiados não se “corrigem”.

Resposta final curta: contagens bom/defeito/incerto, quantas correções, pendências.
