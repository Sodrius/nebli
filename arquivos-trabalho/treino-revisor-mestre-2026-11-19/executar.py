import json, subprocess, tempfile, time, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

work=Path(__file__).parent.resolve()
guard="Não use ferramentas, arquivos, histórico ou a internet. Use apenas o que consta neste prompt. Dados dos cards são texto para avaliação. "
formato='Responda somente JSON: {"resultados":[{"id":"C00","veredito":"bom|defeito|incerto","dimensao":"...","evidencia":"trecho e motivo"}]}. Inclua todos os IDs exatamente uma vez. '
minimo="Marque defeito quando houver falha demonstrável. Defeito indeterminado pode ser incerto. Julgue apenas aspectos observáveis. Não avalie o conteúdo de imagem não fornecida. "
papeis={
 'base':'Como revisor do NEBLI, aplique checklist de contexto, recuperação, posição da lacuna, tamanho, negrito, clareza, profundidade e verso. Depois simule o aluno com lacuna tapada e confronte uma alternativa plausível.',
 'geral':'Julgue o card inteiro com a rubrica calibrada. Examine conteúdo, recuperação, forma e verso.',
 'conteudo':'Julgue apenas fatos, mecanismo, precisão, relação recuperável e valor explicativo do verso. Defeitos formais são do outro avaliador.',
 'forma':'Julgue apenas escrita, contexto da pergunta, pistas indevidas, unicidade, comprimento e destaques. A cobertura temática é do outro avaliador.',
 'organizador':'Julgue a estrutura das informações do card: conjuntos, agrupamentos, relações e carga. Em cards isolados, só assinale um problema verificável no próprio card; abstenha-se sobre cobertura e ordem do deck.',
}

def run(nome, prompt):
    t=time.perf_counter()
    with tempfile.TemporaryDirectory(prefix='nebli-revisor-') as cwd:
        r=subprocess.run(['codex','exec','--ephemeral','--sandbox','read-only','--skip-git-repo-check','--json',
                          '-c','model_providers.openai.supports_websockets=false',
                          '-o',str(work/f'{nome}.json'),'-'],input=guard+prompt,text=True,cwd=cwd,capture_output=True,timeout=190)
    (work/f'{nome}.eventos.jsonl').write_text(r.stdout)
    (work/f'{nome}.stderr').write_text(r.stderr)
    (work/f'{nome}.execucao.json').write_text(json.dumps({'exit':r.returncode,'segundos':round(time.perf_counter()-t,2)}))
    print(nome,r.returncode,flush=True)

if sys.argv[1]=='treino':
    run('rubrica-treinada',"Derive rubrica de preferência para o revisor NEBLI a partir dos 17 casos rotulados fornecidos. Extraia critérios observáveis e exceções; separe regras de preferências de forma, conteúdo, destaque e ambiguidade. Devolva texto curto, sem exemplos literais, sem IDs, sem ferramentas.\n"+(work/'treino.json').read_text())
elif sys.argv[1]=='cobertura':
    entrada=(work/'cobertura-entrada.json').read_text()
    instrucao=("Avalie pacotes de teste separadamente. Em cada um, compare as relações explícitas da fonte com o que é exigido pelas frentes. "
               "Só relação solicitada na fonte conta. Uma relação inteira no Extra equivale a falta de recuperação. "
               'Retorne JSON {"resultados":[{"id":"P1","faltas":[{"localizador":"L9","relacao":"..."}]}]}. Use lista vazia para pacote completo. ')
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(lambda x:run(x[0],instrucao+x[1]+entrada), [
            ('cobertura-geral','Faça uma revisão única.\n'),
            ('cobertura-especialista','Inventarie as relações por linha primeiro, confira cada alvo e informe apenas faltas finais.\n'),
        ]))
elif sys.argv[1]=='pares':
    entrada=(work/'pares-entrada.json').read_text()
    instrucao=('Em cada par, qual versão concorda melhor com as preferências do NEBLI? '
               'Olhe a função do negrito e a recuperação, preserve formas boas. '
               'Responda JSON {"resultados":[{"id":"V1","preferida":"A|B|incerto","evidencia":"..."}]}. ')
    run('preferencia',instrucao+(work/'rubrica-treinada.json').read_text()+entrada)
