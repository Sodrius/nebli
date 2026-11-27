# Retomada da aula 85 — planejamento concluído no Codex

Pedido de Davi: preencher o planejamento que faltava para continuar com o Claude. Escopo desta entrega: etapa 3; sem montagem e sem escrita no Anki.

## Texto para colar no Claude

Continue a aula 85 Telômeros e reparo do DNA na corrida `arquivos-trabalho/deck-aula-uc03-bm85-telomeros-reparo-2026-11-26`. O Codex preencheu e congelou `lista.json`, gerou `PLANEJAMENTO.md` e confirmou etapas 1–3 verdes com `nebli.gates_v20`. Leia este RETOMAR-CLAUDE.md e o planejamento; refaça a leitura obrigatória desta conversa segundo AGENTS/MEMORY e registre seus próprios aprendizados. Continue da etapa 4: busca por item em todos os acervos, associações NEBLI, varredura AnKing, montagem, revisão e instalação segundo v21. Preserve o planejamento e as correções de fonte abaixo. Não execute novamente `decidir_fontes.py` sem corrigir seu registro antigo da questão 17. Não gere Tabs, que seguem pausados.

## O que foi entregue e verificado

- `lista.json`: 218 linhas, 201 ativas e 17 fora com motivo; o esqueleto anterior foi preservado em `lista-esqueleto-original.json`.
- `PLANEJAMENTO.md`: gerado pelo congelamento, com hash da lista.
- `etapas/lista-congelada.json` e metadados: gerados pela ferramenta oficial.
- `python3 -m nebli.lista ver <corrida>`: lista completa.
- `python3 -m nebli.gates_v20 <corrida>`: etapas 1, 2 e 3 verdes; próxima etapa 4, ainda sem cards e sem buscas. O código de saída 1 é esperado porque a montagem não foi feita.
- `fontes.json`: corrigido o registro de F49, que atribuía HPV à questão 17 por engano.
- A leitura registrada pelo Codex não dispensa a leitura obrigatória na conversa do Claude. Registro anterior preservado em `exemplares-lidos-claude-anterior.json`.

## Como interpretar a lista sem inflar o deck

As linhas de lâmina (`L…`) registram as relações; as de fala, livro, prova e apostila permitem rastrear a cobertura por fonte e página. `mesma_relacao` aponta a relação-base de uma evidência: não é uma ordem de criar card adicional. Um card pode listar vários IDs em `itens=[…]` se realmente permitir recuperar o que todos cobram. Compare também `saber`, pois uma prova pode exigir um complemento que o item-base sozinho não cobra.

O requisito v21 de busca por ID continua valendo para as 201 linhas ativas. Não declarar consultas nem decisões sem executá-las. A seleção e a decisão final de associadas ainda não foram feitas nesta entrega.

O planejamento cobre apoptose, proteção/extensão dos telômeros, senescência/crise, pontes cromossômicas, estratégias contra telomerase, vias de reparo, checkpoints/fenótipo mutador e epigenética. Há 25 lâminas conceituais (2–26); 1 é capa e 27 vazia. A fala vai até o conteúdo da lâmina 22; as lâminas 23–26 entram por sua própria evidência.

As figuras 6, 7, 8, 12, 15–19 e 21–23 foram abertas nesta sessão para interpretar os esquemas. Isso NÃO equivale à aprovação de recortes para cards. Abrir cada figura final antes de usá-la; declarar a origem conforme o pipeline.

## Correções de fonte que não podem virar erro no card

