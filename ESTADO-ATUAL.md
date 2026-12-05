# ESTADO-ATUAL — onde estamos (curto; atualizar ao fim de cada trabalho)

Regras: [MEMORY](MEMORY.md). Deck: [pipeline v22](flashcards/projeto/EXECUCAO-DECK-AULA.md). **Teto: 8 KB** (`wc -c ESTADO-ATUAL.md`). Aqui só entram frentes **ativas**, com responsável, pendência e link. Entrega concluída sai daqui no mesmo commit e fica no relato da corrida, no git e nos arquivos: até 03/12 em [arquivo/2026-12-03-estado](arquivo/2026-12-03-estado/INDICE.md) (índice por linha + cópia integral com hash); até 12/11 em `arquivo/2026-11-12-reforma/ESTADO-ATUAL-antes-da-reforma.md`.

## Frentes ativas

| Frente | Quem | Pendência | Retomar por |
|---|---|---|---|
| Redução do pipeline e da pasta (04/12) | Claude | Fases 1 e 2 aplicadas (pipeline v22, banco de exemplares). Falta a limpeza da pasta (fase 3, depois da 55). Neuroimagem e Sistema límbico não serão feitos | [PLANO-REDUCAO](flashcards/projeto/PLANO-REDUCAO-2026-12-04.md) |
| Rodada de comentários 03/12b | Codex (fechada no Anki) | Anki com zero marcação e sync feito. O gate segue vermelho em três pontos: parecer por ocorrência em 6 frentes reescritas, revisão de destaques incompleta em 3 decks (106 e 59 cards sem registro) e varredura triada (300) sem `registrar` | [RESULTADO](arquivos-trabalho/comentarios-2026-12-03b/RESULTADO.md), `gates-final.txt` |
| Fechamento de comentários v2 (03/12) | Claude | Skill e gate novos (`nebli.fechamento_comentarios`): evidência junto da proposta → parecer, reincidência, irmãos antes da escrita, FECHAMENTO.md por nota/deck. Valem para rodadas abertas a partir de agora. Relatório da 03/12b não gerado (Anki fechado) | skill `correcao-de-comentarios` |
| UC03 P3 · 55 Prática de micologia | Claude (05/12) | INSTALADA com a 2ª revisão dispensada por Davi: 132 cards novos suspensos (tag `NEBLI::sem-segunda-revisao`) + 122 associadas. Faltam: Davi conferir/liberar, conferência final no vivo, cores do Drive | [RETOMAR](arquivos-trabalho/deck-aula-uc03-mi55-pratica-micologia-2026-11-30/RETOMAR.md) |
| UC03 P3 · 53 Grand Round 4 Micose profunda | Claude (mesma reserva) | Etapas 1–3 verdes, lista v3 com 127 itens; busca não rodada (as consultas estavam no scratchpad de 30/11, provavelmente perdido) | `deck-aula-uc03-gr53-grand-round-4-micose-profunda-2026-11-30` |
| UC03 P4 · 85 Telômeros: complemento | Claude | Parado antes de instalar: faltam gates 7/8/9, revisor passada 6 e `apply.py` | `deck-aula-uc03-bm85-telomeros-reparo-2026-11-26/RETOMAR-CLAUDE.md` |
| UC21 · revisão dos casos | Codex | Revisão segue 03 → 02 → 01 (F-20261121-CLAUDE-02); casos 02–05 entregues aguardam revisão conjunta com Davi; deck de integração aguarda Davi | [PLANO-UC21-DIC](flashcards/projeto/PLANO-UC21-DIC.md) |
| Revisão profunda UC02 → UC01 | livre | Bioq 29: refazer a formatação final, porque a gravação do parecer foi negada; Embrio 24: aguarda Davi; Histologia 01: passada 1 parada desde 21/11. Reivindicar o deck aqui antes de abrir | [REVISAO-PROFUNDA-DECKS](flashcards/projeto/REVISAO-PROFUNDA-DECKS.md), `nebli.revisao_profunda painel UC02` |
| Tabs | Claude (geração) | Campanha em execução. Em 05/12, 109 faltantes publicados; 28 do recorte seguem abertos. Aula 55 entrou durante a rodada com 299 outros faltantes | [RESULTADO](arquivos-trabalho/tabs-2026-12-05/RESULTADO.md), [campanha](arquivos-trabalho/tabs-regeneracao/) |

## Pendências pequenas (sem dono)

- Sync: 03/12 (primeira rodada) e renomeação da UC08 de 30/11 ficaram com sync pendente; a 03/12b sincronizou depois, conferir se cobriu.
- `config/cores-drive-aulas.json`: 05/06 de Fisiologia UC08 trocados em relação às pastas (05 Digestão, 06 Secreção gástrica). Cores do Drive da 63 e da UC21 pendentes (API sem autorização).
- `nebli.delta.same()` ignora tags de fechamento: mudar só onde termina um sublinhado não é gravado.

## Próximo passo proposto (Davi, 03/12)

**Piloto de revisão da UC01 por questão real, em uma única aula.** Pegar uma questão de prova e tentar reconstruir o gabarito só pelas frentes dos cards vivos da aula, incluindo os associados, para achar onde a resposta quebra. Se o conteúdo está lá, melhorar a pista ou reunir o conjunto num organizador. Se falta um elo, buscar primeiro o AnKing que ensina aquele mecanismo. A medida é a fração de questões reconstruídas, não a contagem de cards. Precisa do Anki aberto; escolher a aula com Davi ou começar pela que tiver mais questões no banco.

## Fila

1. Para fechar o ano: 53 GR4 (v22) → complemento da 85; depois a limpeza da pasta.
2. UC01 completa desde 15/11 (37/37). A fila do CLAUDE.md, “UC01 inteira”, vale como revisão, começando pelo piloto acima.
3. UC03 P4, UC08 P2, UC07 (menos Neuroimagem e Límbico) e UC19 restantes; UC02 pelo calendário novo.
4. Revisão geral partindo do deck vivo (quando Davi pedir).

## Perguntas para Davi (abertas)

- 30/11 · 63 Imunologia: 22 cards que o revisor quis tirar por foco ficaram no deck; mover os já estudados de `P3::Imunologia_ok::` para `P3::Imunologia::`?
- 30/11 · 53 GR4: a lâmina 65 atribui ao itraconazol a inibição da glucana-sintase (é das equinocandinas). O deck ensina o mecanismo certo.
- 21/11 · Revisão profunda UC02: Embrio 24 (retirar quatro-um, triploide e ciclo-clivagem), Embrio 26 (dentro-fora; fundir trofoblasto/citotrofoblasto), Embrio 27, BC 02 e BM12 (polA1 no gabarito do simulado). Detalhes nos relatos.
- 13/11 · UC01 · Gabaritos do banco/veteranos divergentes do livro (q-0154, q-0138, q-0023, Exercícios III de carboidratos). Os cards seguem o livro; o banco não foi alterado.
- 12/11 · UC01 · Gabaritos errados/contraditórios (q-0084, q-0104, q-0026/0122/0171, q-0025/0172/0384, q-0078). Os cards seguem a física da aula.
- 22/10 · UC08 an11 · Publicar o pacote sem as notas do Kenhub ou não publicar? Suposição: nada publicado.
- 14/10 · 62/61 · Dessuspender só os compartilhados de aulas antigas (IHC/DAB, tríade portal, eotaxina, MBP)? Suposição: não.
