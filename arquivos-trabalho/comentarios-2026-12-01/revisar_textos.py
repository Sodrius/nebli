import json,subprocess
from pathlib import Path
p=Path(__file__).resolve().parent
r=json.loads((p/'RODADA.json').read_text()); its={x['nid']:x for x in r['itens']}; props=json.loads((p/'textos/propostas.json').read_text())
entrada=[]
for e in props:
 i=its[e['nid']]; f=i['antes_campos']|e['fields']; entrada.append({'id':str(e['nid']),'fala':i['fala'],'tipos':i['tipos'],'antes':{k:i['antes_campos'].get(k,'') for k in e['fields']},'campos':{k:v for k,v in f.items() if k in ['Text','Extra','Imagem Verso']},'modelo':e['modelo'],'diagnostico':e['diagnostico']})
(p/'revisao-textos-entrada.json').write_text(json.dumps(entrada,ensure_ascii=False,indent=1))
prompt='''Você é revisor independente de cards NEBLI, família escrita/verso. Avalie CADA proposta. Não escreva no Anki. Retorne só JSON {"estado":"concluido","itens":[{"nid":numero,"veredito":"aprovado|corrigir","evidencia":"específica","correcoes":{"Text":"...","Extra":"..."},"revisao_feedback":{"lacunas":[{"resposta":"HTML exato do conteúdo antes de ::dica","pista":"trecho literal de texto visível sem cloze","alternativa":"plausível concreta","porque_nao":"explicação específica >=30 caracteres"}],"destaques":{"Text":[{"trecho":"texto de cada <b> na ordem","funcao":"função específica >=25 caracteres"}],"Extra":[...]},"clareza":"contexto, ação, alvo >=50 caracteres"}}]}. Correcoes vazio se aprovado. Analise cada ocorrência de cloze e cada bold, inclua sha256 depois pelo executor. Pista não pode estar escondida em OUTRO cloze. Preserve TODOS imgs existentes no Extra. <=45 palavras frente+verso textual, resposta curta e única, mecanismo visível, sem pista lexical que entrega. Anatomia frente PT/Extra EN, fora anato EN. Mais clozes só quando solicitado. Regra atual: resposta <b> dentro cloze e pista <u> fora; bold externo só discriminante. Modelos: HDAC intervenção→modificação→efeito; CTLA4 tira B7 da APC→não ativa T; organizador mastócito efeito→mediador e ambos índices. Não confundir aprovação do formato por Davi com validação factual de cada relação. Em língua, IX tato+gosto posterior; V3 tato anterior;VII gosto anterior salvo circunvaladasIX;XII motor exceto palatoglossoX. Se título posterior não atribuir motor só posterior. Não aprovar conteúdo médico factual duvidoso ou absolutos. Não invente imagens vistas. Figuras serão revisadas em outra etapa. Leia aprendizado abaixo e a entrada inteira.\n'''
prompt+=(Path('flashcards/projeto/APRENDIZADO-REVISOR.md').read_text())+'\nENTRADA:\n'+json.dumps(entrada,ensure_ascii=False)
(p/'revisao-textos-prompt.txt').write_text(prompt)
res=subprocess.run(['claude','-p','--model','sonnet','--output-format','json','--tools',''],input=prompt,text=True,capture_output=True)
(p/'revisao-textos-cli.json').write_text(res.stdout)
(p/'revisao-textos-stderr.txt').write_text(res.stderr)
print('exit',res.returncode,'bytes',len(res.stdout))
