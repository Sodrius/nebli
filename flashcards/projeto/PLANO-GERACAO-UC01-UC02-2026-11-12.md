# Plano: geração em massa dos decks da UC01 e da UC02 (12/11/2026)

Pedido de Davi (literal em FEEDBACKS, 12/11): “planeja também, depois disso, a geração em massa que faremos dos decks da uc01 e uc02”. **Roda depois da reforma do pipeline (v20)** e só quando Davi pedir (gatilho sugerido: “roda a geração da UC01 e UC02”). Vale o v20 inteiro: fontes amplas decidem o que entra + AnKing primeiro; autoral filho de Modelo elogiado; um revisor; métricas de não regressão.

## O tamanho

- **UC01: 41 aulas** (P1 18 · P2 10 · P3 13): Bioquímica 19, Fisiologia de membranas 9, Biologia Celular 8, Biologia Molecular 5. Bioquímica 01 Reações químicas **fora** (Davi). Ficam 40.
- **UC02: 30 aulas** (P1 7 · P2 9 · P3 14): Histologia 11, Anatomia 6, Bioquímica 6, Biologia Molecular 3, Embriologia 3, Biologia Celular 1, Imunologia 1. Provas na pasta vão até P4 (conferir se há aulas depois do calendário).
- **Nada das duas existe hoje no Anki.** Total ≈ 70 decks novos.
- **Fontes já localizadas:** Drive pessoal (UC01: slides + “Etapas 1 a 3” por aula; UC02: 24 pastas de aula + materiais complementares), turma (slides, listas de exercícios I–V, bibliografia: Lehninger, Marzzoco, Stryer, Liao, Berne & Levy), `Não compartilhar/Provas` (UC01 P1–P3 com 26 arquivos, incluindo resumos de veteranos P1–P3; UC02 P1–P4), banco de questões classificado por aula (310 da UC1, 65 da UC2).

## Etapa A — Preparo em lote (uma vez por UC, sem tocar no Anki)

1. **Fontes da UC inteira de uma vez** (`nebli.fontes --uc UC01`): baixar e extrair todo o Drive pessoal, turma e provas da UC; OCR uma vez das provas escaneadas; guardar em cache comum da UC; cada aula aponta para o seu recorte (slides da aula, páginas da lista de exercícios, questões do banco com `aula: <slug>`, seção do resumo de veterano, capítulo do livro). Evita repetir download e OCR 70 vezes.
2. **Mapa aula × fonte:** cruzar o calendário (`banco/aulas_uc0N.yml`) com as pastas do Drive. Sai a lista de aulas sem lâmina (ex.: UC02 “Funções de depuração”, “Interação epitélio-conjuntivo: metástase”, “Distúrbios da imunidade”, “Identificação de bactérias”), que segue a regra de aula sem lâmina (transcrição/material) ou vira pergunta a Davi.
3. **Mapa de fronteiras com decks vivos:** o que já tem card em UC03 (recombinação, imuno, ação hormonal), UC08 (histologia e embriologia do digestório, fisiologia), UC07 (tecido nervoso), UC19 (inibição enzimática) entra por associação (`sh()`), sem duplicar; o que a UC01/UC02 ensina como base fica nela.

## Etapa B — Geração

- **Ordem:** UC01 P1 → P2 → P3, depois UC02 P1 → P2 → P3 (→ P4), cada prova na ordem do calendário.
- **Pistas paralelas por matéria** (até 3 conversas ao mesmo tempo, cada uma dona de uma matéria, sem disputar aula): por exemplo Bioquímica · Fisiologia + Biologia Celular · Biologia Molecular. Escrita no Anki serializada pelo lock de `nebli.decks.escrita()`; reivindicação por aula no ESTADO-ATUAL.
- **Cada aula = v20 inteiro** (fontes → lista → montar com AnKing primeiro → revisor → instalar). Conversa nova a cada ~3 decks ou quando o contexto encher, com passagem pelo ESTADO-ATUAL.
- **Árvore:** `NEBLI::UC01::P1::<Matéria>::<NN Aula>` (NN do calendário). Pacote da UC e sync ao fim de cada prova; commit por deck.

