# Plano de reforma: pipeline simples, gates funcionais, menos tokens, limpeza reversível, add-on (12/11/2026)

**Princípio (Davi):** “simplificar o pipeline é deixá-lo mais simples e direcionado para o objetivo: gerar o deck como já especifiquei, não ficar cumprindo metazinha.” Vale para **toda conversa** (Claude e Codex). Pedidos literais em FEEDBACKS F-20261112-CLAUDE-01 a 04. Estado: **APROVADO por Davi em 12/11 (“ótimo, vale para tudo”)**; execução **só quando Davi pedir** (“roda a simplificação de pipeline”); até lá as outras conversas seguem normalmente com os padrões de qualidade. **Sem piloto** (“garante que funciona direto”): cada gate com teste e o fluxo inteiro testado de ponta a ponta numa corrida temporária antes de liberar. **O que tem de ser simples é cada pedido de deck** (“faz a aula X” → 5 passos, sem formulário). Respostas já dadas: projeção com janela 30/60/90 dias trocável; Claude faz o add-on; ordem = reforma inteira e depois UC01; limpeza como proposta.

Já aplicado hoje (v19, fica): leitura sem atalho; `MODELOS-AUTORAL.md` (análise cruzada dos 967 comentários + 56 modelos elogiados em 7 tipos + 69 anti); autoral filho de modelo (`modelos_citados`); lista do que cobrir congelada na E3 (`lista_congelada_cumprida`).

## Etapa 0 — Rede de segurança
- Commit só dos arquivos do Claude + `git tag pre-reforma-2026-11-12`.
- ESTADO-ATUAL: “Reforma em curso; ninguém altera pipeline, gates, MEMORY, guias nem move arquivos até o fim” (só durante a execução).
- Desfazer: `git checkout pre-reforma-2026-11-12 -- <caminhos>` (documentos/código) + `python3 -m nebli.limpeza restaurar` (corridas).

## Etapa 1 — Limpeza do repositório (reversível)
- **Documentos** (`git mv` para `arquivo/2026-11-12-reforma/` + `SHA256.txt`): 7 `PROMPT-CODEX-TABS-*`, `PROMPT-CLAUDE-COMPLETUDE-*`, `CORRECOES-COMENTADAS-*`, `LISTA-2026-10-23`, `analises-feedback-*.json`, planos superados (AJUSTE-DECKS, ANKING-PRIMEIRO, CONTINUACAO-DECKS, CUSTO-EFETIVIDADE, QUALIDADE, GERACAO-ANO, KENHUB, UC07-KENHUB, UC07-NEUROANATOMIA-COMPLETA, REFERENCIA-EXTERNA-KENHUB, ARQUITETURA-KENHUB-MASSIVA, DECK-PROVA-UC19, UC07-E-FARMACO, CARDS-TABS, MEGA-ADDON, NEBLI-MOBILE), propostas decididas (AUDITORIA-COBERTURA, ECONOMIA-TOKENS, UC07-COBERTURA), CALIBRACAO-DECK-100-PERGUNTAS, CALIBRACAO-CASOS, PESQUISA-*, RELATORIO-UC07, HISTORICO; raiz: `EXEMPLARES.md`, `ANTI-EXEMPLARES.md`, `ERROS.md`, `--help`; `GUIA-EXPLICACOES-TAB.md` → `config/`.
- **Ficam em `flashcards/projeto`:** FEEDBACKS, MODELOS-AUTORAL, GUIA-4, EXECUCAO-DECK-AULA, ACERVOS-REFERENCIA, REVISAO-POS-PROVA, PLANO-FARMACO-2026-11-12, PLANO-UC07-POR-AULA, UC07-PAINEL, PREPARO-UC08 (corrida ativa), comentarios-cards.jsonl, CASOS-QUE-DERAM-CERTO.json, exemplares_analise.py, este plano. GUIA-1/2/3 e GUIA_CARDS continuam gerados pela rodada de comentários como histórico (fora da leitura obrigatória).
- **Corridas** (`arquivos-trabalho/`, 32 GB, 644 pastas): só as substituídas por versão nova da mesma aula e as abandonadas → `.tar.gz` em `arquivo/corridas/` com manifesto (caminho, tamanho, sha256); original removido só depois de conferir o pacote. Nunca: corrida cujo `receipt.json` é a referência do deck vivo, corrida reivindicada, pastas de comentários/Tabs do Codex.
- Script `nebli/limpeza.py`: `planejar` (lista) → `aplicar` → `restaurar`.

