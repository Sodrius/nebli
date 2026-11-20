# Rodada 20/11 — instrução comum dos grupos (executor = fork desta conversa)

Davi está usando o Anki e pediu: **aplicar só no fim**. Nenhum grupo escreve no Anki (nada de `escrita()`, `updateNoteFields`, `addNote`, `storeMediaFile`, tags, sync, `explicacoes gerar`). Leitura pelo AnkiConnect só em lotes (`notesInfo`/`findNotes`/`cardsInfo`), nunca em laço, e nunca abrir janela/Browser na tela dele.

Fonte de cada item: `RODADA.json` (antes_campos, feedback_original, tipos). Regras: MEMORY, MODELOS-AUTORAL (Partes A–E, §T1–§T7), GUIA-1, GUIA-4, já lidos nesta conversa. Histórico de um nid: `python3 -m nebli.historico_comentarios <nid ou termo>`; a rodada do Codex de 19/11 (`../comentarios-2026-11-19/RODADA.json`, `propostas-comentarios.json`, `RESULTADO.md`) diz o que já foi tentado e por que ficou pendente — 63 destes nids vêm de lá.

## O que cada grupo entrega

1. `propostas-<G>.json` nesta pasta: lista de objetos, um por nid do grupo:

```json
{"nid": 0, "grupo": "G1",
 "campos": {"Text": "...", "Extra": "..."},
 "estado": "corrigido | visto | ja_atendido_conferido | pendente",
 "pendente_motivo": "",
 "comandos": ["imagem","comentario","escrita","multiplos"],
 "comandos_evidencias": {"imagem": {"motivo": ">=30 car.", "inspecao": "o que vi na figura aberta: alvo, rótulos, legível a 390 px", "layout_alterado": false}},
 "reescrito": true, "modelo": {"tipo": "T4", "nid": "<Modelo da §T4>"},
 "revisao_feedback": {"lacunas": [{"resposta": "", "pista": "trecho literal visível da frente", "alternativa": "", "porque_nao": ">=30 car."}],
                      "destaques": {"Text": [{"trecho": "texto do <b>", "funcao": ">=25 car."}], "Extra": []},
                      "clareza": ">=50 car."},
 "familia": "", "similares": {"busca": "como procurou (>=15 car.)", "nids": [], "corrigidos": []},
 "causa": ">=40 car.", "prevencao": {"gate": "nome de gate existente em nebli/ ou vazio", "nao_mecanizavel": ">=40 car. se sem gate", "indicacao": ">=30 car.", "exemplo": "antes → depois"},
 "memoria": {"como_melhorou": "", "evidencia": {"<marcação>": ""}, "validacao_davi": "aprovado|reprovado|sem_validacao: fala"},
 "midia": ["arquivos novos em img/"]}
```

- `campos`: valor **inteiro** novo só dos campos que mudam (Text, Extra; IO: Imagem, MascaraP, MascaraR, Extra…). **Nunca** NEBLI_Comentario, tags ou bandeira (o aplicador põe CORRIGIDO/VISTO e tira a tag no fim).
- `revisao_feedback`: obrigatório quando `reescrito: true` — uma entrada por ocorrência de `{{cN::…}}` da frente final, na ordem; um item por `<b>`/`<strong>` de Text e de Extra finais, na ordem (o `trecho` é o texto puro do negrito). O hash é calculado pelo aplicador.
- Comando cumprido exige mudança na dimensão (escrita → Text muda; comentario → Extra muda; imagem → figura nova ou layout alterado + inspeção) ou `ja_atendido_conferido: true` com motivo.
- Cards com o mesmo defeito fora da rodada (varredura do deck, até 3 passadas por card): `similares-<G>.json`, lista `{nid, campos, motivo, criterio}`; e `varredura-<G>.json` `{cid_ou_nid: {"avaliacoes": n, "decisao": "bom|corrigido|pendente: motivo"}}`.
- Notas novas (organizador pedido, AnKing puxado): `novas-<G>.json`, lista `{key, parent, deck, modelName, fields, tags, suspender, motivo, origem_anking}`. Pedido de organizador cria nota nova e preserva a antiga. AnKing puxado = cópia com os campos do original preservados (consultar como a corrida da aula fez `ak()` e o modelo/tags usados no deck).
- Elogio (“melhorei, aprende”, “bom card”): `estado: "visto"`, `reescrito: false`, sem campos; registrar em `modelos-<G>.md` o Modelo novo (tipo §Tn, trecho literal, o que ele ensina) e o Anti com par ✗/✓ para cada erro novo — **não editar MODELOS-AUTORAL/GUIA diretamente** (o principal funde tudo).
- Pendência real (sem figura boa achada, bandeira sem histórico): `estado: "pendente"` + motivo concreto. Nunca fabricar inspeção, leitura ou busca.

## Barra de qualidade

- Reescrita = filha de um Modelo elogiado do mesmo tipo (Parte D). Tapar a lacuna: sem raiz, oposição, parênteses, sigla ou irmão que entregue. Lacuna 1–3 palavras, uma resposta. Organizador ≤ 3 lacunas, título com o eixo, linha vazia, critério visível. Negrito/sublinhado: 1–2 por frase, no que discrimina ("ao bater o olho"); nunca critério inteiro.
- Verso 1–3 linhas, ≤ 51 palavras em autoral, com o porquê, sem hífen no início, sem travessão, texto acima da imagem, `<br><br>` no fim. AnKing traduzido mantém o bloco “Em português” e o destaque da fonte; mudança de conteúdo em AnKing vai também para `relatorio-anking-<G>.json` (antes/depois/fonte/motivo).
- Imagem: real (lâmina da aula no Drive/corrida, AnKing, livro, Kenhub, atlas rotulado `python3 -m nebli.kenhub.atlas_rotulado buscar <termo>`), focal, sem legenda/fonte embaixo, sem repetir figura de outro card do deck, `style="display:block;width:100%;max-width:850px;height:auto;margin:12px auto"`. **Abrir cada figura com Read antes de propor**; recortes vão para `img/` com nome `coment2011-<slug>.png|jpg`. Mídia da coleção: `~/Library/Application Support/Anki2/User 1/collection.media`. Kenhub privado: `~/NEBLI-privado/kenhub/`. Lâminas das aulas: corridas `arquivos-trabalho/deck-aula-*` e Drive pessoal (MEMORY §3).
- IO “não aparece”: conferir nome exato das máscaras na mídia (caixa), carregamento dos dois lados e ponta na estrutura (`nebli.kenhub.mascara`, ver `../comentarios-2026-11-19/preparar_figuras.py` e `restaurar_io.py`). IO com comando de escrita = trocar pela figura/máscara do Kenhub.
- Fala de deck inteiro (“negrito no deck inteiro”, “puxa do anking se faltou”): inventariar o deck vivo por nid, corrigir os similares e registrar a varredura.

Ao terminar, responder com: contagens (corrigido/visto/pendente), notas novas, similares, figuras novas, e o que ficou pendente com motivo. Curto.
