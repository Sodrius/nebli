# Brief: propor figura para cards NEBLI com comando de imagem (rodada de comentários 26/11)

Contexto: Davi estuda medicina e marca cards do Anki com o comando "imagem" = imagem inadequada (ausente, poderia ter duas, inadequada ao card, pequena, qualidade ruim). Você NÃO grava no Anki. Você entrega um JSON de propostas; o principal aplica.

## Ler cada card
Leitura somente-leitura da coleção: em Python,
```
import sys; sys.path.insert(0,'/Users/davisousa/NEBLI/arquivos-trabalho/avulsos-doc-estudo-2026-11-25'); sys.path.insert(0,'/Users/davisousa/NEBLI')
from lib import cards; cs=cards(); r=cs[NID]  # r['f'] = campos (Text=f[0], Extra=f[1] no modelo AnKing; IO tem outros), r['decks']
```
Para cada nid: ler frente, verso, a fala de Davi e o motivo de pendência em `/Users/davisousa/NEBLI/arquivos-trabalho/comentarios-2026-11-26-codex/RODADA.json` (itens[].fala, itens[].corrigido). Mídia fica em `~/Library/Application Support/Anki2/User 1/collection.media/`.

## Regra da figura (Davi, literal: "uma boa imagem tem pouca informação, mas direcionada em específico para o card")
- Real: Kenhub, livro da UC, AnKing, lâmina da aula. Nunca desenhar esquema.
- Mostra o ALVO da lacuna (a estrutura/relação que o card cobra), não o tema geral. Figura que não mostra o alvo é pior que nenhuma.
- Legível a 390 px de largura (celular): recortar no alvo; letra de rótulo legível. Painel de livro: extrair a imagem embutida do PDF em resolução nativa (pymupdf `Pixmap(doc, xref)`), recortar com PIL se preciso.
- Não repetir figura já usada em outro card do MESMO deck (conferir com `cards()`).
- Sem legenda/fonte embaixo. Figura sempre no verso (Extra), abaixo do texto.
- "aumentar imagem": recorte mais focal e/ou tirar limite de largura (style="width:100%;max-width:850px;height:auto").
- Se o card já tem figura boa e o comando pede uma segunda vista, acrescentar sem apagar a atual.
- ABRA (Read) cada imagem que propuser e cada recorte que gerar. Proposta sem imagem aberta não vale. Se não achar figura que mostre o alvo depois de procurar nas fontes abaixo, responda "sem_figura" com onde procurou — não force.

## Fontes
- Kenhub: atlas rotulado `cd /Users/davisousa/NEBLI && python3 -m nebli.kenhub.atlas_rotulado buscar <termo em inglês>`; IOs do Kenhub já na coleção (notas em decks `Referências::Referências Externas::Kenhub…` ou UC07; procurar pelo nome da estrutura em português nos campos; imagens `kh-*.jpg`, `khazul-*-back.jpg` = destaque da estrutura, `khatlas-*.jpg`). Kenhub nunca vai para o git: use o nome de mídia existente.
- Livros (PDF): `/Users/davisousa/NEBLI/.cache/fontes/UC03/` (Robbins, Abbas…), `/UC08/` (Moore, Guyton/Aires…), `/UC07/`, `/UC02/`, `/UC19/`; procurar pela legenda "FIGURA n-n" + termo.
- AnKing: notas com imagens na coleção (`cs` inteiro; decks "Anking"), úteis para fisiologia/patologia.
- Lâminas das aulas: `arquivos-trabalho/deck-aula-*/` (img/, visual/, fontes/).
Recortes novos: salvar PNG em `/Users/davisousa/NEBLI/arquivos-trabalho/comentarios-2026-11-26-codex/claude/img/` com nome `c2611-<nid>-<tema>.png`.

## Entrega
Arquivo JSON (caminho dado no seu pedido): `{ "<nid>": {"acao": "trocar|acrescentar|ampliar|sem_figura", "img_atual": "<src atual ou null>", "img_nova": "<nome do arquivo de mídia>", "caminho": "<caminho local se é arquivo novo, senão null>", "evidencia": "o que a figura mostra e por que mostra o alvo (≥ 40 caracteres)", "onde_procurou": "<se sem_figura>"} }`.
Economia: texto primeiro; abra só imagens candidatas; não despeje decks inteiros. No fim, responda só com o resumo: quantos trocar/acrescentar/ampliar/sem_figura e o caminho do JSON.
