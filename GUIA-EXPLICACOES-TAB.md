# Explicação do card com Tab (Anki)

Você está revisando no Anki, vira um card que errou ou não entendeu e aperta **Tab**. Aparece, num balão flutuante na parte de baixo da tela, por cima do card, a explicação com fonte de 21 px: dos pré-requisitos ao mecanismo e aos desdobramentos diretos de cada card. **Tab novamente fecha. X, com ou sem o balão aberto, marca “gostei” para o card como um todo; X novamente desfaz.** A indicação aparece no balão quando ele está aberto. Outra tecla apenas fecha o balão; se for tecla de resposta, o card é respondido na mesma hora. O elogio fica no `tab-log.jsonl` com o ID do card para calibração posterior. Cards ruins são sinalizados pela bandeira vermelha.

- **Uma explicação por card.** Irmãos de cloze da mesma nota têm explicações diferentes, cada uma focada no que aquele card esconde.
- **Nada muda nos seus cards.** As explicações ficam num arquivo do add-on, fora da coleção. Não sincronizam, não aparecem no editor e não mexem no agendamento.
- **Instantânea.** As explicações são geradas antes, em lote. O Tab só mostra.
- **Gerada pela assinatura do Claude ou, com `--backend codex`, pela assinatura do Codex CLI.** Não usa API paga.

Funciona hoje no **Anki para computador** (Mac, Windows, Linux). No AnkiDroid/tablet ainda não: está planejado.

## Formato da explicação

**Padrão vigente (20/11/2026, F-20261120-CODEX-01).** Cada Tab deve ensinar a fundo exatamente o que o card cobra, mesmo em revisão aleatória. O primeiro parágrafo abre no alvo exato do cloze ou da resposta. Em seguida, apresentar os fatos e o contexto específico. Quando houver um mecanismo sustentado, explicar seus elos. O alvo é cerca de quatro parágrafos substanciais em média (F-20261120-CODEX-08). Tópicos são opcionais. Um bloco de tópicos pode ocupar o lugar de um parágrafo. Escolha um detalhe lateral pequeno, diretamente ligado à resposta, e explique-o em profundidade. O último parágrafo é sempre dedicado a esse aprofundamento. Use negritos breves dentro dos parágrafos, com dois ou três destaques em blocos densos quando eles apontarem informações distintas (F-20261120-CODEX-10). Use um rodapé com referências verificadas em fonte reduzida (F-20261120-CODEX-09). A explicação pode se estender bastante quando esses vínculos pedem detalhes. Antes de entregar, leia o par card+Tab e confira se dá para reconstruir a resposta e explicar o porquê com o texto. O fluxo de calibração, geração e publicação em lotes fica na [skill gerar-tabs](skills/gerar-tabs/SKILL.md). O estilo ativo fica em [config/explicacao-tab.md](config/explicacao-tab.md).

**25/11/2026 (F-20261125-CLAUDE-01).** O primeiro parágrafo não repete a frase do card: diz o que é o cloze com informação nova. No fim de todo Tab, em letras pequenas, aparece cada sigla do card e do Tab com o nome por extenso e uma frase do que é. O complemento monta essa lista na hora de mostrar o Tab, a partir de `config/siglas-tab.json` (copiado pelo `python -m nebli.explicacoes instalar`), por isso vale também para os Tabs antigos. Sigla com dois sentidos usa palavras de contexto do texto; sem contexto seguro, fica fora.

**26/11/2026 (F-20261126-CODEX-01).** Leia o primeiro parágrafo até a última frase e corte paráfrases da frente ou do verso. Abra com informação nova que explique o alvo. Em cada parágrafo, confira todas as afirmações e ligações causais na fonte. Relação espacial, convenção e classificação podem ser explicadas por critérios observáveis.

Em card clínico, a explicação vai do fundamento (anatomia, fisiologia, micro, farmaco) até o achado ou efeito que o card cobra. Se a formulação estiver imprecisa e o alvo for claro, o Tab explica o conceito correto e a qualificação necessária. Se faltar contexto para identificar o alvo, aparece “Card marcado para revisão” com o motivo.

