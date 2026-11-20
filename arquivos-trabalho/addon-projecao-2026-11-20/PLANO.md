# Plano — painel de projeção nas Estatísticas (20/11/2026)

Pedido de Davi: "a matemática não bate"; quer saber **quando a carga estabiliza ou até onde sobe**, considerando o histórico inteiro, os parâmetros do FSRS, as suspensões e o padrão de uso. Liberdade para mudar o que aparece.

Fontes: cópia de leitura da coleção (20/11, 06:46), código atual (`nebli/projecao.py`, `projecao_stats.py`, `projecao_stats.js`), pesquisa externa (simulador do Anki em `rslib/src/scheduler/fsrs/simulator.rs`, fsrs-rs `simulation.rs`, manual, fórum, FSRS Helper e Anki Simulator).

## 1. Retrato do seu Anki

| Item | Valor |
|---|---|
| Histórico útil | 29/09 → 19/11 (≈ 8 semanas; julho tem só 2 dias de teste) |
| Cards em revisão (ativos) | 2.374 · novos na fila 2.571 · suspensos 79 mil (69 mil da Referência/AnKing) |
| NEBLI suspenso por fase | UC01 + UC02 ≈ 4.750 nunca vistos; UC07 1.593; UC03 P1/P2 inteiros |
| Suspensos depois de estudar | 884 (81% na 1ª semana de vida do card) |
| Ritmo recente | ≈ 400–530 respostas/dia, 45–70 min/dia, 6–7 dias/semana |
| Novos começados | em rajadas: 0, 40, 165, 135… (média ≈ 55/dia nas últimas 4 semanas) |
| FSRS | FSRS-6 (21 parâmetros), preset NEBLI; retenção desejada 0,90; passo de aprendizagem 1 min |
| Acerto real nas revisões | **80%** (configurado: 90%). Intervalo de 1 dia: **69%**; 2–3 d: 84%; 4–14 d: 87% |
| 1ª resposta dos novos | 72% "Errei" |
| Maior intervalo já testado | ≈ 60 dias (nenhum card passou disso) |
| Tempo por resposta | mediana ≈ 5 s, média ≈ 7,5 s |

## 2. Por que o painel atual não bate

O painel diz hoje, para o NEBLI inteiro: ≈ 730 revisões hoje, subindo para 870–1.840/dia em 1 ano, sem parar de subir.

1. **Novos infinitos.** Supõe ≈ 57 novos/dia para sempre (≈ 20 mil cards/ano). O seu currículo é finito e entra por blocos; a curva nunca pode descer.
2. **Não usa o FSRS.** Copia os intervalos de 8 semanas de histórico; acima de ~30 dias inventa por proporção. Cada card já tem estabilidade e dificuldade calculadas pelo FSRS, que o painel ignora.
3. **Suspensão modelada errada.** Trata como 3,5% de chance de sumir *a cada aparição, para sempre*. Na realidade você suspende cedo (1ª semana) e por bloco (prova passada, aula fora de fase).
4. **"Hoje" inflado.** Vencidos × 1,26 + novos × respostas dá 730; você faz ≈ 500.
5. **Erros num número só.** Usa 1,26 resposta por card em toda parte; os erros se concentram no 1º dia depois de aprender (69%).
6. **"Estabiliza em" é circular.** Compara a curva com o próprio fim do horizonte, então sempre "estabiliza".
7. **Janela de 14–90 dias** sobre um histórico de 56 dias: as opções 60/90 não têm o que medir.

## 3. O que a pesquisa mostra

- Com novos constantes, a carga **não tem platô**: cresce rápido no começo e depois de forma logarítmica (≈ 10× novos/dia em 1 ano, ≈ 16× em 10 anos, com FSRS padrão). Num currículo finito, ela **sobe durante as rajadas e cai devagar depois**. O que importa é a agenda de entrada, não a média.
- O Anki 26.9 tem o simulador FSRS oficial acessível por add-on (`simulate_fsrs_review`), mas só aceita **novos/dia constantes** e não suspensão em bloco. Serve de conferência, não de motor.
- Nenhum add-on mantido faz projeção com novos futuros (FSRS Helper não faz; Anki Simulator está abandonado e é SM-2).
- Boas práticas: várias simulações com faixa de incerteza, minutos além de contagem, premissas visíveis e **backtest** (prever o passado e mostrar o erro).

## 4. O novo motor

Uma simulação **Monte Carlo** (rodar o futuro muitas vezes com sorteios e olhar a faixa típica) com o FSRS-6, card a card:

