# ESTADO-ATUAL — onde estamos (curto; atualizar ao fim de cada deck)

Regras: [MEMORY](MEMORY.md). Como fazer deck: [pipeline v20](flashcards/projeto/EXECUCAO-DECK-AULA.md). Histórico completo até a reforma: `arquivo/2026-11-12-reforma/ESTADO-ATUAL-antes-da-reforma.md` (consulta). **Manter este arquivo ≤ 8 KB:** uma linha por frente em “Retomar aqui”; entrega antiga sai daqui (fica no git e nas corridas).

## Retomar aqui

- **12/11 — UC01 Biologia Celular 03 Membrana plasmática ENTREGUE pelo v20 (Claude, nebli-1c).** `NEBLI::UC01::P1::Biologia Celular::03 Membrana plasmática`, suspenso: 59 cards/50 notas (39 autorais, 3 AnKing, 8 MCAT) + 27 associadas (17 da Fisio 07, que ficou com o detalhe do transporte; 16 cards puxados por engano devolvidos à 07); clínica 0%; revisor único 2 passadas (2 faltas + 17 corrigidos, resolvidos) e formatação final 39/39. **Pendente:** 60 bandeiras (o editor aberto recusou; rodar `bandeiras.py` da corrida com o editor fechado, idempotente), Tab (Codex), sync.
- **12/11 — UC01 Fisiologia 15 Potencial de repouso ENTREGUE pelo v20 (Claude, nebli-34).** `NEBLI::UC01::P1::Fisiologia::15 Potencial de repouso`, suspenso: 24 cards novos (23 autorais + 1 AnKing; a aula é de física e o AnKing quase não tem) + 4 associadas da 07; clínica 0%; 45/45 lâminas com conteúdo e as 15 questões desta aula com card (8 do banco são de outras aulas, marcadas); revisor único (9 corrigidos + 6 de completude; MCAT retirado por contradizer q-0012), formatação 22/22, Tabs 100%, 16/16 gates. Corrigido `nebli/puxar_suspensos.py`: card suspenso pela fase do deck não é mais puxado (teste novo). **Pendente:** bandeiras (editor aberto), sync.
- **12/11 — UC01 Fisiologia 07 Sistemas de transporte na membrana ENTREGUE pelo v20 (Claude, nebli-34).** `NEBLI::UC01::P1::Fisiologia::07 Sistemas de transporte na membrana`, suspenso: 46 cards novos (41 notas: 29 autorais, 7 AnKing, 5 MCAT) + 9 associadas; 17 verdes/23 azuis/6 rosas; clínica 0%; 32/32 lâminas com conteúdo e 30/31 questões/exercícios com card (q-0078 marcada para a aula 15: o gabarito do banco diverge do cálculo, ver Perguntas); revisor único (12 autorais corrigidos + 9 de completude), formatação final 29/29. Combinado com nebli-1c (Biocel 03): a 03 associa estes cards. 16/16 gates, Tabs 100%. **Pendente:** bandeiras dos 46 (editor do Anki aberto; `bandeira-pendente` no journal), sync. Corrida `arquivos-trabalho/deck-aula-uc01-fi07-sistemas-transporte-2026-11-12`.
- **12/11 — Fisiologia revista para só o que é da aula (Claude, nebli-34; F-20261112-CLAUDE-09).** UC08 Motilidade I/II, Secreção gástrica, Digestão e absorção: +16 autorais (revisor único: 10 ok + 6 corrigidos, aplicados), 6 retirados sem apagar (suspensos `NEBLI::retirado::fora-da-aula-<aula>` ou devolvidos à aula dona: Hirschsprung → BC10, GLP-1/DPP-4 → UC03 BQ16). Hepatobiliar e UC01 Fisio 02 conferidas sem mudança. Corrida `arquivos-trabalho/revisao-fisiologia-2026-11-12`. **Pendente:** bandeiras dos 16 novos (editor do Anki aberto recusou; rodar `aplicar.py`, idempotente, com o editor fechado); sync. Tabs: todos os faltantes gerados (fora da fisiologia 121/121; fisiologia em `arquivos-trabalho/tabs-2026-11-12b`).
- **12/11 — UC01 Fisiologia 02 Compartimentos e homeostase ENTREGUE pelo v20 (Claude, nebli-34).** `NEBLI::UC01::P1::Fisiologia::02 Compartimentos e homeostase`, suspenso: 75 cards (65 próprios + associados; 48 notas: 25 autorais, 20 AnKing, 3 MCAT; 9 notas NEBLI vivas associadas); 40 verdes/24 azuis/1 rosa; clínica 0%; 31/31 lâminas com conteúdo e 31/31 questões/exercícios da aula com card (20 de outras aulas marcadas); revisor único (5 faltas + 12 corrigidos, todos resolvidos) e formatação final 25/25. Pendente: Tab (Codex), sync.
- **12/11 — UC03 72 Regulação do sistema imune pelo pipeline v20 (Claude): 16/16 gates.** 38 cards, todos disponíveis (11 notas novas: 9 autorais + 2 AnKing; 18 associadas da 45/51/65/67); clínica tirada (fármacos viraram verso); 13 notas diretas da manhã apagadas com backup (autorizado). **Pendente:** AN06 pelo v20 (corrida `deck-aula-uc07-an06-…-v20-2026-11-12` só aberta); sync.
- **12/11 — UC08 P2 Fisiologia: Função hepatobiliar e secreção pancreática ENTREGUE (Claude).** `NEBLI::UC08::P2::Fisiologia::Função hepatobiliar e secreção pancreática`: 54 cards novos (31 AnKing, 19 autorais) + 30 associados, 24 verdes/28 azuis/2 rosas; gates v19 126/126; revisor único 6 rodadas (completude ok com lâminas, exercícios, Aires e apostila guia Aula 7; 19/19 autorais; 48/48 verificador; formatação 19/19 no vivo). Grânulos de zimogênio puxados para reavaliação. Pendente: sync, Tab (Codex). Corrida `deck-aula-uc08-fi12-figado-pancreas-2026-11-12`.
- **12/11 — REFORMA v20 APLICADA (Claude, nebli-34).** Pipeline em 5 passos (`nebli.fontes` → `nebli.lista` → montar → um revisor → instalar), 12 gates (`nebli/gates_v20.py`), leitura curta e inteira (MEMORY, MODELOS-AUTORAL, GUIA-4, pipeline), AnKing a serviço da aula, clínica ≤ 5% fora de aula clínica. Corridas abertas antes seguem pelos gates da versão delas. Desfazer: tag `pre-reforma-2026-11-12` + `python3 -m nebli.limpeza restaurar`.
- **UC01 → UC02 (fila atual):** fila oficial em `flashcards/projeto/FILA-UC01-UC02.md` — UC01 com 37 decks em 3 pistas (A Bioquímica 16 · B Fisiologia + Biologia Molecular 13 · C Biologia Celular 8), na ordem do cronograma, suspensos, sem slide = sem deck, integração básico-clínica fora; depois UC02 (28 com slide; calendário novo). Cada conversa reivindica a próxima aula da sua pista aqui e roda `/deck-aula`. Cache das provas da UC01 pronto em `.cache/fontes/UC01`.
- **UC03 P4 (Claude):** entregues 65, 67, 69, 70, 75 (+74); **72 Regulação do sistema imune INSTALADA, formalização pendente** (43 cards; revisor 10/13 + 3 corrigidos); 66 Transplantes sem material (pulada). Restantes da P4 conforme cronograma.
- **UC08 P2 (Claude, nebli-9d):** Fisiologia · Função hepatobiliar (secreção pancreática e biliar) com plano pronto (`deck-aula-uc08-fi12-figado-pancreas-2026-11-12`).
- **UC07 (Claude/Codex):** AN01, AN03, AN04 entregues e revistos por prova/resumo (12/11); **AN06 Meninges, ventrículos e líquor INSTALADA, formalização pendente**. Regras em `REGRAS-UC07.md`.
- **UC19 farmacologia (Claude):** 01 entregue (59 notas/77 cards). **02 Farmacocinética I INSTALADA** (12/11; 85 notas/108 cards: 46 AnKing, 1 Ankisthesia, 38 autorais, 3 associadas; 61 verdes, 41 azuis, 6 rosas; v20, revisor único 2 passadas; Tab pelo Codex). **Pendente:** gravar no Anki as 3 correções da formatação final (c-fu, c-cyp2c19, c-idade; já no plano) com `/usr/bin/python3 <scratchpad>/fix02.py` ou `nebli.delta` sem apagar, e pedir ao revisor o reparecer desses 3 — o Anki recusava ler notas (Collection lifecycle operation) por 30+ min. Parar depois (Davi, 12/11): 03, 05, 06, 07 ficam para outra rodada.
- **Comentários:** rodada 12/11b sem pendência viva (Claude). Codex: rodada 12/11 aplicada (72 notas, sync); **Tabs faltantes/pendentes concluídos (Codex, 12/11): 922 gerados; 7.812 cards auditados, ausentes/alterados/revisar/vazios = 0.** 6.890 Tabs válidos anteriores preservados; novo padrão permanente mais profundo, mantendo tamanho e fluidez. Recibo `arquivos-trabalho/tabs-2026-11-12/recibo.json`.
- **Complemento:** projeção de revisões/dia pelo uso real nas Estatísticas (12/11); Anki lento corrigido (tick sem texto das notas e `relabel` só quando a coleção muda).
- **Depois da UC01:** UC02 pelo calendário novo (P4 cancelada); revisão geral dos decks antigos **partindo do deck vivo**, incluindo a lista de AnKing clínico sem item da aula para Davi aprovar suspensão (análise de 12/11: ~19% dos AnKing da UC03 com cara de clínica).