## Etapa 2 — Regras curtas (o que toda conversa lê)
- **Leitura obrigatória v20, inteira, sem atalho:** `MODELOS-AUTORAL.md` (cards; GUIA-1 incorporado) + `GUIA-4-AULA.md` (deck) + `MEMORY.md` curta + `EXECUCAO-DECK-AULA.md` curto ≈ 110 KB (hoje ~500 KB). Rubrica do revisor e calibração vão para o contexto do agente revisor.
- **MEMORY ≤ 20 KB:** só o que Davi quer e não está nos outros três (como trabalhar, escopo/ciclo básico, fontes, AnKing-first, cores, Anki/escrita, entrega). A atual vai para o arquivo.
- **ESTADO-ATUAL ≤ 8 KB:** Retomar aqui (1 linha por frente), Quem está com o quê (vigente), Fila, Perguntas abertas. Histórico arquivado.
- **CLAUDE.md, AGENTS.md (Codex) e `.claude/commands/deck-aula.md`** apontam só para esses quatro arquivos e para o pipeline v20.

## Etapa 3 — Pipeline v20: 5 passos, 9 arquivos por corrida

**As fontes decidem o que entra (Davi: “tem que ser bem ampla nas fontes, elas indicam realmente o que deve entrar, além de puxar os ankings”).** O deck = (a) tudo o que as fontes da aula ensinam ou cobram — lâminas, fala do professor, provas antigas com gabarito, exercícios/listas, apostilas e resumos de veteranos, monitoria, material extra, bibliografia indicada, vídeo de canal de Davi —, cada ponto virando item da lista e card; **mais** (b) o AnKing que serve a um item específico da aula (mecanismo, processo, estrutura que a aula ensina); HY sozinho ou clínica sem item da aula não entram. Nada entra só porque “parece importante” sem fonte; nada que uma fonte cobra fica de fora sem ser de outra aula.
1. **Abrir:** reivindicar; ler os quatro arquivos; `nebli.leitura registrar` (hash + aprendizados próprios).
2. **Fontes, amplas** (`python3 -m nebli.fontes <corrida> "<UC>/<componente>/<aula>"`): abre o Google Drive escondido se fechado; lista e extrai **Drive pessoal primeiro** (pasta da aula, pastas da UC, `Outros/`, apostilas/resumos de veteranos, `Não compartilhar/Provas/<UC>`), depois turma (pasta da aula, Material de Estudos, bibliografia) e banco de questões da aula; OCR em PDF de imagem. `fontes.json`: cada arquivo lido (texto em `fontes/`) ou descartado com motivo; referência da aula declarada (se não souber, perguntar).
3. **Lista do que tem que ser sabido** (`lista.json`, antes da busca, congelada): o que a aula ensina, onde se encaixa, o que lembrar; blocos com papel (princípio/exemplo); uma linha por lâmina, página da fala, questão de prova com gabarito, questão de exercício, ponto da apostila/resumo e ponto do livro, cada uma com `saber` (relação a lembrar) e `tipo` (T1–T7). Substitui compreensão, mapa, matriz, motivações, escopo, inventário e tipos.
4. **Montar, AnKing primeiro:** busca item a item (seções de recurso, palavra-chave, significado, decks NEBLI vivos); `spec.py` com cada card apontando os itens que recupera; autoral só onde a busca do item não achou nada, filho de um Modelo do seu tipo. Build mostra só falhas.
5. **Revisar uma vez e instalar:** um agente revisor (Sonnet), uma passada, com lista + fontes + plano + MODELOS-AUTORAL: completude (item sem card, card raso, o que um examinador ainda pediria) e qualidade (Partes A–C), com texto corrigido pronto; corrigir; instalar numa janela; ler o vivo; relato curto; ESTADO-ATUAL; commit.

Arquivos: `fontes.json`, `fontes/`, `lista.json`, `busca/`, `spec.py`, `plan.json`, `revisao.json`, `receipt.json`, `RELATORIO.md`.

## AnKing a serviço da aula (F-20261112-CLAUDE-06, decidido por Davi: “o anking tem que servir para algo específico da aula, de verdade”)

Análise de 12/11 (4.043 cards da UC03): ~19% dos AnKing são clínicos (tratamento, fármaco, epidemiologia, diagnóstico) contra 8% dos autorais; aulas de processo com 20–39% de clínica (micoses, edema, hipersensibilidade, acúmulos), enquanto faltam processos da aula. Causas: regra “HY 1–3 todo das seções”, gate que obriga motivo para excluir (incluir é o caminho fácil), contador de clínica autodeclarado e teto de autoral segurando o processo que o AnKing não cobre.