**Modelo aprovado:** o Tab do forame intervertebral (card 1792697136054) abre na estrutura, mostra como reconhecer seus limites e aprofunda um detalhe diretamente ligado, a mudança de calibre na flexão e na extensão. A figura ajuda a localizar a abertura lateral. Os quatro exemplos aprovados depois exercitam identificação histológica, trajeto, comparação de tecidos e leitura de curva farmacológica. [Exemplares completos no prompt ativo](config/explicacao-tab.md#quatro-exemplares-aprovados-por-davi).

## Imagens no Tab

Uma figura pode aparecer depois do primeiro parágrafo quando ajuda a localizar uma estrutura, interpretar um gráfico ou entender o mecanismo. Use uma imagem conferida que já esteja na mídia do Anki. Para vincular pelo ID do card:

```bash
python3 -m nebli.explicacoes anexar-imagem 123456789 forame.jpg \
  --alternativo 'Vista lateral com o forame intervertebral destacado' \
  --legenda 'A abertura lateral fica entre duas vértebras vizinhas'
```

O vínculo fica no banco dos Tabs, por card e versão da frente e do verso. Ao regenerar o texto do mesmo card, a figura continua disponível. Se o conteúdo do card mudar, confira a pertinência da figura e vincule novamente. O texto da nota e seus campos de mídia podem permanecer como estão.

## O que precisa ter

1. **Anki para computador** (testado no 26.9) com o add-on **AnkiConnect** (código `2055492159`, em Ferramentas → Complementos → Obter complementos).
2. **Python 3.9 ou mais novo** e este repositório baixado (`git clone`).
3. **Claude Code** instalado e com login feito **com a sua assinatura do Claude**: no terminal, `claude` deve abrir sem pedir chave de API. Se a variável `ANTHROPIC_API_KEY` estiver configurada, o gerador interrompe a execução para evitar uso de API paga; remova-a para usar a assinatura.

## Instalar (uma vez)

Com o Anki aberto, no terminal, dentro da pasta do repositório:

```bash
python3 -m nebli.explicacoes instalar
```

Depois feche e abra o Anki. Esse comando instala **só** o add-on do Tab (`nebli_explicacoes`), que não mexe em nenhuma outra tecla.

> O `python3 -m nebli.decks instalar-addon` instala também os add-ons pessoais do dono do repositório: troca as teclas de resposta para a/s/d/f, as bandeiras para q/w/e/r e põe o total de cards no nome dos decks NEBLI. Use-o só se quiser esse jeito de estudar.

## Gerar as explicações

Com o Anki aberto, escolha os cards por uma **busca do Anki**, a mesma sintaxe da barra do navegador:

```bash
# todos os cards de um deck (o * no fim pega também os subdecks)
python3 -m nebli.explicacoes gerar 'deck:"Minha UC::Microbiologia*"'

# NEBLI: use a tag da aula (os nomes de deck do NEBLI levam o total, ex. "UC03 (992)",
# e deck:"NEBLI::UC03::..." exato não acha nada)
python3 -m nebli.explicacoes gerar '"tag:NEBLI::2026-uc03-imunologia-31-sistema-complemento"'

# só os que você errou hoje (bom para começar)
python3 -m nebli.explicacoes gerar 'deck:*Microbiologia* rated:1:1'

# ver o que seria enviado, sem gerar nada
python3 -m nebli.explicacoes gerar 'deck:*Microbiologia*' --simular

# testar com poucos cards
python3 -m nebli.explicacoes gerar 'deck:*Microbiologia*' --limite 20
```

Cards com explicação do conteúdo e do estilo atuais são pulados. Cards editados ou com explicação em estilo antigo são atualizados. `--refazer` força a geração mesmo dos atuais.

Outros comandos:

```bash
python3 -m nebli.explicacoes resumo              # quantas existem, quantas no estilo antigo
python3 -m nebli.explicacoes resumo 'deck:*Microbiologia*'   # cobertura exata: atual / faltando / desatualizada
python3 -m nebli.explicacoes mostrar 1790248163066   # ler a explicação de um card (id do card)
```

**Tempo e cota:** lotes de 10 cards; o tempo de preparação e geração varia. No teste inicial, cada explicação consumiu por volta de US$ 0,005 **equivalentes** da cota da assinatura. Isso não é cobrança de API. Lotes grandes podem atingir o limite do plano. Quando a cota liberar, repita o mesmo comando sem `--refazer`: as explicações atuais já salvas são preservadas.

O comportamento padrão tenta a assinatura do Claude e, se ela atingir o limite, passa para o Codex CLI autenticado sem perder o lote. Para escolher diretamente, use `--backend claude` ou `--backend codex`. O comando preserva as explicações atuais e usa o mesmo estilo e as mesmas checagens. Com `OPENAI_API_KEY` definida, o Codex para antes de gerar para evitar uma API paga.

## Mudar o estilo

O estilo ativo é o arquivo [`config/explicacao-tab.md`](config/explicacao-tab.md); a versão anterior foi preservada em `arquivo/2026-10-12-tab-estilo-legado.md`. O próximo `gerar '"tag:NEBLI::<aula>"'` atualiza só os cards daquela aula, inclusive compartilhados. `python3 -m nebli.explicacoes gostados` mostra os cards cujo elogio com X continua ativo. Cards ruins são encontrados pela bandeira vermelha quando Davi pedir a correção; ler o card, a aula e os irmãos relacionados antes de refazê-lo.

## Onde ficam as coisas

| O quê | Onde |
|---|---|
| Add-on | `anki-addon/nebli_explicacoes/` (instalado em `Anki2/addons21/nebli_explicacoes/`) |
| Explicações geradas | `Anki2/addons21/nebli_explicacoes/user_files/explicacoes.sqlite` |
| Registro de cada Tab | `.../user_files/tab-log.jsonl` (mostra os cards que mais pegam) |
| Gerador | `nebli/explicacoes.py` |
| Estilo | `config/explicacao-tab.md` |

A pasta `Anki2` fica em `~/Library/Application Support/Anki2` (Mac), `%APPDATA%\Anki2` (Windows) ou `~/.local/share/Anki2` (Linux).

## Problemas comuns

- **Tab não faz nada:** ele só funciona no **verso** do card. Confira se o Anki foi reiniciado depois de instalar e veja `user_files/log.txt` do add-on.
- **"Ainda sem explicação para este card":** esse card ainda não foi gerado. Rode `gerar` com uma busca que o inclua.
- **"O card mudou depois desta explicação":** o card foi editado. `gerar '<busca>' --refazer` atualiza.
- **Erro ao gerar:** confira se o Anki está aberto com o AnkiConnect e se `claude` funciona no terminal.
- **Outro add-on usa Tab na revisão:** os dois vão disputar a tecla. Desative um deles.

## Limites atuais

- Só no Anki para computador. A versão para tablet (AnkiDroid) usará uma função nos modelos dos cards, chamada pela "Ação do usuário". Está planejada, ainda não existe.
- As explicações **não acompanham o APKG nem o AnkiWeb** nesta etapa. Outro computador precisa do add-on e da base `explicacoes.sqlite` (copiada com o Anki/gerador fechados, ou por backup SQLite), além de IDs de cards correspondentes. Uma importação pode mudar IDs; portanto copiar a base não garante que as explicações apareçam. Se isso acontecer, gere novamente no destino. Exportar não remove as explicações do computador de origem.
- A IA pode errar. Ela parte do conteúdo do card e é instruída a não inventar, mas trate a explicação como apoio: se algo não bater com a aula, confie na aula e ajuste o card ou o estilo.

## Decisão vigente em 08/10/2026

Manter **uma explicação por card**, com a interação atual. Davi cancelou variantes curta/longa; não implementar duas colunas ou migrar cache por essa proposta. Revisar fundamentos, cadeia causal, termos definidos e contexto da aula, sem apoio genérico. Conferir atualidade do Tab após alterar cards.

Proposta antiga integral em [arquivo](arquivo/2026-10-08-organizacao/GUIA-EXPLICACOES-TAB.md). Prompt, cache e add-on não foram alterados nesta organização. Limites técnicos acima continuam sujeitos à verificação na execução.


## Pedir Tabs faltantes

“Gera os Tabs que faltam” ou `$gerar-tabs` com esse pedido aciona o preenchimento do acervo NEBLI. Para limitar a uma aula, diga o nome ou a tag da aula. O comando de leitura `python3 -m nebli.explicacoes faltantes [busca]` retorna os IDs geráveis e registra separadamente os irmãos sem lacuna. A skill gera a partir desses IDs, confere fontes e publica depois de verificar que o card ainda corresponde ao texto. A rotina automática dos decks continua regida pela preferência registrada na memória.

## Regeneração integral com feedback progressivo

Aprovada a calibração de 20/11/2026. A geração começa quando Davi liberar e houver tokens. O escopo é a coleção de estudo inteira com suas notas associadas, incluindo os Tabs hoje válidos. O fluxo de escrita e publicação fica na [skill gerar-tabs](skills/gerar-tabs/SKILL.md).

1. Ao começar, faça um inventário atualizado por card. Inclua notas associadas, deduplique por ID e identifique irmãos sem lacuna. Priorize Tabs marcados como ruins e use a primeira rodada para testar tipos diferentes. Comece com cerca de 8 a 12 cards para facilitar o feedback e ajuste a meta conforme a rodada.
2. Ao abrir a campanha, registre em `arquivos-trabalho/tabs-regeneracao/` os IDs, o hash do card, a versão do padrão e o estado de cada Tab. Guarde os arquivos de fontes, os IDs conferidos e o feedback de cada lote junto do registro. Use estados de trabalho como pendente, em revisão, aguardando feedback e publicado. Trabalhe com as consultas por ID e preserve lotes já aceitos quando o prompt mudar. Se a cota acabar no meio do lote, retome os IDs ainda pendentes.
3. Gere em SQLite de trabalho, com fontes lidas. Para ler os pares na base do lote, use `python3 -m nebli.explicacoes mostrar --base <base.sqlite> <id> ...` e compare com os cards vivos. Mostre alguns pares completos no chat, escolhidos para mostrar os tipos diferentes e os pontos de dúvida. Faça uma pausa após cada lote até Davi comentar ou pedir que siga. Registre a decisão de publicação junto aos IDs.
4. Quando chegar feedback, guarde o que Davi aprovou, corrija o lote em curso e atualize a orientação específica no prompt e na skill antes da próxima leva. Avalie se a mesma falha aparece em lotes anteriores e reabra só os IDs afetados. Acompanhe quantos foram publicados, quantos ainda aguardam e quais pendências precisam voltar na próxima rodada.

## Revisão dos Tabs por aula

- A geração automática para cards novos ou refeitos está pausada por decisão de Davi (F-20261119-CLAUDE-01). Quando liberada, gerar pela tag da aula, inclusive para compartilhados, conforme o passo 5.3 do pipeline. Usar X/gostei para calibrar clareza, tom e progressão. Textos existentes seguem visíveis e o padrão novo vale para as próximas gerações.
- Ler cada par card+Tab isoladamente para julgar a profundidade e o foco. Em irmãos cloze, conferir a resposta de cada irmão. Em cards de imagem, ligar identificação, posição e função conforme o alvo. Na sequência da aula, observar se as retomadas repetem introduções inteiras ou ajudam a chegar ao ponto de cada card.
- Conferir a cobertura com o comando resumo. O validador verifica a abertura em prosa e aceita tópicos nos blocos seguintes. A leitura do par julga se o conteúdo explica aquele card a fundo.

O [plano de cards e Tabs](flashcards/projeto/PLANO-CARDS-TABS.md) descreve como o conjunto se encaixa na aula. Os objetivos e o percurso que o gerador recebe são contexto de planejamento. As fontes sustentam as explicações.
