# Redução do pipeline e limpeza da pasta (04/12; aprovado, fases 1 e 2 aplicadas)

Substitui a proposta `PLANO-LIMPEZA-PIPELINE-2026-12-03.md` (medidas e causas continuam lá e em `arquivos-trabalho/RELATORIO-PIPELINE-2026-12-03.md`). **Aplicadas as fases 1 e 2 em 04/12; faltam a 4 (55 e 53) e a 3 (pasta).** O banco ficou em `flashcards/exemplares/` (o nome `banco/` já é o das questões). Cada fase cabe em uma conversa nova, que lê só este arquivo e o ESTADO-ATUAL.

## Decisões de Davi (04/12)

- Reduzir sem perder qualidade; primeiro reduzir, depois terminar a 55.
- Sai a busca sem fim. **Sem limite de tamanho de deck.**
- **Card AnKing entra como é.**
- Lacuna e negrito não precisam de justificativa: precisam existir e ser bons, **comparados com os exemplares**.
- Menos regras e lições.
- Cada rodada de comentários alimenta um **banco** que muda os próximos decks. Comentários repetidos não entram todos; o banco cresce aos poucos em tamanho e qualidade.
- Mover o que puder para **uma única pasta**.
- Neuroimagem e Sistema límbico **não serão feitos**.

## Fase 1 — pipeline curto

### Fluxo
1. **Fontes:** Drive pessoal, aula, apostila, livro, provas.
2. **Lista** do que tem que ser sabido, página a página, com o porquê, antes da busca. Corrigir um item depois é emenda: só o item mudado é rebuscado. Tirar item pede motivo.
3. **Uma passada de busca** por item (AnKing e acervos de referência) mais o AnKing HY das seções do tema. Registra-se o que entra; o que não entra não pede decisão.
4. **Montar:** AnKing primeiro; autoral para a lacuna que sobrar, filho de um exemplar.
5. **Revisor único** compara com os exemplares e confere se falta algo da aula. Devolve só o que precisa mudar.
6. **Instalar**, conferir no Anki, relatar.

### AnKing como é
Cópia de AnKing e de deck de referência não é reescrita, não recebe negrito nem linha NEBLI e não passa por gate de forma. Card ruim ou fora do tema **fica fora**, não é consertado. Nota "Basic" (frente e verso, caso do Osler) ainda precisa virar lacuna sem mudar o texto. Erro factual: avisar no relato.

### Gates: de 13 para 5
| Fica | Confere |
|---|---|
| Fontes | todo arquivo da aula lido ou descartado |
| Lista | página a página, feita antes da busca |
| Cobertura | todo item com card; seções HY do tema vistas |
| Forma, só autoral | tem lacuna, tem negrito, idioma, figura legível e não repetida |
| Entrega | revisor sem pendência; Anki igual ao plano; nada da aula sem card |

Saem: decisão obrigatória por achado e similaridade 0,78 que força card (gate 13); `REVISAO-AUTORAIS.md`, `cobertura.tsv`, `ext.txt`, `porque_no_card` e `evidencia_porque` literais; análise por ocorrência de lacuna e negrito (gate 11 e `fechamento_comentarios`); reprovação de forma em cópia; releitura que invalida corrida em andamento; segundo revisor (Mestre) no deck novo; script próprio por corrida (o que se repete vai para `nebli/`).
Viram aviso no relato, sem travar: média de 45 palavras por autoral, 50% de autoral, 5% de clínica.
Continuam: segurança do Anki (nota em tela, `escrita()`, originais, backup), não fabricar leitura ou revisão, autoral explica o porquê, tudo da aula planejado.

### Regras para ler
| Hoje, cerca de 250 KB | Meta |
|---|---|
| MEMORY 38 KB | ≤ 15 KB: só preferência vigente, uma linha cada |
| MODELOS-AUTORAL 168 KB | **Cartilha** ≤ 40 KB, gerada do banco |
| Pipeline 27 KB + GUIA-4 18 KB | um arquivo ≤ 10 KB |
| FEEDBACKS novas | continua como registro; não é leitura inicial |

GUIA_CARDS (1 MB), GUIA-1, GUIA-2, GUIA-3, CORRECOES-COMENTADAS, CALIBRACAO e planos encerrados: arquivar com hash, depois de tirar as referências no código (GUIA_CARDS é citado 19 vezes) e de passar para o banco o que ainda vale. CLAUDE.md passa a apontar só para a lista curta.

## Fase 2 — banco de exemplares que aprende

