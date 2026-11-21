# Revisão profunda deck a deck — UC02, depois UC01 (preparada em 20/11/2026)

Davi, literal (20/11, F-20261120-CLAUDE-11):

> prepara uma revisão deck a deck que vai cruzar todo o mateirla, avaliar completude do deck (sinto que vários decks ficaram rasos) e consertar tudo
> também vai avaliar autoral para os problemas mais comuns, vai se usar do agente revisor que já temos razoavalmente consolidado como consultor (lembra que o agente é programado para aprender conforme trabalha, com tudo ele deve aprender, algo que deve estar nas instruções dele e deve ser erealizado. deve aprender mt para as próximas sessões stambém).
> ou seja, vamos avaliar: qualidade dos clozes, negrito e sublinhado, qualidade do deck como um todo, qualidade dos IOs, se dá para puxar mais anking daquilo e qualidade das imagens
> prepara para rodar com profundidade para todos os decks da uc02 (e depois da uc01)
> foco nisso da profundidade

É a revisão dos decks entregues do MEMORY §8 (F-20261113-CLAUDE-01/03), agora com o deck vivo como ponto de partida, a auditoria lendo **todo** o material e o revisor aprendendo deck a deck. Não é refazer do zero (MEMORY §1: “a revisão geral sobe o nível partindo do deck vivo”).

## Antes de começar (cada sessão)

1. CLAUDE.md → ESTADO-ATUAL. **Reivindicar o deck** no ESTADO-ATUAL (“Revisão profunda: <deck> com <executor>”) antes de abrir. Uma sessão por deck, e não mexer em deck reivindicado por outra.
2. Leitura inteira nesta conversa: MEMORY, MODELOS-AUTORAL, GUIA-4, pipeline v20, FEEDBACKS novas, **este arquivo** e o [APRENDIZADO-REVISOR](APRENDIZADO-REVISOR.md). Em cada corrida, `exemplares-lidos.json › leitura_aprendizados` com os aprendizados próprios e `python3 -m nebli.leitura registrar <corrida>`: sem isso o `abrir` e o build recusam.
3. Anki: Davi estuda enquanto a revisão roda. Leitura à vontade. Escrita só por `nebli.decks.escrita()`/`rpe_instalar`/`corrige`, numa janela curta por deck, sem tocar a nota em tela, com pelo menos 10 min sem escrever depois. Sync só com Davi ocioso. Tabs seguem pausados.

## O que a revisão julga (as seis frentes do pedido)

| Frente | O que se olha | Onde se registra |
|---|---|---|
| **Profundidade e completude (foco)** | cada página de cada fonte lida → relação → card que obriga a lembrar; cada questão de prova respondida só com os cards; descartes reconferidos | `auditoria.json` |
| Clozes | o teste da derivação (APRENDIZADO-REVISOR, Padrões), resposta única, lacuna no nome que o mecanismo produz, c1+c1 | `qualidade.json` › lacuna |
| Negrito e sublinhado | “direcionar o olhar para aquilo mais importante do card, que deve me chamar atenção ao bater o olho. porém, não pode ter em excesso” (F-20261120-CLAUDE-02; MODELOS-AUTORAL C1/C2) | `qualidade.json` › negrito_sublinhado |
| Deck como um todo | fio da aula na ordem, princípio pesa mais que exemplo, duplicados, organizadores onde a aula compara, clínica ≤ 5% | `qualidade.json` › deck |
| IOs | prévia aberta (`nebli.io_previa`): máscara no alvo certo, uma estrutura por máscara, rótulo com nome mínimo e certo, comentário PT embaixo (C3b), estrutura principal faltando | `qualidade.json` › io |
| AnKing | seções do tema lidas inteiras de novo; todo candidato que serve a um item e não está no deck decidido | `auditoria.json` › anking |
| Imagens | toda figura aberta: real, focal, legível a 390 px, sem crédito/moldura, não repetida, conceito visual sem figura | `qualidade.json` › imagem |

