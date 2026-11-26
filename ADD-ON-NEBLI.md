# add-on NEBLI

Pedido de Davi em 08/10/2026: ao final da campanha, reunir os add-ons próprios em **um único add-on NEBLI**, instalável e compartilhável com os amigos. Este documento reúne o escopo e o estado; o pacote único ainda não foi criado.

Preferências canônicas: [MEMORY.md](MEMORY.md). Fila: [ESTADO-ATUAL.md](ESTADO-ATUAL.md). Não antecipar esta consolidação às correções dos decks.

## O que será reunido

| Módulo próprio atual | Funções a preservar |
|---|---|
| `nebli_atalhos` | Atalhos de revisão, bandeiras, comentário, desfazer e enterrar; zoom persistente com Ctrl + / Ctrl - em todas as janelas do Anki; regras vigentes de suspensão no Reviewer |
| `nebli_decks` + `nebli/anki_addon.py` | Contagem de cards nos nomes, ferramentas de decks já existentes e ajustes do Browse |
| `nebli_explicacoes` | Explicação única por card ao apertar Tab no verso, com estado de atualização |
| `nebli_metas` (04/11) | Painel único de metas na parte inferior da tela inicial: progresso feito/alvo, quanto falta, ritmo diário necessário, prazo e posição em relação ao tempo decorrido. Substitui apenas a visualização do GoalBar; lê sua configuração e usa as contas de `calculo.py`, compartilhadas com o aviso do Claude. |

Inventário instalado conferido em 08/10: **Review Heatmap (Glutanimate), Anki GoalBar (moritzvitt), Advanced Browser, VS Code For Anki e AnkiConnect são add-ons de terceiros e ficam separados**. Não renomeá-los nem empacotá-los como autoria NEBLI. Ajustes próprios de integração podem entrar como módulos NEBLI; dependências externas devem ser identificadas separadamente.

## Revisão

**r** (desde 26/11; antes era Shift sozinho) marca **formatação ruim** — negrito, sublinhado, cloze e IO — e pede a revisão dos destaques de todo o deck de origem (tag `NEBLI::comando::destaques::<cid>::<did>`). Outro r no mesmo card desmarca. O comando “dois ou mais problemas” saiu: Davi usa o **c**. Shift voltou a ser só modificador. O aviso do **q** diz: “Imagem inadequada (ausente, poderia ter duas, inadequada ao card, qualidade ruim…)” e o Claude decide o ajuste pelo contexto.

**V (26/11)** desfaz, de forma cumulativa, a última ação de Davi (resposta, suspensão, enterro, bandeira, comando) e mostra o card dela de novo. Causa do defeito antigo, medida numa cópia da coleção: depois de cada resposta, o complemento renomeava o deck (contagem no nome) e o desfazer nativo pegava “Rename Deck”. Agora a contagem não muda durante a revisão (exceto com a escrita travada), o V descarta esse ruído se houver, e comentário nunca é apagado: o primeiro V reabre o comentário; o seguinte passa por cima mantendo o texto. Testes: `nebli/tests/test_shift_destaques.py`.

## Browse — já aplicado no Anki

- **J** alterna a suspensão dos cards selecionados, substituindo Ctrl+J. Atua na tabela; a busca e o editor continuam recebendo texto normalmente. A ação e o desfazer são os nativos do Anki.
- Coluna **Suspenso** mostra **Sim/Não**, independente da bandeira. Em modo Notas, mostra quantos irmãos estão suspensos sobre o total. Enterrado e suspenso são estados distintos.
- Coluna **Ordem da aula** mostra **somente números**: `01`, `02`, `03`… sem `bt03`, `an07` ou nome do bloco.
- Card compartilhado mantém uma posição por aula e uma única identidade/histórico. Na consulta de uma aula, mostra sua posição no contexto dessa aula. Quando não há um contexto de aula resolvido, exibe as posições numéricas distintas separadas por ` | `.
- Os identificadores internos de aula continuam necessários para não misturar posições de aulas diferentes; não aparecem na coluna. Salvar a posição por associação card–aula é obrigatório em toda geração/atualização.
- A ordenação padrão é numérica pela aula, com o cabeçalho correspondente. Uma escolha manual de outra coluna é respeitada durante a consulta. Não alterar vencimentos/histórico para simular essa ordem.

Implementação atual: [ordem.py](nebli/ordem.py), [anki_addon.py](nebli/anki_addon.py). Os três módulos continuam instalados separadamente até a consolidação final.

