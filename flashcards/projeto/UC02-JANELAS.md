# UC02 — três janelas (escrito em 16/11/2026 a pedido de Davi)

Davi: “vou começar depois a uc02 em duas outras janelas, quero pronto o prompt e que eles saibam o que fazer + os parâmetros de qualidade num nível alto”. Este arquivo é a entrada das janelas novas; as regras continuam no MEMORY, no MODELOS-AUTORAL, no GUIA-4 e no pipeline v20, que cada janela lê inteiros.

## Quem faz o quê

| Janela | Pista | Aulas, na ordem |
|---|---|---|
| A | Histologia + Biologia Celular | Tecido epitelial · Tecido conjuntivo · Tecido adiposo · Células do sangue e hematopoese · Interação epitélio-conjuntivo: metástase · Tecido cartilaginoso e ósseo · Tecido muscular · Histologia do sistema circulatório · Tecido nervoso · Histologia do sistema linfático · Diferenciação celular |
| B | Bioquímica + Biologia Molecular + Embriologia | Via das pentoses (há corrida aberta `deck-aula-uc02-bq20-pentoses-2026-11-15`: conferir no ESTADO-ATUAL de quem é antes de tocar) · Metabolismo de lipídios I e II (um deck) · Funções de depuração · Metabolismo de aminoácidos · Metabolismo do glicogênio · DNA: mutação, lesão e reparo · DNA recombinante · Embriologia I · II · III |
| C (já aberta) | Anatomia | 01 a 06 instaladas; em retrabalho pelos F-20261116-CLAUDE-03 e -05. Não mexer. |

Fora: Distúrbios da imunidade; Identificação de bactérias patogênicas (sem slide). Fila oficial: `FILA-UC01-UC02.md`. Antes da primeira aula, conferir o calendário novo contra `banco/aulas_uc02.yml`.

## Como trabalhar

1. Entrada normal: `CLAUDE.md` → `ESTADO-ATUAL.md` → leitura inteira de MEMORY, MODELOS-AUTORAL, GUIA-4, pipeline v20 e FEEDBACKS novas (hoje até o fim do arquivo: há dois pares de blocos com os números F-20261116-CLAUDE-03 e -04, de conversas diferentes; ler os quatro e o -05).
2. Reivindicar a aula no ESTADO-ATUAL antes de abrir a corrida; não tocar em aula de outra janela; reler antes de gravar.
3. `/deck-aula <aula>`: pipeline v20 inteiro, sem plano para aprovar, até instalado, suspenso e relatado; seguir para a próxima da pista até Davi mandar parar.
4. Anki: Davi estuda enquanto as janelas trabalham. Escrita só por `nebli.decks.escrita()`, janela curta; se o complemento recusar (editor aberto, operação ativa), esperar e tentar de novo, nunca contornar. Não tocar a nota em tela. Sync só com Davi ocioso.
5. Tabs: **pausados desde 19/11 (F-20261119-CLAUDE-01)**; não gerar Tab para card nenhum. O gate do Tab fica pendente sozinho enquanto existir `config/tabs-pausados.json`.
6. Commit por aula entregue, só dos arquivos da própria corrida (`git add -f` de spec, build, apply, lista, revisão, pareceres); nunca imagem do Kenhub nem `fontes/`. Arquivo de código com mudança de outra janela não entra no commit.

## Barra de qualidade (o que reprova um deck)

**Cobertura.** Fontes amplas, Drive pessoal primeiro (slide só do Drive, nunca do Moodle): slide lâmina a lâmina, material guia e roteiros, material extra, provas antigas, resumos de veteranos, livro. Lista do que tem que ser sabido congelada antes da busca. Nada do slide, do material guia e da prova fica sem card; classificações e listas da aula entram inteiras. Em morfologia (histologia, embriologia, anatomia), toda estrutura citada tem card de imagem ou motivo escrito; o gate `nebli.estruturas` cobre anatomia, e nas outras o executor faz a mesma conferência à mão e a registra.

**Profundidade e etapas (regra de 16/11 à noite, F-20261116-CLAUDE-03 e -04 da outra conversa).** Autoral explica o porquê ou o como na frente (MODELOS-AUTORAL A1b); descritivo só em fato-chave e leitura de figura, com o porquê no verso. A lista é versão 2: uma linha por página da fala, de cada bloco de lâminas e do trecho da aula em apostila, livro e prova, com `porque` em todo item de mecanismo. Todo AnKing HY 1 a 3 das seções do tema é decidido card a card (`busca/varredura-anking.json`). As seis etapas são travadas: a ferramenta da etapa seguinte recusa rodar com a anterior vermelha (`python3 -m nebli.gates_v20 <corrida>` mostra onde a corrida está).

**Fidelidade.** UC02 é para levar para a vida: ciclo básico, o que a aula ensina. Clínica só quando a aula cobra, no máximo 5 a 7% do deck. Divergência entre slide e gabarito ou livro: o card segue o que está certo e a divergência vai no relato.

**Ordem de preferência das origens.** Morfologia: IO do Kenhub ou da lâmina de toda estrutura › AnKing ligado ao item › cloze autoral do slide. Demais matérias: AnKing a serviço de cada item da aula (texto original preservado) › autoral filho de um modelo elogiado do MODELOS-AUTORAL. Autoral acima de 15% dos cards pede busca auditada.

**Card autoral.** Um fato por card; frente em português, verso em inglês de 1 a 3 linhas, sem hífen inicial e sem ponto e vírgula. Lacuna de 1 a 3 palavras, resposta única, a palavra da lacuna não aparece no resto da frente nem sai por oposição ou raiz. Frase de duas lacunas = mesmo índice (c1 + c1, regra C4b); organizador com no máximo 3 lacunas e critério visível por linha. Negrito só no contexto, no máximo 4 palavras por trecho. Sem card repetido (mesma resposta só com ganho declarado).

**Imagem.** Conceito visual tem figura real, focal, legível a 390 px, sem crédito embaixo, sem linhas de chamada órfãs nem texto cortado; cada figura aberta e descrita em `IMAGENS_VISTAS`; a mesma figura não se repete em dois cards. Kenhub só no Anki de Davi, com a marca preservada, nunca no git nem em pacote.

**Revisão.** Um revisor independente (completude + qualidade) antes de instalar, com cada apontamento resolvido por escrito; depois de instalar, conferente independente de formatação lendo os campos vivos e abrindo cada figura. Subagente que tiver gravação negada para e avisa; nada de contornar. Não fabricar leitura, busca, teste nem revisão: gate verde não prova julgamento.

**Entrega.** Gates v20 verdes (`python3 -m nebli.gates <corrida>`), deck instalado e suspenso, originais AnKing, IDs, histórico e marcas de Davi preservados, nenhuma nota apagada, relato no formato do MEMORY §8, ESTADO-ATUAL atualizado.
