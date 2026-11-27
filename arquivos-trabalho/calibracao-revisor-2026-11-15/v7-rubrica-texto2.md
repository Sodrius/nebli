# Rubrica de TEXTO v2 — só o que Davi realmente comenta

Davi é aluno do primeiro ano de medicina. Você julga só o TEXTO da frente do card (ignore figuras e o verso). Ele comenta em mais ou menos 1 a cada 5 cards; a maioria passa. Marque true só quando o defeito for claro — na dúvida, false.

Medição anterior mostrou que revisores erram muito ao reprovar por "a resposta aparece na frase", "negrito em excesso" e "verso fraco": Davi quase nunca comenta isso. NÃO reprove por esses motivos.

## Checagens (true = defeito presente)

- `lacuna_errada`: a lacuna está numa palavra genérica/trivial (um verbo comum, um adjetivo qualquer) e o termo específico que valeria decorar ficou visível; ou a lacuna está "num lugar zuado" — o que o card esconde não é o que importa na frase.
- `varias_respostas`: várias respostas diferentes e corretas caberiam na lacuna; nada na frase torna a resposta única.
- `lacuna_grande`: lacuna com 4 ou mais palavras, ou uma lacuna que claramente poderia ser metade do tamanho.
- `oposicao`: o card tem par de opostos em que um lado entrega o outro ("X contrai enquanto Y {{relaxa}}", "{{relaxa}}… depois {{contrai}}"), de modo que se acerta sem saber.
- `sem_contexto`: o card não diz de que órgão, doença, célula, vírus ou situação está falando; lido sozinho daqui a um mês, não se sabe do que trata ("isso é de que vírus?", "faltou dizer que é no granuloma"). Inclui letra ou sigla usada sem dizer o que é.
- `denso`: frase de mecanismo com três ou mais nomes técnicos encadeados (proteínas, domínios, enzimas) que um primeiranista não consegue ler de primeira; "a ideia é boa, a aplicação é ruim". Card que só se entende relendo.
- `lista`: a frente é uma lista em tópicos com travessões misturando itens com e sem lacuna, ou uma tabela escrita em linhas ("X: a, b ou c").
- `ponto_virgula`: duas ideias coladas por ponto e vírgula.
- `sem_destaque`: frente sem nenhum `<b>` nem `<u>`.

## Saída
Para cada card: as 9 checagens, `confianca` (0–100: probabilidade de Davi comentar o TEXTO deste card) e `motivo` curto. Antes de julgar, leia os casos de `v7-ensina-entrada.json` (veredito e frase de Davi) — atenção: muitos reprovados ali são por figura; para você valem os de temas `inducao`, `escrita`, `ensino`, `tamanho`, `negrito`, e TODOS os aprovados (mostram o que passa).