## Preparação necessária para compartilhar

1. Empacotar a lógica hoje carregada do repositório local. O amigo não pode precisar do caminho `/Users/davisousa/NEBLI` nem do projeto de produção.
2. Configuração única, com funções identificáveis e ativáveis. Preservar preferências existentes na migração e não impor a rotina pessoal de Davi a novos usuários.
3. Migrar com backup a base de explicações e configurações dos três módulos; evitar hooks/atalhos duplicados e permitir retorno à instalação anterior.
4. Separar o **leitor de Tabs** do processo de geração. Hoje as explicações ficam em SQLite local por card; instalar o add-on sozinho não transfere nem gera as explicações dos decks dos amigos. Definir exportação/importação com identidade verificada antes de prometer compartilhamento dos Tabs.
5. Não incluir coleção, comentários, histórico, credenciais, logs ou caminhos pessoais no pacote público. Recursos de deck e programa são entregas distintas.
6. Gerar um `.ankiaddon` versionado, instruções de instalação/atualização e inventário do que está incluído.
7. Testar instalação limpa, atualização, migração, colisão com os módulos antigos, Browse, edição de texto, desfazer, suspensão com bandeira, irmãos e cards compartilhados. Validar nos sistemas suportados; teste no Mac não comprova Windows nem AnkiDroid.

## Estado e aceitação

- [x] Inventário dos três add-ons próprios e dos terceiros.
- [x] J e coluna de suspensão aplicados e verificados na interface real.
- [x] Rótulo da ordem alterado para números; testes de posição por aula compartilhada.
- [ ] Unificação dos módulos e configurações.
- [ ] Migração da base de Tabs e distribuição independente do repositório.
- [ ] Pacote `.ankiaddon` e teste em perfil limpo.
- [ ] Entrega para compartilhar com amigos, ao final da campanha.

Evidências do Browse e limites dos testes: `arquivos-trabalho/auditoria-browse-2026-10-08/` e `arquivos-trabalho/auditoria-uc08-provas-2026-10-08/`. Não marcar pacote pronto com base neste documento.


## Estudo de um deck com um clique (11/10/2026)
Na tela de baralhos, engrenagem do deck → **NEBLI: estudar tudo deste deck (prova)**: cria (ou reconstrói) o filtrado `NEBLI · <deck>: estudo para prova`, fora da árvore NEBLI, com todos os cards do ramo **menos os suspensos e os enterrados** (desde 05/11; os enterrados permanecem enterrados), **reagendando pelo FSRS** (o estado de memória dos cards se atualiza a cada resposta). Sem mexer em configuração; para encerrar, Excluir o filtrado (os cards voltam às aulas). Resíduo da versão de 04/11: a suspensão original era registrada no perfil antes da liberação temporária exigida pelo Anki e restaurada automaticamente ao retornar ao deck de origem, fora da revisão. O registro sobrevive a reinício; requer este add-on ativo no computador de origem e não é sincronizado pelo AnkiWeb. O recálculo FSRS preserva a suspensão. Inclusão disponível também ao acionar em um subdeck; a interface ainda precisa ser conferida no Anki vivo. **NEBLI: recalcular memória FSRS deste deck** recalcula estabilidade e dificuldade dos cards já revisados a partir do histórico. Testado em 11/10 pelo gatilho `arquivos-trabalho/anki-acao-pedido.json` ({"acao": "estudar"|"memoria", "deck": "<nome canônico>"}); o item de menu precisa de **reiniciar o Anki uma vez** (o carregador `__init__.py` mudou).

## Tela de baralhos e Browser (11/10/2026, F-20261011-CLAUDE-04/05)
- **Nome da aula em negrito** e os números `(total|ativos|novos)` sem negrito; **deck todo suspenso** (ativos = 0) aparece em **vermelho**. Feito no HTML da tela de baralhos (`deck_browser_will_render_content`), sem renomear nada.
- **Apagar no Browser renumera a ordem**: ao apagar notas, as posições `NEBLI::ordem::<curto>-NN` seguintes da mesma aula descem para fechar o buraco (`notes_will_be_deleted` + `operation_did_execute`). Agendamento, bandeiras e conteúdo não mudam.
- Os ganchos novos estão no carregador `anki-addon/nebli_decks/__init__.py`: **reiniciar o Anki uma vez**; a lógica (`nebli/anki_addon.py`) se recarrega sozinha.

