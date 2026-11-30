# UC03 P3 · Imunologia 63 — Resposta imune a vírus e fungos (refação, pipeline v20/v21)

Corrida `uc03-im63-20261127a` · deck `NEBLI::Primeiro ano::Segundo semestre::UC03::P3::Imunologia::63 Resposta imune a virus e fungos` · instalada em 29/11, conferida e fechada em 30/11.

## Por que refazer
As notas próprias da instalação de outubro desapareceram do Anki (sumiram fora deste Mac). Davi mandou refazer (ESTADO-ATUAL 27/11), com busca ranqueada boa e cobertura completa de todas as fontes.

## Fontes (71 arquivos decididos, Drive pessoal primeiro)
81 lâminas da aula (PDF inteiro, não só o bloco de fungos — correção em `nebli/fontes.py`: nome truncado em 80 caracteres fazia “… aos Fungos” e “… aos Vírus” colidirem), duas transcrições da fala, 17 provas com gabarito, apostila guia, três Grandes Resumos, flashcards de veterano, Abbas como livro.

## Planejamento
Lista v3 congelada com **115 itens** (lâmina a lâmina, fala, prova, apostila, livro), 20 trechos, blocos G/V/F na ordem do professor; `PLANEJAMENTO.md` gerado.

## Montagem
- **104 notas próprias** (161 cards novos: 58 verdes, 50 azuis, 53 rosas): 62 autorais, 31 AnKing, 6 Histology, 4 MCAT, 1 Osler.
- **96 associadas** puxadas para o deck e dessuspensas (F-20261127-CLAUDE-01), 127 cards.
- Deck vivo: **200 notas / 288 cards**; autoral = 38% dos cards do deck (trava do gate 13: ≤ 50%).
- 12 figuras, todas recortadas das lâminas da própria aula (5 re-recortadas a 3x em 29/11); `imagens-vistas.json` registra lâmina e o que cada uma mostra.
- Busca ampla: 1.736 decisões conferidas no texto, 210 seções lidas.

## Revisão
- Revisor único (Sonnet 5.5) em **quatro passadas** sobre o texto vivo: 113 cards com parecer, 60 `ok` e 53 `corrigir` aplicados; 37 apontamentos de completude resolvidos; média de 42,6 palavras por card (41,1 nos autorais).
- Conferente de formatação final **independente**: 62/62 autorais aprovados, as 10 figuras de autoral abertas uma a uma. Dois vereditos foram revistos depois de eu apontar fatos que faltavam ao conferente (figura em português é recorte real da lâmina 26; sigla CTL é expandida no mesmo deck por `hi-ctl-cd8`).
- Conferência final (`conferencia-final.json`): **0 itens da aula sem card**, 200 notas vivas lidas na ordem do deck.

## Decisões e correções de regra
- Gate b2 ganhou `CLINICA_FARMACO` em `nebli/gates_v21.py`, com testes (`ClinicaFarmacoTests`): card de fármaco, vacina ou conduta conta como clínica em aula de processo. Foi o que permitiu retirar com motivo honesto 28 dos 48 cards que o revisor quis tirar.
- 8 associadas voltaram ao deck porque retirá-las deixaria órfãs decisões sobre o AnKing.
- `nebli/explicacoes.py`: a conexão só-de-leitura ao banco dos Tabs falhava quando o WAL estava sem `-shm` no disco (gate 12 quebrava com “unable to open database file”); agora cai para conexão normal e só roda SELECT.

## Pendências (nenhuma de cobertura)
1. **22 cards que o revisor quis tirar por foco continuam no deck** — o gate b2 só aceita motivo da lista fechada e esses cards não são clínicos nem repetem card do plano. Dependem de decisão de Davi (lista em `conferencia-final.json`).
2. **Deck não suspenso**: os irmãos de P3 Imunologia (45, 49, 51, 64) estão ativos, com suspensões pessoais apenas; segui o mesmo, então os 161 cards novos entram na fila.
3. **Árvore**: o deck ficou em `UC03::P3::Imunologia::`, enquanto as aulas já estudadas estão em `UC03::P3::Imunologia_ok::`. Se `_ok` é a marca de aula fechada, Davi diz e eu movo.
4. **Tabs**: 288 cards em geração no padrão novo (base de trabalho `tabs-trabalho.sqlite`, log `tabs-gerar.log`), para publicar com `publicar-base`.
5. **Cores do Drive**: pendentes de autorização da API do Google Drive pela conta pessoal (vale para todas as corridas).
6. **Sync**: só quando Davi estiver ocioso.

## Incidente
A instalação foi interrompida por pedido de Davi (“calma / estou usando o anki”) já depois de todas as escritas; `retomar_instalacao.py` fechou só a leitura (readback das 104 notas, recibo, `plan-aplicado.json`, cores) sem criar nota nenhuma.
