import json
from pathlib import Path
P=Path(__file__).resolve().parent;R=P.parents[1]
f=json.loads((P/'familias.json').read_text());p=R/'flashcards/projeto/MODELOS-AUTORAL.md'
s='\n# PARTE L — Rodada 01/12b: busca visual pela relação e revisão factual\n\nO pedido de Davi foi “variedade e qualidade conforme o que já indiquei”. O ✓ abaixo é correção do executor, não aprovação de Davi.\n'
exemplos={
'imagem':('1794790688963','Figura genérica da carótida em cada ramo','Painel do trajeto cervical/intracraniano, vista da órbita e mapa de ramos conforme cada objetivo'),
'escrita':('1792351102383','confluência dos {{seios}}','junção da foice com a tenda + recebe magna → {{reto}}'),
'verso':('1792350077936','the professor gives to the ACA','continuidade da face medial ao bordo superior e contraste com o território lateral MCA'),
'destaques':('1794421451630','{{c1::neuro-hipófise}} sem resposta negrita','{{c1::<b>neuro-hipófise</b>}} e pista sublinhada'),
'conteudo':('1795119230459','álcool favorece cirrose, not DNA damage','lesão crônica e regeneração; acetaldeído e radicais também podem lesar DNA')}
for key,v in f.items():
 nid,a,b=exemplos[key];s+=f'\n## L{list(f).index(key)+1}. {key}\n\n**Anti {nid}**, família guiada pelo Modelo {v["modelo"]["nid"]}. ✗ `{a}` → ✓ `{b}`. {v["diferenca"]}\nIndicação: {v["prevencao"]["indicacao"]}\nMesma família (rodada comentarios-2026-12-01b): '+', '.join(map(str,v['nids']))+'.\n'
with p.open('a') as h:h.write(s)
with (R/'flashcards/projeto/APRENDIZADO-REVISOR.md').open('a') as h:h.write((P/'textos/LICOES-REVISOR.md').read_text()+'\n- (imagem; 1794790688963) Pedido explícito de ampliar fontes leva a comparar atlas, cadáver e livro pela relação; disponibilidade do arquivo não prova alvo nem legibilidade. Prancha final revisada separadamente.\n')
with (R/'flashcards/projeto/APRENDIZADO-COMENTARIOS.md').open('a') as h:h.write('''\n## 01/12/2026 — rodada `arquivos-trabalho/comentarios-2026-12-01b`\n\n- Pedido: ampliar busca de imagens para variedade e qualidade já na entrega. Aprendizado persistido na skill e no MODELOS-AUTORAL, sem tratar figura retirada como figura melhorada.\n- Revisão independente textual: 51 propostas; 18 preservadas, 31 ajustadas, duas pendentes (limites de intumescências e agrupamento três de três com quatro irmãos estudados). Dois comentários de IO revistos à parte. Exemplos concretos: superior ainda visível no destino entregava grupo venoso; alvo indesejados na via hiperdireta era genérico apesar do mecanismo corrigido.\n- Varredura: 300 notas; 181 sem defeito no alcance textual da triagem, 75 defeitos, 44 incertas. Suspeitas visuais não inspecionadas não viram aprovação. Pendências e vínculos com correções de destaques guardados na rodada. Sem validação posterior das correções de hoje e sem nova medição cega F01.\n''')
print('Famílias e aprendizado registrados')
