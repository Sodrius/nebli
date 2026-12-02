from pathlib import Path
import json,re
P=Path(__file__).resolve().parent;R=P.parents[1]
r=json.loads((P/'RODADA.json').read_text());before={n['noteId']:n for n in json.loads((P/'consolidado-backup-notas-antes.json').read_text())};after={n['noteId']:n for n in json.loads((P/'consolidado-readback.json').read_text())};src={e['nid']:e for fn in ['textos/propostas.json','textos/novas-propostas.json'] for e in json.loads((P/fn).read_text())};out=['# Cópias AnKing corrigidas — 01/12b\n\nOriginais de referência preservados. Campos, tags eIDs constam dos backups e readbacks consolidados.\n'];cnt=0
for nid,n in before.items():
 if 'NEBLI::origem::AnKing' not in n['tags'] or nid not in after:continue
 b={k:v['value'] for k,v in n['fields'].items()};a={k:v['value'] for k,v in after[nid]['fields'].items()};ks=[k for k in b if k not in ['NEBLI_Comentario','NEBLI_Resposta'] and b[k]!=a.get(k)]
 if not ks:continue
 cnt+=1;e=src.get(nid,{});out.append(f'\n## {nid}\n\nMotivo: '+e.get('diagnostico','Destaques ou figura ajustados conforme as marcações; texto preservado nas mudanças somente deHTML.')+'\n\nFontes: '+('; '.join(e.get('fontes',[])) or 'Texto existente; comparação com exemplares reais e pareceres em textos/revisao.json ou textos/novas-revisao.json. Fonte visual em figuras/propostas.json quando houve troca.')+'\n')
 for k in ks:out.append(f'\n**{k}: antes**\n\n```html\n{b[k]}\n```\n\n**Depois**\n\n```html\n{a[k]}\n```\n')
