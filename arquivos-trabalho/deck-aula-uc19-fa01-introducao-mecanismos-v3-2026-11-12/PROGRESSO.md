# Progresso — UC19 01 (Claude, 12/11)

Etapas registradas: E0–E4. E5 em andamento: spec.py montado (64 notas/82 cards; 47 AnKing + 1 Ankisthesia + 4 cópias NEBLI vivas + 16 autorais), lint 0 duro, cobertura.tsv escrito, figuras recortadas em img/ (s40 sem balões, s42, s44, s54, s60).
Revisão intermediária 1 escrita (REVISAO-INTERMEDIARIA-1.md). Gates: 68/124.

## A fazer na E5 (pela saída dos gates de 12/11)
1. Repetição de resposta entre AnKing quase sinônimos: 1490066276769×1490066280055, 1490066290359×1490066293330, 1490066305390×1490066308677, 1490066314616×1490066311609 → declarar DUPLICACAO com ganho ou excluir um.
2. 1475704571141 é Only_Step_2 → excluir; hipercalemia fica no verso do c-sem-alvo/ou outro AnKing Step1.
3. Verde 62% dos não-HY → rebaixar V-pilar que não estão em ESCOPO['centrais'] (ak1565120487647 já está? conferir chave sh/ak) e autorais organizadores para A-aula/R-org.
4. Bloco [53,56] com 19 cards para 4 itens (máx 3/item) → acrescentar itens ao aprender do bloco ou mover enzimologia Sketchy (1472426619514/621969/624361/631686) para EXCLUIDOS.
5. Exemplo [19,19]: principios_ilustrados com cards (sh-1791668521339); idem blocos 27–31, 57, 59, 65–69.
6. Lâminas de figura sem card com figura: 5, 23, 24, 31, 35, 43, 48, 49, 53, 64 → FIGURA_SEM_CARD com motivo no inventario.py ou figura no verso.
7. Suspensos de outras aulas sem decisão: 1790999269982, 1791668521464, 1791743345958, 1791780347127 (puxar por sh ou EXCLUIDOS 'outro assunto:').
8. Artefatos: tipos.tsv, decisoes.json, REVISAO-AUTORAIS.md (tipo/MODELO/ANTI/trechos literais do MODELOS-AUTORAL), imagens-batem.json, layout_imagens, escopo.json uso_das_fontes/provas/linha_logica (chaves reais), mapa: passos sem 'explicar' [2,4,5,8] e sem e-se/distinguir [8], organizacao_trecho de c-farmaco-medicamento.
9. ak1461624498591 tem imagem de 400px no Extra → largura responsiva.
10. MEMORY.md mudou depois da leitura (outra sessão) → reler o trecho alterado e `nebli.leitura registrar` de novo.
Depois: E5b (revisão intermediária 2: cada gabarito/objetivo reconstruível; Step ligado), E5c precheck, revisor único, E6–E7, E8 instalar.

