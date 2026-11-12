# Preparo — UC08 P2 · Fisiologia · Fígado e pâncreas (função hepatobiliar, metabolismo, secreções)

Preparado em 12/11 (Claude) para rodar pelo pipeline v17 inteiro, no detalhe, assim que houver slide.

## Qual aula e por que esta
- Turma B (a do Davi): dada em **09/11** 14–18h (cronograma `UC08/Cronograma 2026 UC8 - TA.pdf`). É a única aula da P2 já dada sem deck.
- Depois dela: Anatomia **Peritônio** (16/11) e **Inervação + Sistema linfático** (23/11). **P2 em 30/11.**
- Destino: `NEBLI::UC08::P2::Fisiologia::Fígado e pâncreas` (irmão de Digestão e absorção / Secreção gástrica).

## Bloqueio: falta o slide
- `TURMA 114/1º ano/UC08 - Sistema Digestório I/Fisiologia/Aula 04 - Fígado e Pâncreas/` está **vazia** em 12/11, e Fisiologia/Materiais para Estudos também.
- Slide só do Drive (regra do Davi). O Classroom da TB não está conectado nesta máquina (o `gc_status` diz que não há login).
- **Ação:** Davi sobe o PDF da aula, ou faz login no Classroom (`gc_login`), e a corrida abre na hora.

## Fontes já localizadas (para E1)
| Família | Onde | Situação |
|---|---|---|
| Slides | Drive da turma, Fisiologia/Aula 04 | **falta** |
| Transcrição / vídeo | Drive da turma | não publicada |
| Provas | `arquivos-trabalho/provas-uc08/` (P1 2026 TA/TB) | sem questão de fígado/pâncreas; procurar provas antigas de fisiologia no `banco/banco_provas.xlsx` e nos materiais de veteranos |
| Veteranos / monitoria | Drive da turma, Anatomia/Material para Estudos (Resumo Geral) | conferir se há parte de fisiologia; procurar apostila de fisiologia UC08 |
| Bibliografia | Fisiologia/Bibliografia Básica (Guyton/Berne, conforme a pasta) | ler os capítulos de secreção pancreática, bile/vesícula, circulação êntero-hepática e metabolismo hepático |
| Vídeo de canal | Armando / Ninja Nerd: bile e secreção pancreática | escolher na E1 |
| Exemplares | GUIA-2/GUIA-4 + decks de referência UC08 P2 (An11 e Bc10, F-20261110-CLAUDE-02) | ler na E0 |

## Decks já vivos que se ligam a esta aula (associar com `sh()`, não duplicar)
- `UC08::P2::Anatomia::Fígado, pâncreas e vias biliares` (an11, 50 menções de pâncreas/bile no spec): anatomia do ducto, Oddi, ampola.
- `UC08::P2::Biologia Celular::Embriologia do digestório, fígado e pâncreas` (bc10): histologia do lóbulo/ácino, hepatócito, célula centroacinar.
- `UC08::P2::Fisiologia::Digestão e absorção dos nutrientes` (fi05, 16 menções): sais biliares na micela e lipase pancreática. Associar; não refazer.

## AnKing esperado (E4, seções a decidir nota a nota)
First Aid GI Physiology: secreção pancreática (HCO₃⁻/enzimas, secretina/CCK, fase cefálica/gástrica/intestinal), bile (composição, sais biliares, circulação êntero-hepática, cálculos), bilirrubina (metabolismo, conjugação, icterícias), funções metabólicas do hepatócito (zonas do ácino), regulação hormonal (CCK, secretina, somatostatina). Pathoma e B&B entram só no que ensina o princípio da aula.

## Comando para abrir quando o slide chegar
`python3 -m nebli.leitura diff` → corrida `deck-aula-uc08-fi12-figado-pancreas-2026-11-1x` no molde → `python3 -m nebli.etapa <corrida> E0 "…"`.