1. **ATM/ATR:** F16 p. 59 e F26 p. 577 trocam as associações. Lâmina 7 mostra predominantemente ATM→CHK2 (TRF2/ponta dupla) e ATR→CHK1 (POT1/DNA simples). Não ensinar exclusividade absoluta entre vias.
2. **8-oxoguanina:** F16 p. 59/F26 p. 580 chamam de metilação; é oxidação. Separar de O6-metilguanina (alquilação; MGMT). Na lâmina 12, O6-metilG pode parear com T e 8-oxoG com A.
3. **Acetilação:** lâmina 25 inverte o efeito. Acetilação tende a favorecer acessibilidade; desacetilação tende a repressão. Lâmina 26 e o modelo HDAC do MODELOS-AUTORAL orientam a formulação correta.
4. **Crise versus senescência:** senescência é parada; crise após bypass envolve fusão–ponte–quebra e morte. Não afirmar que toda célula senescente necessariamente morre logo em seguida.
5. **Telomerase e instabilidade:** a fala p. 16/26 interpreta a manutenção como conservação deliberada de instabilidade. Robbins p. 317–318, Fig. 7-35: reativação estabiliza pontas e permite sair dos ciclos de fusão–ponte–quebra; mutações anteriores permanecem. Evitar finalidade inventada ou seleção universal contra telômeros mais longos.
6. **p53/checkpoint:** fala p. 46 diz que reparo impossível leva à degradação de p53 e liberação do ciclo. O desfecho com checkpoint competente é senescência/apoptose; bypass exige defeito do controle. p53 não é uma enzima de excisão do DNA.
7. **Ciclina/CDK4:** a fala usa “ciclina D4” e trata CDK4 como ciclina. Distinguir ciclina D de CDK4/6 e o efeito da fosforilação sobre RB. Não ensinar hiperexpressão de RB como causa geral de escape da apoptose.
8. **BID/APE1:** caspase 8 conecta as vias por clivagem de BID (Robbins p. 316), não por “liberação de BAX”. APE1 participa da clivagem no sítio AP; não é bloqueador geral de BER.
9. **MGMT/TERT:** reparo direto remove a modificação sem trocar a base. O molde de RNA da telomerase é TERC/hTR; TERT é a proteína catalítica. F26 p. 579 confunde o nome do molde ao descrever imetelstat. Não copiar essa confusão.
10. **MMR e microssatélites:** defeito do reparo causa instabilidade; os microssatélites não coordenam genes de reparo como sugere F30 p. 67. Separar a ação indireta de MSH2 do controle direto do ciclo, respeitando o critério P4 2025 Q2.3.
11. **Exemplos:** BCL2 reduz morte no linfoma folicular, não equivale a estimular diretamente mitose. ATM é sinalizador da resposta a quebras, não ligase de HR/NHEJ. Metilação de histona pode ser ativadora ou repressora conforme o resíduo.
12. **Número e tratamento:** os comprimentos/divisões teloméricos são valores da fonte, não limites universais. Os exemplos terapêuticos ensinam alvo/mecanismo; não afirmar eficácia clínica, aprovação ou protocolo atual sem verificação apropriada.

## Provas e associações

- **P3 2015:** Q2.2 p. 5 = deficiência de reparo; Q17 p. 17 = fração de crescimento (fora); Q18 p. 18 = RB/E7, com E6/p53 no comentário. A resposta exigida na Q18 não é somente E6.
- **P3 2016:** Q1.3 p. 3; V/F Q2.3 p. 7; Q2.5 p. 8 (INCORRETA: telomerase encurta telômeros). O plano exige a exceção ALT.
- **P3 2017 p. 11:** regeneração no fígado cirrótico como aplicação de encurtamento, instabilidade e reativação.
- **P3 sub 2015:** Q2.3/Q2.4 p. 5 e exemplo UV/NER p. 7.
- **P4 2017 Q4.1 p. 14:** associar marca, mecanismo e molécula; evitar copiar erros de grafia dos nomes no mapa.
- **P4 2019 Q2.8 p. 7:** papel indireto da perda de MLH1 na progressão; sem gabarito. Não declarar resultado da IHQ sem inspecionar a imagem.
- **P4 2024:** Q1.4/1.6/1.7 p. 5 e resposta Q1.7 p. 6. A troca de base motiva investigar MMR, mas isoladamente não prova a deficiência. Telomerase mantém replicação, não é invasor direto.
- **P4 2025 Q2.3:** perfil p. 8 e critério p. 10, diferenciando MSH2 de supressores diretamente ligados ao ciclo.

Locais candidatos a reaproveitamento, segundo levantamento anterior do Claude, ainda a conferir card a card: UC02 BM12 (reparo/xeroderma), UC01 BM21 e Patologia 13 (telomerase/senescência), UC01 BC41 e Patologia 09 (intrínseca/BCL2/BAX), UC03 76 (BRCA/HR e perda de reparo), UC03 79 (MMR/microssatélites/Lynch), UC03 78 (E6/E7). Não inventar NIDs nem afirmar associação já aplicada.

## Limite desta entrega

Nada foi instalado, sincronizado ou buscado no AnKing pelo Codex nesta sessão. Não houve tentativa de alterar ou contornar checagens da plataforma. O planejamento acadêmico está salvo; isso permite retomar de um ponto verificável, mas não garante o comportamento futuro do filtro do Claude.
