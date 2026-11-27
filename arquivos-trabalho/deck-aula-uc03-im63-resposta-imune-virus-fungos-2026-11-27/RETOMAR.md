# Retomar — UC03 P3 Imunologia 63 Resposta imune a vírus e fungos (refação, 27/11)

Davi mandou refazer esta aula (e mais três) porque as notas próprias da versão de outubro sumiram do Anki
(ver ESTADO-ATUAL). **Nada foi escrito no Anki nesta corrida.** Pipeline v21.

## Onde parei

- **Etapas 1 (abrir) e 2 (fontes) verdes**; **etapa 3 (planejamento) FECHADA**: `lista.json` versão 3 com
  **115 itens congelados** e `PLANEJAMENTO.md` gerado (`python3 -m nebli.gates_v20 <corrida>` confirma).
- **Etapa 4 (montagem) em curso, no primeiro passo (busca ampla por item)**: rodei as 20 primeiras consultas
  de `plan/q1.txt` (L2 → L22). Faltam as outras 95 (`plan/q1.txt` linhas 21–44 e `plan/q2.txt` inteiro).

## Como continuar

1. Busca por item, em lotes (evita estourar a linha de comando):
   `/usr/bin/python3 /tmp/claude-501/buscar.py <corrida> <ini> <fim>` — o script está só no scratchpad; se tiver
   sido limpo, refazer: ele lê `plan/q1.txt` + `plan/q2.txt` (uma linha `chave=frase em inglês` por item, na
   ordem dos itens da lista) e chama `nebli.semantica buscar <corrida> "<chave=frase>" … --k 30`.
2. Depois de todas as buscas: `/usr/bin/python3 -m nebli.semantica sugerir <corrida>` (F-20261127-CLAUDE-02),
   ler com `secoes` toda seção sugerida e declará-la em `busca/varredura-anking.json`.
3. Decidir em `busca/decisoes.json` os 5 primeiros AnKing de cada consulta, todo AnKing ≥ 0,75, todo externo
   ≥ 0,68 e todo card das seções. **"outra-aula" não vale para achado ≥ 0,78** (vem por `sh()`, morando neste
   deck e dessuspenso — F-20261127-CLAUDE-01).
4. Montar `spec.py` na ordem das lâminas (ordem lógica no PLANEJAMENTO), `build.py`, revisor único, gates,
   `apply.py` com a aula **suspensa** (aula antiga: `nebli.artefatos suspender`), conferência final, cores do
   Drive, relato. Tabs pausados.

## Decisões já tomadas (não refazer)

- Lâminas da aula = `fontes/slides.pdf` **inteiro, 81 páginas** (vírus 1–40, fungos 41–81). O coletor tinha
  escolhido só o PDF de fungos; corrigido no `fontes.json` (`slides` em F5).
- Corrigido em `nebli/fontes.py`: nomes longos que só diferem no fim (“… aos Fungos” / “… aos Vírus”) colidiam
  no truncamento de 80 caracteres e sobrescreviam um ao outro. Agora o nome leva hash curto.
- Fontes lidas: 81 lâminas, as duas transcrições (vírus 72 pág., fungos 82 pág.), 17 provas com gabarito
  (P1 2017/2018/2019/2023, P2 2015/2016/2017/2018, P3 2016/2017/2018/2024/2025), Apostila Guia de Imunologia
  (aulas 8 e 9), O Grande Resumo da P1/P2/P3, resumo de Microbiologia P3, flashcards de veterano e
  **Abbas Imunologia Básica** (pp. 37–38, 46–47, 130–131) como livro da aula.
- Fora com motivo registrado no `fontes.json`: guia de granulomas (aula 47), questões de TB/IGRA/obesidade,
  P4 de tumores, Janeway (livro da aula é o Abbas), duplicatas (Monitoria P1/P2/P3 = Grandes Resumos).
