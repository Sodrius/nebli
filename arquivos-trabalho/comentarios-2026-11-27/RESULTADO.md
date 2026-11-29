# Rodada de comentários 27/11 (Claude)

Pedido: “corrige os comentários que faltam todos / corrige os que tem o mesmo problema mas eu ainda não mencionei”.
107 pendências (105 na abertura + 2 que chegaram durante), 12 famílias (`familias.json`). **73 fechadas no Anki, 34 pendentes com motivo.** Trava `nebli.rodada_comentarios verificar`: 13 de 14 (falta só o sync: Davi estava estudando; marcado como pendente).

## Por família (Modelo → antes → depois)
- **AN14 em português** (Modelo 1794688536712): 13 caixas do Kenhub voltaram ao nome em PT, 30 frentes autorais traduzidas (verso segue em inglês). Trava nova: `lint_cards.idioma_problemas` (anatomia = frente PT mesmo sem `idioma_frente`), com teste.
- **Faltou o card que a prova pede** (Modelo 1794790684914): 13 notas novas — visão geral da inervação do TGI, ordem dos gânglios pré-vertebrais, um organizador por órgão (esôfago, estômago, jejuno/íleo, intestino grosso, reto), vagais que cruzam o plexo celíaco sem sinapse; simpático × parassimpático (UC07 Fisio 05); vias periféricas (UC07 AN01); 2 de polígono de Willis; IO do Kenhub do ligamento gastroesplênico.
  Ex.: nenhum card → `Inervação do estômago: Simpática: esplâncnico {{c1::maior}} → gânglio {{c1::celíaco}} / Parassimpática: troncos {{c2::vagais}}`.
- **Escrita** (Modelo 1791631347467): 14 reescritas. Ex.: trigêmeo “V3 é {{c2::misto}}, pois leva também a raiz motora” (entregava) → organizador `{{c1::Oftálmico}} (V1): {{c2::sensitivo}} …`; checkpoints → ponto, o que confere e a proteína que segura (p21, Cdc25, Cdc20).
- **Comentário/verso** (Modelo 1791625434983): 10 versos com o porquê + 40 versos vazios da UC07 (varredura).
- **Vai e volta** (Modelo 1794790684914): lentiforme e músculos do olho cobrados nos dois sentidos.
- **Destaques, comando r** (Modelo 1793784423639): 10 cards marcados + resposta em negrito dentro do cloze em 1.180 notas dos 12 decks de origem (301 cópias AnKing, ver `RELATORIO-ANKING-CORRECOES.md`); 1.167 Tabs reancorados (só o negrito mudou, o Tab continua válido).
- **Uma informação por card** (Modelo 1795688945810, edição de Davi): plexo celíaco dividido; reflexo entérico com mais lacunas.
- **Kenhub: caixa e seta** (Modelo 1792332212625): seta do forame interventricular certa (a máscara pegava o azul do ventrículo), caixa fora da anatomia no VIII e no vago, seta tirada do esplâncnico menor, cloze com contexto no recesso subfrênico e na área vestibular, frênico com figura nova; **5.487 figuras do acervo re-renderizadas** com a caixa fora da anatomia (5.503 de 6.489 tinham a caixa sobre >10% de anatomia) e **433 recortes de margem branca**; 2 IO antigas retiradas (suspensas, não apagadas) por cards do Kenhub.
- **Tamanho de imagem**: CSS novo nos modelos Kenhub IO, Referência e IOE v2; trava `nebli/kenhub/tamanho.py` (10 testes).
- **Imagem** (Modelo 1790981521328): 17 figuras novas conferidas em prancha (AnKing, Alberts, Robbins, Moore, Kenhub); 6 propostas recusadas (repetiriam figura do deck ou ilegíveis).

## Revisão
Revisor independente (Sonnet, sem ver minhas conclusões) leu os 62 cards reescritos/novos: 26 reprovados na 1ª passada (oposição, termo repetido, um erro de conteúdo meu — plexo hipogástrico listado como gânglio), corrigidos; 6 na 2ª, corrigidos. Parecer por lacuna e por negrito em `revisao-parecer*.json`.
Erro meu achado na releitura: 3 cards perderam a figura do verso na reescrita; devolvidas.

## Varredura lateral
300 notas mais próximas verificadas: 141 com defeito (corrigidos no lote), 9 pendentes (8 conceitos visuais sem figura; 1 conteúdo a conferir: plexo basilar “par”), 1 incerta. Fila restante: 14.304.

## Pendências
- **Pergunta a Davi:** zoom do Anki é 60% ou 160%? O lote supôs 160%; o comentário novo (1794688530885) diz “uso 60% de aumento” e que “imagens várias ficaram com tamanho em desacordo”. Os 6 itens de tamanho ficam abertos até isso.
- 23 comandos de imagem sem figura real que mostre o alvo (busca registrada em cada item: AnKing, Robbins, Abbas, Alberts, Moore, Kenhub).
- Tabs dos reescritos: pausados (`config/tabs-pausados.json`). Sync: pendente até Davi ficar ocioso.

## 28/11 — continuação (Davi: “60% / corrige tudo e deixa só anato em português”)
- **Zoom 60%:** a causa do “tamanho em desacordo” era o CSS de 27/11 deixar a figura no tamanho do arquivo (as recortadas, com menos pixels, apareciam menores). Agora a figura tem altura explícita (vh), igual na frente e no verso, nos modelos Kenhub Referência, Kenhub IO e IOE v2; trava `nebli/kenhub/tamanho.py` simula 60% e exige altura explícita (11 testes). CSS anterior em `css-antes-28-11.json`. Os 6 pedidos de tamanho foram fechados.
- **Idioma:** 87 cards de fora da anatomia passaram ao inglês (Fisiologia UC07 quase toda); 16 de anatomia que pareciam em inglês já estavam em português — o detector do lint contava o artigo “a” como inglês (corrigido, com teste). Cópias AnKing de anatomia (111) seguem em inglês.
- **Plexo basilar:** card dizia “seio par”; corrigido para ímpar (une os dois petrosos inferiores sobre o clivo).
- **Comentários que chegaram durante:** caput medusae (figura da região paraumbilical do Moore), pregas peritoneais (Kenhub: órgão intraperitoneal com o meso), glossofaríngeo (verso com o porquê), PD-1 (reescrito: “NÃO CONSIGO COMPREENDER”).
- Trava: 14/16 OK — faltam o sync (Davi estudando) e 1 comentário que chegou depois do fechamento (1794790688713), que fica para a próxima rodada.

## 29/11
- 28 pedidos de imagem sem figura retirados e marcados CORRIGIDO (pedido de Davi). Total: 104 fechados, 7 pendentes.
- Padrões fixados como trava e na skill (F-20261129-CLAUDE-01). Comentários que chegaram depois do fechamento (1791000310976, 1793986738340, 1794790688713, 1794828454272) ficam para a próxima rodada.
