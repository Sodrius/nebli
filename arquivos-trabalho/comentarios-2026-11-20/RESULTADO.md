# Rodada de comentários — 20/11/2026 (F-20261120-CLAUDE-12)

Pedido de Davi: “ARRUMA TODOS OS COMENTÁRIOS, COMANDOS E PENDÊNCIAS… JÁ PASSANDO PARA O AGENTE DEVIDO O FEEDBACK”; “pode corrigir tudo bem, inclusive os mesmos defeitos em outros cards que vc perceber / também aprende para não errar mais isso / pode aplicar no anki”.

## Números (lidos do recibo `aplicacao.json` e do gate)

| | |
|---|---|
| Pendências na abertura | 98 (63 herdadas de 19/11, 35 novas) |
| Corrigidas e aplicadas | 92 (inclui 2 elogios marcados VISTO) |
| Aplicadas com pedido ainda aberto | 4 (texto corrigido, figura pendente) + 1 (IO refeito, bandeira vermelha fica) |
| Sem mudança | 1 (fibrinólise: sem figura real melhor) |
| Reescritas (filhas de Modelo) | 49 |
| Mesmo defeito em outros cards | 144 corrigidos (deck 70: 60; Pt75/Hi05/BC40: 39; Imuno: 3; Anatomia UC07/UC08: 42) |
| Varredura | 559 notas avaliadas, até 3 passadas (`varredura-G*.json`) |
| AnKing puxado (Choque/CIVD) | 6 cópias novas; 123 cards de 16 seções decididos um a um |
| Figuras novas | 51 arquivos `coment2011-*`, todas abertas antes de entrar |
| Cópias AnKing alteradas | 86, com antes/depois em `relatorio-anking-G*.json` |
| Gate `nebli.rodada_comentarios verificar` | 11/11 OK, sync feito |

## Principais mudanças

- **Choque/CIVD inteiro:** negrito tirado do tema (shock/sepsis/DIC) e posto no que separa o card dos vizinhos; sublinhado na pista; 38 linhas NEBLI em cópias AnKing sem hífen e acima da figura; 6 AnKing novos (DIC, fatores V/VIII, D-dímero, PCWP, tamponamento); lacunas deriváveis corrigidas (complement, diastole, estágios).
- **Tumores (Pt75, Hi05):** organizadores com uma palavra por aspecto e divididos 2 a 2 (só acrescentando c2, sem esvaziar card estudado); TNM com uma palavra por critério; 14 perguntas de raciocínio com resposta de até 15 palavras viraram lacuna de 1–2; bloco “Em português” em 16 termos; porquê no verso dos comandos de comentário; figuras do Robbins.
- **Imunologia 72/67 e avulsos:** card grande encurtado (58 → 34 palavras), negrito/sublinhado nas linhas que discriminam, Th17 por alça autócrina (IL-21), figuras do Abbas e Junqueira para comandos que vinham de várias rodadas.
- **Anatomia:** IO da UC07 AN06 (50 conferidos; 23 comentários refeitos em PT com fato novo); figuras do peritônio sem repetição (incluindo 6 notas sem comando); gastrofrênico com foto de cadáver da lâmina 11 (Kenhub não tem); clozes cujo nome saía das palavras visíveis (bulbopontino, gânglio) reescritos.

## Aviso para Davi

- 1792787231967 (Modelo dos RNAs reguladores, fala “NEGRITO”): além do negrito por linha, entrou “Perfectly” na linha do siRNA para excluir miRNA. É acréscimo do executor; se preferir só o negrito, basta tirar a palavra.

## Pendências reais

- Comando de imagem segue em 1794491888736 (estágios do choque), 1794491889244 (fluxo coronário/cerebral), 1794491889492 (acidose lática), 1794491893642 (complemento) e 1793986744264 (fibrinólise): nenhuma figura real legível a 390 px nas lâminas, AnKing ou livros consultados.
- 1792328896320: bandeira vermelha fica; nenhum backup (05–17/11) guarda a cor anterior. Conteúdo do IO refeito e aplicado.
- Tabs dos 49 reescritos: pausados por Davi (F-20261119-CLAUDE-01).

## Aprendizado e revisor

- MODELOS-AUTORAL: Modelos novos §T2 1794420124582, §T3 1795088287276, §T4 1794420136378; Parte F com os pares ✗/✓ desta rodada. GUIA-1/2/3 com cada caso.
- Trava nova: `qualidade_comentarios.linha_nebli_em_anking` no gate 7 (teste em `nebli/tests/test_linha_nebli_anking.py`).
- Rubrica do revisor (`config/revisor-calibrado.md`): contar frente + verso de cada autoral primeiro.
- Revisor Mestre: parecer (22 achados, decisões em `revisor-mestre-parecer.json`), 98 casos em `revisor-mestre-feedback.json`, seção nova no [APRENDIZADO-REVISOR](../../flashcards/projeto/APRENDIZADO-REVISOR.md). Memória da rodada: [APRENDIZADO-COMENTARIOS](../../flashcards/projeto/APRENDIZADO-COMENTARIOS.md).
