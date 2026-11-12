# ESTADO-ATUAL — onde estamos (curto; atualizar ao fim de cada deck)

Regras: [MEMORY](MEMORY.md). Como fazer deck: [pipeline v20](flashcards/projeto/EXECUCAO-DECK-AULA.md). Histórico completo até a reforma: `arquivo/2026-11-12-reforma/ESTADO-ATUAL-antes-da-reforma.md` (consulta). **Manter este arquivo ≤ 8 KB:** uma linha por frente em “Retomar aqui”; entrega antiga sai daqui (fica no git e nas corridas).

## Retomar aqui

- **12/11 — REFORMA v20 APLICADA (Claude, nebli-34).** Pipeline em 5 passos (`nebli.fontes` → `nebli.lista` → montar → um revisor → instalar), 12 gates (`nebli/gates_v20.py`), leitura curta e inteira (MEMORY, MODELOS-AUTORAL, GUIA-4, pipeline), AnKing a serviço da aula, clínica ≤ 5% fora de aula clínica. Corridas abertas antes seguem pelos gates da versão delas. Desfazer: tag `pre-reforma-2026-11-12` + `python3 -m nebli.limpeza restaurar`.
- **UC01 (fila atual, Claude):** geração em massa pelo v20 — plano `flashcards/projeto/PLANO-GERACAO-UC01-UC02-2026-11-12.md` (UC01 inteira, P1→P3; 3 conversas por pista: Bioquímica · Fisiologia + Biologia Celular · Biologia Molecular; decks suspensos; integração básico-clínica fora; aula sem lâmina não é feita; Bioquímica 01 fora). Próxima: **Fisiologia 01 Compartimentos e homeostase** (fontes já testadas; cache das provas da UC01 pronto em `.cache/fontes/UC01`). Corrida da Bioquímica 01 (`deck-aula-uc01-bq01-…-2026-11-12`) abandonada.
- **UC03 P4 (Claude):** entregues 65, 67, 69, 70, 75 (+74); **72 Regulação do sistema imune INSTALADA, formalização pendente** (43 cards; revisor 10/13 + 3 corrigidos); 66 Transplantes sem material (pulada). Restantes da P4 conforme cronograma.
- **UC08 P2 (Claude, nebli-9d):** Fisiologia · Função hepatobiliar (secreção pancreática e biliar) com plano pronto (`deck-aula-uc08-fi12-figado-pancreas-2026-11-12`).
- **UC07 (Claude/Codex):** AN01, AN03, AN04 entregues e revistos por prova/resumo (12/11); **AN06 Meninges, ventrículos e líquor INSTALADA, formalização pendente**. Regras em `REGRAS-UC07.md`.
- **UC19 farmacologia (Claude):** pronta para rodar (plano `PLANO-FARMACO-2026-11-12.md`; acervo antigo retratado em `arquivos-trabalho/uc19-farmaco-fontes-2026-11-12/`).
- **Comentários:** rodada 12/11b sem pendência viva (Claude). Codex: rodada 12/11 aplicada (72 notas, sync); **regeneração geral de Tabs interrompida e não auditada** (parou sem cota).
- **Complemento:** projeção de revisões/dia pelo uso real nas Estatísticas (12/11); Anki lento corrigido (tick sem texto das notas e `relabel` só quando a coleção muda).
- **Depois da UC01:** UC02 pelo calendário novo (P4 cancelada); revisão geral dos decks antigos **partindo do deck vivo**, incluindo a lista de AnKing clínico sem item da aula para Davi aprovar suspensão (análise de 12/11: ~19% dos AnKing da UC03 com cara de clínica).

## Quem está com o quê

| Executor | Trabalho | Estado |
|---|---|---|
| Claude (nebli-34) | Reforma v20 do pipeline | aplicada 12/11 (ver Retomar aqui) |
| Claude | UC03 P4 · 72 Regulação do sistema imune | instalada, formalização pendente |
| Claude (nebli-9d) | UC08 P2 · Função hepatobiliar (`deck-aula-uc08-fi12-figado-pancreas-2026-11-12`) | plano pronto |
| Claude | UC07 AN06 Meninges, ventrículos e líquor | instalada, formalização pendente |
| Codex | Regeneração geral de Tabs | interrompida sem auditoria (retomar só combinando) |

## Fila

1. UC01 inteira pelo v20 (plano de geração).
2. UC03 P4 restantes; UC08 P2 restantes; UC07 restantes; UC19 farmacologia.
3. UC02 (calendário novo).
4. Revisão geral partindo do deck vivo (quando Davi pedir).

## Perguntas para Davi (abertas)

- 22/10 · UC08 an11 · Pacote da UC08 com cards do Kenhub (uso pessoal): publicar sem as notas do Kenhub ou não publicar? Suposição: nada publicado.
- 14/10 · 62/61 · Compartilhados de aulas antigas suspensos (IHC/DAB, tríade portal, eotaxina, MBP): dessuspender só eles? Suposição: não.
- 12/11 · UC01 · Aulas práticas (12 Laboratório de cinética enzimática, 19 Simulação da função mitocondrial): suposição — entram se tiverem lâmina.
