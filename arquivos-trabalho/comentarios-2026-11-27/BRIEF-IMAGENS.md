# Brief: figura para cards de texto com comando de imagem (rodada 27/11)

Davi estuda medicina e marca cards do Anki com `q` = imagem inadequada (ausente, poderia ter duas, inadequada ao card, pequena, qualidade ruim). Ele pediu: "corrige os comentários que faltam todos". Muitos destes já passaram por uma rodada (26/11) que respondeu "sem_figura": ele marcou de novo, então **procurar mais fundo** e só devolver sem_figura depois de esgotar as fontes abaixo. Você NÃO grava no Anki: entrega um JSON de propostas.

## Itens
Os nids estão em `/Users/davisousa/NEBLI/arquivos-trabalho/comentarios-2026-11-27/imagens-nids.txt` (uma linha: nid, deck, o que o card cobra). A resposta antiga dos agentes de 26/11 (onde já procuraram) está em `/Users/davisousa/NEBLI/arquivos-trabalho/comentarios-2026-11-26-codex/claude/propostas-imagens-patologia.json` e `...-anatomia.json`: não repetir a mesma busca, ir além.

Ler cada card (somente leitura), em Python a partir de `/Users/davisousa/NEBLI`:
```
from nebli.decks import Anki; A=Anki(); n=A("notesInfo", notes=[NID])[0]; f={k:v["value"] for k,v in n["fields"].items()}
```
Nunca chame ações de escrita do AnkiConnect (update*, add*, store*, delete*, sync, gui*). Nunca abra `collection.anki2` com sqlite3. Mídia: `~/Library/Application Support/Anki2/User 1/collection.media/`.

## Regra da figura (Davi: "uma boa imagem tem pouca informação, mas direcionada em específico para o card")
- Real: AnKing, livro, Kenhub, lâmina da aula. Nunca desenhar esquema, nunca gerar imagem.
- Mostra o ALVO da lacuna (a relação que o card cobra). Figura do tema geral que não mostra o alvo é pior que nenhuma. Para organizador de lista, figura que mostra os itens.
- Legível a 390 px de largura: recortar no alvo. Painel de livro: extrair a imagem embutida em resolução nativa (pymupdf `fitz.Pixmap(doc, xref)`) ou renderizar a página em 200 dpi e recortar com PIL. Sem legenda/fonte/número de figura no recorte.
- Não repetir figura usada em outro card do MESMO deck (`A("findNotes", query='"deck:<deck>"')` + procurar o nome do arquivo nos campos).
- "poderia ter duas": acrescentar uma segunda vista sem apagar a atual.
- **ABRA (Read) cada imagem candidata e cada recorte final.** Proposta sem imagem aberta não vale.

## Fontes, nesta ordem
1. **AnKing na coleção** (a melhor fonte para patologia/micro/fisio/farmaco; Davi, num destes: "tem uma imagem top do anking que cobre isso"): busca semântica `cd /Users/davisousa/NEBLI && /usr/bin/python3 -m nebli.semantica` (ver `--help`; há busca livre por frase em inglês no índice AnKing) e `A("findNotes", query='deck:AnKing* "termo"')`; abrir os campos e as imagens (`<img src>` no Extra, "Pathoma", "Boards and Beyond", "First Aid", "Sketchy" são campos com imagem). Também decks `Referências::Referências Externas::*` (MCAT, Histology, Dorian, BlueLink).
2. **Livros em PDF** (`/Users/davisousa/NEBLI/.cache/fontes/UC03/`: Robbins, Abbas Imunologia Básica, Alberts; `UC08/`: Moore; `UC01/`: Lehninger; o .txt ao lado serve para achar a página pela legenda "FIGURA n-n" + termo).
3. **Kenhub** (anatomia): `python3 -m nebli.kenhub.atlas_rotulado buscar <termo em inglês>` e imagens `kh-*.jpg`/`khatlas-*.jpg` já na mídia (Kenhub nunca vai para o git: use o nome de mídia existente, `caminho: null`).
4. Lâminas das aulas: `arquivos-trabalho/deck-aula-*/` (img/, visual/, fontes/).

Recortes novos: PNG em `/Users/davisousa/NEBLI/arquivos-trabalho/comentarios-2026-11-27/img/` com nome `c2711-<nid>-<tema>.png`.

## Entrega
`/Users/davisousa/NEBLI/arquivos-trabalho/comentarios-2026-11-27/propostas-imagens.json`:
`{ "<nid>": {"acao": "trocar|acrescentar|ampliar|sem_figura", "img_atual": "<src atual ou null>", "img_nova": "<nome do arquivo>", "caminho": "<caminho local se novo, senão null>", "evidencia": "o que a figura mostra e por que mostra o alvo (≥ 40 car.)", "onde_procurou": "<sempre que sem_figura: fontes e termos>"} }`
Escreva o JSON aos poucos (a cada ~8 itens), para não perder trabalho. Economia: texto primeiro; abra só candidatas; não despeje decks inteiros. Ao final responda só: quantos trocar/acrescentar/ampliar/sem_figura e o caminho do JSON.
