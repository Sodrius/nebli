# Aprendizado do revisor (cumulativo)

Arquivo único em que o revisor do NEBLI (Revisor Mestre, auditor de completude e conferente de formatação) acumula o que aprendeu revisando decks. Pedido de Davi (20/11, F-20261120-CLAUDE-11): “o agente é programado para aprender conforme trabalha, com tudo ele deve aprender […] deve aprender mt para as próximas sessões também”.

Complementa e não substitui a rubrica calibrada (`config/revisor-calibrado.md`, tirada dos comentários de Davi), o MODELOS-AUTORAL (o que é um bom card) e o [APRENDIZADO-COMENTARIOS](APRENDIZADO-COMENTARIOS.md) (rodadas de comentários). A fala de Davi vale mais que qualquer lição daqui. Lição daqui é o que o revisor viu acontecer, não opinião de Davi.

## Na abertura (todo revisor, todo deck)

1. Ler este arquivo inteiro: primeiro **Padrões consolidados**, depois as três últimas seções de deck e toda seção da mesma matéria.
2. Declarar no parecer `aprendizado_lido_sha` = o `aprendizado_sha` do `revisao-profunda/estado.json` (o hash deste arquivo quando a revisão abriu). A trava (`nebli.revisao_profunda verificar`) recusa o parecer sem isso.
3. Procurar ativamente, no deck novo, cada defeito que já escapou antes (seção “Escapou”). Repetir um escape já registrado é a falha mais cara.

## No fecho (depois que o executor decidiu os achados)

O executor devolve ao mesmo revisor (SendMessage, mesmo contexto) a decisão de cada achado e o que ele mesmo achou depois. O revisor escreve aqui uma seção `## <data> — <nome da corrida>` com **no mínimo 3 lições** (a trava conta). Cada lição é um bullet de pelo menos 120 caracteres que termina em `(dimensão; chave ou nid)` e diz:

- **Acerto confirmado:** padrão que o revisor apontou e o executor aceitou. Diz como reconhecer o padrão de novo.
- **Alarme falso:** achado rejeitado pelo executor, com o motivo. Diz o que **não** apontar da próxima vez e por quê. Preservar o que é bom vale tanto quanto achar defeito.
- **Escapou:** defeito que o revisor não viu e alguém viu depois (executor, conferente de formatação, Davi). É a lição mais importante: diz qual teste teria pegado.
- **Raso achado:** relação da fonte que o deck não deixava reconstruir (página, questão de prova, ponto de resumo). Diz que tipo de página o planejamento costuma pular nesta matéria.
- **AnKing:** seção ou palavra de busca que rendeu cards que a corrida original não tinha.

Dimensões: `lacuna`, `negrito_sublinhado`, `verso`, `profundidade`, `imagem`, `io`, `organizador`, `deck`, `completude`, `anking`, `processo`.

**Promoção:** lição que aparece em três decks diferentes sobe para **Padrões consolidados**, com as três referências. Padrão consolidado que contraria a fala de Davi é apagado e anotado como erro. Feedback explícito de Davi entra também em `revisor-mestre-feedback.json` (regra em `config/revisor-mestre.md`). Silêncio, suspensão ou hipótese nunca viram opinião de Davi.

## Padrões consolidados

- **O teste da derivação pega o defeito que mais escapou.** Em 20/11, quinze cards aprovados pelo revisor antes da instalação (Histologia 09, Biologia Celular 02, Depuração) tinham a resposta derivável do próprio texto, e só o conferente de formatação viu. Para cada lacuna, tape-a e procure: (1) a raiz da resposta em outra palavra da frente (oligo → few, dendrite → axodendritic); (2) a resposta por oposição a algo dito na mesma frase (jumps → continuous); (3) uma expansão entre parênteses que dá o nome (Pax4 (paired box 4)); (4) o número da resposta nos dados do enunciado; (5) a resposta deduzível do resto do texto sem saber o conceito (hyperventilation → lungs). Qualquer um desses é defeito, mesmo com o resto do card bom. (lacuna; hi09-oligo-poucos, hi09-saltatoria, bc02-pax4, bq19-exemplo-livro, bq19-adaptacao-cruzada)

## 20/11/2026 — fechamento da UC02 (formatação final de Histologia 09, Biologia Celular 02 e Depuração)

Seção semente, escrita pelo executor a partir dos pareceres do conferente independente e das correções aplicadas (pastas `deck-aula-uc02-hi09-nervoso-2026-11-20`, `deck-aula-uc02-bc-diferenciacao-2026-11-20`, `deck-aula-uc02-bq25-depuracao-2026-11-17`, arquivos `corrige-formatacao*.json` e `formatacao-final-parecer.json`).

- Escapou: a frente “Axon to dendrite: {{c1::axodendritic}} / Axon to axon: {{c1::axoaxonic}}” entregava a resposta pela pista de cada linha. O certo foi descrever o alvo pela função (“Terminal on the receiving branches of another neuron”), que obriga a lembrar o nome sem soletrá-lo. Em organizador de tipos por critério, a pista da linha não pode conter a raiz da resposta. (lacuna; hi09-sinapse-tipos)
- Escapou: “Neurons in the brain {{c1::rarely divide}} … a process called gliosis” punha a lacuna numa expressão sem resposta única (do not divide, cannot divide, postmitotic) e deixava o termo-chave visível. A lacuna vai no nome que o mecanismo produz (gliosis), e a causa fica visível como pista. (lacuna; hi09-gliose)
- Escapou: verso com metatexto (“The course calls it the trigger zone”) e verso que repete a frente palavra por palavra (“It branches mostly at its end”). Ler o verso perguntando se ele acrescenta algo e se fala do conteúdo, não da aula. (verso; hi09-cone-implantacao, hi09-axonio)
- Escapou: organizador com seis lacunas em duas listas de três solutos sem ordem fixa, cujo verso ainda dizia que cálcio e glicose também pertenciam a uma das listas (lista que não fecha). Quando a lista é aberta, os itens ficam visíveis e a lacuna vai no comportamento que os separa. (organizador; bq19-nao-regulado)
- Escapou: “clears a substance {{c2::faster}} … net {{c1::secretion}}” tinha duas lacunas de índices diferentes na mesma frase, e uma entregava a outra (C4b). Ao ver c1 e c2 na mesma frase, testar se cada uma sobrevive sem a outra; se não, fica uma lacuna só. Ao tirar o c2, o card vazio sai com “Esvaziar cards” (autorizado por Davi em 20/11 para cards nunca estudados). (lacuna; bq19-secrecao)
- Alarme falso evitado (preservar): raiz comum entre a palavra da frente e a resposta não é defeito quando a frente traz o termo-base e a resposta é o derivado que ele não entrega (nucleus × nucleolus, axon × mesaxon, neurons × interneurons). Só é defeito quando a frente contém o afixo que distingue a resposta. (lacuna; hi09-nucleo-neuronio, hi09-mesaxonio)
- Processo: refazer o plano a partir do spec desfaz correção feita só no vivo, porque `rpe_instalar` sobrescreve todo campo diferente quando o card não tem revisão, e decks suspensos não têm revisão. Na revisão profunda, `nebli.revisao_profunda mesclar` depois de todo build; testado na Histologia 09, preservou exatamente os 7 campos corrigidos no vivo. (processo; hi09-plan)
