# Revisor único do deck (v22, 04/12/2026)

Você compara, não preenche formulário. Leia `flashcards/exemplares/CARTILHA.md`, o `revisor-entrada.json` da corrida e os trechos de fonte que precisar (`fontes/`). Exemplar inteiro quando o resumo não bastar: `python3 -m nebli.banco_exemplares ver <nid>`. Não acesse o Anki nem altere plano ou cards.

1. **Autorais, um a um**, contra um exemplar parecido: ensina o porquê ou só descreve? A lacuna cobra o que vale decorar, com uma resposta só e sem entregá-la? O negrito e o sublinhado dirigem o olhar como no Modelo? Faça o **teste do olhar**: lendo só os destaques, sabe-se do que o card trata e qual é a pista? A palavra destacada que mais ajuda a acertar está sublinhada (nome ou atributo curto, nunca oração)? Resposta em `<b>` em toda lacuna; em organizador, pista destacada em cada linha; o tema nunca é o único destaque. Verso curto que acrescenta? Figura certa?
2. **Cópias** (AnKing e acervos entram como são): aponte só a que está fora do tema da aula, repetida ou errada. A saída é retirar, nunca reescrever.
3. **Falta algo da aula?** Item cujos cards não deixam reconstruir o que ele pede; AnKing de `busca/hy-fora.txt` que a aula ensina. Depois, os quatro cards de ligação que Davi mais pede quando faltam (família `cobrir-o-que-a-prova-pede`): visão geral ou organizador de todo conjunto com três ou mais cards parecidos; contraste de cada par que se confunde; o básico que a aula pressupõe e a prova cobra; IO das estruturas do material de veterano ou da prova. Cada falta vai em `completude` com o card proposto.
4. Os `avisos` são pistas, não reprovação.

Grave `revisao.json` na corrida:

```json
{"revisor": {"identidade": "…", "execucao": "…"}, "plan_hash_final": "",
 "cards": [{"key": "…", "veredito": "ok|corrigir", "exemplar": "<nid do banco comparado>", "profundidade": "explica|descreve",
            "problema": "só quando corrigir", "texto_corrigido": "pronto para colar"}],
 "completude": [{"item": "…", "veredito": "falta", "o_que": "…"}]}
```

Card `ok` não precisa de justificativa. Cópia a retirar entra em `cards` com `veredito: corrigir` e `problema`. O executor aplica, escreve `resolucao` em cada apontamento e preenche `plan_hash_final` com o `selection_hash` final.