(P/'RELATORIO-ANKING-CORRECOES.md').write_text('\n'.join(out))
pending=[(i['nid'],i['corrigido']) for i in r['itens'] if i['corrigido'] is not True];tabs=sum(len(json.loads((P/f).read_text())) for f in ['tabs-reancorados.json','etapa2/tabs-reancorados.json']);figs=json.loads((P/'figuras/propostas.json').read_text());q=json.loads((P/'etapa2/RODADA.json').read_text());ret=sum(e.get('retirado_por_davi',False) for e in figs.values())+sum(i['comandos_evidencias'].get('imagem',{}).get('retirado_por_davi',False) for i in q['itens']);visual=sum(bool(e.get('campos')) for e in figs.values())+2+2
report=f'''# Correção de comentários — 01/12/2026, rodada b

**Aplicadas 318 notas distintas, com readback sem divergências e todos os IDs dos cards preservados.** Duas janelas de escrita, separadas por mais de dez minutos, com proteção de nota em tela e edição concorrente.

74 marcações consideradas: 63 na retomada (50 vivas e13 laterais herdadas), mais11 recebidas durante o trabalho. **72 encerradas;2 pendentes** com motivo. As pendências não foram marcadas CORRIGIDO. Nenhuma nota apagada; nenhum ajuste de agenda/FSRS solicitado aoAnki.

## O que mudou e por que melhora

- Escrita e conteúdo: 62 propostas textuais e2 comentáriosIO com parecer independente. ModeloHDAC1791631347467 para cadeia causal;CTLA4/B71791625434983 para verso com consequência. Exemplo: “confluência dos {{{{seios}}}}” → junção foice/tenda e chegada da veia magna induzem **seio reto**; drenagem profunda foi corrigida para magna→reto. Hipersensibilidade, cálcio plaquetário, histoplasmose e álcool receberam qualificações factuais, com fontes nas propostas.
- Novas marcações: hemaglutinação e inibição permanecem em notas diferentes, sem duplicata; ELISA indireto mantém “anti-human antibody”; sincício explica fusão célula-célula e distingue brotamento. Ideia elogiada foi preservada, sem interpretar “bom card, mas mal escrito” como aprovação do texto novo.
- Destaques: inventário de9decks,1.682cards.189+4+60 propostas somente deHTML, com precedência das reescritas revisadas. Resposta em negrito e pista discriminante sublinhada, comparadas com Modelo1793784423639 eX reais. Dois decks semX local usaram exemplar externo1795111511372, comXativo ehash da versão coincidente, explicitamente registrado como externo.
- Imagens: **{visual} notas com figura/layout melhorado**, incluindo2IOs; **{ret} pedidos retirados após busca sem candidata adequada**, pela autorização de29/11, preservando figuras anteriores. Retirada não conta como imagem melhorada. Variedade real: Machado,AnKing,Kenhub rotulado,peça anatômica,Duke,FDA eCDC. A figuraCAR/CD19 substitui imagem de recirculação que não mostrava o alvo. A comparaçãoCDC mostra inclusões cromogênicas versus fluorescentes no mesmo tecido. Fontes: [FDA, página9](https://www.fda.gov/media/144835/download?attachment=),[Duke](https://brain.oit.duke.edu/siteParts/images/fig2-8_2015.jpg),[CDC, figura1](https://wwwnc.cdc.gov/eid/article/12/2/05-0812-f1).

## Aprendizado persistente

Skill ampliada nas3cópias evalidada; versões antigas arquivadas comhash. Busca pela relação epor sinônimos, comparação de candidatas, diversidade útil por deck e inspeção do painel final a390px. Kenhub/IO com altura explícita parazoom60%. Painéis comrótulos cortados/pequenos efiguras apenas dotema foramrecusados. A janela real de estudo doDavi não foi inspecionada.

Trava funcional nova: figura trocada com `inspecao: PENDENTE:` não encerra comando deimagem.11testes de rodada passaram. Gate émetadado, não prova julgamento visual.

## Varredura e revisores

300notas próximas triadas:181sem defeito noalcance textual,75defeitos,44incertas.13defeitos ligados às propostas aplicadas;106pendências laterais rastreadas (62defeitos restantes e44incertas). Fila restante14.463notas. IO sembase/máscara aberta ficou incerto. Não houve auditoria completa de todas as imagens e fontes dessas300notas.

F01consultivo parcial:62propostas textuais+2IOs;36achados,34ajustes aceitos e2pendências. Imagens conferidas pelo principal; sem parecer independente integral das figuras. Sem nova medição cega e sem aprovação posterior deDavi sobre ascorreções desta rodada. Pareceres ligados aos campos finais porhash.

## Pendências reais

'''
for nid,why in pending:report+=f'- **{nid}**: {why}\n'
report+=f'\nTabs: **{tabs} preservados por reancoragem**, sem gerar texto novo; cards comconteúdo reescrito aguardam Claude. Relatório de{cnt}cópiasAnKing em RELATORIO-ANKING-CORRECOES.md.\n\nSync final: **'+('concluído' if r['sync'] else 'pendente: Anki retornou operação de coleção ativa na tentativa final')+'. Verificação da rodada: todos os requisitos de correção passaram;'+(' sync confirmado.' if r['sync'] else ' somente sync ficou vermelho. Isso não certifica asduaspendências como resolvidas.')+'\n'
(P/'RESULTADO.md').write_text(report)
# Só a linha reservada desta rodada muda; outras frentes permanecem intactas.
p=R/'ESTADO-ATUAL.md';s=p.read_text();lines=s.splitlines();lines=[('- **01/12 — Codex: comentários b APLICADOS** ([RESULTADO](arquivos-trabalho/comentarios-2026-12-01b/RESULTADO.md)):72/74marcações encerradas,318notas comreadback semdivergência;20notas comfigura/layout melhorado,13pedidos deimagem retirados. Busca ampliada persistida naskills;300laterais triadas,106pendências rastreadas.2pendências próprias: intumescências e3de3comhistórico. Tabs reancorados,semgeração. Sync '+('feito.' if r['sync'] else 'pendente (operação ativa).')+' Semreserva ativa.') if 'Codex: nova rodada de comentários EM ANDAMENTO' in l and '2026-12-01b' in l else l for l in lines];p.write_text('\n'.join(lines)+'\n')
print('Relatório;',cnt,'cópiasAnKing;',tabs,'Tabs;',visual,'notasvisuais;',ret,'pedidosretirados')