Pasta `flashcards/banco/`:
- `familias.jsonl`: um registro por **defeito ou acerto** (não por comentário): dimensão, fala literal, antes → depois, nids, contagem, última vez, reincidências.
- `CARTILHA.md`: gerada por script; por tipo de card e por dimensão, o melhor Modelo e o Anti mais claro. Famílias mais frequentes e recentes primeiro.

O que a rodada de comentários faz ao fechar:
1. Agrupa por defeito. 10 comentários iguais = 1 família com contagem 10.
2. Família nova: entra com 1 ou 2 casos.
3. Família conhecida: soma a contagem. Caso novo só entra se mostrar outra face (outro tipo de card ou assunto) ou for mais claro que um dos guardados, e então substitui. Até 5 casos por família.
4. Elogio ("gostei", "melhorei") entra igual; o melhor assume o lugar na Cartilha.
5. Erro que volta depois de estar no banco sobe na Cartilha. Na segunda volta, vira checagem automática se der para medir.
6. Regenera a Cartilha; o relato diz o que entrou, subiu e saiu.

O banco cresce sem teto; a Cartilha fica curta porque escolhe. Semente: os Modelos e Anti do MODELOS-AUTORAL, deduplicados. O próximo deck lê a Cartilha, e o revisor compara contra ela.

## Fase 3 — uma pasta só

Destino: `arquivo/` (já existe). Medido em 04/12: pasta com 61 GB.

| O quê | Tamanho | Ação |
|---|---|---|
| `arquivos-trabalho/`: corridas e rodadas paradas há mais de 21 dias (cerca de 620 de 777 itens) | 31 GB | mover para `arquivo/trabalho/` |
| `Aulas UC07/` (vídeos) | 14 GB | mover para `arquivo/aulas-uc07/` |
| `pequenos_ajustes/`, `mapa-confusoes/`, `curriculum/`, `cronogramas/`, `referencias-externas/`, `didatica/`, `backups/`, `kenhub-referencia/`, `whisper-local/`, `ANTI-EXEMPLARES.md`, `ERROS.md`, `EXEMPLARES.md` | cerca de 25 MB e documentos | mover depois de ajustar as referências; `img/` está vazia |
| Ficam | — | `nebli/`, `config/`, `flashcards/`, `anki-addon/`, `skills/`, `.claude/`, `banco/`, `typst-template/`, `typst-build/`, `figuras/`, `fonts/`, `bibliografia/`, site, liga, Etimologia |
| Ficam em `arquivos-trabalho/` | — | corridas ativas (55, 53, 85, comentários 03/12 e 03/12b), `qualidade-2026-10-25/render-deps` e `indice-acervos`, travas e o que o código cita pelo nome |

Cuidados, na ordem:
1. Esperar a rodada do Codex terminar de ser registrada; reivindicar a limpeza no ESTADO.
2. Código que varre `arquivos-trabalho` (`analise_prova`, `cores_drive`, `fechamento_comentarios`, `historico_comentarios`, `revisao_profunda`, `revisor_mestre`) passa a olhar também `arquivo/trabalho/`.
3. Ajustar o `.gitignore` antes, para nenhum arquivo grande entrar no git.
4. Mover por script com manifesto (origem, destino, hash) e comando de desfazer; rodar testes depois.
5. `.venv-whisper` (1,3 GB) quebra se for movido: fica, ou é apagado e recriado.

**Mover não libera espaço.** Para liberar, só apagando, com autorização de Davi item a item: cópias antigas da coleção do Anki (6,6 GB), `.cache/fontes` (3 GB, conferir se dá para baixar de novo), `.venv-whisper`, buscas repetidas das corridas.

## Fase 4 — 55 pela via nova, depois 53

- Reaproveitar a lista v3 (com a correção da p. 10), a busca já feita, as 32 figuras e os 55 autorais como candidatos.
- Escolher o AnKing de novo, sem card forçado (saem os fora do tema); conferir as 10 decisões que foram remarcadas como "outra-aula".
- Comparar autorais com a Cartilha, revisor único, instalar. Medir o tempo.
- Depois a 53 (lâmina 65: itraconazol com mecanismo errado no slide).

## Como saber que a qualidade não caiu

- Antes de arquivar regra: teste com 20 defeitos já marcados por Davi; a Cartilha mais o revisor têm de pegar pelo menos tantos quanto o conjunto atual.
- Por deck: tempo; comentários de Davi por 100 cards em duas semanas (tem de cair); questões de prova reconstruídas pelas frentes.
- Desfazer: tag git antes de cada fase.

## Ordem

Fase 1 → Fase 2 → Fase 4 (55) → Fase 3. A limpeza de pastas não destrava a 55 e mexe em caminhos que ela usa.
