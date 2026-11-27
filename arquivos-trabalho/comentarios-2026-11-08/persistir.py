import json,re,html
from pathlib import Path
C=Path(__file__).parent;ROOT=C.parents[1];G=ROOT/'flashcards/projeto';P=json.loads((C/'propostas.json').read_text());R=json.loads((C/'RODADA.json').read_text());N={n['noteId']:n for n in json.loads((C/'notas-antes-com-similares.json').read_text())}
def plain(s):return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s))).strip()
POS={
1791557941633:'O X aprova identificação situada: levedura encapsulada e brotamento como características de Cryptococcus. Usar morfologia discriminante, sem generalizar cápsula para todo fungo.',
1791630176145:'O X aprova mecanismo por condição: pareamento completo do guia induz Argonaute e clivagem do mRNA. A condição visível diferencia clivagem de repressão sem corte.',
1791557942932:'O X aprova a associação antifúngico→toxicidade medular na frente; o comando e a crítica simultâneos reprovam o Extra que repete a resposta. Aprovar uma dimensão não aprova toda a nota.',
1791557940633:'O X aprova contraste de aspecto macroscópico da colônia: cremoso/pastoso versus algodonoso/aveludado. O critério visual separa levedura de bolor no mesmo índice.',
1790981524902:'O X aprova artéria marginal situada por borda do cólon e territórios comunicantes. O comando de comentário pede melhorar o mecanismo no verso, preservando a frente.',
1792695028263:'O X aprova alvo anatômico preciso em contexto viral: HPV na camada basal. O verso explica que ali estão células proliferativas, sem coleção lateral de genótipos.',
1792081484462:'O X aprova localização apical da TB pós-primária com radiografia correspondente e limite explícito: a figura mostra localização, não mede tensão de oxigênio.',
1792170508078:'O X aprova ligação entre toxina e alvo molecular RNA Pol II. Não autoriza copiar a extensão do Extra nem inferir superioridade de dois índices pela marca positiva.',
1791625423282:'O X aprova indução por operação: reconhecer MHC próprio e sobreviver induz seleção positiva. Copiar a condição biológica que discrimina o nome, sem inicial.',
1790981519924:'O X aprova trajeto situado: linfa intestinal com quilomícrons e desembocadura venosa esquerda tornam ducto torácico inequívoco. Localização sem origem admitiria outros vasos.',
1791625422657:'O X aprova helper por função e retorno causal IL-12→Th1→IFN-γ→macrófago. A lista de funções tem uma relação comum e o verso explica o circuito.',
1791575691218:'O X aprova um princípio geral curto: crescimento da hifa pela ponta e fragmento formando colônia. Serve para compreender o fenômeno antes das espécies.',
1791625421906:'O X aprova ligação padrão imune→localização/disseminação no mesmo patógeno. O resultado também depende de outros fatores do hospedeiro e do agente; o exemplo não é regra exclusiva.',
1791557941207:'O X aprova composição fúngica como alvo farmacológico: ergosterol fornece contraste útil com colesterol. A preferência não autoriza afirmar ausência absoluta em todos os outros organismos.',
1791631345113:'O X aprova recrutamento de remodelador→nucleossomo reposicionado→DNA acessível, com figura correspondente. O comando no verso pede concisão e distinção de HAT, sem desfazer a cadeia da frente.',
1791557944155:'O X aprova dimorfismo por contexto: ambiente versus tecido, no mesmo índice. A versão já circunscrita preserva exceções como Coccidioides no conjunto da aula.',
1791557940956:'O X aprova contraste químico de parede fúngica, vegetal e bacteriana. Recuperar quitina situada em parede é mais duradouro que um termo isolado.',
1791630904294:'O X aprova sequência entrada pulmonar→disseminação→granuloma. O comando simultâneo reprova o comentário tautológico; melhorar contenção macrofágica sem atribuir o novo verso a Davi.',
1792175044587:'Elogio explícito e X aprovam alvo de classe+localização e retorno das utilizações no comentário visível. Preservar a versão elogiada; repetição histórica no Extra não vira norma obrigatória.',
1791557945582:'O X aprova dermatófito→queratinase→substrato queratina. Nome, ação enzimática e tropismo cutâneo se sustentam numa cadeia curta.',
1793476864632:'O X e o elogio literal aprovam integrador morfológico: uma linha por padrão discriminante, poucas palavras, itálico/sublinhado para dirigir o olhar, alvo no nome do fungo. Preservar a edição; completar imagem e tabela é correção do executor, ainda não aprovação nova.',
1792753605841:'Davi escreveu melhorei, aprende. Local versus sistêmico organiza quatro vírus num eixo e preserva índices escolhidos por ele; não uniformizar c1 por aparência.',
1792753624591:'O elogio aprova retorno a HA/NA, drift/shift no comentário e figura correspondente. Usar o mesmo critério molecular na comparação, sem transformar simplificações históricas de pandemia numa lei.',
1793301692166:'Davi escreveu MELHOREI, APRENDE. Fusão viral versus macrófago granulomatoso induz dois nomes pela origem, em duas linhas curtas. O comando pede comentário e imagem; preservar a frente aprovada.',
1792787231967:'Pedido COMEÇA A POR ESSE ESPAÇO NOS ORGANIZADORES: uma linha vazia separa o título das ações. A edição é um exemplar espacial concreto; não inserir quebras a cada linha, aumentando artificialmente a altura.'}
POS.update({1793476863707:'X novo em08/11: o eixo origem no istmo e destinos ascendentes/descendentes organiza linhagens gástricas num só mapa. O comando de comentário e figura continua válido; preservar frente e melhorar apenas os apoios.',1792588686961:'Davi escreveu melhorei: três divisões autonômicas num conjunto curto e no mesmo índice, com separação do título. Preservar a redação e registrar a escolha, sem confundir elogio com aprovação de novas alterações.'})
RULES={
'iniciais':'Não inserir iniciais automaticamente, mesmo com três ou mais lacunas; o critério semântico visível deve discriminar o alvo. Gerador preserva o texto e o gate v16 recusa iniciais em nova autoria.',
'organizador':'Conservar a informação ao melhorar o organizador: um eixo comum, critério semântico curto em cada linha, alvo essencial e uma linha vazia entre título e itens. A forma aprovada por Davi orienta o novo, sem copiar seu conteúdo.',
'verso-causal':'O verso deve acrescentar uma relação causal ou contraste útil, sem repetir a resposta e sem lista lateral. Explicitar condição e consequência; preservar a frente aprovada quando o comando é só no comentário.',
'imagem-foco':'A figura deve mostrar o alvo ou o mecanismo e manter rótulos legíveis a390px. Recortar o painel útil, confirmar sua identidade científica e medir com CSS real; ampliar CSS não recupera informação ausente.',
'tabela-legivel':'Tabela comparativa no celular usa texto curto, largura disponível e fonte real de pelo menos18px nesta família. Conferir o CSS computado, o espaço lateral e as quebras de palavras, não somente o atributo HTML.',
'escrita':'Induzir o termo por contexto e ação concretos; retirar frases laterais da frente e explicar o mecanismo no verso. Não transformar resposta genérica ou palavra inferível em alvo principal.',
'elogio':'X e elogio aprovam a dimensão explicitamente observada; um comando simultâneo pode reprovar outra dimensão da mesma nota. Preservar a edição do estudante e não atribuir a ele aprovação da correção posterior.',
'restauracao':'Pedido de voltar ao início deve usar a fonte original ou um backup identificado, preservando a nota estudada e seu histórico; não apresentar uma reconstrução aproximada como restauração literal.',
'anatomia-funcao':'Identificação anatômica pode exigir função e direção: quando Davi pedir aferente/eferente, incluir o discriminante junto ao rótulo e no verso, preservando a seta e a estrutura mostrada.'}
ruletext='## Aprendizado de08/11 — regra vigente\n\n'+'\n'.join('- '+x for x in RULES.values())+'\n\n'
p=G/'GUIA-1-REGRAS.md';s=p.read_text();marker='## Aprendizado de08/11 — regra vigente'
if marker in s:s=s[:s.index(marker)]+s[s.index('\n## ',s.index(marker)+4)+1:]
s=s.replace('\n\n','\n\n'+ruletext,1);p.write_text(s)
# Update the source consumed by the corpus generator.
p=G/'exemplares_analise.py';s=p.read_text();marker='# Rodada 08/11: dimensão aprovada e correções preparadas.'
if marker in s:s=s[:s.index(marker)]
notes={int(k):v['motivo']+' Estado e antes/depois integral na rodada08/11; correção não equivale a aprovação do estudante.'for k,v in P.items()};s+='\n'+marker+'\nEXEMPLARES.update('+repr(POS)+')\nNOTAS.update('+repr(notes)+')\n';p.write_text(s)
p=G/'GUIA-2-EXEMPLARES.md';s=p.read_text();marker='## Exemplares lidos em08/11'
if marker not in s:s=s.replace('\n\n','\n\n'+marker+'\n\n'+'\n'.join(f'- **{n}:** {a}'for n,a in POS.items())+'\n\n',1)
p.write_text(s)
p=G/'GUIA-3-ANTI.md';s=p.read_text();marker='## Rodada08/11 — antes, pedido e correção'
if marker in s:s=s[:s.index(marker)]+s[s.index('\n## ',s.index(marker)+4)+1:]
block=marker+'\n\nCorreções preparadas; resultado de aplicação e validação na corrida. Não são elogios novos de Davi.\n\n'
items={i['nid']:i for i in R['itens']}
for n,v in P.items():
 nid=int(n);it=items.get(nid);before=v['antes'].get('Text')or v['antes'].get('Nome PT','');after=v['fields'].get('Text')or v['fields'].get('Nome PT')or before
 block+=f'### {nid} · {v["familia"]}\n\n'+('Davi: '+it['fala']+'\n\n'if it and it['fala']else'Comando: '+', '.join(it['tipos'])+'\n\n'if it else'Similar inspecionado na mesma aula.\n\n')+'Antes: '+plain(before)+'\n\nDepois: '+plain(after)+'\n\n'+v['motivo']+' Exemplar do mesmo tipo: '+str(v['exemplar'])+'. Campos completos em propostas.json.\n\n'
