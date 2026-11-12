# ESTADO-ATUAL — onde estamos (curto; atualizar ao fim de cada deck)

Regras: [MEMORY](MEMORY.md). Como fazer deck: [pipeline v20](flashcards/projeto/EXECUCAO-DECK-AULA.md). Histórico completo até a reforma: `arquivo/2026-11-12-reforma/ESTADO-ATUAL-antes-da-reforma.md` (consulta). **Manter este arquivo ≤ 8 KB:** uma linha por frente em “Retomar aqui”; entrega antiga sai daqui (fica no git e nas corridas).

## Retomar aqui

- **12/11 — Claude, PARADO no meio da formalização v20 (limite de uso):** a 72 (`deck-aula-uc03-im72-regulacao-sistema-imune-v20-2026-11-12`) tem fontes, lista congelada, spec e build; 13/15 gates pré verdes; faltam gate 7 (verde/ESCOPO centrais), revisor único (`revisao.json`), apagar as 13 notas criadas hoje (autorizado por Davi, com backup), apply e gate 12. AN06 v20 só tem a corrida aberta; AN06 e 72 seguem instaladas pelo caminho direto e utilizáveis.
- **12/11 — UC08 P2 Fisiologia: Função hepatobiliar e secreção pancreática ENTREGUE (Claude).** `NEBLI::UC08::P2::Fisiologia::Função hepatobiliar e secreção pancreática`: 54 cards novos (31 AnKing, 19 autorais) + 30 associados, 24 verdes/28 azuis/2 rosas; gates v19 126/126; revisor único 6 rodadas (completude ok com lâminas, exercícios, Aires e apostila guia Aula 7; 19/19 autorais; 48/48 verificador; formatação 19/19 no vivo). Grânulos de zimogênio puxados para reavaliação. Pendente: sync, Tab (Codex). Corrida `deck-aula-uc08-fi12-figado-pancreas-2026-11-12`.
- **12/11 — REFORMA v20 APLICADA (Claude, nebli-34).** Pipeline em 5 passos (`nebli.fontes` → `nebli.lista` → montar → um revisor → instalar), 12 gates (`nebli/gates_v20.py`), leitura curta e inteira (MEMORY, MODELOS-AUTORAL, GUIA-4, pipeline), AnKing a serviço da aula, clínica ≤ 5% fora de aula clínica. Corridas abertas antes seguem pelos gates da versão delas. Desfazer: tag `pre-reforma-2026-11-12` + `python3 -m nebli.limpeza restaurar`.
- **UC01 → UC02 (fila atual):** fila oficial em `flashcards/projeto/FILA-UC01-UC02.md` — UC01 com 37 decks em 3 pistas (A Bioquímica 16 · B Fisiologia + Biologia Molecular 13 · C Biologia Celular 8), na ordem do cronograma, suspensos, sem slide = sem deck, integração básico-clínica fora; depois UC02 (28 com slide; calendário novo). Cada conversa reivindica a próxima aula da sua pista aqui e roda `/deck-aula`. Cache das provas da UC01 pronto em `.cache/fontes/UC01`.
- **UC03 P4 (Claude):** entregues 65, 67, 69, 70, 75 (+74); **72 Regulação do sistema imune INSTALADA, formalização pendente** (43 cards; revisor 10/13 + 3 corrigidos); 66 Transplantes sem material (pulada). Restantes da P4 conforme cronograma.
- **UC08 P2 (Claude, nebli-9d):** Fisiologia · Função hepatobiliar (secreção pancreática e biliar) com plano pronto (`deck-aula-uc08-fi12-figado-pancreas-2026-11-12`).
- **UC07 (Claude/Codex):** AN01, AN03, AN04 entregues e revistos por prova/resumo (12/11); **AN06 Meninges, ventrículos e líquor INSTALADA, formalização pendente**. Regras em `REGRAS-UC07.md`.
- **UC19 farmacologia (Claude):** **01 Introdução e mecanismos de ação ENTREGUE** (12/11; 59 notas/77 cards = 52 próprias + 7 associadas; 58 verdes, 18 azuis, 1 rosa; clínica 3%; gates v19 128/128; Tab pelo Codex). Próxima: 02 Farmacocinética I pelo v20, depois 03, 05, 06 e extra 07 (aula 04 sem lâmina). Plano `PLANO-FARMACO-2026-11-12.md`.
- **Comentários:** rodada 12/11b sem pendência viva (Claude). Codex: rodada 12/11 aplicada (72 notas, sync); **regeneração geral de Tabs interrompida e não auditada** (parou sem cota).
- **Complemento:** projeção de revisões/dia pelo uso real nas Estatísticas (12/11); Anki lento corrigido (tick sem texto das notas e `relabel` só quando a coleção muda).
- **Depois da UC01:** UC02 pelo calendário novo (P4 cancelada); revisão geral dos decks antigos **partindo do deck vivo**, incluindo a lista de AnKing clínico sem item da aula para Davi aprovar suspensão (análise de 12/11: ~19% dos AnKing da UC03 com cara de clínica).

