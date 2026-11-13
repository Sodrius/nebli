# Farmacologia UC19 — plano vigente e prompt

Decisão de Davi em11–12/11/2026. Substitui o plano de29/10 organizado em três lotes de assuntos. Este pedido prepara o prompt; a execução dos decks começa quando Davi pedir. Add-on e mudanças de pipeline são para aplicar agora.

## Fontes conferidas

Drive consultado em11/11: [UC19](https://drive.google.com/drive/folders/1wDDJsoTL-t6S4tihmcaN9yj-hq71wzij). Inventário completo observado em `arquivos-trabalho/farmaco-pipeline-2026-11-11/drive-inventario.json`; texto da apostila e cronograma na mesma pasta. Classroom dispensado por Davi após constatar login ausente. A consulta de inventário não equivale a leitura integral de todos os slides.

- 01 Introdução e mecanismos: slides, resumo e questões de farmacodinâmica.
- 02 Farmacocinética I: bolus endovenoso, Clearance I/II e questões.
- 03 Farmacocinética II: via oral, tipos de medicamentos, Clearance II, slides e dois roteiros de questões com gabarito.
- 04 Farmacodinâmica — agonistas e antagonistas: pasta vazia e **sem slide do professor**. `Farmacodinâmica - slides (prova 1).pdf` de Outros é o compilado de excertos que o próprio NEBLI fez para o deck-prova antigo, não lâmina (conferido em 12/11). Aula sem lâminas: `percurso-aula.md` (pipeline E1.1) com a parte de agonismo/antagonismo dos slides da 01, objetivos, questões e Rang.
- 05 Farmacocinética III: desenvolvimento de medicamentos, outras vias, ensaios clínicos e questões. Os arquivos da turma A já existem antes da data da turma B.
- 06 Farmacocinética IV: tirosina quinase, farmacoeconomia e anticorpos monoclonais, enviados em10/11. Os títulos de pasta não bastam para presumir o conteúdo de cada aula.
- Outros: apostila de João Taba, objetivos cognitivos e exemplos oficiais, banco `Todas as questões`, De Nucci cap.1, história dos fármacos, ementa, cronograma e três conjuntos de slides de prova.

O cronograma da turma B traz05/10,19/10,26/10,09/11,16/11 e23/11; avaliação30/11. Conferir mudanças antes de executar.

**Fontes prontas (12/11, Claude):** `arquivos-trabalho/uc19-farmaco-fontes-2026-11-12/` (ler `INDICE.md`): todos os arquivos do Drive por aula com SHA256, texto, OCR das lâminas-imagem e páginas em PNG; pptx do De Nucci convertidos para PDF; compilados do NEBLI isolados em `00-outros/derivados-NAO-SAO-LAMINAS/`; 360 questões e objetivos com texto inteiro, gabarito quando existe e aula provisória em `questoes/`; retrato do acervo UC19 apagado em 08–09/11. Na E1, copiar `questoes/provas-uc19-<aula>.txt` para `<corrida>/fontes/provas-uc19.txt` e declarar `uc19_aula` no `fontes-decl.json`.

**Gate duro `nebli/uc19_farmaco.py` (12/11, testes em `nebli/tests/test_uc19_farmaco.py`):** recusa compilado do NEBLI em `fontes/`; exige toda questão/objetivo da aula em `fontes/provas-uc19.txt` (ou movido com destino e motivo em `questoes-movidas.json`), para a `matriz_fontes` cobrar card ou motivo de cada um; reprova resposta de cloze com número de 3+ algarismos (conta de papel), aceitando 0,693 e frações de meia-vida, com exceção justificada em `contas-excecoes.json`. Formatação, cobertura por lâmina, matriz de fontes, profundidade e revisor continuam pelos gates gerais do pipeline.

## Organização

Um deck por aula oficial, na ordem do cronograma, e um extra `07 Principais fármacos — mecanismos de ação`. A progressão interna da farmacocinética acompanha a apostila: vias e tipos → biodisponibilidade/absorção/distribuição → Vd/meia-vida/depuração → administração EV, Ke, Css e MRT → extração, biotransformação e eliminação renal. A tabela de correspondência aula oficial × capítulo da apostila é construída em E2 lendo as fontes, sem presumir correspondência pelos números. Farmacodinâmica segue seus objetivos e slides e se conecta à cinética por poucos cards-ponte quando necessário.

O extra reúne os mecanismos específicos, agrupados por alvo/processo: receptores, canais, enzimas, transportadores, síntese de componentes e mecanismos físico-químicos. A lista final vem da interseção entre fármacos importantes da UC, exemplos indispensáveis para compreender os princípios e AnKing Step1 relevante. Nenhuma lista extensa de classes clínicas é autorizada por mera existência no acervo. Cada inclusão registra alvo, ação, consequência e motivo. Aulas teóricas podem usar um nome como exemplo no Extra; cards recorrentes de mecanismo específico têm um único destino no extra e são associados quando preciso.

## Critérios

- AnKing primeiro, depois outros acervos; autorais poucos e apenas para lacunas provadas ou organizadores/fio da aula. Buscar nos três caminhos e todos os acervos. Buscar o HY1–3 diretamente relacionado aos princípios, sem transformar o extra numa farmacologia clínica completa.
- Teoria que permita prever efeitos e raciocinar na prática: mudança de concentração, depuração, dose/intervalo, interação, agonismo e antagonismo. Mecanismo antes de nomes; indicação clínica só quando explica a consequência estudada.
- Contas apenas mentais ou conceituais. Recuperar fórmula, unidades, proporcionalidade e previsão; escolher números simples. Exemplos: meia-vida de4h → fração após8h; dobrar clearance com infusão fixa → Css pela metade; F=50% → dose oral equivalente ao dobro da IV, sob hipóteses explícitas. Nunca exercício que peça logaritmo, aritmética extensa ou papel; uma questão longa da fonte gera cards dos conceitos necessários.
- Fórmulas relevantes são selecionadas pelas fontes: Vd=Dose/C0, CL=taxa de eliminação/C, t½≈0,693·Vd/CL, Css=taxa de infusão/CL, dose de ataque=C-alvo·Vd/F, taxa de manutenção=C-alvo·CL/F. Especificar via e modelo linear quando usados; não confundir dose por tomada com taxa. Ke, AUC, MRT e pKa entram no recorte em que forem ensinados, com entendimento e contas simples.
- **Provas e questões direcionam** (F-20261113-CLAUDE-07): cada questão com gabarito se resolve pela frente dos cards; questão de conta simples ganha card com o raciocínio (ex.: mesma ASC com o dobro da dose oral → F = 50%), sem virar deck de cálculo.
- Cobertura cruzada de cada relação da aula, capítulo, objetivo e questão com gabarito. Extras e Tabs explicam, mas não substituem recuperação dos alvos centrais. Conferir figura real de curvas e gráficos, legível no celular.
- Inglês nos cards, salvo anatomia em português, conforme comentário novo de Davi. Preservar originais, cópias estudadas, histórico, comentários e suspensões. A árvore UC19 antiga (decks-aula 01–03 + deck-prova 1–3) não existe mais na coleção desde 08–09/11; o retrato dela (texto, tags, revlog) está em `uc19-farmaco-fontes-2026-11-12/acervo-antigo-uc19/` para reaproveitar texto bom e saber o que já foi estudado; restaurar IDs/histórico só se Davi pedir.
- Cada criação/refação termina com `RELATORIO-ANKING.md` e JSON, antes/depois e motivo específico de toda alteração de conteúdo, inclusive tradução e Extra. Distinguir reescrita, ajuste de lacunas, complemento e limpeza. Sem alterações deve ser declarado; compartilhados também precisam ser auditados.
- Contagem dos títulos por cards distintos: mesma origem e ordinal contam uma vez no ramo; irmãos de ordinal diferente continuam distintos. Duplicidade semântica entre fontes diferentes exige curadoria, nunca fusão automática por palavra parecida.
- Deck-prova reúne o conjunto uma única vez: novos em ordem aleatória; revisões por vencimento crescente e sorteio no mesmo dia, preservando o padrão NEBLI, FSRS e suspensões. A ordem pedagógica dos decks-aula continua no plano.
- Etimologia é uma rotina separada: exatamente2 novos/dia, os primeiros dois novos da fila NEBLI. Não é uma obrigação de associar etimologia a cada aula.

## Prompt para usar no chat

Vamos executar a farmacologia UC19 conforme `flashcards/projeto/PLANO-FARMACO-2026-11-12.md`, MEMORY e pipeline E0–E8 vigente. Confira novamente o Drive da UC19; o Classroom foi dispensado. Faça um deck por aula oficial e um único deck extra com os principais fármacos cujo mecanismo preciso conhecer. Preserve e aproveite o que já estudei, com os mesmos IDs e histórico.

Quero aprender a teoria profundamente e conseguir usá-la para raciocinar na prática. Siga uma progressão parecida com a apostila, relacionando seus capítulos às aulas, e acrescente AnKing Step1/HY relevante aos mesmos princípios. O deck deve ser principalmente AnKing, com poucos autorais excelentes, só para lacunas provadas ou organizadores necessários, inspirados em exemplares aprovados do mesmo tipo de informação. Leia os quatro guias completos e registre a comparação concreta de cada autoral com o exemplar escolhido.

Cubra slides, fala disponível, apostila, objetivos, questões com gabarito, resumos e bibliografia numa matriz única. Não transforme exemplos em fichas clínicas. Mantenha nas aulas os princípios de farmacodinâmica/farmacocinética; concentre mecanismos específicos no extra, organizados por alvo e consequência, sem repetir o mesmo card entre aulas.

Inclua fórmulas, unidades, proporcionalidade e pequenas contas que se fazem de cabeça e ajudam a compreender. Nada de precisar parar e calcular no papel. Use curvas reais e questões de previsão de efeito, além de recuperação de nomes e fórmulas.

Entregue cada aula completa pelo pipeline, antes da próxima, com auditoria de cobertura nos dois sentidos, revisão independente autorizada e exemplares conferidos. Cards em inglês, exceto anatomia em português. Sem Tabs até pedido específico. Ao terminar cada deck, relate os cards únicos e entregue o relatório AnKing com tudo que foi reescrito, antes/depois e porquê. Para estudar a prova inteira, novos aleatórios e revisões no padrão NEBLI de mais vencidos primeiro com sorteio no mesmo dia. Não altere a rotina de Etimologia:2 novos/dia, como os primeiros dois novos.
