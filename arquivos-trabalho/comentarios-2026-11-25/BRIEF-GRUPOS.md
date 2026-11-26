# Rodada 25/11 — instrução comum dos grupos (executores independentes; o principal aplica)

Pasta: `/Users/davisousa/NEBLI/arquivos-trabalho/comentarios-2026-11-25` (= `<pasta>`). Davi pediu (25/11): “corrige os comentários todos do anki / já deixa anotado para não ocorrer de novo, de acordo com os parâmetros da skill / quando terminar aplica e dá sync em tudo / corrige todos os cards laterais que tem o mesmo problema, de forma ampla, em especial do mesmo deck”.

Davi está usando o Anki. **Nenhum grupo escreve no Anki** (nada de `escrita()`, `updateNoteFields`, `addNote`, `storeMediaFile`, `changeDeck`, tags, sync, `explicacoes gerar`). Leitura pelo AnkiConnect (`cd /Users/davisousa/NEBLI && python3 -c "from nebli.decks import Anki; A=Anki(); ..."`, `A('notesInfo', notes=[...])`, `A('findNotes', query=...)`) só em lotes, nunca em laço por nota, nunca abrindo janela/Browser. Se o Anki responder "Collection lifecycle operation is active", espere 20 s e repita. Os nomes de deck vivos trazem contagens `(n|n|n)`: nunca use esse nome em lugar nenhum de proposta; use o nome canônico sem a contagem.

**Leitura obrigatória antes de propor qualquer card, inteira, nesta sua execução** (leitura de outra conversa não vale): `flashcards/projeto/MODELOS-AUTORAL.md` (Partes 0, A–G, §T1–§T7) e `flashcards/projeto/GUIA-1-REGRAS.md`. Depois, `flashcards/projeto/APRENDIZADO-REVISOR.md` (seção “Padrões consolidados” e as duas últimas seções de rodada) e `flashcards/projeto/APRENDIZADO-COMENTARIOS.md` (duas últimas seções). Fonte de cada item: `RODADA.json` desta pasta (`antes_campos`, `feedback_original`, `tipos`); `itens-<G>.txt` é o seu lote legível. Histórico de um nid: `python3 -m nebli.historico_comentarios <nid>` (rodadas anteriores: `../comentarios-2026-11-20/`, `../comentarios-2026-11-20b/`; veja se o card já foi “corrigido” antes e Davi marcou de novo — isso é escape e a `causa` diz por que a correção anterior não bastou).

Comando sem fala = Davi rejeitou a dimensão inteira (q = imagem, w = comentário/verso, e = escrita, r = vários). Releia o card inteiro pelo olho dele e mude de verdade a dimensão pedida.

## Pedidos gerais de Davi nesta rodada (valem para todos os grupos)

1. **Tradução fora** (1794420140579 “TIRA TRADUÇÃO DE TODOS QUE NÃO ANATO E NOMENCLATURAS”; 1794491894709 e 1795223742940 o mesmo): o bloco `<b>Em português</b>` (termo = tradução) **sai** do verso de todo card que não é de anatomia nem de ensino de nomenclatura (nomes de tumores, nomenclatura benigno/maligno). Nos cards que você reescrever, tire o bloco (e não acrescente). O principal faz a remoção em massa nos demais; não liste isso em similares.
2. **Autorais grandes** (77: “AUTORAIS DESSE DECK FICARAM MT GRANDES DEIXAR MAIS SUCINTO”; 78: “CARDS DO DECK FICARAM MT GRANDES REDUZIR TUDO”; Fisio 12: “cards autorais tem vindo mt grande”): todo autoral que você tocar fica com frente + verso ≤ 45 palavras (sem contar HTML), uma cadeia na frente, verso de 1–2 linhas com o porquê. **Mas** “mantém profundidade” (76: “os desse deck que marcar para reescrever, mantém profundidade e escreve melhor”; “ESSES QUE ESTOU MARCANDO PARA ESCREVER FICARAM POUCO EXPLICATIVOS, É BOM QUE ELES CONTINUEM APROFUNDADOS E ME AJUDEM A ENTENDER O MECANISMO”): encurtar = tirar rótulo, relato e oração lateral, nunca o elo do mecanismo.
3. **Proibido metatexto de aula/experimento**: “In the lecture's view” e semelhantes (“the professor”, “in the slide”, “per the lecture”) são proibidos (1795119230459). Experimento histórico vira o **resultado/princípio** que ele provou (1795119151604: “NÃO FALAR DIRETAMENTE DO EXPERIMENTO, MAS SIM DO RESULTADO DELE”).
4. **Direto, com conteúdo para levar para a vida** (81: “o deck como um todo tem que ser mais direto e me dar mais diretamente card com conteúdo para eu levar para vida, fica me dando lógica abstrata inventada por IA”; “genérico” em 4 cards): frente com o fato/mecanismo concreto que a fonte (lâmina, Abbas, Robbins) dá, nomes reais de moléculas/células; nada de formulações abstratas (“chemical orthodoxy”, “molecular landscape”, “state of the …”).
5. **Tabs pausados**: não gerar Tab. Falas que são regra para Tabs (1794491895718, 1795185242805, 1794491902517) ficam com o principal; nelas registre só o que o card em si precisar (comandos).
6. **IO do Kenhub (arquitetura e nomes)**: os itens 1792572870679 e 1792696998307 são do grupo G12 (arquitetura). Os demais IO com comando seguem a regra do GUIA-1 (E em IO = trocar pela figura/máscara do Kenhub; seta errada = conferir a ponta na estrutura).

