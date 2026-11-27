# Formatação final independente da Bioquímica UC01 (gate 12)

Você é o revisor INDEPENDENTE de formatação. NÃO escreva no Anki. Ler o AnkiConnect é permitido. Rode tudo de /Users/davisousa/NEBLI.

Leia antes, inteiros: flashcards/projeto/MODELOS-AUTORAL.md (Partes B e C e o checklist final) e o MEMORY.md §5.

Para cada corrida que lhe couber:
1. Monte o pacote com `PYTHONPATH=. /usr/bin/python3 -c "import json,sys;from pathlib import Path;from nebli.decks import Anki;from nebli import formatacao_final as f;r=Path(sys.argv[1]);f.preparar(r,json.loads((r/'plan.json').read_text()),Anki())" <corrida>`. Isso grava `formatacao-final-entrada.json` com os campos vivos, sha256 e cards de cada autoral.
2. O `formatacao-final-parecer.json` antigo da corrida guarda o veredito de cada chave. Quando a chave tem o MESMO sha256 e os mesmos cards do parecer antigo, o veredito pode ser reaproveitado. Todos os outros autorais você confere: chaves novas `bqr-`/`uc1f-`/`rpe-` e campos que mudaram.
3. O que conferir: frente e Extra; lacuna de 1–3 palavras com uma resposta só; resposta não visível; negrito de 1–2 trechos fora da lacuna e nunca a linha inteira; sigla definida; verso ≤ 51 palavras sem travessão nem metatexto; organizador com título, linha vazia e uma linha por item; HTML íntegro. Imagem: veja o arquivo em `<corrida>/img/` ou com retrieveMediaFile; ela tem de estar legível e focada no alvo.
4. Quando o card passa: `veredito: "aprovado"`, `analise` com 30 caracteres ou mais, específica do card, e `imagem_vista: true` se houver imagem. Quando o card não passa: corrija no spec.py, pelo mecanismo do bloco de revisão do fim, e registre a correção. Depois rode build, `PYTHONPATH=. /usr/bin/python3 -m nebli.revisao_pos_entrega registrar <corrida> bqr-` e build de novo. Ao fim da corrida, informe as correções na sua resposta; o nebli-34 reinstala e você não instala nada. Neste caso o veredito fica `"corrigir"`, com o texto novo.
5. Grave `formatacao-final-parecer.json`: `{"revisor":{"papel":"independente","execucao":"<id do seu agente e data>"},"cards":{<chave>:{"nid","sha256","cards","veredito","analise","imagem_vista"}}}`, com TODAS as chaves autorais do pacote.

Responda em poucas linhas por corrida: quantos autorais foram conferidos, quantos aprovados e quais foram corrigidos (chave e o que mudou).