s=s.replace('\n\n','\n\n'+block,1);p.write_text(s)
for it in R['itens']:
 nid=it['nid'];v=P[str(nid)];fam=v['familia'];same=[int(k)for k,p in P.items()if p['familia']==fam];same=sorted(set(same+([1520300810177,1487116849895]if fam=='restauracao'else[1791557941758,1791628675198,1792175888632,1793476864632]if fam=='tabela-legivel'else[1792588686964]if fam=='anatomia-funcao'else[])));query='Busca nas tags de aula das pendências e reserva histórica; filtro de Text/Extra por família '+fam+'; nids abaixo lidos nos campos e nas prévias.'
 it.update({'familia':fam,'similares':{'busca':query,'nids':same,'corrigidos':[]},'causa':v['motivo']+' A revisão considerou alvo, critério visível, mecanismo e função da figura, preservando a edição de Davi quando aprovada.','prevencao':{'gate':'gates.inducao_clozes'if fam=='iniciais'else'','nao_mecanizavel':''if fam=='iniciais'else'A pertinência científica e a qualidade do critério dependem de leitura do conteúdo e comparação com o exemplar; medidas de layout não certificam a relação ensinada.','indicacao':RULES[fam],'exemplo':plain(v['antes'].get('Text')or v['antes'].get('Extra',''))[:170]+' → '+plain(v['fields'].get('Text')or v['fields'].get('Extra')or v['antes'].get('Text',''))[:170]},'corrigido':False})