1. **A unidade de seleção é o item da aula, não a seção do AnKing.** Todo card AnKing aponta o item da lista (processo, mecanismo, estrutura, fato que a aula ensina) que ele faz lembrar; sem item, não entra, seja HY 1, 2 ou 3. A seção do recurso serve só para achar candidatos. Substitui “HY 1–3 todo” e “todo AnKing das seções decidido”.
2. **Clínica fica fora por padrão.** Tratamento, fármaco, epidemiologia, diagnóstico e conduta só entram quando a aula ou a prova ensina aquela doença, um card por condição.
3. **Detector automático de clínica** na frente de cada card (sem autodeclaração), alvo ≤ 5% em aula de processo; os cards marcados vão para o revisor julgar.
4. **A métrica principal é “processos da aula com card”.** Autoral de processo fica liberado quando o AnKing não cobre; o teto de autoral nunca corta processo da aula.
5. **Decks já feitos:** na revisão geral (partindo do deck vivo), lista do AnKing clínico sem item da aula para Davi aprovar a suspensão (ex.: ~60 notas nas micoses).

Gates afetados: 4 (lista cumprida), 5 (AnKing serve a um item da lista) e 10 (exemplo ≤ princípio e clínica ≤ 5% medida automaticamente).

## Etapa 4 — 12 gates funcionais (com testes)
1. leitura nesta conversa; 2. fontes amplas (Drive pessoal, provas, exercícios, apostilas/resumos, bibliografia e turma procurados; todo arquivo encontrado lido ou descartado com motivo; fonte lida sem nenhum item na lista reprova); 3. lista completa e congelada antes da busca; 4. lista cumprida (todo item com card que recupera; prova/exercício só sai por “outra aula”); 5. AnKing primeiro (seções do assunto decididas; autoral com busca vazia registrada); 6. autoral filho de modelo; 7. forma (lacuna ≤ 3 palavras, sem inicial, sem negrito no cloze nem linha inteira, sigla com nome, sem “;”, verso ≤ 51 palavras sem travessão, contexto/embrio na frente); 8. imagem (visual com figura real, responsiva, sem fonte embaixo, legível a 390 px); 9. sem duplicata; 10. exemplo ≤ princípio; 11. revisão única ligada ao hash do plano, pendências resolvidas; 12. instalado = plano (readback).
Saem do caminho novo: passo_a_passo, escopo/história/conexão, revisão por tamanho de texto, fidelidade por nota ≥ 80 caracteres, motivações, mapa de profundidade, tipos.tsv, qualidade autojulgada, imagens_vistas, rodadas múltiplas de revisor/verificador/formatação. Gates antigos ficam só para corridas v4–v19.

## Etapa 5 — Add-on: estatísticas e projeção pelo uso real (Claude)
- **Projeção:** ritmo de novos e de revisões tirado do histórico real (janela 30/60/90 dias, trocável na tela); intervalos observados; supõe que Davi continua revisando tudo todo dia como já faz. Mostra **revisões por dia** nos próximos 30/90/365 dias: média, pico, quando estabiliza. Sem meta digitada, sem curva acumulada.
- **Visual:** mesmo cartão, fonte, cores e eixos dos gráficos nativos das Estatísticas; tooltip ao passar o mouse em cada barra (data, revisões previstas, novos do dia).
- Testado com a coleção real sem gravar nada; conferido na janela de Estatísticas.

## Etapa 6 — Validação e UC01
- Sem piloto: testes de cada gate + teste de ponta a ponta do fluxo v20 numa corrida temporária (fixtures), antes de liberar.
- UC01 em sequência pelo v20: Fisiologia 01 Compartimentos e homeostase → … (Bioquímica 01 fora).

## Dúvidas para Davi aprovar
1. Os 12 gates bastam, ou falta travar algum erro?
2. MEMORY curta: reescrever cortando o que já está no MODELOS-AUTORAL, GUIA-4 e pipeline (a atual fica arquivada)?
3. O pipeline v20 vale também para o Codex (AGENTS.md reescrito)?
4. Regeneração geral dos Tabs que o Codex começou e parou sem auditar: fica com ele quando voltar, ou eu concluo?
5. Corridas antigas: remover o original depois de conferido o pacote (restaurável), ou manter os dois até você confirmar?

## Como rodar (gatilho)

