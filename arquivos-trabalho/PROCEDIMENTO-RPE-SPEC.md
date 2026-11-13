# Procedimento: aplicar a auditoria de completude no spec de uma corrida já instalada (revisão pós-entrega)

Regras: F-20261113-CLAUDE-01/03/04/05/07 (FEEDBACKS) e MEMORY §2, §4, §8. **Não escrever no Anki** (nada de apply.py, nebli.delta, rpe_instalar, escrita): o executor principal instala depois. Trabalhe só dentro da corrida indicada.

1. Leia inteiros: `auditoria-completude.json`, `spec.py`, `lista.json` (ids dos itens), `REVISAO-AUTORAIS.md`, e a Parte B, a Parte C e o checklist final de `flashcards/projeto/MODELOS-AUTORAL.md`.
2. Para cada falta ou raso da auditoria, decida e escreva o card. Siga a ordem de busca:
   - **AnKing primeiro.** Rode `cd /Users/davisousa/NEBLI && PYTHONPATH=. /usr/bin/python3 -m nebli.semantica buscar <corrida> "chave=frase em inglês" … --k 8` e/ou `PYTHONPATH=. /usr/bin/python3 -m nebli.semantica secoes <corrida> "<termo da tag>"`, e leia os candidatos. Se um card AnKing ensina o ponto, use `ak('rpe-<chave>', <nid>, '<cod>', A_, '<alvo>', <lâmina>, "<motivo>", itens=[...])`. Para MCAT, acrescente `origin='AnKing-MCAT'`. Recuse lacuna com mais de 3 palavras, card clínico (doença, tratamento, fármaco, sinal) e card de outra aula. Antes de usar um nid, confira se já existe cópia viva (`plan.json` ou a tag `NEBLI::source::nid-<nid>`); se existir, use `sh(<nid NEBLI vivo>, 'azul', A_, alvo, lâmina, motivo, itens=[...])`.
   - **Autoral só sem AnKing.** Use `au('rpe-<chave>', '<frente>', '<cod>', A_, '<alvo>', <lâmina>, "<motivo>", extra='<verso>', itens=[...], lacuna=RPE_)`. Frente em inglês, com 1–2 `<b>` no contexto fora da lacuna. Lacuna de 1–3 palavras, com resposta única, que NÃO apareça nem se deduza da frente (por oposição, pelo nome, por sigla ou por palavra repetida). Sem "x ou y" e sem inicial. Sigla escrita por extenso. Nenhuma letra solta como símbolo: escreva "reduction potential (E0')", não "E". Organizador: `ORGD('<b>Título</b>:<br><br>- critério: {{c1::nome}}<br>…')`, com `organizador=True` e um só índice c1. Verso de 1–2 frases curtas com o porquê, sem ";" e sem travessão; figura com `IMG(n)`, se a corrida tiver. Questão de conta: a conta entra como raciocínio na frente, e o resultado vai na lacuna.
   - **Raso:** não edite o card antigo. Crie um card novo que traga a relação para a FRENTE.
   - **Códigos:** 'A-aula' (azul) por padrão; 'R-detalhe' (rosa) para detalhe; 'V-prova' ou 'V-pilar' (verde) só para núcleo da aula, e então acrescente a chave em `ESCOPO["centrais"]`, num grupo `["revisão pós-entrega", "rpe-…"]`.
   - **itens:** ids da `lista.json` que o card faz lembrar. Se a fonte da auditoria não tiver item próprio, aponte o item mais próximo da mesma lâmina ou questão.
3. Insira tudo num bloco ANTES da linha `finalizar(CARDS, HERE, BUSCA)`:
   ```
   # Revisão pós-entrega (F-20261113-CLAUDE-01/03/04/05): auditoria de completude independente
   RPE_ = "revisão pós-entrega: " + LAC_
   ORGD = lambda x: '<div data-nebli-organizacao="true">' + x + '</div>'
   CARDS += [ … ]
   REESCRITA_MOTIVOS.update({k: {"Extra": "revisão pós-entrega: linha da aula acrescentada ao Extra sem apagar o original"} for k in (<chaves ak com extra_add>)})
   ```
   Se `LAC_`, `IMG` ou `ORG` tiverem outro nome no spec, adapte. Em todo `ak` com `extra_add`, registre a chave no `REESCRITA_MOTIVOS.update`.
4. Repita até ficar limpo:
   `cd <corrida> && /usr/bin/python3 build.py` (ignore as ISSUES "já existe" e "prefixo … já usado"; qualquer outra ISSUE é para corrigir).
   `cd /Users/davisousa/NEBLI && PYTHONPATH=. /usr/bin/python3 -m nebli.revisao_pos_entrega registrar <corrida> rpe-`.
   Rode o build.py de novo (ele lê a cobertura) e depois `registrar` mais uma vez.
   `/usr/bin/python3 -m nebli.layout_imagens <corrida>` se houver imagem nova.
   `cd /Users/davisousa/NEBLI && NEBLI_SEM_TAB=1 PYTHONPATH=. /usr/bin/python3 -m nebli.gates <corrida> --sem-anki`. Corrija cada FALHA dos gates 1 a 11 mexendo só nos SEUS cards rpe-. Na repetição de resposta, reescreva a lacuna ou declare `duplicacao_ok='ganho: …'`. O gate 12 precisa do Anki: ignore.
5. Responda em poucas linhas: quantos cards novos (AnKing e autorais), o que ficou de fora com o motivo, e o resultado final dos gates sem Anki.
