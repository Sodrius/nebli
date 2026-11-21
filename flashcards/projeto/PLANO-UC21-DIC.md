# PLANO UC21 — DIC I (Grandes insuficiências): um deck-guia por caso

Davi (20/11, F-20261120-CLAUDE-15): “vou querer que seja um deck guia para o caso específico que foi tratado, ajudando principalmente a criar uma visão geral da doença, compreensão da fisiopatologia como um todo e diferenciação dos aspectos mais importantes das diferentes formas de apresentação de cada forma”; “deixa preparado para conseguir fazer de todos / se não tiver o caso no drive, não faz ainda, começa outros / prioriza anking sempre”.

Vale junto com o pipeline v20 (EXECUCAO-DECK-AULA), o MEMORY e o MODELOS-AUTORAL. Aqui fica só o que é próprio da UC21.

## 1. O que a UC é e o que a prova cobra

MSP4211, 1º ano, primeiro semestre de 2026. Cinco casos (um por módulo), cada um com texto oficial, perguntas orientadoras, relatório e slides do grupo 11 (grupo de Davi) e discussão em GD (sem transcrição). Uma prova só (P1+P2+P3 juntas pela greve): **um paciente novo que junta as cinco insuficiências** (pneumonia aspirativa → IC descompensada sobre DRC). Quase toda questão pede **diferenciar estados** (exsudato × transudato; acidose/alcalose, sistema aberto × fechado; perfil quente/frio × seco/úmido; segmento de Frank-Starling; B3; nefrítica × nefrótica; pré/intra/pós-renal; efeito Bohr; desvio à esquerda; SRAA ligado ou não; troponina; ATP e lactato na hipóxia; Laplace e surfactante; aparelho mucociliar). Por isso o deck é da **doença do caso**, não do relatório.

## 2. Forma do deck de cada caso (ordem do deck = ordem destas camadas)

**Revisão e fecho (Davi, 21/11, F-20261121-CLAUDE-02):** toda pergunta orientadora tem card com a resposta; a prova única é modelo do que vale saber e complementa cada deck; AnKing puxado de novo nas seções do órgão; ordem do deck = ordem de compreensão do mecanismo (normal → causa → mecanismo → achados → formas comparadas → desfecho → ética), não a ordem das páginas; um organizador sucinto por caso “causa → mecanismo → desfecho → tratamento” (tratamento só como noção, numa linha); revisão de trás para frente (05 → 04 → 03 → 02 → 01).

**Prioridade (Davi, 21/11, F-20261121-CLAUDE-01):** “o mais importante é dar uma visão geral do mecanismo, não ficar focando em detalhes, por isso cards comparativos são também essenciais. comparar ICC e IC não congestiva, por exemplo”. Cada eixo de diferenciação da §4 tem pelo menos um card comparativo (§T3, os dois lados na mesma frente); na varredura do AnKing, número, tempo de marcador ou detalhe de Step que não serve ao mecanismo do caso fica fora, mesmo HY.

1. **O caso como linha do tempo** (poucos cards): o que veio primeiro, o que causou o quê, por que piorou, por que melhorou.
2. **Fisiopatologia como cadeia**: da agressão inicial à falência do órgão e ao que ela faz nos outros sistemas; cada elo com o porquê na frente (T1/T2).
3. **Achado → mecanismo**: cada sinal, sintoma e exame do paciente vira “por que isso aparece” (B3, asterixis, Kussmaul, edema, gasometria, creatinina, GASA, potássio…).
4. **Diferenciação das formas de apresentação** (núcleo do pedido e da prova): contrastes no mesmo índice (T3) e organizadores com fonte (T4). Eixos mínimos por caso na §4.
5. **Base do ciclo básico que o caso usa** (Starling capilar, Frank-Starling, Laplace, Henderson-Hasselbalch, Fick, depuração, GLUT/SGLT…): primeiro como associada `sh()` de UC01/UC02/UC03/UC08 quando já existe; card novo só para o que falta e o caso exige.
6. **Ética e MCP**: poucos, rosa, só o que a pergunta orientadora ou a prova cobra (autonomia, atestado do acompanhante, consentimento, comunicação).

**AnKing sempre primeiro** (“prioriza anking sempre”): UC21 é aula clínica de fisiopatologia, então as seções Pathoma/First Aid/B&B do órgão do caso são lidas inteiras e todo card de mecanismo, comparação, achado ↔ mecanismo, definição ou número do tema entra por padrão (varredura HY em `busca/varredura-anking.json`). Autoral só para o fio do caso e o que o AnKing não tem. Clínica é o tema da aula (sem teto de 5%), mas **tratamento, fármaco, conduta e epidemiologia ficam fora**, salvo quando explicam a fisiopatologia (por que o diurético descongestiona; por que o bloqueio do SRAA protege) ou a pergunta orientadora pede. `#AK_Other::Only_Step_2` não entra.

**Cores:** verde = o que responde pergunta orientadora, o que a prova cobrou e o núcleo da doença; azul = apoio e Step ligado ao caso; rosa = ética, detalhe, organizador que só reúne.