## Quem está com o quê

| Executor | Trabalho | Estado |
|---|---|---|
| Claude (nebli-34) | **UC01 Pista B · 02 Compartimentos e homeostase** (`arquivos-trabalho/deck-aula-uc01-fi02-compartimentos-homeostase-2026-11-12`) | 12/11: **parado no passo 2 (fontes), limite de uso.** Leitura registrada (re-registrar: MEMORY mudou); fontes coletadas e `buscar` feito; lidos slides (38), exercícios 1–4 (5–11 = outras aulas), banco (desta aula: q-0002/0072, 0033, 0076, 0134/0176, 0139, 0140, 0141/0182/0227, 0183; demais = outras aulas), resumo Aoyama p3–5, composta 2024 Q5/11/12/13, P1 2021 Q2–4, Berne & Levy cap. 2 (`livros/`). Falta: marcar estados no fontes.json + `referencia`, `nebli.lista esqueleto/congelar`, busca, spec, revisor, gates, apply (suspenso), relato. Depois disso, parar (Davi). |
| Claude (nebli-34) | Reforma v20 do pipeline | aplicada 12/11 (ver Retomar aqui) |
| Claude | UC03 P4 · 72 Regulação do sistema imune | instalada, formalização pendente |
| Claude (nebli-9d) | UC08 P2 · Função hepatobiliar (`deck-aula-uc08-fi12-figado-pancreas-2026-11-12`) | plano pronto |
| Claude | UC07 AN06 Meninges, ventrículos e líquor | instalada, formalização pendente |
| Claude | UC19 · 02 Farmacocinética I (v20) — `deck-aula-uc19-fc02-farmacocinetica-i-2026-11-12` | passos 1–3 feitos: fontes lidas/descartadas, slides reais (184 lâminas dos pptx; o PDF do Drive é despejo de texto do NEBLI), lista congelada (393 itens, 19 de outra aula; gerador `lista_gerar.py`). Falta: busca, spec, revisor, instalar. Parar depois dela (Davi, 12/11) |
| Codex | Todos os Tabs faltantes/pendentes; novo padrão permanente de profundidade | 12/11: retomada autorizada; geração e auditoria em andamento |

## Fila

1. UC01 inteira pelo v20 (plano de geração).
2. UC03 P4 restantes; UC08 P2 restantes; UC07 restantes; UC19 farmacologia.
3. UC02 (calendário novo).
4. Revisão geral partindo do deck vivo (quando Davi pedir).

## Perguntas para Davi (abertas)

- 22/10 · UC08 an11 · Pacote da UC08 com cards do Kenhub (uso pessoal): publicar sem as notas do Kenhub ou não publicar? Suposição: nada publicado.
- 14/10 · 62/61 · Compartilhados de aulas antigas suspensos (IHC/DAB, tríade portal, eotaxina, MBP): dessuspender só eles? Suposição: não.
- 12/11 · UC01 · Aulas práticas (12 Laboratório de cinética enzimática, 19 Simulação da função mitocondrial): suposição — entram se tiverem lâmina.