**O que é raso** (MEMORY §8, GUIA-4 §3, memória deck-raso): relação só no verso; processo citado pelo nome sem as etapas; questão de prova que os cards não deixam resolver na ordem do gabarito; página de lâmina de figura sem card; card que descreve sem o porquê; ponto de resumo de veterano sem card; número da apostila ausente do verso que o explica. Pergunta de fecho de cada bloco: “o que um examinador ainda pediria?”.

**O que não fazer:** não encurtar card longo só pelo tamanho (F-20261120-CLAUDE-02: “ainda não vamos encurtar os longos”); não trocar a forma de card bom (MEMORY §2, refinamento); não puxar clínica que a aula não deu; não apagar nota (retirar = suspender com `NEBLI::retirado::<motivo>`); não mexer em comentário, marca, bandeira pessoal ou suspensão de Davi.

## Passo a passo de um deck

Corrida = a pasta original do deck (`arquivos-trabalho/deck-aula-<uc>-…`). Artefatos em `<corrida>/revisao-profunda/`.

0. **Fontes de novo.** Rodar `nebli.fontes buscar <corrida> <termos da aula>` com os termos do `fontes.json` mais sinônimos, e procurar no Drive pessoal material que chegou depois da corrida (provas, resumos de veterano, monitorias). Arquivo novo: copiar, extrair texto, marcar no `fontes.json` como `lido` (e a lista ganha os itens) antes do passo 1.
1. **Abrir:** `python3 -m nebli.revisao_profunda abrir <corrida>`. Grava `plan-instalado.json`, `plan-spec-antes.json` (build do spec intocado), `vivo.json` (notas da aula e associadas, lidas do Anki), `manifesto.json` (toda página a auditar: arquivo da aula inteiro, trecho declarado do material da UC, questões de prova, descartes e achados da busca na UC) e `estado.json` (com o hash do APRENDIZADO-REVISOR).
2. **Passada 1, completude e profundidade** (agente `revisor-mestre`, chamada independente; contrato abaixo). Lê as fontes **antes** da lista, extrai de cada página a relação a reconstruir, e só então procura o card no vivo. Responde cada questão de prova só com os cards. Reconfere cada descarte. Refaz a varredura AnKing do tema.
   Descarte de livro cujo texto já existe em `.cache/fontes/<UC>/` (qualquer UC) vem marcado no manifesto com `texto_na_cache`; o revisor tem de ler e declarar `lido_na_cache: true` (trava desde 20/11: o Marzzoco foi descartado sem leitura na Lipídios, na Aminoácidos e na Glicogênio, e em todas escondia falta).
