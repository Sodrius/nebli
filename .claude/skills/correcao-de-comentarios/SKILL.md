---
name: correcao-de-comentarios
description: Corrigir comentários, comandos, bandeiras vermelhas e Tabs ruins de Davi no Anki NEBLI, aprender com gosteis/melhorei e atualizar MODELOS-AUTORAL e regras para os próximos decks. Use quando Davi pedir a rodada de comentários, "corrige os comentários", analisar os cards de hoje ou aprender com suas marcações; não aciona revisão pós-prova nem gera a próxima aula por conta própria.
---

# Correção de comentários NEBLI — exemplar primeiro, por família

Mesma versão em `.claude/skills/`, `skills/` e `~/.codex/skills/correcao-de-comentarios/SKILL.md`.

**O que Davi quer:** cada card corrigido fica parecido com o exemplar da sua família, e cada rodada deixa os próximos decks melhores (04/12: “cada vez que eu rodar a skill de arrumar comentários, seja feito um feedback para um banco que vai […] influir nos próximos decks […] se são 10 comentários com o mesmo erro, nem sempre todos esses precisam virar parte do banco […] mas uma parte sim”). Lacuna e negrito não se justificam por escrito: têm de existir e ser bons como os do Modelo.

Projeto `/Users/davisousa/NEBLI`. Ler CLAUDE.md, ESTADO-ATUAL (não regravar nid de rodada de outro executor), MEMORY e a [CARTILHA](flashcards/exemplares/CARTILHA.md). Davi está no Anki: nunca a nota em tela nem irmãos; escrita só por `nebli.decks.escrita()`. O pedido autoriza a rodada; não apagar nota nem mexer em FSRS/agenda.

## Gastar pouco

Até ~60 itens o principal faz sozinho; acima, no máximo 3 agentes Sonnet, uma família cada. Texto antes de figura. Script para o mecânico. Diagnóstico uma vez por família. Sem dump de deck, sem polling.

## Passos

1. **Abrir.** `arquivos-trabalho/comentarios-AAAA-MM-DD[letra]`; `python3 -m nebli.rodada_comentarios abrir <pasta>`; `python3 -m nebli.leitura registrar <pasta>`. Remarcação é reincidência: reler antes e depois (`nebli.historico_comentarios <nid>`) e escrever `reincidencia.o_que_passou` e `diferenca_agora`.
2. **Famílias pelo defeito.** Ler a fala literal e o card inteiro. Para cada família, achar no banco a que já existe (`nebli.banco_exemplares buscar <termo>`, `familia <id>`) e o exemplar a copiar (`ver <nid>`). `familias.json`:
   ```json
   {"negrito-no-tema": {"nids": [111, 222], "modelo": {"tipo": "T4", "nid": "1793784423639"}, "anti": "1794491889492",
     "diferenca": "o que o Modelo faz que o card não faz",
     "criterio_lateral": {"texto": "como reconhecer o defeito em outro card", "dimensao": "negrito"},
     "similares": {"busca": "como procurou irmãos do defeito", "nids": [333], "corrigidos": []},
     "banco": {"id": "negrito-sem-excesso-nem-tema", "casos": ["111"], "porque_estes": "mostra o defeito em organizador, que o banco não tinha"}}}
   ```
   Família que o banco não tem: `banco` leva também `dimensao`, `prioridade` (1–3), `regra` e `fala`. **Nada entra sem revisão:** criar família ou trocar `regra`, `modelo` ou `anti` exige `banco.revisao` = {identidade, execucao, veredito: "ok"} de um agente independente que abriu os cards, e `prova_modelo`/`prova_anti` copiados de uma fala de Davi sobre aquele nid. Depois `python3 -m nebli.rodada_comentarios familias <pasta>`.
3. **Corrigir copiando o exemplar:** onde o Modelo põe contexto, pista, lacuna, destaque e verso, o card passa a fazer igual. Tapar a lacuna e tentar responder. Reescrito leva `modelo` (nid que está no banco); imagem leva `comandos_evidencias.imagem` com `alvo_visivel` e `melhora`. Conteúdo faltando: vivo inteiro → AnKing → autoral. Pedido de organizador cria nota nova. Nota AnKing com conteúdo mudado: `RELATORIO-ANKING-CORRECOES.md`. `r`/Shift: avaliar o deck de origem inteiro.
4. **Irmãos defeituosos:** varredura lateral (`nebli.varredura_lateral fila|registrar <pasta>`), filtrando por script antes de ler.
5. **Revisor independente** (agente `revisor-autorais`) em toda frente nova ou reescrita, antes de gravar.
6. **Aplicar:** backup, `fechamento_comentarios.conferir_irmaos`, uma janela de `escrita()`, readback; `CORRIGIDO, DD, MM, YY.` (elogio: `VISTO, …`); sync com ele ocioso.
7. **Alimentar o banco e fechar:** `python3 -m nebli.banco_exemplares incorporar <pasta>` (todos os comentários ficam no histórico do exemplar; na família entram no máximo 2 casos novos por rodada, 5 no total; erro que voltou sobe na CARTILHA; elogio vira Modelo). Na segunda volta do mesmo erro, criar checagem automática se der para medir. `python3 -m nebli.fechamento_comentarios relatorio <pasta>` e `python3 -m nebli.rodada_comentarios verificar <pasta>`. Relato no chat: por família quantos cards e um antes → depois; o que entrou, subiu ou saiu do banco (`BANCO.md`); alcance real por deck; pendências. ESTADO-ATUAL e commit do que é seu.

## Padrões fixos desde 27–29/11 (erros que não podem voltar)