## 3. Como o pipeline v20 lê a UC21

| Peça do pipeline | Na UC21 |
|---|---|
| Aula | o caso (`--aula "Caso 0N"`) |
| Lâminas | páginas do **texto oficial do caso** (`Caso 0N - caso clínico oficial 2026.pdf`; o `nebli.fontes` o escolhe como “slides”) |
| Fala | não há (GD sem gravação) |
| Prova | a prova única da UC (`Não compartilhar/Provas/UC21`): toda questão que toca o caso vira item com o gabarito |
| Material de aluno (peso de veterano) | relatório e slides do grupo 11: cada resposta com conteúdo é item; erro do grupo é corrigido no card e registrado (ex.: relatório do Caso 5 falou de diabetes insípido) |
| Material extra | aulas de veterano, diretrizes, artigo (Caso 2); aula de GNDA (Caso 3) |
| Apostila NEBLI “Etapas 1 a 3” | confirma, nunca origina (MEMORY §3) |
| Livro | o que o caso indica (Caso 3: Zatz, Robbins, Junqueira); demais: Guyton, Robbins, Margarida Aires |

Comando: `python3 -m nebli.fontes <corrida> --uc UC21 --componente "" --aula "Caso 0N" --slug <slug>`. O Drive da turma (`UC21 - Discussão Integrada de Casos/Módulo Grandes Insuficiências`) está vazio desde julho; tudo vem do Drive pessoal.

**Deck:** `NEBLI::UC21::Grandes insuficiências::0N Insuficiência <órgão>` (árvore `Primeiro ano::Primeiro semestre`, `nebli/rotulos.py`). Primeiro semestre = aula antiga → **entra suspenso** (MEMORY §7), salvo Davi pedir outra coisa.

## 4. Casos, material e eixos de diferenciação

Pasta: `MEGA DRIVE/Medicina/Não compartilhar/Menores/UC21/Caso 0N - …` (organizada em 20/11; antes os arquivos estavam soltos).

| Caso | Paciente | Material | Estado | Eixos de diferenciação mínimos |
|---|---|---|---|---|
| 01 Insuficiência respiratória | Catarina, 46 a, tabagista, pneumonia pneumocócica | perguntas, slides do grupo, Etapas | **espera: falta o texto oficial do caso** (Davi: “se não tiver o caso no drive, não faz ainda”) | tipo I × tipo II; exsudato × transudato; alvéolo cheio × membrana espessada × espaço morto; 4 distúrbios ácido-base e compensação |
| 02 Insuficiência cardíaca | 64 a, IAM (jan/2025) → IC congestiva (2026) | caso oficial, relatório, slides, Etapas, 2 aulas de veterano, 3 diretrizes, NEJM | **primeiro da fila** | esquerda × direita; FE reduzida × preservada; sistólica × diastólica; aguda × crônica; perfis quente/frio × seco/úmido e classe funcional; SRAA/simpático compensa × piora; Starling capilar × Frank-Starling |
| 03 Insuficiência renal | VR, 26 a, LES com nefrite lúpica | caso oficial, relatório, slides, Etapas, aula GNDA | fila | pré × intra × pós-renal; nefrítica × nefrótica; IRA × DRC; creatinina × RFG (não linear); acidose metabólica renal |
| 04 Insuficiência hepática | Carlos, 65 a, cirrose alcoólica, ascite, encefalopatia | caso oficial, relatório, slides | fila | icterícia pré/hepática/pós; BD × BI; aguda × crônica; compensada × descompensada; ascite por GASA (portal × não portal) e infectada × não; hipertensão portal: pré/intra/pós-sinusoidal |
| 05 Insuficiência metabólica | JSP, 15 a, DM1 em cetoacidose | caso oficial, relatório, slides | fila (o deck de 15/10 não existe mais no Anki: as 19 notas próprias sumiram; restam só as 47 associadas da UC03 GR2/Bioquímica) | DM1 × DM2; deficiência absoluta × relativa; CAD × EHH; K⁺ sérico alto × K⁺ corporal baixo; creatinina pré-renal |

Ordem: **02 → 03 → 04 → 05**, e o 01 quando o texto oficial aparecer no Drive.

**Proposta ainda sem resposta de Davi:** um deck curto de integração entre os casos (edema e transudato em cada órgão, gasometrias lado a lado, SRAA em cada falência, mecanismos de hipoxemia, órgão que falha → órgão que sofre), porque a prova junta tudo num paciente só. Não fazer sem o sim dele.

## 5. Conferência própria da UC21 (além dos 12 gates)

- Cada pergunta orientadora do caso é reconstruível só pelos cards.
- Cada questão da prova que toca o caso tem card que deixa responder (com o gabarito; a prova marcada tem gabaritos parciais, então conferir em Robbins/Guyton).
- Cada eixo de diferenciação da §4 tem ao menos um card de contraste com o critério visível.
- Cada achado do exame físico e cada exame alterado do paciente tem card “por que aparece”.
