# Retomar a 55 — Prática de micologia (UC03 P3 · Microbiologia)

Estado em 30/11, 10h: **nada escrito no Anki**.

- **Etapas 1, 2 e 3 verdes.** Lista v3 **congelada com 191 itens** e `PLANEJAMENTO.md` gerado.
- **Etapa 4 em curso:** a busca ampla está rodando em segundo plano — uma consulta por item (135 ao todo), pelo arquivo
  `/private/tmp/claude-501/-Users-davisousa-NEBLI/2f87b2c0-6cfa-4193-9f93-2e8307f7ce35/scratchpad/q55-final.txt`.
  O progresso se lê por `wc -l busca/semantica.jsonl`; se o processo tiver morrido, repetir só as consultas que faltam
  (as chaves já gravadas estão no jsonl) com `python3 -m nebli.semantica buscar <corrida> "chave=frase" … --k 12`.
- **32 figuras já recortadas a 3x** das fotos da aula prática em `img/`, cada uma conferida em contato e descrita em
  `imagens-vistas.json` (colônia, micromorfologia rotulada, dimorfismo, tubo germinativo, urease).

## O que falta
1. Terminar a busca por item; depois `python3 -m nebli.semantica sugerir <corrida>` e ler inteiras as seções de recurso que ela apontar
   (`nebli.semantica secoes`), mais `python3 -m nebli.busca_acervos` nos acervos externos.
2. Decidir card a card em `busca/decisoes.json` (entra / repete: / clinica / outra-aula: / only-step2 / nao-relacionado). Atenção: as aulas
   43, 44, 48 e 50 de micologia já existem no Anki, então quase tudo que for "de outra aula" deve entrar como **associada puxada**, não como descarte —
   é o que mantém o autoral abaixo de 50% num tema em que o AnKing é pobre.
3. Montar `plan/` + `spec.py` (modelos de card de identificação visual, não de mecanismo), revisor, `apply.py`, conferência final, Tabs, relato.

Rodar os gates sempre com o caminho relativo inteiro da corrida.