## Estado 12/11 (depois de aplicar 1, 2, 3, 7, 9): 61 notas/79 cards; REVISAO-AUTORAIS.md, imagens-batem.json, tipos.tsv, decisoes.json escritos.
Falta (saída dos gates):
a. REESCRITA_MOTIVOS para toda AnKing com crédito removido/extra_add (ver `nebli.relatorio_anking`): 1509225955344, 1472265265781, 1484768430296, 1484768435794…
b. cobertura.tsv: linhas de ak1472265265781, sh-1791668521464, sh-1790999269982, sh-1791743345958 (regerar).
c. autorais: 3+ candidatos lidos DA BUSCA DA PRÓPRIA CHAVE (semantica buscar com a chave exata de cada autoral; busca_acervos com rótulo = chave do autoral para o recibo de amplitude).
d. organizadores c-farmaco-medicamento/c-alvos-classes/c-receptores-tipos/c-sem-alvo reprovam 'clozes distintos/contraste' → ler o gate e ajustar; c-farmaco-medicamento tem a resposta 'drug' no título.
e. escopo.json clinica_lateral: trocar ak1475704571141 por ak1472265265781; linha_logica com 0 passos de mecanismo (ler o gate).
f. MEMORY.md e FEEDBACKS mudaram: reler o que mudou e `nebli.leitura registrar` + aprendizados.
g. `python -m nebli.layout_imagens <corrida>`.
h. mapa: 'termos' de cada item (palavra que está no texto do card).
i. inventario.py regerado com o mapa atual (lâminas 19, 34, 65) + FIGURA_SEM_CARD para 5, 23, 24, 31, 35, 43, 48, 49, 53, 64.
j. compreensao-aula.json: sem_card em blocos 9, 19…; principios_ilustrados com cards; bloco 53-56 com mais itens em aprender (≤3 cards por item).
k. EXEMPLAR <nid> precisa estar nos arquivos gerados (GUIA-2): trocar EXEMPLAR de c-alvos-classes, c-sem-alvo, c-curva-*.
l. c-tendencioso: trecho anti ≥ 30 caracteres literal.
m. repetição: excluir 1472426621969 e 1472426624361; DUPLICACAO em 1490066308677.
n. 1791668521339 (cópia do clavulanato, suspensa): puxar por sh reavaliar ou decidir.
o. DUPLICACAO para c-sem-alvo e c-antagonismo-tipos (repetem alvo de AnKing).
p. VERSO de 1 linha para os 21 AnKing sem Extra; imagens-vistas: paste-e1bcc19442e66ec5b97afffb265ef975cf927ee1.jpg.

## 12/11 tarde: E5 registrada; E5b (REVISAO-INTERMEDIARIA-2.md) feita; E5c precheck limpo (0 problemas). 57 notas/73 cards.
Próximo: revisor único (config/revisor-unico.md) com revisor_autorais preparar + casos + verificador_casos preparar; depois E6/E7 no plano, E8 instalar.
Pendente fora do deck: índice semântico reconstruindo (Kenhub mudou); ao terminar, refazer as 16 consultas dos autorais (busca/semantica.jsonl) para o gate de amplitude.

## Revisor rodada 1 (12/11): completude 7 faltas; autorais 8/16 revisar; verificador 15 revisar → todas aplicadas (spec-antes-revisor-1.py guardado). 53 notas/71 cards, 18 autorais. Precheck limpo. Rodada 2 do revisor em andamento (mesmo agente).
Scripts de apoio no scratchpad desta conversa: mapa.py (chave planejada → cards reais) e regen.py (regera matriz/mapa/escopo/motivações/tipos/cobertura/decisões/inventário). Em outra conversa, regerar à mão a partir do plan.json.
Depois: refazer as consultas semânticas dos autorais com o índice novo; revisao-executor-autorais.json; E6/E7 no plano; E8.

## 12/11 noite: deck fechado para instalar — 52 notas/70 cards (33 AnKing, 1 Ankisthesia, 18 autorais, 7 associados NEBLI). Revisor rodadas 1–3: completude ok, 18/18 autorais e verificador aprovados. MEMORY v20 lido (reforma): saiu ak1472265265781 (clínica ≤5%). E6 (mapa.revisao: 9 passos + 20 perguntas) e E7 (compreensao.fidelidade) escritos; REVISAO-DE-QUALIDADE.md, revisao-executor-autorais.json. Matriz ok. Gates ~102/127; os que faltam são pós-instalação (figuras no Anki, ordem, revisão final viva, formatação final por agente) + hash final do revisor (pedido).
Próximo: registrar E6 e E7 → E8: `python3 apply.py` (escrita lock; deck UC19 aula nova = disponível, não suspenso), despejo vivo, layout_imagens, formatação final pelo revisor (formatacao-final-entrada/parecer), artefatos pos, gates 100%, ESTADO, commit.
