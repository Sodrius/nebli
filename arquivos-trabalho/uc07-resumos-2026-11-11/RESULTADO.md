# UC07 — seleção temporária de estudo, 11/11

Aplicado e conferido no Anki: **854 cards, 453 dessuspensos e 401 suspensos**. Cores por tipo/origem: **428 verdes (IO), 276 azuis (AnKing), 150 rosas (demais)**. Cores alteradas em 652 cards; suspensão alterada em 410. Nenhuma nota em tela/irmãos atingida; nenhuma divergência no readback. Conteúdo, IDs, repetições, lapsos, vencimentos, intervalos e fatores preservados. Sem exclusão e sem regenerar Tabs. Sync ainda não solicitado nesta frente.

Isso é a primeira seleção dos cards vivos das aulas 01 e 03, **não a entrega das três aulas nem a auditoria integral da nova leva**. O critério é apostila OU resumo OU prova, com decisões editoriais por card/alvo/relação em `plano.json`. Não é seleção por uma palavra solta. A seleção será ampliada quando as lacunas forem preenchidas e as outras duas aulas entrarem.

Fontes locais: Apostila Guia, GaKa, manuscrito dos veteranos; provas novas 2023, P1 Turma A2025 e provas com gabarito (OCR). A Prova Antiga contém a pergunta sobre SNC; seu OCR foi lido. Há erros nos gabaritos (cápsula interna e sensibilidade; glutamato só ionotrópico; confusão barreira sangue-líquor/hematoencefálica), que não foram copiados como fatos.

## Continuar

1. Terminar AN04: auditoria independente em `../deck-aula-uc07-an04-diencefalo-telencefalo-irrigacao-2026-11-09/auditoria-revisor-2026-11-11.md` achou traduções sem negrito, duas perguntas visuais sem figura, duplicação e lacunas. **Ainda não aprovada nem instalada.** `ak_textos.py`, `textos.py`, `curadoria.py` e `build.py` receberam correções preparatórias; **plan.json precisa ser reconstruído**. Não instalar o plano anterior.
2. AN06 meninges/líquor ainda não iniciada; completar pelo pipeline e integrar provas novas.
3. Recura final das três aulas por todas as fontes, acrescentando cards dos pontos faltantes e incluindo seus IDs na seleção temporária; somente depois seguir outras frentes.
4. Revisão futura global dos nomes/clozes Kenhub registrada no MEMORY; Tabs aguardam pedido.

## Arquivos

- `antes.json`: snapshot inicial de cards/notas; `antes-cores.json` e `antes-selecao.json`: estado imediatamente antes de cada lote.
- `cores-aplicacao.json`, `cores-depois.json`: aplicação e leitura final das cores.
- `aplicacao.json`, `depois.json`: seleção e leitura final da suspensão.
- `preparar.py`: decisões editoriais explícitas; índices vinculados ao hash do snapshot.
- `aplicar.py`: aplicação por IDs; recusa mudança de campos/árvore, protege tela e irmãos, espera operação interna do Anki e audita preservação de agendamento/histórico.
- Quatro provas novas localizadas na pasta pessoal Drive `1V7yn6LwFuWLzDPilXBAH22_0a00djtug`; arquivos brutos/textos/OCR locais e fora do git.

Limites: a seleção se refere aos 854 cards vivos neste snapshot, não à reserva histórica inteira ou aos originais da Referência Kenhub. Lacunas nas provas foram identificadas e ainda precisam de cards; não confundir contagem com completude.

## Prevenção implementada

`nebli/uc07_prioridades.py` classifica pela origem real e pelo formato visual, sem confundir modelo de nota AnKing com autoria AnKing. Integrado ao build da AN04, ao molde dos próximos decks e ao gate `cores_rubrica` para a UC07. Quatro testes aprovados, incluindo reprovação de plano vazio, autoral verde e roteamento UC07. Demais UCs conservam a rubrica própria. Isso previne cores incorretas; não certifica pedagogia nem seleção de conteúdo.

Na AN04, a primeira reconstrução passou sem issues do build e passou na política nova de cores. Revisor independente confirmou correções por diferença; ainda não aprovou a aula. O código antigo `apply.py` da AN04 NÃO deve ser executado sem completar E7 e incorporar proteção de tela/irmãos, edição de SHARED_FIELDS e escrita em lote; o script herdado ainda usa chamadas por nota e subida de bandeira pela regra antiga.