## O que cada grupo entrega (na `<pasta>`)

1. `propostas-<G>.json`: lista de objetos, **um por nid do seu lote**:

```json
{"nid": 0, "grupo": "G1",
 "campos": {"Text": "...", "Extra": "..."},
 "estado": "corrigido | visto | ja_atendido_conferido | pendente",
 "pendente_motivo": "",
 "comandos": ["imagem","comentario","escrita","multiplos"],
 "comandos_evidencias": {"imagem": {"motivo": ">=30 car.", "inspecao": "o que vi na figura aberta: alvo, rótulos, legível a 390 px", "layout_alterado": false}},
 "reescrito": true, "modelo": {"tipo": "T4", "nid": "<Modelo da §T4>"},
 "revisao_feedback": {"lacunas": [{"resposta": "", "pista": "trecho literal visível da frente", "alternativa": "", "porque_nao": ">=30 car."}],
                      "destaques": {"Text": [{"trecho": "texto do <b>", "funcao": ">=25 car."}], "Extra": []},
                      "clareza": ">=50 car."},
 "familia": "", "similares": {"busca": "como procurou (>=15 car.)", "nids": [], "corrigidos": []},
 "causa": ">=40 car.", "prevencao": {"gate": "nome de gate existente em nebli/ ou vazio", "nao_mecanizavel": ">=40 car. se sem gate", "indicacao": ">=30 car.", "exemplo": "antes → depois"},
 "criterio_lateral": {"texto": "defeito observável que outro executor reconheça num card qualquer (>=30 car.)", "dimensao": "lacuna|negrito_sublinhado|verso|imagem|io|organizador|profundidade|completude|tamanho|traducao"},
 "memoria": {"como_melhorou": "", "evidencia": {"<marcação>": ""}, "validacao_davi": "aprovado|reprovado|sem_validacao: fala"},
 "bandeira": null,
 "midia": ["arquivos novos em img/"]}
```

- `campos`: valor **inteiro** novo só dos campos que mudam (Text, Extra; IO: Imagem, MascaraP, MascaraR, Extra, Nome PT…). **Nunca** NEBLI_Comentario, tags ou bandeira (o aplicador põe CORRIGIDO/VISTO e tira a tag no fim). Cópia AnKing: preservar as linhas do Extra original; a linha NEBLI entra sem hífen e acima da figura; mudança de conteúdo vai também para `relatorio-anking-<G>.json` (lista `{nid, campo, antes, depois, fonte, motivo}`).
- `revisao_feedback`: obrigatório quando `reescrito: true` — uma entrada por ocorrência de `{{cN::…}}` da frente final, na ordem; um item por `<b>`/`<strong>` de Text e de Extra finais, na ordem (o `trecho` é o texto puro do negrito). O hash é calculado pelo aplicador; confira com `python3 -c "from nebli.revisao_feedback import conferir; ..."` se quiser.
- Comando cumprido exige mudança na dimensão (escrita → Text muda de estrutura; comentario → Extra muda e responde por quê/como; imagem → figura nova ou layout alterado + inspeção) ou `ja_atendido_conferido` com motivo conferido no vivo.
- **Varredura do seu deck** (Davi: “corrige todos os cards laterais que tem o mesmo problema, de forma ampla, em especial do mesmo deck”): para cada critério dos seus itens, percorra o deck vivo inteiro do(s) item(ns) (`"deck:<canônico>"` e `"tag:NEBLI::<aula>"`) e liste em `similares-<G>.json` (lista `{nid, campos, motivo, criterio}`) todo card com o mesmo defeito, já corrigido. Pedido de deck inteiro (tamanho, negrito, direto) = todos os autorais do deck.
- Notas novas (organizador pedido, card dividido, AnKing puxado): `novas-<G>.json`, lista `{key, parent, deck (canônico), modelName, fields, tags, suspender, motivo, origem_anking}`. Pedido de organizador/divisão cria nota nova e preserva a antiga (a antiga pode ir suspensa se Davi pediu “troca”/“gera dois”, com `"nota_antiga": {"suspender": true, "motivo": ...}` na proposta). Copie modelName e tags de aula/cor de um card irmão do mesmo deck. Duplicata (1795185236707 “TEM 3 CARDS DESSA PARADA EXATA AQUI SE TIVER UM AUTORAL, NÃO DEVERIA TER”): o autoral redundante vai em `nota_antiga.suspender` com motivo.
- Elogio (“boa imagem”, “bom card”, “bela tabela”, “gostei”): `estado: "visto"`, `reescrito: false`, sem campos (salvo se a mesma fala também pede algo); registre em `modelos-<G>.md` o Modelo novo (tipo §Tn, trecho literal, o que ele ensina) e o Anti com par ✗/✓ para cada erro novo — **não editar MODELOS-AUTORAL/GUIA diretamente** (o principal funde tudo).
- Bandeira vermelha: diga o que trocou e procure a cor anterior nos backups (`~/Library/Application Support/Anki2/User 1/backups/*.colpkg`, sqlite zstd; ver GUIA-1 linha sobre 1792328896320); achou → `"bandeira": <n>`; não achou → `pendente` só para a bandeira, com motivo.
- Pendência real (sem figura boa achada depois de livro da UC, lâmina, AnKing, Kenhub): `estado: "pendente"` + motivo concreto com as fontes olhadas. Nunca fabricar inspeção, leitura ou busca.
- `licoes-<G>.md`: ≥ 3 lições para o Revisor Mestre, cada uma um bullet ≥ 120 caracteres terminado em `(dimensão; nid)`, priorizando **escapes** (o que passou pelo revisor/executor e Davi pegou) com o teste que teria pegado.

