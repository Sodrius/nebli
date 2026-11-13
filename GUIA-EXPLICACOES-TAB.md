# Explicação do card com Tab (Anki)

Você está revisando no Anki, vira um card que errou ou não entendeu e aperta **Tab**. Aparece, num balão flutuante na parte de baixo da tela, por cima do card, a explicação com fonte de 21 px: do conceito básico até a resposta, e como isso se encaixa na aula. **Tab novamente fecha. X, com ou sem o balão aberto, marca “gostei” para o card como um todo; X novamente desfaz.** A indicação aparece no balão quando ele está aberto. Outra tecla apenas fecha o balão; se for tecla de resposta, o card é respondido na mesma hora. O elogio fica no `tab-log.jsonl` com o ID do card para calibração posterior. Cards ruins são sinalizados pela bandeira vermelha.

- **Uma explicação por card.** Irmãos de cloze da mesma nota têm explicações diferentes, cada uma focada no que aquele card esconde.
- **Nada muda nos seus cards.** As explicações ficam num arquivo do add-on, fora da coleção. Não sincronizam, não aparecem no editor e não mexem no agendamento.
- **Instantânea.** As explicações são geradas antes, em lote. O Tab só mostra.
- **Gerada pela assinatura do Claude ou, com `--backend codex`, pela assinatura do Codex CLI.** Não usa API paga.

Funciona hoje no **Anki para computador** (Mac, Windows, Linux). No AnkiDroid/tablet ainda não: está planejado.

## Formato da explicação

**Padrão vigente:** texto corrido em português, de três parágrafos, do princípio necessário até a resposta. Cards + Tabs são planejados como percurso: mecanismos, nomes, organização e aprofundamento do ciclo básico. Cada Tab deve funcionar isoladamente e contribuir para a leitura contínua. Estilo em `config/explicacao-tab.md`; procedimento em `flashcards/projeto/PLANO-CARDS-TABS.md`. Textos antigos permanecem visíveis; atualizar por aula, sem regeneração geral automática.

Em card clínico, a explicação vai do fundamento (anatomia, fisiologia, micro, farmaco) até o achado ou efeito que o card cobra. Quando o card parece errado ou não oferece contexto suficiente, ele não é explicado: aparece "Card marcado para revisão", com o motivo.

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


## Regras do Tab movidas do MEMORY (reforma v20, 12/11/2026, texto integral)



- **Em 15/10 Davi suspendeu a geração de Tab pelo executor: o Codex gera depois** (revogado em 13/11 por F-20261113-CLAUDE-02: o executor gera no passo 5.3). Davi quer **mais explicação, menos rótulo** e uma progressão que sempre vá “do básico básico” até um pouco além do card (F-20261022-CODEX-01). Um Tab por card (inclusive irmãos e compartilhados), em português, **em texto corrido de três parágrafos, sem rótulos**: o primeiro começa no princípio mais básico de que o card depende; o segundo desce um degrau por vez e constrói a resposta pelo mecanismo, com o porquê de cada passo; o terceiro aprofunda um pouco além do card, podendo ser maior, e fecha situando a ideia no conjunto e resolvendo a confusão real, se houver. O aprofundamento acrescenta a consequência, relação, mecanismo ou implicação de ciclo básico mais útil, sem virar capítulo nem curiosidade lateral. Estilo e exemplos em `config/explicacao-tab.md`; o validador recusa rótulos, listas, passos numerados e formato fora de três parágrafos.
- Gerar pela **tag da aula** (`"tag:NEBLI::<lesson_id>"`), nunca por nome de deck. Entrega só com `resumo` = faltando 0, desatualizada 0, revisar 0, formato_incompleto 0, e uma amostra lida (imagem, autoral, AnKing).
- Tab abre/fecha sem avaliar. **X marca “gostei” para o card como um todo; pressionar X novamente desfaz**, com ou sem o Tab aberto, sem alterar bandeira ou agendamento. Consultar `python3 -m nebli.explicacoes gostados` para usar esses elogios como calibração. **Card ruim é marcado com bandeira vermelha**; quando Davi pedir correção, ler os vermelhos no contexto da aula e refazer o que estiver ruim. No computador; equivalente no tablet depende da implementação do leitor de Tabs.
- **Tabs gostados são modelos positivos** (F-20261022-CODEX-02): o gerador recebe os cards/Tabs vivos marcados com X como referências concretas de clareza, tom e progressão didática; o novo Tab preserva o padrão que funcionou, sem copiar conteúdo, e aprofunda um pouco mais no terceiro parágrafo.
- **Profundidade permanente (F-20261112-CODEX-02):** subir um nível em relação aos Tabs anteriores, mantendo tamanho e fluidez. Substituir repetição por elos intermediários do mecanismo e desenvolver uma consequência previsível; anatomia liga posição, organização e função. Preservar os três parágrafos, termos acessíveis e transições naturais. Vale nesta rodada e para todos os próximos Tabs.
- **Mais um nível, grande profundidade (F-20261113-CLAUDE-02, 13/11):** fundamento pelo nível de baixo, cadeia causal sem saltos (com a relação quantitativa quando houver), previsão dedutível no terceiro parágrafo e passagem ao nível seguinte de organização; tudo conferível em livro do ciclo básico. Gerador em Opus, lotes de 10. O executor gera os Tabs da aula no passo 5.3 do pipeline (não fica mais para o Codex depois).
- **Profundidade do Tab (F-20261024-CODEX-02):** “correto” não basta. O terceiro parágrafo precisa ensinar pelo menos uma relação mecanística, consequência ou distinção de ciclo básico que permita reconstruir e transferir o conceito; paráfrase da resposta ou fechamento genérico reprova. Toda nota alterada por comentário tem todos os irmãos regenerados, não apenas o card visível.
- **Continuidade planejada:** cada bloco tem princípio, mecanismos, nomes/conjuntos importantes, aprofundamento de ciclo básico e ligação ao próximo. Cada conceito central precisa de card; um detalhe explicativo pode existir só no Tab, com fonte e destino explícitos. Ler todos os pares card+Tab na ordem, não apenas uma amostra. Cada Tab continua compreensível isoladamente na revisão aleatória, com retomada breve do fundamento próximo; não recomeçar a introdução inteira em todos os cards. Plano operacional: `flashcards/projeto/PLANO-CARDS-TABS.md`. O gerador recebe objetivos, capacidades e reconstrução dos planos locais ligados aos recibos (`nebli.contexto_tab`). Isso é intenção, não fonte científica; ausência fica explícita. O executor lê a sequência antes de afirmar continuidade.
- Tabs antigos continuam valendo; não regenerar a coleção inteira por mudança de estilo.

