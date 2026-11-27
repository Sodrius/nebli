import json
from pathlib import Path
P=Path(__file__).resolve().parent
r=json.loads((P/'RODADA.json').read_text())
s=json.loads((P/'SIMILARES.json').read_text())
org={1790999836655,1792695019915,1792756972610}
write={1791625436032,1792753616942,1792786396137,1792786398632,1792786404060,1793301692166,1792695022241,1792695033836,1792695057292,1792786399910,1792065183130}
image={1791629595197,1791630172920,1791630174044,1792695020938,1793199677071,1793199691883,1792753608593,1793301693666,1792176896658}
anat={1792713393203,1792713402378}
family={1792170505326,1792695033091,1792713410955,1792753624591}
formatting={1791014714525,1792788316281}
interface={1792787231967}
ind={
'org':'Organizar estímulos e comparações antes de multiplicar avulsos.',
'write':'Reescrever a lacuna no alvo específico e preservar a indução.',
'image':'Conferir figuras reais contra o alvo e a escala exibida.',
'anat':'Conferir a seta no próprio tecido e nos vizinhos anatômicos.',
'family':'Elogio e pergunta sobre seleção exigem inspeção do conjunto.',
'formatting':'Revisão de negrito e sublinhado (1792788316281):',
'interface':'Pedido de interface exige instalação e teste na revisão.'}
causes={
'org':'Os estímulos relacionados estavam espalhados em cards semelhantes, sem um eixo comum visível para discriminar cada hormônio.',
'write':'A frente anterior escondia palavra genérica ou usava uma frase longa/negativa, reduzindo a pista útil para recuperar o conceito específico.',
'image':'A figura estava ausente, pequena ou não apontava com clareza o alvo visual que a pergunta exige reconhecer.',
'anat':'A identificação dependia da continuidade dos vasos e ductos; o rótulo anterior não havia sido conferido contra a estrutura efetivamente apontada.',
'family':'A decisão inicial olhava um card isolado e não documentava os vizinhos, suspensos e recortes diferentes da mesma família.',
'formatting':'O destaque foi colocado na resposta oculta ou não tinha uma função de leitura explícita para o contexto visível.',
'interface':'O registro de gostei existia no log, mas o estado não era visível durante a revisão sem abrir outro elemento.'}
examples={
'org':'1790999836655: CCK isolada → gastrina, secretina e CCK no mesmo eixo de estímulos.',
'write':'1793301692166: lista de ausências → comparação direta entre fusão viral e macrófagos.',
'image':'1793199677071: imagem fixa de 380 px → painel focal em largura responsiva.',
'anat':'1792713393203: seta no ducto com nome de artéria → card suspenso após inspeção.',
'family':'1792170505326: dois cards de equinocandinas → um duplicado já suspenso.',
'formatting':'1791014714525: negrito na lacuna → negrito nos estímulos visíveis.',
'interface':'1792787231967: X sem estado visível → coração inserido pelo complemento; falta validar na tela.'}
for it in r['itens']:
 nid=it['nid']
 cat=next(k for k,v in [('org',org),('write',write),('image',image),('anat',anat),('family',family),('formatting',formatting),('interface',interface)] if nid in v)
 hit=s[str(nid)]
 it['familia']=cat
 it['similares']={'busca':f"Anki: {hit['query']}; inspecionei Text/Extra ou Nome PT dos nids em SIMILARES.json",'nids':[x['nid'] for x in hit['inspected']],'corrigidos':[]}
 it['causa']=causes[cat]+' Caso: '+it['card'][:75]
 it['prevencao']={'gate':'imagens_legiveis' if cat=='image' else '',
 'nao_mecanizavel':'' if cat=='image' else 'A pertinência semântica e o posicionamento real exigem leitura humana do card, dos vizinhos e da fonte; o teste estático não decide isso.',
 'indicacao':ind[cat], 'exemplo':examples[cat]}
 if nid==1792065183130: it['corrigido']='pendente: Davi escreveu “vou melhorar, aprende”; preservar sua edição futura e então avaliar o exemplar antes de retirar o comando.'
 elif nid==1792787231967: it['corrigido']='pendente: complemento instalado, mas o Anki aberto precisa recarregá-lo e a posição junto à bandeira ainda precisa ser conferida na revisão.'
 else: it['corrigido']=True
r['sync']=True
(P/'RODADA.json').write_text(json.dumps(r,ensure_ascii=False,indent=1))