3. **Decidir e consertar a passada 1** (executor). Cada relação não recuperável e cada questão não reconstruível ganha `decisao` (aceito, ajustado, rejeitado, adiado) e, se rejeitada, motivo (≥ 30 caracteres). Falta vira item novo na `lista.json` e card no `spec.py`: **AnKing primeiro** (seção do tema, `nebli.semantica`, `nebli.busca_acervos`), autoral só para o que o acervo não tem, filho de Modelo (linha no `REVISAO-AUTORAIS.md`), com o porquê na frente. Raso vira frente reescrita com as etapas e o porquê. Prefixo das chaves novas: `rp-`.
4. **Passada 2, qualidade** (o mesmo agente, por SendMessage, com o contexto da passada 1): todo card vivo da aula (autoral, AnKing com edição, IO, compartilhado da aula) nas dimensões da tabela, mais os cards novos e reescritos do passo 3; o deck inteiro na ordem. Para IO, o executor gera antes as prévias (`python3 -m nebli.io_previa <png> <nids…>`) e o revisor abre cada uma.
5. **Decidir e consertar a passada 2.** Correção de texto no `spec.py` partindo do texto **vivo** (a mescla acusa conflito se o vivo mudou e o spec também). IO com máscara errada: `nebli.io_refazer`/`io_novo`. Figura ruim: trocar por figura real (Kenhub sem a figura: outra fonte, F-20261120-CLAUDE-10).
6. **Construir e instalar:** `python3 build.py --delta` (modo de deck já instalado; sem `--delta` o build recusa por “já existe”) → `python3 -m nebli.revisao_profunda mesclar <corrida>` (preserva o que só mudou no vivo; `rpe_instalar` recusa sem isso) → atualizar `revisao.json` (parecer dos autorais novos e alterados com `revisao_feedback`, `plan_hash_final`) e `RELATORIO-ANKING.json` → `python3 -m nebli.gates <corrida> --sem-anki` → `python3 -m nebli.rpe_instalar <corrida>` (cards novos entram suspensos se o deck está suspenso; retirados ficam suspensos com tag) → `python3 -m nebli.reconcilia <corrida>` deve sair limpo.
6b. **Pré-conferência (desde 20/11, depois de 4 decks):** antes do `rpe_instalar`, o conferente independente de formatação lê no `plan.json` os autorais novos e reescritos (frente, verso e figura) com os mesmos critérios do passo 7 e devolve correções. Medido na Pentoses, Lipídios, Depuração e Aminoácidos: 6/14, 14/24, 6/8 e 12/20 das propostas do revisor reprovaram na formatação final, sobretudo por derivação via química geral, raiz ou conta, negrito no tema e figura ilegível a 390 px. Corrigir antes de instalar evita uma volta de reinstalação; o passo 7 continua obrigatório, sobre os campos vivos.
7. **Formatação final** dos autorais novos e alterados por conferente independente (`nebli.formatacao_final` prepara a entrada; parecer em `formatacao-final-parecer.json`). Reprovado → corrige (`nebli.corrige` com `corrigido: false`, que não dessuspende) → plano atualizado → conferente revê só o que mudou.
8. **Fecho do revisor e aprendizado:** o executor manda ao mesmo agente (SendMessage) as decisões de todos os achados e o que o conferente de formatação pegou que ele não viu; o agente escreve sua seção no [APRENDIZADO-REVISOR](APRENDIZADO-REVISOR.md) (mínimo 3 lições com evidência) e, se houver feedback explícito de Davi, o `revisor-mestre-feedback.json`. Depois `python3 -m nebli.revisor_mestre fechar` se houver `revisor-mestre-entrada.json`.
9. **Relato e trava:** `revisao-profunda/RELATO.md` com as métricas abaixo; `python3 -m nebli.revisao_profunda verificar <corrida>` tem de sair verde (inclui gates com o Anki, formatação final e relatório AnKing). ESTADO-ATUAL, commit só dos arquivos da corrida (`git add -f`; nunca imagem do Kenhub nem `fontes/`), sync se Davi estiver ocioso. Painel da UC: `python3 -m nebli.revisao_profunda painel UC02`.

**Métricas do relato:** cards antes → depois (vivo); páginas auditadas (com conteúdo / sem conteúdo); relações recuperáveis, parciais, só no verso e ausentes **antes** da revisão; questões de prova reconstruíveis antes → depois; descartes errados achados; AnKing novos (e quantos candidatos lidos); autorais reescritos por profundidade; defeitos por dimensão (achados, aceitos, rejeitados); IO corrigidos; figuras trocadas; cards retirados com motivo; lições gravadas no aprendizado.

## Contrato do revisor (o que ele grava)

O agente é o `revisor-mestre` (`.claude/agents/revisor-mestre.md`, regras em `config/revisor-mestre.md`). Ele não escreve no Anki nem no plano. Grava só os dois pareceres e, no fecho, o aprendizado.

`revisao-profunda/auditoria.json` (passada 1):

