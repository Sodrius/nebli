import json,re,html
from pathlib import Path
P=Path(__file__).parent;ROOT=P.parents[1];G=ROOT/'flashcards/projeto';D=json.loads((P/'propostas.json').read_text());R=json.loads((P/'RODADA.json').read_text());N={n['noteId']:n for n in json.loads((P/'notas.json').read_text())}
def plain(t):return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t))).strip()
POS={
1792713403703:"Davi: lindo card. Aprova o trajeto biliar como cadeia espacial com origem, confluência e destino; preservar o estado vivo. Não implica transformar toda lista em sequência.",
1792713406304:"Davi: esse deck de anato tem que virar referência para os próximos decks de anatomia. Referência de composição por IO de estrutura, relações teóricas e organizadores; conferir nomes e setas em cada nova fonte. Elogio do deck não aprova erros locais já apontados.",
1794245981390:'X10/11 aprova relação nervo→modalidade→território: lesão do facial, gustação e dois terços anteriores. Duas lacunas curtas recuperam relações complementares; verso localiza a corda do tímpano. Não significa que todo card deva ter dois índices.',
1792697136054:'X09/11 aprova contraste espacial concreto: forame intervertebral lateral e passagem de nervo versus forame vertebral central e medula. Mesmo termo-base, duas funções, sem esconder descrição inteira; a figura dá vizinhança.',
1792659592552:'X09/11 aprova enunciado natural que distingue onfalocele pela persistência de herniação no cordão; imagem e saco peritoneal apoiam o limite. Não copiar automaticamente imagens numerosas nem extrapolar para todos os defeitos de parede.',
1791625434333:'X09/11 aprova pergunta clínica/básica direta: estímulo da produção de IgE→IL-4. O contexto negritado está fora da lacuna e o verso distingue IL-13 em uma linha; concisão decorre do alvo, não de cortar mecanismo necessário.',
1791630909341:'X09/11 aprova teste→agente provável: tubo germinativo positivo induz Candida albicans, com imagem. Aprovação da frente não atesta todo o Extra; tubo germinativo também pode ocorrer em C.dubliniensis e não é exclusivo de albicans.',
1792170508078:'X09/11 aprova ligação α-amanitina→RNA polimeraseII, com contexto e classe da toxina. O verso explica concentração hepática e toxicidade; não usar todo o comprimento do verso como requisito universal.',
1792695018715:'X09/11 aprova sequência do ciclo viral, preservando etapas visíveis e índices escolhidos por Davi. Uma ordem biológica comum dá função à lista; não converter toda lista em índice único nem impor um cloze por linha.',
1792786399910:'Elogio literal melhorei, anota como exepmlar e X09/11: comparação do mesmo ato, corte, em dois substratos. Negrito em dsRNA cut/mRNA cut discrimina Dicer de Argonaute; mesmo índice recupera o contraste. Preservar edição exata.',
1792081484462:'X09/11 aprova localização pós-primária→ápices com radiografia correspondente. Comando simultâneo pede melhorar o comentário; aprovação de frente não equivale a aprovação do verso corrigido pelo executor.',
1793199690258:'X08/11 aprova fator de virulência→fusão→sincício. Pedido literal requer acrescentar o exemplo RSV no verso; preservar frente e explicar que F também existe em outros vírus.',
1792588686971:'X08/11 aprova ordem rostral→caudal do tronco em três termos e um índice. Critério espacial e separação após o título dão sentido ao conjunto; não é autorização para listas sem eixo.',
1791630905768:'Davi agora ese card está ótimo e X08/11: histologia com leveduras ovais dentro de macrófagos induz Histoplasma. Figura mostra a morfologia pedida; preservar o estado elogiado, sem apresentar futura edição como aprovada.',
1793301698344:'X08/11 aprova perda hepatocitária crônica→septos de colágeno→arquitetura alterada. Verso distingue reticulina, também colágenoIII, da deposição/reorganização fibrosa; mecanismo curto não vira sinônimo impreciso.',
1792753624343:'X08/11 aprova nomenclatura de influenza pelos antígenos HA/NA com exemplo H1N1. O alvo é identificação dos antígenos; o Extra não autoriza generalizar neutralização equivalente entre HA e NA.',
1791627550403:'X08/11 aprova condição unbound→localização citoplasmática do receptorGR. Comando q pede apoio visual; figura da aula35 contrasta menos/mais cortisol. O X não aprova a figura nova antes de Davi vê-la.',
1793476863707:'X08/11 aprova istmo gástrico como origem e migração para cima/baixo como eixo de diferenciação. Comando de imagem permanece válido; preservar frente e melhorar legibilidade do compartimento no apoio.',
1791625427907:'Davi MELHOREI O NEGRITO: Memory e fragmentos Lymph-node/Peripheral-tissue distinguem destino das T de memória sem negritar linhas inteiras. Conservar redação e índices; q simultâneo pede avaliar a figura, sem invalidar a edição.',
1792787231967:'Davi EXEMPLO DE BOM ORGANIZDADOR: três ações concretas de RNAs induzem nomes pelo mecanismo, não pelas iniciais. Um índice e título separado, negrito restrito ao contexto. Preservar o estado aprovado; não impor que todo RNA se encaixe só numa ação.'}
RULES={
'imagem-foco':'Toda figura, de autoria ou acervo adaptado, deve ocupar espaço útil e mostrar o alvo com rótulos legíveis a390px; medir largura computada com CSS real. Figura pequena, montagem ampla ou limite de altura exigem recorte/painéis ou troca da fonte; CSS não recupera informação perdida.',
'organizador':'O organizador compara pelo mesmo critério concreto em cada linha e cobra o termo essencial mais curto inequívoco; contexto visível, título separado dos itens e índices escolhidos pelo ganho de recuperação. Não esconder frase inteira quando só o nome discrimina.',
'negrito':'Negritar apenas contexto e fragmento discriminante fora da lacuna; não destacar cada palavra da linha. A edição elogiada de Davi é preservada. Se tudo aparece em negrito, o destaque perdeu função.',
'verso-causal':'O Extra responde por que ou como o fato ocorre, com cadeia causal curta, contraste ou exemplo específico; não repetir a frente nem inserir ressalvas laterais. Estudar o Extra AnKing do mesmo tipo de informação e verificar sua precisão; aprovação da frente não aprova o verso.',
'anatomia-io':'Nome anatômico deve ser o mínimo inequívoco no contexto da figura; manter o qualificador discriminante e corrigir também o rótulo desenhado. Conferir o ponto da seta na fonte/manual: verde, slug e nome correto não provam identificação anatômica.',
'escrita':'A frente usa uma afirmação ou pergunta natural com contexto e ação que discriminem a resposta; a lacuna cobra só o alvo essencial. Reescrever preservando o conteúdo e deslocar explicação para o verso, sem criar resposta genérica inferível.',
'elogio':'Registrar o estado explicitamente elogiado como exemplar, com trecho literal e dimensão que funcionou; preservar edições do estudante e não atribuir aprovação às correções posteriores do executor.',
'redundancia':'Quando a mesma identificação ou relação já é recuperada por outro card, associar ao card preservado e retirar o excedente com justificativa e histórico; não excluir notas nem interpretar suspensão pessoal como reprovação.'}
# Rewrite existing rule in place. Specific recorded examples below are evidence, not another layer.
p=ROOT/'MEMORY.md';s=p.read_text();old='Preparar tudo fora do Anki e fazer uma escrita curta por `nebli.decks.escrita()`, excluindo a nota em tela e irmãos, sem sincronizar enquanto Davi estuda.';new=old+' O tamanho da figura é conferido também no CSS computado a390px, em todas as origens; montagem e limite de altura não podem comprimir o alvo. O Extra usa o padrão causal ou contraste do AnKing do mesmo tipo, com exemplo concreto quando necessário, sem copiar imprecisões do acervo.';s=s.replace(old,new)if new not in s else s;p.write_text(s)
p=G/'GUIA-1-REGRAS.md';s=p.read_text();marker='## Critérios vigentes de escrita e conferência'
if marker not in s:s=s.replace('\n\n','\n\n'+marker+'\n\n'+'\n'.join('- '+r for r in RULES.values())+'\n\n',1)
p.write_text(s)
# Source analyses persist exact cases and limits for regenerated guide.
p=G/'exemplares_analise.py';s=p.read_text();marker='# Rodada10/11: estado aprovado e limites explícitos.'
if marker in s:s=s[:s.index(marker)]
s+='\n'+marker+'\nEXEMPLARES.update('+repr(POS)+')\nNOTAS.update('+repr({int(k):v['motivo']+' Correção do executor, sem elogio novo; antes/depois em comentarios-2026-11-10/propostas.json.'for k,v in D.items()})+')\n';p.write_text(s)
p=G/'GUIA-2-EXEMPLARES.md';s=p.read_text();marker='## Exemplares da rodada10/11'
if marker not in s:
 block=marker+'\n\n'
 for nid,analysis in POS.items():
  n=N.get(nid);f=n['fields']if n else {};t=f.get('Text',f.get('Nome PT',{})).get('value','');it=next((i for i in R['itens']if i['nid']==nid),{});block+=f'### {nid}\n\nDavi: '+(it.get('fala')or'X/gostei registrado no log vivo')+'\n\nEstado aprovado: '+plain(t)+'\n\n'+analysis+'\n\n'
 s=s.replace('\n\n','\n\n'+block,1)
