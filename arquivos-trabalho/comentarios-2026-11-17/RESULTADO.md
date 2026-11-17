# Comentários e QWER — 17/11/2026

Aplicadas e conferidas **115 notas com feedback + 4 similares**, com **3 notas adicionais**, sem excluir notas nem cartões. **Sincronização final concluída.** Propostas fora do Anki e comparação ao vivo antes de gravar; nenhum conflito concorrente encontrado nas notas alteradas. Preparação/revisão deste executor, sem alegar revisão independente ou aprovação de Davi.

- 32 comentários críticos corrigidos; 1 edição elogiada preservada e aprendida.
- 97 notas com QWER: 115 comandos individuais cumpridos e removidos (58 imagem, 32 comentário, 25 escrita). Busca global final por `NEBLI::comando::*`: **zero**.
- Escrita: mecanismos, contexto e alternativas explicitados; corrigidos também sangue do ácino hepático versus bile e P2Y1 versus P2Y12. Quatro similares de microbiota ganharam relações causais (competição, fermentação, permeabilidade); não se afirma reescrita das 200 notas da aula.
- Negrito: primeira linha/blocos também avaliados; cada irmão conferido com seu próprio índice oculto. Pistas e função dos destaques registradas no texto final; o gate exige correspondência por hash, sem substituir julgamento semântico.
- Figuras: recortes focais, setas/rótulos corrigidos, tabela salivar legível; IO com comentário de 22 px no móvel e 24 px no desktop, sem corte. **524 faces renderizadas** a 390/1280 px, zero imagem quebrada ou overflow horizontal. Inspeção visual em contact sheets, novos e refinamentos.
- Novos: citocinas da ativação T, espaços/relevos peritoneais e mesoapêndice. Modelos e revisão próprios em `novos-revisao.json`; originais mantidos.
- Preservação: todos os 154 IDs anteriores encontrados; nenhuma alteração de reps/lapses/intervalo/fator/due ou bandeira pessoal. Oito cartões cujos índices foram removidos ficaram suspensos, conservando IDs e histórico; só a nota 1794508491884 foi dessuspensa por pedido explícito. Prova em `auditoria-historico.json`.
- 22 cópias com origem AnKing registradas com antes/depois e motivos; demais autorais não foram contados como AnKing apenas pelo nome do modelo.

## Prevenção e provas

`nebli.revisao_feedback.conferir`: hash final, alternativa e pista por ocorrência, função por negrito, clareza. `comandos_cumpridos`: evidência da dimensão solicitada. Integração nas rodadas e no gate 11 das novas listas; corridas congeladas preservam contrato. `excesso_negrito`: primeira linha, div/p/li e irmãos reais. **23 testes passaram**; gate final da rodada: **11/11**, com pendências declaradas conforme o contrato da skill.

Regras reescritas no MODELOS-AUTORAL B3/C1, GUIA-1 e revisores; fala literal em FEEDBACKS; críticas/elogio nos GUIA-2/3 e fontes geradoras `comentarios-cards.jsonl`, `exemplares_analise.py`, `analises-feedback-20261117.json`. Fontes e limites de leitura em `FONTES.md`.

## Pendências reais preservadas

1. **Bandeira vermelha de 1792328896320:** conteúdo/IO corrigidos e conferidos. A cor anterior não consta no flag-history nem nos snapshots consultados (os de 25/10 a 12/11 já estão vermelhos). A marca foi preservada, sem adivinhar cor nem esconder a pendência; `pendencias-reais.json` contém somente essa nota.
2. **Tabs dos conteúdos alterados:** não iniciada outra geração em paralelo, pois a sessão Codex já reservou a geração geral. Consulta de incorporação em `tabs-pendentes-query.txt`; cobertura medida no fechamento: `{"atual": 0, "revisar": 0, "desatualizada": 74, "faltando": 33, "formato_incompleto": 0, "palavras_mediana": 0}`. Não se declara Tab atual sem conferência. Não havia Tab marcado ruim nesta rodada.

Backup integral local: `backup-collection-antes.anki2`; backups de notas/cartões/CSS e readback no diretório da corrida. Mídia Kenhub e banco binário não entram no git.