Davi diz **“roda a simplificação de pipeline”** (em qualquer conversa). O executor:
1. Confere quem está rodando (`ListAgents`; Codex pelo ESTADO-ATUAL), avisa as conversas ativas que a reforma começou (não mexer em gates/pipeline/guias nem mover arquivos até o fim) e incorpora o que tiverem registrado no ESTADO-ATUAL. Nenhuma escrita no Anki durante a reforma.
2. Lê este plano inteiro e o MODELOS-AUTORAL.md.
3. Executa as Etapas 0 → 5 nesta ordem, sem pedir nada no meio; ao fim de cada etapa roda os testes (`/usr/bin/python3 -m unittest nebli.tests.test_gates nebli.tests.test_pipeline_v20`) e só segue com tudo verde. Falha que não se resolve → desfaz a etapa (rede de segurança) e relata.
4. Etapa 6: teste de ponta a ponta do fluxo v20 numa corrida temporária com fontes de verdade de uma aula já entregue (65 Reparo tecidual v4, exemplar de Davi), **sem instalar**: o plano v20 gerado tem de cobrir tudo o que o deck vivo da 65 cobre (nenhum card perdido) — prova de que a simplificação não baixa a qualidade.
5. Commit, ESTADO-ATUAL curto, relato curto no chat; depois segue a UC01 (Fisiologia 01) pelo v20.

## Garantia de qualidade: nenhuma proteção se perde

Regra: sai só o que é **formulário** (arquivo que prova que algo foi escrito). Toda checagem que impede um erro que Davi já apontou continua, dentro de um dos 12 gates, do lint ou do revisor único:

| Proteção de hoje | No v20 |
|---|---|
| exemplares_lidos, leitura obrigatória | gate 1 (leitura nesta conversa, sem atalho) |
| sources, uc_materials, source_evidence, require_sources, canais (vídeo de canal de Davi), referência da aula (v7_pre) | gate 2 (fontes amplas) |
| cobertura_por_lamina, matriz_fontes, linha_e_provas, inventory/orphans, profundidade, compreensao_aula, frontier_cases | gates 3–4 (lista completa e cumprida: lâmina, fala, prova, exercício, apostila, livro) |
| cobertura_anking, SECOES_DA_AULA/EXCLUIDOS, HY 1–3, autorais_com_motivo, author_volume_supported, puxar_suspensos (suspenso de outra aula volta por sh) | gate 5 (AnKing primeiro) |
| v7_pre exemplar/anti, modelos_citados, motivacao_autorais | gate 6 (autoral filho de modelo) |
| lint_cards, inducao_clozes, bad_cloze, visible, verificador_casos.forma_das_lacunas, destaque_anking, cores_rubrica, past_errors, check_v10_feedback, organizadores_com_fonte, nomenclatura_oficial | gate 7 (forma, mecânico) |
| imagens_batem, imagens_legiveis, has_img/only_slide_img, fontes_visiveis_sob_imagem, figura em aula visual | gate 8 (imagem) |
| duplicação (DUPLICACAO), resposta repetida, cópia NEBLI viva | gate 9 |
| exemplo_da_aula, escopo_basico (clínica ≤ 7%, doença ≤ 10%) | gate 10 |
| verificador_casos, revisor de autorais, formatação final, fidelidade_ao_slide, revisao_raciocinio, auditoria em dois sentidos | gate 11 (revisor único: completude + qualidade + formato do vivo, julgamento real, uma passada) |
| live_checks, readback, ordem viva, instalar_por_ultimo, suspensão de aula antiga, relatorio_anking (antes/depois de cada AnKing reescrito) | gate 12 + entrega |
| deck_prova, UC07 (uc07_cobertura, Kenhub IO), UC19 (farmacologia) | continuam como modos/gates específicos dessas frentes |

Sai sem substituto só o que nunca pegou erro: passo_a_passo (registrar etapas), notas de fidelidade com ≥ 80 caracteres, revisão com ≥ 300 caracteres, qualidade-autorais.json autojulgado, motivacoes.json, mapa-de-profundidade.json, tipos.tsv, escopo.json/história/cards de conexão 2–10%, imagens-vistas.json, rodadas repetidas de revisores.

## Não regressão a cada deck (“sem baixar ou perder coisa a cada vez”)

- Cada deck v20 termina com uma linha de métricas no RELATORIO.md, comparada aos exemplares de deck de Davi (UC08 P2 anatomia/embriologia, 64 Hipersensibilidade v3, 65 Reparo v4): % de lâminas de conteúdo com card (alvo 100%, mínimo 90%), questões de prova/exercício com card (100%), itens da lista com card (100%), % AnKing/acervo, % autoral, cards visuais com figura (100%), verso médio em palavras (≤ 40). Abaixo do mínimo, o deck não instala.
- O revisor único recebe o MODELOS-AUTORAL e responde, item a item da lista, “o que um examinador ainda pediria?”; o que faltar entra antes de instalar.
- Decks já instalados não são mexidos pelo pipeline novo (só por comentário de Davi ou revisão geral pedida por ele, partindo do deck vivo).
- Feedback novo de Davi continua: FEEDBACKS → MODELOS-AUTORAL (seção certa) / MEMORY → gate quando mecanizável — o padrão sobe a cada rodada.
