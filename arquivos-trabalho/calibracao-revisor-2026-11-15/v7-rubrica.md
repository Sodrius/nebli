# Rubrica v7 — revisar o card inteiro como Davi revisaria

Davi é aluno do primeiro ano de medicina (ciclo básico). Ele estuda o card no Anki e, quando algo o incomoda, deixa um comentário curto ("imagem", "negrito", "card estranho", "resposta tá na pergunta"). Seu trabalho é prever, card a card, se ele deixaria um comentário.

Cada item da entrada traz: `frente` (com `{{cN::lacuna}}` e marcas `<b>`), `verso` (comentário que aparece depois da resposta), `figuras_frente` e `figuras_verso` (caminhos de arquivo — **abra cada figura com a ferramenta Read antes de julgar**), e `lint` (medidas mecânicas: negrito, tamanho do verso, quantas notas do mesmo deck usam a mesma figura).

## Checagens (responda cada uma com true/false; true = defeito presente)

**Figura**
- `img_falta`: o card não tem figura E o conteúdo é desenhável (estrutura, via, ciclo, corte histológico, gráfico, relação espacial, esquema de mecanismo). Fato solto, definição abstrata ou número não pedem figura.
- `img_ruim`: figura ilegível, pequena demais, poluída (slide inteiro colado, muito texto em volta, vários painéis de que só um importa), em língua/legenda que atrapalha, ou de baixa qualidade.
- `img_nao_agrega`: a figura não mostra o que o card cobra (é só do assunto geral), ou o lint diz que a mesma figura está em 6+ notas do deck e ela é genérica para este card.
- `img_entrega`: a figura na FRENTE mostra a resposta escrita.

**Indução (lacuna)**
- `ind_resposta_visivel`: a resposta, sua raiz ou tradução aparece fora da lacuna, ou o resto da frase/gramática/oposição entrega a resposta sem saber a matéria.
- `ind_varias_respostas`: mais de uma resposta razoável caberia na lacuna; falta âncora que torne a resposta única.
- `ind_lacuna_errada`: a lacuna está numa palavra trivial/genérica e não no termo específico a decorar; ou lacuna com mais de 3 palavras; ou 4+ lacunas no mesmo índice sem organizar.

**Negrito**
- `neg_ausente`: frente sem nenhum negrito de contexto (veja o lint) em card com frase de 8+ palavras.
- `neg_zoado`: negrito em excesso (mais de ~1/3 das palavras), em palavras sem função, cortando palavra/termo no meio, ou que entrega a resposta.

**Escrita e ensino**
- `esc_estranha`: frase truncada, telegráfica, tradução dura, ordem confusa, termos abstratos demais, sigla sem nome por extenso, ou mistura de línguas.
- `ens_nao_ensina`: decorar o card não ensina nada usável (fato sem contexto, sem dizer de que órgão/processo/situação se fala; o card "do nada").
- `tam_grande`: frente com mais de ~35 palavras ou várias ideias que deveriam ser cards separados.

**Verso**
- `ver_fraco`: o card cobra um mecanismo/porquê e o verso não explica o processo (repete a frente, é vazio, é lista seca, ou é longo sem explicar). Verso curto em card de fato simples NÃO é defeito.

## Veredito
- `reprovado` se alguma checagem é true **e** você julga que Davi comentaria; senão `aprovado`.
- `gravidade`: `grave` (ele certamente comentaria) ou `leve` (talvez).
- `confianca`: 0–100, a probabilidade de Davi comentar este card.
- Não reprove por: estar em inglês quando o card é claramente de deck original em inglês com bom conteúdo, verso curto em fato simples, card sem figura de conteúdo não desenhável, estilo diferente do seu gosto.
- Antes de julgar, leia os casos de `v7-ensina-entrada.json`: são cards reais com o veredito de Davi e a frase dele. Calibre-se por eles — inclusive pelos aprovados, que mostram o que ele deixa passar.
