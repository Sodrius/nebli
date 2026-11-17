"""Relato somente depois do recibo final e de conferência viva, sem escrita no Anki."""
import contextlib,io,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from nebli.decks import Anki
from nebli.rodada_comentarios import verificar,pendencias
from nebli.revisao_feedback import conferir
from nebli import explicacoes

R=Path(__file__).resolve().parent;ROOT=R.parents[1]
assert (R/'refinamento-aplicado.json').exists(),'Esperar janela final'
A=Anki();rod=json.loads((R/'RODADA.json').read_text());checks=verificar(R,A)
(R/'gate-final.json').write_text(json.dumps(checks,ensure_ascii=False,indent=1))
assert all(ok for _,ok in checks),checks
commands=A('findNotes',query='tag:NEBLI::comando::*')
assert not commands,commands
pending=pendencias(A)
assert set(pending)=={1792328896320},pending
(R/'pendencias-reais.json').write_text(json.dumps(list(pending.values()),ensure_ascii=False,indent=1))
for filename in ['novos-revisao.json','similares-revisao.json']:
 d=json.loads((R/filename).read_text())
 for n in A('notesInfo',notes=[int(x) for x in d]):
  f={k:v['value'] for k,v in n['fields'].items() if k in ['Text','Extra']}
  assert not conferir(f,d[str(n['noteId'])]['revisao_feedback']),n['noteId']
query=(R/'tabs-pendentes-query.txt').read_text().strip()
with contextlib.redirect_stdout(io.StringIO()):coverage=explicacoes.cobertura(query,call=A)
(R/'tabs-cobertura-final.json').write_text(json.dumps(coverage,ensure_ascii=False,indent=1))
rec=json.loads((R/'aplicacao.json').read_text());metrics=json.loads((R/'render-metricas.json').read_text())
assert not any(x['overflow'] or any(not i['loaded'] for i in x['images']) for x in metrics)
result=f'''# Comentários e QWER — 17/11/2026

Aplicadas e conferidas **115 notas com feedback + 4 similares**, com **3 notas adicionais**, sem excluir notas nem cartões. **Sincronização final concluída.** Propostas fora do Anki e comparação ao vivo antes de gravar; nenhum conflito concorrente encontrado nas notas alteradas. Preparação/revisão deste executor, sem alegar revisão independente ou aprovação de Davi.

- 32 comentários críticos corrigidos; 1 edição elogiada preservada e aprendida.
- 97 notas com QWER: 115 comandos individuais cumpridos e removidos (58 imagem, 32 comentário, 25 escrita). Busca global final por `NEBLI::comando::*`: **zero**.
- Escrita: mecanismos, contexto e alternativas explicitados; corrigidos também sangue do ácino hepático versus bile e P2Y1 versus P2Y12. Quatro similares de microbiota ganharam relações causais (competição, fermentação, permeabilidade); não se afirma reescrita das 200 notas da aula.
- Negrito: primeira linha/blocos também avaliados; cada irmão conferido com seu próprio índice oculto. Pistas e função dos destaques registradas no texto final; o gate exige correspondência por hash, sem substituir julgamento semântico.
- Figuras: recortes focais, setas/rótulos corrigidos, tabela salivar legível; IO com comentário de 22 px no móvel e 24 px no desktop, sem corte. **{len(metrics)} faces renderizadas** a 390/1280 px, zero imagem quebrada ou overflow horizontal. Inspeção visual em contact sheets, novos e refinamentos.
- Novos: citocinas da ativação T, espaços/relevos peritoneais e mesoapêndice. Modelos e revisão próprios em `novos-revisao.json`; originais mantidos.
- Preservação: todos os 154 IDs anteriores encontrados; nenhuma alteração de reps/lapses/intervalo/fator/due ou bandeira pessoal. Oito cartões cujos índices foram removidos ficaram suspensos, conservando IDs e histórico; só a nota 1794508491884 foi dessuspensa por pedido explícito. Prova em `auditoria-historico.json`.
- 22 cópias com origem AnKing registradas com antes/depois e motivos; demais autorais não foram contados como AnKing apenas pelo nome do modelo.

## Prevenção e provas

`nebli.revisao_feedback.conferir`: hash final, alternativa e pista por ocorrência, função por negrito, clareza. `comandos_cumpridos`: evidência da dimensão solicitada. Integração nas rodadas e no gate 11 das novas listas; corridas congeladas preservam contrato. `excesso_negrito`: primeira linha, div/p/li e irmãos reais. **23 testes passaram**; gate final da rodada: **{sum(ok for _,ok in checks)}/{len(checks)}**, com pendências declaradas conforme o contrato da skill.

Regras reescritas no MODELOS-AUTORAL B3/C1, GUIA-1 e revisores; fala literal em FEEDBACKS; críticas/elogio nos GUIA-2/3 e fontes geradoras `comentarios-cards.jsonl`, `exemplares_analise.py`, `analises-feedback-20261117.json`. Fontes e limites de leitura em `FONTES.md`.

## Pendências reais preservadas

1. **Bandeira vermelha de 1792328896320:** conteúdo/IO corrigidos e conferidos. A cor anterior não consta no flag-history nem nos snapshots consultados (os de 25/10 a 12/11 já estão vermelhos). A marca foi preservada, sem adivinhar cor nem esconder a pendência; `pendencias-reais.json` contém somente essa nota.
2. **Tabs dos conteúdos alterados:** não iniciada outra geração em paralelo, pois a sessão Codex já reservou a geração geral. Consulta de incorporação em `tabs-pendentes-query.txt`; cobertura medida no fechamento: `{json.dumps(coverage,ensure_ascii=False)}`. Não se declara Tab atual sem conferência. Não havia Tab marcado ruim nesta rodada.

Backup integral local: `backup-collection-antes.anki2`; backups de notas/cartões/CSS e readback no diretório da corrida. Mídia Kenhub e banco binário não entram no git.
'''
(R/'RESULTADO.md').write_text(result)
p=ROOT/'ESTADO-ATUAL.md';s=p.read_text();lines=s.splitlines()
for i,line in enumerate(lines):
 if line.startswith('- **17/11 — Codex: TODOS os feedbacks pendentes EM CORREÇÃO**'):
  lines[i]='- **17/11 — Codex: comentários/QWER APLICADOS e sincronizados.** `arquivos-trabalho/comentarios-2026-11-17/RESULTADO.md`: 115 notas de feedback + 4 similares, 3 novas; 97 notas com QWER/115 comandos, zero comando restante; 23 testes e gate da rodada aprovados. IDs/histórico preservados. Uma vermelha (1792328896320) permanece por falta de histórico da cor anterior, com conteúdo corrigido. **Sessão de Tabs:** incorporar `comentarios-2026-11-17/tabs-pendentes-query.txt` após as alterações; cobertura em `tabs-cobertura-final.json`. Gates de escrita/negrito persistidos; nada foi sobrescrito nas aulas reservadas ao Claude.'
p.write_text('\n'.join(lines)+'\n')
print('Fechamento conferido:',len(rec['aplicados']),'notas +',len(rec['novos']),'novas;',len(checks),'gates; QWER zero; vermelha preservada; Tabs',coverage)
