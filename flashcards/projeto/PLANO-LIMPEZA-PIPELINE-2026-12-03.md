# Limpeza do pipeline de deck — análise e plano (03/12, para Davi aprovar)

Davi, 03/12: “garanto que para as próximas vezes que eu rodar o pipeline, a gente corte essa burocracia desnecessária, mas faz uma análise antes pra gente planejar o que vai cortar, porque eu não quero que baixe em nada a qualidade, eu quero que na verdade suba os exemplares […] Toda vez que eu rodar skill de comentário também, eu quero que sejam incorporados novos comentários para sair melhor já o próximo deck […] extremamente completo e que vá se retroalimentando com o feedback que eu dou […] mas tá com coisa demais agora”.

Nada abaixo foi aplicado. É a proposta.

## 1. O que os números mostram

**Tempo por deck (primeiro → último arquivo da corrida):**

| Deck | Versão | Duração |
|---|---|---|
| UC01 BQ20 Enzimas I | v20 | ~2 dias (várias pistas em paralelo) |
| UC08 AN14 Inervação | v20/v21 | ~1 h |
| UC03 83 Metabolismo neoplásico | v21 | ~6 h |
| UC03 84 Radioterapia | v21 | ~4 h |
| UC03 85 Telômeros (refeita) | v21 + busca ampla | ~17 h; o complemento continua parado |
| UC03 63 Imuno vírus/fungos (refeita) | v21 + busca ampla | **~3 dias** |
| UC03 55 Prática de micologia | v21 + busca ampla | **4 dias e não instalada** (9.536 arquivos, 93 MB) |

O salto aconteceu em 26–27/11, com a busca ampla por item, o gate 13 e os registros paralelos para os gates. Antes disso, um deck levava de 4 a 8 h.

**Onde a 55 gastou** (pelo RETOMAR, pela PASSAGEM e pelos arquivos):

1. **Busca refeita 4 vezes**, 18 MB cada (`busca-anterior`, `-2`, `-3`, `-4`). A causa foi o congelamento rígido: ao corrigir um item, a foto da p. 10 que é *Malassezia* e não *Blastomyces*, a lista foi recongelada, o gate 3 passou a reprovar com "busca feita antes de congelar" e a ferramenta recusou buscar. A saída "legítima" era refazer as 135 consultas. **Corrigir um erro de conteúdo custou um dia.**
2. **Registros que repetem o que já está no spec**, só para passar em regex de gate:
   - `REVISAO-AUTORAIS.md`, com uma linha por autoral no formato `par: … MODELO … ANTI … modelo: "trecho" … semelhança: … adaptação:`, quando modelo, anti e tipo já estavam em `plan/s3_autorais.py`;
   - `busca/cobertura.tsv` escrito à mão porque "a consulta com a chave do autoral não existe";
   - `busca/ext.txt`;
   - `porque_no_card` literal;
   - `exemplares-lidos.json` com aprendizados de ≥ 50 caracteres.
   Nada disso muda o card.
3. **Regra de similaridade forçando card ruim:** SIM_PROPRIO ≥ 0,78 obrigou a entrar diabetes gestacional, testes de sífilis, paroníquia bacteriana, microfilária e leucoplasia pilosa numa aula de micologia. O gate 13 não aceita tirá-los. **Aqui a burocracia baixa a qualidade.**
4. **Leitura obrigatória inteira em cada sessão:**
   - MEMORY 38 KB + MODELOS-AUTORAL 168 KB + GUIA-4 18 KB + pipeline 27 KB ≈ **250 KB ≈ 75 mil tokens antes do primeiro card**;
   - a 55 passou por pelo menos 5 sessões, ou seja, ~375 mil tokens só de releitura.
5. **Dois revisores com entrada gigante:** `revisor-entrada.json` tem 303 KB e `revisor-mestre-entrada.json` tem 337 KB, ≈ 170 mil tokens para revisar ~50 autorais.
6. **Decisão manual de cada achado:** na 63 foram 1.736 decisões em 210 seções. A maioria é "entra" óbvio ou "nao-relacionado" óbvio.

**Por que os exemplares não sobem** (MODELOS-AUTORAL, 168 KB):

- 135 Modelos, 175 Anti, 53 linhas "Mesma família".
- A mesma dimensão está espalhada em até 7 seções criadas em datas diferentes:
  - negrito: C1, E5, F2, G3, J8, L4 e "Famílias 03/12";
  - imagem: C5, E6, F7, G6, J9, J10, L1;
  - organizador: C4, F1, G8, K3 e "Organizador 03/12".
- Cada rodada de comentários **acrescenta** uma seção (H, I, J, K, L, …) em vez de **trocar** o exemplar da dimensão pelo melhor.

Quem monta o deck lê 168 KB e não sabe qual é o melhor exemplo atual de negrito. O feedback entra, mas se dilui.

