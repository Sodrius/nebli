# Revisor Mestre — primeira rodada de treinamento

**Resultado:** treinamento inicial executado fora do pipeline. Nenhuma configuração se qualificou para integração. A comparação favoreceu manter dois papéis como candidato para a próxima rodada, com evidência ainda insuficiente para escolher arquitetura de produção.

## Card isolado

Rubrica derivada por Codex CLI a partir de 17 versões históricas com feedback, 16 críticas e um elogio. A avaliação usou outras 23 notas identificadas por IDs opacos, com 16 críticas explícitas e sete elogios. As chamadas de avaliação receberam frente e verso em HTML, sem comentários, imagens carregadas, tags ou gabarito. O registro dos eventos confirmou ausência de chamadas de ferramenta. A linha de base é uma reprodução curta das duas lentes do revisor vigente, executada no mesmo backend. Não equivale a rodar o contrato inteiro vigente com sua rubrica e suas fontes.

| Configuração | Acerto | Defeitos detectados | Falso alarme em bons | Defeitos classificados como bons | Abstenções | Tokens totais da classificação |
|---|---:|---:|---:|---:|---:|---:|
| Duas lentes, linha de base | 10/23 (43%) | 6/16 (38%) | 3/7 (43%) | 10 | 0 | 19.790 |
| Um agente treinado | 8/23 (35%) | 4/16 (25%) | 3/7 (43%) | 12 | 0 | 22.377 |
| Dois especialistas | 12/23 (52%) | 9/16 (56%) | 4/7 (57%) | 7 | 0 | 41.327 |
| Dois especialistas + organizador | 12/23 (52%) | 9/16 (56%) | 4/7 (57%) | 7 | 0 | 59.955 |
| Dois especialistas + árbitro nas divergências | 12/23 (52%) | 9/16 (56%) | 4/7 (57%) | 6 | 1 | 62.949 |

A melhor detecção ainda ficou aquém da referência de 80% de sensibilidade e até 10% de falso alarme. Dois especialistas acharam três defeitos a mais que a linha de base simplificada em total, com um falso alarme adicional. O organizador não alterou nenhum veredito nesse conjunto. Em 12 divergências, o árbitro trocou um falso negativo por abstenção, sem melhorar acerto. Os tempos por chamada e tokens de entrada e saída estão em metricas.json. Totais incluem tokens em cache, sem conversão monetária. Excluem a chamada de treinamento e as tarefas separadas.

## Preferência e deck

- **Pares de edições de Davi:** o agente treinado acertou 2/4 apresentações. Duas notas, cada uma com lados alternados. Acertou a mesma nota nas duas ordens e errou a outra nas duas ordens. No erro, favoreceu o negrito mais distribuído, enquanto Davi concentrou destaque na localização e lateralidade que a lacuna pede. É uma amostra de regressão conhecida, pois os exemplos estão documentados em MODELOS-AUTORAL.
- **Cobertura de dois recortes didáticos reais:** seis variantes controladas de slides de transporte de membrana e nomenclatura tumoral. Os dois arranjos detectaram 5/5 relações retiradas da frente, incluindo uma deslocada para o Extra, e mantiveram limpos 2/2 controles. O especialista ainda sinalizou incorretamente carcinoma epidermoide, embora a frente já cobrasse esse nome. Precisão por achado: generalista 5/5, especialista 5/6. Uma única remoção de card eliminava duas relações da fonte no pacote P3, movimento aleatório e ausência de saturação. O gabarito inicial anotava só a segunda. A primeira foi confirmada contra o texto fornecido e registrada no gabarito ao conferir os resultados. Os pacotes são construídos a partir dos slides, sem alegação de auditoria de aulas completas.
- **Ordem, redundância e organizadores:** didática e organizador dedicado acertaram 6/6 microdecks controlados, com três controles limpos. Ambos localizaram o caso que precisava de organizador. O teste ainda não demonstra ganho marginal do terceiro papel.

## Regressão após ajuste

O generalista com rubrica refinada acertou 7/23, detectou 5/16 críticas e gerou 4/7 falsos alarmes, com 1 abstenções. O ajuste incorporou os erros desta própria bateria. A repetição mede regressão conhecida e não vale como qualificação cega.

## O que o erro ensinou

- O revisor passou cards que explicavam o processo, mas colocavam a lacuna numa informação lateral. A rubrica refinada testa o elo que o aluno precisa recuperar, além da unicidade literal.
- Mudança estilística possível virou reprovação em cards elogiados. Passar de “eu escreveria de outro jeito” para defeito exige impacto concreto sobre recuperação ou compreensão.
- Alguns falsos alarmes contra elogios levantam questões factuais que o elogio não julgava. Exemplos de preferência e correção factual precisam de gabaritos distintos, com fontes para o segundo. Não converter rótulo de gosto em validação de tudo o que o card diz.
- Os 23 cards não repetem IDs do treino. Quatro controles aprovados já constavam da calibração anterior ou da rubrica vigente. A falta de render, irmãos, fontes clínicas, independência por família e um conjunto de aprovação equilibrado limita a medição. Próxima qualificação deve usar versões novas/retidas por família e curso, rótulos por dimensão, material renderizado e auditoria de decks integrais. As medidas desta rodada são diagnósticas.

Os scripts da corrida leem snapshots, preservam entradas e gabaritos separados e capturam as respostas. O Anki e o pipeline vigente não foram acessados ou alterados.
