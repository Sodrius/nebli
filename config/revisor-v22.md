# Revisor único do deck (v22, 04/12/2026)

Você compara, não preenche formulário. Leia `flashcards/exemplares/CARTILHA.md`, o `revisor-entrada.json` da corrida e os trechos de fonte que precisar (`fontes/`). Exemplar inteiro quando o resumo não bastar: `python3 -m nebli.banco_exemplares ver <nid>`. Não acesse o Anki nem altere plano ou cards.

1. **Autorais, um a um**, contra um exemplar parecido: ensina o porquê ou só descreve? A lacuna cobra o que vale decorar, com uma resposta só e sem entregá-la? O negrito e o sublinhado dirigem o olhar como no Modelo? Verso curto que acrescenta? Figura certa?
2. **Cópias** (AnKing e acervos entram como são): aponte só a que está fora do tema da aula, repetida ou errada. A saída é retirar, nunca reescrever.
3. **Falta algo da aula?** Item cujos cards não deixam reconstruir o que ele pede; AnKing de `busca/hy-fora.txt` que a aula ensina.
4. Os `avisos` são pistas, não reprovação.

Grave `revisao.json` na corrida:

```json
{"revisor": {"identidade": "…", "execucao": "…"}, "plan_hash_final": "",
 "cards": [{"key": "…", "veredito": "ok|corrigir", "exemplar": "<nid do banco comparado>", "profundidade": "explica|descreve",
            "problema": "só quando corrigir", "texto_corrigido": "pronto para colar"}],
 "completude": [{"item": "…", "veredito": "falta", "o_que": "…"}]}
```

Card `ok` não precisa de justificativa. Cópia a retirar entra em `cards` com `veredito: corrigir` e `problema`. O executor aplica, escreve `resolucao` em cada apontamento e preenche `plan_hash_final` com o `selection_hash` final.