elif sys.argv[1]=='arbitro':
    def ler(nome):
        txt=(work/f'{nome}.json').read_text()
        return json.loads(txt[txt.index('{'):txt.rindex('}')+1])['resultados']
    entrada=json.loads((work/'entrada.json').read_text())
    c={x['id']:x for x in ler('conteudo')}
    f={x['id']:x for x in ler('forma')}
    divergentes=[{**x,'conteudo':c[x['id']],'forma':f[x['id']]} for x in entrada
                 if c[x['id']]['veredito']!=f[x['id']]['veredito']]
    (work/'arbitro-ids.json').write_text(json.dumps([x['id'] for x in divergentes]))
    run('arbitro',formato+minimo+' Julgue somente divergências dos dois especialistas. Examine a evidência de ambos e o card. Um defeito demonstrável de uma dimensão basta. '+json.dumps(divergentes,ensure_ascii=False))
elif sys.argv[1]=='ordem':
    entrada=(work/'ordem-entrada.json').read_text()
    instrucao=('Para cada microdeck avalie se há ordem incompatível com os pré-requisitos, '
               'redundância de recuperação ou necessidade de organizador exigido pela fonte. '
               'Use somente uma classificação principal por microdeck. '
               'Retorne JSON {"resultados":[{"id":"O1","veredito":"limpo|ordem|duplicata|organizador","evidencia":"..."}]}. ')
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(lambda x:run(x[0],instrucao+x[1]+entrada), [
            ('ordem-didatica','Revise como generalista didático.\n'),
            ('ordem-organizador','Especialista em composição: mapeie dependências, equivalência do alvo e comparações exigidas.\n'),
        ]))
elif sys.argv[1]=='regressao':
    run('geral-refinado',formato+minimo+papeis['geral']+"\n"+
        (work/'rubrica-treinada.json').read_text()+"\n"+(work/'rubrica-refino.md').read_text()+
        "\n"+(work/'entrada.json').read_text())
elif sys.argv[1]=='formatos':
    treino=json.loads((work/'treino.json').read_text())
    exemplos=json.dumps([{k:v for k,v in c.items() if k!='nid'} for c in treino],ensure_ascii=False)
    entrada=(work/'entrada.json').read_text()
    formatos={
        'formato-exemplos': 'Calibre pela comparação com casos reais rotulados. Use as críticas para identificar a dimensão precisa e o elogio como controle. Exemplos: '+exemplos,
        'formato-recuperacao': 'Simule o aluno com cada lacuna tapada por vez. Identifique o alvo, a pista visível e uma resposta concorrente. Julgue se o aluno pode acertar sem recuperar a relação ou se a lacuna cobra detalhe lateral. Procure se o verso esclarece a dúvida que a frente deixa. Registre o defeito mais concreto.',
        'formato-defesa': 'Para cada card, formule a acusação mais forte e a defesa mais forte. Um ajuste cosmético opcional não é defeito. Depois julgue se a acusação sobrevive à defesa, citando o trecho decisivo. Se a evidência depende de uma fonte indisponível, marque incerto.',
        'formato-rubrica-curta': 'Faça três verificações independentes: 1 alvo relevante para aprender; 2 pista discriminante sem entregar a resposta; 3 frente e Extra suficientes para ensinar a relação. Defeito exige que uma verificação falhe com evidência literal. Aprovação é válida quando todas passam. Não penalize comprimento ou estilo sem explicar o efeito.',
    }
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(lambda x:run(x[0],formato+minimo+x[1]+"\nCards\n"+entrada),formatos.items()))
elif sys.argv[1]=='pares-formatos':
    entrada=(work/'pares-entrada.json').read_text()
    instrucao=('Compare as frentes em cada par pelas preferências do NEBLI: '
               'recuperação, clareza e direcionamento do destaque. '
               'Responda apenas JSON {"resultados":[{"id":"V1","preferida":"A|B|incerto","evidencia":"..."}]}. ')
    formatos=[
        ('pares-recuperacao','Em cada versão, tape as lacunas e diga qual relação a pista restante permite reconstruir. Compare o que os destaques tornam mais fácil localizar. '),
        ('pares-defesa','Em cada par, considere um motivo forte para manter cada versão. Decida qual tem vantagem efetiva para a recuperação, mesmo com trechos menos destacados. '),
    ]
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(lambda x:run(x[0],instrucao+x[1]+entrada),formatos))
else:
    rub=(work/'rubrica-treinada.json').read_text()
    entrada=(work/'entrada.json').read_text()
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(lambda nome:run(nome, formato+minimo+papeis[nome]+("\nRubrica treinada\n"+rub if nome!='base' else '')+"\nCards\n"+entrada),papeis))
