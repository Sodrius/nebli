# Aplicar a revisão da Bioquímica UC01 nos PLANOS (F-20261114-CLAUDE-01)

NÃO escrever no Anki (nada de apply, delta, rpe_instalar, escrita, updateNoteFields). Ler o AnkiConnect é permitido. O nebli-34 instala depois, espaçado.

Leia antes, inteiros: /Users/davisousa/NEBLI/arquivos-trabalho/PROCEDIMENTO-RPE-SPEC.md (método, build, registrar, gates), MEMORY.md (§2, §4, §5; regras F-20261113-CLAUDE-09 e F-20261114-CLAUDE-01), flashcards/projeto/MODELOS-AUTORAL.md. Propostas: `<deck>.json` nesta pasta. Prefixo das chaves novas: `bqr-`. Rode `registrar` com `bqr-`.

Critérios de decisão (o analista propôs; você decide com estes critérios e registra):
1. **Repetição** (o mesmo fato em vários cards): fica UM card por fato; entre AnKing e autoral equivalentes, fica o AnKing (a explicação útil do autoral vai para o Extra da cópia, via extra_add). Não retire AnKing que traz ângulo próprio (imagem, comparação, número) só porque o tema se repete. Retirar = tirar do spec (o instalador suspende com tag `NEBLI::retirado::<motivo>`, sem apagar).
2. **Repetição entre aulas:** o card fica na aula dona do tema (a que tem a lâmina/item na lista.json); na outra, vira associação (sh) ou sai. Nota de outra aula marcada para "retirar" deste deck → só tirar o sh() deste deck, nunca suspender.
3. **Organizadores:** crie (au, chave `bqr-`, tabela curta no verso, frente que pede o quadro) e retire os avulsos que ele substitui SÓ quando o avulso não tem ângulo próprio; avulso cobrado literalmente em prova fica.
4. **Faltam / HY:** AnKing antes de autoral; associar card de outra aula quando já existe. Zero clínica.
5. **Extra de abrangência:** acrescente (extra_add / correções), 1–2 linhas, sem metatexto.
6. **Erros:** corrija. Em cópia AnKing, corrigir o Extra é permitido com motivo em REESCRITA_MOTIVOS e linha no RELATORIO-ANKING. Antes de corrigir, confirme no livro (Lehninger/Marzzoco/Devlin nas fontes ou .cache) — em especial BPG mutase × acidose (bq13) e cianeto reversível (bq21; lâmina diz irreversível: card segue o mecanismo correto e cita no verso que a lâmina o classifica como irreversível).
7. Decisões fixas: bq20 MCAT de classes de enzimas FICAM e o organizador EC 1–6 entra; bq10n-38: só desassociar dos decks onde repete; bq27 F6P⇌G6P: K = 1,97 (conferido na imagem da prova), refazer os cards bq27c-72/73 com ΔG°' ≈ −1,7 kJ/mol e ΔG' ≈ −4,6 kJ/mol.
8. Use a contagem de ATP dita na frente (clássica NADH=3 / atual NADH=2,5, FADH2 2 / 1,5) em todo card com ATP dependente de NADH.

Em cada corrida alterada: build, `PYTHONPATH=. /usr/bin/python3 -m nebli.revisao_pos_entrega registrar <corrida> bqr-`, build de novo, `python3 -m nebli.layout_imagens <corrida>` se houver imagem nova ou verso mudado com imagem, `NEBLI_SEM_TAB=1 PYTHONPATH=. /usr/bin/python3 -m nebli.gates <corrida> --sem-anki` até 15/16 (só o 12 falta). Se o gate 1 pedir leitura: leia MEMORY.md inteiro e FEEDBACKS F-20261113-* e F-20261114-*, depois `PYTHONPATH=. /usr/bin/python3 -m nebli.leitura registrar <corrida>`. Rode tudo de /Users/davisousa/NEBLI.

Para o instalador: grave `retirado-motivos.json` em cada corrida ({nid: motivo}; motivos: `repeticao-bq-uc01`, `substituido-anking-uc01`, `organizador-uc01`, `clinica-uc01`, `erro-uc01`).

Grave `aplicado-<deck>.json` nesta pasta (cada proposta: aceita/recusada/ajustada + motivo; perguntas para Davi). Não faça commit. Responda em poucas linhas por deck: notas novas, retiradas, corrigidas, gates, perguntas.