## Etapa C — O que muda por matéria (dentro do v20)

- **Bioquímica / Biologia Molecular:** mecanismo e regulação; gráficos (Michaelis-Menten, saturação da Hb, curvas de titulação) sempre com a figura real; integração básico-clínica = exemplo (GUIA-4), um card por doença, com o princípio que ilustra.
- **Fisiologia de membranas:** equações (Nernst, Goldman, Fick) cobradas como conceito e proporcionalidade, sem conta no papel; curvas de potencial com figura.
- **Biologia Celular:** organelas e técnicas com micrografia real; processo antes do nome.
- **UC02 Histologia:** “como as provas: muita lâmina para reconhecer + toda a teoria” → cards de reconhecer lâmina (imagem da apostila de lâminas, Histology Guide, AnKing Histology) + teoria do tecido.
- **UC02 Anatomia:** frente em português, verso em inglês; Kenhub IO primeiro; padrão do deck de anatomia que Davi elegeu referência (UC08 AN11).
- **UC02 Embriologia:** padrão do deck referência UC08-BC10 (cadeia causal, figura do Langman).

## Etapa D — Qualidade em massa, sem baixar

- Métricas de não regressão do v20 em todo deck (lâminas, provas, exercícios e itens com card; figura em todo conceito visual; verso curto); abaixo do mínimo, o deck não instala.
- **Painel por prova:** ao fechar cada prova, uma tabela com as métricas de todos os decks dela, comparada aos exemplares de deck; deck abaixo é refeito antes de abrir a prova seguinte.
- **Aprendizado contínuo:** comentários de Davi nos primeiros decks de cada matéria entram no MODELOS-AUTORAL antes do próximo deck daquela matéria (sem parar a fila).

## Decisões de Davi (12/11, F-20261112-CLAUDE-05)

- **Agora só a UC01, inteira**, P1 → P2 → P3 na ordem do cronograma do Drive (`UC01/cronograma_uc01_2026.png`, igual a `banco/aulas_uc01.yml`). A UC02 fica para depois, pelo calendário novo (a P4 foi cancelada).
- **3 conversas em paralelo**, uma por pista de matéria (Bioquímica · Fisiologia + Biologia Celular · Biologia Molecular).
- **Decks entram suspensos** (aula antiga).
- **Integração básico-clínica fica fora.** Nas aulas mistas entra só a parte de conteúdo: 03 Lipídeos (sem SDR), 06 Proteínas II (sem agregação), 16 Gliconeogênese (sem G6Pase), 18 Transporte de elétrons II (sem coenzima Q10).
- **Aula sem lâmina não é feita** (slide procurado no Drive pessoal e no da turma; sem slide, a aula sai da fila e entra na lista do relato).
- Bioquímica 01 Reações químicas: fora.
- Suposição até Davi dizer outra coisa: aulas práticas (12 Laboratório de cinética enzimática, 19 Simulação da função mitocondrial) seguem a regra do slide — com lâmina entram, sem lâmina não.

## Dúvidas (respondidas acima)

1. Ordem: UC01 inteira e depois UC02, ou intercalar por prova (UC01 P1, UC02 P1, …)?
2. Até 3 conversas em paralelo, uma por matéria, está ok?
3. Os decks novos entram **suspensos** (regra de aula antiga) ou **disponíveis**?
4. Aulas de integração básico-clínica (SDR, agregação de proteínas, deficiência de G6Pase, de citocromo), práticas/laboratório (cinética, simulação mitocondrial) e aulas multimídia: deck próprio, dentro da aula-mãe, ou fora?
5. Aulas sem lâmina no Drive: seguir com transcrição/material ou pular?
6. UC02 tem provas de P4: há aulas da P4 que não estão no calendário?