p.write_text(s)
p=G/'GUIA-3-ANTI.md';s=p.read_text();marker='## Antiexemplares da rodada10/11'
if marker not in s:
 block=marker+'\n\nAntes/depois integrais e similares medidos na corrida. Alteração preparada não é aprovação nova de Davi.\n\n'
 for it in R['itens']:
  v=D[str(it['nid'])];nid=it['nid'];before=v['antes'].get('Text')or v['antes'].get('Nome PT','');after=v['fields'].get('Text')or v['fields'].get('Nome PT')or before
  if v['familia']=='elogio':continue
  block+=f'### {nid} · {v["familia"]}\n\nDavi: '+(it.get('fala')or', '.join(it['tipos']))+'\n\nAntes: '+plain(before)+'\n\nDepois: '+plain(after)+'\n\n'+v['motivo']+'\n\nLimite: a correção resolve a dimensão explicitada; não aprova todo o formato nem prova superioridade de retenção. Campos completos, fonte e similares no recibo da rodada.\n\n'
 s=s.replace('\n\n','\n\n'+block,1)
p.write_text(s)
for it in R['itens']:
 v=D[str(it['nid'])];fam=v['familia'];similar=[int(k)for k,x in D.items()if x['familia']==fam]
 it.update({'familia':fam,'similares':{'busca':'Snapshot global de notas NEBLI e reserva; famílias por campos inteiros, atributos de largura, nomes mínimos, fonte da figura, clozes e critério comum. Inspeção dos candidatos nos artefatos da rodada, sem presumir defeito por suspensão.','nids':sorted(set(similar+[it['nid']])),'corrigidos':[]},'causa':v['motivo'],'prevencao':{'gate':'gates.imagens_legiveis'if fam=='imagem-foco'else'','nao_mecanizavel':''if fam=='imagem-foco'else'O significado do alvo, a ambiguidade e a posição anatômica exigem leitura científica e comparação com exemplar e fonte; contagens e nomes não certificam esse julgamento.','indicacao':RULES.get(fam,RULES['escrita']),'exemplo':plain(v['antes'].get('Text')or v['antes'].get('Extra')or v['antes'].get('Nome PT',''))[:180]+' → '+plain(v['fields'].get('Text')or v['fields'].get('Extra')or v['fields'].get('Nome PT')or 'preservar edição aprovada')[:180]},'corrigido':False})