## Barra de qualidade

- Reescrita = filha de um Modelo elogiado do mesmo tipo (Parte D). Tapar a lacuna: sem raiz, oposição, parênteses, sigla ou irmão que entregue. Lacuna 1–3 palavras, uma resposta. Organizador ≤ 3 lacunas por índice, título com o eixo (frase com verbo), linha vazia, pista de 1–2 palavras, resposta de uma palavra. Negrito/sublinhado: 1–2 por frase; nome/discriminante em negrito, pista sublinhada; nunca o tema do deck nem o critério inteiro; zero destaque fora da lacuna é defeito.
- Verso 1–3 linhas com o porquê, sem hífen no início, sem travessão, texto acima da imagem, `<br><br>` no fim. Idioma: inglês (anatomia: frente PT, verso EN; UC07 IO: comentário PT).
- Imagem: real (lâmina da aula no Drive/corrida `../deck-aula-*`, AnKing, livro da UC em `bibliografia/` ou corridas, Kenhub, atlas rotulado `python3 -m nebli.kenhub.atlas_rotulado buscar <termo>`), focal, sem legenda/fonte embaixo, sem repetir figura de outro card do deck, `style="display:block;width:100%;max-width:850px;height:auto;margin:12px auto"`. “aumentar imagem” = arquivo com mais resolução/recorte mais focal ou layout que ocupe a largura (inspecionar o tamanho real); “uma do lado da outra” = tabela de duas colunas com as figuras a 50%. **Abrir cada figura com Read antes de propor**; recortes vão para `img/` com nome `coment2511-<slug>.png|jpg`. Mídia da coleção: `~/Library/Application Support/Anki2/User 1/collection.media`. Kenhub privado: `~/NEBLI-privado/kenhub/`.
- IO “seta errada”/“imagem zuada”: conferir nome exato das máscaras na mídia, os dois lados e a ponta na estrutura (`nebli.kenhub.mascara`; ver `../comentarios-2026-11-19/preparar_figuras.py` e `restaurar_io.py`).

Ao terminar, responda com: contagens (corrigido/visto/pendente), notas novas, similares, figuras novas, e o que ficou pendente com motivo. Curto.

## Livros em PDF (achados depois do início)

`/Users/davisousa/NEBLI/.cache/fontes/<UC>/`: UC03 tem `30758e5a225f-Robbins - Bases Patológicas das Doenças.pdf` e `102921360d27-Abbas - Imunologia Básica.pdf` (mais provas e apostilas); UC08 tem `88289e49f6f8-Moore - Anatomia Orientada para a Clínica.pdf`. Procure a figura pela legenda (`FIGURA n-n`) e renderize o painel a 300–600 dpi com PyMuPDF (`/usr/bin/python3`). Antes de declarar pendência de imagem, olhe também esses livros.

## Antes de entregar: conferir o revisao_feedback

`python3 arquivos-trabalho/comentarios-2026-11-25/conferir_rf.py <G>` (rodar da raiz /Users/davisousa/NEBLI) tem de dizer `ok`. A `pista` é um trecho **literal** da frente final visível com a lacuna tapada (texto puro, sem `___`, sem a resposta); a análise é sua, card a card, não gerada em lote.
