# UC19 Farmacologia — fontes prontas para os decks (12/11/2026)

Plano: [PLANO-FARMACO-2026-11-12](../../flashcards/projeto/PLANO-FARMACO-2026-11-12.md). Arquivos conferidos contra o inventário do Drive (`../farmaco-pipeline-2026-11-11/drive-inventario.json`) por tamanho e contra o Drive pessoal (`Mon Drive/MEGA DRIVE/Medicina/Material de estudo/A - Primeiro ano (2026)/UC19`, mesmos arquivos; `Não compartilhar/Provas/UC19` vazia; sem pasta da aula 04); SHA256, páginas, OCR e origem em `manifesto-fontes.json`. **Nada aqui foi lido para deck ainda (`lido_integralmente: false`): a E1 de cada aula lê de verdade.**

Cada PDF tem `<nome>.txt` (texto por página; página só-imagem com `[OCR]` do tesseract por+eng: conferir na imagem antes de citar) e `<nome>-paginas/pNNN.png` (todas as páginas, para ver figuras e recortar curvas). Os pptx do De Nucci têm `.txt` por lâmina, `-midia/` (imagens embutidas) e PDF convertido sem janela (LibreOffice headless) em `02-farmacocinetica-i/pdf-convertido/` com páginas em `-paginas/`. As curvas desses pptx são formas vetoriais: usar as páginas renderizadas.

## Por aula (turma B; avaliação 30/11)

| Aula | Data | Fontes do professor | Questões/objetivos (`questoes/provas-uc19-<aula>.txt`) | Atenção |
|---|---|---|---|---|
| 01 Introdução e mecanismos | 05/10 | slides 69 p. (6 OCR), resumo da aula 8 p. | 61 (40 orientadoras FD, 9 objetivos FD, exemplos Emer/Stephen, Banco) | o fim dos slides já trata agonismo/antagonismo: dividir com a 04 na E2 |
| 02 Farmacocinética I | 19/10 | pptx bolus EV (76 lâm.; PDF 74, 2 ocultas), Clearance I (64), Clearance II (46) | 174 (40 orientadoras FC1 com gabarito, objetivos FC de distribuição/excreção/cinética, Banco) | Clearance II também está na pasta da 03 (PDF + questões): decidir na E2 onde mora, sem duplicar |
| 03 Farmacocinética II | 26/10 | via oral 46 p., tipos de medicamentos 61 p., Clearance II PDF 46 p. | 97 (20 tipos/oral com gabarito, 10 Clearance II com gabarito, objetivos de membrana/pH/absorção, Banco) | muitas lâminas só-imagem (via oral 10, tipos 23): ler as PNG |
| 04 Farmacodinâmica, agonistas e antagonistas | 09/11 | **nenhum slide do professor** (pasta do Drive vazia) | 13 | aula sem lâminas → `percurso-aula.md` (pipeline E1.1). O “Farmacodinâmica - slides (prova 1)” do Drive **não** é slide: é o compilado do NEBLI |
| 05 Farmacocinética III | 16/11 | desenvolvimento 52 p. (33 OCR), outras vias 58 p. (26 OCR), ensaios clínicos 64 p. (43 OCR) | 14 | quase tudo imagem: ler as PNG; arquivos são da turma A (03/11) |
| 06 Farmacocinética IV | 23/11 | tirosina quinase 28 p., farmacoeconomia 23 p. (22 OCR), anticorpos monoclonais 47 p. | 1 | quase sem questão nos bancos: cobertura vem dos slides + Step |
| 07 Extra mecanismos | — | todas as aulas + AnKing | — | destino único de mecanismo específico (plano) |

`00-outros/`: apostila guia de farmacocinética (Taba, 21 p.), objetivos cognitivos e exemplos de questões, banco “Todas as questões” (91 p.), ementa, cronograma, De Nucci cap. 1, história dos fármacos/Nobel (= “Material Complementar I - Bibliografia da Aula” da pasta da turma).

**`00-outros/derivados-NAO-SAO-LAMINAS/`** — compilados pelo próprio NEBLI e subidos ao Drive: “slides (prova 1/2/3)” = excertos do deck-prova antigo; “Farmacocinética I - slides” = despejo de texto dos pptx sem figuras; “Farmacocinética II - slides” = junção via oral + tipos + Clearance II (153 = 46 + 61 + 46). O gate `uc19_farmaco` recusa qualquer um deles em `fontes/` de uma corrida.

## Apostila do Taba × aulas oficiais (provisório, confirmar na E2)

A apostila segue a ordem de veteranos: Aula 1 (vias, tipos, equivalência/bioequivalência) → oficiais 03 e 05; Aula 2 (biodisponibilidade, absorção, distribuição, Vd e t½, depuração) → 02 e 03; Aula 3 (EV: Ke, Css, MRT) → 02; Aula 4 (clearance e extração, biotransformação, rim) → 02/03 (onde ficar a Clearance II); Aula 5 (exercícios e gabaritos) → itens de questão da aula correspondente.

## Questões e objetivos (`questoes/`)

`catalogo-questoes-uc19.json`: 360 itens com texto inteiro, página, gabarito quando o arquivo traz (112; nas listas de grupo do Banco muitas não têm gabarito, e as “lembradas por veteranos” das p. 38–42 trazem a resposta resumida) e `aula_provisoria` (palavras do enunciado + 29 atribuídas lendo). Na E1: copiar o arquivo da aula para `<corrida>/fontes/provas-uc19.txt`, pôr `"uc19_aula": "<aula>"` no `fontes-decl.json` e mover o que for de outra aula em `questoes-movidas.json` (destino + motivo). A matriz de fontes então exige card ou motivo para cada item; questão sem gabarito no arquivo é resolvida pela fonte da aula e registrada na matriz.

## Bibliografia e canais já extraídos (reaproveitar na E1)

Rang & Dale 7ª e Goodman & Gilman 12ª em `~/Downloads`; capítulos já em texto: `../deck-aula-uc19-fa01-introducao-2026-10-11/fontes/rang-cap2.txt`, `../deck-prova-uc19-2-farmacocinetica-2026-10-30/livros/rang-cap8-9.txt`. Ninja Nerd farmacodinâmica/farmacocinética (absorção, distribuição, clearance) em `canais/` das corridas antigas. Busca AnKing antiga em `busca/` das corridas `deck-prova-uc19-*` (refazer a E4 pelo pipeline; serve só de ponto de partida).

## Acervo antigo (`acervo-antigo-uc19/`)

A árvore UC19 inteira (441 notas, 545 cards: decks-aula 01–03 e deck-prova 1–3) foi **apagada da coleção entre 08/11 13h10 e 09/11 16h25**, sem recibo de executor. `acervo-uc19-2026-11-08.json` é o retrato do backup automático do Anki de 08/11 13h10: campos, tags, deck, cards, agendamento e revlog (117 cards estudados, 550 revisões, nenhum comentário de Davi). Serve para reaproveitar texto de autorais bons e saber o que Davi já estudou. Os IDs não existem mais na coleção. Restaurar histórico só com decisão de Davi. `recibo-limpeza-tags-2026-11-12.json`: etiquetas UC19 removidas de 11 notas compartilhadas da UC03/UC08 (cards intactos).