(P/'RODADA.json').write_text(json.dumps(R,ensure_ascii=False,indent=1))
stats=json.loads((P/'stats/resumo.json').read_text());rows=[x for x in stats['grupos']if x['uc']in ['UC03','UC07']and x['fase']=='revisao'and x['intervalo_previo']in ['1-6-dias','7-20-dias']]
text='# Revisões e preferências10/11\n\nSnapshot somente leitura: '+str(stats['cards'])+'cards/'+str(stats['eventos'])+'eventos. Formato atual pode diferir do formato histórico.\n\n'
for g in rows:text+=f"- {g['uc']} · {g['formato']} · {g['intervalo_previo']}: {g['cards']}cards/{g['eventos']}eventos; {g['falhas']}falhas; acerto{g['acerto_revisoes']:.1%}; intervalo prévio mediano{g['intervalo_previo_mediano_dias']}d; tempo{g['tempo_mediano_ms']/1000:.2f}s.\n"
text+='\nAprendizagem/reaprendizagem está separada no resumo.json. Organizadores têm amostra e intervalos diferentes, sobretudo apenas6eventos UC03 e4UC07 em7–20dias; não sustentam comparação causal. UC não equivale a assunto: conteúdo, idade, seleção pessoal e exposição confundem os grupos. Não inferir que o formato causou falhas nem ajustar FSRS. Os X e comentários identificam preferências editoriais, não efeito causal sobre retenção.\n';(P/'APRENDIZADO-STATS.md').write_text(text)
(P/'APRENDIZADO-ANKING.md').write_text('''# Extra AnKing: exemplos lidos e aplicação

Fonte integral: ../comentarios-2026-11-09/anking-originais-comentarios.json. Lidos1518053116398 (NK/MHC I),1487117295752 (perforina/granzimas),1509742681361 (flucitosina),1547906477936 (PCR/cultura de HSV). A qualidade vem da função: sinal ausente→desinibição→citotoxicidade; poro→entrada de granzima→caspases; pró-fármaco→metabólito→alvo; exame→material/timing→limite.

Aplicado a1793301692919: reduzir MHC I retira freio, sinais ativadores prevalecem, perforina/granzima induzem apoptose. Aplicado a1791983682407: IL4/13→macrófago→TGFβ/fibroblasto→colágeno e risco de fibrose. Não repetir literalmente o cloze nem terminar em frase abstrata. Elogio da frente convive com comando de verso.

Limite: o acervo também contém imprecisões; o Extra1489970516941 confunde efeitos de interferons sobre NK/CTL e1701955453079 usa definição genérica extensa. Não copiar algo apenas por ser AnKing. As correções são do executor e ainda não elogios novos.
''')
print(len(R['itens']),'pedidos',len(POS),'exemplares',len(D),'propostas registradas')
