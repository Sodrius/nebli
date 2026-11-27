# Relato — UC03 P4 · Biologia Molecular 85 Telômeros e reparo do DNA (refação de 27/11)

**Deck:** `NEBLI::Primeiro ano::Segundo semestre::UC03::P4::Biologia Molecular::85 Telômeros e reparo do DNA`, disponível.

## Por que foi refeito

Davi (27/11): “autorais ficaram fora do padrão dos exemplares, ficou com falta de anking e excesso de autoral e deck ficou incompletoo” (F-20261127-CLAUDE-01).

Causa medida na primeira versão:
- 50 dos 54 HY da varredura ficaram de fora, a maioria como “outra aula (12 DNA mutação, lesão e reparo)” ou “(09 Lesão celular)”, numa aula que é de reparo e apoptose.
- 21 não-HY das mesmas seções não foram decididos, e 9 seções do tema não foram abertas.
- Resultado: 56 de 75 cards autorais (75%; deck-modelo 70: 49%), vários repetindo AnKing.
- 23 cards associados estavam suspensos nos decks antigos e não apareciam no estudo da 85.

## O que mudou

- **Regra nova, a pedido de Davi:** “sempre puxar pra si quando fizer novo deck”. Toda associada passa a morar no deck da aula nova, dessuspensa, e continua associada à aula antiga pela tag de lá.
  - Implementada na instalação e na delta (`puxar_suspensos.puxar_para_aula`).
  - Trava pós-instalação no gate 12 (`fora_do_deck`).
  - Testes em `test_gates_v21`.
- **Trava de proporção:** autoral até 50% dos cards do deck (`gates_v21.a1_proporcao_autoral`).
- **Busca:** 246 candidatos AnKing/MCAT lidos, em 26 seções do tema, com decisão card a card (`busca/varredura-anking.json`).
- **Entraram:**
  - 10 AnKing novos: IgH constitutivo, linfoma indolente, falha de apoptose na hipermutação, p53 → CDK4, BER/NER/MMR por fase do ciclo, HR nos cânceres BRCA, Fanconi, vorinostat;
  - 26 associadas novas: BAX/BAK, BCL-2, caspases, FasL, Rb/E2F, checkpoint G1, dímero de UV, desaminação, AP-endonuclease, endonuclease de excisão, NHEJ e HR propensos ou não a erro, quebra dupla, ataxia-telangiectasia, microssatélites, metilação de CpG, HDAC.
- **Autorais:**
  - 9 retirados (suspensos com `NEBLI::retirado::*`, nada apagado), porque repetiam AnKing ou foram fundidos;
  - os que ficaram foram reescritos no molde do modelo de cada tipo;
  - 3 entraram das faltas do revisor.
- **Associada desassociada:** 1795185233779, duplicata de p53 reparável/irreparável, ficou só na aula 76.

## Números (Anki vivo)

| | |
|---|---|
| Notas / cards com a tag | 125 / 163, todos no deck 85, 0 suspensos |
| Próprias | 65 notas / 82 cards: 20 AnKing, 1 MCAT, 44 autorais (51 cards) |
| Associadas | 60 (59 puxadas para o deck nesta refação) |
| Autoral no deck | 51 de 163 cards (31%; antes 75% dos próprios) |
| Cores dos próprios | 36 verdes, 26 azuis, 20 rosas |
| Média dos autorais | 38,9 palavras (frente + verso), máximo 45 |
| Itens da lista sem card | 0 de 201 |

## Revisão

Revisor único independente (Sonnet), em cinco passadas.
- **Passada 1:** 41 autorais julgados, 24 a corrigir (10 graves) e 8 faltas, 3 delas graves:
  - qual via de apoptose o câncer mais desliga e por quê;
  - telomerase religada mantém 1 a 3 kb e deixa clones agressivos;
  - sem BRCA, o NHEJ predomina e acumula mutação.
- **Passadas 2 a 5:** conferem o texto final, card a card, com análise de cada lacuna e de cada negrito ligada ao texto por hash.
- **Conferência de formatação:** um agente independente conferiu os 44 autorais vivos e reprovou 4. Duas figuras tinham resto de crédito na borda e foram limpas. Dois cards tinham sigla de resposta sem nome por extenso e foram corrigidos. Os quatro foram reconferidos.

As faltas do revisor mostram que o planejamento as pulou (fala p. 8, 16–26, 22, 44/50). Viraram cards, sem reabrir a lista congelada.

## Pendências

- Lâmina 12: o número de lesões por célula por dia não tem card (falta leve).
- `au-uncapping` conta 46 “palavras” no contador da trava (as setas → contam como palavra; são ~39 palavras reais).
- Tabs pausados.
- Cores das pastas no Drive pendentes: falta autorizar a API.
- Sync não feito.
- 84 Radioterapia (72 autorais de 80) passaria a reprovar na trava nova de proporção, e as decks entregues antes de 27/11 também deixaram associadas suspensas nos decks antigos. Só mudam se Davi pedir.