```json
{"revisor": {"identidade": "modelo/agente", "execucao": "id rastreável"}, "aprendizado_lido_sha": "<estado.json›aprendizado_sha>",
 "unidades": [{"id": "F1 p.3", "estado": "com_conteudo|sem_conteudo|fora", "motivo": "(se sem_conteudo/fora)",
   "relacoes": [{"relacao": "o que Davi tem de reconstruir, como relação", "porque": "mecanismo/condição que a fonte dá",
     "estado": "recuperavel|parcial|so_verso|ausente", "cards": ["chave viva que obriga a lembrar"],
     "proposta": "AnKing nid ou card autoral pronto (frente e verso)", "decisao": "", "motivo_decisao": ""}]}],
 "provas": [{"id": "item da lista", "pergunta": "…", "gabarito": "…", "resposta_pelos_cards": "a resposta escrita só com os cards, citando as chaves",
   "cards": ["…"], "estado": "reconstruivel|parcial|nao", "falta": "…", "decisao": ""}],
 "descartes": [{"arquivo": "F6", "confere": true, "motivo": "lido: só fala de outra aula (p. 3–9 sobre …)"}],
 "anking": {"secoes": ["tags lidas inteiras"], "candidatos": [{"nid": 0, "secao": "…", "decisao": "entra: item X|fora: motivo|ja_no_deck"}]},
 "achados": [{"dimensao": "completude|profundidade|deck", "localizador": "página ou chave", "evidencia": "literal", "impacto": "…",
   "gravidade": "grave|leve", "proposta": "…", "decisao": "", "motivo_decisao": ""}]}
```

`revisao-profunda/qualidade.json` (passada 2):

```json
{"revisor": {…}, "aprendizado_lido_sha": "…",
 "cards": {"<chave>": {"profundidade": "explica|descreve (autoral)",
   "dimensoes": {"lacuna": {"veredito": "ok|defeito", "evidencia": "pista que sobra, alternativa plausível, teste da derivação"},
                 "negrito_sublinhado": {"veredito": "…", "evidencia": "o que o olho pega primeiro e se é o que discrimina"},
                 "verso": {"veredito": "…", "evidencia": "…"},
                 "imagem": {"veredito": "…", "vista": true, "evidencia": "…"},
                 "io": {"veredito": "…", "vista": true, "evidencia": "alvo da máscara, rótulo, comentário"}},
   "proposta": "frente/verso prontos, se defeito"}},
 "deck": {"fio": "…", "duplicados": "…", "organizadores": "…", "peso_principio_exemplo": "…", "imagens": "…"},
 "achados": [{…mesmo formato…}]}
```

IO leva `io` e `imagem`; card de texto leva `lacuna`, `negrito_sublinhado` e `verso` (e `imagem` se tiver figura). A trava confere a cobertura de tudo isso, não o julgamento: “gate verde não prova julgamento”.

## Ordem

**UC02 (27 decks).** Pela suspeita de raso, primeiro os que tiveram menos fonte cruzada e mais autoral, depois o resto:
Bioquímica 11 Pentoses · 15 Lipídios · 19 Depuração · 25 Aminoácidos · 29 Glicogênio → Biologia Molecular 12 Mutação e reparo · 22 DNA recombinante → Embriologia 24 · 26 · 27 → Biologia Celular 02 Diferenciação → Histologia 01 a 10 → Anatomia 01 a 06 (já passaram pelo gate de estruturas em 19/11; aqui a ênfase é profundidade, imagem e IO).

**UC01 (37 decks)** depois, na ordem da `FILA-UC01-UC02.md`. A UC01 já teve revisão pós-entrega em 13/11 (`revisao-pos-entrega.json` em 38 corridas): a passada 1 lê aquele registro e não repete o que ele já resolveu, mas a auditoria das fontes é inteira de novo.

Em paralelo, até três sessões, uma por matéria. Cada sessão reivindica o deck seguinte da sua matéria.

## Prompt para abrir uma sessão

> Revisão profunda dos decks NEBLI (pedido de Davi de 20/11). Leia CLAUDE.md, ESTADO-ATUAL e `flashcards/projeto/REVISAO-PROFUNDA-DECKS.md` e siga a rota: leitura inteira nesta conversa, reivindicar o próximo deck da <matéria> da UC02 no ESTADO-ATUAL, passos 0 a 9 até `nebli.revisao_profunda verificar` verde, e seguir para o próximo deck até eu mandar parar. Use o agente `revisor-mestre` como consultor nas duas passadas e feche cada deck com o aprendizado dele.