R['sync']=False;(C/'RODADA.json').write_text(json.dumps(R,ensure_ascii=False,indent=1))
stats=json.loads((C/'stats/resumo.json').read_text());groups=[x for x in stats['grupos']if x.get('uc')=='UC03'and x.get('fase')=='revisao'and x.get('intervalo_previo')=='1-6-dias']
(C/'APRENDIZADO-STATS.md').write_text('# Preferências e revisões08/11\n\nSnapshot somente leitura: '+str(stats['cards'])+'cards,'+str(stats['notas'])+'notas,'+str(stats['eventos'])+'eventos; inclui referências e cards sem revisão. Não representa apenas cards de estudo.\n\n'+ '\n'.join(f"- UC03,{x['formato']}: {x['cards']}cards,{x['eventos']}eventos de revisão em1–6dias;acerto{x['acerto_revisoes']:.1%},tempo mediano{x['tempo_mediano_ms']/1000:.2f}s;intervalo mediano{x['intervalo_previo_mediano_dias']}dias."for x in groups)+'\n\nO grupo de organizadores é menor e tem intervalo mediano diferente. Idade,assunto,carga e seleção confundem as taxas; formato atual pode não ser o usado em cada revisão. Não concluir causalidade nem mudar FSRS/agenda. As21notas com X desde05/11à tarde foram lidas por função; elogios de frente coexistem com crítica de verso emflucitosina e paracoccidioidomicose.\n')
(C/'PESQUISA-INDUCAO.md').write_text('''# Indução: pesquisa solicitada por Davi

Aplicação editorial: a pista deve conter uma característica que discrimine o alvo das alternativas plausíveis. Ex.: levedura oval dentro de macrófago→Histoplasma; secreção→secretory é cognato que praticamente entrega a resposta. A regra local decorre dos exemplares de Davi, apoiada por pesquisa, sem impor limite universal de palavras ou quantidade de lacunas.

- [Karpicke e O’Day, Elements of Effective Learning, §3.2](https://learninglab.psych.purdue.edu/downloads/inpress_Karpicke_ODay_Oxford_Handbook.pdf): pistas disponíveis e diagnósticas ajudam a orientar recuperação. Não demonstra que todo organizador supera cards avulsos.
- [Relato e discussão no r/Anki](https://www.reddit.com/r/Anki/comments/1kolt21/): distinção entre recuperar palavras por posição e por critério semântico; conselhos pessoais e discussão, não evidência experimental. Não importar seus tetos de lacunas como norma.
- [Guia de desenho de cards no GitHub](https://github.com/dashed/claude-marketplace/blob/master/plugins/anki-flashcards/skills/anki-flashcards/references/card-design.md): exemplo implementável de contexto suficiente e recuperação focal; fonte de prática, não ensaio de eficácia.

Fontes científicas das correções: flucitosina e toxicidade em [LiverTox](https://www.ncbi.nlm.nih.gov/books/NBK548624/) e [revisão farmacológica](https://pmc.ncbi.nlm.nih.gov/articles/PMC10084540/); seleção tímica em [tolerância central](https://pmc.ncbi.nlm.nih.gov/articles/mid/NIHMS572940/); tropismo do Cryptococcus em [experimento com inositol](https://pmc.ncbi.nlm.nih.gov/articles/PMC3617100/); [hepatopatologia do HBV](https://pmc.ncbi.nlm.nih.gov/articles/PMC6448601/); [manual ACR](https://www.acr.org/Clinical-Resources/Clinical-Tools-and-Reference/Contrast-Manual). Figuras e localizadores de PDFs em fontes-figuras.json. Algumas aberturas web devolveram CAPTCHA, declaradas no histórico de ferramentas; não atribuir leitura integral dessas páginas. As fontes locais da aula também foram usadas.
''')
print(len(P),'correções preparadas;',len(POS),'análises positivas específicas persistidas')