## 2. O que fica (é o que dá qualidade)

- Fontes amplas, Drive pessoal primeiro, todas as provas da UC.
- Lista do que tem que ser sabido, página a página, com o porquê de cada item de mecanismo, feita **antes** da busca.
- AnKing HY das seções do tema por padrão; busca ampla por item em AnKing e nos acervos de referência.
- Autoral filho de um Modelo elogiado do mesmo tipo, que explica e não descreve.
- Lint de forma: lacuna, negrito, sigla, tamanho, idioma, imagem legível e não repetida.
- Um revisor com evidência por lacuna (pista que sobra, alternativa excluída) e por negrito.
- Conferência final no deck vivo; instalado = plano; nada da aula sem card.

## 3. O que cortar ou simplificar

| # | Hoje | Proposta | Qualidade |
|---|---|---|---|
| C1 | Lista recongelada ⇒ busca inteira refeita | **Emenda:** corrigir item depois da busca é permitido. O item novo ou alterado ganha busca só dele, e o motivo fica registrado. O congelamento continua impedindo **tirar** item | igual; o erro de conteúdo passa a ser corrigido em vez de evitado |
| C2 | `REVISAO-AUTORAIS.md`, `cobertura.tsv`, `ext.txt`, `porque_no_card` e aprendizados ≥ 50 caracteres, para regex | Os gates leem do **spec**, onde modelo, anti, tipo e porquê já estão. Arquivo paralelo deixa de ser exigido | igual: a checagem é a mesma, a fonte é única |
| C3 | Similaridade ≥ 0,78 força "entra" | "Entra" continua sendo o padrão, mas **"fora: tema"** com uma frase é aceito e o revisor confere | **sobe**: sai o card fora do tema |
| C4 | Decisão manual de cada achado (1.736) | Só se registra o que **sai** (com motivo); o resto entra por padrão. Na faixa de dúvida (similaridade 0,68–0,78), decisão do executor | igual em cobertura; menos texto |
| C5 | Leitura inteira de 250 KB em cada sessão | Abertura da corrida: MEMORY + **Cartilha** (abaixo, ≤ 40 KB) + pipeline. Retomada: RETOMAR + Cartilha. O MODELOS integral vira acervo de consulta | **sobe**: o exemplar certo fica à vista |
| C6 | Revisor único + Revisor Mestre, 640 KB de entrada | **Um revisor**, com entrada enxuta: autorais, itens que eles cobrem e trechos de fonte citados. O Revisor Mestre fica na revisão profunda de deck entregue, onde nasceu | igual: mesmo julgamento, sem dump |
| C7 | 13 gates em 6 etapas, com várias versões convivendo (v19, v20, v21, cortes por data) | Um conjunto de gates por função, sem regra datada dentro do código; corrida antiga termina pela regra dela | igual |

Meta: deck novo em **uma sessão (4–8 h)**, como 83 e 84, com o padrão de qualidade da 63.

## 4. Subir os exemplares e fechar o ciclo do feedback

1. **Cartilha de exemplares (≤ 40 KB)**, gerada do MODELOS-AUTORAL:
   - por tipo (T1–T7), o melhor Modelo e um Anti;
   - por dimensão (lacuna, negrito/sublinhado, verso, organizador, imagem, IO/Kenhub, idioma, contexto), a regra em 2–3 linhas, o **melhor Modelo atual** com a fala de Davi e o Anti mais claro.
   O MODELOS integral fica como acervo, consultado por busca.
2. **A rodada de comentários atualiza a Cartilha no lugar.** Elogio novo melhor que o Modelo vigente **troca** o Modelo da dimensão, e o antigo vai para o acervo. Erro novo vira o Anti da dimensão se for mais claro. Uma regra nova reescreve a regra da dimensão. É proibido acrescentar seção datada; o gate da rodada confere isso e confere o tamanho.
3. **O próximo deck lê a Cartilha vigente.** Se ela mudou desde a abertura da corrida, a retomada lê só a diferença (hash registrado). É isso que faz o deck seguinte já sair melhor.
4. **Medida de qualidade por deck no relato:**
   - comentários e marcações de Davi por 100 cards nas 2 semanas seguintes (meta: cair);
   - fração de questões de prova que se reconstroem pelas frentes (piloto da UC01, ESTADO-ATUAL).

## 5. Ordem proposta

1. Cartilha + regra da rodada de comentários (itens 4.1–4.3).
2. C1, C2 e C3 (os que travaram a 55).
3. C4, C5 e C6.
4. Fechar a 55 pela via nova e medir o tempo. Depois 53 → Neuroimagem → resto do ano.
5. C7 (consolidação dos gates) depois de 2 decks pela via nova.

Cada corte com o antes arquivado em `arquivo/` com hash e testes do gate novo.
