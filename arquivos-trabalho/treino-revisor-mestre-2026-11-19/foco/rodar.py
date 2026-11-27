import json
import subprocess
import tempfile
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

d=Path(__file__).resolve().parent
root=d.parent.parent.parent
modelos=(root/'flashcards/projeto/MODELOS-AUTORAL.md').read_text().splitlines()
ids=('1793784423639','1794245993191','1790981519924','1791631343592','1792756972610')
examples='\n'.join(s for s in modelos if s.startswith('**') and any(i in s for i in ids))[:4500]
base=json.loads((d.parent/'treino.json').read_text())
base=json.dumps([{k:x[k] for k in ('frente','verso','rotulo','feedback')} for x in base],ensure_ascii=False)
tipos={
'cards':('Julgue só a dimensão declarada no item. Ignore outros defeitos. ',
         'NEGRITO: o destaque deve guiar para o discriminador da recuperação e pode estar no cloze quando é a própria informação discriminante. Cobrir linha inteira dilui a pista. Não exija negrito apenas por ausência; nomeie o trecho e a função. LACUNA: tape a ocorrência, identifique o alvo que importa, procure resposta concorrente no mesmo nível, resposta entregue ou detalhe lateral. Separe condição visível de resposta a recuperar. Julgue cada card isoladamente mesmo se achar semelhança. Exemplos reais anotados: '+examples),
'cobertura':('Determine se as frentes do pacote cobram o alvo indicado. Extra não conta como recuperação. ',
             'Enumere a relação FONTE → ALVO → LACUNA OU PERGUNTA. Cite qual resposta o estudante precisa dar e em qual frente. Relação apenas nomeada, visível na frente sem ser necessária para acertar, no Extra, genérica ou distribuída sem elo necessário é parcial ou ausente. Se um irmão ou frente associada fornecida cobra o elo, conte. Localize a falta na fonte. Examine cada pacote separadamente mesmo se achar semelhança.'),
}
def call(task):
    kind,style=task
    aberta = kind == 'deck-aberto'
    n=f'{kind}-{style}'
    if aberta:
        kind='cobertura'
    entrada=json.loads((d/f'{kind}-entrada.json').read_text())
    if kind=='historico':
        kind='cards'
    if aberta:
        entrada=[{k:v for k,v in c.items() if k!='alvo'} for c in entrada if c['escopo']=='deck']
    if aberta:
        prompt=('Use somente o prompt. Não leia arquivos nem use ferramentas. '
                'Para cada pacote, encontre toda relação ensinada na fonte que as frentes não exigem recuperar. '
                'Use o contexto apenas para julgar a cobertura destas fontes. Considere cobertura de cada conceito e de cada exemplo nomeado. '
                'Uma informação no Extra não fecha cobertura. '
                'Responda somente JSON no formato {"resultados":[{"id":"C01","faltas":[{"ref":"L9","relacao":"a relação ausente"}]}]}. '
                'Use lista vazia para pacote completo. ' +
                (tipos[kind][1] if style=='foco' else 'Julgue com estas referências de feedback rotulado: '+base))
    else:
        prompt=('Use apenas o conteúdo do prompt. Nenhuma ferramenta ou arquivo. '
                'Responda uma linha por item no formato ID seguido de bom, defeito ou incerto, seguido da evidência breve. '
                'Bom em cobertura significa que o alvo indicado precisa ser recuperado. '
                +tipos[kind][0]+(tipos[kind][1] if style=='foco' else 'Julgue de acordo com estes exemplos rotulados: '+base))
    prompt+='\n'+json.dumps(entrada,ensure_ascii=False)
    if style=='regressao':
        prompt += ('\nAntes de aprovar, confira duas falhas frequentes. Destaque apenas no texto oculto não orienta '
                   'a leitura da pergunta. Se o critério visível for importante, verifique se algum destaque torna '
                   'essa pista localizável. Em contraste com duas lacunas ou duas metades, teste se a parte '
                   'visível permite responder simplesmente por oposição, sem recuperar nenhum elo novo. '
                   'Isso só é defeito quando a oposição entrega a relação e não quando o contexto delimita a pergunta. '
                   'Para todo defeito, cite qual trecho visível causa o problema.')
    start=time.monotonic()
    with tempfile.TemporaryDirectory() as work:
        p=subprocess.run(['codex','exec','--ephemeral','--sandbox','read-only','--skip-git-repo-check','--json','-c',
            'model_providers.openai.supports_websockets=false','-o',str(d/f'{n}.txt'),'-'],
            input=prompt,text=True,cwd=work,capture_output=True,timeout=190)
    (d/f'{n}.jsonl').write_text(p.stdout)
    (d/f'{n}.execucao.json').write_text(json.dumps({'exit':p.returncode,'segundos':round(time.monotonic()-start,2)}))
    print(n,p.returncode,flush=True)
with ThreadPoolExecutor(max_workers=4) as pool:
    kinds=['deck-aberto'] if '--deck-aberto' in sys.argv else ['historico'] if '--historico' in sys.argv or '--regressao' in sys.argv else list(tipos)
    styles=('regressao',) if '--regressao' in sys.argv else ('base','foco')
    list(pool.map(call,[(k,s) for k in kinds for s in styles]))
