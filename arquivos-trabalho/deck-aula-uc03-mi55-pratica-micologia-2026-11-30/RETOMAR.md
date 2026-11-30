# Retomar a 55 — Prática de micologia (UC03 P3 · Microbiologia)

Parada em 30/11 por limite de uso, em ponto seguro: **nada escrito no Anki**.

## Onde está
- **Etapa 1 (abrir): verde.** Leitura registrada com aprendizados próprios (`exemplares-lidos.json`).
- **Etapa 2 (fontes): verde.** 65 arquivos: 18 lidos, 47 descartados com motivo conferido no texto; busca na UC com 26 termos (116 trechos em 19 arquivos). Referência declarada: **Jawetz cap. 45 Micologia médica** (`fontes/livro-micologia-jawetz.txt`, p. 679–721, lido inteiro).
- **Etapa 3 (planejamento): em curso.** `lista.json` v3 com 178 linhas: cabeçalho (o que ensina, onde se encaixa, o que lembrar, ordem lógica, clínica é tema com motivo) e 8 blocos escritos; **115 itens preenchidos** (46 lâminas + 63 páginas do roteiro/fotos/Micoprática + 6 marcados sem conteúdo) e 7 lâminas em `laminas_sem_conteudo`.

## O que falta na etapa 3
1. Preencher as 63 linhas de arquivo (`F5-1` … `F61-1`): nos **descartados**, copiar o motivo do `fontes.json` para o campo `fora`; nos **lidos** (F11, F19, F21, F25, F30, F39, F41, F42, F43, F47, F49, F53, F54), escrever o que cada um acrescenta ou `repete <id>`:
   - F19 (MICROBIO Resumo P3) tem a seção “MICOLOGIA: AULA PRÁTICA” com os seis agentes da bancada e a tabela de sensibilidade KOH/cultura/microcultivo/PCR (p. 7) — é a fonte de veterano mais alinhada.
   - F25 (UC3.pdf) p. 287–301 e 322–330: franja de Adamson, invasão distal x proximal da unha, corpos escleróticos, dimorfismo α/β-glucana, urease e virulência do Cryptococcus.
   - Provas: F39 p. 21 (29.1–29.3: o que são fungos, termodimorfismo, estruturas no exame direto da PCM, características em saprofitismo), F49 p. 14 (q15 bolor x levedura + 3 exemplos de dimorfismo; q16A/16B dermatófitos e exame direto; q17 PCM), F43 p. 9–10 e F53 p. 10–11 (gêneros, fontes de contato, estruturas no exame a fresco; Cryptococcus x dermatófito), F54 p. 2–3 (contágio do Histoplasma por microconídios) e p. 28 (tinea cruris por T. rubrum com hifa septada e artroconídio), F42 p. 3 (dimorfismo térmico explicando duas imagens), F41 p. 11 (idem), F47 p. 1 (Grocott na PCM).
2. `trechos["F64"]` já tem as páginas; falta virar **item por página do livro** (`fonte: livro`) ou `repete <id>` — o gate v21 confere isso.
3. `python3 -m nebli.lista congelar <corrida>` (gera o `PLANEJAMENTO.md`).

## Depois
Etapa 4: busca ampla por item (`nebli.semantica buscar`/`sugerir` + `nebli.busca_acervos`), montagem com AnKing a serviço da aula (as associadas das aulas 43, 44, 48 e 50 de micologia são o caminho para não estourar a trava de autoral ≤ 50%), figuras recortadas das próprias páginas de fotos da prática (altura explícita em vh, zoom de 60%); etapa 5 revisor; etapa 6 `apply.py`, conferência final, Tabs, relato.

Comandos sempre com o caminho relativo inteiro (`arquivos-trabalho/deck-aula-uc03-mi55-pratica-micologia-2026-11-30`): rodar `gates_v20` só com o nome da pasta lê o diretório errado e reprova a etapa 1 à toa.