## Atualização12/11: projeção, contagem única e ordem de estudo

O módulo `nebli/projecao_stats.py` registra a extensão na janela moderna de estatísticas pelo carregador `nebli_decks`. Já carregado no Anki local; abrir Estatísticas mostra o painel junto ao Future Due. Arquivos `projecao.py` e `projecao_stats.js` devem acompanhar o repositório ao distribuir. Instalação geral existente: `python3 -m nebli.decks instalar-addon`.

Novos/dia ajustável; horizontes30/90/365dias. Barras de cards/dia e curva de revisões acumuladas, com estoque finito de novos não suspensos. Respeita o recorte textual da janela e inclui atrasados no primeiro dia. Usa distribuição empírica de intervalos por faixa do intervalo anterior, com180dias de histórico. Exige30revisões e5graduações; sem amostra informa insuficiência, sem fabricar previsão. Não simula FSRS nem repetições intradiárias de aprendizagem. Não grava a coleção. Captura real e diagnóstico em `arquivos-trabalho/farmaco-pipeline-2026-11-11/`.

Títulos mostram união por origem+ordinal em total|dessuspensos|novos, sem somar de novo cópias da mesma origem/associações. Ordinais diferentes continuam cards diferentes; igualdade semântica entre origens diferentes exige curadoria.

Estudar tudo para prova: novos aleatórios, revisões por vencimento; suspensos/enterrados continuam fora. Preset raiz NEBLI mantém reviewOrder0 e coleta por deck/notas aleatórias, com apresentação em ordem de coleta para colocar Etimologia primeiro. O limite da Etimologia continua2novos/dia. Fila nativa conferida: os dois primeiros novos são Etimologia.

## Atualização12/11 (Claude): projeção pelo uso real, visual nativo (F-20261112-CLAUDE-04)

Substitui o painel anterior. `nebli/projecao.py` › `observe` mede na janela escolhida (30/60/90 dias, botões na tela) o padrão real do recorte: novos começados por dia, respostas por dia, respostas por card de revisão no dia e por card novo no 1º dia (erros e aprendizagem incluídos); `project_usage` projeta **revisões por dia** supondo que Davi segue começando novos no mesmo ritmo e revisa tudo que vence todo dia (intervalos observados; 180 dias de histórico só se a janela tiver menos de 30 revisões). Sem meta digitada, sem curva acumulada. `projecao_stats.js` copia em tempo real as classes do cartão, título, subtítulo, botões e tooltip dos gráficos nativos; barras empilhadas (revisões dos cards já estudados em `--state-review`, aprendizagem dos novos em `--state-new`), linha tracejada com a média real de hoje, tooltip ao passar o mouse (data, total e composição) e resumo: hoje, novos/dia, daqui a 1 mês/3 meses/1 ano, média e pico do período, estoque de novos. A ponte recarrega também `projecao.py`; `anki_addon.tick` vigia os dois arquivos. Testes: `nebli/tests/test_projecao_uso.py`. Conferido com cópia de leitura da coleção e render invisível nos temas claro/escuro e em 420 px.

## Atualização 20/11 (Claude): projeção pelo FSRS, card a card (Davi: "a matemática não bate")

Substitui o painel de 12–15/11 (cópia e hashes em `arquivo/2026-11-20-projecao-antiga/`). Motor `nebli/projecao_fsrs.py` (puro, sem aqt); ponte `nebli/projecao_stats.py` (cálculo em segundo plano com `mw.taskman`, a página pergunta a cada 0,8 s, resultado guardado até mudar revlog/suspensões); tela `nebli/projecao_stats.js`. Plano, diagnóstico e números: `arquivos-trabalho/addon-projecao-2026-11-20/PLANO.md`.

