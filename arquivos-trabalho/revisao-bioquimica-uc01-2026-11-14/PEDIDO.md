# Revisão da Bioquímica UC01 (F-20261114-CLAUDE-01) — instruções para cada analista

Somente análise: NÃO escreva no Anki (nada de apply, rpe_instalar, escrita, updateNoteFields) e NÃO edite spec.py/plan.json. Ler o AnkiConnect é permitido (findNotes/notesInfo para buscar AnKing; deck "AnKing" e notas com tags `#AK_Step1_v12::...`).

Leia antes, inteiros: /Users/davisousa/NEBLI/MEMORY.md, flashcards/projeto/MODELOS-AUTORAL.md, flashcards/projeto/GUIA-4-AULA.md e a FEEDBACK F-20261114-CLAUDE-01 (fim de flashcards/projeto/FEEDBACKS.md) e F-20261113-CLAUDE-09.

Meta de Davi: "bioquímica da uc01 tem que ter altíssima qualidade; quem fizer todos os decks consiga se dar muito bem tanto nas provas quanto para compreender".

Para cada deck (corrida `arquivos-trabalho/deck-aula-uc01-<deck>`): leia plan.json (o que está instalado), lista.json, fontes/ (slides.txt e demais), e as fontes da UC01 em `.cache/fontes/UC01` (provas antigas, resumos/material de veterano, apostila, listas de exercício: use grep pelo tema). Prioridade de fonte: material de veterano, prova antiga, material não autoral (apostila, listas), depois lâmina e livro.

Entregue `<deck>.json` nesta pasta com cinco listas, cada item com chave/nid, texto proposto completo (frente e Extra, em inglês no estilo AnKing, pronto para colar), fonte literal e motivo curto:
1. `substituir_por_anking`: autoral cujo conteúdo um card AnKing (nid AnKing real, conferido no Anki) cobre igual ou melhor → trocar.
2. `organizadores`: onde várias ideias soltas pedem um card quadro (comparação, sequência de uma via, regulação, "três desvios", "onde cada coenzima entra"); frente que pede o quadro e verso com a tabela curta.
3. `faltam`: o que deve ter card e não tem — cobrança de prova antiga ou ponto de veterano/apostila sem card; AnKing high-yield que vale a pena mesmo um pouco além da lâmina (prefira AnKing a autoral). Sem clínica (doença, deficiência, fármaco, tratamento: fora).
4. `retirar`: card fraco, repetido (dentro do deck ou com outro deck de Bioquímica UC01), errado, clínico, ou fora do que se cobra.
5. `extra_abrangencia`: complemento curto (1–2 linhas) para o Extra de um card existente, com informação que amplia a compreensão sem merecer card próprio.
Inclua também `erros` (fato errado em card instalado, com a correção) e um `parecer` de 3–5 linhas: o deck prepara para a prova e para entender? o que mais pesa?

Seja criterioso: proponha o que muda de fato a qualidade; não encha lista. Confira cada nid AnKing no Anki antes de citar. Responda ao fim em poucas linhas: totais por lista em cada deck e os 3 achados mais importantes.