## Quem está com o quê

| Executor | Trabalho | Estado |
|---|---|---|
| Claude (nebli-34) | **UC01 Pista B · 07 e 15** | ENTREGUES 12/11 (suspensos). Próxima da pista B: 17 Propriedades passivas (livre). Pista A livre; pista C com outra sessão. |
| Claude (pista C, nebli-1c) | **UC01 Pista C · 03 Membrana plasmática** (`deck-aula-uc01-bc03-membrana-plasmatica-2026-11-12`) | **ENTREGUE 12/11**, suspensa; 15/16 gates v20 (falta Tab, Codex); bandeiras pendentes (editor aberto). Próxima da pista C: 10 Técnicas e citoesqueleto (livre). |
| Claude (nebli-34) | **UC01 Pista B · 02 Compartimentos e homeostase** (`arquivos-trabalho/deck-aula-uc01-fi02-compartimentos-homeostase-2026-11-12`) | **ENTREGUE e parado (Davi).** 15/16 gates v20 (falta só Tab, Codex).  |
| Claude (nebli-34) | Reforma v20 do pipeline | aplicada 12/11 (ver Retomar aqui) |
| Claude | UC03 P4 · 72 Regulação do sistema imune | instalada, formalização pendente |
| Claude (nebli-9d) | UC08 P2 · Função hepatobiliar (`deck-aula-uc08-fi12-figado-pancreas-2026-11-12`) | plano pronto |
| Claude | UC07 AN06 Meninges, ventrículos e líquor | instalada, formalização pendente |
| Claude | UC19 · 02 Farmacocinética I (`deck-aula-uc19-fc02-farmacocinetica-i-2026-11-12`) | instalada; 3 correções de formatação gravadas; 1 AnKing fora da aula retirado (12/11) |
| Claude | **UC19 · 03 Farmacocinética II** (`deck-aula-uc19-fc03-farmacocinetica-ii-2026-11-12`) | **com Claude (12/11, Davi: “roda a próxima”)** |
| Codex | Todos os Tabs faltantes/pendentes; novo padrão permanente de profundidade | 12/11: concluído; 922 gerados, auditoria dos 7.812 cards sem pendências |

## Fila

1. UC01 inteira pelo v20 (plano de geração).
2. UC03 P4 restantes; UC08 P2 restantes; UC07 restantes; UC19 farmacologia.
3. UC02 (calendário novo).
4. Revisão geral partindo do deck vivo (quando Davi pedir).

## Perguntas para Davi (abertas)

- 12/11 · UC01 Fisio 07 · q-0078 (despolarizar de −60 para −30 mV muda o transporte de Ca2+): o banco dá “aumentaria”, mas pela força Vm − E_Ca a entrada por canal diminui. Suposição: sem card até você decidir; item marcado para a aula 15.

- 22/10 · UC08 an11 · Pacote da UC08 com cards do Kenhub (uso pessoal): publicar sem as notas do Kenhub ou não publicar? Suposição: nada publicado.
- 14/10 · 62/61 · Compartilhados de aulas antigas suspensos (IHC/DAB, tríade portal, eotaxina, MBP): dessuspender só eles? Suposição: não.
- 12/11 · UC01 · Aulas práticas (12 Laboratório de cinética enzimática, 19 Simulação da função mitocondrial): suposição — entram se tiverem lâmina.