- **O que simula:** cada card ativo do NEBLI a partir do estado do FSRS-6 (parâmetros de cada preset; reprodução do revlog confere com o S do Anki em 99,7%), notas de Davi medidas em 28 dias (1ª nota, passos curtos, lembrou), intervalos com o fator que o Anki de fato aplica sobre a fórmula (≈1,3–1,4×; "Bom" de 1 dia vira 2), correção da 1ª revisão depois de aprender (onde o FSRS erra para cima), dias pulados, suspensão por idade do card (Kaplan–Meier: 72% seguem ativos aos 30 dias) e suspensão ao ver (13%). 10 rodadas; faixa = P10–P90 das médias semanais.
- **Cenário:** fila atual no ritmo medido (novos/dia editável) + blocos fechados que Davi marcar (UC01 P1…, UC02 P1…, UC07 P1…). Novos acabam → a carga cai. Unidade: revisões/dia (respostas), NEBLI inteiro; "só a busca acima" filtra.
- **Resumo:** próximos 7 dias, pico e data, quando os novos acabam, 30 dias depois, fim do período, quantos novos/dia cabem no teto (400/500/600) e revisões/dia por novo/dia depois de 1 ano.
- **Teste contra o passado** (no próprio painel): parte de 28 dias atrás com os novos que Davi de fato começou; erro total −3% (14–35 dias: −7% a 0%), semanas ±15%. Semanas de prova ficam abaixo (estudo de suspensos para a prova não está na agenda).
- Linha de comando sobre cópia de leitura: `python3 -m nebli.projecao_fsrs conferir|backtest|projetar`. Testes: `nebli/tests/test_projecao_fsrs.py`. `nebli/projecao.py` antigo fica porque testes antigos o importam.

## 20/11 — Painel de projeção REMOVIDO (Davi)

"Não é para ter limite, porque vou colocar mais cards com o tempo / ficou ruim, só apaga o addon de stats como um todo do anki." As duas seções de projeção acima são histórico: não há mais painel nas Estatísticas. Código e testes em `arquivo/2026-11-20-projecao-removida/` (com hash); o `tick` só desliga ganchos ainda registrados na sessão aberta.

## Proposta de distribuição — 20/11

Davi quer um complemento NEBLI com os módulos próprios e os comandos, além de acesso aos Tabs para outras pessoas. O primeiro teste deve usar uma aula pequena em um segundo perfil do Anki, com pelo menos uma nota de vários clozes e uma figura liberada para redistribuição.

1. **Um complemento de computador.** Reunir Atalhos, Decks e Browser, Explicações e Metas no mesmo pacote modular. Preservar o perfil de comandos de Davi e oferecer teclas configuráveis para os demais usuários. Empacotar as dependências próprias e substituir as dependências do checkout local por configuração do complemento. A versão distribuível usa operações nativas do Anki e deixa os gatilhos de desenvolvimento no repositório. Migrar configuração e cache locais com backup e impedir hooks duplicados dos módulos antigos.
2. **Tabs em pacotes por aula ou UC.** O leitor importa uma versão do conteúdo e abre a explicação offline. O exportador leva somente texto, media autorizada, texto alternativo, crédito e metadados de identificação e versão. Logs, comentários pessoais e histórico ficam na instalação de origem. Para identificar os cards depois da importação, pilotar GUID da nota mais ordinal do card e hash dos campos de conteúdo. Para os decks distribuídos pelo NEBLI, adotar um identificador estável próprio se o piloto encontrar divergências de GUID ou ordinal. Cada irmão recebe sua própria explicação. O fluxo de produção continua no NEBLI. [Formato de decks e regras de atualização do Anki](https://docs.ankiweb.net/importing/packaged-decks.html)
3. **Beta e upload.** Testar instalação limpa do `.ankiaddon`, atualização do pacote de Tabs, migração dos quatro módulos, preservação do agendamento e leitura de imagem em outro perfil. Depois validar macOS, Windows e Linux antes de anunciar suporte. Usar o arquivo `.ankiaddon` para a beta e a própria página de add-ons do AnkiWeb para o upload da versão aprovada. [Empacotamento e upload na documentação do Anki](https://github.com/ankitects/anki/blob/main/docs-site/addons/sharing.mdx)
4. **Acesso no celular e no navegador.** Prototipar um botão “Explicação” no verso dos modelos distribuídos pelo NEBLI, com o conteúdo e a mídia da aula disponibilizados pelo deck. Testar a seleção do irmão correto e a abertura offline no AnkiDroid e no AnkiMobile. No AnkiDroid, testar a associação à Ação do usuário para controle. Verificar no AnkiWeb antes de anunciar acesso pelo navegador. [Sincronização de mídia](https://docs.ankiweb.net/syncing.html) · [Ações do usuário do AnkiDroid](https://docs.ankidroid.org/#user-actions)

As imagens do Kenhub usadas nas explicações pessoais de Davi têm uso interno. Na versão compartilhada, usar figuras próprias, de licença aberta compatível ou com autorização para redistribuição. Essa conferência também vale para as fontes incorporadas nos decks.