- **Ponto de partida real:** estabilidade, dificuldade e vencimento de cada card ativo; parâmetros do preset de cada deck.
- **Seu comportamento medido:** distribuição das notas (1ª resposta e revisão), passos de aprendizagem no mesmo dia, tempo por tipo de resposta.
- **Calibração:** o FSRS prevê 90% e você acerta 80%. O motor mede o desvio por faixa de intervalo e corrige a probabilidade de acerto; o backtest decide se a correção fica.
- **Entrada de novos por cenário**, não por média (seção 5).
- **Suspensão em duas partes medidas:** fração suspensa na 1ª semana (individual) e suspensão de bloco em datas do cenário (por exemplo, fim de prova).
- **Saída:** respostas/dia e minutos/dia, mediana e faixa P10–P90, separando revisão e aprendizagem.
- **Backtest automático:** simula a partir de 28 dias atrás e compara com o que você fez. O erro aparece no painel. Meta: erro médio ≤ 15%.
- **Conferência:** no cenário de novos constantes, deve ficar perto do simulador oficial do Anki.
- **Desempenho:** ≈ 5 mil cards ativos × 30 rodadas em segundo plano, com cache por dia; nada pesado no Anki.

## 5. Cenários (o coração da pergunta)

1. **Só o que já está na fila.** Libera os 2.571 novos no seu ritmo e não abre nada. Responde: até onde sobe e quando começa a cair.
2. **Calendário.** Decks fechados abrem em datas (UC01, UC02, resto da UC07, UC19…) e decks de prova passada podem ser suspensos. Fica num arquivo pequeno (`config/projecao-calendario.json`) que o painel lê. Responde: o pico real do semestre e o nível depois da última leva.
3. **Ritmo constante** (comparação). Mantém N novos/dia. Mostra o crescimento logarítmico e quantos novos/dia cabem no teto.

## 6. O que aparece no painel

- **Gráfico:** histórico real à esquerda; projeção à direita com mediana e faixa sombreada; linha do teto; marcas das datas do calendário.
- **Botões:** cenário (Fila · Calendário · Ritmo constante); horizonte (1 mês · 3 meses · 6 meses · 1 ano); unidade (minutos ou revisões).
- **Resumo em frases:**
  - **Próximos 7 dias:** X/dia (faixa). Este é o trecho mais preciso.
  - **Pico:** Y/dia por volta de [data].
  - **Depois da última leva:** cai para Z/dia até [data].
  - **Para caber em T min/dia:** até N novos/dia.
- **Rodapé de honestidade:** premissas (retenção 0,90 configurada × 80% real, ritmo usado, suspensão medida) e "previsão de 28 dias atrás errou X%".
- **Sai:** a escolha de janela 14/30/60/90 (medição automática: FSRS com todo o histórico, comportamento com as últimas 4 semanas) e a caixa "Suspensões" (as regras medidas passam a ser mostradas).

## 7. Etapas

1. **Motor + backtest fora do Anki** (`nebli/projecao_fsrs.py`, linha de comando sobre a cópia de leitura). Trava: backtest ≤ 15% e conferência com o simulador oficial.
2. **Cenários + calendário.**
3. **Painel** nas Estatísticas (mesmo visual nativo; claro/escuro; 420 px).
4. **Testes, `ADD-ON-NEBLI.md`, commit.** O painel antigo fica em `arquivo/` com hash.

Em nenhuma etapa a coleção é gravada.

## 8. Achado fora do add-on (só registrar)

72% dos novos recebem "Errei" na 1ª vez e o acerto no 1º dia é 69%: é aí que nasce boa parte da carga. Vale olhar depois o passo de 1 min e a recalibração do FSRS (Steps Stats do FSRS Helper). Não entra neste trabalho sem pedido.

## 9. Respostas de Davi (20/11) e o que foi feito

- Não sabe quando libera UC01/UC02 → sem calendário: o painel deixa marcar blocos fechados que entram depois da fila.
- Depois da prova suspende "uma boa parte" e põe `_ok` → os dados mostram suspensão cedo e contínua (81% na 1ª semana do card; nos `_ok`, a última resposta dos suspensos veio antes da prova). Modelado como curva de suspensão por idade (Kaplan–Meier), que já inclui o corte do `_ok`.
- Unidade: revisões. Recorte: NEBLI inteiro, busca só como filtro.

**Correção do diagnóstico §1:** o FSRS está calibrado para Davi (prevê 79,3%, real 77,7% em 11.649 revisões). O acerto de ~80% vem de cards com S < 1 dia agendados para 1 dia; só a 1ª revisão depois de aprender sai abaixo (60% × 68%), e o motor corrige isso.

**Etapas 1–4 feitas:** motor + backtest (erro total −7% a 0% partindo de 14–35 dias atrás), cenários, painel (claro/escuro/420 px conferidos em render invisível com o resultado real da função `calcular`), testes (9) e documentação. Falta: abrir as Estatísticas no Anki de Davi (a ponte recarrega sozinha).

**Números (20/11, NEBLI inteiro, 53 novos/dia medidos):** só a fila → ~600/dia agora, novos acabam em ~41 dias, ~200/dia um mês depois, ~76/dia em 1 ano. Fila + UC01 + UC02 → pico ~680/dia em meados de março, ~280/dia um mês depois, ~130/dia em 1 ano. Cada novo/dia mantido ≈ 17 revisões/dia depois de 1 ano; teto 500 → ~28 novos/dia sustentados.
