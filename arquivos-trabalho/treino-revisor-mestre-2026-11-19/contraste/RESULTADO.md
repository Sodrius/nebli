# Revisor Mestre — aprender com aprovação e crítica

O comparativo usa elogios explícitos, críticas e X/gostei. O revisor recebeu o HTML da frente e do verso, com comentários e gabaritos ocultos. As execuções receberam exemplos rotulados de outras notas. Nenhum card foi alterado.

## Como os rótulos foram formados

- Elogio geral dá um exemplo positivo da versão observada. Elogio a um componente só vale para esse componente.
- Duas falas mistas entraram no teste de indução. Em uma, Davi gostou da imagem e pediu cloze mais curto. Na outra, gostou de conteúdo e formatação e disse que a resposta aparecia na própria pergunta. Não houve teste da imagem sem figura disponível.
- Dos 40 eventos X ativos com hash consultados em leitura do Anki, 18 resultaram em cards de texto distintos, sem comentário no campo e com a mesma versão confirmada pelo hash. Oito foram apresentados como exemplos e dez reservados para avaliação, sem sobreposição de nids.

## Resultados

| Bateria e formato | Acertos | Defeitos detectados | Falsos alarmes | Abstenções |
|---|---:|---:|---:|---:|
| Elogios e críticas textuais, F01 atual | 10/14 | 8/10 | 2/4 | 1 |
| Elogios e críticas textuais, 4 bons + 4 ruins | 7/14 | 4/10 | 1/4 | 1 |
| X verificados e críticas textuais, F01 atual | 13/20 | 7/10 | 4/10 | 1 |
| X verificados e críticas textuais, 8 bons + 8 ruins | 10/20 | 4/10 | 4/10 | 1 |
| X verificados e críticas textuais, F01 + oito X exemplares | 14/20 | 6/10 | 2/10 | 1 |

Nos dois comentários mistos, a F01 detectou 2/2 falhas de indução, e a mistura 4+4 detectou 1/2. No ensaio com X, acrescentar aprovações à lista existente preservou dois cards aprovados a mais e perdeu uma detecção. Trocar o conjunto por partes iguais piorou a detecção nas duas amostras. As variantes também receberam uma instrução explícita sobre escopo e defeito demonstrável, então o experimento mede a combinação de mudanças.

## Decisão

Preservar a F01 atual como referência. Testar a versão com exemplos positivos adicionais em novos cards antes de incorporá-la à primeira leitura, pois ela ainda perde detecção. A coleta e a orientação de aprendizado agora tratam X verificável, elogio específico e crítica como evidências separadas. Os dois ensaios são pequenos e usam negativos históricos; os X confirmam aprovação da versão, sem indicar por si só qual dimensão Davi aprovou. Nenhuma decisão de qualificação se apoia neste resultado isolado.

Artefatos: x-verificados.json, os dois pares de arquivos entrada/gabarito, respostas por configuração, métricas e scripts. O coletor aceita caminho de saída novo para preservar esta amostra.
