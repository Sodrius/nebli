# UC03 P4 · Bioquímica 83 Metabolismo das células neoplásicas: relato (26/11/2026)

**Instalado e disponível** (aula nova da P4), em `NEBLI::Primeiro ano::Segundo semestre::UC03::P4::Bioquímica::83 Metabolismo das células neoplásicas`. Pipeline v21.

## Números lidos do Anki vivo
- 121 notas com a tag da aula, 159 cards: 61 notas novas (77 cards) e 60 associadas de outras aulas.
- Notas novas: 13 AnKing, 4 AnKing-MCAT e 44 autorais. Cores dos cards novos: 36 verdes, 30 azuis e 11 rosas.
- Com as associadas, 77 de 121 notas (64%) vêm de AnKing ou de outros acervos (régua do deck de Choque e CIVD: 51%).
- Autorais com média de cerca de 39 palavras (frente + verso), todos com 45 ou menos.
- Clínica: 1,3% (só a caquexia cobrada em prova e o VHL do AnKing).

## Fontes e planejamento
- Fontes lidas:
  - lâminas 2026 (35);
  - lâminas 2024 da turma, com 3 a mais: microambiente, motilidade ameboide × mesenquimal e metabólitos imunes;
  - transcrição inteira (66 p.);
  - apostila guia de BM, p. 62–63;
  - os 11 exercícios da apostila de bioquímica;
  - flashcards de veterano;
  - provas P4 2017 4.1, 2019 2.9, 2024 2.2 e 2025 2.5 (caquexia, com critério de correção);
  - Alberts Exercícios 2-90 a 2-93;
  - Lehninger, Quadro 14-1 (p. 585–588);
  - Alberts BMC, cap. 20 (p. 1133–1134 e 1150).
- Planejamento: 90 itens, página a página, em [PLANEJAMENTO.md](PLANEJAMENTO.md).
  - Lâminas: 31 de 35 com card; as outras 4 são capa, pergunta de transição, Nobel e referências.
  - Transcrição: 66 de 66 páginas com item ou "repete".
  - Provas e exercícios: todas as questões com card.
  - Livro: 6 itens.

## Busca
- 82 consultas por item em todos os acervos.
- 8 seções do tema (FirstAid Warburg, caquexia, glicólise, PDH, via das pentoses, síntese de ácido graxo, radicais livres).
- 341 achados decididos: 55 entram, 264 de outra aula (onde a cópia já mora), 11 clínica, 11 não relacionados.
- A pré-triagem foi da IA local (qwen3.5:9b). Cada "entra" foi decidido por Claude, e o gate 13 conferiu os motivos no texto.

## Revisão
- Revisor único em três passadas.
- Na primeira, 2 faltas de completude (o NADPH do ciclo malato → piruvato no card da LDH e a tioredoxina), ambas resolvidas.
- Também na primeira, 13 graves (4 descritivos corrigidos, figuras que faltavam, ponto e vírgula, duas respostas possíveis) e 17 leves.
- Ao final: 42 ok e 2 leves decididos com motivo.
  - A figura da lâmina 34 ficou fora porque fica ilegível a 390 px.
  - A figura da lâmina 4 mantém as molduras azuis, que são da figura original.
- O REVISAO-AUTORAIS foi escrito card a card.

## Mudanças no pipeline (nesta sessão)
- `verificador_casos.forma_das_lacunas` deixou de reprovar negrito dentro da lacuna no v21 (contradizia o padrão aprovado em 25/11); teste novo em `nebli/tests/test_verificador_casos.py`.
- F-20261126-CLAUDE-02/03: burocracia corta sem baixar qualidade; IA local só em pré-triagem conferida (MEMORY §1).

## Pendências
- Tabs: pausados (F-20261119-CLAUDE-01).
- Cores do Drive: pendente, porque falta autorizar a API do Google Drive com a conta pessoal.
- Sync: não feito.
- Revisor Mestre F01: não rodado (consultivo, cortado pela F-20261126-CLAUDE-02).