- **Zoom do Anki de Davi = 60%.** Figura com altura explícita em vh, igual na frente e no verso, nunca no tamanho do arquivo (`width:auto` faz figura recortada parecer menor: “tamanho em desacordo”). CSS vigente em `nebli/kenhub/css/`; trava `nebli/kenhub/tamanho.py` (também no `verificar`, no vivo). Ferramenta que reescreve CSS lê desses arquivos.
- **Só anatomia em português** (“deixa só anato em português, o que não for não deixa. se for, deixa”): anatomia = frente PT, verso EN; todo o resto em inglês. Trava `lint_cards.idioma_problemas` (deck `::Anatomia::` é PT mesmo sem `idioma_frente`). Cópia AnKing de anatomia continua em inglês.
- **Pedido de imagem sem figura real** depois da busca (AnKing da coleção primeiro, depois livro e Kenhub): retirar a tag, marcar `CORRIGIDO` e registrar `retirado_por_davi` com onde procurou (Davi, 29/11: “tira os pedidos desses que vc nn achou imagem, deixa como que corrigido”). Nunca deixar pendurado.
- **Nunca perder figura ao reescrever verso.** Reescrita de Extra começa do Extra vivo e mantém os `<img>`; correção de revisor que traz só texto é mesclada, não colada. Trava `revisao_feedback.imagens_perdidas` (figura que some sem `troca` reprova).
- **Prova que pede “descreva a inervação/irrigação de X”** vira um organizador por órgão com os dois lados (simpático × parassimpático); pedido de visão geral vira organizador do caminho inteiro.
- **Uma informação por card, mais lacunas no mesmo fato, o eixo também como lacuna** (edições de Davi 1795688945810, 1795688943633, 1795688938258; Parte J do MODELOS).
- **Escrita no Anki em lote** quando passa de ~100 notas: `multi` de `updateNoteFields` + um `notesInfo` antes e depois, 100 por vez; mídia nova copiada para `collection.media` com nome novo. Nota a nota levou 70 min para ~900 notas. O plano é recalculado contra o vivo, então retomar é seguro.
- **Revisor independente** (agente `revisor-autorais`) em toda frente reescrita ou nova, antes de gravar; a versão que for para o Anki é a que tem parecer (corrigiu depois do parecer = parecer de novo).
- **Comentário que chega durante a rodada** entra nela até a hora de fechar; depois disso fica para a próxima (dizer no relato).
- **Agentes de figura e de Kenhub** recebem os brief desta rodada como molde (`arquivos-trabalho/comentarios-2026-11-27/BRIEF-*.md`); a prancha é conferida pelo principal antes de aplicar (figura repetida no deck ou ilegível a 390 px é recusada).

## Busca ampliada de imagens (Davi, 01/12)

Pedido: “amplia para a busca de imagem dela melhorar e já sair bom dessa vez / variedade e qualidade conforme o que já indiquei”.

- Antes de buscar, explicitar o que a figura precisa mostrar: estrutura isolada, percurso completo, relação entre estruturas, mecanismo ou comparação. Procurar pelo significado e por sinônimos em português e inglês; uma figura do mesmo tema que não mostra a relação não atende.
- Começar pela mídia do AnKing da coleção e seus recursos; ampliar para livros da UC, Kenhub/atlas rotulado, lâminas e atlas do Drive e acervos de cadáver (BlueLink, AnatoKing e outros disponíveis). Na vascularização, o pedido 1794790688963 inclui internet e YouTube: consultar atlas institucionais, publicações e vídeos de anatomia identificáveis quando trouxerem uma vista melhor. Guardar origem e página/figura ou instante do vídeo no registro, sem fonte embaixo da imagem do card.
- Comparar candidatas de origens/vistas diferentes quando a atual for genérica, repetida ou remarcada. Abrir só as melhores candidatas, até duas por card; se ambas falharem, refinar a busca antes de abrir outras. Não encerrar no primeiro resultado apenas por conter o nome.
- Variedade é do deck: alternar esquema focal, atlas rotulado, cadáver/peça, corte ou exame conforme o objetivo e a disponibilidade. Uma figura por card em regra; múltiplas apenas quando a comparação precisar delas. Recorte diferente só conta como variedade se mostrar outra relação útil. Não criar quota nem trocar uma figura ótima por uma pior para variar.
- Conferir visualmente alvo, vista, lado, rótulos/setas e coerência com frente/verso. Inspecionar a 390 px e, para Kenhub/IO, no zoom de 60%; recortar margens inúteis, manter contexto espacial e preservar a marca Kenhub. Ampliar arquivo pequeno não recupera detalhe.
- Antes de aplicar, montar prancha por deck com os painéis finais e seus alvos, recusar duplicações sem ganho, imagem que exige ler texto minúsculo, alvo fora do recorte e figura de tema vizinho. Registrar candidatas rejeitadas com motivo e a inspeção efetivamente feita; não declarar tela conferida a partir de dimensões de arquivo.
- Pedido sem figura adequada só pode ser retirado pela autorização vigente de 29/11 depois da busca ampliada registrada. Retirado não significa figura melhorada; separar as contagens no relato. Preservar imagens existentes até haver troca explicitamente conferida.

## O que não fazer (foi onde a rodada de 25/11 gastou)

- Reescrever causa/prevenção/indicação item a item quando 40 itens têm o mesmo defeito.
- Mandar agente reler os 115 KB do MODELOS ou varrer deck inteiro com figura aberta.
- “Corrigir” trocando palavras sem mudar a estrutura (Davi repete o comando: G1). Comando repetido sem fala = a dimensão continua errada.
- Fechar item corrigindo outra dimensão (só a imagem quando a fala era escrita).
- Aprovar a própria correção como se fosse elogio de Davi.
