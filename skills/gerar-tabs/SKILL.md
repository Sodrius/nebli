---
name: gerar-tabs
description: Escreve, calibra, preenche ou regenera as explicações abertas com Tab dos cards no Anki NEBLI, inclusive com imagens, fontes, lotes em massa e aprovação de exemplares no chat. Use quando Davi pedir Tabs ou feedback sobre esse material. A criação e a correção das frentes e versos seguem suas rotas próprias.
---

# Gerar Tabs do NEBLI

Na raiz do NEBLI, leia `config/explicacao-tab.md` com o padrão e os cinco exemplares aprovados e as preferências vigentes em `MEMORY.md`. Confira `ESTADO-ATUAL.md` antes de publicar e siga as invariantes de escrita da coleção. Cada card é a unidade editorial. Leia frente, verso e Extra juntos. Em clozes, identifique o ordinal e a resposta exata de cada irmão. Em IO, confira a estrutura que a máscara realmente cobre.

## Qual pedido executar

- **“Gera os Tabs que faltam”**, com ou sem `$gerar-tabs`: quando vier sem recorte, use a coleção de estudo NEBLI e suas associadas. Com recorte, restrinja à aula, deck ou IDs indicados. Rode `python3 -m nebli.explicacoes faltantes [busca]` para obter os IDs dos ausentes, vazios ou marcados para revisão. O inventário separa irmãos sem lacuna e cards indisponíveis. Use somente o array `faltantes` para gerar e faça uma nova leitura após publicar. Um Tab existente em estilo anterior segue disponível. A aprovação para publicar os faltantes vale para aquele pedido.
- **“Refaz estes Tabs”**: use os IDs ou recorte indicados. **“Refaz todos os Tabs”**: siga a campanha de regeneração integral com feedback progressivo. **“Mostra exemplos”**: siga a calibração no chat. A geração automática da rotina dos decks depende da preferência vigente em `MEMORY.md`.

## Escrever no padrão

- Primeiro parágrafo em prosa, sempre sobre a **palavra, estrutura ou relação exata** que o cloze esconde. Nomeie-a e explique-a já naquele parágrafo, com o contexto específico necessário. **Nunca reescreve a frase do card** e **nunca inventa ligação causal** (Davi, 26/11): o gerador recusa e refaz quando o 1º parágrafo tem > 45% de palavras do card, copia 7 palavras seguidas dele ou não declara em `abertura_nova` ≥ 2 fatos novos presentes nele (`explicacoes.problema_abertura`, testes em `nebli/tests/test_tab_abertura.py`). “Porque/por isso” só com a ligação sustentada pela fonte; convenção se apresenta como convenção.
- Leia o primeiro parágrafo por inteiro. Cada frase deve esclarecer o alvo com informação sustentada pelas fontes. Corte a paráfrase do card onde ela aparecer, inclusive depois de uma boa definição. Em cada parágrafo seguinte, confira todas as afirmações e relações, até a conclusão.
- Desenvolva o mecanismo como um todo quando o tema for mecanístico. Apresente fatos, marcos e associações concretas. Explique os elos que se sustentam e deixe explícito o que é hipótese. Em cards de identificação ou comparação, uma descrição precisa já é uma boa explicação.
- Reserve o **último parágrafo** para um aprofundamento de um único tema lateral menor e diretamente ligado ao alvo. Desenvolva-o em profundidade, com detalhe físico, anatômico, molecular ou experimental pertinente. Use cerca de quatro parágrafos substanciais em média. Tópicos podem substituir um bloco central quando ajudem a ler uma sequência, um trajeto ou uma comparação.
- Use negritos curtos dentro dos parágrafos, da abertura ao aprofundamento. Em parágrafos densos, destaque duas ou três informações distintas quando isso ajudar a escanear o raciocínio, como o alvo, um elo ou condição e a consequência. Use `**trecho curto**` no corpo. Os rótulos dos tópicos podem receber negrito, junto com o detalhe que importa no item.
- Confira as referências que sustentam o mecanismo ou a associação lateral. Entregue título curto e URL no campo separado `fontes` do gerador. O leitor mostra o rodapé em fonte pequena. No chat, coloque as fontes juntas abaixo do último parágrafo de cada candidato.
- Use imagens quando elas esclareçam o alvo, com a mesma curadoria dos cards NEBLI. Priorize o verso ou a mídia já conferida quando mostrarem a estrutura ou a relação exata. Avalie vista, destaque, tamanho e legibilidade. Vincule a imagem da mídia por ID de card com `python3 -m nebli.explicacoes anexar-imagem`, fornecendo um texto alternativo. Para material compartilhável, confira a licença de redistribuição conforme o guia.

## Calibrar pelo chat

Quando Davi pedir exemplos para aprovar, use pares reais card + Tab e apresente reescritas completas numeradas. Feche o texto de cada proposta no aprofundamento lateral. Guarde em `config/explicacao-tab.md` o exemplar aprovado com ID do card, texto e o que Davi aprovou. Use os comentários para corrigir a regra que falhou. Aguarde a aprovação das reescritas quando ela for a condição do pedido.

## Preparar e executar lotes autorizados

1. Determine o escopo e conte os cards no Anki. Para preencher ausentes, separe os Tabs já válidos. Para regeneração total autorizada, inclua os antigos válidos também. Irmãos sem lacuna própria ficam identificados como vazios. Leia as fontes curriculares pertinentes. Organize cada lote em torno de um assunto e prepare um JSON com `[{"titulo": "...", "url": "https://...", "trecho": "resumo dos fatos sustentados, com seção ou figura"}]`. Inclua material para o alvo e para os aprofundamentos candidatos.
2. Faça backup do SQLite de Tabs e gere em uma base de trabalho. Use `python3 -m nebli.explicacoes gerar '<busca>' --base <base.sqlite> --fontes <fontes.json>` com lotes retomáveis. Para preencher ausentes, use buscas `cid:<id1>,<id2>` por tema, a partir do inventário, em uma base de trabalho separada. Use `--refazer` quando o escopo autorizar a troca de Tabs válidos. Registre cotas, falhas e recusas para retry direcionado.
3. Confira a correspondência de cada referência com as afirmações que ela sustenta. Revise a qualidade editorial contra cards reais, com amostra por tipo e revisão individual de casos ambíguos. Leia por inteiro cada Tab da amostra e confronte as afirmações e as relações causais de cada parágrafo com a fonte. Verifique se os destaques carregam informação e se as figuras são úteis. Checagem mecânica de formato e URL não certifica conteúdo.
4. Para publicar IDs conferidos, use `python3 -m nebli.explicacoes publicar-base <base.sqlite> <ids.json>`. Use `--substituir` quando tiver autorização para atualizar Tabs válidos. Publique em janela curta, com proteção da nota em tela e verificação do hash; mantenha imagens válidas ligadas ao card. Confira a cobertura viva após publicar, retomando apenas o que falta. Relate números de publicados, figuras, revisões efetivamente lidas e pendências reais.

Para a regeneração integral, siga a seção “Regeneração integral com feedback progressivo” de `GUIA-EXPLICACOES-TAB.md`. A campanha começa quando Davi liberar e houver tokens. Mostre o resultado do lote enquanto ainda há espaço para corrigir o padrão, incorpore o feedback à próxima rodada e retome pela fila registrada, mesmo se a versão do prompt mudar.
